"""alphaflow CLI.

  alphaflow run [--once] [--no-bitalgo] [--interval 120]   pipeline pass(es); never submits
  alphaflow status [--json]                                recent ideas, best sets, candidates
  alphaflow report                                         reports/candidates.md + status.json
  alphaflow sync-docs                                      platform docs/templates/datasets -> knowledge/
  alphaflow templates                                      BitMeta templates (id, version)
  alphaflow requeue <idea_id>                              run a failed idea again
  alphaflow approve <set_id>                               the ONLY submit path; asks for confirmation
"""
from __future__ import annotations

import argparse
import json
import logging
import sys
import time

from .config import load_config, resolve
from .report import status, write_reports
from .worker import Worker


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="alphaflow")
    ap.add_argument("--config")
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run"); r.add_argument("--once", action="store_true"); r.add_argument("--no-bitalgo", action="store_true")
    r.add_argument("--interval", type=int, default=120)
    s = sub.add_parser("status"); s.add_argument("--json", action="store_true")
    sub.add_parser("report")
    sub.add_parser("sync-docs")
    sub.add_parser("templates")
    a = sub.add_parser("approve"); a.add_argument("set_id", type=int)
    q = sub.add_parser("requeue"); q.add_argument("idea_id", type=int)
    args = ap.parse_args(argv)

    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    logging.getLogger("httpx").setLevel(logging.WARNING)
    cfg = load_config(args.config)
    w = Worker(cfg)

    if args.cmd == "run":
        while True:
            w.run_once(bitalgo=not args.no_bitalgo)
            write_reports(w.store, resolve(cfg, cfg["reports_dir"]))
            if args.once:
                break
            busy = any(i["status"] in ("queued", "running", "corr_wait") for i in w.store.ideas())
            if not busy:
                logging.info("nothing queued or running; exiting")
                break
            time.sleep(args.interval)
        return 0

    if args.cmd == "status":
        st = status(w.store)
        if args.json:
            print(json.dumps(st, indent=1, ensure_ascii=False))
        else:
            print(f"{st['time']}  counts={st['counts']}  candidates={len(st['candidates'])}")
            for i in st["recent"]:
                b = i["best"] or {}
                print(f"#{i['id']:>3} {i['platform']:7} {i['meta'] or '':28} {i['remote'] or '':10} {i['status']:9} "
                      f"sets={i['n_sets']:>2} pass={i['n_pass']} best sharpe={b.get('sharpe')} ir={b.get('ir')} "
                      f"corr={b.get('corr_pool')} {('ERR ' + i['error'][:80]) if i['error'] else ''}")
        return 0

    if args.cmd == "report":
        print(write_reports(w.store, resolve(cfg, cfg["reports_dir"])))
        return 0

    if args.cmd == "templates":
        for t in w.bm.templates():
            print(f"{t['id']:40} v{t['version']:8} {t.get('name')}")
        return 0

    if args.cmd == "sync-docs":
        from .docs import sync_docs
        sync_docs(w)
        return 0

    if args.cmd == "requeue":
        w.store.update_idea(args.idea_id, status="queued", error=None, remote_id=None)
        print(f"idea {args.idea_id} queued again")
        return 0

    if args.cmd == "approve":
        return approve(w, args.set_id)
    return 1


def approve(w: Worker, set_id: int) -> int:
    row = w.store.set_row(set_id)
    if not row or not row["candidate"]:
        print("not a candidate set"); return 1
    if row["submitted"]:
        print("already submitted"); return 1
    print(f"About to SUBMIT (irreversible): {row['platform']} {row['meta'] or ''} {row['remote_id']} set {row['set_key']}")
    if row["platform"] == "bitmeta":
        # re-check corr right before submitting
        saved = (w.bm.corr_saved(row["meta"], row["remote_id"]) or {}).get("sets", {}).get(row["set_key"]) or {}
        pool = max((x["corr"] for x in saved.get("top", [])), default=None)
        print(f"current pool corr: {pool}")
        if pool is None or pool >= w.cfg["bitmeta"]["criteria"]["pool_corr_max"]:
            print("pool corr missing or too high now; aborting"); return 1
    if input("Type SUBMIT to confirm: ").strip() != "SUBMIT":
        print("aborted"); return 1
    if row["platform"] == "bitmeta":
        res = w.bm.submit(row["meta"], row["remote_id"], int(row["set_key"]))
    else:
        extra = json.loads(row["extra"] or "{}")
        if not extra.get("config_path"):
            print("no config_path recorded for this alpha; submit it from the web page"); return 1
        res = w.ba.submit_idea(row["set_key"], extra["config_path"])
    w.store.db.execute("UPDATE sets SET submitted=1 WHERE id=?", [set_id]); w.store.db.commit()
    print("submitted:", json.dumps(res)[:500] if res else "ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
