"""Candidates report for pure alphas (reports/pure/candidates.md + status.json)."""
from __future__ import annotations

import json
from pathlib import Path

from alphaflow.report import candidates_markdown, status
from alphaflow.store import Store


def write_reports(store: Store, reports_dir: Path) -> Path:
    reports_dir.mkdir(parents=True, exist_ok=True)
    md = candidates_markdown(store)
    md = md.replace("# Alpha candidates", "# Pure alpha candidates", 1)
    md = md.replace("passed the criteria in config.yaml", "passed the criteria in purealpha.yaml")
    md = md.replace("Submit one with `alphaflow approve <set_id>`.",
                    "purealpha never submits: submit on the BitMeta web page (meta, idea and set shown below).")
    p = reports_dir / "candidates.md"
    p.write_text(md, encoding="utf-8")
    (reports_dir / "status.json").write_text(json.dumps(status(store), indent=2, ensure_ascii=False), encoding="utf-8")
    return p
