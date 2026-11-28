# API notes (read from the sites' own JS, 2026-11-28)

## BitMeta — https://ocmeta.bitalgolabs.com (cookie session, 24 h)
| action | call |
|---|---|
| login | `POST /api/auth/login {username, password}` |
| me | `GET /api/auth/me` |
| jobs (all metas) | `GET /api/jobs` → `[{idea, job, state, phase, lastRun{outcome,reason}}]` |
| templates | `GET /api/templates` → `[{id, name, version, versions, changelog}]`; one: `GET /api/templates/{id}?version=` |
| docs / datasets | `GET /api/document`, `GET /api/datasets?idea={meta}` |
| metas | `GET /api/ideas`; create from template `POST /api/ideas {name, copyFrom: templateId, version}`; delete `DELETE /api/ideas/{meta}` (never used) |
| ideas of a meta | `GET /api/ideas/{meta}/selects` → `[{id: "selectN", name, idea (sentence), combo (xml), sets{count, choices, values}, stale, startDate "YYYYMMDD", endDate, simIntervalTime ms, corr{pool, mine}}]` |
| save idea | `POST /api/ideas/{meta}/selects {block: xml, replaces: selectId or null, idea: sentence, startDate, simIntervalTime}` |
| edit sentence | `PUT /api/ideas/{meta}/selects/{id}/idea {idea}` |
| run / stop | `POST …/selects/{id}/run {}` / `DELETE …/selects/{id}/run` |
| results | `GET …/selects/{id}/sets` → `{running, lastRun, psimError, sets:[{index, values, state, rows:{Total, IS, semiOS:{sharpe, ir, ret, tvr, maxDD, mrgn, len, nlong, nshort, pnl}}, submitted}]}` |
| yearly + pnl curve | `GET …/selects/{id}/portfolio?set=N` → `{rows:[per year…], curve:[[ms, cumPnl]…]}` |
| corr | `POST …/selects/{id}/corr {sets:[idx…]}`; read `GET …/corr/saved` → `{sets:{"0":{top:[{alpha, corr}], mine:[…], stale}}}` (pool corr = max of top) |
| submit (irreversible) | `POST …/selects/{id}/submit?set=N {}` |
| log | `GET /api/ideas/{meta}/log?job=selectN` |

## BitAlgo Framework — https://103.154.62.157:8600 (Bearer token; self-signed cert pinned in certs/)
| action | call |
|---|---|
| login | `POST /api/login {username, password}` → `{access_token}` |
| simulate | `POST /simulate {config_xml, select_top, max_corr, min_sharpe, min_mrgn, min_sharpe_margin}` → `{job_id}` (optional `use_custom_code, custom_code`: not used) |
| results | `wss /ws/{job_id}?token=…&select_top=…&max_corr=…&min_sharpe=…&min_mrgn=…&min_sharpe_margin=…`; messages may be `{compressed:true, data: b64(gzip(json))}`; `status`: running (progress, alphas) · top_alphas (id, alpha with pnl_summary_total[13]) · done · error |
| pnl_summary_total | `[booksize, pnl, ret, sharpe, ir, tvr, maxDD, win/lose, mrgn, long, short, nlong, nshort]` |
| other | `GET /api/me`, `/api/saved-ideas`, `/api/user-matrix`, `/api/data-detail/{name}`, `/api/alpha-analysis/{id}` |
| submit (irreversible) | `POST /api/submit-idea {alpha_id, config_path}` |

Server rejects custom code containing subprocess, eval, os.system, file deletion or network access.

### BitAlgo limits and failures observed (2026-11-28)
- A job may expand to at most **20 alphas** (cartesian product of all `|` lists). More → HTTP 400
  "Job exceeds maximum limit of 20 alphas (requested N)". The page's default sample expands to 32.
- `/api/me` → `{group: researcher, max_alpha_per_simulation_job: null, max_parallel_jobs: 50}`.
- From 12:03 to at least 14:22 on 2026-11-28, every *valid* `/simulate` for user dungna returned HTTP 500,
  both from the web UI and the API, and with or without alpha logs. That included a saved idea that ran before.
  Other users ran ~2.6k simulations that day, so the fault is account-specific on the server (job creation).
