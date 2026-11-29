"""Campaign = one search run that stops at a target or a budget.

`step()` is one round (what /alpha-iterate calls):
  1. pipeline pass (collect results, launch queued ideas while the job budget lasts)
  2. auto-mutate the best near-miss sets (mutate.py), launch them
  3. update progress, check stop conditions, notify Telegram on new candidates / stop
It returns a JSON-able summary that tells Claude what to do next (incl. near misses that need a
structural change, which the code does not attempt).
"""
from __future__ import annotations

import json
import logging
import time

from . import mutate, notify
from .config import resolve
from .report import write_reports
from .store import xml_hash

log = logging.getLogger("alphaflow")

MAX_SCORE_TO_MUTATE = 3.0   # beyond this a set is not a near miss


def _cfg(w) -> dict:
    return w.cfg.get("campaign") or {}


def start(w, templates: list[str] | None = None) -> dict:
    """`templates`: template-name prefixes (e.g. ["ethereum-"]) the campaign is limited to: only such ideas are
    accepted, only their near misses are auto-mutated, and those prefixes are exempt from
    `bitmeta.excluded_template_prefixes` for this campaign."""
    c = w.store.active_campaign()
    if c:
        return {"campaign": c["id"], "already_active": True,
                "template_prefixes": json.loads(c["config"] or "{}").get("template_prefixes")}
    snap = dict(_cfg(w))
    snap["notified"] = []
    snap["template_prefixes"] = [t for t in (templates or []) if t] or None
    cid = w.store.start_campaign(snap)
    focus = f" Templates: {', '.join(snap['template_prefixes'])}*." if snap["template_prefixes"] else ""
    notify.send(w.cfg, f"alphaflow: campaign #{cid} started. Target {snap.get('target_candidates')} alphas, "
                       f"max {snap.get('max_hours')} h / {snap.get('max_jobs')} jobs.{focus}")
    return {"campaign": cid, "already_active": False, "template_prefixes": snap["template_prefixes"]}


def _in_focus(template: str | None, focus: list[str] | None) -> bool:
    if not focus:
        return True
    tpls = [x.strip() for x in (template or "").split(",") if x.strip()]
    return bool(tpls) and all(any(t.startswith(f) for f in focus) for t in tpls)


def _campaign_sets(w, cid: int, where: str = "1=1", args=()):
    return w.store.db.execute(
        "SELECT s.*, i.meta, i.remote_id, i.platform, i.status AS idea_status, i.id AS iid, i.template, i.xml, "
        "i.sentence, i.start_date, i.sim_interval, i.mutation AS idea_mutation "
        f"FROM sets s JOIN ideas i ON i.id=s.idea_id WHERE i.campaign_id=? AND {where}", [cid, *args]).fetchall()


def _jobs_used(w, cid: int) -> int:
    return w.store.db.execute(
        "SELECT COUNT(*) FROM ideas WHERE campaign_id=? AND (launched_at IS NOT NULL OR "
        "(platform='bitalgo' AND remote_id IS NOT NULL))", [cid]).fetchone()[0]


def _near_misses(w, cid: int, limit: int = 8) -> list[dict]:
    rows = w.store.db.execute(
        "SELECT s.*, i.meta, i.remote_id, i.platform, i.id AS iid, i.template, i.xml, i.sentence, i.start_date, "
        "i.sim_interval FROM sets s JOIN ideas i ON i.id=s.idea_id "
        "WHERE i.platform='bitmeta' AND i.status='done' AND s.candidate=0 AND s.score IS NOT NULL "
        "ORDER BY s.score ASC, s.id DESC").fetchall()
    out = []
    cap = _cfg(w).get("max_auto_per_lineage", 4)
    root_count: dict[int, int] = {}
    focus = w.campaign_focus()
    for r in rows:
        if not _in_focus(r["template"], focus):
            continue
        extra = json.loads(r["extra"] or "{}")
        gaps = extra.get("gaps") or {}
        reasons = json.loads(r["reasons"] or "[]")
        gap = max(gaps, key=gaps.get) if gaps else None
        strat = mutate.strategy_for(gap, reasons)
        if gap is None and strat is None and any("neighbour" in x for x in reasons):
            strat = "sweep"
        # skip exhausted work: lineage at its automatic-child cap, or this mutation already made
        root = _lineage_root(w, r["iid"])
        if root not in root_count:
            root_count[root] = _lineage_auto_count(w, root)
        if strat and (root_count[root] >= cap or _already_mutated(w, r["iid"], r["set_key"], strat)):
            continue
        if strat is None and any("robustness not tested" in x for x in reasons):
            continue
        out.append({"set_id": r["id"], "idea_id": r["iid"], "meta": r["meta"], "idea": r["remote_id"],
                    "set": r["set_key"], "params": json.loads(r["params"] or "{}"), "score": r["score"],
                    "gaps": gaps, "reasons": reasons, "strategy": strat, "_row": r})
        if len(out) >= limit:
            break
    return out


def _already_mutated(w, idea_id: int, set_key: str, strategy: str) -> bool:
    """One child per parent idea and strategy: sibling sets differ by one value and usually give the same
    sweep, except robustness probes, which are specific to the set."""
    if strategy == "robust_probe":
        return w.store.db.execute("SELECT 1 FROM ideas WHERE parent_id=? AND parent_set=? AND mutation=?",
                                  [idea_id, set_key, strategy]).fetchone() is not None
    return w.store.db.execute("SELECT 1 FROM ideas WHERE parent_id=? AND mutation=?",
                              [idea_id, strategy]).fetchone() is not None


def _lineage_root(w, idea_id: int) -> int:
    seen = set()
    while idea_id and idea_id not in seen:
        seen.add(idea_id)
        r = w.store.db.execute("SELECT parent_id FROM ideas WHERE id=?", [idea_id]).fetchone()
        if not r or not r["parent_id"]:
            return idea_id
        idea_id = r["parent_id"]
    return idea_id


def _lineage_auto_count(w, root: int) -> int:
    n = 0
    for r in w.store.db.execute("SELECT id FROM ideas WHERE parent_id IS NOT NULL AND mutation<>'claude'"):
        if _lineage_root(w, r["id"]) == root:
            n += 1
    return n


def _auto_mutate(w, cid: int) -> list[str]:
    n = _cfg(w).get("auto_mutations_per_round", 2)
    made, used_parents = [], set()
    inbox = resolve(w.cfg, w.cfg["inbox_dir"])
    for nm in _near_misses(w, cid, limit=60):   # wide: capped lineages are skipped below
        if len(made) >= n:
            break
        if nm["score"] > _cfg(w).get("max_score_to_mutate", MAX_SCORE_TO_MUTATE) or not nm["strategy"]:
            continue
        if _already_mutated(w, nm["idea_id"], nm["set"], nm["strategy"]):
            continue
        if nm["strategy"] != "robust_probe":
            if nm["idea_id"] in used_parents:
                continue
            # an idea that already has a passing set: more sweeps only make near-duplicates of it
            if w.store.db.execute("SELECT 1 FROM sets WHERE idea_id=? AND candidate=1", [nm["idea_id"]]).fetchone():
                continue
            # a child that did not beat its parent is a plateau: do not mutate it again
            prow = w.store.db.execute("SELECT parent_id, mutation FROM ideas WHERE id=?", [nm["idea_id"]]).fetchone()
            if prow and prow["parent_id"] and prow["mutation"] != "claude" and not _idea_progress(w, nm["idea_id"]):
                continue
        # a lineage that has had this many automatic children without passing is a plateau: leave it to Claude
        if _lineage_auto_count(w, _lineage_root(w, nm["idea_id"])) >= _cfg(w).get("max_auto_per_lineage", 4):
            continue
        r = nm["_row"]
        base = mutate.materialize(r["xml"], nm["params"])
        child = mutate.apply(base, nm["strategy"], w.cfg["bitmeta"]["max_sets_per_job"])
        if not child:
            continue
        parent = {"id": r["iid"], "platform": "bitmeta", "template": (r["template"] or "").split(",")[0] or None,
                  "meta": r["meta"] if r["meta"].startswith(w.cfg["meta_prefix"]) else f"{w.cfg['meta_prefix']}{r['meta']}"[:64],
                  "sentence": r["sentence"], "start_date": r["start_date"], "sim_interval": r["sim_interval"]}
        # sweeping around two neighbouring sets can yield the same XML: skip children already run
        if w.store.db.execute("SELECT 1 FROM ideas WHERE platform='bitmeta' AND meta=? AND xml_hash=?",
                              [parent["meta"], xml_hash(child.strip())]).fetchone():
            continue
        p = mutate.write_child(inbox, parent, nm["set"], nm["strategy"], child)
        made.append(p.name)
        used_parents.add(nm["idea_id"])
    return made


def _best_score(w, idea_id: int) -> float | None:
    r = w.store.db.execute("SELECT MIN(score) FROM sets WHERE idea_id=?", [idea_id]).fetchone()
    return r[0] if r else None


def _idea_progress(w, idea_id: int) -> bool:
    """A finished idea counts as progress if it beats its parent (refinement worked) or, with no parent,
    opens a promising new direction (best near-miss score <= 0.5)."""
    best = _best_score(w, idea_id)
    if best is None:
        return False
    row = w.store.db.execute("SELECT parent_id FROM ideas WHERE id=?", [idea_id]).fetchone()
    if row and row["parent_id"]:
        pb = _best_score(w, row["parent_id"])
        return pb is not None and best < pb - 0.005
    return best <= 0.5


def step(w, bitalgo: bool = True) -> dict:
    c = w.store.active_campaign()
    if not c:
        return {"error": "no active campaign; run `campaign start` first", "stop": True}
    cid, cc = c["id"], _cfg(w)
    snap = json.loads(c["config"] or "{}")
    done_ids_before = {r[0] for r in w.store.db.execute(
        "SELECT id FROM ideas WHERE campaign_id=? AND status IN ('done','failed')", [cid])}
    done_before = len(done_ids_before)
    budget_left = _jobs_used(w, cid) < cc.get("max_jobs", 40)

    w.run_once(bitalgo=bitalgo, launch=budget_left)
    made = _auto_mutate(w, cid) if budget_left else []
    if made:
        w.ingest_inbox()
        if _jobs_used(w, cid) < cc.get("max_jobs", 40):
            w.launch_bitmeta()

    # progress
    cands = _campaign_sets(w, cid, "s.candidate=1")
    distinct = [r for r in cands if r["distinct_ok"]]
    scores = [r["score"] for r in _campaign_sets(w, cid, "s.score IS NOT NULL")]
    best = min(scores) if scores else None
    done_after = w.store.db.execute("SELECT COUNT(*) FROM ideas WHERE campaign_id=? AND status IN ('done','failed')",
                                    [cid]).fetchone()[0]
    rwp = c["rounds_without_progress"] or 0
    if done_after > done_before:   # only rounds that produced results count toward "no progress"
        improved = best is not None and (c["best_score"] is None or best < c["best_score"] - 1e-6)
        finished = [r[0] for r in w.store.db.execute(
            "SELECT id FROM ideas WHERE campaign_id=? AND status IN ('done','failed')", [cid])
            if r[0] not in done_ids_before]
        improved = improved or any(_idea_progress(w, iid) for iid in finished)
        new_cand = any(r["id"] not in snap.get("notified", []) for r in distinct)
        rwp = 0 if (improved or new_cand) else rwp + 1
    w.store.update_campaign(cid, rounds=(c["rounds"] or 0) + 1, rounds_without_progress=rwp,
                            best_score=best if best is not None else c["best_score"])

    # notify new distinct candidates
    for r in distinct:
        if r["id"] in snap.get("notified", []):
            continue
        tot = (json.loads(r["metrics"] or "{}").get("Total") or {})
        notify.send(w.cfg, f"alphaflow: NEW submittable alpha (set_id {r['id']})\n{r['platform']} {r['meta'] or ''} "
                           f"{r['remote_id']} set {r['set_key']}\nsharpe {tot.get('sharpe')} IR {tot.get('ir')} "
                           f"corr {r['corr_pool']}\nReview: reports/candidates.md · submit: alphaflow approve {r['id']}")
        snap.setdefault("notified", []).append(r["id"])
    w.store.update_campaign(cid, config=json.dumps(snap))

    # stop conditions
    hours = (time.time() - c["started_at"]) / 3600
    used = _jobs_used(w, cid)
    running = w.store.db.execute("SELECT COUNT(*) FROM ideas WHERE campaign_id=? AND status IN ('queued','running','corr_wait')",
                                 [cid]).fetchone()[0]
    reason = None
    if len(distinct) >= cc.get("target_candidates", 5):
        reason = f"target reached: {len(distinct)} distinct submittable alphas"
    elif hours >= cc.get("max_hours", 6):
        reason = f"time budget reached ({hours:.1f} h)"
    elif used >= cc.get("max_jobs", 40) and running == 0:
        reason = f"job budget reached ({used} jobs)"
    elif rwp >= cc.get("max_rounds_without_progress", 5):
        reason = f"no progress for {rwp} rounds with results"
    write_reports(w.store, resolve(w.cfg, w.cfg["reports_dir"]))
    final_path = None
    if reason:
        w.store.update_campaign(cid, status="done", ended_at=time.time(), stop_reason=reason)
        try:
            from . import final
            final_path = str(final.build(w, campaign_id=cid, stop_reason=reason))
        except Exception as e:   # the summary file must never break the stop itself
            log.warning("final alphas file failed: %s", e)
        notify.send(w.cfg, f"alphaflow: campaign #{cid} stopped: {reason}. {len(distinct)} distinct alpha(s), "
                           f"{used} jobs, {hours:.1f} h. Nothing was submitted; see reports/final_alphas.md.")

    nms = _near_misses(w, cid, limit=6)
    return {
        "campaign": cid, "template_prefixes": snap.get("template_prefixes"), "stop": bool(reason), "stop_reason": reason, "final_alphas_file": final_path,
        "hours": round(hours, 2), "jobs_used": used, "jobs_max": cc.get("max_jobs"),
        "in_flight": running, "rounds": (c["rounds"] or 0) + 1, "rounds_without_progress": rwp,
        "distinct_candidates": [{"set_id": r["id"], "meta": r["meta"], "idea": r["remote_id"], "set": r["set_key"],
                                 "corr_pool": r["corr_pool"]} for r in distinct],
        "target": cc.get("target_candidates"), "best_score": best,
        "auto_mutations_queued": made,
        "near_misses": [{k: v for k, v in nm.items() if k != "_row"} for nm in nms],
        "needs_claude": [{"set_id": nm["set_id"], "meta": nm["meta"], "idea": nm["idea"], "set": nm["set"],
                          "gaps": nm["gaps"], "reasons": nm["reasons"]} for nm in nms if not nm["strategy"]],
    }


def stop(w, reason: str = "stopped by user") -> dict:
    c = w.store.active_campaign()
    if not c:
        return {"stopped": None}
    w.store.update_campaign(c["id"], status="done", ended_at=time.time(), stop_reason=reason)
    from . import final
    return {"stopped": c["id"], "reason": reason,
            "final_alphas_file": str(final.build(w, campaign_id=c["id"], stop_reason=reason))}


def status(w) -> dict:
    c = w.store.active_campaign() or w.store.db.execute("SELECT * FROM campaigns ORDER BY id DESC LIMIT 1").fetchone()
    if not c:
        return {"campaign": None}
    return {"campaign": c["id"], "status": c["status"], "stop_reason": c["stop_reason"],
            "template_prefixes": json.loads(c["config"] or "{}").get("template_prefixes"),
            "hours": round(((c["ended_at"] or time.time()) - c["started_at"]) / 3600, 2),
            "jobs_used": _jobs_used(w, c["id"]), "rounds": c["rounds"],
            "rounds_without_progress": c["rounds_without_progress"], "best_score": c["best_score"],
            "distinct_candidates": len(_campaign_sets(w, c["id"], "s.candidate=1 AND s.distinct_ok=1"))}
