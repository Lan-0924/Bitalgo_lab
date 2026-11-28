---
description: One round of the alpha research loop (generate ideas → alphaflow run → learn). Use with /loop.
---
You are running one round of the automated alpha research loop in `E:\Lam_viec\alphaflow`.
Python: `./.venv/Scripts/python -m alphaflow.cli …` (run from this folder).

Hard rules:
- NEVER submit anything. `alphaflow approve` is for the human only; do not run it.
- Only write to metas whose name starts with `af-` (the worker enforces it).
- Never open, print or copy the files in `E:\Lam_viec\secrets`.
- Keep at most `bitmeta.max_jobs` jobs in flight (the worker enforces it); ≤ 20 parameter sets per idea.

Round:
1. `./.venv/Scripts/python -m alphaflow.cli run --once` then `./.venv/Scripts/python -m alphaflow.cli status --json`.
   Read the finished ideas: best set per idea, its failure reasons, corr.
2. Read `knowledge/lessons.md` (and `knowledge/api_notes.md`, `knowledge/bitmeta/templates/*.json` for feature names/params when needed).
3. If fewer than 2 ideas are queued or running, write 2–4 NEW idea files to `inbox/` (YAML, one idea each, file name `YYYYMMDD-HHMM-<slug>.yaml`):
   ```yaml
   platform: bitmeta              # or bitalgo
   meta: af-<chain>-<template>-1  # bitmeta only; must start with af-
   template: <template id from knowledge/bitmeta/templates.json>   # used to create the meta if missing
   title: short label
   sentence: one sentence of at least 20 characters saying what the alpha bets on
   start_date: null               # keep the default unless config allows otherwise
   sim_interval: 3600000
   xml: |
     <Combo> … </Combo>           # bitmeta template idea; for bitalgo a full <Alpha …> config
   ```
   Choose ideas from the evidence: refine what came close (IR just under the line, corr just above 0.5),
   combine legs that are individually weak but different, and drop directions that failed twice.
   Use `|` to sweep 2–3 values of one or two parameters, not more.
4. `./.venv/Scripts/python -m alphaflow.cli run --once` again to launch them.
5. Append to `knowledge/lessons.md` 1–5 bullets of what this round taught (dated). Keep it short and factual.
6. `./.venv/Scripts/python -m alphaflow.cli report` and, if there are new candidates in `reports/candidates.md`,
   say so in one line with their set_id. Stop there.
