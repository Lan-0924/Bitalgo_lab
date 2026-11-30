# purealpha — BitMeta pure alphas

Pure alpha = a BitMeta meta with combiner **alpha**: one formula on market data and datasets (funding, open
interest, long/short, liquidations, trades, cross-venue gaps, market cap, news, ethereum/bsc onchain datasets).
No wallets, no template. This package adds them **next to** alphaflow without changing it: it imports alphaflow's
client, store, criteria, scoring, mutation and campaign helpers, and keeps its own config, DB, inbox and reports.

| | alphaflow | purealpha |
|---|---|---|
| config | `config.yaml` | `purealpha.yaml` |
| DB | `data/alphaflow.db` | `data/purealpha.db` |
| inbox | `inbox/` | `inbox_pure/` |
| reports | `reports/` | `reports/pure/` |
| metas | `af-…` (template) | `af-pure-…` (combiner alpha) |
| loop command | `/alpha-iterate` | `/pure-iterate` |
| submit | `alphaflow approve` (human) | none — submit on the web page |

## Commands
```
.venv\Scripts\python -m purealpha.cli run --once            # ingest inbox_pure/, launch, collect
.venv\Scripts\python -m purealpha.cli status | show <idea_id> | report | final
.venv\Scripts\python -m purealpha.cli datasets --group Derivatives
.venv\Scripts\python -m purealpha.cli campaign start | step | status | stop
.venv\Scripts\python -m pytest -q tests/test_purealpha.py
```
Automatic search: start Claude Code in `E:\Lam_viec\alphaflow` and run `/loop /pure-iterate`.

## Idea file (`inbox_pure/*.yaml`)
```yaml
platform: bitmeta
meta: af-pure-funding-1
title: funding averaged over 1 or 3 days, crowded longs short
sentence: Coins whose perpetual funding stays high are crowded with leveraged longs; short them.
start_date: null
sim_interval: 3600000
xml: |
  <Nodes>
    <Node type="load_data_resample" in="fundingRate_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="f"/>
    <Node type="rolling_mean" in="f" window="24|72" out="fm"/>
    <Node type="universe" in="fm" universeId="MinCap20MVol2M_NF10" out="fu"/>
    <Node type="csrank" in="fu" out="R"/>
    <Node type="flip" in="R" out="S"/>
    <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
    <Node type="csznormalize" in="Su" out="alpha"/>
  </Nodes>
```
Checked at ingest: one `<Nodes>` block, no wallet/template nodes, unique `out=`, inputs defined before use, a
universe node, `alpha` = `csznormalize`, allowed universes, ≤ 20 sets, sentence ≥ 20 characters, `af-pure-` meta.

## Criteria (`purealpha.yaml`)
Platform submit checks for pure alphas: IS and semiOS sharpe ≥ 0, Total IR ≥ 0.10 (0.075 until 27/11/2026),
sharpe×mrgn ≥ 8, pool corr < **0.66** (mnp ideas: 0.5), sentence ≥ 20 characters; no 100-wallet floor.
Kept from the user's rules: IR of 2025 and 2026 ≥ 0.06, ≥ 3 coins a side, robust neighbours (80 % of the IR bar).
Conservative extra: an idea reading an ethereum onchain dataset is held to IR ≥ 0.19.
Production re-runs a submitted pure alpha in its own simulator: check its performance there after submitting.

## API (read from the web app's JS, 2026-11-29)
- `GET /api/workspace` → `samples`: the cosmos sample is `{name: "Cosmos", kind: "cosmos"}`.
- Create: `POST /api/ideas {name, copyFrom: "Cosmos", combiner: "alpha", also: []}`
  (without `copyFrom` → 400 "a meta is made from a template or from Cosmos").
- The meta: `kind: cosmos`, `combiner: alpha`, window start 20210101, IS end 20241231, end 20260601, a starter
  `select1` (close_5m reversal). An idea's block is `<Nodes>…</Nodes>`, returned in the select's `cosmos` field.
- Save / run / sets / portfolio / corr use the same endpoints as every meta (see `knowledge/api_notes.md`).
- The dataset panel copies nodes as
  `<Node type="load_data_resample" in="<dataname>" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="…"/>`.
