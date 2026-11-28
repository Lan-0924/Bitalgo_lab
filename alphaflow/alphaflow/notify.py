"""Telegram notifications to the user's own chat. Silently skipped when no bot is configured.

secrets_dir/<telegram.secret_file> holds {"bot_token": "...", "chat_id": "..."}; it is read at send time
and never logged.
"""
from __future__ import annotations

import json
import logging
from pathlib import Path

import httpx

log = logging.getLogger("alphaflow")


def _conf(cfg: dict) -> dict | None:
    t = cfg.get("telegram") or {}
    f = Path(cfg["secrets_dir"]) / t.get("secret_file", "telegram")
    if not f.exists():
        return None
    try:
        d = json.loads(f.read_text(encoding="utf-8"))
        return d if d.get("bot_token") and d.get("chat_id") else None
    except Exception:
        return None


def configured(cfg: dict) -> bool:
    return _conf(cfg) is not None


def send(cfg: dict, text: str) -> bool:
    c = _conf(cfg)
    if not c:
        log.info("telegram not configured; message skipped")
        return False
    try:
        r = httpx.post(f"https://api.telegram.org/bot{c['bot_token']}/sendMessage",
                       json={"chat_id": c["chat_id"], "text": text[:4000], "disable_web_page_preview": True},
                       timeout=20)
        if r.status_code != 200:
            log.warning("telegram send failed: HTTP %s", r.status_code)
            return False
        return True
    except httpx.HTTPError as e:
        log.warning("telegram send failed: %s", type(e).__name__)
        return False
