"""One pass of the pipeline: ingest inbox -> launch runs -> collect results -> evaluate -> corr -> candidates.

Never submits. Safe to call repeatedly (e.g. from /loop or Task Scheduler).
"""
from __future__ import annotations

import json
import logging
import re
import shutil
import time
from pathlib import Path

import yaml

from . import criteria, scoring
from .clients.bitalgo import BitAlgoClient, pinned_context, summary_row, yearly_rows
from .clients.bitmeta import BitMetaClient, BitMetaError, ir_from_curve
from .config import load_credentials, resolve
from .store import Store, xml_hash

log = logging.getLogger("alphaflow")

ACTIVE = ("running", "corr_wait")


class Worker:
    def __init__(self, cfg: dict):
        self.cfg = cfg
        self.store = Store(resolve(cfg, cfg["db_path"]))
        self._bm: BitMetaClient | None = None
        self._ba: BitAlgoClient | None = None

    # ---------- clients (lazy) ----------
    @property
    def bm(self) -> BitMetaClient:
        if self._bm is None:
            c = self.cfg["bitmeta"]
            self._bm = BitMetaClient(c["base_url"], load_credentials(self.cfg, "bitmeta"))
        return self._bm

    @property
    def ba(self) -> BitAlgoClient:
        if self._ba is None:
            c = self.cfg["bitalgo"]
            ctx = pinned_context(resolve(self.cfg, c["cert_file"]), c["cert_sha256"])
            self._ba = BitAlgoClient(c["base_url"], load_credentials(self.cfg, "bitalgo"), ctx)
        return self._ba

    # ---------- inbox ----------
    def ingest_inbox(self) -> list[int]:
        inbox = resolve(self.cfg, self.cfg["inbox_dir"])
        done_dir, bad_dir = inbox / "processed", inbox / "rejected"
        done_dir.mkdir(parents=True, exist_ok=True)
        bad_dir.mkdir(parents=True, exist_ok=True)
        added = []
        for f in sorted(inbox.glob("*.y*ml")):
            try:
                d = yaml.safe_load(f.read_text(encoding="utf-8"))
                self._validate(d)
            except Exception as e:  # malformed idea file
                log.warning("rejected %s: %s", f.name, e)
                (bad_dir / f.name).write_text(f.read_text(encoding="utf-8") + f"\n# REJECTED: {e}\n", encoding="utf-8")
                f.unlink()
                continue
            iid = self.store.add_idea(
                platform=d["platform"], meta=d.get("meta"), template=d.get("template"), title=d.get("title"),
                sentence=d.get("sentence"), start_date=_s(d.get("start_date")), sim_interval=d.get("sim_interval"),
                xml=d["xml"].strip(), source_file=f.name, notes=d.get("notes"),
                parent_id=d.get("parent_id"), parent_set=_s(d.get("parent_set")),
                mutation=d.get("mutation") or "claude", campaign_id=self._campaign_id())
            if iid is None:
                log.info("duplicate idea skipped: %s", f.name)
            else:
                added.append(iid)
            shutil.move(str(f), str(done_dir / f.name))
        return added

    def _validate(self, d: dict) -> None:
        if not isinstance(d, dict) or d.get("platform") not in ("bitmeta", "bitalgo"):
            raise ValueError("platform must be bitmeta or bitalgo")
        if not d.get("xml"):
            raise ValueError("xml missing")
        if "--" in "".join(seg.split("-->")[0] for seg in d["xml"].split("<!--")[1:]):
            raise ValueError("an XML comment contains '--'")
        if d["platform"] == "bitalgo":
            n = 1
            for val in re.findall(r'="([^"]*\|[^"]*)"', d["xml"]):
                n *= len(val.split("|"))
            lim = self.cfg["bitalgo"].get("max_alphas_per_job", 20)
            if n > lim:
                raise ValueError(f"expands to {n} alphas > server limit {lim}")
        if d["platform"] == "bitmeta":
            if not d.get("meta"):
                raise ValueError("bitmeta idea needs meta")
            if not d["meta"].startswith(self.cfg["meta_prefix"]):
                raise ValueError(f"meta must start with {self.cfg['meta_prefix']!r} (workflow-owned metas only)")
            if len((d.get("sentence") or "").strip()) < self.cfg["bitmeta"]["criteria"]["sentence_min_chars"]:
                raise ValueError("sentence shorter than required")
            allowed = self.cfg["bitmeta"].get("allowed_universes")
            if allowed:
                used = {u.strip() for v in re.findall(r'universeId="([^"]*)"', d["xml"]) for u in v.split("|")}
                bad = sorted(used - set(allowed))
                if bad:
                    raise ValueError(f"universe(s) {bad} not allowed; use {allowed}")
            # user rule (2026-11-29): ethereum keeps the default start date; a later start is allowed only when the
            # early years hold too few coins, and the idea must say so (children inherit the parent's start date)
            if (criteria.reads_ethereum(d["xml"]) and d.get("start_date") and not d.get("mutation")
                    and not str(d.get("start_date_reason") or "").strip()):
                raise ValueError("ethereum idea with a custom start_date needs start_date_reason "
                                 "(only allowed when the early years have too few coins)")
            focus = self.campaign_focus()
            tpls = [x.strip() for x in (d.get("template") or "").split(",") if x.strip()]
            if focus and not tpls:
                raise ValueError(f"campaign is focused on {focus}; the idea must name its template")
            for tpl in tpls:
                if focus and not any(tpl.startswith(f) for f in focus):
                    raise ValueError(f"template {tpl} is outside the campaign focus {focus}")
                for pre in self.cfg["bitmeta"].get("excluded_template_prefixes") or []:
                    # a campaign started with --templates <prefix> lifts that prefix's exclusion for itself
                    if tpl.startswith(pre) and not (focus and pre in focus):
                        raise ValueError(f"template {tpl} is excluded by config")

    # ---------- campaign helpers ----------
    def _campaign_id(self) -> int | None:
        c = self.store.active_campaign()
        return c["id"] if c else None

    def campaign_focus(self) -> list[str] | None:
        """Template prefixes the active campaign is limited to (`campaign start --templates`), or None."""
        c = self.store.active_campaign()
        if not c:
            return None
        return (json.loads(c["config"] or "{}").get("template_prefixes")) or None

    def _daily_pnl(self, meta: str, select_id: str, set_key: str) -> dict[int, float]:
        key = (meta, select_id, str(set_key))
        cache = self.__dict__.setdefault("_pnl_cache", {})
        if key not in cache:
            curve = self.bm.portfolio(meta, select_id, int(set_key)).get("curve") or []
            by_day: dict[int, float] = {}
            for ts, v in curve:
                by_day[int(ts // 86_400_000)] = v
            days = sorted(by_day)
            cache[key] = {b: by_day[b] - by_day[a] for a, b in zip(days, days[1:])}
        return cache[key]

    def pnl_corr(self, a: tuple, b: tuple, since_day: int = 20089) -> float | None:
        """Correlation of daily pnl (from 2025-01-01, as BitMeta does) between two (meta, select, set) books."""
        x, y = self._daily_pnl(*a), self._daily_pnl(*b)
        ks = [k for k in sorted(set(x) & set(y)) if k >= since_day]
        if len(ks) < 60:
            return None
        xs, ys = [x[k] for k in ks], [y[k] for k in ks]
        mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
        vx = sum((v - mx) ** 2 for v in xs)
        vy = sum((v - my) ** 2 for v in ys)
        if vx <= 0 or vy <= 0:
            return None
        return sum((i - mx) * (j - my) for i, j in zip(xs, ys)) / (vx * vy) ** 0.5

    def _distinct(self, mine: list[dict], idea_id: int | None = None, set_key: str | None = None) -> int:
        """1 unless this set duplicates an earlier distinct candidate: a sibling set of the same idea, or any
        distinct BitMeta candidate whose daily pnl correlates >= distinct_corr_max with this one (measured
        from the portfolio curves; BitMeta's own 'mine' list only covers the latest few ideas)."""
        if idea_id is None:
            return 1
        if self.store.db.execute(
                "SELECT 1 FROM sets WHERE idea_id=? AND set_key<>? AND candidate=1 AND distinct_ok=1",
                [idea_id, str(set_key)]).fetchone():
            return 0
        lim = (self.cfg.get("campaign") or {}).get("distinct_corr_max", 0.7)
        me = self.store.idea(idea_id)
        if me is None or me["platform"] != "bitmeta":
            return 1
        mine_book = (me["meta"], me["remote_id"], str(set_key))
        for r in self.store.db.execute(
                "SELECT s.set_key, i.meta, i.remote_id FROM sets s JOIN ideas i ON i.id=s.idea_id "
                "WHERE s.candidate=1 AND s.distinct_ok=1 AND i.platform='bitmeta' AND s.idea_id<>?", [idea_id]):
            try:
                c = self.pnl_corr(mine_book, (r["meta"], r["remote_id"], r["set_key"]))
            except Exception as e:
                log.warning("pnl corr failed: %s", e)
                c = None
            if c is not None and c >= lim:
                return 0
        return 1

    # ---------- BitMeta ----------
    def _ensure_meta(self, meta: str, template: str | None) -> None:
        """Create the meta from its first template if missing, then add any further templates
        (template: "id1,id2" makes a multi-template meta; every template must share one combiner)."""
        wanted = [t.strip() for t in (template or "").split(",") if t.strip()]
        names = {m.get("name") for m in self.bm.metas()}
        tpls = self.bm.templates()

        def find(tid):
            t = next((x for x in tpls if x["id"] == tid or x["name"] == tid), None)
            if not t:
                raise ValueError(f"template {tid} not found")
            return t

        if meta not in names:
            if not wanted:
                raise ValueError(f"meta {meta} does not exist and no template given")
            t0 = find(wanted[0])
            log.info("creating meta %s from %s v%s", meta, t0["id"], t0["version"])
            self.bm.create_meta_from_template(meta, t0["id"], t0["version"])
        if len(wanted) > 1:
            have = {t["id"] for t in (self.bm.meta(meta).get("templates") or [])}
            for tid in wanted[1:]:
                t = find(tid)
                if t["id"] not in have:
                    log.info("adding template %s v%s to %s", t["id"], t["version"], meta)
                    self.bm.add_template(meta, t["id"], t["version"])

    def launch_bitmeta(self) -> None:
        c = self.cfg["bitmeta"]
        for idea in self.store.ideas(status="queued", platform="bitmeta"):
            try:
                if self.bm.active_job_count() >= c["max_jobs"]:
                    log.info("bitmeta job slots full; waiting")
                    return
                self._ensure_meta(idea["meta"], idea["template"])
                before = {s["id"] for s in self.bm.selects(idea["meta"])}
                self.bm.save_idea(idea["meta"], idea["xml"], idea["sentence"], idea["start_date"],
                                  idea["sim_interval"])
                after = self.bm.selects(idea["meta"])
                new = [s for s in after if s["id"] not in before]
                if not new:
                    raise RuntimeError("saved idea not found in selects")
                sel = new[-1]
                nsets = ((sel.get("sets") or {}).get("count")) or 1
                if nsets > c["max_sets_per_job"]:
                    raise ValueError(f"{nsets} parameter sets > max_sets_per_job {c['max_sets_per_job']}")
                self.bm.run(idea["meta"], sel["id"])
                self.store.update_idea(idea["id"], status="running", remote_id=sel["id"], error=None,
                                       launched_at=time.time())
                log.info("launched idea %s as %s/%s (%s sets)", idea["id"], idea["meta"], sel["id"], nsets)
            except BitMetaError as e:
                if "jobs going" in e.message or "memory" in e.message:
                    log.info("platform busy: %s", e.message)
                    return
                self.store.update_idea(idea["id"], status="failed", error=str(e))
            except Exception as e:
                self.store.update_idea(idea["id"], status="failed", error=str(e))

    def collect_bitmeta(self) -> None:
        crit = self.cfg["bitmeta"]["criteria"]
        for idea in self.store.ideas(platform="bitmeta"):
            if idea["status"] not in ACTIVE:
                continue
            meta, sid = idea["meta"], idea["remote_id"]
            try:
                s = self.bm.sets(meta, sid)
            except BitMetaError as e:
                self.store.update_idea(idea["id"], status="failed", error=str(e)); continue
            if s.get("running"):
                continue
            last = s.get("lastRun") or {}
            if last.get("outcome") != "ok":
                self.store.update_idea(idea["id"], status="failed",
                                       error=f"run {last.get('outcome')}: {last.get('reason') or s.get('psimError')}")
                continue
            perf_pass = []
            for st in s.get("sets", []):
                ir_est, yearly = None, None
                reasons = criteria.bitmeta_perf_reasons(st, crit, idea["xml"])
                tot = (st.get("rows") or {}).get("Total") or {}
                thr = crit["total_ir_min"]["ethereum" if criteria.reads_ethereum(idea["xml"]) else "default"]
                ir_at_line = abs(tot.get("ir", -1) - thr) < 1e-9
                # yearly rows (and the pnl curve) come only from the portfolio endpoint: fetch them only for
                # sets that pass everything else, or whose only failure could be the IR tie-break
                if not reasons or ir_at_line:
                    try:
                        pf = self.bm.portfolio(meta, sid, st["index"])
                        yearly = pf.get("rows")
                        if ir_at_line:
                            ir_est = ir_from_curve(pf.get("curve"))
                    except Exception as e:
                        log.warning("portfolio %s/%s set %s: %s", meta, sid, st["index"], e)
                    reasons = (criteria.bitmeta_perf_reasons(st, crit, idea["xml"], ir_est)
                               + criteria.yearly_reasons(yearly, crit))
                    if not reasons:
                        reasons = criteria.robustness_reasons(st["index"], s.get("sets", []), crit, idea["xml"])
                g = scoring.gaps(st.get("rows") or {}, crit, xml=idea["xml"], yearly=yearly, ir_est=ir_est)
                self.store.upsert_set(idea["id"], str(st["index"]), params=st.get("values"), metrics=st.get("rows"),
                                      extra={"ir_est": ir_est, "yearly": yearly, "submitted": st.get("submitted"),
                                             "gaps": g},
                                      verdict="fail" if reasons else "pending", reasons=reasons, candidate=0,
                                      score=scoring.score(g))
                if not reasons:
                    perf_pass.append(st["index"])
            if not perf_pass:
                self.store.update_idea(idea["id"], status="done")
                continue
            # correlation: ask once, then read saved values on later passes
            saved = (self.bm.corr_saved(meta, sid) or {}).get("sets", {})
            missing = [i for i in perf_pass if str(i) not in saved or saved[str(i)].get("stale")]
            if missing and idea["status"] != "corr_wait":
                self.bm.check_corr(meta, sid, missing)
                self.store.update_idea(idea["id"], status="corr_wait")
                continue
            if missing:
                waited = time.time() - (idea["updated_at"] or time.time())
                if waited < self.cfg["bitmeta"]["corr_wait_seconds"] * 5:
                    continue
            for i in perf_pass:
                c = saved.get(str(i)) or {}
                pool = max((x["corr"] for x in c.get("top", [])), default=None) if c else None
                mine = max((x["corr"] for x in c.get("mine", [])), default=None) if c else None
                st = next(x for x in s["sets"] if x["index"] == i)
                row = self.store.db.execute("SELECT extra FROM sets WHERE idea_id=? AND set_key=?",
                                            [idea["id"], str(i)]).fetchone()
                extra = json.loads(row["extra"] or "{}") if row else {}
                reasons = criteria.bitmeta_final_reasons(
                    st, crit, xml=idea["xml"], sentence=idea["sentence"], corr_pool=pool,
                    custom_start=bool(idea["start_date"]), ir_est=extra.get("ir_est"),
                    yearly_rows=extra.get("yearly"))
                g = scoring.gaps(st.get("rows") or {}, crit, xml=idea["xml"], yearly=extra.get("yearly"),
                                 corr_pool=pool, ir_est=extra.get("ir_est"))
                extra["gaps"] = g
                self.store.upsert_set(idea["id"], str(i), corr_pool=pool, corr_mine=mine,
                                      verdict="fail" if reasons else "pass", reasons=reasons,
                                      candidate=0 if reasons else 1, score=scoring.score(g), extra=extra,
                                      distinct_ok=self._distinct(c.get("mine", []), idea["id"], str(i)) if not reasons else None)
            self.store.update_idea(idea["id"], status="done")

    # ---------- import an existing BitMeta idea (read-only on the platform) ----------
    def import_bitmeta(self, meta: str, select_id: str) -> int:
        """Pull an idea that was made outside the workflow (e.g. in the browser) into the local store and
        evaluate it with the current criteria. Reads only: no job, no corr request, no submit."""
        crit = self.cfg["bitmeta"]["criteria"]
        m = self.bm.meta(meta)
        sel = next((s for s in self.bm.selects(meta) if s["id"] == select_id or s.get("name") == select_id), None)
        if not sel:
            raise ValueError(f"{select_id} not found in {meta}")
        xml = sel.get("cosmos") or sel.get("combo") or ""
        default_start = (m.get("window") or {}).get("start")
        custom_start = bool(sel.get("startDate") and default_start and sel["startDate"] != default_start)
        latest = {t["id"]: t["version"] for t in self.bm.templates()}
        outdated = [f"template {t['id']} v{t['version']} is not the newest (v{latest.get(t['id'])})"
                    for t in (m.get("templates") or []) if latest.get(t["id"]) not in (None, t["version"])]
        existing = self.store.db.execute("SELECT id FROM ideas WHERE platform='bitmeta' AND meta=? AND remote_id=?",
                                         [meta, sel["id"]]).fetchone()
        fields = dict(template=",".join(t["id"] for t in (m.get("templates") or [])) or None,
                      title=f"imported {meta}/{sel['id']}", sentence=sel.get("idea"),
                      start_date=sel.get("startDate") if custom_start else None,
                      sim_interval=sel.get("simIntervalTime"), xml=xml.strip(), status="done",
                      remote_id=sel["id"], notes="imported from the web")
        if existing:
            iid = existing["id"]
            self.store.update_idea(iid, **fields)
        else:
            iid = self.store.add_idea(platform="bitmeta", meta=meta, source_file=None, **fields)
            if iid is None:  # same xml already stored under another select
                iid = self.store.db.execute("SELECT id FROM ideas WHERE platform='bitmeta' AND meta=? AND xml_hash=?",
                                            [meta, xml_hash(xml.strip())]).fetchone()["id"]
                self.store.update_idea(iid, **fields)
        s = self.bm.sets(meta, sel["id"])
        saved = (self.bm.corr_saved(meta, sel["id"]) or {}).get("sets", {})
        for st in s.get("sets", []):
            i = st["index"]
            yearly, ir_est = None, None
            try:
                pf = self.bm.portfolio(meta, sel["id"], i)
                yearly = pf.get("rows")
                ir_est = ir_from_curve(pf.get("curve"))
            except Exception as e:
                log.warning("portfolio %s/%s set %s: %s", meta, sel["id"], i, e)
            c = saved.get(str(i)) or {}
            pool = max((x["corr"] for x in c.get("top", [])), default=None)
            mine = max((x["corr"] for x in c.get("mine", [])), default=None)
            reasons = criteria.bitmeta_final_reasons(
                st, crit, xml=xml, sentence=sel.get("idea") or "", corr_pool=pool, custom_start=custom_start,
                ir_est=ir_est, yearly_rows=yearly) + outdated
            reasons += criteria.robustness_reasons(i, s.get("sets", []), crit, xml)
            if st.get("state") is None and not st.get("rows"):
                reasons.append("no book (cleared after 7 days or never run): re-run on the web first")
            g = scoring.gaps(st.get("rows") or {}, crit, xml=xml, yearly=yearly, corr_pool=pool, ir_est=ir_est)
            self.store.upsert_set(iid, str(i), params=st.get("values"), metrics=st.get("rows"),
                                  extra={"ir_est": ir_est, "yearly": yearly, "submitted": st.get("submitted"),
                                         "corr_stale": c.get("stale"), "gaps": g},
                                  corr_pool=pool, corr_mine=mine, verdict="fail" if reasons else "pass",
                                  reasons=reasons, candidate=0 if reasons else 1, score=scoring.score(g),
                                  distinct_ok=self._distinct(c.get("mine", []), iid, str(i)) if not reasons else None,
                                  submitted=1 if st.get("submitted") else 0)
        return iid

    # ---------- BitAlgo ----------
    def run_bitalgo(self, max_jobs: int | None = None) -> None:
        c = self.cfg["bitalgo"]
        n = 0
        for idea in self.store.ideas(status="queued", platform="bitalgo"):
            if n >= (max_jobs or c["max_jobs"]):
                return
            n += 1
            try:
                job = self.ba.start(idea["xml"], c["server_filters"])
                self.store.update_idea(idea["id"], status="running", remote_id=job)
                dbg = resolve(self.cfg, "data") / "bitalgo_ws_sample.jsonl"
                seen: set = set()

                def sample(msg: dict) -> None:  # keep one raw message per status for debugging
                    st_ = msg.get("status")
                    if st_ in seen:
                        return
                    seen.add(st_)
                    with open(dbg, "a", encoding="utf-8") as fh:
                        fh.write(json.dumps(msg, default=str)[:20000] + "\n")

                res = self.ba.stream(job, c["server_filters"], c["job_timeout_seconds"], on_message=sample)
            except Exception as e:
                self.store.update_idea(idea["id"], status="failed", error=str(e)[:1000]); continue
            if res["status"] != "done":
                self.store.update_idea(idea["id"], status="failed", error=f"{res['status']}: {str(res['error'])[:800]}")
                continue
            top = res["top"]
            for aid, alpha in res["alphas"].items():
                summ = summary_row(alpha)
                in_top = str(aid) in top
                reasons = criteria.bitalgo_reasons(summ, c["criteria"], in_top)
                extra = {"config_path": (top.get(str(aid)) or {}).get("config_path") or alpha.get("config_path")}
                if not reasons and c["criteria"].get("yearly_min"):
                    try:
                        yearly = yearly_rows(self.ba.alpha_analysis(str(aid)))
                    except Exception as e:
                        log.warning("alpha-analysis %s: %s", aid, e)
                        yearly = None
                    extra["yearly"] = yearly
                    reasons = criteria.yearly_reasons(yearly, c["criteria"])
                self.store.upsert_set(idea["id"], str(aid), params=alpha.get("params"), metrics=summ, extra=extra,
                                      verdict="fail" if reasons else "pass", reasons=reasons,
                                      candidate=0 if reasons else 1)
            # alphas that only arrived as top_alphas messages
            for aid, msg in top.items():
                if aid in res["alphas"]:
                    continue
                summ = summary_row(msg.get("alpha") or {})
                reasons = criteria.bitalgo_reasons(summ, c["criteria"], True)
                self.store.upsert_set(idea["id"], aid, metrics=summ,
                                      extra={"config_path": msg.get("config_path") or (msg.get("alpha") or {}).get("config_path")},
                                      verdict="fail" if reasons else "pass", reasons=reasons,
                                      candidate=0 if reasons else 1)
            self.store.update_idea(idea["id"], status="done")

    # ---------- one pass ----------
    def run_once(self, bitalgo: bool = True, launch: bool = True) -> None:
        self.ingest_inbox()
        if self.store.ideas(platform="bitmeta"):
            self.collect_bitmeta()
            if launch:
                self.launch_bitmeta()
        if launch and bitalgo and self.store.ideas(status="queued", platform="bitalgo"):
            self.run_bitalgo()
        if self.store.ideas(platform="bitmeta"):
            self.collect_bitmeta()


def _s(v):
    return None if v in (None, "") else str(v)
