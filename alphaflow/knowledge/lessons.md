# Lessons learned (append after every /alpha-iterate round; newest at the bottom)

## Platform mechanics (BitMeta template metas)
- Idea XML for a template meta: `<Combo><Mnp moduleId="mnpStar" booksize="20e6"><Nodes> … </Nodes></Mnp></Combo>`; the node named `alpha` is the book.
- Allowed: `type=` nodes (rolling_sum, rolling_mean, rolling_decay, rolling_zscore, rolling_delta, div, add, flip, universe, csrank, csznormalize, load_data_resample …). Refused: get/select/collapse/level/weight/save_data.
- `add` uses only its first two inputs: nest adds for 3+ legs.
- `|` in an attribute makes parameter sets, cartesian across all attributes (incl. `type="csrank|csznormalize"`, `in="a,b|a,c"`, template params like `exchange="all|offshore"`, feature `name="x|y"`). Two load nodes each with a `|` list → cartesian product where only matching pairs are meaningful.
- XML comments: one line, never containing `--`.
- End with `universe` → `csznormalize` named `alpha`. Ending with `csrank` alone gives a long-only book (csrank is 0..1).
- First run on new template parameter values builds a cache (a few minutes).
- Universe `MinCap20MVol2M_NF10` holds only ~15–25 of a single chain's coins → books are small; watch nlong/nshort.

## Submit checks (BitMeta) — see config.yaml for the active thresholds
IS & semiOS sharpe ≥ 0; Total IR ≥ 0.10 (≥ 0.19 if reading ethereum); sign·|sharpe·mrgn| ≥ 8; pool corr < 0.5; sentence ≥ 20 chars; newest template version; ≥ 100 wallets.
**User rule (2026-11-28): IR of year 2025 AND year 2026 must each be ≥ 0.06** (yearly rows from the portfolio endpoint). This is the binding constraint: alphas must be strong *recently*, not just in 2023–2024. Example: solana size+breadth (Total IR 0.11) fails with 2025 IR 0.04 and 2026 IR 0.02. Prefer signals whose semiOS sharpe is ≥ ~1.2.

## What worked (2026-11-27/28 manual rounds)
- solana CEX flows: rank(net/gross flow share 24h, decay 168) + rank(wallet breadth (in−out)/(in+out) 24h, decay 72|168), flip, csznormalize → sharpe 2.10, IR 0.11, pool corr 0.47.
- coinbase CEX holdings: flip(rank z(holding,480)) + rank z(concentration,168) + rank z(top_share,168), decay 72 → sharpe 2.10, IR 0.11, pool corr 0.17 (start 2024-01-01: earlier coverage is 1–2 coins).
- arbitrum CEX holdings: venues↑ + holders↑ + holding falling vs month + concentration falling → sharpe 2.67, IR 0.14, but ~1 long / 1 short (too sparse).
- bsc CEX flows: hot-wallet breadth day + 6h + 2×crossvenue share, flipped → sharpe 1.91, IR 0.10 (borderline).

## What did not work
- Raw z-scores of net flow per exchange group (sharpe ≤ 0.4); crossvenue/internal alone (≈0); hhi concentration of deposits.
- A single feature usually has pool corr 0.55–0.68 (the pool already holds the obvious ones); combining 2–3 different features brought corr under 0.5.
- Breadth alone: strong IS (2.3) but negative semiOS.
- csrank beats csznormalize as the per-leg normaliser; 168h decay lowers turnover and raises mrgn.

## Round 2026-11-28 14:08 (ideas 8–10: holding mix = flip z(holding) + z(concentration) + z(top_share))
- coinbase holding mix with the DEFAULT start (2023-08-01): sharpe 1.91, IR 0.10 (curve est. 0.094 → fail), 2025/2026 IR 0.10/0.17 OK, but **mrgn −22** — the late-2023 stretch (1–2 coins a side) costs more than it earns. Needs something that stays flat while coverage is thin, not a later start date.
- bsc holding mix: semiOS very strong (2.3–3.4) but IS ≈ 0 → Total IR 0.03–0.05. A recent-regime signal on bsc; worth combining with an IS-strong bsc leg (e.g. the bsc flow breadth+crossvenue alpha).
- solana holding mix: steady but weak, sharpe 0.76–1.34 (IR 0.04–0.07) in IS and semiOS alike. Shorter decay (72) beat 168.
- Criteria fix: sharpe×mrgn is now the signed product (negative mrgn fails).

## Round 2026-11-28 15:41 (campaign 2; ideas 17–19: first bsc-holder-distribution ideas)
- coinbase holding mix has plateaued: auto-sweeps of ZH/D windows (ideas 13–16, the 13-4 child re-queued 4 times) all give sharpe 1.91 with curve IR 0.090–0.096 < 0.10. Window tuning cannot fix it; it needs a new leg, not another sweep.
- bsc-cex-flow idea 5 (select11) XML bug: legs `Ahk` (net hot share) and `Dhk` (largest-wallet balance) are built but never used, because `s` adds `Phk` twice (`s1,Phk`, then `s2,Phk`). Wiring in the fourth leg is an untested variant.
- bsc-holder-distribution uses the `mnpUniverse` combiner (not mnpStar) and ~240 bsc coins. A new family with no pool exposure yet: tried old-holder share Δ + holder growth, issued-short + entry/exit balance, top-1 % / belief Δ + whale entry.

## Round 2026-11-28 15:44 (campaign 2, taken over by session auto-alpha-generation-workflow)
- Auto-mutation now stops after 4 automatic children per lineage (`campaign.max_auto_per_lineage`); the coinbase holding lineage hit it.
- Idea 22: coinbase holding mix + a 4th leg z(share of inventory on korea|us venues, 168h), both signs swept, start 2024-01-01.
- Note on the earlier bsc-cex-flow idea 5 "bug": `s.in` was a 4-way sweep (`s2,Phk|s2,Xk|s2,Ahk|s2,Dhk`), so legs Ahk/Dhk were tested in sets 2–3 (both failed on 2026 IR 0.04). Not a wiring bug.
- 15:58: bsc-holder-distribution (mnpUniverse) jobs sit in "building cache 0/3–4" for 16+ min and hold 3 of 4 slots; budget for long first runs on mnpUniverse templates.
- 15:58: queued coinbase-cex-flow and arbitrum-cex-flow ports of the bsc hot-breadth + crossvenue alpha (H decay 48|72|120).
- 16:10: idea 22 (coinbase holding mix + korea|us inventory-share leg, both signs) did not help: best curve IR 0.094, same plateau. The coinbase holding family is exhausted at IR ≈ 0.095 with start 2024-01-01.
- 16:10: campaign progress now also counts a child beating its parent, or a new root idea with near-miss score ≤ 0.5.
- 16:22: arbitrum-cex-flow port of the bsc hot-breadth + crossvenue alpha (idea 23): sharpe 1.72, IR 0.09, mrgn ≈ 8.3, n 3/4, all three H decays alike → promising; auto-sweeps queued (ideas 25–26). Book is thin (3–4 coins a side), at the min_nlong/min_nshort limit.
- 16:22: fix: auto-mutation scanned only the 12 best near misses, all from the capped coinbase lineage; it now scans 60.
- 16:33: coinbase-cex-flow port of the bsc breadth + crossvenue alpha failed (sharpe 0.38, semiOS −0.19): the recipe does not transfer to coinbase flows.
- 16:33: auto-mutation now makes one child per parent idea and strategy (robust probes stay per set); a third arbitrum sweep of identical siblings was cancelled.
- 16:45: arbitrum flow sweep (idea 25) = same IR 0.09 as its parent: window tuning does not move it. Auto-mutation now only re-mutates a child that beat its parent, and never two children of one parent in a round.
- 16:57: bsc-holder-distribution (mnpUniverse, ~240 coins): 75 min and still "building cache 0/4". Stopped 2 of the 3 jobs (ideas 18–19, can be requeued) and kept idea 17. Avoid launching several mnpUniverse bsc ideas at once.
- 16:57: arbitrum flow window sweeps (ideas 25–26) are identical to the parent (IR 0.09); the structural 4th-leg idea is idea 31.
- 17:10: set 122 (bsc flow sweep) passed every check but its daily pnl corr with the earlier bsc flow alpha (set 34) is 0.82 → not distinct. BitMeta's corr "mine" list only covers the latest ~10 ideas, so distinctness is now measured from the portfolio curves (pnl corr from 2025-01-01 vs every distinct candidate).
- 17:10: arbitrum flow + 4th leg (idea 31): all three 4th legs give IR 0.09, same as without; the arbitrum universe (3–4 coins a side) caps it.
- 17:10: solana holding + holders|venues leg (idea 32): weaker (sharpe 0.76).
- 17:10: multi-template metas now supported (`template: id1,id2`). Ideas 33 (bsc flow + bsc holding) and 34 (solana flow + solana holding): an IS-strong flow leg paired with a semiOS-strong holding leg.
- 17:20: **flow + holding in one multi-template meta works.** bsc (idea 33 set 1, x2 holding, decay 72): sharpe 1.91, IR 0.10 (curve 0.137), IS 1.34 / semiOS 3.44, 2025/26 IR 0.22/0.12, pool corr 0.28, pnl corr 0.59 with the bsc flow alpha. solana (idea 34 set 0, x1, decay 72): sharpe 1.91, IR 0.10 (curve 0.113), IS 1.91 / semiOS 1.72, 2025/26 IR 0.08/0.13, pool corr 0.34. Both are distinct candidates (pnl corr 0.08 with each other). Next: same pattern for coinbase and arbitrum.
- 17:30: arbitrum flow + holding (idea 37): sharpe 1.53, IR 0.08 — weaker than flow alone; arbitrum coverage is the limit.
- 17:30: queued bsc/solana "whale move + venue breadth" flow legs + holding mix (af-*-flow-holding-2), aiming for alphas distinct from 137/140.
- 17:40: coinbase flow + holding (idea 38): sharpe 1.72, IR 0.09, sharpe·mrgn 6.5 → smoothing queued. bsc whale-move + venue breadth + holding (idea 39): sharpe 1.34, IR 0.07 — weaker than the hot-breadth + crossvenue flow legs.
- 17:40: fix: near-miss selection now drops exhausted lineages *before* the limit (the plateaued coinbase lineage had filled all 60 slots, so new ideas were never mutated).
- 17:52: bsc-holder-distribution idea 17 stopped after 2h10m still "building cache 0/3" — this template is unusable within a 6 h campaign; do not use it.
- 17:52: solana whale-move + venue breadth + holding (idea 40): sharpe 1.72, IR 0.09 (sweep queued). coinbase flow+holding smoothing (idea 41) = no change.
- 18:03: solana whale+venue+holding sweep (idea 43 set 8) passes but pnl corr 0.78 with candidate 140: in flow+holding combos the holding leg dominates, so same-chain variants converge. Auto-mutation now skips ideas that already have a passing set. Trying a cross-chain combo (bsc flow legs + solana holding legs).
- 18:03: coinbase heavier holding + slow flows (idea 45): worse (sharpe 1.15, IR 0.06).
- 18:13: solana hot-breadth + crossvenue flow + holding (idea 46): sharpe 1.53, IR 0.08 — the size+breadth flow legs (candidate 140) suit solana better. Queued the mirror cross-chain combo (solana flow legs + bsc holding legs).
- 18:22: cross-chain combos (flow legs of one chain + holding legs of another, ideas 49 and 52) are weak (sharpe 0.96, IR 0.05) and sparse (nlong 2): keep flow and holding legs on the same chain.
- 18:26: campaign job budget raised 40 → 80 (user request). Queued flow + holding-*breadth* legs (venues, holders, korea share ±) for bsc and solana, to get alphas whose holding leg differs from 137/140.
- 18:32: holding-*breadth* legs (venues, holders, korea share) instead of the holding mix: bad (bsc sharpe −0.38, solana 0.96 with semiOS < 0). The holding mix (holding z, concentration, top_share) is what carries flow+holding combos.
- 18:32: re-running coinbase (idea 38) and arbitrum (idea 37) flow+holding from 2024-01-01 (custom start allowed), since thin early coverage drags both.
- 18:41: coinbase flow+holding from 2024-01-01 (idea 60): sharpe 1.91, IR 0.10 (curve 0.092) — close; sweep queued. arbitrum flow+holding from 2024: worse (0.96). Queued bsc and solana holding mixes from 2024-01-01 (their recent regime is strong).
- 18:50: from 2024-01-01: bsc holding mix sharpe 1.72 but IS (= 2024) −0.19; solana holding mix 0.96. coinbase flow+holding sweep still curve IR 0.093. Trying coinbase holding weight x3|x4 (holding alone from 2024 passes at IR 0.11).
- 18:58: coinbase flow+holding with holding x3|x4 (idea 66) got worse (sharpe 1.34): the coinbase combo is exhausted near curve IR 0.093. bsc holding mix from 2024 sweep (idea 65): IS fixed, sharpe 1.72, IR 0.09 — auto-sweeping on.
- 19:08: **candidate 360** — bsc holding mix from 2024-01-01 with a very long holding z (ZH 1620, D 112): sharpe 2.29, IR 0.12, IS 1.91 / semiOS 2.48, 2024/25/26 IR 0.10/0.13/0.12, maxDD 6.6, tvr 39, ~36 coins a side, pool corr 0.21, pnl corr ≤ 0.17 with every other candidate. Long z windows (1080–1620h) on exchange inventory + 2024 start is the key. Porting to solana, arbitrum, coinbase.
- 19:18: the 360 recipe (holding mix, long holding z, 2024 start) does NOT port: solana 0.38, coinbase 1.34, arbitrum 0.96. It is bsc-specific. Trying bsc inventory split by exchange group (korea|us|offshore) and by wallet class (hot|cold) for alphas distinct from 360.
- 19:27: bsc inventory by exchange group from 2024 (idea 74): **us** venues sharpe 2.48, IR 0.13, pnl corr 0.60 with 360 → probing robustness; offshore = 0.98 corr with 360 (same book); korea too thin (4 coins).
- 19:36: **candidate 394** — bsc holding mix from 2024 with inventory z on US venues (robustness-probed): sharpe 2.48, IR 0.13, pool corr 0.19, pnl corr 0.60 with 360. EU venues: IR est 0.088, corr 0.50/0.33 with 360/394 → swept (9 sets). Hot-wallet inventory ≈ 360 (corr 0.76); cold wallets and custody/other groups are weak.
- 19:36: the lineage cap counts Claude-written children too, so the whole bsc-holding family stopped auto-mutating; Claude sweeps it by hand.
- 19:45: **campaign 2 done — target reached (5 distinct alphas) in 4.18 h / 62 jobs**: 137 (bsc flow+holding), 140 (solana flow+holding), 360 (bsc holding all venues, 2024, long z), 394 (bsc holding US venues, 2024), 405 (bsc holding EU venues, 2024, ZH 1080, D 168). Max pairwise pnl corr 0.59 (360–394).

## Campaign 3 (started 2026-11-28 21:27)
- 21:35: **candidate 423** — bsc flow legs (137) + the 360 long-z holding mix (ZH 1620, M decay 112), from 2024-01-01 (idea 81): sharpe 2.87–3.06, IR 0.15–0.16, maxDD ≈ 9.5, ~30 coins a side, pool corr 0.25–0.28; 3 of 4 sets pass. Long inventory z + 2024 start also lifts the flow+holding combo.
- 21:35: 360 recipe with inventory on a single second-tier venue (okx|bybit|htx|kucoin, idea 80): weak (best htx sharpe 1.53, IS ≈ 0.4). Single venues are too noisy; keep exchange groups.
- 21:35: month net-deposit share (net/gross flow over 1080h, flipped) in place of the inventory z (idea 82): sharpe 1.91, IR 0.10 at D 112 — a flow-based stand-in for the holding z; auto-sweep queued.
- 21:42: month net-deposit share mix (idea 83 set 7, Ns 1620, D 112) passes (sharpe 2.10, IR 0.11) but pnl corr 0.92 with 360: net deposits over 1–2 months ≈ the long inventory z. Not a new signal.
- 21:42: flow legs + month net-deposit mix (idea 85) pass (IR 0.13) but corr 0.93–0.99 with 423 — same reason. Swapping holding z for its flow proxy changes nothing.
- 21:42: flow legs + long-z holding on **eu** venues (idea 84 set 2: sharpe 2.29, IR 0.12, max pnl corr 0.56 with 405/423) and on **us** venues with x2 (set 1: sharpe 3.06, IR 0.16, corr 0.68 with 423) — the only variants under 0.7; robustness probes queued (ideas 86, 87). us x1 corr 0.77 and eu x2 corr 0.74 with 405 are not distinct.
- 21:48: **candidates 456 and 461** from the robustness probes: 456 = flow legs + long-z holding on eu venues (ZH 1620, M 112, x1): sharpe 2.29, IR 0.12, max pnl corr 0.56; 461 = us venues (ZH 1080, M 75, x2): sharpe 2.48, IR 0.13, semiOS 3.25, max corr 0.61. All 9 us-x2 probe sets pass (very robust); 5/9 for eu-x1. Campaign 3 at 3/5 after 0.35 h, 8 jobs.
- 21:49: trying the 140 size+breadth flow legs ported to bsc with the long-z holding (idea 88), and the 137 flow legs + holding on custody|other|korea (idea 89).
- 21:55: 140 size+breadth flow legs on bsc + long-z holding (idea 88): all venues fails 2026 IR (≈0); us sharpe 2.67 IR 0.14 (x1 max corr 0.63 → probe, idea 90; x2 corr 0.81 with 394); eu ≈ 405/456 (corr 0.75–0.82). With the long-z holding leg, the holding venue sets the book; the flow legs matter less.
- 21:55: 137 flow legs + holding on custody (sharpe 2.48, IR 0.13) is corr 0.79–0.85 with 423; other venues fail sharpe·mrgn; korea fails (sharpe 0.96).
- 21:55: trying solana 140 flow legs + long-z holding from 2024 on all|us|offshore (idea 91).
- 22:01: **candidate 483** — probe of idea 88 set 2 (bsc size+breadth flow legs + long-z holding on us venues, x1): 9/9 sets pass (sharpe 2.1–2.67, IR 0.11–0.14, ~26 coins a side). Campaign 3 at 4/5 after 0.57 h, 13 jobs.
- 22:01: solana 140 flow legs + long-z holding from 2024 (idea 91): IS strong (2.5) but semiOS weak (0.2–0.96), IR ≤ 0.08. The long-z inventory edge is bsc-only.
- 22:03: trying inventory in dollars instead of shares (z then mixes price and inventory): ideas 93 (with 137 flow legs) and 94 (360 recipe).
- 22:08: inventory in dollars instead of shares: worse. 137 flow legs + dollar holding (idea 93) fails sharpe·mrgn (us 7.27, and corr 0.79 with 423); dollar holding mix alone (idea 94): only us is close (sharpe 1.72, IR 0.09, IS 2.29, corr 0.63 with 360) → swept (idea 96). Solana flow + long-z sweep (idea 92): IR ≤ 0.08, semiOS weak — solana is done.
- 22:08: trying coinbase flow + holding from 2024 with the long inventory z (idea 95).
- 22:14: coinbase flow + long-z holding from 2024 (idea 95): IS 3.06 but semiOS 0.76–0.96, 4–5 coins a side, IR ≤ 0.08 — long z does not help coinbase. Dollar-us holding sweep (idea 96) plateaus at IR 0.09 (curve not on the line).
- 22:14: trying bsc.cex.share (share of inventory on us|eu|binance, z 1620, both signs) in place of the inventory z — a migration signal, untested so far (ideas 97 alone, 98 with flow legs).
- 22:20: share-of-inventory migration (bsc.cex.share z 1620): alone weak (best us flipped sharpe 1.91 but 2025 IR 0.02). With 137 flow legs: us/binance sharpe 2.3–2.5 but corr 0.75–0.89 with 423; **eu unflipped** (idea 98 set 3, sharpe 1.91, IR 0.10, max corr 0.67) → probe (idea 99). Rising EU share is bullish, the opposite sign of the inventory level.
- 22:23: **candidate 543** — probe of idea 98 set 3 (137 flow legs + unflipped z(share of inventory on eu venues), ZH 2400, M 75): sharpe 2.10, IR 0.11, IS/semiOS 2.1/2.1, ~16 coins a side, max pnl corr 0.68 (with 456). Only the ZH 2400 row passes (1620 ≈ curve IR 0.094–0.095, 1080 fails): sits on the edge of the tested grid.
- 22:23: **campaign 3 done — target reached (5 distinct) in 0.95 h / 21 jobs**: 423, 456, 461, 483, 543. All are bsc flow legs + a long-window (1080–2400h) exchange-inventory leg from 2024-01-01; they differ by venue group (all / eu / us) and by flow legs (137 hot-breadth vs 140 size+breadth). Pairwise pnl corr 0.30–0.68 — the family is now crowded; the next campaign needs a different family (bsc is the only chain where the long-z inventory works).

## Campaign 4 (started 2026-11-28 22:29)
- Goal: alphas outside the crowded "bsc flow + long-z inventory" family (12 distinct candidates so far). First ideas, all from 2024-01-01: holding breadth with long windows (holders, venues; idea 101), deposit size + exchanges receiving (idea 102), day gross-flow surge vs its month (idea 103).
- 22:38: deposit size + exchanges receiving (idea 102): books of 1 coin a side — these hourly features are mostly empty on bsc; do not use them as cross-sectional legs.
- 22:38: day gross-flow surge vs its 720h mean, unflipped (long activity) + flipped day net share (idea 103 set 2, decay 24): sharpe 1.72, IR 0.09, sharpe·mrgn 6.3, ~40 coins a side — a fast new family; smoothing queued. Holding breadth long-z (idea 101): holders up + venues down is the only sign pair that works (sharpe 1.53, IR 0.08).
- 22:38: combining both (idea 106, af-bsc-flow-holding-4).
- 22:43: holding-breadth sweep (idea 104): sharpe 1.91, IR 0.10 at ZHo 1080|1620 with D 75|168 but curve IR 0.090–0.094; IS 2.1–2.9 / semiOS 1.3–1.9; mrgn 15–28 (cheap to trade). Plateau → 4th leg z(concentration) both signs + hot-wallet holders (idea 109).
- 22:43: surge smoothing (idea 105): longer decay lowers IS; the surge family stays at sharpe·mrgn ≈ 6.3. Surge + breadth (idea 106): worse than either (sharpe ≤ 1.34).
- 22:48: **hot-wallet holders** family (idea 109 set 2): z(number of hot exchange wallets holding, 1080) up + venues down + top share + concentration z, D 168, from 2024: sharpe 2.10, IR 0.11, IS 2.87 / semiOS 1.72, mrgn 26, ~26 coins a side, max pnl corr 0.51 (360) → new family. Concentration must be unflipped (flipped: semiOS 0.57–0.76). Auto robust probe = idea 111; by-group variant = idea 112.
- 22:53: **candidate 618** — robust probe of idea 109 set 2 (hot holders z 720, D 168): sharpe 2.10, IR 0.11, IS 2.67 / semiOS 1.91, mrgn 24, ~24 coins a side; 6 of 9 probe sets pass (best ZHo 1620 / D 168: sharpe 2.29, IR 0.12). First alpha of the holders family.
- 22:53: hot holders counted per exchange group (idea 112): us/eu too thin (2–3 coins); offshore ≈ all but fails 2026 IR. Activity surge + breadth sweep (idea 110): capped at IR 0.09.
- 22:53: when merging two XML graphs, rename clashing node names (the flow legs use `Ho` for hot out-wallets, the breadth legs `Ho` for holders): every `out` must be unique.
- 23:00: 137 flow legs + hot-holders mix (idea 116): x2 sharpe 2.67, IR 0.14 but corr 0.71 with 618; x1 corr 0.69 with 423 and 2026 IR 0.05 — the mix sits between its two parents. Trying weight 1.5 (idea 117) and the 483 size+breadth flow legs instead (idea 119).
- 23:00: holders on cold/custody wallets: 1–3 coins (dead); on "other" wallets: sharpe 1.91, curve IR 0.095, corr 0.49 with 618 → swept (idea 118). Solana port of 618: negative — the holders edge is bsc-only too.
- 23:08: **candidates 644 and 648**. 644 = 137 flow legs + hot-holders mix at weight 1.5 (idea 117 set 0): sharpe 2.67, IR 0.14, semiOS 3.25, mrgn 5.5, corr 0.68/0.64 with 423/618 — the 1.5 weight landed under 0.7 with both parents (2026 IR at D 252 is 0.05: borderline). 648 = holders on "other" wallets, ZHo 720, D 252 (idea 118 set 2): sharpe 2.29, IR 0.12, IS 0.57 / semiOS 3.06, mrgn 39, max corr 0.35 — the most distinct alpha so far, but weak IS and on the grid edge (D 252).
- 23:08: 483 size+breadth flow legs + hot holders (idea 119): sharpe 2.67, IR 0.14 but corr 0.74–0.89 with 618/644. Next: both flow-leg sets with the "other"-wallet holders (ideas 120–121).
- 23:14: flow legs + "other"-wallet holders (ideas 120–121): 137 legs x2 sharpe 2.87, IR 0.15 (IS 0.57 / semiOS 3.63), corr ≤ 0.62; 483 legs x1 sharpe 2.29, IR 0.12 (IS 0.0), corr ≤ 0.57. The "other" holders family is semiOS-heavy: IS (2024) is weak. Probes queued (ideas 122–123).
- 23:14: BitMeta portfolio calls can time out (httpx ReadTimeout) under load; retry the pnl corr check instead of failing the round.
- 23:20: **candidates 662 and 671** from the probes: 662 = 137 flow legs + "other" holders x2 (ZHo 480, M 252): sharpe 2.67, IR 0.14, IS 0.38 / semiOS 3.44; 8/9 probe sets pass (centre ZHo 720 / M 252: sharpe 2.87, IR 0.15). 671 = 483 size+breadth legs + "other" holders x1 (ZHo 480, M 252): sharpe 2.67, IR 0.14, IS 0.57; only 4/9 pass — IS turns negative at ZHo ≥ 720. 662–671 pnl corr ≈ 0.70 (just under the limit).
- 23:20: **campaign 4 done — target reached in 0.84 h / 23 jobs**: 618 (hot holders), 644 (137 flow + hot holders x1.5), 648 ("other" holders), 662 (137 flow + other holders), 671 (483 flow + other holders). The exchange-holders-count family (holders up, venues down) is new and bsc-only; the "other"-wallet versions are semiOS-heavy (IS 0.4–0.6).
