"""Config and secrets loading. Credentials are read from the secrets dir at runtime and never persisted."""
from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent


@dataclass(frozen=True)
class Credentials:
    url: str
    username: str
    password: str

    def __repr__(self) -> str:  # never print the password
        return f"Credentials(url={self.url!r}, username={self.username!r}, password=***)"


def load_config(path: str | Path | None = None) -> dict:
    p = Path(path) if path else ROOT / "config.yaml"
    with open(p, encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    cfg["_root"] = str(ROOT)
    return cfg


def resolve(cfg: dict, rel: str) -> Path:
    p = Path(rel)
    return p if p.is_absolute() else Path(cfg["_root"]) / p


def load_credentials(cfg: dict, platform: str) -> Credentials:
    f = Path(cfg["secrets_dir"]) / cfg[platform]["secret_file"]
    with open(f, encoding="utf-8") as fh:
        d = json.load(fh)
    return Credentials(url=d["url"], username=d["username"], password=d["password"])
