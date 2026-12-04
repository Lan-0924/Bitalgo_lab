"""Pipeline for pure-alpha ideas: ingest inbox_pure/ -> launch on BitMeta -> collect -> evaluate -> corr.

Reuses alphaflow's Worker (store, launch, collect, corr, distinctness, import) and overrides only what differs:
the meta is created with combiner "alpha", ideas are a `<Nodes>` block, and there is no BitAlgo step.
Never submits.
"""
from __future__ import annotations

import json
import logging
import re

from alphaflow import scoring
from alphaflow.config import load_credentials
from alphaflow.worker import Worker

from .client import PureBitMetaClient

log = logging.getLogger("purealpha")

NODE_RE = re.compile(r"<Node\b[^>]*?/?>", re.S)
ATTR_RE = re.compile(r'(\w+)="([^"]*)"')
FORBIDDEN = ("<Combo", "<Mnp", "<AlphaAddress", "<Sources", "<Cosmos", "load_template_data")


def node_attrs(xml: str) -> list[dict]:
    return [dict(ATTR_RE.findall(m.group(0))) for m in NODE_RE.finditer(xml)]


def n_sets(xml: str) -> int:
    n = 1
    for val in re.findall(r'="([^"]*\|[^"]*)"', xml):
        n *= len(val.split("|"))
    return n


def datanames(xml: str) -> list[str]:
    return [a["in"] for a in node_attrs(xml) if a.get("type") == "load_data_resample" and a.get("in")]


def reads_eth_datasets(xml: str, prefixes) -> bool:
    return any(d.startswith(tuple(prefixes)) for d in datanames(xml)) if prefixes else False


def check_nodes_xml(xml: str, allowed_universes=None) -> None:
    """Structural checks the platform would otherwise fail at Save or Submit."""
    x = xml.strip()
    if not (x.startswith("<Nodes>") and x.endswith("</Nodes>")):
        raise ValueError("a pure alpha idea is one <Nodes> ... </Nodes> block")
    for f in FORBIDDEN:
        if f in x:
            raise ValueError(f"{f} is not allowed in a pure alpha (no wallets, no template)")
    if "--" in "".join(seg.split("-->")[0] for seg in x.split("<!--")[1:]):
        raise ValueError("an XML comment contains '--'")
    nodes = node_attrs(x)
    outs = [a.get("out") for a in nodes if a.get("out")]
    dup = sorted({o for o in outs if outs.count(o) > 1})
    if dup:
        raise ValueError(f"two nodes write the same out= {dup}")
    alpha = [a for a in nodes if a.get("out") == "alpha"]
    if not alpha:
        raise ValueError('no node named alpha (the book)')
    if alpha[0].get("type") != "csznormalize":
        raise ValueError('end with universe -> csznormalize named alpha (csrank gives a long-only book)')
    defined: set[str] = set()
    for a in nodes:
        for alt in (a.get("in") or "").split("|"):
            for i in alt.split(","):
                i = i.strip()
                # load_data_resample reads a dataname, not a node
                if i and a.get("type") != "load_data_resample" and i not in defined:
                    raise ValueError(f"node {a.get('out')} reads {i!r} before it is defined")
        if a.get("out"):
            defined.add(a["out"])
    if allowed_universes:
        used = {u.strip() for v in re.findall(r'universeId="([^"]*)"', x) for u in v.split("|")}
        bad = sorted(used - set(allowed_universes))
        if bad:
            raise ValueError(f"universe(s) {bad} not allowed; use {allowed_universes}")
        if not re.search(r'universeId="', x):
            raise ValueError("no universe node: every coin would get a position")


class PureWorker(Worker):
    @property
    def bm(self) -> PureBitMetaClient:
        if self._bm is None:
            c = self.cfg["bitmeta"]
            self._bm = PureBitMetaClient(c["base_url"], load_credentials(self.cfg, "bitmeta"))
        return self._bm

    def _validate(self, d: dict) -> None:
        c = self.cfg["bitmeta"]
        if not isinstance(d, dict):
            raise ValueError("idea file must be a mapping")
        if d.get("platform", "bitmeta") != "bitmeta":
            raise ValueError("platform must be bitmeta (pure alpha ideas run on BitMeta)")
        d["platform"] = "bitmeta"
        if not d.get("meta") or not str(d["meta"]).startswith(self.cfg["meta_prefix"]):
            raise ValueError(f"meta must start with {self.cfg['meta_prefix']!r}")
        if d.get("template"):
            raise ValueError("a pure alpha has no template")
        if not d.get("xml"):
            raise ValueError("xml missing")
        if len((d.get("sentence") or "").strip()) < c["criteria"]["sentence_min_chars"]:
            raise ValueError("sentence shorter than required")
        check_nodes_xml(d["xml"], c.get("allowed_universes"))
        bad = sorted({n for n in datanames(d["xml"]) for alt in n.split("|")
                      if alt.startswith(tuple(c.get("forbidden_dataset_prefixes") or ()))})
        if bad:
            raise ValueError(f"reads {bad}: production does not have these datasets (forbidden_dataset_prefixes)")
        n = n_sets(d["xml"])
        if n > c["max_sets_per_job"]:
            raise ValueError(f"{n} parameter sets > max_sets_per_job {c['max_sets_per_job']}")
        # same rule as alphaflow for ethereum data: keep the default start unless early coverage is too thin
        if (reads_eth_datasets(d["xml"], c.get("ethereum_dataset_prefixes")) and d.get("start_date")
                and not d.get("mutation") and not str(d.get("start_date_reason") or "").strip()):
            raise ValueError("an idea reading ethereum datasets with a custom start_date needs start_date_reason")

    def _ensure_meta(self, meta: str, template: str | None) -> None:
        existing = {m.get("name"): m for m in self.bm.metas()}
        if meta in existing:
            if existing[meta].get("combiner") != "alpha":
                raise ValueError(f"meta {meta} exists but is not a pure alpha meta (combiner "
                                 f"{existing[meta].get('combiner')!r})")
            return
        log.info("creating pure alpha meta %s", meta)
        self.bm.create_alpha_meta(meta)

    def campaign_focus(self):
        return None   # no template focus for pure alphas

    def _eth_bar(self) -> None:
        """Hold ideas that read ethereum datasets to the ethereum IR bar (alphaflow detects ethereum only
        through template feature names, which pure alphas do not have)."""
        c = self.cfg["bitmeta"]
        prefixes = c.get("ethereum_dataset_prefixes")
        thr = c["criteria"]["total_ir_min"].get("ethereum")
        if not prefixes or thr is None:
            return
        for idea in self.store.ideas(platform="bitmeta"):
            if not reads_eth_datasets(idea["xml"], prefixes):
                continue
            for s in self.store.sets_for(idea["id"]):
                tot = (json.loads(s["metrics"] or "{}").get("Total") or {})
                ir = tot.get("ir")
                if ir is None or ir >= thr - 1e-9:
                    continue
                reasons = json.loads(s["reasons"] or "[]")
                msg = f"Total IR {ir} < {thr:.3f} (reads ethereum datasets)"
                if msg in reasons:
                    continue
                extra = json.loads(s["extra"] or "{}")
                g = dict(extra.get("gaps") or {})
                g["total_ir"] = max(g.get("total_ir", 0.0), min(2.0, (thr - ir) / thr))
                extra["gaps"] = g
                self.store.upsert_set(idea["id"], s["set_key"], reasons=reasons + [msg], verdict="fail",
                                      candidate=0, distinct_ok=None, extra=extra, score=scoring.score(g))

    def run_once(self, bitalgo: bool = False, launch: bool = True) -> None:
        self.ingest_inbox()
        if self.store.ideas(platform="bitmeta"):
            self.collect_bitmeta()
            if launch:
                self.launch_bitmeta()
            self.collect_bitmeta()
            self._eth_bar()
