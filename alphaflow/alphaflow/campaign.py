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

log = logging.getLogger("alphaflow")

MAX_SCORE_TO_MUTATE = 3.0   # beyond this a set is not a near miss


def _cfg(w) -> dict:
    return w.cfg.get("campaign") or {}


def start(w) -> dict:
    c = w.store.active_campaign()
    if c:
        return {"campaign": c["id"], "already_active": True}
    snap = dict(_cfg(w))
    snap["notified"] = []
    cid = w.store.start_campaign(snap)
    notify.send(w.cfg, f"alphaflow: campaign #{cid} started. Target {snap.get('target_candidates')} alphas, "
                       f"max {snap.get('max_hours')} h / {snap.get('max_jobs')} jobs.")
    return {"campaign": cid, "already_active": False}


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
        "ORDER BY s.score ASC, s.id DESC LIMIT ?", [limit * 3]).fetchall()
    out = []
    for r in rows:
        extra = json.loads(r["extra"] or "{}")
        gaps = extra.get("gaps") or {}
        reasons = json.loads(r["reasons"] or "[]")
        gap = max(gaps, key=gaps.get) if gaps else None
        strat = mutate.strategy_for(gap, reasons)
        if gap is None and strat is None and any("neighbour" in x for x in reasons):
            strat = "sweep"
        out.append({"set_id": r["id"], "idea_id": r["iid"], "meta": r["meta"], "idea": r["remote_id"],
                    "set": r["set_key"], "params": json.loads(r["params"] or "{}"), "score": r["score"],
                    "gaps": gaps, "reasons": reasons, "strategy": strat, "_row": r})
        if len(out) >= limit:
            break
    return out


def _already_mutated(w, idea_id: int, set_key: str, strategy: str) -> bool:
    return w.store.db.execute("SELECT 1 FROM ideas WHERE parent_id=? AND parent_set=? AND mutation=?",
                              [idea_id, set_key, strategy]).fetchone() is not None


def _auto_mutate(w, cid: int) -> list[str]:
    n = _cfg(w).get("auto_mutations_per_round", 2)
    made = []
    inbox = resolve(w.cfg, w.cfg["inbox_dir"])
    for nm in _near_misses(w, cid, limit=12):
        if len(made) >= n:
            break
        if nm["score"] > MAX_SCORE_TO_MUTATE or not nm["strategy"]:
            continue
        if _already_mutated(w, nm["idea_id"], nm["set"], nm["strategy"]):
            continue
        r = nm["_row"]
        base = mutate.materialize(r["xml"], nm["params"])
        child = mutate.apply(base, nm["strategy"], w.cfg["bitmeta"]["max_sets_per_job"])
        if not child:
            continue
        parent = {"id": r["iid"], "platform": "bitmeta", "template": (r["template"] or "").split(",")[0] or None,
                  "meta": r["meta"] if r["meta"].startswith(w.cfg["meta_prefix"]) else f"{w.cfg['meta_prefix']}{r['meta']}"[:64],
                  "sentence": r["sentence"], "start_date": r["start_date"], "sim_interval": r["sim_interval"]}
        p = mutate.write_child(inbox, parent, nm["set"], nm["strategy"], child)
        made.append(p.name)
    return made


def step(w, bitalgo: bool = True) -> dict:
    c = w.store.active_campaign()
    if not c:
        return {"error": "no active campaign; run `campaign start` first", "stop": True}
    cid, cc = c["id"], _cfg(w)
    snap = json.loads(c["config"] or "{}")
    done_before = w.store.db.execute("SELECT COUNT(*) FROM ideas WHERE campaign_id=? AND status IN ('done','failed')",
                                     [cid]).fetchone()[0]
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
    if reason:
        w.store.update_campaign(cid, status="done", ended_at=time.time(), stop_reason=reason)
        notify.send(w.cfg, f"alphaflow: campaign #{cid} stopped: {reason}. {len(distinct)} distinct alpha(s), "
                           f"{used} jobs, {hours:.1f} h. Nothing was submitted; see reports/candidates.md.")

    nms = _near_misses(w, cid, limit=6)
    return {
        "campaign": cid, "stop": bool(reason), "stop_reason": reason,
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
    return {"stopped": c["id"], "reason": reason}


def status(w) -> dict:
    c = w.store.active_campaign() or w.store.db.execute("SELECT * FROM campaigns ORDER BY id DESC LIMIT 1").fetchone()
    if not c:
        return {"campaign": None}
    return {"campaign": c["id"], "status": c["status"], "stop_reason": c["stop_reason"],
            "hours": round(((c["ended_at"] or time.time()) - c["started_at"]) / 3600, 2),
            "jobs_used": _jobs_used(w, c["id"]), "rounds": c["rounds"],
            "rounds_without_progress": c["rounds_without_progress"], "best_score": c["best_score"],
            "distinct_candidates": len(_campaign_sets(w, c["id"], "s.candidate=1 AND s.distinct_ok=1"))}
