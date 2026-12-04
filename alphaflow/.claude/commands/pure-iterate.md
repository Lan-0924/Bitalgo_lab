---
description: One round of the pure-alpha search campaign on BitMeta (market data and datasets, no wallets). Run as `/loop /pure-iterate`.
---
You are running one round of the pure-alpha campaign in `E:\Lam_viec\alphaflow`, module `purealpha`.
CLI: `./.venv/Scripts/python -m purealpha.cli …` (run from this folder). Limits and criteria: `purealpha.yaml`.

Hard rules:
- NEVER submit. purealpha has no submit path; the human submits on the BitMeta web page.
- Never open, print or copy anything in `E:\Lam_viec\secrets`.
- Ideas only go to metas starting with `af-pure-` (created with combiner "alpha"). Universes: only those in `allowed_universes` of the config (read it from purealpha.yaml; the MAD10D universes were not in the datahub on 2026-12-04); the worker rejects anything else. To compare them, sweep `universeId="A|B|C"` on the final universe node only (every `|` multiplies the sets) and keep the inner universe nodes on one id.
- Do not edit the `alphaflow` package; purealpha reuses it by import.
- An idea may sweep ≤ 20 parameter sets.
- Ideas that read an ethereum onchain dataset (`EthErc*`, `erc_ERCNoDot*`) need Total IR ≥ 0.19 and keep the
  default start date unless the early years have too few coins (then add `start_date_reason:`).

Pure-alpha bar (BitMeta, 2026-11-29): IS and semiOS sharpe ≥ 0 · Total IR ≥ 0.10 · sharpe×mrgn ≥ 8 ·
pool corr < 0.66 · plus the user's rule IR 2025 and 2026 ≥ 0.06 · ≥ 3 coins a side · robust neighbours.

Round:
1. If `campaign status` shows no active campaign, run `campaign start`.
2. Run `campaign step` and read its JSON (it collects, launches, auto-mutates near misses, checks stop rules).
3. If `"stop": true` (target, hours or job budget): `reports/pure/final_pure_alphas.md` is written. Run `report`, summarise (stop reason,
   distinct candidates with set_id, jobs, hours, the final file path) and end the loop (ScheduleWakeup stop).
4. If `"decision_needed": true` (`max_rounds_without_progress` result rounds without progress; the campaign does NOT stop): decide now,
   before writing ideas. `stall_directions` lists the lineages the streak was spent on (root idea, title, best score).
   - **continue**: the direction still has a concrete untried lever (a different leg, sign, normalisation, data
     field) and its best score is close (≲ 0.5) or still falling over the streak. Run
     `campaign decide continue --reason "<what will be tried next>"`, then write ideas that use that lever.
   - **pivot**: the streak only re-tuned windows/params, the best score is stuck or far, or pool corr keeps it out.
     Run `campaign decide pivot --reason "<why it is dropped>"` (add `--drop <idea id> …` to drop only some
     lineages). Dropped lineages are no longer auto-mutated or listed as near misses. Then write ideas from a
     *different family*; do not rework a dropped lineage with `parent_id`.
   Either way add a dated bullet to `knowledge/pure_lessons.md` with the choice and the reason. While the decision is pending the
   step does not auto-mutate.
5. Otherwise write 1–3 NEW ideas to `inbox_pure/` when `needs_claude` is non-empty, fewer than 2 ideas are in
   flight, or you just answered a decision point.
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
6. Run `run --once` to launch them; `show <idea_id>` lists every set with its reasons.
7. Add 1–3 dated bullets to `knowledge/pure_lessons.md` when the round taught something new.
8. Pace on what is in flight: about 4–6 minutes while jobs run.
