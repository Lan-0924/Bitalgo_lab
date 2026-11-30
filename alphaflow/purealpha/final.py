"""Finished pure alphas: every distinct candidate that passes purealpha.yaml.

reports/pure/final_pure_alphas.md (latest) plus a dated copy final_pure_alphas_c<campaign>_<time>.md.
"""
from __future__ import annotations

import json
import logging
import shutil
import time
from pathlib import Path

from alphaflow import mutate
from alphaflow.config import resolve

log = logging.getLogger("purealpha")


def _label(r) -> str:
    t = (r["title"] or "").strip() or (r["sentence"] or "").strip()
    return (t[:90] + "…") if len(t) > 90 else t


def build(w, campaign_id: int | None = None, stop_reason: str | None = None) -> Path:
    crit = w.cfg["bitmeta"]["criteria"]
    rows = w.store.db.execute(
        "SELECT s.*, i.meta, i.remote_id, i.title, i.sentence, i.start_date, i.sim_interval, i.xml, i.campaign_id "
        "FROM sets s JOIN ideas i ON i.id=s.idea_id WHERE s.candidate=1 AND s.distinct_ok=1 ORDER BY s.id").fetchall()
    books = {r["id"]: (r["meta"], r["remote_id"], r["set_key"]) for r in rows}
    ids = [r["id"] for r in rows]
    corr: dict = {}
    for a in ids:
        for b in ids:
            if a == b:
                corr[(a, b)] = 1.0
            elif (b, a) in corr:
                corr[(a, b)] = corr[(b, a)]
            else:
                try:
                    corr[(a, b)] = w.pnl_corr(books[a], books[b])
                except Exception as e:
                    log.warning("pnl corr %s/%s: %s", a, b, e)
                    corr[(a, b)] = None

    L = [f"# Pure alpha thành phẩm — tổng hợp ({time.strftime('%Y-%m-%d %H:%M')})", ""]
    if campaign_id is not None:
        new = [r["id"] for r in rows if r["campaign_id"] == campaign_id]
        L += [f"Campaign pure #{campaign_id}" + (f" đã dừng: {stop_reason}." if stop_reason else ".")
              + f" Alpha mới trong campaign này: {', '.join(map(str, new)) or 'không có'}.", ""]
    ir = crit["total_ir_min"]
    L += [f"{len(rows)} pure alpha khác biệt, đạt đủ tiêu chí trong `purealpha.yaml`. Đã nộp: "
          f"{sum(1 for r in rows if r['submitted'])}.", "",
          f"Tiêu chí: IS và semiOS sharpe ≥ {crit['is_sharpe_min']} · Total IR ≥ {ir['default']} "
          f"(≥ {ir.get('ethereum')} khi đọc dataset onchain ethereum) · sharpe×mrgn ≥ {crit['sharpe_x_mrgn_min']} · "
          f"corr pool < {crit['pool_corr_max']} · IR năm 2025 và 2026 ≥ 0.06 · ≥ {crit.get('min_nlong')} long và "
          f"{crit.get('min_nshort')} short · các bộ lân cận đạt IR ≥ 80% ngưỡng · universe "
          f"{', '.join(w.cfg['bitmeta'].get('allowed_universes') or [])}. Hai alpha được coi là khác biệt khi corr "
          f"PnL theo ngày (từ 2025) < {w.cfg['campaign']['distinct_corr_max']}.", "",
          "**purealpha không bao giờ nộp.** Nộp trên web BitMeta, đúng meta/idea/set ghi dưới đây. Production chạy "
          "lại pure alpha trong simulator của họ: kiểm tra hiệu suất ở đó sau khi nộp.", "",
          "## Tổng quan", "",
          "| # | set_id | Alpha | Meta · idea · set | Sharpe | IR | IS / semiOS | IR 2025 / 2026 | maxDD | tvr | coin mỗi phía | corr pool | đã nộp |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for n, r in enumerate(rows, 1):
        m = json.loads(r["metrics"]); e = json.loads(r["extra"] or "{}"); t = m["Total"]
        y = {str(x["year"]): x["ir"] for x in (e.get("yearly") or [])}
        cp = f"{r['corr_pool']:.2f}" if r["corr_pool"] is not None else "n/a"
        L.append(f"| {n} | {r['id']} | {_label(r)} | `{r['meta']}` · {r['remote_id'].replace('select', 'idea')} · "
                 f"set {r['set_key']} | {t['sharpe']} | {t['ir']} | {m['IS']['sharpe']} / {m['semiOS']['sharpe']} | "
                 f"{y.get('2025')} / {y.get('2026')} | {t['maxDD']} | {t['tvr']} | {int(t['nlong'])}/{int(t['nshort'])} | "
                 f"{cp} | {'có' if r['submitted'] else 'chưa'} |")
    if ids:
        L += ["", "## Corr PnL theo ngày giữa các alpha (từ 2025-01-01)", "",
              "| set_id | " + " | ".join(str(i) for i in ids) + " |", "|---|" + "---|" * len(ids)]
        for a in ids:
            L.append(f"| **{a}** | " + " | ".join(f"{corr[(a, b)]:.2f}" if corr[(a, b)] is not None else "n/a"
                                                  for b in ids) + " |")
    L.append("")
    for n, r in enumerate(rows, 1):
        m = json.loads(r["metrics"]); e = json.loads(r["extra"] or "{}")
        params = json.loads(r["params"] or "{}")
        bar = f"{int(r['sim_interval'] or 3600000) // 3600000}h"
        L += [f"## {n}. set_id {r['id']} — {_label(r)}", "",
              f"- **Nơi chạy:** BitMeta meta `{r['meta']}` (pure alpha), {r['remote_id'].replace('select', 'idea')} "
              f"({r['remote_id']}), set {r['set_key']}",
              f"- **Ngày bắt đầu:** {r['start_date'] or 'mặc định (2021-01-01)'} · bar {bar}",
              f"- **Tham số của set:** `{json.dumps(params, ensure_ascii=False)}`",
              f"- **Câu mô tả (idea sentence):** {r['sentence']}",
              f"- **Corr pool:** {r['corr_pool']:.2f}" if r["corr_pool"] is not None else "- **Corr pool:** chưa đo", "",
              "| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |", "|---|---|---|---|---|---|---|---|---|"]
        for k in ("IS", "semiOS", "Total"):
            x = m[k]
            L.append(f"| {k} | {x['sharpe']} | {x['ir']} | {x['ret']} | {x['tvr']} | {x['maxDD']} | {x['mrgn']} | "
                     f"{int(x['nlong'])} | {int(x['nshort'])} |")
        yr = [x for x in (e.get("yearly") or []) if str(x["year"])[:2] == "20"]
        if yr:
            L += ["", "| năm | " + " | ".join(str(x["year"]) for x in yr) + " |", "|---|" + "---|" * len(yr),
                  "| sharpe | " + " | ".join(str(x["sharpe"]) for x in yr) + " |",
                  "| ir | " + " | ".join(str(x["ir"]) for x in yr) + " |"]
        L += ["", "XML của đúng set này (`<Nodes>` dán vào ô idea của meta pure alpha):", "", "```xml",
              mutate.materialize(r["xml"], params).strip(), "```", ""]

    out_dir = resolve(w.cfg, w.cfg["reports_dir"])
    out_dir.mkdir(parents=True, exist_ok=True)
    latest = out_dir / "final_pure_alphas.md"
    latest.write_text("\n".join(L), encoding="utf-8")
    tag = f"c{campaign_id}_" if campaign_id is not None else ""
    dated = out_dir / f"final_pure_alphas_{tag}{time.strftime('%Y%m%d-%H%M')}.md"
    shutil.copyfile(latest, dated)
    log.info("final pure alphas: %s (%d alphas), copy %s", latest, len(rows), dated.name)
    return latest
