"""Offline tests for purealpha (no network)."""
import json

import pytest

from alphaflow.config import load_config
from purealpha.client import PureBitMetaClient
from purealpha.worker import PureWorker, check_nodes_xml, n_sets, reads_eth_datasets

GOOD = """<Nodes>
  <Node type="load_data_resample" in="fundingRate_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="f"/>
  <Node type="rolling_mean" in="f" window="24|48" out="fm"/>
  <Node type="flip" in="fm" out="S"/>
  <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>"""


@pytest.fixture()
def worker(tmp_path):
    cfg = load_config("purealpha.yaml")
    cfg["db_path"] = str(tmp_path / "p.db")
    cfg["inbox_dir"] = str(tmp_path / "inbox")
    cfg["bitmeta"]["allowed_universes"] = ["MinCap20MVol2M_NF10"]   # independent of the live campaign's universes
    return PureWorker(cfg)


def idea(**kw):
    d = {"platform": "bitmeta", "meta": "af-pure-test", "title": "t",
         "sentence": "Coins with crowded longs (high funding) fall next; short them.", "start_date": None,
         "sim_interval": 3600000, "xml": GOOD}
    d.update(kw)
    return d


def test_good_idea_passes(worker):
    worker._validate(idea())


def test_counts_sets():
    assert n_sets(GOOD) == 2


@pytest.mark.parametrize("xml,msg", [
    (GOOD.replace("<Nodes>", "<Combo><Nodes>"), "one <Nodes>"),
    (GOOD.replace('out="alpha"', 'out="beta"'), "alpha"),
    (GOOD.replace('type="csznormalize"', 'type="csrank"'), "csznormalize"),
    (GOOD.replace("MinCap20MVol2M_NF10", "MinCap50MVol5M"), "not allowed"),
    (GOOD.replace('out="fm"', 'out="f"'), "same out"),
    (GOOD.replace('in="fm"', 'in="zz"'), "before it is defined"),
    (GOOD.replace("<Nodes>", "<Nodes><!-- a -- b -->"), "comment"),
])
def test_bad_xml_rejected(xml, msg):
    with pytest.raises(ValueError, match=msg):
        check_nodes_xml(xml, ["MinCap20MVol2M_NF10"])


def test_meta_prefix_and_template(worker):
    with pytest.raises(ValueError, match="af-pure-"):
        worker._validate(idea(meta="af-eth-x"))
    with pytest.raises(ValueError, match="template"):
        worker._validate(idea(template="ethereum-cex-flow-0003"))


def test_too_many_sets(worker):
    xml = GOOD.replace('window="24|48"', 'window="1|2|3|4|5|6|7"').replace('in="f" window', 'in="f" window')
    xml = xml.replace('<Node type="flip" in="fm" out="S"/>', '<Node type="flip" in="fm|f|fm" out="S"/>')
    with pytest.raises(ValueError, match="parameter sets"):
        worker._validate(idea(xml=xml))


def test_eth_dataset_start_date_rule(worker):
    xml = GOOD.replace("fundingRate_5m", "EthErcSwapToken.buy_amount_5m")
    assert reads_eth_datasets(xml, ["EthErc"])
    with pytest.raises(ValueError, match="start_date_reason"):
        worker._validate(idea(xml=xml, start_date="20240101"))
    worker._validate(idea(xml=xml, start_date="20240101", start_date_reason="before 2022: 3 coins a side"))


def test_eth_bar_demotes(worker):
    xml = GOOD.replace("fundingRate_5m", "EthErcSwapToken.buy_amount_5m")
    iid = worker.store.add_idea(platform="bitmeta", meta="af-pure-test", xml=xml, sentence="x" * 30, status="done")
    rows = {"Total": {"ir": 0.12, "sharpe": 2.3, "mrgn": 5}, "IS": {"sharpe": 1}, "semiOS": {"sharpe": 1}}
    worker.store.upsert_set(iid, "0", metrics=rows, reasons=[], verdict="pass", candidate=1, distinct_ok=1, score=0)
    worker._eth_bar()
    s = worker.store.sets_for(iid)[0]
    assert s["candidate"] == 0 and "reads ethereum datasets" in json.loads(s["reasons"])[0]


def test_client_never_submits():
    c = PureBitMetaClient.__new__(PureBitMetaClient)
    with pytest.raises(PermissionError):
        c.submit("af-pure-x", "select1", 0)


def test_no_progress_decision_point(worker, monkeypatch):
    """5 flat rounds no longer stop the campaign: they raise a keep-or-drop decision (alphaflow + purealpha)."""
    from alphaflow import campaign as af
    from purealpha import campaign as pc
    sent = []
    monkeypatch.setattr(af.notify, "send", lambda cfg, msg: sent.append(msg))
    db = worker.store.db
    cid = worker.store.start_campaign({"max_rounds_without_progress": 5})
    for iid, parent, title in ((1, None, "funding"), (2, 1, "funding sweep"), (3, None, "basis")):
        db.execute("INSERT INTO ideas (id, platform, meta, title, xml, xml_hash, status, parent_id, campaign_id) "
                   "VALUES (?, 'bitmeta', 'af-pure-t', ?, 'x', ?, 'done', ?, ?)", [iid, title, f"h{iid}", parent, cid])
    db.commit()
    snap = {"streak_ideas": []}
    af.track_stall(snap, [2, 3], progressed=False)
    assert {d["root_id"] for d in af.stall_directions(worker, snap)} == {1, 3}

    cc = {"max_rounds_without_progress": 5}
    assert af.no_progress_rule(worker, cid, snap, cc, 4, "purealpha") is None and not snap.get("decision_pending")
    assert af.no_progress_rule(worker, cid, snap, cc, 5, "purealpha") is None and snap["decision_pending"]
    af.no_progress_rule(worker, cid, snap, cc, 6, "purealpha")
    assert len(sent) == 1                                   # notified once per decision point
    assert af.no_progress_rule(worker, cid, {}, {**cc, "on_no_progress": "stop"}, 5, "x").startswith("no progress")
    assert af.no_progress_rule(worker, cid, {}, {"max_rounds_without_progress": None}, 99, "x") is None

    worker.store.update_campaign(cid, rounds_without_progress=5, config=json.dumps(snap))
    assert "error" in pc.decide(worker, "continue", "short")    # a reason is required
    out = pc.decide(worker, "pivot", "funding lineage flat for 5 rounds", drop=[2])
    assert out["dropped"] == [1] and af._abandoned_roots(worker) == {1}
    c = worker.store.active_campaign()
    s = json.loads(c["config"])
    assert c["rounds_without_progress"] == 0 and not s["decision_pending"] and s["decisions"][0]["choice"] == "pivot"
    af.track_stall(s, [], progressed=True)
    assert s["streak_ideas"] == []


def test_forbidden_dataset_rejected(worker):
    # production has no news data: every news-based pure alpha failed there (2026-12-01)
    xml = GOOD.replace("fundingRate_5m", "news_coin_net_title_5m")
    with pytest.raises(ValueError, match="production does not have"):
        worker._validate(idea(xml=xml))
    xml = GOOD.replace("fundingRate_5m", "fundingRate_5m|news_coin_net_body_5m")
    with pytest.raises(ValueError, match="production does not have"):
        worker._validate(idea(xml=xml))


def test_universe_sweep_checks_each_id():
    ok = GOOD.replace('universeId="MinCap20MVol2M_NF10"', 'universeId="MinCap20MVol2M_NF10|MinCap50MVol5M_NF10"')
    check_nodes_xml(ok, ["MinCap20MVol2M_NF10", "MinCap50MVol5M_NF10"])
    with pytest.raises(ValueError, match="not allowed"):
        check_nodes_xml(ok, ["MinCap20MVol2M_NF10"])
