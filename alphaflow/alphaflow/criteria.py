"""Acceptance rules, driven entirely by config.yaml. Each check returns a list of failure reasons."""
from __future__ import annotations

import re


def reads_ethereum(xml: str) -> bool:
    return bool(re.search(r'name="ethereum\.|chain="ethereum"|\beth\.', xml))


def bitmeta_perf_reasons(set_json: dict, crit: dict, xml: str = "", ir_est: float | None = None) -> list[str]:
    """Checks that need only the run's rows (done before spending a corr check)."""
    r: list[str] = []
    if set_json.get("state") not in ("ok", None):
        r.append(f"state={set_json.get('state')}")
    rows = set_json.get("rows") or {}
    tot, is_, sos = rows.get("Total"), rows.get("IS"), rows.get("semiOS")
    if not (tot and is_ and sos):
        return r + ["missing Total/IS/semiOS rows"]
    if is_["sharpe"] < crit["is_sharpe_min"]:
        r.append(f"IS sharpe {is_['sharpe']} < {crit['is_sharpe_min']}")
    if sos["sharpe"] < crit["semios_sharpe_min"]:
        r.append(f"semiOS sharpe {sos['sharpe']} < {crit['semios_sharpe_min']}")
    thr_map = crit["total_ir_min"]
    thr = thr_map["ethereum"] if reads_ethereum(xml) else thr_map["default"]
    need = thr + (crit.get("ir_margin") or 0.0)
    ir = tot["ir"]
    if ir < need - 1e-9:
        r.append(f"Total IR {ir} < {need:.3f}")
    elif abs(ir - thr) < 1e-9 and ir_est is not None and ir_est < thr:
        r.append(f"Total IR rounds to {ir} but curve estimate {ir_est:.4f} < {thr}")
    sm = tot["sharpe"] * tot["mrgn"]  # signed: a negative margin with a positive sharpe must fail
    if sm < crit["sharpe_x_mrgn_min"]:
        r.append(f"sharpe*mrgn {sm:.2f} < {crit['sharpe_x_mrgn_min']}")
    if crit.get("min_nlong") and tot.get("nlong", 0) < crit["min_nlong"]:
        r.append(f"nlong {tot.get('nlong')} < {crit['min_nlong']}")
    if crit.get("min_nshort") and tot.get("nshort", 0) < crit["min_nshort"]:
        r.append(f"nshort {tot.get('nshort')} < {crit['min_nshort']}")
    if crit.get("max_maxdd") is not None and tot.get("maxDD", 0) > crit["max_maxdd"]:
        r.append(f"maxDD {tot.get('maxDD')} > {crit['max_maxdd']}")
    return r


def yearly_reasons(yearly_rows: list[dict] | None, crit: dict) -> list[str]:
    """Per-year minimums, e.g. {"2025": {"ir": 0.06}}; a missing year counts as a failure."""
    rules = crit.get("yearly_min") or {}
    if not rules:
        return []
    by_year = {str(r.get("year")): r for r in (yearly_rows or [])}
    r: list[str] = []
    for year, mins in rules.items():
        row = by_year.get(str(year))
        if row is None:
            r.append(f"{year}: no yearly row")
            continue
        for metric, lo in mins.items():
            v = row.get(metric)
            if v is None or v < lo - 1e-9:
                r.append(f"{year} {metric} {v} < {lo}")
    return r


def bitmeta_final_reasons(set_json: dict, crit: dict, *, xml: str, sentence: str, corr_pool: float | None,
                          custom_start: bool, ir_est: float | None = None,
                          yearly_rows: list[dict] | None = None) -> list[str]:
    r = bitmeta_perf_reasons(set_json, crit, xml, ir_est) + yearly_reasons(yearly_rows, crit)
    if corr_pool is None:
        r.append("pool corr not measured")
    elif corr_pool >= crit["pool_corr_max"]:
        r.append(f"pool corr {corr_pool:.2f} >= {crit['pool_corr_max']}")
    if len((sentence or "").strip()) < crit.get("sentence_min_chars", 20):
        r.append("idea sentence too short")
    if custom_start and not crit.get("allow_custom_start_date", False):
        r.append("custom start date not allowed")
    return r


def bitalgo_reasons(summary: dict | None, crit: dict, in_server_top: bool) -> list[str]:
    if not summary:
        return ["failed or no summary"]
    r: list[str] = []
    if summary["sharpe"] < crit["sharpe_min"]:
        r.append(f"sharpe {summary['sharpe']} < {crit['sharpe_min']}")
    if summary["mrgn"] < crit["mrgn_min"]:
        r.append(f"mrgn {summary['mrgn']} < {crit['mrgn_min']}")
    sm = summary["sharpe"] * summary["mrgn"]
    if sm < crit["sharpe_x_mrgn_min"]:
        r.append(f"sharpe*mrgn {sm:.2f} < {crit['sharpe_x_mrgn_min']}")
    if crit.get("require_server_top") and not in_server_top:
        r.append("not in server top_alphas (corr/filters)")
    return r


def _num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def neighbors(set_index: int, all_sets: list[dict]) -> list[dict]:
    """Sets that differ from `set_index` in exactly one parameter, by one step of that parameter's numeric values."""
    me = next((s for s in all_sets if s["index"] == set_index), None)
    if not me or not me.get("values"):
        return []
    mv = me["values"]
    steps: dict[str, list[float]] = {}
    for s in all_sets:
        for k, v in (s.get("values") or {}).items():
            if _num(v) is not None:
                steps.setdefault(k, set()).add(_num(v))
    steps = {k: sorted(v) for k, v in steps.items()}
    out = []
    for s in all_sets:
        if s["index"] == set_index:
            continue
        sv = s.get("values") or {}
        diff = [k for k in mv if sv.get(k) != mv.get(k)]
        if len(diff) != 1:
            continue
        k = diff[0]
        a, b = _num(mv[k]), _num(sv.get(k))
        if a is None or b is None or k not in steps:
            continue
        vals = steps[k]
        if abs(vals.index(a) - vals.index(b)) == 1:
            out.append(s)
    return out


def robustness_reasons(set_index: int, all_sets: list[dict], crit: dict, xml: str = "") -> list[str]:
    rb = crit.get("robustness") or {}
    if not rb.get("enabled"):
        return []
    nb = neighbors(set_index, all_sets)
    if not nb:
        return ["robustness not tested (no neighbouring parameter set)"]
    thr = crit["total_ir_min"]["ethereum" if reads_ethereum(xml) else "default"]
    need = rb.get("neighbor_ir_frac", 0.8) * thr
    bad = [(s["values"], ((s.get("rows") or {}).get("Total") or {}).get("ir")) for s in nb
           if (((s.get("rows") or {}).get("Total") or {}).get("ir") or -1) < need - 1e-9]
    return [f"neighbour {v} Total IR {ir} < {need:.3f}" for v, ir in bad]
