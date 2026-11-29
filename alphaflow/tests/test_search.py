from alphaflow import criteria, mutate, scoring

CRIT = {
    "is_sharpe_min": 0.0, "semios_sharpe_min": 0.0, "total_ir_min": {"default": 0.10, "ethereum": 0.19},
    "sharpe_x_mrgn_min": 8.0, "pool_corr_max": 0.5, "min_nlong": 3, "min_nshort": 3,
    "yearly_min": {"2025": {"ir": 0.06}, "2026": {"ir": 0.06}},
    "robustness": {"enabled": True, "neighbor_ir_frac": 0.8},
}

XML = """<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="bsc.cex.flow" side="net" exchange="all|offshore" out="N"/>
      <Node type="rolling_zscore" in="N" window="480|720" out="ZH"/>
      <Node type="rolling_decay" in="ZH" window="72|168" out="D"/>
      <Node type="csrank|csznormalize" in="D" out="R"/>
      <Node type="csznormalize" in="R" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>"""


def mkset(i, values, ir):
    return {"index": i, "values": values, "rows": {"Total": {"ir": ir}}}


def test_neighbors_and_robustness():
    sets = [mkset(0, {"D.window": "72", "ZH.window": "480"}, 0.11),
            mkset(1, {"D.window": "168", "ZH.window": "480"}, 0.09),
            mkset(2, {"D.window": "72", "ZH.window": "720"}, 0.05),
            mkset(3, {"D.window": "168", "ZH.window": "720"}, 0.10)]
    assert {s["index"] for s in criteria.neighbors(0, sets)} == {1, 2}
    r = criteria.robustness_reasons(0, sets, CRIT)
    assert len(r) == 1 and "0.05" in r[0]          # set 2 is below 0.8 * 0.10
    assert criteria.robustness_reasons(0, sets[:1], CRIT) == ["robustness not tested (no neighbouring parameter set)"]


def test_scoring_orders_near_misses():
    good = {"Total": {"ir": 0.11, "sharpe": 2.1, "mrgn": 30, "nlong": 9, "nshort": 8},
            "IS": {"sharpe": 2.4}, "semiOS": {"sharpe": 1.2}}
    close = {**good, "Total": {**good["Total"], "ir": 0.094}}
    far = {**good, "Total": {**good["Total"], "ir": 0.04}, "IS": {"sharpe": -0.5}}
    y_ok = [{"year": "2025", "ir": 0.1}, {"year": "2026", "ir": 0.1}]
    assert scoring.score(scoring.gaps(good, CRIT, yearly=y_ok, corr_pool=0.3)) == 0
    s_close = scoring.score(scoring.gaps(close, CRIT, yearly=y_ok))
    s_far = scoring.score(scoring.gaps(far, CRIT, yearly=y_ok))
    assert 0 < s_close < s_far
    assert scoring.dominant(scoring.gaps(good, CRIT, yearly=y_ok, corr_pool=0.62)) == "pool_corr"


def test_materialize_and_sweep():
    values = {"N.exchange": "offshore", "ZH.window": "720", "D.window": "168", "R.type": "csrank"}
    x = mutate.materialize(XML, values)
    assert "|" not in x
    assert 'exchange="offshore"' in x and 'window="720"' in x and 'window="168"' in x and 'type="csrank"' in x
    sw = mutate.apply(x, "sweep")
    assert 'window="112|168|252"' in sw and 'window="480|720|1080"' in sw
    sm = mutate.apply(x, "smooth")
    assert 'window="168|336|504"' in sm and sm.count("|") == 2
    wd = mutate.apply(x, "widen")
    assert 'window="720|1440|2880"' in wd


def test_strategy_choice():
    assert mutate.strategy_for("total_ir", []) == "sweep"
    assert mutate.strategy_for("2026_ir", []) == "sweep"
    assert mutate.strategy_for("sharpe_x_mrgn", []) == "smooth"
    assert mutate.strategy_for("nshort", []) == "widen"
    assert mutate.strategy_for("pool_corr", []) is None
    assert mutate.strategy_for(None, ["robustness not tested (no neighbouring parameter set)"]) == "robust_probe"


def test_dead_branches_are_not_swept():
    xml = """<Combo><Mnp moduleId="mnpStar" booksize="20e6"><Nodes>
      <Node type="load_template_data" name="x" out="A"/>
      <Node type="rolling_decay" in="A" window="72" out="LIVE"/>
      <Node type="rolling_decay" in="A" window="24" out="DEAD"/>
      <Node type="csznormalize" in="LIVE" out="alpha"/>
    </Nodes></Mnp></Combo>"""
    assert mutate.reachable(xml) == {"alpha", "LIVE", "A"}
    sw = mutate.apply(xml, "sweep")
    assert 'window="48|72|108"' in sw and 'window="24" out="DEAD"' in sw


def test_campaign_template_focus():
    import json
    import pytest
    from alphaflow.campaign import _in_focus
    from alphaflow.worker import Worker

    assert _in_focus("ethereum-cex-flow-0003", ["ethereum-"])
    assert not _in_focus("bsc-cex-flow-0008", ["ethereum-"])
    assert not _in_focus("ethereum-cex-flow-0003,bsc-cex-flow-0008", ["ethereum-"])
    assert _in_focus("bsc-cex-flow-0008", None)

    class _Store:
        def __init__(self, focus):
            self.row = None if focus is False else {"id": 1, "config": json.dumps({"template_prefixes": focus})}
        def active_campaign(self):
            return self.row

    w = Worker.__new__(Worker)
    w.cfg = {"meta_prefix": "af-", "bitmeta": {"criteria": {"sentence_min_chars": 20},
                                               "allowed_universes": ["MinCap20MVol2M_NF10"],
                                               "excluded_template_prefixes": ["ethereum-"]}}
    idea = lambda tpl: {"platform": "bitmeta", "meta": "af-x", "template": tpl, "sentence": "x" * 25,
                        "xml": '<Node type="universe" universeId="MinCap20MVol2M_NF10"/>'}
    w.store = _Store(False)                    # no campaign: ethereum stays excluded
    with pytest.raises(ValueError, match="excluded"):
        w._validate(idea("ethereum-cex-flow-0003"))
    w._validate(idea("bsc-cex-flow-0008"))
    w.store = _Store(["ethereum-"])            # ethereum campaign: ethereum allowed, the rest refused
    w._validate(idea("ethereum-cex-flow-0003"))
    with pytest.raises(ValueError, match="outside the campaign focus"):
        w._validate(idea("bsc-cex-flow-0008"))
    w.store = _Store(None)                     # unfocused campaign: as before
    with pytest.raises(ValueError, match="excluded"):
        w._validate(idea("ethereum-cex-flow-0003"))


def test_ethereum_start_date_needs_reason():
    import pytest
    from alphaflow.worker import Worker

    class _Store:
        def active_campaign(self):
            return None

    w = Worker.__new__(Worker)
    w.store = _Store()
    w.cfg = {"meta_prefix": "af-", "bitmeta": {"criteria": {"sentence_min_chars": 20}, "excluded_template_prefixes": []}}
    base = {"platform": "bitmeta", "meta": "af-x", "template": "ethereum-cex-flow-0003", "sentence": "x" * 25,
            "xml": '<Node type="load_template_data" name="eth.cex.flow"/>'}
    w._validate(dict(base, start_date=None))
    with pytest.raises(ValueError, match="start_date_reason"):
        w._validate(dict(base, start_date="20240101"))
    w._validate(dict(base, start_date="20240101", start_date_reason="2023: 2 coins a side"))
    w._validate(dict(base, start_date="20240101", mutation="sweep"))          # inherited by an auto child
    w._validate(dict(base, xml='<Node name="bsc.cex.flow"/>', template="bsc-cex-flow-0008", start_date="20240101"))
