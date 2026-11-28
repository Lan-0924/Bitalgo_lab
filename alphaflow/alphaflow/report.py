"""Status (JSON for the /loop prompt) and the candidates report for human review."""
from __future__ import annotations

import json
import time
from pathlib import Path

from .store import Store


def _j(v):
    return json.loads(v) if isinstance(v, str) and v else (v or {})


def status(store: Store, recent: int = 40) -> dict:
    ideas = store.db.execute("SELECT * FROM ideas ORDER BY id DESC LIMIT ?", [recent]).fetchall()
    out = []
    for i in ideas:
        sets = store.sets_for(i["id"])
        best = None
        for s in sets:
            m = _j(s["metrics"])
            tot = m.get("Total", m)  # bitmeta rows vs bitalgo summary
            sharpe = tot.get("sharpe") if isinstance(tot, dict) else None
            if sharpe is not None and (best is None or sharpe > best["sharpe"]):
                best = {"set": s["set_key"], "params": _j(s["params"]), "sharpe": sharpe, "ir": tot.get("ir"),
                        "mrgn": tot.get("mrgn"), "tvr": tot.get("tvr"),
                        "is_sharpe": (m.get("IS") or {}).get("sharpe"),
                        "semios_sharpe": (m.get("semiOS") or {}).get("sharpe"),
                        "corr_pool": s["corr_pool"], "verdict": s["verdict"], "reasons": _j(s["reasons"])}
        out.append({"id": i["id"], "platform": i["platform"], "meta": i["meta"], "remote": i["remote_id"],
                    "title": i["title"], "status": i["status"], "error": i["error"], "n_sets": len(sets),
                    "n_pass": sum(1 for s in sets if s["candidate"]), "best": best})
    counts = {r["status"]: r["n"] for r in store.db.execute("SELECT status, COUNT(*) n FROM ideas GROUP BY status")}
    cands = [{"set_id": c["id"], "platform": c["platform"], "meta": c["meta"], "idea": c["remote_id"],
              "set": c["set_key"], "corr_pool": c["corr_pool"], "submitted": c["submitted"]}
             for c in store.candidates()]
    return {"time": time.strftime("%Y-%m-%d %H:%M:%S"), "counts": counts, "candidates": cands, "recent": out}


def candidates_markdown(store: Store) -> str:
    lines = [f"# Alpha candidates ({time.strftime('%Y-%m-%d %H:%M')})", "",
             "Every set below passed the criteria in config.yaml. Nothing has been submitted. "
             "Submit one with `alphaflow approve <set_id>`.", ""]
    cands = store.candidates()
    if not cands:
        lines.append("_No candidates yet._")
    for c in cands:
        m, extra = _j(c["metrics"]), _j(c["extra"])
        lines += [f"## set_id {c['id']} · {c['platform']} · {c['meta'] or ''} {c['remote_id']} · set {c['set_key']}"
                  + (" · SUBMITTED" if c["submitted"] else ""),
                  f"- Title: {c['title'] or ''}", f"- Sentence: {c['sentence'] or ''}",
                  f"- Params: `{c['params']}`", f"- Pool corr: {c['corr_pool']}  ·  mine: {c['corr_mine']}"]
        if c["start_date"]:
            lines.append(f"- Custom start date: {c['start_date']}")
        if extra.get("ir_est") is not None:
            lines.append(f"- IR estimated from pnl curve: {extra['ir_est']:.4f}")
        if "Total" in m:
            lines += ["", "| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |",
                      "|---|---|---|---|---|---|---|---|---|"]
            for k in ("IS", "semiOS", "Total"):
                r = m.get(k) or {}
                lines.append(f"| {k} | {r.get('sharpe')} | {r.get('ir')} | {r.get('ret')} | {r.get('tvr')} | "
                             f"{r.get('maxDD')} | {r.get('mrgn')} | {r.get('nlong')} | {r.get('nshort')} |")
            if extra.get("yearly"):
                lines += ["", "| year | sharpe | ir | ret | tvr | maxDD | mrgn |", "|---|---|---|---|---|---|---|"]
                for r in extra["yearly"]:
                    lines.append(f"| {r.get('year')} | {r.get('sharpe')} | {r.get('ir')} | {r.get('ret')} | "
                                 f"{r.get('tvr')} | {r.get('maxDD')} | {r.get('mrgn')} |")
            warn = []
            tot = m.get("Total") or {}
            if (tot.get("nlong") or 0) < 5 or (tot.get("nshort") or 0) < 5:
                warn.append("sparse book")
            if (m.get("semiOS") or {}).get("sharpe", 0) < 0.5 * (m.get("IS") or {}).get("sharpe", 0):
                warn.append("semiOS much weaker than IS")
            if warn:
                lines.append(f"\n**Risks:** {', '.join(warn)}")
        else:
            lines.append(f"- Summary: `{json.dumps(m)}`")
        lines += ["", "```xml", c["xml"], "```", ""]
    return "\n".join(lines)


def write_reports(store: Store, reports_dir: Path) -> Path:
    reports_dir.mkdir(parents=True, exist_ok=True)
    p = reports_dir / "candidates.md"
    p.write_text(candidates_markdown(store), encoding="utf-8")
    (reports_dir / "status.json").write_text(json.dumps(status(store), indent=2, ensure_ascii=False), encoding="utf-8")
    return p
