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
