"""Pull platform reference material into knowledge/ so the idea generator writes valid XML."""
from __future__ import annotations

import json
import logging
from pathlib import Path

from .config import resolve

log = logging.getLogger("alphaflow")


def _dump(p: Path, data) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=1, ensure_ascii=False) if not isinstance(data, str) else data, encoding="utf-8")


def sync_docs(w) -> None:
    k = resolve(w.cfg, "knowledge")
    bm = w.bm
    _dump(k / "bitmeta" / "document.json", bm.document())
    tpls = bm.templates()
    _dump(k / "bitmeta" / "templates.json", [{x: t.get(x) for x in ("id", "name", "version", "versions", "author")}
                                             for t in tpls])
    for t in tpls:
        try:
            _dump(k / "bitmeta" / "templates" / f"{t['id']}.json", bm.template(t["id"], t["version"]))
        except Exception as e:
            log.warning("template %s: %s", t["id"], e)
    metas = [m["name"] for m in bm.metas() if m.get("name", "").startswith(w.cfg["meta_prefix"])]
    if metas:
        _dump(k / "bitmeta" / "datasets.json", bm.datasets(metas[0]))
    try:
        ba = w.ba
        _dump(k / "bitalgo" / "saved_ideas.json", ba.saved_ideas())
        _dump(k / "bitalgo" / "user_matrix.json", ba.user_matrix())
    except Exception as e:
        log.warning("bitalgo docs: %s", e)
    log.info("knowledge synced to %s", k)
