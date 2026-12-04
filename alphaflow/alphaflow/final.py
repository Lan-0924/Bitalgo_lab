"""Consolidated file of the finished alphas: every distinct candidate that passes the current criteria.

Written automatically when a campaign stops (campaign.step) and on demand with `alphaflow final`.
Output: reports/final_alphas.md (latest) plus a dated copy reports/final_alphas_c<campaign>_<YYYYmmdd-HHMM>.md.
"""
from __future__ import annotations

import json
import logging
import shutil
import time
from pathlib import Path

from . import mutate
from .config import resolve

log = logging.getLogger("alphaflow")


def _label(r) -> str:
    t = (r["title"] or "").strip()
    if not t or t.startswith("imported "):
        t = (r["sentence"] or "").strip()
    return (t[:90] + "…") if len(t) > 90 else t


def build(w, campaign_id: int | None = None, stop_reason: str | None = None) -> Path:
    rows = w.store.db.execute(
        "SELECT s.*, i.meta, i.remote_id, i.template, i.title, i.sentence, i.start_date, i.xml, i.campaign_id "
        "FROM sets s JOIN ideas i ON i.id=s.idea_id WHERE s.candidate=1 AND s.distinct_ok=1 AND i.platform='bitmeta' "
        "ORDER BY s.id").fetchall()
    try:
        tpl_ver = {t["id"]: t["version"] for t in w.bm.templates()}
    except Exception as e:
        log.warning("templates: %s", e)
        tpl_ver = {}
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

    head = f"# Alpha thành phẩm — tổng hợp ({time.strftime('%Y-%m-%d %H:%M')})"
    L = [head, ""]
    if campaign_id is not None:
        new = [r["id"] for r in rows if r["campaign_id"] == campaign_id]
        L.append(f"Campaign #{campaign_id}" + (f" đã dừng: {stop_reason}." if stop_reason else ".") +
                 f" Alpha mới trong campaign này: {', '.join(map(str, new)) or 'không có'}.")
        L.append("")
    L += [f"{len(rows)} alpha khác biệt, đạt đủ tiêu chí hiện hành trong `config.yaml` (BitMeta). "
          f"Đã nộp: {sum(1 for r in rows if r['submitted'])}.", "",
          "Tiêu chí: IS và semiOS sharpe ≥ 0 · Total IR ≥ 0.10 (IR làm tròn đúng 0.10 thì kiểm tra lại bằng đường cong PnL) · "
          "sharpe×mrgn ≥ 8 · corr pool < 0.5 · IR năm 2025 và 2026 ≥ 0.06 · ≥ 3 long và 3 short · "
          f"các bộ lân cận đạt IR ≥ 80% ngưỡng (độ bền) · universe {', '.join(w.cfg['bitmeta'].get('allowed_universes') or [])} · template bản mới nhất. "
          "Hai alpha được coi là khác biệt khi corr PnL theo ngày (từ 2025) < 0.7.", "",
          "## Tổng quan", "",
          "| # | set_id | Alpha | Meta · idea · set | Sharpe | IR | IS / semiOS | IR 2025 / 2026 | maxDD | tvr | coin mỗi phía | corr pool | đã nộp |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for n, r in enumerate(rows, 1):
        m = json.loads(r["metrics"]); e = json.loads(r["extra"] or "{}"); t = m["Total"]
        y = {str(x["year"]): x["ir"] for x in (e.get("yearly") or [])}
        L.append(f"| {n} | {r['id']} | {_label(r)} | `{r['meta']}` · {r['remote_id'].replace('select', 'idea')} · set {r['set_key']} | "
                 f"{t['sharpe']} | {t['ir']} | {m['IS']['sharpe']} / {m['semiOS']['sharpe']} | {y.get('2025')} / {y.get('2026')} | "
                 f"{t['maxDD']} | {t['tvr']} | {int(t['nlong'])}/{int(t['nshort'])} | "
                 f"{(r['corr_pool'] if r['corr_pool'] is not None else float('nan')):.2f} | {'có' if r['submitted'] else 'chưa'} |")
    if ids:
        L += ["", "## Corr PnL theo ngày giữa các alpha (từ 2025-01-01)", "",
              "| set_id | " + " | ".join(str(i) for i in ids) + " |", "|---|" + "---|" * len(ids)]
        for a in ids:
            L.append(f"| **{a}** | " + " | ".join(f"{corr[(a, b)]:.2f}" if corr[(a, b)] is not None else "n/a"
                                                  for b in ids) + " |")
    L += ["", "## Lưu ý trước khi nộp", "",
          "- Book trên BitMeta tự xoá sau 7 ngày kể từ lần chạy: nếu nộp muộn, bấm **Re-run** idea trên web trước, rồi kiểm tra lại corr.",
          "- Alpha có ngày bắt đầu tuỳ chỉnh (ví dụ 2024-01-01) có IS ngắn hơn mặc định.",
          "- Nộp: `alphaflow approve <set_id>` (kiểm tra lại corr và bắt gõ SUBMIT) hoặc bấm Submit trên web ở đúng idea/set ghi dưới đây.", ""]
    for n, r in enumerate(rows, 1):
        m = json.loads(r["metrics"]); e = json.loads(r["extra"] or "{}")
        params = json.loads(r["params"] or "{}")
        tpls = [x for x in (r["template"] or "").split(",") if x]
        L += [f"## {n}. set_id {r['id']} — {_label(r)}", "",
              f"- **Nơi chạy:** BitMeta meta `{r['meta']}`, {r['remote_id'].replace('select', 'idea')} ({r['remote_id']}), set {r['set_key']}",
              "- **Template:** " + (", ".join(f"`{x}` v{tpl_ver.get(x, '?')}" for x in tpls) or "?"),
              f"- **Ngày bắt đầu:** {r['start_date'] or 'mặc định của template'} · bar 1h",
              f"- **Tham số của set:** `{json.dumps(params, ensure_ascii=False)}`",
              f"- **Câu mô tả (idea sentence):** {r['sentence']}",
              f"- **Corr pool:** {r['corr_pool']:.2f}" if r["corr_pool"] is not None else "- **Corr pool:** chưa đo",
              f"- **Đã nộp:** {'có' if r['submitted'] else 'chưa'}"
              + (f" · IR ước lượng từ đường cong PnL: {e['ir_est']:.3f}" if e.get("ir_est") else ""), "",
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
        L += ["", "XML của đúng set này (tham số đã cố định, chạy ra một set):", "", "```xml",
              mutate.materialize(r["xml"], params).strip(), "```", ""]

    out_dir = resolve(w.cfg, w.cfg["reports_dir"])
    out_dir.mkdir(parents=True, exist_ok=True)
    latest = out_dir / "final_alphas.md"
    latest.write_text("\n".join(L), encoding="utf-8")
    tag = f"c{campaign_id}_" if campaign_id is not None else ""
    dated = out_dir / f"final_alphas_{tag}{time.strftime('%Y%m%d-%H%M')}.md"
    shutil.copyfile(latest, dated)
    log.info("final alphas: %s (%d alphas), copy %s", latest, len(rows), dated.name)
    return latest
