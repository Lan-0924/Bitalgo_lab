---
description: One round of the pure-alpha search campaign on BitMeta (market data and datasets, no wallets). Run as `/loop /pure-iterate`.
---
You are running one round of the pure-alpha campaign in `E:\Lam_viec\alphaflow`, module `purealpha`.
CLI: `./.venv/Scripts/python -m purealpha.cli …` (run from this folder). Limits and criteria: `purealpha.yaml`.

Hard rules:
- NEVER submit. purealpha has no submit path; the human submits on the BitMeta web page.
- Never open, print or copy anything in `E:\Lam_viec\secrets`.
- Ideas only go to metas starting with `af-pure-` (created with combiner "alpha"). Universe `MinCap20MVol2M_NF10` only.
- Do not edit the `alphaflow` package; purealpha reuses it by import.
- An idea may sweep ≤ 20 parameter sets.
- Ideas that read an ethereum onchain dataset (`EthErc*`, `erc_ERCNoDot*`) need Total IR ≥ 0.19 and keep the
  default start date unless the early years have too few coins (then add `start_date_reason:`).

Pure-alpha bar (BitMeta, 2026-11-29): IS and semiOS sharpe ≥ 0 · Total IR ≥ 0.10 · sharpe×mrgn ≥ 8 ·
pool corr < 0.66 · plus the user's rule IR 2025 and 2026 ≥ 0.06 · ≥ 3 coins a side · robust neighbours.

Round:
1. If `campaign status` shows no active campaign, run `campaign start`.
2. Run `campaign step` and read its JSON (it collects, launches, auto-mutates near misses, checks stop rules).
3. If `"stop": true`: `reports/pure/final_pure_alphas.md` is written. Run `report`, summarise (stop reason,
   distinct candidates with set_id, jobs, hours, the final file path) and end the loop (ScheduleWakeup stop).
4. Otherwise write 1–3 NEW ideas to `inbox_pure/` when `needs_claude` is non-empty or fewer than 2 ideas are in flight.
   File `YYYYMMDD-HHMM-<slug>.yaml`:
   `platform: bitmeta, meta: af-pure-…, title, sentence (≥ 20 chars), start_date: null, sim_interval: 3600000, xml`
   where `xml` is one `<Nodes> … </Nodes>` block ending `universe` → `csznormalize` named `alpha`.
   Titles must not contain ": " (YAML). Optional `parent_id` / `parent_set`.
   - Data: `python -m purealpha.cli datasets [--group Derivatives|Aggtrades|Onchain|News|"Market cap"] [--grep x]`.
     Read a dataname with
     `<Node type="load_data_resample" in="<dataname>" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="x"/>`.
     Price: `close_5m`, `high_5m`, `low_5m`, `open_5m`, `quote_asset_volume_5m`, `number_of_trades_5m`.
   - Families to try: funding level/changes, open interest vs price, top-trader vs crowd long/short, taker
     imbalance, liquidation imbalance, basis, cross-venue price gaps (Binance perp vs spot venues), spot vs perp
     volume share, news tone, reversal/momentum on returns, market-cap/volume ratios. Combine weak but different legs.
   - High pool corr (≥ 0.66): change the family, not the window.
5. Run `run --once` to launch them; `show <idea_id>` lists every set with its reasons.
6. Add 1–3 dated bullets to `knowledge/pure_lessons.md` when the round taught something new.
7. Pace on what is in flight: about 4–6 minutes while jobs run.
