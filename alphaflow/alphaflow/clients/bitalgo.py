"""BitAlgo Framework (103.154.62.157:8600) client.

Flow (mirrors the page's own JS): POST /api/login -> access_token; POST /simulate {config_xml, filters}
-> job_id; results stream over wss /ws/{job_id}?token=...&<filters>. Messages are JSON, optionally
{"compressed": true, "data": base64(gzip(json))}. Statuses: running (with progress + alphas),
top_alphas (one alpha that passed the server's filters), done, error.

The server uses a self-signed certificate for an IP address: we trust exactly the pinned cert
(certs/bitalgo.pem, sha256 checked) and skip only the hostname check.
"""
from __future__ import annotations

import base64
import gzip
import hashlib
import json
import ssl
import time
from pathlib import Path
from urllib.parse import urlencode, urlparse

import httpx
from websockets.sync.client import connect

from ..config import Credentials

# column order of pnl_summary_total in the page's tables
SUMMARY_COLS = ["booksize", "pnl", "ret", "sharpe", "ir", "tvr", "maxDD", "winlose", "mrgn",
                "long", "short", "nlong", "nshort"]


class BitAlgoError(RuntimeError):
    pass


def pinned_context(cert_file: Path, sha256: str) -> ssl.SSLContext:
    pem = cert_file.read_text()
    der = ssl.PEM_cert_to_DER_cert(pem)
    got = hashlib.sha256(der).hexdigest()
    if got != sha256.lower():
        raise BitAlgoError(f"pinned certificate fingerprint mismatch: {got}")
    ctx = ssl.create_default_context(cafile=str(cert_file))
    ctx.check_hostname = False  # cert is not issued for the IP; trust is the pinned cert itself
    return ctx


def decode_message(raw: str | bytes) -> dict:
    msg = json.loads(raw)
    if isinstance(msg, dict) and msg.get("compressed"):
        return json.loads(gzip.decompress(base64.b64decode(msg["data"])).decode("utf-8"))
    return msg


def summary_row(alpha: dict) -> dict | None:
    row = (alpha or {}).get("pnl_summary_total")
    if not row or len(row) < 13 or alpha.get("failed"):
        return None
    return dict(zip(SUMMARY_COLS, row[-13:]))


class BitAlgoClient:
    def __init__(self, base_url: str, creds: Credentials, ssl_ctx: ssl.SSLContext, timeout: float = 60.0):
        self.base = base_url.rstrip("/")
        self._creds = creds
        self.ssl_ctx = ssl_ctx
        self.http = httpx.Client(base_url=self.base, timeout=timeout, verify=ssl_ctx)
        self.token: str | None = None

    def login(self) -> None:
        r = self.http.post("/api/login", json={"username": self._creds.username, "password": self._creds.password})
        if r.status_code != 200:
            raise BitAlgoError(f"login failed: HTTP {r.status_code}")
        self.token = r.json()["access_token"]

    def _h(self) -> dict:
        if not self.token:
            self.login()
        return {"Authorization": f"Bearer {self.token}"}

    def _get(self, path: str):
        r = self.http.get(path, headers=self._h())
        if r.status_code == 401:
            self.login()
            r = self.http.get(path, headers=self._h())
        r.raise_for_status()
        return r.json()

    def me(self):
        return self._get("/api/me")

    def saved_ideas(self):
        return self._get("/api/saved-ideas")

    def user_matrix(self):
        return self._get("/api/user-matrix")

    def alpha_analysis(self, alpha_id: str):
        return self._get(f"/api/alpha-analysis/{alpha_id}")

    def data_detail(self, name: str):
        return self._get(f"/api/data-detail/{name}")

    def start(self, config_xml: str, filters: dict) -> str:
        body = {"config_xml": config_xml, **filters}
        r = self.http.post("/simulate", json=body, headers=self._h())
        if r.status_code == 401:
            self.login()
            r = self.http.post("/simulate", json=body, headers=self._h())
        try:
            data = r.json() if r.content else {}
        except ValueError:
            data = {"detail": r.text[:300]}
        if r.status_code >= 400 or "job_id" not in data:
            raise BitAlgoError(f"simulate refused (HTTP {r.status_code}): {str(data.get('detail') or data)[:500]}")
        return data["job_id"]

    def stream(self, job_id: str, filters: dict, timeout: float, on_message=None) -> dict:
        """Follow a job until done/error. Returns {'status', 'alphas', 'top', 'error'}."""
        u = urlparse(self.base)
        q = urlencode({"token": self.token,
                       **{k: (str(v).lower() if isinstance(v, bool) else v) for k, v in filters.items()}})
        url = f"wss://{u.netloc}/ws/{job_id}?{q}"
        result = {"status": "unknown", "alphas": {}, "top": {}, "error": None, "last_progress": None}
        deadline = time.time() + timeout
        with connect(url, ssl=self.ssl_ctx, open_timeout=30, max_size=None) as ws:
            while time.time() < deadline:
                try:
                    raw = ws.recv(timeout=min(60, max(1, deadline - time.time())))
                except TimeoutError:
                    continue
                data = decode_message(raw)
                if on_message:
                    on_message(data)
                st = data.get("status")
                if st == "running":
                    result["last_progress"] = data.get("progress")
                    if isinstance(data.get("alphas"), dict):
                        result["alphas"].update(data["alphas"])
                elif st == "top_alphas":
                    result["top"][str(data.get("id"))] = data
                elif st == "done":
                    result["status"] = "done"
                    if isinstance(data.get("alphas"), dict):
                        result["alphas"].update(data["alphas"])
                    result["done_message"] = {k: v for k, v in data.items() if k != "alphas"}
                    return result
                elif st == "error":
                    result["status"] = "error"
                    result["error"] = data.get("message") or data.get("error") or data
                    return result
        result["status"] = "timeout"
        return result

    def submit_idea(self, alpha_id: str, config_path: str):
        """Irreversible. Only called from `alphaflow approve` after an interactive confirmation."""
        r = self.http.post("/api/submit-idea", json={"alpha_id": alpha_id, "config_path": config_path}, headers=self._h())
        r.raise_for_status()
        return r.json()


def yearly_rows(analysis) -> list[dict] | None:
    """Best-effort: find per-year rows ({"year": "2025", "ir": ...}) in an /api/alpha-analysis payload.

    The payload shape has not been observed yet (the account could not simulate when this was written), so
    this searches for a list of dicts carrying a "year" key, or a dict keyed by 4-digit years.
    Returns None when nothing is found; the yearly rule then fails the alpha rather than passing it.
    """
    def walk(x):
        if isinstance(x, list) and x and all(isinstance(r, dict) and "year" in r for r in x):
            return [{**r, "year": str(r["year"])} for r in x]
        if isinstance(x, dict):
            years = {k: v for k, v in x.items() if isinstance(k, str) and k.isdigit() and len(k) == 4 and isinstance(v, dict)}
            if years:
                return [{"year": k, **v} for k, v in years.items()]
            for v in x.values():
                r = walk(v)
                if r:
                    return r
        if isinstance(x, list):
            for v in x:
                r = walk(v)
                if r:
                    return r
        return None
    return walk(analysis)
