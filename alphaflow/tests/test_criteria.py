import base64
import gzip
import json

from alphaflow import criteria
from alphaflow.clients.bitalgo import decode_message, summary_row
from alphaflow.clients.bitmeta import ir_from_curve

CRIT = {
    "is_sharpe_min": 0.0, "semios_sharpe_min": 0.0, "total_ir_min": {"default": 0.10, "ethereum": 0.19},
    "ir_margin": 0.0, "sharpe_x_mrgn_min": 8.0, "pool_corr_max": 0.5, "min_nlong": 3, "min_nshort": 3,
    "max_maxdd": None, "sentence_min_chars": 20, "allow_custom_start_date": False,
}


def mkset(ir=0.11, sharpe=2.1, mrgn=33.1, is_s=2.48, sos=0.76, nlong=9, nshort=8, state="ok"):
    row = lambda s, i: {"sharpe": s, "ir": i, "mrgn": mrgn, "tvr": 70, "maxDD": 28, "nlong": nlong, "nshort": nshort}
    return {"index": 0, "state": state, "values": {}, "rows": {"Total": row(sharpe, ir), "IS": row(is_s, 0.13),
                                                             "semiOS": row(sos, 0.04)}}


def final(st, **kw):
    a = dict(xml="", sentence="a sentence that is long enough", corr_pool=0.47, custom_start=False)
    a.update(kw)
    return criteria.bitmeta_final_reasons(st, CRIT, **a)


def test_passing_set():
    assert final(mkset()) == []


def test_ir_at_line_uses_curve_estimate():
    st = mkset(ir=0.10)
    assert criteria.bitmeta_perf_reasons(st, CRIT, "", ir_est=0.1004) == []
    assert criteria.bitmeta_perf_reasons(st, CRIT, "", ir_est=0.0991)  # rounds to 0.10 but is below


def test_ethereum_needs_higher_ir():
    xml = '<Node type="load_template_data" name="ethereum.cex.flow" out="N"/>'
    assert any("IR" in r for r in final(mkset(ir=0.15), xml=xml))


def test_sparse_book_rejected():
    assert any("nlong" in r for r in final(mkset(nlong=1, nshort=1)))


def test_corr_and_negative_semios():
    assert any("corr" in r for r in final(mkset(), corr_pool=0.51))
    assert any("corr" in r for r in final(mkset(), corr_pool=None))
    assert any("semiOS" in r for r in final(mkset(sos=-0.19)))


def test_sharpe_x_mrgn_and_custom_start():
    assert any("sharpe*mrgn" in r for r in final(mkset(mrgn=3.0)))
    assert any("sharpe*mrgn" in r for r in final(mkset(mrgn=-22.4)))  # negative margin, positive sharpe
    assert any("start" in r for r in final(mkset(), custom_start=True))


def test_yearly_ir_minimum():
    crit = {**CRIT, "yearly_min": {"2025": {"ir": 0.06}, "2026": {"ir": 0.06}}}
    good = [{"year": "2025", "ir": 0.06}, {"year": "2026", "ir": 0.08}]
    assert criteria.yearly_reasons(good, crit) == []
    weak_2025 = [{"year": "2025", "ir": 0.04}, {"year": "2026", "ir": 0.08}]
    assert criteria.yearly_reasons(weak_2025, crit) == ["2025 ir 0.04 < 0.06"]
    assert criteria.yearly_reasons([{"year": "2025", "ir": 0.1}], crit) == ["2026: no yearly row"]
    assert criteria.yearly_reasons(None, crit)  # not fetched -> fail, never silently pass
    a = dict(xml="", sentence="a sentence that is long enough", corr_pool=0.47, custom_start=False)
    assert criteria.bitmeta_final_reasons(mkset(), crit, yearly_rows=weak_2025, **a)
    assert criteria.bitmeta_final_reasons(mkset(), crit, yearly_rows=good, **a) == []


def test_bitalgo_rules():
    c = {"sharpe_min": 1.9, "mrgn_min": 1.0, "sharpe_x_mrgn_min": 8.0, "require_server_top": True}
    good = {"sharpe": 2.2, "mrgn": 5.0}
    assert criteria.bitalgo_reasons(good, c, True) == []
    assert criteria.bitalgo_reasons(good, c, False)
    assert criteria.bitalgo_reasons(None, c, True)


def test_ws_decode_and_summary():
    payload = {"status": "top_alphas", "id": "a1", "alpha": {"pnl_summary_total": list(range(13))}}
    raw = json.dumps({"compressed": True, "data": base64.b64encode(gzip.compress(json.dumps(payload).encode())).decode()})
    d = decode_message(raw)
    assert d["id"] == "a1"
    s = summary_row(d["alpha"])
    assert s["sharpe"] == 3 and s["nshort"] == 12


def test_ir_from_curve():
    curve = [[i * 86_400_000, i * 100.0 + (50 if i % 2 else 0)] for i in range(200)]
    v = ir_from_curve(curve)
    assert v is not None and v > 0
