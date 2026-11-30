"""Pure-alpha search campaign. Same round as alphaflow's campaign (collect, launch, auto-mutate near misses,
progress, stop rules, no-progress decision point), using alphaflow's helpers, with purealpha's own messages
and final file."""
from __future__ import annotations

import json
import time

from alphaflow import campaign as af
from alphaflow import notify
from alphaflow.config import resolve

from . import final
from .report import write_reports


def start(w) -> dict:
    c = w.store.active_campaign()
    if c:
        return {"campaign": c["id"], "already_active": True}
    snap = dict(af._cfg(w))
    snap["notified"] = []
    cid = w.store.start_campaign(snap)
    notify.send(w.cfg, f"purealpha: campaign #{cid} started. Target {snap.get('target_candidates')} pure alphas, "
                       f"max {snap.get('max_hours')} h / {snap.get('max_jobs')} jobs.")
    return {"campaign": cid, "already_active": False}


def _limits(w, snap: dict) -> dict:
    """purealpha.yaml campaign limits, with this campaign's own overrides (`campaign set`) on top.
    An override of null switches that stop rule off."""
    cc = dict(af._cfg(w))
    cc.update(snap.get("overrides") or {})
    return cc


def set_overrides(w, pairs: list[str]) -> dict:
    """`campaign set key=value ...` for the active campaign only; value `none` turns a stop rule off."""
    c = w.store.active_campaign()
    if not c:
        return {"error": "no active campaign"}
    snap = json.loads(c["config"] or "{}")
    ov = snap.setdefault("overrides", {})
    for p in pairs:
        k, _, v = p.partition("=")
        v = v.strip()
        ov[k.strip()] = None if v.lower() in ("none", "null", "off", "") else (float(v) if "." in v else int(v))
    w.store.update_campaign(c["id"], config=json.dumps(snap))
    return {"campaign": c["id"], "overrides": ov}


_hit = af._hit


def decide(w, choice: str, reason: str, drop: list[int] | None = None) -> dict:
    """Keep developing the stalled direction (continue) or drop it and try another (pivot)."""
    return af.decide(w, choice, reason, drop, label="purealpha")


def step(w) -> dict:
    c = w.store.active_campaign()
    if not c:
        return {"error": "no active campaign; run `campaign start` first", "stop": True}
    cid = c["id"]
    snap = json.loads(c["config"] or "{}")
    cc = _limits(w, snap)
    max_jobs = cc.get("max_jobs", 40)
    done_ids_before = {r[0] for r in w.store.db.execute(
        "SELECT id FROM ideas WHERE campaign_id=? AND status IN ('done','failed')", [cid])}
    budget_left = max_jobs is None or af._jobs_used(w, cid) < max_jobs

    w.run_once(launch=budget_left)
    # while a keep-or-drop decision is pending, do not spend jobs refining the stalled direction
    made = af._auto_mutate(w, cid) if budget_left and not snap.get("decision_pending") else []
    if made:
        w.ingest_inbox()
        if max_jobs is None or af._jobs_used(w, cid) < max_jobs:
            w.launch_bitmeta()

    cands = af._campaign_sets(w, cid, "s.candidate=1")
    distinct = [r for r in cands if r["distinct_ok"]]
    scores = [r["score"] for r in af._campaign_sets(w, cid, "s.score IS NOT NULL")]
    best = min(scores) if scores else None
    finished = [r[0] for r in w.store.db.execute(
        "SELECT id FROM ideas WHERE campaign_id=? AND status IN ('done','failed')", [cid]) if r[0] not in done_ids_before]
    rwp = c["rounds_without_progress"] or 0
    if finished:   # only rounds that produced results count toward "no progress"
        improved = best is not None and (c["best_score"] is None or best < c["best_score"] - 1e-6)
        improved = improved or any(af._idea_progress(w, iid) for iid in finished)
        new_cand = any(r["id"] not in snap.get("notified", []) for r in distinct)
        rwp = 0 if (improved or new_cand) else rwp + 1
        af.track_stall(snap, finished, improved or new_cand)
    w.store.update_campaign(cid, rounds=(c["rounds"] or 0) + 1, rounds_without_progress=rwp,
                            best_score=best if best is not None else c["best_score"])

    for r in distinct:
        if r["id"] in snap.get("notified", []):
            continue
        tot = (json.loads(r["metrics"] or "{}").get("Total") or {})
        notify.send(w.cfg, f"purealpha: NEW submittable pure alpha (set_id {r['id']})\n{r['meta']} {r['remote_id']} "
                           f"set {r['set_key']}\nsharpe {tot.get('sharpe')} IR {tot.get('ir')} corr {r['corr_pool']}\n"
                           f"Review: reports/pure/candidates.md · submit on the BitMeta web page")
        snap.setdefault("notified", []).append(r["id"])
    w.store.update_campaign(cid, config=json.dumps(snap))

    hours = (time.time() - c["started_at"]) / 3600
    used = af._jobs_used(w, cid)
    running = w.store.db.execute("SELECT COUNT(*) FROM ideas WHERE campaign_id=? AND status IN "
                                 "('queued','running','corr_wait')", [cid]).fetchone()[0]
    reason = None
    if _hit(len(distinct), cc.get("target_candidates", 5)):
        reason = f"target reached: {len(distinct)} distinct submittable pure alphas"
    elif _hit(hours, cc.get("max_hours", 6)):
        reason = f"time budget reached ({hours:.1f} h)"
    elif _hit(used, max_jobs) and running == 0:
        reason = f"job budget reached ({used} jobs)"
    else:
        reason = af.no_progress_rule(w, cid, snap, cc, rwp, "purealpha")
    w.store.update_campaign(cid, config=json.dumps(snap))
    write_reports(w.store, resolve(w.cfg, w.cfg["reports_dir"]))
    final_path = None
    if reason:
        w.store.update_campaign(cid, status="done", ended_at=time.time(), stop_reason=reason)
        final_path = str(final.build(w, campaign_id=cid, stop_reason=reason))
        notify.send(w.cfg, f"purealpha: campaign #{cid} stopped: {reason}. {len(distinct)} distinct pure alpha(s), "
                           f"{used} jobs, {hours:.1f} h. Nothing was submitted; see reports/pure/final_pure_alphas.md.")

    nms = af._near_misses(w, cid, limit=6)
    return {
        "campaign": cid, "stop": bool(reason), "stop_reason": reason, "final_alphas_file": final_path,
        "hours": round(hours, 2), "jobs_used": used, "jobs_max": max_jobs, "overrides": snap.get("overrides"), "in_flight": running,
        "rounds": (c["rounds"] or 0) + 1, "rounds_without_progress": rwp,
        "decision_needed": bool(snap.get("decision_pending")) and not reason,
        "stall_directions": af.stall_directions(w, snap) if snap.get("decision_pending") and not reason else [],
        "abandoned_roots": snap.get("abandoned_roots") or [],
        "distinct_candidates": [{"set_id": r["id"], "meta": r["meta"], "idea": r["remote_id"], "set": r["set_key"],
                                 "corr_pool": r["corr_pool"]} for r in distinct],
        "target": cc.get("target_candidates"), "best_score": best, "auto_mutations_queued": made,
        "near_misses": [{k: v for k, v in nm.items() if k != "_row"} for nm in nms],
        "needs_claude": [{"set_id": nm["set_id"], "meta": nm["meta"], "idea": nm["idea"], "set": nm["set"],
                          "gaps": nm["gaps"], "reasons": nm["reasons"]} for nm in nms if not nm["strategy"]],
    }


def stop(w, reason: str = "stopped by user") -> dict:
    c = w.store.active_campaign()
    if not c:
        return {"stopped": None}
    w.store.update_campaign(c["id"], status="done", ended_at=time.time(), stop_reason=reason)
    return {"stopped": c["id"], "reason": reason,
            "final_alphas_file": str(final.build(w, campaign_id=c["id"], stop_reason=reason))}


def status(w) -> dict:
    s = af.status(w)
    s.pop("template_prefixes", None)
    return s
