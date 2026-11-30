# alphaflow

Automated loop: **idea (Claude) → simulate (BitMeta / BitAlgo API) → filter (config.yaml) → review queue**.
Nothing is ever submitted automatically. `alphaflow approve <set_id>` is the only submit path, and it asks for confirmation.

## Setup (done once)
```
cd E:\Lam_viec\alphaflow
py -3.12 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m alphaflow.cli sync-docs      # templates, docs, datasets -> knowledge/
```
Credentials are read at run time from `E:\Lam_viec\secrets\ocmetaweb` and `E:\Lam_viec\secrets\bitalgo`.
They are never copied, logged or stored. BitAlgo's self-signed certificate is pinned in `certs/bitalgo.pem` (sha256 in config.yaml).

## Search campaign (recommended)
Start Claude Code in this folder and run `/loop /alpha-iterate`. Each round runs `alphaflow campaign step`, which:
- collects results and launches queued ideas;
- refines the best near misses by itself (window sweeps, smoothing, widening, robustness probes);
- checks the stop rules and sends Telegram.

Claude adds new structural ideas when a near miss needs a different signal (e.g. correlation too high).
The loop stops at the first limit in `config.yaml` → `campaign`: 5 distinct alphas, 6 h, or the job budget. After 5 rounds without progress it does not stop: Claude decides to keep developing the current direction (`campaign decide continue`) or to drop it and try another (`campaign decide pivot`); the choice and reason are sent to Telegram and kept in `campaign status`.

**When a campaign stops**, `reports/final_alphas.md` is written automatically: every finished (distinct, passing) alpha with metrics, pairwise correlation and ready-to-run XML. A dated copy is kept too. Run `alphaflow final` to rebuild it at any time.

**Telegram:**
1. Create a bot with @BotFather and send it one message.
2. Get your chat id from `https://api.telegram.org/bot<TOKEN>/getUpdates`.
3. Save `{"bot_token": "...", "chat_id": "..."}` as `E:\Lam_viec\secrets\telegram`.
4. Test with `alphaflow notify-test`.

## Daily use
- **Automatic research:** start Claude Code in this folder and run `/loop /alpha-iterate`.
  Each round:
  1. reads results and `knowledge/lessons.md`;
  2. writes new ideas to `inbox/`;
  3. runs `alphaflow run --once`;
  4. appends what it learned.
- **Manual idea:** drop a YAML file in `inbox/` (format in `.claude/commands/alpha-iterate.md`), then run
  `.venv\Scripts\python -m alphaflow.cli run`. This repeats until nothing is queued or running.
- **Review:** `alphaflow status`, then `alphaflow report`, then read `reports/candidates.md`.
- **Submit (human only):** `alphaflow approve <set_id>`. It re-checks corr and asks you to type SUBMIT.

## Criteria
All thresholds live in `config.yaml`:
- `bitmeta.criteria`: the platform's submit checks, plus stricter extras (min nlong/nshort, IR margin, fixed start date, optional maxDD cap);
- `bitalgo.criteria` and `bitalgo.server_filters`.

Edit them when the final acceptance rules are decided.

## Safety rails in code
- Ideas may only write to BitMeta metas starting with `af-`. A new meta is created from the named template at its newest version.
- At most `bitmeta.max_jobs` jobs run at a time, leaving one slot of the 5-job account limit free. An idea with more than `max_sets_per_job` parameter sets is refused.
- An XML comment containing `--` is rejected at ingest.
- An identical XML (whitespace-normalised hash) is never run twice in the same meta.

## Layout
`alphaflow/clients/` hold the API clients. `worker.py` is the pipeline, `criteria.py` the rules, `store.py` the SQLite store (`data/`), and `report.py` writes `reports/`.
`knowledge/` holds the platform docs, API notes and `lessons.md`. Tests are in `tests/` (`.venv\Scripts\python -m pytest -q tests`).
