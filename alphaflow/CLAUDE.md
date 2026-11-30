# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is
`alphaflow` automates alpha research on two external platforms. Each run goes **idea → simulate → filter → human review queue**:
- **BitMeta**: https://ocmeta.bitalgolabs.com. Onchain metas and templates; ideas are `<Combo><Mnp>…` XML.
- **BitAlgo Framework**: https://103.154.62.157:8600. Pure-alpha `<Alpha moduleId="alphaMatrixSimple">` XML.

Both are driven through their HTTP APIs, not the browser. The endpoints and payloads were reverse-engineered from each site's own JS and are documented in `knowledge/api_notes.md`.

## Commands
Run everything from this folder with the venv interpreter (Python 3.12):
```
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m pytest -q tests                                  # all tests
.venv\Scripts\python -m pytest -q tests/test_criteria.py::test_passing_set   # one test
.venv\Scripts\python -m alphaflow.cli run --once [--no-bitalgo]          # one pipeline pass
.venv\Scripts\python -m alphaflow.cli run                                # loop until nothing queued/running
.venv\Scripts\python -m alphaflow.cli status [--json] | report | templates | sync-docs | requeue <idea_id>
```
`/alpha-iterate` (in `.claude/commands/`) is one campaign round, meant to run under `/loop /alpha-iterate`.
Campaign CLI: `campaign start [--templates ethereum-] | step [--no-bitalgo] | status | stop | decide continue|pivot --reason "…" [--drop ID …]`, `final`, `notify-test`, `import <meta> <ideaN>`.
`--templates` focuses a campaign on template prefixes: only those ideas are accepted, only their near misses are auto-mutated, and the prefixes are exempt from `excluded_template_prefixes` for that campaign.

## Hard rules
- **Never submit.** `alphaflow approve <set_id>` (`cli.approve`) is the only code path that calls a submit endpoint. It is for the human. Do not run it, and do not add any other path to `BitMetaClient.submit` or `BitAlgoClient.submit_idea`.
- Credentials are read at run time from `E:\Lam_viec\secrets\{ocmetaweb,bitalgo}` via `config.load_credentials`. Do not open, print, copy or log them.
- The worker writes only to BitMeta metas starting with `meta_prefix` (`af-`). Leave the user's other metas alone.
- BitAlgo uses a self-signed certificate issued for an IP. It is pinned through `certs/bitalgo.pem`, with its sha256 in `config.yaml` (`clients/bitalgo.pinned_context`). Do not switch to `verify=False`.

## Architecture
- `config.yaml` holds every threshold and limit: acceptance criteria per platform, `max_jobs` (the account limit is 5 BitMeta jobs, the worker uses 4), and `max_sets_per_job`. The user will tighten the criteria later, so keep rules config-driven.
- `worker.Worker.run_once` is the whole pipeline:
  1. **Ingest** `inbox/*.yaml`. Each file is one idea (`platform`, `meta`, `template`, `sentence`, `start_date`, `sim_interval`, `xml`). It is validated, deduped by a whitespace-normalised XML hash, then moved to `inbox/processed|rejected`.
  2. **Collect BitMeta** runs, then **launch** queued ideas. Launching does three things:
     - creates the meta from its template at the newest version if it is missing;
     - `save_idea`, then finds the new `selectN` by diffing the selects list (the save response is not relied on);
     - `run`.
  3. **Run BitAlgo** ideas. This step blocks: it calls `POST /simulate`, then follows the WebSocket until `done`/`error`. Messages may be gzip+base64. The first message of each status is sampled to `data/bitalgo_ws_sample.jsonl`.
- **BitMeta idea status machine:** `queued → running → corr_wait → done | failed`. Corr is only requested for sets that already pass the performance checks. Pool corr is the max of `corr/saved` `sets[i].top[].corr`.
- **Evaluation** happens in two stages in `criteria.py`. `bitmeta_perf_reasons` runs before corr; `bitmeta_final_reasons` adds corr, sentence and start date. A set with zero reasons becomes `candidate=1`.
- **IR rounding:** the API rounds IR to 2 decimals. When IR sits exactly on the threshold, `clients/bitmeta.ir_from_curve` estimates it from the portfolio pnl curve as a tie-breaker.
- **Store** (`store.py`, SQLite in `data/`) has two tables. `ideas` holds one row per submitted XML. `sets` holds one row per parameter set: the BitMeta set index, or the BitAlgo alpha id.
- **Output:** `report.py` writes `reports/candidates.md` and `reports/status.json`.

### Search loop (campaign)
- `campaign.step` is one round:
  1. `run_once`. Launching is blocked once `campaign.max_jobs` ideas have launched.
  2. `_auto_mutate` picks the lowest-`score` near misses from the whole history and writes children to `inbox/`.
  3. Progress is updated, Telegram is sent for new candidates, then the stop rules are checked: target distinct candidates, max hours, job budget.
  3b. N result-producing rounds without progress (`max_rounds_without_progress`) do **not** stop the campaign (`on_no_progress: decide`; `stop` restores the old rule). The step sets `decision_needed` and lists `stall_directions` (lineages of the ideas finished during the streak, tracked in the campaign config as `streak_ideas`). Claude answers with `campaign decide continue` (keep developing; counter restarts) or `campaign decide pivot` (lineage roots go to `abandoned_roots`, which `_near_misses`/`_auto_mutate` skip). Auto-mutation pauses while a decision is pending. Decisions are kept in the campaign config (`decisions`) and shown by `campaign status`. purealpha uses the same helpers (`af.track_stall`, `af.no_progress_rule`, `af.decide`).
  4. It returns JSON. `needs_claude` lists near misses that a window change cannot fix, e.g. pool corr.
- **Near-miss score** (`scoring.gaps`): a sum of normalised shortfalls against each criterion. 0 means everything measured passes. When the rounded IR sits exactly on the threshold, the curve IR estimate is used instead.
- **Mutations** (`mutate.py`):
  1. `materialize` writes a set's chosen values (`{"<out>.<attr>": v}`) into the XML.
  2. `apply` adds a ≤ 20-set sweep. The strategy comes from the dominant gap: `sweep` for IR, yearly IR or IS/semiOS; `smooth` for sharpe×mrgn; `widen` for a sparse book; `robust_probe` when robustness is untested.
  3. Children keep lineage in `ideas.parent_id / parent_set / mutation`.
  4. A parent in a non-`af-` meta gets its child in `af-<meta>`.
- **Robustness** (`criteria.neighbors` / `robustness_reasons`): every set one numeric step away in one parameter must reach `neighbor_ir_frac` × the IR threshold. With no numeric neighbour the set is "not tested" and gets a probe.
- **Distinct alphas** (`Worker._distinct`): a candidate counts toward the target only if BitMeta's corr "mine" list shows no earlier distinct candidate at ≥ `distinct_corr_max`.
- **Finished-alphas file** (`final.py`): when a campaign stops (and on `campaign stop` / `alphaflow final`) it writes `reports/final_alphas.md` + a dated copy `final_alphas_c<id>_<time>.md`: every candidate with `distinct_ok=1`, overview table, pairwise pnl corr, per-alpha metrics and the XML materialised to the passing set.
- `notify.py` sends Telegram using `secrets/telegram` (`bot_token`, `chat_id`). Without it, messages are skipped.

## Platform facts that matter when writing idea XML
More detail is in `knowledge/lessons.md`. Append to it after research rounds.
- `|` in any attribute creates parameter sets, and they combine as a cartesian product across attributes. That includes `type="a|b"`, `in="x,y|x,z"` and template params.
- `add` reads only its first two inputs.
- XML comments must not contain `--`; ingest rejects them.
- End the graph with `universe` → `csznormalize` named `alpha`. Ending with `csrank` gives a long-only book.
- Template metas refuse `get/select/collapse/level/weight/save_data` nodes.
- BitMeta submit checks: IS and semiOS sharpe ≥ 0; Total IR ≥ 0.10 (0.19 when reading ethereum); sign·|sharpe·mrgn| ≥ 8; pool corr < 0.5; idea sentence ≥ 20 chars; newest template version.
- The user adds a further rule for "submittable": **IR of year 2025 and of year 2026 must each be ≥ 0.06**. This is `criteria.yearly_min` in config.yaml and is checked by `criteria.yearly_reasons` on the yearly rows of `…/portfolio?set=N`. A missing year counts as a failure.
- `knowledge/bitmeta/` (refreshed by `sync-docs`) holds the platform document, every template's features and params, and the datasets.

## Known state
On 2026-11-28 BitAlgo's `/simulate` returned HTTP 500 even from its own UI. The BitAlgo result parsing (`summary_row`, `stream`) is written from the page JS and has not yet been verified against a real run. Idea #1 is waiting for `requeue`.
