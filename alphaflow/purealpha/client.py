"""BitMeta client for pure-alpha metas.

Pure-alpha metas use the same idea endpoints as other metas (save, run, sets, portfolio, corr). Only creation
differs: the web app sends `POST /api/ideas {name, copyFrom: <the workspace's cosmos sample>, combiner: "alpha"}`
(a meta is made "from a template or from Cosmos"). The new meta has kind "cosmos", combiner "alpha", and its
ideas are a bare `<Nodes>` block (returned in the select's `cosmos` field).

Submitting is disabled here on purpose: purealpha never submits. Submit on the BitMeta web page.
"""
from __future__ import annotations

from alphaflow.clients.bitmeta import BitMetaClient


class PureBitMetaClient(BitMetaClient):
    def workspace(self) -> dict:
        return self._req("GET", "/api/workspace") or {}

    def cosmos_sample(self) -> str:
        for s in self.workspace().get("samples") or []:
            if s.get("kind") == "cosmos":
                return s["name"]
        return "Cosmos"

    def create_alpha_meta(self, name: str):
        return self._req("POST", "/api/ideas",
                         {"name": name, "copyFrom": self.cosmos_sample(), "combiner": "alpha", "also": []})

    def submit(self, *args, **kwargs):  # noqa: D401 - deliberate guard
        raise PermissionError("purealpha never submits; submit on the BitMeta web page")
