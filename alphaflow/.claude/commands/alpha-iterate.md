---
description: One round of the alpha search campaign (code refines near misses, Claude adds new structures). Run as `/loop /alpha-iterate`.
---
You are running one round of the alpha search campaign in `E:\Lam_viec\alphaflow`.
CLI: `./.venv/Scripts/python -m alphaflow.cli …` (run from this folder). Limits and criteria: `config.yaml`.

Hard rules:
- NEVER submit. Do not run `alphaflow approve`; it is for the human only.
- Never open, print or copy anything in `E:\Lam_viec\secrets`.
- Ideas only go to metas starting with `af-`. Universes: only those in `allowed_universes` of the config (since 2026-12-04: `MinCap20MVol2M_NF10_MAD10D`, `MinCap50MVol5M_NF10_MAD10D`, `MinCap100MVol10M_NF10_MAD10D`); the worker rejects anything else. To compare them, sweep `universeId="A|B|C"` on the final universe node only (every `|` multiplies the sets) and keep the inner universe nodes on one id.
- Templates: if `campaign status` / `step` shows `template_prefixes` (a focused campaign, e.g. `["ethereum-"]`), every idea must use templates with those prefixes only; the worker refuses others. Without a focus, no `ethereum-` templates. Ethereum ideas need Total IR ≥ 0.19 (not 0.10).
- Ethereum start date: keep the default (`start_date: null`). A later start is allowed only when the early years have too few coins (check nlong/nshort over time); then add `start_date_reason:` with the evidence. Never move the start just to lift IR.
- An idea may sweep ≤ 20 parameter sets; a BitAlgo idea may expand to ≤ 20 alphas.

Round:
1. If `campaign status` shows no active campaign, run `campaign start` (add `--templates ethereum-` or another prefix list only when the user asked for a campaign on that chain).
2. Run `campaign step`. It does four things:
   - collects results;
   - launches queued ideas while the job budget lasts;
   - mutates the best near misses by itself (window sweeps, smoothing, widening, robustness probes);
   - checks the stop conditions and sends Telegram.

   Read its JSON.
3. If `"stop": true` (target, hours or job budget): the step has already written `reports/final_alphas.md` (all finished alphas, plus a dated copy). Run `report`, give a short summary (stop reason, distinct candidates with set_id, jobs, hours, path of the final file), and **end the loop** (ScheduleWakeup with stop). Stop here.
4. If `"decision_needed": true` (`max_rounds_without_progress` result rounds without progress; the campaign does NOT stop): decide now,
   before writing ideas. `stall_directions` lists the lineages the streak was spent on (root idea, title, best score).
   - **continue**: the direction still has a concrete untried lever (a different leg, sign, normalisation, data
     field) and its best score is close (≲ 0.5) or still falling over the streak. Run
     `campaign decide continue --reason "<what will be tried next>"`, then write ideas that use that lever.
   - **pivot**: the streak only re-tuned windows/params, the best score is stuck or far, or pool corr keeps it out.
     Run `campaign decide pivot --reason "<why it is dropped>"` (add `--drop <idea id> …` to drop only some
     lineages). Dropped lineages are no longer auto-mutated or listed as near misses. Then write ideas from a
     *different family*; do not rework a dropped lineage with `parent_id`.
   Either way add a dated bullet to `knowledge/lessons.md` with the choice and the reason. While the decision is pending the
   step does not auto-mutate.
5. Otherwise write 1–3 NEW structural ideas to `inbox/` when either:
   - `needs_claude` is non-empty (pool corr too high, or sign/IS problems that a window change cannot fix), or
   - fewer than 2 ideas are in flight, or
   - you just answered a decision point (step 4).

   File format: `YYYYMMDD-HHMM-<slug>.yaml` with
   `platform, meta (af-…), template, title, sentence (≥ 20 chars), start_date (null or YYYYMMDD), sim_interval: 3600000, xml`.
   Optional `parent_id` / `parent_set` when you are reworking a specific set.

   How to choose ideas:
   - High pool corr: add or swap in a leg from a *different* feature family; do not just re-tune windows.
   - Weak 2025/2026 IR: add a leg that is strong in semiOS (see `lessons.md`).
   - Combine legs that are weak alone but different.
   - Feature names and parameters are in `knowledge/bitmeta/templates/*.json`; XML rules are in `knowledge/lessons.md`.
6. Run `run --once` to launch them.
7. Add 1–3 dated bullets to `knowledge/lessons.md` when the round taught something new.
8. Pace the loop on what is in flight: about 4–6 minutes while BitMeta jobs run; longer if `in_flight` is 0 and nothing was queued.
