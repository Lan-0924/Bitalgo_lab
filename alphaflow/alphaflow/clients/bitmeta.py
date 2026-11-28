"""BitMeta (ocmeta.bitalgolabs.com) HTTP client.

Endpoints mirror the web app's own API module (see knowledge/api_notes.md). Auth is a session cookie
set by POST /api/auth/login; on a 401 the client logs in again once.
"""
from __future__ import annotations

import math
import time
from urllib.parse import quote

import httpx

from ..config import Credentials


class BitMetaError(RuntimeError):
    def __init__(self, status: int, message: str):
        super().__init__(f"BitMeta HTTP {status}: {message}")
        self.status = status
        self.message = message


class BitMetaClient:
    def __init__(self, base_url: str, creds: Credentials, timeout: float = 60.0):
        self.base = base_url.rstrip("/")
        self._creds = creds
        self.http = httpx.Client(base_url=self.base, timeout=timeout, headers={"content-type": "application/json"})
        self._logged_in = False

    # ---------- plumbing ----------
    def login(self) -> dict:
        r = self.http.post("/api/auth/login", json={"username": self._creds.username, "password": self._creds.password})
        if r.status_code != 200:
            raise BitMetaError(r.status_code, _detail(r))
        self._logged_in = True
        return r.json() if r.content else {}

    def _req(self, method: str, path: str, body=None, retry: bool = True):
        if not self._logged_in:
            self.login()
        r = self.http.request(method, path, json=body) if body is not None else self.http.request(method, path)
        if r.status_code == 401 and retry:
            self._logged_in = False
            return self._req(method, path, body, retry=False)
        if r.status_code >= 400:
            raise BitMetaError(r.status_code, _detail(r))
        if r.status_code == 204 or not r.content:
            return None
        return r.json()

    @staticmethod
    def _idea(meta: str) -> str:
        return f"/api/ideas/{quote(meta, safe='')}"

    # ---------- account / platform ----------
    def me(self):
        return self._req("GET", "/api/auth/me")

    def jobs(self) -> list[dict]:
        return self._req("GET", "/api/jobs") or []

    def active_job_count(self) -> int:
        return sum(1 for j in self.jobs() if j.get("state") not in ("done", "failed", "stopped", "error", None))

    def templates(self) -> list[dict]:
        return self._req("GET", "/api/templates") or []

    def template(self, template_id: str, version: str | None = None):
        q = f"?version={quote(version)}" if version else ""
        return self._req("GET", f"/api/templates/{quote(template_id, safe='')}{q}")

    def document(self):
        return self._req("GET", "/api/document")

    def datasets(self, meta: str):
        return self._req("GET", f"/api/datasets?idea={quote(meta)}")

    # ---------- metas ----------
    def metas(self) -> list[dict]:
        return self._req("GET", "/api/ideas") or []

    def meta(self, meta: str):
        return self._req("GET", self._idea(meta))

    def create_meta_from_template(self, name: str, template_id: str, version: str):
        return self._req("POST", "/api/ideas", {"name": name, "copyFrom": template_id, "version": version, "also": []})

    def add_template(self, meta: str, template_id: str, version: str):
        return self._req("POST", f"{self._idea(meta)}/templates", {"id": template_id, "version": version})

    # ---------- ideas (selects) ----------
    def selects(self, meta: str) -> list[dict]:
        r = self._req("GET", f"{self._idea(meta)}/selects")
        return r if isinstance(r, list) else (r or {}).get("selects", [])

    def save_idea(self, meta: str, block_xml: str, sentence: str, start_date: str | None,
                  sim_interval_ms: int | None, replaces: str | None = None):
        body = {"block": block_xml, "replaces": replaces, "idea": sentence or "",
                "startDate": start_date, "simIntervalTime": sim_interval_ms}
        return self._req("POST", f"{self._idea(meta)}/selects", body)

    def run(self, meta: str, select_id: str):
        return self._req("POST", f"{self._idea(meta)}/selects/{quote(select_id, safe='')}/run", {})

    def stop(self, meta: str, select_id: str):
        return self._req("DELETE", f"{self._idea(meta)}/selects/{quote(select_id, safe='')}/run")

    def sets(self, meta: str, select_id: str) -> dict:
        return self._req("GET", f"{self._idea(meta)}/selects/{quote(select_id, safe='')}/sets")

    def check_corr(self, meta: str, select_id: str, set_indices: list[int]):
        return self._req("POST", f"{self._idea(meta)}/selects/{quote(select_id, safe='')}/corr", {"sets": set_indices})

    def corr_saved(self, meta: str, select_id: str):
        return self._req("GET", f"{self._idea(meta)}/selects/{quote(select_id, safe='')}/corr/saved")

    def portfolio(self, meta: str, select_id: str, set_index: int) -> dict:
        return self._req("GET", f"{self._idea(meta)}/selects/{quote(select_id, safe='')}/portfolio?set={set_index}")

    def log(self, meta: str, job: str):
        r = self.http.get(f"{self._idea(meta)}/log", params={"job": job})
        return r.text

    def submit(self, meta: str, select_id: str, set_index: int):
        """Irreversible. Only called from `alphaflow approve` after an interactive confirmation."""
        return self._req("POST", f"{self._idea(meta)}/selects/{quote(select_id, safe='')}/submit?set={set_index}", {})


def _detail(r: httpx.Response) -> str:
    try:
        j = r.json()
        return str(j.get("detail") or j.get("error") or j)[:500]
    except Exception:
        return r.text[:500]


def ir_from_curve(curve: list[list[float]]) -> float | None:
    """Daily IR (mean/std of daily pnl) from the cumulative pnl curve [[ms, pnl], ...].

    The curve is sampled, so the curve is bucketed by UTC day and differenced. Used only as a
    tie-breaker when the rounded IR sits exactly at the threshold.
    """
    if not curve or len(curve) < 30:
        return None
    by_day: dict[int, float] = {}
    for ts, v in curve:
        by_day[int(ts // 86_400_000)] = v  # last value of each day
    days = sorted(by_day)
    diffs = [by_day[b] - by_day[a] for a, b in zip(days, days[1:])]
    if len(diffs) < 30:
        return None
    m = sum(diffs) / len(diffs)
    var = sum((d - m) ** 2 for d in diffs) / (len(diffs) - 1)
    return m / math.sqrt(var) if var > 0 else None


def wait_until_done(client: BitMetaClient, meta: str, select_id: str, poll: float, timeout: float) -> dict:
    t0 = time.time()
    while True:
        s = client.sets(meta, select_id)
        if not s.get("running") and s.get("lastRun"):
            return s
        if time.time() - t0 > timeout:
            raise TimeoutError(f"{meta}/{select_id} still running after {timeout}s")
        time.sleep(poll)
