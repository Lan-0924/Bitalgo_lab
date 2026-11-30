"""purealpha CLI: BitMeta pure-alpha ideas (combiner "alpha"). Never submits.

  python -m purealpha.cli run [--once] [--interval 120]    pipeline pass(es) over inbox_pure/
  python -m purealpha.cli status [--json]                  recent ideas, best sets, candidates
  python -m purealpha.cli show <idea_id> [...]             every set of these ideas with metrics and reasons
  python -m purealpha.cli report                           reports/pure/candidates.md + status.json
  python -m purealpha.cli datasets [--group G] [--grep S]  datanames usable in load_data_resample
  python -m purealpha.cli requeue <idea_id>                run a failed idea again
  python -m purealpha.cli import <meta> <ideaN|selectN>    evaluate a pure alpha made on the web (read-only)
  python -m purealpha.cli campaign start|step|status|stop  search until the target or a budget is reached
  python -m purealpha.cli campaign set k=v ...            limits for the active campaign only (v=none: rule off)
  python -m purealpha.cli campaign decide continue|pivot --reason "..." [--drop ID ...]  no-progress decision point
  python -m purealpha.cli final                            reports/pure/final_pure_alphas.md

Submitting is not part of this tool: submit a candidate on the BitMeta web page.
"""
from __future__ import annotations

import argparse
import json
import logging
import sys
import time

from alphaflow.config import ROOT, load_config, resolve
from alphaflow.report import status

from .report import write_reports
from .worker import PureWorker

DEFAULT_CONFIG = ROOT / "purealpha.yaml"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="purealpha")
    ap.add_argument("--config", default=str(DEFAULT_CONFIG))
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run"); r.add_argument("--once", action="store_true"); r.add_argument("--interval", type=int, default=120)
    s = sub.add_parser("status"); s.add_argument("--json", action="store_true")
    sh = sub.add_parser("show"); sh.add_argument("idea_ids", type=int, nargs="+")
    sub.add_parser("report")
    ds = sub.add_parser("datasets"); ds.add_argument("--group"); ds.add_argument("--grep")
    q = sub.add_parser("requeue"); q.add_argument("idea_id", type=int)
    im = sub.add_parser("import"); im.add_argument("meta"); im.add_argument("idea")
    cp = sub.add_parser("campaign"); cp.add_argument("action", choices=["start", "step", "status", "stop", "set", "decide"])
    cp.add_argument("pairs", nargs="*", help="set: key=value overrides for the active campaign (value none = rule off); "
                                             "decide: continue|pivot")
    cp.add_argument("--reason", help="decide only: why the direction is kept or dropped")
    cp.add_argument("--drop", type=int, nargs="*", help="decide pivot only: idea ids whose lineages are dropped "
                                                         "(default: every lineage of the no-progress streak)")
    sub.add_parser("final")
    args = ap.parse_args(argv)

    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    logging.getLogger("httpx").setLevel(logging.WARNING)
    cfg = load_config(args.config)
    w = PureWorker(cfg)
    reports = resolve(cfg, cfg["reports_dir"])

    if args.cmd == "run":
        while True:
            w.run_once()
            write_reports(w.store, reports)
            if args.once:
                break
            if not any(i["status"] in ("queued", "running", "corr_wait") for i in w.store.ideas()):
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
                print(f"#{i['id']:>3} {i['meta'] or '':24} {i['remote'] or '':10} {i['status']:9} sets={i['n_sets']:>2} "
                      f"pass={i['n_pass']} best sharpe={b.get('sharpe')} ir={b.get('ir')} corr={b.get('corr_pool')} "
                      f"{('ERR ' + i['error'][:100]) if i['error'] else ''}")
        return 0

    if args.cmd == "show":
        for iid in args.idea_ids:
            idea = w.store.idea(iid)
            if not idea:
                print(f"idea {iid}: not found"); continue
            print(f"idea {iid} {idea['meta']} {idea['remote_id']} {idea['status']} {idea['title'] or ''} "
                  f"{('ERR ' + idea['error']) if idea['error'] else ''}")
            for s in w.store.sets_for(iid):
                m = json.loads(s["metrics"] or "{}"); t = m.get("Total") or {}
                print(f"  set_id {s['id']} set {s['set_key']} {s['params']}  sharpe {t.get('sharpe')} ir {t.get('ir')} "
                      f"mrgn {t.get('mrgn')} IS {(m.get('IS') or {}).get('sharpe')} sOS {(m.get('semiOS') or {}).get('sharpe')} "
                      f"n {t.get('nlong')}/{t.get('nshort')} corr {s['corr_pool']} cand {s['candidate']} "
                      f"distinct {s['distinct_ok']} {json.loads(s['reasons'] or '[]')[:2]}")
        return 0

    if args.cmd == "report":
        print(write_reports(w.store, reports))
        return 0

    if args.cmd == "datasets":
        d = json.loads((ROOT / "knowledge" / "bitmeta" / "datasets.json").read_text(encoding="utf-8"))
        for x in d.get("more", []):
            if args.group and (x.get("group") or "").lower() != args.group.lower():
                continue
            names = x.get("datanames") or []
            if args.grep:
                g = args.grep.lower()
                if g not in x["id"].lower() and g not in (x.get("about") or "").lower() and not any(g in n.lower() for n in names):
                    continue
            print(f"{x['id']}  [{x.get('group')}]  from {x.get('first')}  {x.get('about') or ''}")
            for n in names:
                print(f"    {n}")
        print("\n(read a _5m dataname with: <Node type=\"load_data_resample\" in=\"<dataname>\" intervalTime=\"300000\" "
              "window=\"12\" resample_type=\"resample_last_valid\" delay=\"1\" out=\"x\"/>; "
              "refresh the list with `python -m alphaflow.cli sync-docs`)")
        return 0

    if args.cmd == "requeue":
        w.store.update_idea(args.idea_id, status="queued", error=None, remote_id=None)
        print(f"idea {args.idea_id} queued again")
        return 0

    if args.cmd == "import":
        sel = args.idea.replace("idea", "select", 1) if args.idea.startswith("idea") else args.idea
        iid = w.import_bitmeta(args.meta, sel)
        w._eth_bar()
        for s in w.store.sets_for(iid):
            print(f"set_id {s['id']}  set {s['set_key']}  {s['verdict']:4}  corr={s['corr_pool']}  {s['reasons']}")
        write_reports(w.store, reports)
        return 0

    if args.cmd == "campaign":
        from . import campaign
        if args.action == "set":
            print(json.dumps(campaign.set_overrides(w, args.pairs), indent=1))
            return 0
        if args.action == "decide":
            choice = args.pairs[0] if args.pairs else ""
            print(json.dumps(campaign.decide(w, choice, args.reason or "", args.drop), indent=1, ensure_ascii=False))
            return 0
        fn = {"start": campaign.start, "step": campaign.step, "status": campaign.status, "stop": campaign.stop}[args.action]
        print(json.dumps(fn(w), indent=1, ensure_ascii=False, default=str))
        return 0

    if args.cmd == "final":
        from . import final
        print(final.build(w))
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
