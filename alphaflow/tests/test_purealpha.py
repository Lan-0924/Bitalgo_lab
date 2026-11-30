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
