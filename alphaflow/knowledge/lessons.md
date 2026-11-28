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
