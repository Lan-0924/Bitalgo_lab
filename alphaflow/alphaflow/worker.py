"""One pass of the pipeline: ingest inbox -> launch runs -> collect results -> evaluate -> corr -> candidates.

Never submits. Safe to call repeatedly (e.g. from /loop or Task Scheduler).
"""
from __future__ import annotations

import json
import logging
import shutil
import time
from pathlib import Path

import yaml

from . import criteria
from .clients.bitalgo import BitAlgoClient, pinned_context, summary_row
from .clients.bitmeta import BitMetaClient, BitMetaError, ir_from_curve
from .config import load_credentials, resolve
from .store import Store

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
                xml=d["xml"].strip(), source_file=f.name, notes=d.get("notes"))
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
        if d["platform"] == "bitmeta":
            if not d.get("meta"):
                raise ValueError("bitmeta idea needs meta")
            if not d["meta"].startswith(self.cfg["meta_prefix"]):
                raise ValueError(f"meta must start with {self.cfg['meta_prefix']!r} (workflow-owned metas only)")
            if len((d.get("sentence") or "").strip()) < self.cfg["bitmeta"]["criteria"]["sentence_min_chars"]:
                raise ValueError("sentence shorter than required")

    # ---------- BitMeta ----------
    def _ensure_meta(self, meta: str, template: str | None) -> None:
        names = {m.get("name") for m in self.bm.metas()}
        if meta in names:
            return
        if not template:
            raise ValueError(f"meta {meta} does not exist and no template given")
        tpl = next((t for t in self.bm.templates() if t["id"] == template or t["name"] == template), None)
        if not tpl:
            raise ValueError(f"template {template} not found")
        log.info("creating meta %s from %s v%s", meta, tpl["id"], tpl["version"])
        self.bm.create_meta_from_template(meta, tpl["id"], tpl["version"])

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
                self.store.update_idea(idea["id"], status="running", remote_id=sel["id"], error=None)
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
                self.store.upsert_set(idea["id"], str(st["index"]), params=st.get("values"), metrics=st.get("rows"),
                                      extra={"ir_est": ir_est, "yearly": yearly, "submitted": st.get("submitted")},
                                      verdict="fail" if reasons else "pending", reasons=reasons, candidate=0)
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
                self.store.upsert_set(idea["id"], str(i), corr_pool=pool, corr_mine=mine,
                                      verdict="fail" if reasons else "pass", reasons=reasons,
                                      candidate=0 if reasons else 1)
            self.store.update_idea(idea["id"], status="done")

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
    def run_once(self, bitalgo: bool = True) -> None:
        self.ingest_inbox()
        if self.store.ideas(platform="bitmeta"):
            self.collect_bitmeta()
            self.launch_bitmeta()
        if bitalgo and self.store.ideas(status="queued", platform="bitalgo"):
            self.run_bitalgo()
        if self.store.ideas(platform="bitmeta"):
            self.collect_bitmeta()


def _s(v):
    return None if v in (None, "") else str(v)
