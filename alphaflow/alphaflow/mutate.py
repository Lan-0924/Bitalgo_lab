"""Mechanical refinement of near-miss sets (no LLM).

A set is first *materialised*: its chosen parameter values are written into the XML, so every `|` list
disappears. Then one strategy, picked from the set's dominant shortfall, adds a small sweep back:

  sweep         numeric windows around the set's values (x/1.5, x, x*1.5)    IR, yearly IR, IS/semiOS
  smooth        longer final decay (x, 2x, 3x)                                sharpe*mrgn (turnover)
  widen         longer z-score / lookback windows (x, 2x, 4x)                 sparse book (nlong/nshort)
  robust_probe  the same sweep as `sweep`, to test the neighbourhood          robustness not tested

Correlation and sign problems need a different signal, not a different window: those are left to Claude
(strategy None).
"""
from __future__ import annotations

import re
import time
from pathlib import Path

import yaml

NODE_RE = re.compile(r"<Node\b[^>]*?/?>", re.S)
ATTR_RE = re.compile(r'(\w+)="([^"]*)"')
WINDOW_TYPES_ZSCORE = ("rolling_zscore", "rolling_mean", "rolling_sum", "rolling_delta")


def _nodes(xml: str):
    for m in NODE_RE.finditer(xml):
        attrs = dict(ATTR_RE.findall(m.group(0)))
        yield m, attrs


def _set_attr(tag: str, attr: str, value: str) -> str:
    if re.search(rf'\b{attr}="[^"]*"', tag):
        return re.sub(rf'\b{attr}="[^"]*"', f'{attr}="{value}"', tag, count=1)
    return tag.replace("<Node", f'<Node {attr}="{value}"', 1)


def _rewrite(xml: str, fn) -> str:
    """fn(attrs) -> {attr: new value} for that node, or {}."""
    out, last = [], 0
    for m, attrs in _nodes(xml):
        changes = fn(attrs) or {}
        tag = m.group(0)
        for k, v in changes.items():
            tag = _set_attr(tag, k, v)
        out.append(xml[last:m.start()] + tag)
        last = m.end()
    out.append(xml[last:])
    return "".join(out)


def materialize(xml: str, values: dict[str, str]) -> str:
    """Write a set's chosen values ({"<out>.<attr>": value}) into the XML."""
    by_node: dict[str, dict[str, str]] = {}
    for key, v in (values or {}).items():
        node, _, attr = key.rpartition(".")
        by_node.setdefault(node, {})[attr] = str(v)
    xml = _rewrite(xml, lambda a: by_node.get(a.get("out"), {}))
    # any list left (not part of the set's values) keeps its first value
    return re.sub(r'="([^"|]*)\|[^"]*"', r'="\1"', xml)


def reachable(xml: str, root: str = "alpha") -> set[str]:
    """Node outputs the book actually depends on (walks `in=` edges back from `alpha`)."""
    deps = {a.get("out"): [x for part in (a.get("in") or "").split("|") for x in part.split(",") if x]
            for _, a in _nodes(xml) if a.get("out")}
    seen, todo = set(), [root]
    while todo:
        n = todo.pop()
        if n in seen or n not in deps:
            continue
        seen.add(n)
        todo.extend(deps[n])
    return seen


def _final_decay(xml: str) -> str | None:
    live = reachable(xml)
    decays = [a.get("out") for _, a in _nodes(xml) if a.get("type") == "rolling_decay"
              and a.get("window", "").isdigit() and a.get("out") in live]
    return decays[-1] if decays else None


def _window_nodes(xml: str, types=WINDOW_TYPES_ZSCORE + ("rolling_decay",)) -> list[tuple[str, int]]:
    live = reachable(xml)
    return [(a["out"], int(a["window"])) for _, a in _nodes(xml)
            if a.get("type") in types and a.get("window", "").isdigit() and a.get("out") in live]


def _vals(x: int, mults) -> str:
    vs = []
    for m in mults:
        v = max(2, int(round(x * m)))
        if v not in vs:
            vs.append(v)
    return "|".join(str(v) for v in vs)


def apply(xml: str, strategy: str, max_sets: int = 20) -> str | None:
    """Return a new XML with a small sweep for `strategy`, or None if nothing applies."""
    wins = _window_nodes(xml)
    if not wins:
        return None
    if strategy in ("sweep", "robust_probe"):
        final = _final_decay(xml)
        picked = [w for w in wins if w[0] == final][:1]
        picked += [w for w in wins if w[0] != final and w[0] not in {p[0] for p in picked}][:1]
        plan = {out: _vals(x, (1 / 1.5, 1, 1.5)) for out, x in picked}
    elif strategy == "smooth":
        final = _final_decay(xml)
        if not final:
            return None
        x = dict(wins)[final]
        plan = {final: _vals(x, (1, 2, 3))}
    elif strategy == "widen":
        zs = [w for w in _window_nodes(xml, WINDOW_TYPES_ZSCORE)][:2]
        if not zs:
            return None
        plan = {out: _vals(x, (1, 2, 4)) for out, x in zs}
    else:
        return None
    n = 1
    for v in plan.values():
        n *= len(v.split("|"))
    if n > max_sets:
        return None
    return _rewrite(xml, lambda a: {"window": plan[a["out"]]} if a.get("out") in plan else {})


STRATEGY_FOR_GAP = {
    "total_ir": "sweep", "is_sharpe": "sweep", "semios_sharpe": "sweep",
    "2025_ir": "sweep", "2026_ir": "sweep",
    "sharpe_x_mrgn": "smooth",
    "nlong": "widen", "nshort": "widen",
    "pool_corr": None,          # needs a different signal: Claude
}


def strategy_for(gap: str | None, reasons: list[str]) -> str | None:
    if gap is None:
        if any("robustness not tested" in r for r in reasons):
            return "robust_probe"
        return None
    if gap.endswith("_ir") and gap[:4].isdigit():
        return "sweep"
    return STRATEGY_FOR_GAP.get(gap)


def write_child(inbox: Path, parent: dict, parent_set: str, strategy: str, xml: str) -> Path:
    """Queue a mutated idea through the inbox (same meta/template/sentence as the parent)."""
    inbox.mkdir(parents=True, exist_ok=True)
    stamp = time.strftime("%Y%m%d-%H%M%S")
    p = inbox / f"{stamp}-auto-{parent['id']}-{parent_set}-{strategy}.yaml"
    doc = {
        "platform": parent["platform"], "meta": parent["meta"], "template": parent["template"],
        "title": f"{strategy} of idea {parent['id']} set {parent_set}",
        "sentence": parent["sentence"], "start_date": parent["start_date"], "sim_interval": parent["sim_interval"],
        "parent_id": parent["id"], "parent_set": parent_set, "mutation": strategy, "xml": xml,
    }
    p.write_text(yaml.safe_dump(doc, sort_keys=False, allow_unicode=True, width=10_000), encoding="utf-8")
    return p
