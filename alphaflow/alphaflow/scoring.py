"""Near-miss score: how far a BitMeta set is from passing, as a sum of normalised shortfalls (0 = passes).

Used to pick which sets to mutate next and to measure campaign progress.
"""
from __future__ import annotations

from . import criteria


def gaps(rows: dict, crit: dict, *, xml: str = "", yearly: list | None = None,
         corr_pool: float | None = None, ir_est: float | None = None) -> dict[str, float]:
    tot, is_, sos = rows.get("Total") or {}, rows.get("IS") or {}, rows.get("semiOS") or {}
    thr = crit["total_ir_min"]["ethereum" if criteria.reads_ethereum(xml) else "default"]
    g: dict[str, float] = {}

    def short(name, value, need, scale):
        if value is None:
            g[name] = 1.0
        elif value < need:
            g[name] = min(2.0, (need - value) / scale)

    ir = tot.get("ir")
    if ir is not None and ir_est is not None and abs(ir - thr) < 1e-9:
        ir = ir_est   # rounded IR sits on the line: use the estimate from the pnl curve
    short("total_ir", ir, thr, thr)
    short("is_sharpe", is_.get("sharpe"), crit["is_sharpe_min"], 1.0)
    short("semios_sharpe", sos.get("sharpe"), crit["semios_sharpe_min"], 1.0)
    sm = (tot.get("sharpe") or 0) * (tot.get("mrgn") or 0)
    short("sharpe_x_mrgn", sm, crit["sharpe_x_mrgn_min"], crit["sharpe_x_mrgn_min"])
    for side in ("nlong", "nshort"):
        lo = crit.get(f"min_{side}")
        if lo:
            short(side, tot.get(side), lo, lo)
    by_year = {str(r.get("year")): r for r in (yearly or [])}
    for year, mins in (crit.get("yearly_min") or {}).items():
        for metric, lo in mins.items():
            if yearly is not None:
                short(f"{year}_{metric}", (by_year.get(year) or {}).get(metric), lo, max(lo, 0.05))
    if corr_pool is not None and corr_pool >= crit["pool_corr_max"]:
        g["pool_corr"] = min(2.0, (corr_pool - crit["pool_corr_max"]) / 0.1 + 0.1)
    return g


def score(g: dict[str, float]) -> float:
    return round(sum(g.values()), 4)


def dominant(g: dict[str, float]) -> str | None:
    return max(g, key=g.get) if g else None
