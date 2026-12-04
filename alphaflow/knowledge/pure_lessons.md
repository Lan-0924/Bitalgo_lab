# Pure-alpha lessons (BitMeta combiner "alpha")

## Platform
- 2026-11-29: a pure-alpha meta is created with `copyFrom: "Cosmos"` + `combiner: "alpha"`; it opens with a starter
  select1 (close_5m pct_change reversal, 4 sets). Window 2021-01-01 → 2026-06-01, IS ends 2024-12-31, bar 1h.
- Submit bar: IS/semiOS sharpe ≥ 0, Total IR ≥ 0.10, sharpe×mrgn ≥ 8, pool corr < 0.66. Production re-runs it.
- 2026-11-29 smoke test (idea 1, `af-pure-funding-1`): flip(rank(Binance funding mean 24|72h)) → sharpe ≈ 0
  (IR 0.01 / 0.00), ~75 coins a side, yet **pool corr 0.57** (alpha7002) — plain funding is already in the pure pool.
  Corr, portfolio (yearly rows 2021–2026 + IS/semiOS rows) and sets endpoints all work on pure metas; the corr
  response carries `limit: 0.66`.

## Campaign pure #1 (2026-11-29 21:55)
- 22:01 round 1: OI vs price (idea 2), top trader vs crowd long/short (3), perp taker-buy share (4) all ≈ 0
  (IR ≤ 0.04) and **mrgn tiny (0.03–0.5)**: hourly-recomputed signals turn over too fast for sharpe×mrgn ≥ 8.
  Liquidation imbalance reversal (5, flipped) best: IR 0.05–0.07 but the book thins to 2–6 coins a side at
  24–72h windows (most coins have no liquidation most hours). Next: slow signals with decay (low vol, basis change,
  volume surge × return).
- 22:07 round 2: **basis-change reversal** (idea 8: flip(rank(decay12(Δ24h of 6h-mean basis_bps)))) sharpe 1.72, IR 0.09,
  IS 2.1 but semiOS ≈ 0, mrgn 2.1–2.5, 73 coins a side. **Volume surge × day return, reversal** (idea 9) sharpe 1.15,
  IR 0.06, semiOS 0.76. Low realised vol (idea 7, rolling_std works) ≈ 0 either sign. Liquidation lineage stays at
  IR ≤ 0.07 with 1–3 coins a side. Ideas 12 (basis + volume-surge mix ± funding change) and 13 (perp vs OKX spot gap z).
- 22:14 round 3: IR 0.10 reached three ways — perp-over-OKX-spot gap z168 reversal (set 76: sharpe 1.91, IS 2.1 /
  semiOS 1.15, 46 coins a side), basis Δ + volume-surge mix (72), basis Δ with decay 24 (67) — but all stop at
  **sharpe×mrgn 3.6–6.7** (mrgn ~2–3.5 at 1h). 2025 IR is also weak (0.02–0.05). Funding-change leg hurts.
  Next: same legs on 4h and 1d bars (simInterval), which cut turnover.
- 22:21 round 4: **longer bars fix the margin.** perp-over-OKX-spot gap z reversal on a 4h bar (idea 16 set 1 = 87:
  z 42 bars, decay 6): sharpe 2.1, IR 0.11, IS 2.29 / semiOS 0.96, 2025/2026 IR pass, but sharpe×mrgn 5.27 (mrgn 2.5).
  On a 1d bar (idea 17 set 0 = 92: gap z 7 d + basis Δ1d, decay 2): mrgn 5.6, sharpe×mrgn 8.5 passes, IR 0.08.
  Adding the volume-surge leg hurts on 4h. Idea 20: gaps against several spot venues summed (OKX, WhiteBIT, LBank).
- 22:27 round 5: the gap family plateaus — 4h decay 12|18 drops IR to 0.06–0.08; 1d sweep (idea 19) IR 0.06–0.08 with
  mrgn 4.3–6; summing OKX + WhiteBIT + LBank gaps (idea 20) loses coins (33–41 a side) and IR (≤ 0.09).
  On a 1d bar a load_data_resample of a _5m flow (volume, liquidations) reads only the last 5-minute value: use state
  variables (price, OI, ratios, market cap) or daily datasets on 1d bars. Ideas 23–26: turnover, momentum skipping
  the last day, top-vs-crowd and OI-vs-price, all on 1d.
- 22:34 round 6: MarketCap is a *daily* dataset (interval 86400000, to 2026-04-30): read with intervalTime="86400000"
  window="1"; with the 5m settings every set came back without rows (idea 23). Basis + volume-surge mix sweep
  (idea 21): IR 0.10 at almost every cell (robust) but 2025 IR 0.02 and sharpe×mrgn 4.5–5.3. Momentum 7|28d
  skipping the last day (24) ≈ 0; top-vs-crowd on 1d (25) negative both signs.
- 22:38 round 7: turnover read correctly (idea 29) ≈ 0 either sign; OI-vs-price on 1d (26) ≈ 0; CMC volume surge leg
  hurts the 1d gap+basis mix (30: IR 0.08 → 0.04–0.05). Best so far stays set 87 (4h gap: IR 0.11, sharpe×mrgn 5.3)
  and set 92/151 (1d gap+basis: IR 0.08, sharpe×mrgn 8.6). After 31 jobs: price/volume/derivatives factors at
  1h–1d give IR ≤ 0.11 with mrgn ≤ 3 (1h–4h) or IR ≤ 0.08 with mrgn ~5.6 (1d) — no set passes both yet.
- 22:55 round 9–10: 8h and 12h bars do *not* sit between 4h and 1d: gap+basis IR 0.07–0.08 with mrgn 1.3–3.1 (worse
  than both). The set-155 recipe on 4h drops to IR 0.06–0.07. The 1d margin (5.6) seems specific to daily
  rebalancing of the gap+basis book. Trying bsc onchain datasets (IR bar 0.10): DEX net-buy share, receiver growth.
- 23:01 round 11: news tone (idea 37) IR 0.03 with 21–32 coins a side; bsc DEX net-buy share (40) IR ≤ 0.05 with
  16–19 coins; bsc receiver growth (41) ≈ 0. Pure alphas cannot use mnp steps (`hold threshold` would cut turnover):
  the pure combo is a fixed `<Mnp moduleId="mnpSimple"/>`. Next: 1d gap variants (median, + Bybit spot gap).
- 23:09 round 12: 1d gap+basis plateau — mean vs median gap, z 5|7, decay 2|3 all IR 0.07–0.08 (mrgn 4.7–6.2);
  adding the Bybit-spot gap (from 2022) cuts IR to 0.03–0.04. Idea 46: 1h mix of the two IR≈0.10 families
  (gap z168 + basis Δ + volume surge).
- 23:16 round 13: **1h mix of gap z168 + basis Δ + volume surge** (idea 46) lifts IR to 0.13–0.14 (set 224: sharpe
  2.67, IS 3.06 / semiOS 0.76, 49 coins a side) — the two families add up — but mrgn falls to 1.7 (sharpe×mrgn
  4.0–5.0). Testing `resample_type="resample_mean"` window 288 on a 1d bar (idea 47) to average the day instead of
  reading its last 5 minutes.
- 23:21 round 14: `resample_type="resample_mean"` window 288 is accepted (the run worked) but makes the 1d gap+basis
  book worse (IR 0.05–0.06, mrgn 2.3–3.3 vs 0.08 / 5.6 with resample_last_valid).
- **Campaign pure #1 stopped: no progress for 5 rounds with results — 0 alphas, 46 jobs, 1.45 h.** The binding
  constraint is sharpe×mrgn ≥ 8: market-data signals that reach IR ≥ 0.10 do so at 1h–4h with mrgn 1.7–2.7
  (best sharpe×mrgn 5.5: set 155 basis Δ + volume surge, IR 0.11; set 87 4h gap, IR 0.11; set 224 1h
  gap + basis + volume, IR 0.14 but mrgn 1.7); the only books with mrgn ≥ 5 are 1d gap+basis, capped at IR 0.08.
  Dead ends: funding level/change, OI vs price (1h, 1d), top trader vs crowd (1h, 1d), taker share, realised vol,
  momentum, turnover, news tone, bsc DEX net buy, bsc receivers, liquidations (too sparse), 8h/12h bars.
  Next campaign ideas: pool corr was never measured (no set passed perf) — check it on the near misses first; then
  look for slower state variables with real cross-sectional spread on 1d (e.g. OI / market cap, funding × basis
  regimes, supply changes from MarketCap.circulating_supply, mint/burn datasets).

## Campaign pure #2 (2026-11-29 23:30, delta datasets only: *_DeltaAggtrade price gaps)
- Pool corr of the delta near misses (measured by hand before the start): set 224 (1h gap + basis + volume) 0.42,
  set 87 (4h OKX gap) 0.52, set 155 (basis + volume, no gap) 0.63 — the gap family has room under the 0.66 bar.
- Round 1: venue sweep of the set-87 recipe (7 venues), gap-statistic sweep on OKX (median, skew, std, mean_abs,
  q25, q75; both signs), reversed gap (OKX trades vs Binance perp) and the OKX+Bybit spot vwap gap.
- 23:30: **set 232** = rank z42(okx_spot_usdt_binance_usdm_usdt.delta_mean, i.e. the gap seen from OKX spot trades),
  *not* flipped, decay 6, 4h bar: sharpe 2.67, IR 0.14, mrgn 3.32 → **sharpe×mrgn 8.86 passes** (first pure set to),
  IS 3.06 / semiOS 1.15, 51 coins a side; fails only 2026 IR 0.02 (yearly IR 0.11 / 0.34 / 0.18 / 0.10 / 0.08 / 0.02
  from 2021: a decaying edge). OKX+Bybit spot vwap gap (233, flipped): IR 0.10, s×m 3.3. Next: 232 + the set-87 leg
  (strong in 2025–26), and the spot-over-perp gap on KuCoin / Crypto.com.
- 23:37 round 2: venue sweep (idea 48): only OKX works for the Binance-side gap (IR 0.11); LBank/XT 0.07,
  WhiteBIT 0.06, BigONE/BTCTurk thin (26–30 coins). Gap statistics (49): median / q25 / q75 ≈ mean (IR 0.10, flipped),
  skew and std ≈ 0. Sweep of 232 (51): z 28–63 × decay 4–9 all IR 0.11–0.14 — robust — but only decay ≥ 6 gets
  mrgn > 3 and those lose 2026 IR (0.01–0.02). **KuCoin spot over Binance perp** (53, set 267, from 2022-08):
  sharpe 2.48, IR 0.13, 78 coins a side, yearly OK, sharpe×mrgn 6.08. Two-sided OKX mix (52): s×m ≤ 6.8.
  Idea 56: OKX + KuCoin spot-over-perp legs, csznormalize + fillna 0 so a venue's missing coins stay neutral.
- 23:45 round 3: **correction** — the worker fetches yearly rows only for sets that pass every other check, so a near
  miss that fails sharpe×mrgn has *untested* 2025/2026 IR (I wrongly called sets 87/267 yearly-OK). Fetched by hand:
  the whole gap family decays — 2025 IR 0.04–0.09 and 2026 IR −0.01–0.07 everywhere (KuCoin 267: 0.09 / −0.01; OKX
  Binance-side 256: 0.04 / 0.06; Crypto.com 269: 0.04 / 0.07). OKX + KuCoin fillna mix (56): IR 0.14, mrgn 3.2,
  s×m ≥ 8 in 4 of 6 sets, but 2026 IR 0.00–0.02. The only leg strong in both years is the **liquidation-imbalance
  reversal** (set 36: 2025 0.16, 2026 0.11) — sparse alone, so idea 59 adds it as a fillna-0 leg to the gap.
- 23:53 round 4: **gap + liquidation fillna mix works on the years**: set 291 (OKX-spot gap z42 + flipped
  liquidation imbalance mean 18 bars, each csznormalize + fillna 0, decay 6, 4h): sharpe 1.91, IR 0.10, IS 2.1 /
  semiOS 1.34, 82/75 coins, **2025 IR 0.06, 2026 IR 0.10** — only sharpe×mrgn 7.54 < 8. Liq window 6 keeps 2026 weak
  (0.02); liq ×2 lowers Total IR to 0.07–0.08. Idea 62 sweeps liq window × decay around 291.
- 00:00 round 5: sweep around 291 (idea 62): **303** (liq 18, decay 8) IR 0.10, mrgn 4.64, s×m 8.86, 2025 IR 0.05 —
  one yearly point short; **307** (liq 27, decay 10) s×m 8.3, IR 0.09. Longer decay lifts mrgn (3.3 → 4.8) at a small
  IR cost. Idea 64: add the KuCoin spot gap leg (fillna 0) for 2025.
- Campaign 2 limits changed by the user (00:00): run the full 6 h, no job cap, no target cap (as many independent
  alphas as possible), the 5-rounds-without-progress rule off (`campaign set` overrides; Claude decides to refine or
  switch). Still market data only.
- 00:06 round 6: **first pure candidate, set 317** (idea 64 set 0, `af-pure-delta-2`): 4h bar, csznormalize+fillna0 legs
  OKX spot gap z42 + KuCoin spot gap z42 + flipped liquidation imbalance mean 18, decay 8: sharpe 2.1, IR 0.11,
  mrgn 4.26 (s×m 8.95), IS 2.29 / semiOS 1.34, 2025/2026 IR 0.07 / 0.09, 77 coins a side, **pool corr 0.46**.
  Neighbours: decay 10 → IR 0.09, liq ×2 → 0.09, liq 27 → 0.10 (robust). The liquidation leg is what holds 2025–26.
  For independent alphas next: same liquidation stabiliser on other families (basis + volume; other venues' gaps).
- 00:13 round 7: basis + volume + liquidation on 4h (idea 66) IR 0.06–0.07; Crypto.com + XT gaps + liquidation (67)
  IR 0.06–0.07. pnl corr with 317: 303/307 0.84/0.75 (same family), KuCoin 267 0.65, OKX-spot 251 0.57,
  Binance-side OKX 256 0.54, Crypto.com 269 0.21, basis+volume 155 0.13, liquidation 36 0.14. Ideas 70 (256 + liq,
  longer decay) and 71 (155 + liq on 1h) aim at a second independent alpha.
- 00:20 round 8: Binance-side OKX gap + liquidation (idea 70, 342) IR 0.09, s×m 7.1; basis + volume + liquidation on
  **1h** (71, 346) IR 0.10, mrgn 3.5 (the liquidation leg + decay 12 lifts 1h mrgn from ~2.6), s×m 6.7, 2025 IR 0.03.
  Idea 74: the 1h set-224 recipe (IR 0.14) + liquidation with decay 12–24.
- 00:26 round 9: **1h gap + basis + volume + liquidation** (idea 74): sets 356/357 (liq 24, decay 12/18) sharpe
  2.29/2.1, IR 0.12/0.11, mrgn 3.76/4.45 (s×m 8.6/9.3), IS 2.67 — pass everything but **2025 IR 0.04**. Liquidation +
  long decay turned the IR-0.14 / mrgn-1.7 recipe into a margin-passing one. Idea 76: liq ×2, liq 12|24 for 2025.
- 00:32 round 10: **second pure candidate, set 374** (idea 76 set 3, `af-pure-liq-3`): 1h bar, csznormalize+fillna0 legs
  Binance-side OKX gap z168 (flipped) + basis Δ24 (flipped) + volume surge × return (flipped) + 2 × flipped
  liquidation imbalance mean 12 h, decay 18: sharpe 2.1, IR 0.11, mrgn 4.32 (s×m 9.1), IS 2.48 / semiOS 1.34,
  2025/2026 IR 0.06 / 0.08, 79/77 coins, **pool corr 0.54, pnl corr 0.32 with 317**. Siblings 377/378 pass too.
  Liquidation ×2 over 12 h is what lifted 2025 from 0.04 to 0.06.
- pnl corr map: 342 (4h Binance-side gap + liq) 0.84 with 317 — every 4h OKX gap leg is one family; 374 ≈ the
  basis+volume family (0.87 with 155, 0.94 with 346/359). Still free: Crypto.com gap (0.21 / 0.10), liquidation
  alone (0.14 / 0.15), KuCoin vs 374 (0.19). Ideas 77–78: Crypto.com gap + liquidation on 4h and 1h.
- 00:39 round 11: **third pure candidate, set 390** (idea 78 set 5, `af-pure-cdc-1`): 1h bar, Crypto.com spot over
  Binance perp z168 + 2 × flipped liquidation imbalance mean 12 h (csznormalize + fillna 0), decay 24: sharpe 1.91,
  IR 0.10 (curve 0.138), mrgn 4.52 (s×m 8.6), IS 1.72 / semiOS 2.67, yearly IR 0.13 / 0.04 / 0.11 / 0.12 / 0.15 / 0.13,
  ~75/67 coins, **pool corr 0.24**, pnl corr 0.25 / 0.10 with 317 / 374. Recipe: one gap leg + liquidation ×2 (12 h)
  on 1h, decay 18–24. On 4h the same pair is weak (IR 0.05). Ideas 79–80: the recipe on KuCoin, XT, LBank.
- 00:46 round 12: **fourth pure candidate, set 391** (idea 79 set 0): 1h, KuCoin spot over Binance perp z168 +
  flipped liquidation mean 12 h ×1, decay 18: sharpe 2.48, IR 0.13, IS 2.67 / semiOS 2.67, yearly 0.12 / 0.13 / 0.25 /
  0.15 / 0.16 / 0.07, pool corr 0.46, pnl corr 0.48 / 0.16 / 0.59 with 317 / 374 / 390. All 4 sets of idea 79 pass.
  XT Binance-side gap + liq ×2 (396) passes but is 0.76 with 390 — the liquidation ×2 leg ties the 1h alphas;
  LBank IR 0.08. Ideas 81–82: liquidation ×1 with heavier gap legs (XT/WhiteBIT/BigONE; OKX spot) on 1h.
- 00:53 round 13: **fifth pure candidate, set 405** (idea 82 set 0, `af-pure-cdc-2`): 1h, OKX spot over Binance perp
  z168 + flipped liquidation mean 12 h ×1, decay 18: sharpe 2.87, IR 0.15, mrgn 3.35 (s×m 9.6), IS 3.25 / semiOS 2.1,
  yearly 0.13 / 0.36 / 0.20 / 0.10 / 0.14 / 0.06, pool corr 0.53, pnl corr 0.45–0.58 with the four others.
  The 1h "one spot-over-perp gap + liquidation" recipe works on OKX, KuCoin and Crypto.com (the venues whose spot
  leads). Binance-side gaps vs XT (IR 0.12, s×m 6.05), WhiteBIT (0.10, s×m ≤ 3.9), BigONE (0.04) with liq ×1 fail mrgn.
- 01:01 round 14: **sixth pure candidate, set 411** (idea 83 set 2): 1h, XT Binance-side gap z168 (flipped) ×1 +
  liquidation ×1 (12 h), **decay 36**: sharpe 2.29, IR 0.12, mrgn 4.04 (s×m 9.25), IS 2.1 / semiOS 3.25, yearly 0.08 /
  0.20 / 0.13 / 0.08 / 0.16 / 0.19, pool corr 0.41, pnl corr ≤ 0.57 with the others. A longer decay (36) is what
  lifted the XT leg's margin. OKX+Bybit spot vwap gap + liq (84): passes perf at s×m 7.4 but 0.75–0.76 with 390/405.
- 01:08 round 15: LBank / WhiteBIT with the 411 recipe (idea 85): IR 0.10 at decay 48 but s×m 6.8–7.1. Binance perp vs
  Bybit perp gap (86): ≈ 0 either sign (IR ≤ 0.05) — perp-vs-perp carries no edge. Idea 88: LBank + WhiteBIT summed, decay 48|72.
- 01:15 round 16: buyer share of Binance perp trades + liquidation (idea 89) ≈ 0 either sign — the liquidation leg does
  not carry IR alone at 1h; the gap legs do. LBank + WhiteBIT (88): s×m 5.6–7.9, no pass. Idea 91: venue activity
  (delta_count on OKX / KuCoin spot) both signs + liquidation.
- 01:21 round 17: **venue activity** (delta_count summed 24 h, z168) is a new family: KuCoin spot activity surge
  *shorted* + liquidation, decay 36 (idea 91, set 454): sharpe 1.72, IR 0.09, mrgn 5.07 (s×m 8.7), 83/79 coins —
  only IR short; OKX activity weaker (IR ≤ 0.07). Slow OKX spot gap z504|720 (92) loses 2026 (−0.02–0.01).
  Idea 94: KuCoin + Crypto.com / OKX activity legs together.
- 01:28 round 18: activity sweep around 454 (idea 93): IR 0.08–0.09 everywhere, semiOS fades with longer decay (0.0–0.96);
  KuCoin + Crypto.com / OKX activity (94) IR ≤ 0.07. Plateau → idea 97 uses the activity leg as a third leg on the
  391 (KuCoin gap) and 411 (XT gap) recipes.
- 01:34 round 19: the activity leg added to the 391 / 411 recipes (idea 97) kills 2026 (IR −0.10 to 0.05) though Total
  IR rises to 0.12 — activity family dropped. Ideas 99–100: change of the gap (24 h) and basis *level* z168, with liquidation.
- 01:41 round 20: **seventh pure candidate, set 489** (idea 100 set 0, `af-pure-gap-3`): 1h, basis *level* (6 h mean,
  z168 against its own week) flipped + liquidation ×1, decay 24: sharpe 2.48, IR 0.13, mrgn 3.91 (s×m 9.7),
  IS 2.87 / semiOS 1.34, yearly 0.07 / 0.37 / 0.17 / 0.10 / 0.06 / 0.11, pool corr 0.54, pnl corr 0.35–0.61 with the six
  others. Decay 36 (490) passes too. The 24 h change of the spot gap (99) IR 0.08 with 105 coins a side.
  Ideas 102–103: the same own-week level recipe on funding and on the top-trader long-short ratio.
- 01:47 round 21: gap *change* (KuCoin, 24 h, 6 h mean) + liq at decay 72 (set 495): **mrgn 8.03**, 93–99 coins a side, but
  IR 0.08 — the slowest-trading pure book so far. Funding level z168 + liq (102) IR 0.06; top-trader ratio level (103)
  negative both signs. Ideas 106–107: gap change summed over venues; basis volatility and OI level vs own week.
- 01:54 round 22: KuCoin gap-change sweep (104): IR 0.08–0.09 everywhere, **mrgn 10.2–10.4 at decay 108** (90–97 coins) —
  a very cheap book one IR point short. Summing OKX + KuCoin (+ Crypto.com) changes (106) does not add IR (0.07–0.09).
  Basis volatility and OI level vs own week + liq (107) ≈ 0. Idea 110: gap change + 489's basis-level leg.
- 02:01 round 23: gap-change sweeps (108, 109) stay at IR 0.08–0.09 with mrgn up to 11.2 at decay 162 — a plateau.
  Gap change + basis level + liq (110, set 538) passes perf (IR 0.11, pool 0.64) but is not distinct (≥ 0.7 with 489).
  Ideas 113–114: Binance spot share of spot+perp volume, and spot taker-buy share, each z168 both signs + liquidation.
- 02:07 round 24: Binance spot share of spot+perp volume + liq (113) IR ≤ 0.07; spot taker-buy share (114) ≤ 0.04;
  funding / OI own-week sweeps (111, 112) ≤ 0.08. Ideas 117–118: Coinbase / Bitfinex USD premium over the Binance perp,
  and cross-venue funding differentials (OKX, Gate.io minus Binance), each + liquidation.
- 02:14 round 25: **Coinbase USD premium** (coinbase close / Binance perp close, 6 h mean, z168, unflipped) + liq (idea 117,
  set 580): sharpe 2.48, IR 0.13, IS 2.48 / semiOS 2.87, s×m 9.3 — fails only 2026 IR (−0.01 to −0.04). Bitfinex weaker
  (IR ≤ 0.09). **Funding differential** OKX minus Binance, flipped, + liq (118, set 589): IR 0.10, mrgn 6.2, robustness
  untested (auto probe queued). Gate.io differential IR 0.08. Spot-share sweep (116) ≤ 0.08.
- 02:22 round 26: **eighth pure candidate, set 601** (idea 120 set 0, robust probe of 589, `af-pure-usd-1`): 1h, OKX-minus-
  Binance funding differential (funding_rate_stats.mean, 16 h mean, z168) **flipped** + liquidation ×1, decay 16:
  sharpe 2.1, IR 0.11, mrgn 4.78, IS 2.1 / semiOS 2.1, yearly 0.21 / 0.13 / 0.10 / 0.02 / 0.06 / 0.21, **pool corr 0.24**,
  pnl corr −0.18…0.45 with the others (most independent so far). All 9 probe sets pass.
- Coinbase premium + funding diff + liq (612) passes but 0.85 with 601; Coinbase + liq ×2 (610) 0.82 with 390; Bitfinex
  premium sweep (594–600) passes but 0.78 with 390 — liquidation ×2 pulls 1h books toward 390. Ideas 124–125: Coinbase
  premium + basis level; Gate.io funding differential with longer decay.
- 02:29 round 27: Coinbase premium + basis level + liq (idea 124, set 628): sharpe 2.87, IR 0.15, mrgn 4.11 (s×m 11.8),
  IS 3.25 — 2026 IR 0.05, one point short; without liq (626) 2026 0.02. Gate.io funding diff with longer decay
  (125, 123) IR 0.07–0.08. Spot-share sweep (122) ≤ 0.08. Idea 128: 628 + a quarter-weight 2026 leg (601's funding
  differential or 411's XT gap).
- 02:35 round 28: 628 + quarter-weight 2026 leg (idea 128): all 4 sets pass (IR 0.14–0.15, IS 2.87–3.06, pool 0.43–0.54)
  but pnl corr 0.80 / 0.91 with **489** — the basis-level leg dominates any mix it joins (also 538). Next: Coinbase
  premium without the basis leg, using the funding differential or XT leg for 2026 instead. Gate.io funding-diff sweep
  (127) IR ≤ 0.08.
- 03:13 (resumed after a memory-pressure pause) round 29: sweep of 628 (idea 130): all 9 sets IR 0.14–0.15, IS 3.06–3.25,
  but 2026 IR 0.02–0.05. Idea 133: Coinbase premium ×2 + liquidation + 601's funding leg or 411's XT leg, no basis leg.
- 03:20 round 30: **ninth pure candidate, set 667** (idea 133 set 0, `af-pure-usd-2`): 1h, 2 × Coinbase USD premium
  (coinbase close / Binance perp close, 6 h mean, z168) + liquidation ×1 + OKX-minus-Binance funding differential
  (flipped), decay 24: sharpe 2.48, IR 0.13, mrgn 5.03, IS 2.48 / semiOS 2.87, yearly 0.18 / 0.26 / 0.10 / 0.06 / 0.16 /
  0.12, pool corr 0.39, max pnl corr 0.66 (601). The XT leg instead of funding keeps 2026 negative. Bitfinex premium
  smooth (666) passes but 0.73 with 390. HTX OI share (134) ≤ 0.06. Idea 137: premium on Bitvavo EUR, Bitso USD, Phemex.
- 03:26 round 31: premium on Bitvavo EUR (IR ≤ 0.04), Bitso USD (0.08, 59–68 coins), Phemex (0.09, s×m ≤ 5.2) + liq
  (idea 137) — none pass; HTX OI-share and funding/OI own-week sweeps ≤ 0.07. Ideas 139–140: the 601 funding leg (which
  lifted 667's 2026) added to the KuCoin gap-change and the Phemex premium.
- 03:33 round 32: **tenth pure candidate, set 709** (idea 139 set 1, `af-pure-usd-4`): 1h, 2 × KuCoin gap change (24 h Δ of
  the 6 h-mean spot gap) + OKX-minus-Binance funding differential (flipped) + liquidation ×1, decay 72: sharpe 1.91,
  IR 0.10 (curve 0.131), **mrgn 10.15**, IS 1.91 / semiOS 1.91, yearly 0.25 / 0.08 / 0.01 / 0.05 / 0.07 / 0.19, pool
  corr 0.28, max pnl corr 0.64 (601). Decay 36 (708) passes but is 0.75 with 601. Phemex premium + funding + liq (140):
  IR 0.13 but 2025 0.02. The funding leg now sits in 601/667/709 — new mixes should use other stabilisers.
- 03:39 round 33: LBank gap + KuCoin gap change + liq (141) IR ≤ 0.08; Coinbase premium + gap change + liq IR 0.11–0.12
  but 2026 IR −0.12/−0.15 (Coinbase premium is strongly negative in 2026; only the funding leg rescued it in 667);
  spot share + gap change (142) IR ≤ 0.08. Idea 144: funding differential (± basis level) on a 1d bar.
- 03:45 round 34: longer bars do not help these families — funding diff (± basis level) on 1d (144): IR 0.06–0.07, mrgn
  6–7; 601 / 489 recipes on 4h + liq (145): IR 0.06–0.08. 1h is the sweet spot for the pure books. Spot-share sweep
  (143) ≤ 0.08. pnl-corr map of the ten: gap+liq cluster (390/391/405/411/489, 0.35–0.61), funding cluster (601/667/709,
  0.55–0.66), 374 and 317 apart. Ideas 148–149: average trade size and buyer vwap premium (microstructure) + liq.
- 03:48 round 35: 1d funding-diff sweep (146) IR ≤ 0.07; 4h basis-level + liq smooth (147) IR 0.09 at decay 12–18, s×m ≤ 6.7.
  Loop paused again by memory pressure (ideas 148–151 still running on BitMeta).
- 2026-11-30 07:39 — Campaign #2 stopped by the user (36 rounds, 104 jobs, 537 sets; 10 distinct pure alphas: 317 374 390 391 405 411 489 601 667 709). Last ideas 148–151 all failed: average trade size and buyer-vwap premium on the Binance perp are dead (IR ≤ 0.03); the OI smooth (760/761) stalls at IR 0.06; the 1d basis+liq sweep (762–767) stalls at IR 0.09 with mrgn < 8.

## Campaign pure #3 (2026-11-30 11:26, default limits: target 5, 6 h, 100 jobs, 5 rounds without progress)
- Round 1: auto smooth of 762 (idea 152) stays IR 0.09. New families launched: Binance spot premium over the Binance
  perp (153), liquidation fill slippage sell minus buy (154), Binance funding intra-interval range (155), each z/mean +
  liquidation ×1, both signs, decay 24|36.
- 11:33 round 2: Binance spot premium over perp, unflipped + liq (153, set 771): IR 0.10, IS 2.29 but semiOS 0.76,
  s×m 5.35, **2025 IR 0.00**. Liquidation slippage sell − buy (154): IR 0.06 with mrgn 7–9 but a lopsided book
  (14 long / 138 short) — fillna 0 before csznormalize made every quiet coin a short; idea 158 ranks slippage only
  among coins with liquidations. Funding intra-interval range (155) ≈ 0 either sign (IR ≤ 0.05).
- 11:40 round 3: spot premium smooth (156): **set 784** (decay 72) passes everything but **2025 IR 0.00** (IR 0.10, mrgn
  5.8). Slippage ranked among active coins (158): book balanced (56–70 a side), IR 0.07–0.08, IS weak (0.8–1.2) but
  **semiOS 2.5–2.9** — the opposite profile of the spot premium; idea 162 mixes them. Spot-minus-perp taker share (159)
  ≈ 0. Idea 163: circulating-supply growth (CMC, daily read on 1h) shorted + liq.
- 11:47 round 4: spot-premium sweep (160): IR 0.10 only at decay 72 and there 2025 IR 0.00–0.01 everywhere (pm 4|6|9);
  longer decay → IR 0.07–0.09. Slippage sweep (161): IR 0.08 plateau, mrgn up to 9.8 at decay 54. Spot premium +
  slippage (162) IR 0.09 — no gain. **Supply growth shorted** (163): IR 0.05–0.06, semiOS 1.9–2.7, **mrgn 11–22**
  (the cheapest leg yet), but a lopsided book (108–117 long / 38–45 short: most coins have zero supply change).
  Idea 166: spot premium + supply (± slippage).
- 11:54 round 5: spot premium + slippage sweep (164) IR 0.07–0.09; supply sweep (165) IR 0.05–0.06 everywhere (mrgn up to
  28.6); **spot premium + supply (166) IR 0.06–0.07 — the supply leg lowers IR** in a mix. Spot-premium level family
  capped at IR 0.10 with 2025 ≈ 0. Ideas 169–170: change of the Binance spot premium; top-trader position ratio over
  account ratio (whale concentration).
- 12:01 round 6: change of the Binance spot premium (169) IR ≤ 0.07, mrgn ≤ 3.6 — dropped. **Whale concentration**
  (top position ratio / top account ratio, z168) *flipped* + liq (170, set 876): IR 0.05 but **semiOS 3.44**, IS 0.57.
  Several new legs share this profile (weak IS, strong 2025–26): slippage, supply, whale. Idea 171 stacks them
  (+ the IS-strong spot premium as an option); idea 172 tries the Gate.io perp premium over Binance perp.
- 12:08 round 7: stacking the semiOS-strong legs (171: whale + slippage ± supply ± spot premium) keeps IS ≤ 1.15 →
  IR 0.04–0.07; they don't add up in IS. **Gate.io perp premium over Binance perp, flipped** + liq (172, set 886,
  decay 48): IR 0.08, IS 1.53 / semiOS 1.53 (balanced), s×m 7.0 — unflipped ≈ 0. Unlike Bybit, the Gate.io
  perp-vs-perp gap carries some edge. Idea 175: Gate premium + whale and/or slippage.
- 12:15 round 8: Gate premium sweep (174): IR 0.07–0.08 on every cell (robust), s×m up to 7.85 — one IR point short.
  The whale leg drags IS in any mix (175: IS 0.38–0.57, IR 0.04–0.05); Gate + slippage IR 0.07. Whale sweep with
  spot premium + slippage (173) IR 0.06–0.08. Idea 178: Gate premium + Gate.io funding differential (two Gate.io legs).
- 12:22 round 9: Gate premium + Gate funding differential (178) IR 0.07–0.08 — the two Gate.io legs don't add. Gate sweep
  (177) and whale sweep (176) stay at 0.05–0.08. Plateau of the new legs at IR 0.08; idea 181 pairs the Gate leg with
  an IS-strong price-premium leg (Coinbase USD or Binance spot).
- 12:29 round 10: **first campaign-3 candidate, set 953** (idea 181 set 0, `af-pure-gate-2`): 1h, Coinbase USD premium
  (unflipped, 6 h mean, z168) + **Gate.io perp premium over Binance perp, flipped** + liquidation ×1, decay 36: sharpe
  2.1, IR 0.11, mrgn 4.34 (s×m 9.1), IS 2.29 / semiOS 1.91, yearly 0.15 / 0.20 / 0.08 / 0.07 / 0.10 / 0.09, 84/79
  coins, **pool corr 0.23**. The Gate leg fixed the Coinbase premium's weak 2026 (667 needed the funding leg for that).
  Decay 48 (954) passes too (IR 0.12) but is the same alpha. Binance spot premium + Gate (957/958) keeps 2025 IR < 0.
  Ideas 182–183: Gate leg with Phemex / Bitfinex premium, and with the KuCoin gap change.
- 12:37 round 11: Gate leg + Phemex premium (182) IR 0.10–0.11 but 2025 IR 0.01–0.03; + Bitfinex premium IR 0.09,
  s×m 7.91 at decay 48 (966). Gate + KuCoin gap change (183) IR ≤ 0.08. Of the USD premiums, only Coinbase pairs with
  the Gate leg into a pass so far. Ideas 184 (Bitfinex + Gate smooth) and 185 (Gate + Crypto.com / XT gap legs).
- 12:44 round 12: **Gate + XT Binance-side gap (flipped) + liq** (185, set 982): passes everything (IR 0.11, IS 2.1 / semiOS
  2.29, pool 0.31) but corr 0.79 with an earlier pure alpha (411's XT leg) — not distinct. Gate + Crypto.com gap IR 0.09.
  Bitfinex + Gate smooth (184): premium mean 12 h lifts IR to 0.10 but 2025 IR 0.04. Ideas 186 (Phemex/Bitfinex + Gate +
  Hyperliquid-vs-Binance perp gap leg, data from 2024-10, for 2025) and 187 (Gate + LBank / WhiteBIT gap).
- 12:53 round 13: **second campaign-3 candidate, set 985** (idea 186 set 2, `af-pure-gate-2`): 1h, Phemex USDT premium
  (12 h mean, z168) + Gate.io premium flipped + liq ×1 + **Hyperliquid-vs-Binance perp gap flipped** (Binance-side
  delta_mean 6 h, z168, fillna 0 — data only from 2024-10), decay 36: sharpe 1.91, IR 0.10, mrgn 4.54 (s×m 8.7), IS 2.1 /
  semiOS 1.91, pool 0.25, distinct. The flipped Hyperliquid leg lifts semiOS (Phemex 1.15 → 1.91, Bitfinex 1.53 → 2.48);
  unflipped it kills semiOS (≤ 0). Bitfinex version (989/990) passes but is not distinct. Idea 188: Gate + Hyperliquid
  legs alone or with Crypto.com gap / Bitso premium (the "GQH,Q" set doubles the liquidation leg).
- 12:59 round 14: Gate + LBank / WhiteBIT Binance-side gap + liq (187) IR 0.08–0.09, s×m ≤ 6.7. Idea 189 adds the flipped
  Hyperliquid leg to Gate + LBank / WhiteBIT / XT.
- 13:06 round 15: Gate + Hyperliquid + Crypto.com gap (188, 997/998) passes (IR 0.10, semiOS 2.29) but corr 0.77–0.79 with an
  earlier candidate — the Gate + Hyperliquid core ties these mixes together. Gate + H alone / + Bitso IR 0.09. Idea 190
  drops the Gate leg: Hyperliquid leg as the 2025–26 rescuer for the Binance spot premium and the Coinbase premium.
- 13:14 round 16: **third and fourth campaign-3 candidates.** **Set 1004** (idea 189 set 3, `af-pure-gate-3`): Gate premium
  flipped + WhiteBIT Binance-side gap flipped + Hyperliquid gap flipped + liq, decay 48: IR 0.10, IS 1.91 / semiOS 2.1,
  pool 0.25. LBank (1002) and XT (1005/1006, IR 0.12, semiOS 3.06) versions pass but are not distinct. **Set 1009**
  (idea 190 set 2, `af-pure-hl-1`, no Gate leg): Binance spot premium + liq + **2 × Hyperliquid gap flipped**, decay 36:
  sharpe 2.1, IR 0.11, IS 2.1 / semiOS 2.1, pool 0.48. The Hyperliquid leg turned the 2025 IR of the spot premium from
  0.00 to ≥ 0.06. Coinbase + liq + H (1011: IR 0.13, semiOS 2.87, pool 0.46) passes too but counts as the same alpha as
  1009 (taken first). Idea 191: the 1009 recipe on Phemex / Bitfinex / Bitso premiums.
- 13:22 round 17: the 1009 recipe on Phemex / Bitfinex premiums (191) passes in 4 of 6 sets (IR 0.10–0.11, Bitfinex decay 72
  mrgn 8.4) but none is distinct — with Hyperliquid ×2 every premium book is one alpha. Bitso IR ≤ 0.09. Idea 192:
  Hyperliquid ×1 + liq + one non-premium IS leg (Crypto.com gap, Gate funding differential, basis level).
- 13:41 round 18: Hyperliquid ×1 + liq + basis level flipped (192, set 1025): IR 0.14, IS 2.87 — passes but corr 0.75 with an
  earlier candidate; + Crypto.com gap (1022) passes, 0.75 too. **Why:** distinctness is daily pnl corr from 2025-01-01, the
  window where the Hyperliquid leg exists (data from 2024-10) — every H-containing book looks alike there. H family
  exhausted after one alpha (1009). Idea 193: Coinbase premium with non-H 2025–26 legs (slippage, whale, supply).
- 13:56 round 19: Coinbase premium + slippage (193) IR 0.10–0.12 but **2026 IR −0.05 to −0.13** (slippage hurts 2026);
  + whale IR 0.08 (semiOS 3.4); + supply IR 0.07–0.08. Coinbase + Gate funding differential (194) IR 0.10–0.11, 2026 IR
  0.03–0.04. Idea 195: Coinbase ×2 + Gate funding and/or whale.
- 14:03 round 20: **fifth campaign-3 candidate, set 1045** (idea 195 set 4, `af-pure-cb-3`): 1h, 2 × Coinbase USD premium +
  liq ×1 + Gate.io-minus-Binance funding differential (unflipped) + whale concentration flipped, decay 36: sharpe 2.1,
  IR 0.11, mrgn 5.62, IS 1.91 / semiOS 3.25, yearly 2025 / 2026 0.16 / 0.17, pool 0.36. Neither stabiliser alone fixes
  2026 (F: −0.02, W: IR 0.09); together they do. Phemex / Bitfinex + Gate funding (196) IR 0.08–0.09.
- **Campaign pure #3 stopped: target reached — 5 distinct pure alphas (953, 985, 1004, 1009, 1045), 45 jobs, 2.6 h.**
  New families that worked: Gate.io perp premium over Binance perp (flipped), Hyperliquid-vs-Binance perp gap (flipped,
  2025–26 only), whale concentration as a semiOS stabiliser. Dead: funding intra-interval range, spot-minus-perp taker
  share, change of the Binance spot premium, Gate + Gate funding together. Note: pnl corr 953–1004 is 0.70 (on the line).

## Campaign pure #4 (2026-11-30 15:26, news focus: NewsSentimentLean_5m, read with delay 12 as the platform document asks)
- Round 1: per-coin **title tone momentum** (news_coin_net_title_1h, fillna 0, mean 18 bars on 4h, decay 8) is a
  high-margin, recent-regime leg: semiOS 2.48, mrgn 6.4, but IS 0.38 → IR 0.05 (book 33 long / 125 short, the zero-
  tone coins sit short). Flipped tone is negative everywhere. `news_coin_count_z_5m` is very sparse (3–4 coins a side)
  and tone z vs own week the same; attention × return (mul) and tone − return divergence ≈ 0 (IR ≤ 0.03).
  Next: slower tone (7–14 d), other tone fields, and tone as a stabiliser next to IS-strong legs (basis Δ, OKX gap).
- Round 2–3: **gap + title tone** (4h OKX spot gap z42 + title tone 2–3 d, 1133/1141; 1h perp-over-OKX gap z168
  flipped + title tone 3 d, 1181) reaches IR 0.09–0.11, IS ~2 / semiOS 2.1–2.5, but **2026 IR ≈ 0** (title tone
  alone 2026 −0.08) and mrgn 3.2–4.7. Slow tone (7–14 d) has mrgn 14–21 but IR ≤ 0.04. **Body tone**
  (news_coin_net_body, mean 42 on 4h) is the only news field with 2026 IR +0.06 (2025 0.13). Gap + KuCoin gap + title
  (1171) IR 0.11 but 2026 0.00. Tone + volume surge / basis without a gap ≈ IR 0.05.
- Round 4 (15:50): **1h OKX gap z168 reversal + body tone 7 d + liquidation reversal mean 12, decay 12** (set 1230):
  sharpe 2.1, IR 0.11, IS 2.1 / semiOS 2.67, yearly 0.10/0.20/0.08/0.08/0.16/**0.07** — only sharpe×mrgn 7.48 fails.
  Body tone instead of title tone is what holds 2026. News-only title + body + liquidation on 4h (1207) has
  mrgn 11.5 and 2026 IR 0.14 but Total IR 0.06 (IS 0.57): a high-margin recent-regime block. 4h OKX gap + body tone
  stays at IR ≤ 0.09. Body tone 14 d is worse than 7 d.
- Round 5 (15:58): **first campaign-4 candidate, set 1294** (idea 223 set 2, `af-pure-news-8`): 1h, Binance perp over
  OKX spot gap z168 flipped + **news body tone 7 d** + liquidation reversal ×2, decay 20: sharpe 2.1, IR 0.11, mrgn
  4.8, IS 1.91 / semiOS 2.87, pool corr 0.52, distinct. Decay 14–18 and body 120–216 all pass too (same alpha, corr
  ≥ 0.7). Adding the KuCoin gap (1289–1291) lifts IR to 0.14 / IS 2.67 but 2026 falls to 0.03–0.04.
- Round 6 (16:07): body tone + liquidation ×2 is the core of 1294 — swapping the gap leg for basis Δ (1342, decay 72,
  pool 0.60) or KuCoin gap (1338, pool 0.51) still passes but pnl corr with 1294 is 0.83 → not distinct. Gate premium
  + liq + title + body (1336) mrgn 9.3 but IR 0.08 (IS 1.34). Next: lower the news+liq weight (basis ×2), title tone.
- Round 7 (16:18): basis Δ ×1|×2 + tone + liquidation ×1 (233) reaches IR 0.11 / mrgn 8.9 at decay 72 but **2026 IR
  0.01–0.03**: liquidation ×1 is not enough for 2026; ×2 makes it a copy of 1294. **Gate premium + liq + title + body +
  basis** (1352/1353) passes (IR 0.10, s×m 9.3–14.5 at decay 48) with pool 0.61–0.65 but pnl corr 0.73 with 1294;
  + OKX gap instead of basis 0.81. Re-weighting (Gate ×2 / basis ×2 / title ×2) in idea 237.
- Round 8 (16:25): **second campaign-4 candidate, set 1390** (idea 237 set 3, `af-pure-news-11`): 1h, Gate.io premium
  flipped ×2 + liquidation ×1 + title tone 3 d + body tone 7 d + basis Δ reversal, decay 36: sharpe 1.91, IR 0.10, mrgn
  5.78, IS 1.91 / semiOS 2.1, yearly 0.16/0.13/0.07/0.06/0.11/0.11, pool 0.57, pnl corr 1294 0.62 / 953 0.55.
  Doubling the Gate leg is what pulled it under 0.7 with 1294. Without body tone (1399, pool 0.41) it is the same alpha
  (0.95). Doubling title tone pushes pool corr to 0.67–0.69 (refused). Attention surge (count vs 30-d mean) ≈ 0, 6–7
  coins a side — count fields are sparse; dropped.
- Round 9 (16:40): news + liquidation (NQ) ties any mix to 1294 (pnl corr 0.77–0.79 for KuCoin gap change + basis
  level z + NQ, 1402; Coinbase + basis level + NQ, 1406). **Without liquidation**, basis level z (flipped) + whale
  concentration (flipped) + title + body tone (1420) is new: IR 0.09, IS 1.53 / semiOS 3.25, yearly 2026 0.19, pnl corr
  0.55 / 0.59 with 1294 / 1390 — needs IS. Funding diff (OKX − Binance) + news ≈ 0; KuCoin gap change + Coinbase IR 0.08.
- Round 10 (16:55): **third campaign-4 candidate, set 1440** (idea 242 set 0, `af-pure-news-13`): 1h, basis level z168
  flipped + whale concentration flipped + title tone 3 d + body tone 7 d + Coinbase USD premium, **no liquidation**,
  decay 24: sharpe 2.1, IR 0.11, mrgn 5.32, IS 1.91 / semiOS 3.25, yearly 0.01/0.26/0.06/0.11/0.18/0.15, pool 0.51,
  pnl corr ≤ 0.6 with every earlier alpha. Same core + basis level ×2 or + basis Δ also pass (pool 0.45–0.47) but
  corr 0.94–0.96 with 1440. Whale + news without basis level stays at IR 0.08 (IS ≤ 1.34).
- Round 11 (17:12): news-led venue mixes without liquidation reach IR 0.10 (XT gap flipped + Coinbase + title + body,
  1472/1497: semiOS 3.06, 2026 0.05–0.06, s×m 7.9) but the news leg now ties every news-heavy mix to the three
  candidates (1497: 0.67 / 0.68 / 0.77; Crypto.com + Hyperliquid + news 1478: 0.71 / 0.74 / 0.69). Crypto.com +
  Coinbase + news 2026 −0.09. Volume surge + news + venue ≤ 0.08. Next: news as one leg next to three venue legs; 4h.
- Round 12 (17:18): **fourth campaign-4 candidate, set 1511** (idea 251 set 0, `af-pure-news-7`): **4h**, OKX spot gap
  z42 + KuCoin spot gap z42 + Hyperliquid-vs-Binance perp gap flipped (2 bars mean, z42) + **title tone 2 d** ×1, no
  liquidation, decay 6: sharpe 2.48, IR 0.13, mrgn 3.56 (s×m 8.8), IS 2.48 / semiOS 2.67, yearly
  −0.01/0.22/0.14/0.20/0.16/0.08, **pool corr 0.33**. Decay 8 / 12 pass too (robust). Body tone instead of title: s×m 7.6;
  both: IR 0.09. On 1h, news as one leg next to three venue legs (XT + Coinbase + Hyperliquid + N, 1522) passes but is
  not distinct. Moving to a 4h bar is what decorrelates from the 1h news candidates.
- Round 13 (17:22): **fifth candidate, set 1546** (idea 252 set 5, `af-pure-news-18`): 4h, XT Binance-side gap flipped
  z42 + Coinbase USD premium z42 + Hyperliquid flipped + title tone 2 d, no liquidation, decay 12: sharpe 1.91, IR 0.10,
  mrgn 4.71, IS 1.72 / semiOS 3.06, yearly −0.03/0.17/0.04/0.16/0.18/0.11, pool 0.38. 4h basis level + whale + venue
  + title (253) IR 0.09–0.10, s×m ≤ 7.3.
- **Campaign pure #4 stopped: target reached — 5 distinct news alphas (1294, 1390, 1440, 1511, 1546), 59 jobs, 1.95 h.**
  What made news work: read it with delay 12; per-coin **body tone** (7 d) holds 2026, **title tone** (2–3 d) is a
  high-margin semiOS leg; news never stands alone (IR ≤ 0.05) — it is the recent-years stabiliser next to IS-strong
  venue / basis legs. Count / attention fields are too sparse. Once two news alphas exist, every news-heavy 1h mix
  correlates ≥ 0.7 with them: keep news to one leg, drop the liquidation leg, or move to a 4h bar.

## Campaign pure #5 (2026-11-30 21:45, user asked for orderbook data, else news)
- **No orderbook data on BitMeta.** Neither the dataset panel nor `GET /api/datasets` lists any, and probes 256–258
  (`af-pure-ob-1`) failed at run start with `Not found data: … in the datahub` for
  `BinanceUsdmUsdt_OrderBook_L0.bids.low_5m`, `order_book_imbalanced_top_5_5m`, `bid_ask_spread_5m` (and the spot
  L0 spreads field was never reached). These names exist only on BitAlgo Framework. Fell back to news as the user said;
  no-progress stop set to none (hard dataset).
- Round 1: fields campaign 4 never tried: topic-group title tone (259), news_coin_score_mean / 5m title tone (260),
  market-wide tone z × coin 3/7 d return, both signs (261). All on 4h.
- 2026-11-30 21:5x (user): a pure alpha now counts as **distinct only if its daily pnl corr with every earlier distinct
  pure candidate is < 0.65** (`distinct_corr_max` 0.7 → 0.65 in purealpha.yaml; read live by `_distinct`, so it holds
  from campaign 5's next step on). Candidates already marked distinct keep their flag.
- Round 2 (21:54): **topic-group tone dead** (259: fundamental/technical/media/economics title tone, IR −0.04…0.01,
  semiOS < 0); **market-wide tone regime × coin 3/7 d return dead** both signs (261, IR ≤ 0.03);
  `news_coin_score_mean` sparse (9–18 longs) IR ≤ 0.04. 5m title tone 3 d (260 set 4) = the known semiOS leg
  (IR 0.05, semiOS 3.06, IS 0.38). Next: news + partner legs not yet paired with news — funding differential (262),
  Bitfinex premium / LBank gap (263), and a 12h news-led book with basis level (264).
- Round 3 (22:00): **first campaign-5 candidate, set 1589** (idea 262 set 2, `af-pure-newsfd-1`): 4h, OKX − Binance
  funding differential (16 h mean, z 7 d) **flipped ×2** + body tone 7 d + 5m title tone 3 d, no liquidation, decay 6:
  sharpe 2.1, IR 0.11, mrgn 7.22 (s×m 15), IS 1.91 / semiOS 3.25, yearly 0.17/0.09/0.05/0.10/0.15/0.23, 64/95 coins,
  pool 0.34, distinct (< 0.65). Decay 12 passes too (robust); ×1 funding leg IR 0.08–0.09. Gate.io funding diff
  instead of OKX ≈ 0. Bitfinex premium / LBank gap + news IR ≤ 0.06; 12h news-led book IR ≤ 0.06 (IS ≤ 0.96).
  Funding differential is the first non-venue, non-liquidation IS leg that pairs with news.
- Round 4 (22:07): the 1589 core (OKX funding diff + body + title) passes on 1h too (265: IR 0.10–0.13, pool 0.39–0.54)
  and with a Crypto.com gap (267 set 0) — but every one is 0.90–0.95 with 1589: **the funding-diff + news core is
  spent**. + basis level (266) s×m ≤ 7.9. Next: other partners for news — basis Δ reversal on 1h (269), 1–3 d return
  reversal ± volume surge on 4h (270).
- Round 5 (22:13): **basis Δ 1 d reversal + body + title on 1h, no liq/venue** (269) reaches IR 0.10 (IS 1.91–2.29) but
  mrgn 2.9–3.6 and 2026 IR 0.03 — the semiOS is weak (≤ 1.9). Return reversal ± volume surge + news (270) ≈ 0 (IR ≤ 0.03):
  price reversal fights the news drift. 266-lineage sweep (268) stalls at IR 0.09 / s×m ≤ 7.4. Next: basis Δ on 4h for
  margin (272), basis Δ + whale + news on 1h with longer decay (273).
- Round 6 (22:18): basis Δ reversal + news on **4h is worse** than 1h (272: IR ≤ 0.07, mrgn ≤ 4.5). **Basis Δ 1 d + whale
  flipped + body + title on 1h** (273) IR 0.08, semiOS 3.25, mrgn 9.9 at decay 72 — needs IS; 274 tries the basis leg
  ×2|×3 and body ×2, decay 48–96. 266 smooth (271) stalls (s×m 6.9). New partner: Coinbase taker-buy share z 7 d both
  signs + news on 4h (275).
- Round 7 (22:25): basis Δ ×2|×3 + whale + news (274) plateaus at **IR 0.08** (IS ≤ 1.53) whatever the weights
  (mrgn up to 9.4 at decay 96): the trio lacks IS. Coinbase taker-buy share + news (275) dead (IR ≤ 0.05, IS ≤ 0.57).
  Next: add a fourth IS leg to the trio — a small-venue Binance-side gap flipped (LBank/WhiteBIT/BigONE, 277) or the
  OKX funding diff ×1 (278).
- Round 8 (22:31): trio + OKX funding diff ×1 (278) **passes** (IR 0.10, s×m 8.8–12.8, pool 0.46–0.51) but pnl corr
  **0.85 with 1440**: whale + news is 1440's signature. Any whale+news mix ties to 1440 → drop whale. 274 sweep (276)
  IR ≤ 0.09. Next: basis Δ ×2|×3 + funding diff ×1 + news, no whale (279).
- Round 9 (22:37): **basis Δ ×2|×3 + OKX funding diff ×1 + body + title, no whale** (279) passes in all 6 sets (IR
  0.10–0.11, IS 1.9–2.3, s×m 9.6–20) but pnl corr 0.73–0.75 with 1440 and 0.67–0.72 with 1390 — news (body+title) +
  a basis leg is shared with both. Small-venue gap on top of the whale trio (277) IR ≤ 0.09. Next: keep ONE news leg
  (body or title) so the basis Δ / funding legs dominate (281).
- Round 10 (22:43): **one news leg only** (281) lifts the recipe: basis Δ 1 d ×2 + OKX funding diff ×1|×2 + body OR
  title tone, decay 72 → IR 0.11–0.12, IS 2.3–2.7, s×m 13–20; only robustness untested (one decay). pnl corr: body
  versions 0.68–0.70 (1589 / 1440), **title + D2 + F2 (set 1716) max 0.64** (1589) → probe 284 (decay 48–96). D3 sets
  lose 2025 (0.05). Halving the news weight is what decorrelates from the campaign-4 news alphas.
- Round 11 (22:52): **second campaign-5 candidate, set 1720** (idea 282 set 1, `af-pure-newsbd-6`, auto robust probe of
  281 set 6): 1h, basis Δ 1 d reversal ×3 + OKX funding diff flipped ×1 + **title tone 2 d (one news leg)**, decay 72:
  sharpe 2.29, IR 0.12, mrgn 6.0, IS 2.48 / semiOS 1.34, yearly 0.16/0.27/0.10/0.07/0.06/0.08, pool 0.40, max pnl corr
  0.62 (489). Sibling **set 1739** (284: title 3 d + basis ×2 + funding ×2, decay 72) is the better one to submit of the
  pair — robust at decay 48–96 (IR 0.11–0.12), s×m 19.6, semiOS 2.1, 2025 0.08 / 2026 0.18, pnl corr 0.90 with 1720,
  0.64 with 1589 — but only one of them counts. Next family: basis Δ ×2 + one news leg + small-venue gap (287).
- Round 12 (22:59): basis Δ ×2 + one news leg + small-venue gap (287, LBank/WhiteBIT/BigONE) IR ≤ 0.10, semiOS ≤ 1.5,
  2026 negative at best IR: the venue leg adds IS, not recent years — the **funding diff is what carried semiOS** in
  1720/1739. Next semiOS legs: liquidation slippage sell − buy ×1|×2 or supply growth short, + basis Δ ×2 + one news (289).
- Round 13 (23:04): basis Δ ×2 + one news leg + **supply growth short** (289) IR 0.09, mrgn 8.3, semiOS 1.5–1.7 (title
  + decay 96 best); + liquidation slippage IR 0.08–0.09 (SB ×1 and ×2 give identical numbers: the slippage leg is
  almost all zero after fillna). Next: supply ×2 or + funding diff ×1, decay 96|120 (291); title + funding diff +
  Crypto.com gap ×1|×2 on 4h (292).
- Round 14 (23:10): **third campaign-5 candidate, set 1812** (idea 291 set 4, `af-pure-newsbd-8`): 1h, basis Δ 1 d
  reversal ×2 + title tone 3 d + OKX funding diff flipped ×1 + **supply growth (30 d) short**, decay 96: sharpe 2.1,
  IR 0.11, mrgn 9.82 (s×m 20.6), IS 2.1 / semiOS 1.91, yearly 0.16/0.16/0.00/0.11/0.11/0.09, pool 0.31, max pnl corr
  0.56 (1720). Decay 120 also passes (robust). Without the funding leg the supply mix stalls at IR 0.09 (290/291).
  Title + funding diff + Crypto.com gap on 4h (292) passes everywhere (IR 0.12–0.13, semiOS 3.3–3.6) but 0.86–0.92
  with 1589: on 4h the funding diff + news pair IS 1589. Next: title + supply short + one spot gap on 4h (293).
- Round 15 (23:16): title + supply short + one spot gap on **4h** (293) IR ≤ 0.09 (OKX best, IS 1.72) — supply and the
  gaps want 1h. Next: 1h title + supply short + spot premium ×2 (Coinbase USD, OKX or KuCoin gap) ± OKX funding diff,
  no basis leg (295). OKX/KuCoin have no spot close datanames: use their `*_binance_usdm_usdt.delta_mean_5m` gaps.
- Round 16 (23:29): 1h title + supply short + spot premium ×2 + OKX funding diff (295, OKX/KuCoin gap: IR 0.13, s×m
  21–23) passes but 0.86–0.90 with 1812 — **title + supply + funding is 1812's signature**, whatever the IS leg. Without
  funding the mix stays at IR ≤ 0.09. 4h sweep 294: IR 0.11 sets fail 2026 (≈ 0). New 2025–26 legs: Hyperliquid share
  of perp volume (data from 2024-10, both signs, 296) and basis Δ ×2 + body + Hyperliquid perp gap flipped (297).
- Round 17 (23:36): Hyperliquid share of perp volume (296) adds nothing (IR ≤ 0.09, semiOS ≤ 1.34, either sign).
  basis Δ ×2 + body + Hyperliquid gap flipped ×2 (297) passes (IR 0.10, semiOS 1.91) but 0.70–0.76 with 1720:
  **basis Δ is now 1720's signature** (like funding diff → 1589, supply + funding → 1812). Remaining ideas must avoid
  those cores. Next: body + supply short + one spot gap (OKX/KuCoin/Crypto.com) ± Hyperliquid gap flipped (299).
- Round 18 (23:41): body + supply short + one spot gap ± Hyperliquid gap flipped (299, no basis/funding) plateaus at
  IR 0.08–0.09 but with high margin (9–14.6) and semiOS 2.1–2.5 — needs IS. 301: KuCoin gap ×2 or KuCoin + OKX gaps,
  with Hyperliquid or with body + supply doubled, decay 48|72.
- Round 19 (23:47): body + supply + KuCoin + OKX gaps + Hyperliquid (301 set 4, 1901) passes (IR 0.10, s×m 15) but
  0.82 with 1812 — **supply short + news is 1812's signature too**. 299 sweep (300) IR ≤ 0.09. Next lever: news
  tone CHANGE (body 7 d − 30 d, title 3 d − 14 d) instead of level, + KuCoin + OKX gaps ± Hyperliquid (302).
- Round 20 (23:53): **fourth campaign-5 candidate, set 1905** (idea 302 set 0, `af-pure-newsch-1`): 1h, **body tone
  CHANGE** (7 d mean − 30 d mean, delay 12) + KuCoin spot gap z168 + OKX spot gap z168 + Hyperliquid perp gap flipped,
  decay 48: sharpe 2.1, IR 0.11, mrgn 7.28 (s×m 15.3), IS 2.1 / semiOS 2.48, yearly 0.14/0.15/0.14/0.06/0.14/0.09,
  pool 0.40, max pnl corr 0.53 (317). Decay 72 passes too. Tone change is a new news lever: it decorrelates from every
  tone-level alpha. Title change (3 d − 14 d) is weaker (2026 0.05). Next: body change + Crypto.com gap ×2 / Coinbase
  premium ×2 ± Hyperliquid (303), and the 1905 recipe on 4h (304).
- Round 21 (23:58): body change + Crypto.com gap ×2 + Hyperliquid (303) IR 0.09, mrgn 12–14, semiOS 2.5 — needs IS;
  Coinbase premium ×2 instead breaks 2026 (−0.05…−0.09). 1905 recipe on 4h (304) IR 0.10 but mrgn 3.6–4.3 (s×m < 8):
  the news-change mix wants 1h. Next: 303 + one IS leg (Coinbase ×1 or OKX gap) or news ×2, decay 36|48 (306).
- Round 22 (00:05, 12-01): 303 + OKX gap (306 sets 2–3) passes (IR 0.10–0.11) but 0.90 with 1905: **body change +
  Hyperliquid + OKX is 1905's core**. + Coinbase ×1 instead (1934–35) IR 0.11 but 2026 0.03–0.04. 303 sweep (305) ≤ 0.10
  with 2026 −0.12. Next: body change + Crypto.com ×2 + Coinbase + a 2026 leg (whale, Hyperliquid ×2, both) (307);
  news change (body/title) + OKX funding diff + Crypto.com ×2 ± Hyperliquid (308).
- Round 23 (00:10): **fifth campaign-5 candidate, set 1946** (idea 308 set 0, `af-pure-newsch-5`): 1h, body tone change
  (7 d − 30 d) + OKX funding diff flipped + Crypto.com gap ×2 + Hyperliquid gap flipped, decay 36: sharpe 2.29, IR 0.12,
  mrgn 10.3 (s×m 23.6), IS 2.29 / semiOS 3.06, 2025 0.11 / 2026 0.30, pool 0.29, max pnl corr 0.646 (667, on the line).
  Sibling **set 1947** (decay 48) is the safer one to submit: IR 0.12, mrgn 12.0, max corr with others 0.622 (667),
  0.99 with 1946. All 8 sets of 308 pass (title change too). Whale or Hyperliquid ×2 + Coinbase (307) pass but not distinct.
- **Campaign pure #5 stopped: target reached — 5 distinct pure alphas (1589, 1720, 1812, 1905, 1946), 50 jobs, 2.44 h.**
  No orderbook data on BitMeta. What worked on news: ONE news leg (not body + title) so the partner legs carry the book;
  then news tone CHANGE (7 d − 30 d) instead of level, which decorrelates from every tone-level alpha. Each found core
  is then "owned": funding diff + news on 4h → 1589, basis Δ → 1720, supply short + funding → 1812, body change +
  Hyperliquid + OKX → 1905. Dead: topic-group tone, score_mean, market-wide tone regime, Coinbase taker-buy share,
  Hyperliquid volume share, return reversal with news, 12h news books.

## Campaign pure #6 (2026-12-01 18:52, user: DeltaAggtrade data only, newest-updated datasets first)
- Freshness after sync-docs: LBank / BigONE / BTCTurk(TRY) / WhiteBIT / XT data to 2026-11-16 (newest), Crypto.com to
  11-09, KuCoin to 10-30; OKX / Bybit / Hyperliquid / vwap to 09-30. Order of work follows that list.
- Prior delta work (campaign #2): single-venue Binance-side gaps on these five give IR 0.04–0.08 alone; recipes with
  liquidation ×2 tie 1h books to 390. Round 1 tries new statistics as five-venue fillna-0 consensus legs, no liq:
  gap volatility (delta_std, idea 311), gap level (delta_mean, 309), gap skew (310), both signs.
- user: if the DeltaAggtrade venues are not workable, the Coinbase "delta" may be used too. There is no Coinbase
  *_DeltaAggtrade dataset; the Coinbase delta is built by hand (CoinbaseSpotUsd_AggTrades close or vwap / Binance perp
  close). Known: premium is IS-strong but 2026 IR negative alone; 667 / 953 / 1011 already use it, so a new Coinbase
  book must pair it with a delta-venue leg that differs from those (not liq ×2, not Gate funding, not the H leg).
- rounds 1–2: five-venue (LBank/BigONE/BTCTurk/WhiteBIT/XT) fillna-0 consensus. Gap std and gap skew ≈ 0 either
  sign. Gap level flipped (309 set 3) IR 0.08, mrgn 2.4; + liq ×1 or a 4h bar does not help (IR ≤ 0.07, mrgn ≤ 2.6).
  **Gap change** (24 h change of 6 h mean) flipped + liq ×1 (314): decay 108 → set 1981 IR 0.10, mrgn 7.5, IS 1.72 /
  semiOS 2.1, 85–91 coins, fails only 2026 IR 0.04 (2025 0.14); decay 162 → mrgn 8.5, IR 0.09. Unflipped ≈ 0.
  Next: Crypto.com spot gap leg for 2026 (idea dnew-7), slower change 12 h / 48 h (dnew-8).
- round 3: auto sweep of 314 (315): mean 4|6|9 × decay 108|162|243 all IR 0.09–0.10, mrgn up to 9.8 at decay 243,
  2026 IR 0.04 at decay 108 — plateau. Crypto.com spot gap leg (316) makes 2026 worse (−0.03–0.02). Slower change
  12 h / 48 h (317) IR 0.07. Among delta-only books the strong-2026 legs are Binance-side XT (0.19) and LBank (0.12)
  gap levels; idea dnew-9 adds them at 1/3–1/2 weight, dnew-10 adds the five-venue level consensus.
- round 4: **set 2017** (gap change + liq ×2 weight, XT level flipped at 1/3, decay 108) passes every perf check
  (IR 0.10, 2025 0.15 / 2026 0.07, pool 0.36) but pnl corr **0.70 with 411** (XT leg) → not distinct. LBank leg
  (2019) IR 0.08; five-venue level consensus leg (319) IR ≤ 0.08. Base 1981 is 0.38 with 411, ≤ 0.56 with all.
  Next: XT at 1/4 or slow XT (6 h mean, z504) or WhiteBIT level (401 had 2026 0.13) as the 2026 leg (dnew-11);
  seven-venue gap change with KuCoin + Crypto.com spot-side legs (dnew-12).
- round 5: **first campaign-6 candidate, set 2025** (idea 321 set 0, `af-pure-dnew-11`): 1h, five-venue
  (LBank/BigONE/BTCTurk/WhiteBIT/XT) gap change (24 h change of 6 h mean) flipped + liq ×1, weighted ×3, plus XT gap
  level flipped z168 ×1, decay 108: sharpe 2.1, IR 0.11, mrgn 6.64 (s×m 13.9), IS 1.91 / semiOS 2.48, yearly
  0.11 / 0.15 / 0.03 / 0.12 / 0.15 / 0.07, pool 0.37, pnl corr 0.63 with 411 (max), maxDD 15.7 %. XT at 1/3 → 0.70
  with 411; slow XT z504 (2027) 0.81 with 2025; WhiteBIT leg IR 0.08. Seven-venue change with KuCoin + Crypto.com
  spot legs (322) IR ≤ 0.08 — those legs dilute. Next: weekly gap change (dnew-13), activity on the new venues (dnew-14).
- round 6: weekly gap change (24 h mean, 168 h change, 323) IR ≤ 0.05 — the edge lives at the one-day horizon.
  Next: intraday change 2 h / 6 h (dnew-15) and, as the user's fallback, Coinbase USD premium *change* (cbd-1).
- round 7: activity on the five new venues (324) ≈ 0 both signs; intraday gap change 2 h / 6 h (326) IR ≤ 0.08,
  mrgn ≤ 3.6. **Coinbase USD premium change** (6 h mean ratio, 24 h change, unflipped) + liq ×1, decay 108 (set 2048):
  IR 0.10, mrgn 6.42, IS 1.72 / semiOS 2.87, yearly 2025 0.18 / 2026 0.08, pool 0.36 — but pnl corr 0.67 with 2025 and
  0.64 with 1294 / 390: the liquidation leg is what these 1h books share. Next: liq at 1/3, 1/4 or none (cbd-2);
  Coinbase taker delta (taker-buy share of volume) with light liq (cbd-3).
- round 8: liq weight is what carries IR and 2026 in the Coinbase-change book: liq 1/3 (2057) IR 0.10 but 2026
  0.04; liq 1/4 IR 0.09; no liq IR 0.06. Coinbase taker-buy share (328, unflipped) IR ≤ 0.07; flipped ≈ 0.
  Next: Coinbase change (close or vwap) + taker share + light liq (cbd-4).
- round 9: **second campaign-6 candidate, set 2074** (idea 329 set 0, auto sweep of 327, `af-pure-cbd-2`): 1h,
  2 × Coinbase USD premium change (Coinbase close / Binance perp close, **4 h mean**, 24 h change, unflipped) + liq ×1,
  decay 108: sharpe 1.91, IR 0.10, mrgn 4.67 (s×m 8.9), IS 1.72 / semiOS 2.87, yearly 0.10 / 0.22 / 0.05 / 0.04 / 0.19 /
  **0.06** (on the bar), pool 0.31, pnl corr ≤ 0.59 (2025). maxDD 22 %, tvr 218. Coinbase change + taker share (330)
  IR ≤ 0.09, vwap worse than close. Next: spot-side gap change on KuCoin + Crypto.com + OKX (dnew-16).
- round 10: spot-side gap change (KuCoin + Crypto.com + OKX, 332) IR 0.09, mrgn 8.2 but **0.82 with 2025** —
  gap change is one family whichever side; Coinbase-change sweep 2091 is 0.75 with 2074. Pivot (dropped root 309: both
  harvested). Next: Hyperliquid perp gap (dhl-1) and BTCTurk TRY gap alone (dtry-1), level or change, both signs.
- round 11: **third campaign-6 candidate, set 2119** (idea 334 set 7, `af-pure-dhl-1`): 1h, Binance perp over
  Hyperliquid perp gap, 24 h change of 6 h mean, **flipped** + liq ×1, decay 108: sharpe 1.91, IR 0.10, mrgn 13.9,
  IS 1.72 / semiOS 2.48, yearly 0.17 / 0.08 / 0.03 / 0.07 / 0.13 / 0.12, pool 0.32, pnl corr ≤ 0.61 (390), maxDD 24 %.
  Hyperliquid data start 2024-10-29: before that the book is the liquidation leg alone (fillna 0). Unflipped (2117)
  IR 0.09 too — at decay 108 the liq leg carries most of the IR; the venue leg adds the sign-dependent part.
  BTCTurk TRY gap (333) IR ≤ 0.08, mrgn up to 10. Next: HL + BTCTurk leg pairs (dhl-2), same recipe on Bybit (dbyb-1).
- round 12 (2026-12-01 21:00, campaign 2.2 h, 28 jobs): Hyperliquid level + change flipped + liq (335, sets 2124/2125):
  IR 0.11, IS 3.8–4.2, mrgn 10.6–12.4 but 0.66–0.68 with 2119 (and 0.68 with 1009, the campaign-3 H book). HL + BTCTurk
  pairs IR ≤ 0.07. Bybit spot gap change flipped + liq (2132/2133) IR 0.10, mrgn 11.8–13.9 but 0.73 with 2119 and 2025;
  Bybit perp change IR ≤ 0.08. Next: 2125 with lighter liq / level-heavy mix (dhl-3).
- round 13: 2125 with lighter liq (337) loses IR (liq 1/3 → 0.08, 1/4 → 0.08); with liq ×1 it stays 0.66 with 2119.
  Pivot. Every near miss this campaign leans on the slow liquidation leg, which is why they cluster at 0.6–0.75 with
  each other. Next: four delta legs (five-venue change, HL level, HL change, Coinbase change) summed without liq
  (dmix-1) and with liq at 1/3 or 1/4 (dmix-2).
- round 14: `in="a1|a2|a3|a4,P"` splits on `|` into "a1", "a2", "a3", "a4,P" — the one-input adds returned no rows
  (my XML bug; write each mix as its own node). The one valid set, **four delta legs without liquidation**
  (five-venue change + HL level + HL change + Coinbase change, 2152): IR 0.10, IS 1.91, s×m 7.28, pnl corr 0.32 with
  2119 but 0.68 with 1009 (HL level leg). With liq 1/3–1/4 (339): IR 0.10, s×m ≤ 7.8. First book this campaign that
  is not carried by liquidation. Next: drop the HL level leg (dmix-3), 4h bar for margin (dmix-4).
- round 15: without the HL level leg and without liq (340) every mix is IR 0.08–0.09 with mrgn 2.5–3.3; on a 4h bar
  (341) IR ≤ 0.05. The venue-change legs carry IR but not margin; liquidation is what gives margin. Next: those mixes
  + liq at 1/3–1/4 (dmix-5) — 2156 (with HL level) was 0.47 with 2119 at that weight.
- round 16: change-only mixes + liq 1/3–1/4 (342): IR 0.09–0.10 but 2026 IR 0.01–0.03 and s×m ≤ 7.8 — the HL level
  leg is what carried 2026 in 2152/2154. Next: HL level at 1/4 or 1/7 of the venue part (dmix-6) to stay under 0.65
  with 1009, decay 96|108|120 so the robustness neighbours stay close.
- round 17: **fourth campaign-6 candidate, set 2191** (idea 343 set 7, `af-pure-dmix-6`): 1h, venue part = 2 × (five-
  venue gap change + HL gap change, both flipped, + Coinbase premium change) + HL gap level flipped (1/7), normalised,
  ×2 + liq ×1, decay 108: sharpe 1.91, IR 0.10, mrgn 4.37 (s×m 8.3), IS 1.91 / semiOS 2.29, yearly 0.07 / 0.22 / 0.01 /
  0.11 / 0.14 / 0.08, pool 0.41, maxDD 16 %. pnl corr **0.65 with 2074** (just under the bar), 0.60–0.61 with 2025,
  2119, 1009 — a blend of this campaign's books. HL level at 1/4 (2184) is 0.71 with 1009. Next: intraday (2 h / 6 h)
  HL and Coinbase changes + liq (dmix-7).
- round 18: intraday (2 h / 6 h) HL change + Coinbase change + liq (344): IR 0.11–0.12, IS up to 2.29, but mrgn
  1.7–3.6 and pnl corr 0.78–0.83 with 2119 — HL change is one family at any horizon. Next: Coinbase intraday change
  alone (cbd-5), Bybit + OKX spot intraday change (dbyb-2), each + liq.
- round 19: **Coinbase USD premium intraday change** (2 h mean, 6 h change) + liq 1/2–1/3 (346): every set passes perf,
  IR 0.11–0.14, IS 1.9–2.5 / semiOS 3.25–3.8 — the strongest raw leg of the campaign — but pnl corr 0.77–0.83 with
  2119 (and 0.72–0.77 with 390). Bybit/OKX spot intraday change + liq (345) also 0.85 with 2119. 2119's pnl is mostly
  its liq leg: any X + liq ×1 at decay ~108 lands on it. Next: Coinbase intraday with liq at 1/4, 1/5, none (cbd-6).
- round 20: Coinbase intraday change with liq 1/4–1/5 (347) still 0.76–0.80 with 2119 (IR 0.13–0.14, semiOS 4.0–4.2);
  **without liq (2227): IR 0.11, sharpe 2.1, IS 1.91 / semiOS 3.06, max pnl corr 0.33** — independent of every
  candidate, but mrgn 1.3. Even a thin liq leg dominates the pnl. Next: smooth the Coinbase leg (6|24|48 h mean) and
  decay 162–486 for margin, no liq (cbd-7).
- round 21: smoothing the no-liq Coinbase intraday leg buys margin: 48 h mean + decay 486 (2237) IR 0.09, mrgn 12.3,
  IS 1.53 / semiOS 1.91, but the book is lopsided (104 long / 49 short). 6 h mean keeps IR but mrgn ≤ 2.6. Next: mean
  48|72 × decay 486|720, alone or + five-venue intraday change at 1/3 (cbd-8).
- round 22 (decision point, 5 flat rounds): mean 48|72 × decay 486|720 on the no-liq Coinbase leg (349) IR ≤ 0.09;
  adding the five-venue intraday change ruins it (IR ≤ 0.04). Decided **continue**: the book is 104 long / 49 short
  because fillna 0 puts non-Coinbase coins at zero, which the final csznormalize turns into small longs. Next (cbd-9):
  same leg without fillna (only Coinbase-listed coins traded), mean 24|36|48, decay 324|486.
- round 23: without fillna 0 (350) only ~30 Coinbase-listed coins a side trade and IR falls to ≤ 0.05 — part of the
  edge is the tilt toward coins *not* on Coinbase (they sit at 0, i.e. mildly long, vs Coinbase coins whose premium
  fell). With fillna, mean 36|48 × decay 486 stays IR 0.08–0.09. Next: + five-venue gap level (cbd-10), multi-horizon
  Coinbase change 6 h + 12 h (+ 24 h) (cbd-11), both no liq.
- round 24: Coinbase smoothed + five-venue gap level (351) IR ≤ 0.03; multi-horizon Coinbase change 6/12/24 h (352)
  IR ≤ 0.06. The no-liq Coinbase edge is specific to the raw 6 h change; smoothing past it only buys margin. **Pivot**
  (dropped 351/352 lineages). Next: Coinbase intraday + a *slow* liq leg (48|96 h mean) instead of 2119's 12 h one (cbd-12).
- round 25: **fifth campaign-6 candidate, set 2272** (idea 353 set 2, `af-pure-cbd-12`): 1h, Coinbase USD premium
  intraday change (2 h mean, 6 h change, unflipped) + **slow** liq leg (48 h mean, flipped), 1:1, decay 108: sharpe
  2.1, IR 0.11, mrgn 4.38 (s×m 9.2), IS 1.72 / semiOS 2.87, yearly 0.16 / 0.06 / 0.06 / 0.10 / 0.14 / 0.16, pool 0.41,
  pnl corr ≤ 0.63 (2119), maxDD 29.7 %, tvr 417. A 48 h liq mean instead of 12 h is what moved it off 2119
  (12 h version: 0.77–0.83). 96 h liq too slow (IR 0.08–0.09). Campaign stopped: target 5, 3.8 h, 45 jobs.
- Campaign-6 takeaways: (1) on the delta venues the one-day *change* of the gap carries the edge, levels/std/skew/
  activity do not; (2) every slow liq ×1 leg at decay ~108 makes books cluster (0.6–0.85) — vary the liq horizon or
  weight to separate them; (3) the Coinbase 6 h premium change is the strongest new raw leg (IR 0.11 alone, corr ≤ 0.33)
  but needs a low-turnover partner for margin.

## Production results of the 30 pure alphas submitted 2026-12-01 22:47 (user pasted the refusals)
- Alpha ids map to our sets by the unix time in the id (alpha<unix seconds>…) against the submit log.
- **"index 0 is out of bounds for axis 0 with size 0"** (8): 1946, 1589, 1390, 1812, 1905, 1511, 1720, 1294 — every
  one reads `news_coin_net_*` (NewsSentimentLean_5m). Production has no news data (the platform document: "Data
  production does not run no longer stops the Submit: production answers it"), so the loader returns an empty array.
  1440 and 1546 also read news and were not in the pasted list (status unknown). Do not submit news-based pure alphas.
- **"Sharpe * margin is too low"** (7): 1004 (s×m here 8.2 → prod 5.01), 601 (10.0 → 5.61), 1009 (8.7 → 6.99),
  985 (8.7 → 7.60), 411 (9.3 → 4.80), 2272 (9.2 → 6.30), 390 (8.6 → 4.08). Production yearly IR differs most in
  2026 (here 0.13–0.23, prod −0.05–0.12): here 2026 = 2026-01-01..2026-06-01 (semiOS end), production runs on later
  data. Earlier years differ too (411 2022 0.20 → 0.09; 1009 2021 0.11 → 0.06): production re-simulates in its own
  simulator and config ("only your nodes, description and bar are yours").
- All 7 sat close to the bar here (s×m 8.2–10.0, Total IR 0.10–0.12). Keep a buffer: s×m ≥ ~12 and Total IR ≥ 0.12
  before calling a pure alpha submittable.
- More notices: 317 refused (s×m 7.08; 2026 0.09 → 0.07), 405 refused (s×m 7.86; 2026 0.06 → 0.03), **667 accepted
  into production with 2026 IR −0.08** (here 0.12). For 667, 317 and 405 the years 2021–2025 match here within
  ±0.04 (667: 0.18/0.26/0.10/0.06/0.16 here vs 0.15/0.25/0.11/0.07/0.17 prod), so the gap is mostly **2026 after
  2026-06-01**, which the research window never shows: these signals lost money from June 2026. Production's own
  checks have no per-year rule, so a negative 2026 still passes there. Our yearly_min rule only sees Jan–May 2026.

## Criteria change + campaign pure #7 (2026-12-01, user: apply the buffer and repair every refused alpha)
- purealpha.yaml: total_ir_min 0.10 → 0.12, sharpe_x_mrgn_min 8 → 12, yearly 2025 IR 0.06 → 0.10 (2026 stays 0.06);
  `forbidden_dataset_prefixes: ["news_"]` refused at ingest (PureWorker._validate; test_forbidden_dataset_rejected).
- data/purealpha.db (backup purealpha.db.bak-20261201-prod): the 17 refused sets now have submitted=0, distinct_ok=0
  and `extra.production` with the alpha id and reason, so repairs are not blocked as duplicates of them; 667 keeps its
  production result in `extra.production`.
- Campaign 7 (target off): ideas 354–370 `af-pure-fix-<set>`, one per refused set, materialised to the set's values,
  final decay ×1 / 1.5 / 2 / 3 / 4; news ones with every news-derived node removed (an add with one news input passes
  the other through).
- Campaign 7 result (2 rounds, 44 jobs, ideas 354–394): **no repair passes the new bar.** Longer decay buys s×m ≥ 12
  for 1009, 1294, 1720, 1812, 1946, 2272, 601, 985, 411 but IR then sits at 0.10–0.11 (< 0.12); 1511, 1905, 405 keep
  IR 0.12–0.14 but s×m 10–11.9, and 405 at decay 54–68 (s×m 12.6–15) has 2026 IR 0.01–0.03 (production saw 0.03).
  1004, 1390, 1589, 317 stay short on both. Repaired 390 (set 2345: IR 0.12, s×m 25.5, 2025/2026 0.13/0.11) passes
  everything but is 0.82 with 2119. These books top out at IR ≈ 0.11 once margin is bought; more window tuning would
  only fit the research window again. Stopped by hand. New alphas need stronger raw legs, not repairs.
- 2026-12-02, user request: submitted 10 repairs that pass only the platform bar (candidate=1 set by hand, noted in
  `extra.manual_submit`), set picked per alpha by yearly 2025/2026 ≥ 0.06 first, then highest s×m: 2346 (390),
  2404 (1009), 2520 (1294), 2315 (1720, 2025/2026 0.00/0.02), 2450 (1812, 0.02/0.12), 2545 (1946, 0.05/0.28),
  2336 (2272), 2552 (601), 2362 (985, s×m 8.67 — the only set with both years ≥ 0.06), 2492 (411). All accepted by
  BitMeta (fresh pool corr 0.24–0.52); production verdicts pending.

## Campaign pure #8 (2026-12-03 16:07, user: find ONE pure alpha on data no submitted alpha reads)
- Datasets read by submitted pure alphas (purealpha.db `submitted=1` + the 10 repairs of 2026-12-02): liq_imbalance,
  close_5m, Coinbase close, Binance/OKX/Gate funding stats mean, basis_bps, Hyperliquid/XT/KuCoin/Crypto.com/OKX/
  BTCTurk/WhiteBIT/BigONE/LBank deltas, Gate perp close, Binance spot close, top long/short (account, position),
  quote_asset_volume, Phemex close, MarketCap.circulating_supply, news. Off limits for this campaign.
- Every pre-campaign lineage (121 roots) put in `abandoned_roots` so auto-mutation only refines campaign-8 ideas.
- Round 1 (ideas 395–398), each vs its own two weeks, both signs: Binance taker buy/sell ratio (TakerLongShortRatio,
  never used before), global long/short account ratio level or 1–3 d change, perp buyer share by count minus by amount
  (TradeStat), open interest / traded quantity (OI + TradeStat).
- Rounds 1–6 (ideas 395–417, 23 jobs): on data no submitted alpha reads, every single leg is weak. Taker buy/sell
  ratio, global long/short (level or change), perp buyer share count−amount, OI/quantity, OI$/market cap, raw
  liquidation sell−buy volume / OI: all IR ≤ 0.05. Bybit spot/perp and OKX+Bybit vwap gap intraday change ≤ 0.04;
  Bitfinex/Bitso/Bitvavo premium change over the perp vwap ≤ 0.05 alone, 0.06 as a consensus (the Coinbase 6 h change
  edge does not transfer to other fiat venues). OKX-side gap (okx_spot_usdt_binance_usdm_usdt) z168 unflipped:
  IR 0.08 at 1h, **0.10 on 4h (IS 2.29, s×m 5.8)** but yearly 0.03/0.30/0.13/0.09/0.05/−0.02 — a 2022 edge.
  Hyperliquid share of perp volume z336 unflipped: IR 0.06, mrgn 5.6, 2024 0.21 / 2025 0.07 / 2026 −0.05.
  Raw-liquidation slippage legs without liq_imbalance leave a 5/30-coin book (sparse) — useless alone.
  Round 7: stack the year-complementary legs (OKX gap, HL share, fiat consensus, vwap gap flipped) at 1h and 4h.
- Round 7–8 (ideas 418–422): stacking OKX-side gap z + HL volume share z (+ fiat premium change consensus) reaches
  IR 0.11 (1h GHF decay 36: IS 2.48 / semiOS 0.38, s×m 5.8; 4h GH decay 6: s×m 6.9) but yearly stays 2022-driven
  (2025 0.03, 2026 ≈ 0). On a 1d bar the stack falls to IR ≤ 0.07 (fiat leg turns noise at 1d). The legs that are
  strong recently (global L/S level, taker ratio, Bitso premium change) are strong **only in Jan–May 2026**
  (0.2–0.3) and negative 2021–2023 — the production-gap pattern; not used.
- 2026-12-03 ~17:10, user widened the scope: unused *fields* of used datasets are allowed (not liq_imbalance itself).
- Liquidations_5m one side alone (ideas 426–435): liq_long_notional 48 h rank **flipped** IR 0.05 but mrgn 15–29 at
  decay 108–364 (s×m up to 11). It is mostly a size tilt: divided by traded amount (430) the sign turns and IS goes
  negative. liq_max_notional similar (IR 0.03, mrgn 15–19). Deleveraging intensity (long+short notional / OI$) and
  liq_vwap distance ≈ 0.
- **Decay each leg at its own speed, then sum** (433, 436): fast part (OKX-side gap z + HL share z, decay 24–36) +
  slow part (long-liq notional flipped, decay 108–162), 1:1 → IR 0.09, IS 1.72–1.91 / semiOS 1.15, s×m 11.7, pool
  corr 0.58 (set 2901, 2926). 2:1 → IR 0.10, s×m 9.3 (2897). Summing before one decay (429) lets the slow leg swamp
  the fast one. Adding Bybit spot / perp gap-change legs (437) lowers s×m (≤ 8.4). Yearly of 2901:
  0.04/0.24/0.14/0.10/**0.06**/0.08 — 2025 is the binding gap.
- Every historical pure set with 2025 IR ≥ 0.12 (≈30 distinct recipes) reads liq_imbalance: the 2025 edge in this
  universe is the liquidation-imbalance reversal. Without it no leg found here exceeds 2025 IR 0.08.
- Round 15 (ideas 438–443): OI change × vwap return (closing- vs opening-driven moves, 441) ≈ 0 and lopsided
  (50 long / 115 short); Binance perp vwap over CMC global price (440): z vs month IR 0.02 (semiOS 2.1, IS 0),
  one-week change IR 0.05, mrgn 8.3. Slow-leg decay 162–486 in the 2-1 stack (438) holds IR 0.10 but s×m 9.1–9.3;
  the Bybit-leg stack and HL-share sweeps stay at IR ≤ 0.08 / 0.06.
- 2026-12-03 17:52 campaign 8 **paused by the user** (left active, no more steps): 1.73 h, 49 jobs, 0 candidates.
  Best near misses: set 2901 / 2926 (IR 0.09, s×m 11.7, 2025 0.06) and 2897 / 2944 (IR 0.10, s×m 9.3, 2025 0.04).
  Weak single-leg lineages are in `abandoned_roots`; only the af-pure-stack-1 lineages are auto-mutated on resume.
- 2026-12-03 18:38 resumed (user: may combine with earlier good directions if ≥1 unused field carries a leg;
  max_hours 6.8 to cover the pause). **Target reached at 18:55 (2.67 h, 54 jobs): idea 445 `af-pure-stack-1`
  select17** = fast new-data part (OKX-side gap z168 + Hyperliquid volume share z336, summed, decay 24|36,
  normalised) + slow liq_imbalance reversal (12 h mean flipped, decay 108, normalised). Every lm=12 set passes:
  IR 0.12–0.13, s×m 14.5–25.7, IS 2.29–2.67 / semiOS 1.72–2.48, 2025 0.10–0.14, pool 0.61–0.65. Weights:
  2:1 (2990, the auto-picked distinct one) has 2025 on the bar (0.10) and pool 0.646; 1:1 (2997: IR 0.13, s×m 19.6,
  2025 0.14 / 2026 0.10, pool 0.641, mine 0.48) is the balanced pick; 1:2 (2998: s×m 25.7, pool 0.607, mine 0.35)
  has the most buffer but the new-data part is only a third. lm=48 (2272-style slow liq) keeps 2025 ≤ 0.08.
  The fast new-data part supplies IS/2022–24, the liq leg supplies 2025 and margin — neither passes alone.
- Same round, idea 444: new-data part + Coinbase premium intraday change → IR 0.14, IS 2.87 / semiOS 2.1, but
  s×m ≤ 6.8 (mrgn 2.3–3.3); adding the slow long-liq-notional leg does not fix the margin.
- 2026-12-03 19:17, user request: **submitted set 2998** (idea 445 set 8, `af-pure-stack-1` select17, 1:2 new-data :
  liq) via `alphaflow --config purealpha.yaml approve 2998`; fresh pool corr 0.607 (alpha7995), mine 0.35.
  BitMeta saved config_20261203_121740.xml (acceptance is asynchronous; production verdict pending).
- 2026-12-03 ~19:20: **set 2998 refused by production**: "index 0 is out of bounds for axis 0 with size 0"
  (alpha1796300266827909465_2641261) — production lacks a dataset it reads. OKX-side gap is in production (317,
  405 ran there and failed only on s×m), Hyperliquid *delta* too (985/1004/1009). Never seen in production: 
  `hyperliquid_usdm_usdc_volume_5m` (HyperliquidUsdmUsdc_BaseData_5m) and `binance_usdm_usdt_quantity_5m`
  (BinanceUsdmUsdt_TradeStat) — one or both are research-only. 2998 now submitted=0, distinct_ok=0,
  extra.production set. Repairs: 449 (OKX gap only + liq, no suspect data), 450 (HL volume over BaseData volume_5m).
  Before submitting a pure alpha, prefer datasets some production-run alpha has already read.
- 2026-12-03 19:35, user request: **submitted set 3024** (idea 450 set 3, `af-pure-stack-1` select20: 2998 with
  BaseData volume_5m instead of TradeStat quantity), fresh pool 0.607 → config_20261203_123457.xml. If production
  refuses it again with "index 0", the missing dataset is HyperliquidUsdmUsdc_BaseData_5m; the user will then ask
  to submit set 3020 (idea 449, OKX-side gap + liq only, pool 0.649 — re-check corr first).
- 2026-12-03 19:37: **3024 refused by production too** ("index 0", alpha1796301303486523315_2651897) → the missing
  dataset is **HyperliquidUsdmUsdc_BaseData_5m** (TradeStat status still unknown). purealpha.yaml now forbids
  `hyperliquid_usdm_usdc_` at ingest (the Binance-vs-Hyperliquid delta dataset is fine). Per the user's fallback
  plan, **submitted set 3020** (idea 449 set 3: OKX-side gap z + liq_imbalance 12 h flipped, 1:2, decay 36/108),
  fresh pool 0.649 → config_20261203_123703.xml. 3024 marked submitted=0 with extra.production.
- 2026-12-03 19:45: **3020 refused by production: "Pcorr too high: 0.67 > 0.65"** (research pool corr 0.649) —
  production's pcorr limit is 0.65 and it measured ~0.02 higher than research. Aim for research pool ≤ ~0.60.
- Decorrelation sweeps of 3020 (ideas 451–452, all OKX-side gap + liq_imbalance 1:2): the OKX gap leg is what
  correlates with the pool's top alpha (alpha7995): 1:1 weights 0.72, 1:2 0.65. Changing the gap windows (mean
  3/6/12 h, z 336/504 h) only gives 0.63–0.64 and IR drops to 0.11. **Slowing the liq leg decay is what works**:
  decay 108 → 162 gives 0.60–0.61, → 243 gives **0.569** (set 3039: IR 0.12, s×m 22.5, IS 2.1 / semiOS 2.67, 2025 0.15 /
  2026 0.11, maxDD 24.8 %); 3041 (gap decay 48, liq decay 162): pool 0.603, s×m 28.8, maxDD 15.1 %. A faster liq decay
  (72) raises pool corr to 0.68–0.70.
- 2026-12-03 19:55, user request: **submitted set 3039** (idea 452 set 2, `af-pure-stack-1` select22: OKX-side gap z
  decay 24 + liq_imbalance 12 h flipped decay 243, 1:2), fresh pool 0.569 (alpha7995) → config_20261203_125541.xml.
- 2026-12-03 20:10, user request: also submitted **3041** (pool 0.603 → config_20261203_131030.xml) and **3038**
  (pool 0.610 → config_20261203_131035.xml), siblings of 3039 (same select22). Production may refuse them on pcorr
  against 3039 itself once 3039 is live.
- 2026-12-03 20:15: **3039, 3041, 3038 all refused: "Review pcorr too high" 0.73 / 0.78 / 0.77 vs
  alpha1796140257636170183_3751968 = our own set 2119** (submitted 2026-12-01; matched by the unix time in the id and
  confirmed by daily pnl corr 0.80–0.83). The BitMeta research pool corr (0.57–0.61) does NOT include our submitted
  pure alphas in the review pool, so the check before submitting must be `data/pure_pc2.py <sets> <all submitted=1
  sets>` (daily pnl corr vs every submitted pure alpha). Production's review pcorr was ~0.05 below our pnl corr here.
- Decorrelation from 2119/2336 (ideas 453–456): the liq_imbalance 12 h leg carries the corr. Z-scoring it in time or
  a longer mean (24/48 h) kills IR (0.04–0.09). What works is a third leg, slow **long-liquidation notional** (48 h
  mean, csrank, flipped, decay 162; alone only 0.29 vs 2336), with liq_imbalance at a low weight. Best: **set 3073**
  (gap : long-liq notional : liq_imbalance = 2:2:1, liq decay 243): IR 0.12 (est 0.147), s×m 18.0, IS 2.48 / semiOS
  1.91, 2025 0.10 / 2026 0.10, maxDD 22.5 %, max pnl corr vs submitted 0.51 (2336), research pool 0.595 (alpha6612).
  3058 (1:1:1) has more IR but corr 0.64 vs 2336.
- 2026-12-03 20:53, user request ("nộp thử cả 3"): submitted **3073** (config_20261203_135341.xml), **3074**
  (…_135347.xml), **3058** (…_135352.xml), in that order. They are siblings (pnl corr ~0.95+ to each other), so if
  3073 enters the review pool first the other two will likely be refused on review pcorr against it.

## Campaign pure #9 (2026-12-04 15:25, user: lowest prod corr, pool_corr_max 0.30, NF10)
- The old low-pool pure candidates (605 pool 0.22, 613, 390, 708, 1845 at 0.24–0.30) are 0.71–0.91 pnl corr with our
  own submitted pure alphas (2552, 667, 709, 2346, 2450): BitMeta's research pool hides them. Real target here =
  research pool < 0.30 AND pnl corr vs every submitted=1 set low (pure_pc2.py).
- Our 26 submitted pure alphas are liq_imbalance (21) + venue gaps/premia + funding. `mul` interactions were used
  only 9 times ever → round 1 (ideas from inbox 15:25): liq reversal × weight (volume surge, trade size, squared
  funding z) — same 2025 engine, different book.
- 15:40 round 1: liq reversal × weight → IR ≤ 0.09. Weight toward *quiet* coins (7 d / 6 h volume, decay 36: 3092,
  3096) cuts corr vs ours to 0.49–0.54 (2346) and research pool to 0.46–0.49 (alpha7995); trade-size or funding²
  weights keep 0.74–0.76 vs 2346. Dropped campaign-8 stack lineages (pool ≥ 0.57) from auto-mutation (decide pivot).
  Round 2: quiet-liq + supply growth short + funding gap (ix-4); low-volume return reversal (ix-5).
- 15:50 round 2: supply growth short leg gives research pool 0.18–0.24 (3107, 3110) but 0.72–0.77 vs our 2450
  (supply+basis+funding repair); low-volume 6 h return reversal (3112: IR 0.09, mrgn 2) is 0.25 vs ours but pool 0.56
  (alpha7753, a reversal alpha). Quiet-liq (3096): pool 0.46, ours 0.49. Round 3 (ix-6): quiet-liq + quiet reversal,
  each decayed at its own speed, ± supply.
- 15:55 round 3: **quiet-liq (decay 36) + quiet 6 h reversal (decay 6|12), each normalised** reaches IR 0.12
  (3120/3123, IS 1.91 / semiOS 3.25) with pool 0.47 (alpha7753) and ≤ 0.29 vs ours; + supply short (3121) → pool
  0.34, ours 0.41 (2450), IR 0.12 — but mrgn 2.0–3.3 (s×m ≤ 7). Basis 24 h change flipped + quiet-liq (3127/3129):
  IR 0.10–0.11, pool 0.53, ours 0.60 — dropped. Round 4: slow the 3121 legs (Q 36|72, R 12|24, final 1|24, supply ×2).
- 16:02 round 4: slowing the 3121 legs trades IR for margin almost 1:1 — Q 72 / R 24 / no final decay (3146): IR 0.11,
  mrgn 4.6, s×m 9.6; any final decay 24 drops IR to ≤ 0.08. 4h bar (468) IR ≤ 0.09, mrgn ≤ 3.3. Last try (469):
  Q decay 108|162, R 24|48, Q×2.
- 16:08 round 5: **set 3159** (idea 469: Q decay 108 + R decay 24 + U, weights 2-1-1, no final decay) passes every
  pure criterion except the 0.30 bar: IR 0.12, sharpe 2.29, mrgn 6.12 (s×m 14.0), IS 1.91 / semiOS 3.82, research
  pool 0.37 (alpha600113; ties spread 0.33–0.37), pnl ≤ 0.53 vs ours (2119). Slow liq leg (108–162) + liq ×2 is what
  lifts margin; R decay 48 drops IR to 0.09–0.10. Round 6: weight sweep around 3159 (idea from 16:08).
- 16:16 round 6 (idea 470, weights around 3159): supply weight is the pool-corr dial — Q2RU 0.37, Q2RUU 0.31 (IR 0.11,
  s×m 13.7), Q2RU3 **0.27** (IR 0.10, s×m 13.2); more Q/R raises it (Q3R2U 0.44, Q3R2UU 0.40 with IR 0.12, s×m 12.5).
  Round 7: supply-growth window 7|15|60|90 d with supply ×2|×3 to get IR back at low pool.
- 16:25 round 7: robust probes of 3159 are stable (IR 0.11–0.13 across volume window 4/6/9 and R decay 16/24/36);
  volume window 9 h is best (3180: IR 0.13, s×m 16.3, pool 0.37). Supply window: 30 d (720) is best; 15 d IR 0.11,
  7 d / 60 d / 90 d weaker. Next: 3180 with supply ×2|×3 (vs 9|12, R 24|36).
- 16:32 round 8: supply ×2 on 3180 (476) and every neighbour sweep (474/475) sit at IR 0.10–0.11: the frontier of
  this recipe is IR 0.12 ↔ pool ≥ 0.37, IR 0.11 ↔ pool ~0.31, IR 0.10 ↔ pool 0.27. Last try (ix-9): a 4th leg with
  its own IR (Binance-over-OKX funding gap, whale concentration flipped) on the supply-heavy book.
- 16:40 round 9 (idea 477): **the Binance-over-OKX funding-gap leg restores IR on the supply-heavy book** — set 3219
  (quiet-liq ×2 decay 108 + quiet reversal decay 24 + supply ×2 + funding gap, no final decay): IR 0.13, sharpe 2.48,
  mrgn 6.61 (s×m 16.4), IS 2.1 / semiOS 3.63, research pool **0.293** (alpha6663), pnl 0.61 vs our 2450 (supply+funding
  family), 0.45 vs 2119. Whale concentration (flipped) adds pool corr (0.44) and costs IR. Neighbour sweep queued (18 sets).
- 16:50 round 10 (idea 478, 18 neighbours of 3219): **9 pass** — every set with quiet-liq decay 108 (volume window
  6/9/12 h, reversal decay 16/24/36), pool 0.290–0.299; liq decay 162 gives 0.304–0.321. **Distinct candidate #1 = set
  3223**. Best: 3230 (= 3219: IR 0.13, sharpe 2.48, mrgn 6.61, s×m 16.4, pool 0.293), 3236 (vs 12: IR 0.13, mrgn 6.72,
  pool 0.295), 3237 (IR 0.12, mrgn 7.28, pool 0.296). Yearly 0.17/0.15/0.04/0.09/0.15/0.30, maxDD ~16 %, 87/72 coins.
  pnl vs ours 0.59–0.63 (2450), 0.44–0.47 (2119). Next: funding ×2 / no-reversal variants (cut the 2450 tie).
- 16:58 round 11 (idea 479): **funding gap ×2 cuts the 2450 tie** — set 3242 (Q2RUFF, R decay 24): IR 0.15, sharpe 2.87,
  mrgn 5.75 (s×m 16.5), IS 2.48 / semiOS 4.01, pool 0.291, pnl ≤ 0.48 vs ours (2119 0.48, 2346 0.47, 2450 0.46),
  yearly 0.23/0.17/0.08/0.07/0.17/0.31, maxDD 16.6 %. Lowest pool: 3243 / 3247 (Q2RUUFF) 0.262–0.264 but 0.62–0.64 vs
  2450. All 0.90–0.98 vs 3223 → same family, not distinct. Without the reversal leg (Q2UUFF) IR 0.11.
  Round 12: no-liquidation books (R, U, F only) for a second distinct family.
- 17:08 round 12 (idea 480): no-liquidation books (R, U, F) reach IR 0.12 with pool 0.29 and only 0.06 vs our 2119,
  but 2025 IR 0.08 (the known liq-free 2025 gap), mrgn ~4 (s×m ≤ 9.4) and 0.71 vs 3223 — not a second family.
- **Campaign pure #9 stopped by Claude (1.8 h, 22 jobs): 1 distinct candidate under pool 0.30 — set 3223** (family
  af-pure-ix-9: quiet-coin liq reversal ×2 decay 108 + low-volume 6 h reversal + supply growth short + Binance-over-OKX
  funding gap). Best picks of the family: 3242 (pool 0.291, IR 0.15, s×m 16.5, ≤ 0.48 vs ours), 3243 (pool 0.262, IR
  0.13, s×m 15.5, 0.62 vs 2450), 3230 (pool 0.293, IR 0.13, s×m 16.4). Lessons: (1) BitMeta research pool hides our own
  pure alphas, so check pure_pc2 first; (2) `mul` with a quiet-coin weight (7 d / 6–12 h volume rank) decorrelates the
  liq reversal from our 21 liq alphas; (3) supply growth is the pool-corr dial, the funding gap restores IR and cuts the
  tie to 2450; (4) slow liq decay (108) + no final decay gives the margin.
- 2026-12-04 17:23, user request ("nộp theo thứ tự 3242 và 3223"): **submitted 3242** (idea 479 set 1, `af-pure-ix-9`
  select4, fresh pool 0.291 → config_20261204_102234.xml) then **3223** (idea 478 set 0, select3, fresh pool 0.297 →
  config_20261204_102256.xml). They are siblings (daily pnl corr 0.90), so production's review pcorr may refuse 3223
  against 3242 once 3242 is in the review pool (as 3039/3041/3038 were refused against 2119). Verdicts pending.
