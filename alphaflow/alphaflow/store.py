"""SQLite store for ideas, runs and parameter sets. No credentials are ever written here."""
from __future__ import annotations

import hashlib
import json
import sqlite3
import time
from pathlib import Path

SCHEMA = """
CREATE TABLE IF NOT EXISTS ideas (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  platform TEXT NOT NULL,            -- bitmeta | bitalgo
  meta TEXT,                         -- bitmeta meta name
  template TEXT,                     -- bitmeta template id used to create the meta
  title TEXT,
  sentence TEXT,
  start_date TEXT,
  sim_interval INTEGER,
  xml TEXT NOT NULL,
  xml_hash TEXT NOT NULL,
  source_file TEXT,
  status TEXT NOT NULL DEFAULT 'queued',   -- queued|running|done|failed
  remote_id TEXT,                    -- bitmeta select id | bitalgo job id
  error TEXT,
  notes TEXT,
  created_at REAL, updated_at REAL,
  UNIQUE(platform, meta, xml_hash, start_date)
);
CREATE TABLE IF NOT EXISTS sets (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  idea_id INTEGER NOT NULL REFERENCES ideas(id),
  set_key TEXT NOT NULL,             -- bitmeta set index | bitalgo alpha id
  params TEXT,                       -- JSON
  metrics TEXT,                      -- JSON (raw rows / summary)
  corr_pool REAL, corr_mine REAL,
  extra TEXT,                        -- JSON (ir_est, config_path, ...)
  verdict TEXT DEFAULT 'pending',    -- pending|pass|fail
  reasons TEXT,                      -- JSON list
  candidate INTEGER DEFAULT 0,
  submitted INTEGER DEFAULT 0,
  updated_at REAL,
  UNIQUE(idea_id, set_key)
);
"""


def xml_hash(xml: str) -> str:
    norm = " ".join(xml.split())
    return hashlib.sha256(norm.encode()).hexdigest()[:16]


class Store:
    def __init__(self, path: str | Path):
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(str(path))
        self.db.row_factory = sqlite3.Row
        self.db.executescript(SCHEMA)

    # ideas
    def add_idea(self, **kw) -> int | None:
        now = time.time()
        kw.setdefault("xml_hash", xml_hash(kw["xml"]))
        cols = ",".join(kw) + ",created_at,updated_at"
        q = ",".join("?" * len(kw)) + ",?,?"
        try:
            cur = self.db.execute(f"INSERT INTO ideas ({cols}) VALUES ({q})", [*kw.values(), now, now])
            self.db.commit()
            return cur.lastrowid
        except sqlite3.IntegrityError:
            return None  # duplicate

    def update_idea(self, idea_id: int, **kw) -> None:
        kw["updated_at"] = time.time()
        sets = ",".join(f"{k}=?" for k in kw)
        self.db.execute(f"UPDATE ideas SET {sets} WHERE id=?", [*kw.values(), idea_id])
        self.db.commit()

    def ideas(self, status: str | None = None, platform: str | None = None) -> list[sqlite3.Row]:
        q, a = "SELECT * FROM ideas WHERE 1=1", []
        if status:
            q += " AND status=?"; a.append(status)
        if platform:
            q += " AND platform=?"; a.append(platform)
        return self.db.execute(q + " ORDER BY id", a).fetchall()

    def idea(self, idea_id: int) -> sqlite3.Row | None:
        return self.db.execute("SELECT * FROM ideas WHERE id=?", [idea_id]).fetchone()

    # sets
    def upsert_set(self, idea_id: int, set_key: str, **kw) -> None:
        for k in ("params", "metrics", "extra", "reasons"):
            if k in kw and not isinstance(kw[k], str) and kw[k] is not None:
                kw[k] = json.dumps(kw[k])
        kw["updated_at"] = time.time()
        row = self.db.execute("SELECT id FROM sets WHERE idea_id=? AND set_key=?", [idea_id, set_key]).fetchone()
        if row:
            s = ",".join(f"{k}=?" for k in kw)
            self.db.execute(f"UPDATE sets SET {s} WHERE id=?", [*kw.values(), row["id"]])
        else:
            cols = ",".join(["idea_id", "set_key", *kw])
            self.db.execute(f"INSERT INTO sets ({cols}) VALUES ({','.join('?' * (len(kw) + 2))})",
                            [idea_id, set_key, *kw.values()])
        self.db.commit()

    def sets_for(self, idea_id: int) -> list[sqlite3.Row]:
        return self.db.execute("SELECT * FROM sets WHERE idea_id=? ORDER BY id", [idea_id]).fetchall()

    def candidates(self) -> list[sqlite3.Row]:
        return self.db.execute(
            "SELECT s.*, i.platform, i.meta, i.remote_id, i.title, i.sentence, i.xml, i.start_date "
            "FROM sets s JOIN ideas i ON i.id=s.idea_id WHERE s.candidate=1 ORDER BY s.id").fetchall()

    def set_row(self, set_id: int) -> sqlite3.Row | None:
        return self.db.execute(
            "SELECT s.*, i.platform, i.meta, i.remote_id, i.title, i.sentence, i.xml, i.start_date "
            "FROM sets s JOIN ideas i ON i.id=s.idea_id WHERE s.id=?", [set_id]).fetchone()
