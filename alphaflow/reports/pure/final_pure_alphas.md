# Pure alpha thành phẩm — tổng hợp (2026-12-01 00:11)

Campaign pure #5 đã dừng: target reached: 5 distinct submittable pure alphas. Alpha mới trong campaign này: 1589, 1720, 1812, 1905, 1946.

25 pure alpha khác biệt, đạt đủ tiêu chí trong `purealpha.yaml`. Đã nộp: 0.

Tiêu chí: IS và semiOS sharpe ≥ 0.0 · Total IR ≥ 0.1 (≥ 0.19 khi đọc dataset onchain ethereum) · sharpe×mrgn ≥ 8.0 · corr pool < 0.66 · IR năm 2025 và 2026 ≥ 0.06 · ≥ 3 long và 3 short · các bộ lân cận đạt IR ≥ 80% ngưỡng · universe MinCap20MVol2M_NF10. Hai alpha được coi là khác biệt khi corr PnL theo ngày (từ 2025) < 0.65.

**purealpha không bao giờ nộp.** Nộp trên web BitMeta, đúng meta/idea/set ghi dưới đây. Production chạy lại pure alpha trong simulator của họ: kiểm tra hiệu suất ở đó sau khi nộp.

## Tổng quan

| # | set_id | Alpha | Meta · idea · set | Sharpe | IR | IS / semiOS | IR 2025 / 2026 | maxDD | tvr | coin mỗi phía | corr pool | đã nộp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 317 | 4h bar - sets 303 and 307 (OKX spot gap + liquidation reversal) + KuCoin spot gap (2025 IR… | `af-pure-delta-2` · idea6 · set 0 | 2.1 | 0.11 | 2.29 / 1.34 | 0.07 / 0.09 | 31.62 | 188.79 | 77/77 | 0.46 | chưa |
| 2 | 374 | 1h bar - sets 356 and 357 (pass all but 2025 IR 0.04) with the liquidation leg x1|x2 over … | `af-pure-liq-3` · idea6 · set 3 | 2.1 | 0.11 | 2.48 / 1.34 | 0.06 / 0.08 | 22.13 | 271.8 | 79/77 | 0.54 | chưa |
| 3 | 390 | 1h bar - Crypto.com spot gap z 1 week + liquidation reversal x1|x2 (12 h), csznormalize + … | `af-pure-cdc-1` · idea3 · set 5 | 1.91 | 0.1 | 1.72 / 2.67 | 0.15 / 0.13 | 30.19 | 303.15 | 77/69 | 0.24 | chưa |
| 4 | 391 | 1h bar - set 390 recipe on KuCoin (spot over Binance perp z 1 week) + liquidation x1|x2 (1… | `af-pure-cdc-1` · idea4 · set 0 | 2.48 | 0.13 | 2.67 / 2.67 | 0.16 / 0.07 | 27.93 | 416.97 | 84/72 | 0.46 | chưa |
| 5 | 405 | 1h bar - OKX spot over Binance perp (set 232 leg, z 1 week) x1|x2 + liquidation x1 (12 h),… | `af-pure-cdc-2` · idea3 · set 0 | 2.87 | 0.15 | 3.25 / 2.1 | 0.14 / 0.06 | 23.43 | 387.49 | 87/71 | 0.53 | chưa |
| 6 | 411 | 1h bar - XT Binance-side gap (set 400, IR 0.12, s×m 6.05) x1|x2 + liquidation x1, longer d… | `af-pure-cdc-2` · idea4 · set 2 | 2.29 | 0.12 | 2.1 / 3.25 | 0.16 / 0.19 | 29.22 | 261.44 | 87/72 | 0.41 | chưa |
| 7 | 489 | 1h bar - perp basis level against its own week (z 168 of the 6 h mean) both signs + liquid… | `af-pure-gap-3` · idea3 · set 0 | 2.48 | 0.13 | 2.87 / 1.34 | 0.06 / 0.11 | 22.67 | 249.36 | 77/80 | 0.54 | chưa |
| 8 | 601 | robust_probe of idea 118 set 1 | `af-pure-usd-1` · idea5 · set 0 | 2.1 | 0.11 | 2.1 / 2.1 | 0.06 / 0.21 | 15.86 | 239.32 | 80/80 | 0.24 | chưa |
| 9 | 667 | 1h bar - Coinbase USD premium x2 + liquidation x1 + a 2026 leg (601 funding differential o… | `af-pure-usd-2` · idea7 · set 0 | 2.48 | 0.13 | 2.48 / 2.87 | 0.16 / 0.12 | 10.63 | 221.53 | 85/78 | 0.39 | chưa |
| 10 | 709 | 1h bar - KuCoin gap change (mrgn 10, IR 0.09) x2 + funding differential (601 leg) + liquid… | `af-pure-usd-4` · idea2 · set 1 | 1.91 | 0.1 | 1.91 / 1.91 | 0.07 / 0.19 | 15.15 | 124.98 | 84/85 | 0.28 | chưa |
| 11 | 953 | 1h bar - Gate.io perp premium flipped (IR 0.08, balanced years) x1|x2 + Coinbase USD premi… | `af-pure-gate-2` · idea2 · set 0 | 2.1 | 0.11 | 2.29 / 1.91 | 0.1 / 0.09 | 17.94 | 211.1 | 84/79 | 0.23 | chưa |
| 12 | 985 | 1h bar - Phemex or Bitfinex premium (12 h) + Gate.io premium flipped + liq x1 (IR 0.10-0.1… | `af-pure-gate-2` · idea5 · set 2 | 1.91 | 0.1 | 2.1 / 1.91 | 0.06 / 0.21 | 9.39 | 199.73 | 80/78 | 0.25 | chưa |
| 13 | 1004 | 1h bar - Gate.io premium flipped + LBank, WhiteBIT or XT Binance-side gap flipped + Hyperl… | `af-pure-gate-3` · idea6 · set 3 | 1.91 | 0.1 | 1.91 / 2.1 | 0.06 / 0.23 | 12.25 | 200.21 | 81/77 | 0.25 | chưa |
| 14 | 1009 | 1h bar - no Gate leg - Binance spot premium (set 784, 2025 IR 0.00) or Coinbase USD premiu… | `af-pure-hl-1` · idea2 · set 2 | 2.1 | 0.11 | 2.1 / 2.1 | 0.07 / 0.21 | 18.96 | 196.17 | 80/79 | 0.48 | chưa |
| 15 | 1045 | 1h bar - 2 x Coinbase USD premium + liq x1 + Gate.io funding differential (2026 0.03) and-… | `af-pure-cb-3` · idea4 · set 4 | 2.1 | 0.11 | 1.91 / 3.25 | 0.16 / 0.17 | 25.65 | 145.37 | 77/77 | 0.36 | chưa |
| 16 | 1294 | 1h bar - set 1230 recipe plus a fourth leg (liquidation x2, title tone 3 days, body x2), d… | `af-pure-news-8` · idea8 · set 2 | 2.1 | 0.11 | 1.91 / 2.87 | 0.18 / 0.08 | 17.21 | 203.12 | 69/92 | 0.52 | chưa |
| 17 | 1390 | 1h bar - set 1353 (Gate premium + liq + title and body tone + basis) with one leg doubled … | `af-pure-news-11` · idea5 · set 3 | 1.91 | 0.1 | 1.91 / 2.1 | 0.11 / 0.11 | 15.04 | 176.86 | 69/87 | 0.57 | chưa |
| 18 | 1440 | 1h bar - set 1420 (basis level z flipped + whale flipped + title and body tone, no liquida… | `af-pure-news-13` · idea4 · set 0 | 2.1 | 0.11 | 1.91 / 3.25 | 0.18 / 0.15 | 32.83 | 161.47 | 73/82 | 0.51 | chưa |
| 19 | 1511 | 4h bar - OKX + KuCoin spot gap z42 + Hyperliquid gap flipped + one news leg (title 2 d, bo… | `af-pure-news-7` · idea13 · set 0 | 2.48 | 0.13 | 2.48 / 2.67 | 0.16 / 0.08 | 20.46 | 232.18 | 73/85 | 0.33 | chưa |
| 20 | 1546 | 4h bar - two venue legs (XT gap flipped, Crypto.com gap, Coinbase premium, Gate premium fl… | `af-pure-news-18` · idea2 · set 5 | 1.91 | 0.1 | 1.72 / 3.06 | 0.18 / 0.11 | 29.82 | 148.1 | 70/87 | 0.38 | chưa |
| 21 | 1589 | 4h bar - OKX or Gate.io minus Binance funding differential flipped + body tone 7 d + 5m ti… | `af-pure-newsfd-1` · idea2 · set 2 | 2.1 | 0.11 | 1.91 / 3.25 | 0.15 / 0.23 | 9.56 | 146.74 | 64/95 | 0.34 | chưa |
| 22 | 1720 | robust_probe of idea 281 set 6 | `af-pure-newsbd-6` · idea4 · set 1 | 2.29 | 0.12 | 2.48 / 1.34 | 0.06 / 0.08 | 10.97 | 177.97 | 75/81 | 0.40 | chưa |
| 23 | 1812 | 1h bar - basis change x2 + title tone 3 d + supply growth short x1|x2, or + OKX funding di… | `af-pure-newsbd-8` · idea4 · set 4 | 2.1 | 0.11 | 2.1 / 1.91 | 0.11 / 0.09 | 16.02 | 110.74 | 79/75 | 0.31 | chưa |
| 24 | 1905 | 1h bar - news tone CHANGE (body 7 d minus 30 d, or title 3 d minus 14 d) + KuCoin and OKX … | `af-pure-newsch-1` · idea2 · set 0 | 2.1 | 0.11 | 2.1 / 2.48 | 0.14 / 0.09 | 28.03 | 142.55 | 81/78 | 0.40 | chưa |
| 25 | 1946 | 1h bar - news tone change (body or title) + OKX funding diff flipped + Crypto.com gap x2, … | `af-pure-newsch-5` · idea2 · set 0 | 2.29 | 0.12 | 2.29 / 3.06 | 0.11 / 0.3 | 20.38 | 147.11 | 81/79 | 0.29 | chưa |

## Corr PnL theo ngày giữa các alpha (từ 2025-01-01)

| set_id | 317 | 374 | 390 | 391 | 405 | 411 | 489 | 601 | 667 | 709 | 953 | 985 | 1004 | 1009 | 1045 | 1294 | 1390 | 1440 | 1511 | 1546 | 1589 | 1720 | 1812 | 1905 | 1946 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **317** | 1.00 | 0.32 | 0.25 | 0.48 | 0.55 | 0.34 | 0.43 | -0.05 | 0.11 | 0.13 | -0.02 | 0.03 | 0.05 | 0.27 | 0.19 | 0.48 | 0.13 | 0.32 | 0.68 | 0.31 | 0.07 | 0.31 | 0.18 | 0.53 | 0.12 |
| **374** | 0.32 | 1.00 | 0.10 | 0.16 | 0.45 | 0.13 | 0.43 | -0.18 | -0.03 | -0.09 | 0.00 | 0.03 | 0.05 | 0.12 | 0.05 | 0.30 | 0.16 | 0.23 | 0.31 | 0.04 | -0.16 | 0.38 | 0.10 | 0.25 | -0.07 |
| **390** | 0.25 | 0.10 | 1.00 | 0.59 | 0.58 | 0.53 | 0.35 | 0.45 | 0.39 | 0.39 | 0.42 | 0.34 | 0.33 | 0.28 | 0.16 | 0.61 | 0.28 | 0.08 | 0.20 | 0.17 | 0.27 | 0.21 | 0.20 | 0.12 | 0.27 |
| **391** | 0.48 | 0.16 | 0.59 | 1.00 | 0.55 | 0.57 | 0.61 | 0.19 | 0.40 | 0.28 | 0.16 | 0.18 | 0.14 | 0.38 | 0.30 | 0.37 | -0.00 | 0.19 | 0.39 | 0.26 | -0.01 | 0.29 | 0.16 | 0.49 | 0.22 |
| **405** | 0.55 | 0.45 | 0.58 | 0.55 | 1.00 | 0.42 | 0.45 | 0.17 | 0.31 | 0.27 | 0.25 | 0.18 | 0.20 | 0.25 | 0.20 | 0.68 | 0.16 | 0.19 | 0.43 | 0.14 | 0.09 | 0.21 | 0.11 | 0.45 | 0.13 |
| **411** | 0.34 | 0.13 | 0.53 | 0.57 | 0.42 | 1.00 | 0.60 | 0.29 | 0.39 | 0.27 | 0.24 | 0.33 | 0.23 | 0.36 | 0.27 | 0.36 | 0.18 | 0.26 | 0.21 | 0.47 | 0.21 | 0.36 | 0.27 | 0.26 | 0.27 |
| **489** | 0.43 | 0.43 | 0.35 | 0.61 | 0.45 | 0.60 | 1.00 | 0.06 | 0.39 | 0.18 | 0.04 | 0.26 | 0.05 | 0.49 | 0.37 | 0.32 | 0.06 | 0.46 | 0.41 | 0.35 | 0.00 | 0.62 | 0.36 | 0.42 | 0.22 |
| **601** | -0.05 | -0.18 | 0.45 | 0.19 | 0.17 | 0.29 | 0.06 | 1.00 | 0.66 | 0.64 | 0.34 | 0.34 | 0.23 | -0.00 | -0.02 | 0.15 | 0.16 | -0.09 | -0.05 | 0.04 | 0.63 | 0.18 | 0.11 | -0.11 | 0.60 |
| **667** | 0.11 | -0.03 | 0.39 | 0.40 | 0.31 | 0.39 | 0.39 | 0.66 | 1.00 | 0.55 | 0.40 | 0.28 | 0.11 | 0.20 | 0.33 | 0.21 | 0.02 | 0.19 | 0.12 | 0.21 | 0.39 | 0.28 | 0.14 | 0.25 | 0.65 |
| **709** | 0.13 | -0.09 | 0.39 | 0.28 | 0.27 | 0.27 | 0.18 | 0.64 | 0.55 | 1.00 | 0.19 | 0.19 | 0.15 | 0.03 | -0.05 | 0.30 | 0.19 | 0.09 | 0.14 | 0.12 | 0.54 | 0.36 | 0.23 | 0.10 | 0.52 |
| **953** | -0.02 | 0.00 | 0.42 | 0.16 | 0.25 | 0.24 | 0.04 | 0.34 | 0.40 | 0.19 | 1.00 | 0.60 | 0.70 | 0.12 | 0.17 | 0.27 | 0.55 | 0.04 | -0.04 | 0.08 | 0.21 | -0.00 | 0.03 | 0.01 | 0.20 |
| **985** | 0.03 | 0.03 | 0.34 | 0.18 | 0.18 | 0.33 | 0.26 | 0.34 | 0.28 | 0.19 | 0.60 | 1.00 | 0.69 | 0.48 | 0.16 | 0.14 | 0.36 | 0.08 | 0.07 | 0.17 | 0.21 | 0.20 | 0.19 | 0.08 | 0.31 |
| **1004** | 0.05 | 0.05 | 0.33 | 0.14 | 0.20 | 0.23 | 0.05 | 0.23 | 0.11 | 0.15 | 0.70 | 0.69 | 1.00 | 0.50 | 0.02 | 0.20 | 0.52 | 0.03 | 0.12 | 0.17 | 0.17 | 0.08 | 0.06 | 0.09 | 0.26 |
| **1009** | 0.27 | 0.12 | 0.28 | 0.38 | 0.25 | 0.36 | 0.49 | -0.00 | 0.20 | 0.03 | 0.12 | 0.48 | 0.50 | 1.00 | 0.27 | 0.12 | -0.00 | 0.17 | 0.37 | 0.33 | -0.08 | 0.23 | 0.19 | 0.42 | 0.32 |
| **1045** | 0.19 | 0.05 | 0.16 | 0.30 | 0.20 | 0.27 | 0.37 | -0.02 | 0.33 | -0.05 | 0.17 | 0.16 | 0.02 | 0.27 | 1.00 | 0.14 | -0.02 | 0.51 | 0.09 | 0.15 | -0.05 | 0.14 | 0.04 | 0.27 | 0.10 |
| **1294** | 0.48 | 0.30 | 0.61 | 0.37 | 0.68 | 0.36 | 0.32 | 0.15 | 0.21 | 0.30 | 0.27 | 0.14 | 0.20 | 0.12 | 0.14 | 1.00 | 0.62 | 0.55 | 0.52 | 0.42 | 0.50 | 0.43 | 0.37 | 0.42 | 0.24 |
| **1390** | 0.13 | 0.16 | 0.28 | -0.00 | 0.16 | 0.18 | 0.06 | 0.16 | 0.02 | 0.19 | 0.55 | 0.36 | 0.52 | -0.00 | -0.02 | 0.62 | 1.00 | 0.54 | 0.29 | 0.40 | 0.58 | 0.47 | 0.38 | 0.06 | 0.20 |
| **1440** | 0.32 | 0.23 | 0.08 | 0.19 | 0.19 | 0.26 | 0.46 | -0.09 | 0.19 | 0.09 | 0.04 | 0.08 | 0.03 | 0.17 | 0.51 | 0.55 | 0.54 | 1.00 | 0.46 | 0.55 | 0.40 | 0.61 | 0.43 | 0.39 | 0.25 |
| **1511** | 0.68 | 0.31 | 0.20 | 0.39 | 0.43 | 0.21 | 0.41 | -0.05 | 0.12 | 0.14 | -0.04 | 0.07 | 0.12 | 0.37 | 0.09 | 0.52 | 0.29 | 0.46 | 1.00 | 0.67 | 0.25 | 0.49 | 0.31 | 0.47 | 0.20 |
| **1546** | 0.31 | 0.04 | 0.17 | 0.26 | 0.14 | 0.47 | 0.35 | 0.04 | 0.21 | 0.12 | 0.08 | 0.17 | 0.17 | 0.33 | 0.15 | 0.42 | 0.40 | 0.55 | 0.67 | 1.00 | 0.39 | 0.48 | 0.38 | 0.31 | 0.30 |
| **1589** | 0.07 | -0.16 | 0.27 | -0.01 | 0.09 | 0.21 | 0.00 | 0.63 | 0.39 | 0.54 | 0.21 | 0.21 | 0.17 | -0.08 | -0.05 | 0.50 | 0.58 | 0.40 | 0.25 | 0.39 | 1.00 | 0.41 | 0.39 | 0.01 | 0.54 |
| **1720** | 0.31 | 0.38 | 0.21 | 0.29 | 0.21 | 0.36 | 0.62 | 0.18 | 0.28 | 0.36 | -0.00 | 0.20 | 0.08 | 0.23 | 0.14 | 0.43 | 0.47 | 0.61 | 0.49 | 0.48 | 0.41 | 1.00 | 0.56 | 0.26 | 0.31 |
| **1812** | 0.18 | 0.10 | 0.20 | 0.16 | 0.11 | 0.27 | 0.36 | 0.11 | 0.14 | 0.23 | 0.03 | 0.19 | 0.06 | 0.19 | 0.04 | 0.37 | 0.38 | 0.43 | 0.31 | 0.38 | 0.39 | 0.56 | 1.00 | 0.10 | 0.19 |
| **1905** | 0.53 | 0.25 | 0.12 | 0.49 | 0.45 | 0.26 | 0.42 | -0.11 | 0.25 | 0.10 | 0.01 | 0.08 | 0.09 | 0.42 | 0.27 | 0.42 | 0.06 | 0.39 | 0.47 | 0.31 | 0.01 | 0.26 | 0.10 | 1.00 | 0.51 |
| **1946** | 0.12 | -0.07 | 0.27 | 0.22 | 0.13 | 0.27 | 0.22 | 0.60 | 0.65 | 0.52 | 0.20 | 0.31 | 0.26 | 0.32 | 0.10 | 0.24 | 0.20 | 0.25 | 0.20 | 0.30 | 0.54 | 0.31 | 0.19 | 0.51 | 1.00 |

## 1. set_id 317 — 4h bar - sets 303 and 307 (OKX spot gap + liquidation reversal) + KuCoin spot gap (2025 IR…

- **Nơi chạy:** BitMeta meta `af-pure-delta-2` (pure alpha), idea6 (select6), set 0
- **Ngày bắt đầu:** mặc định (2021-01-01) · bar 4h
- **Tham số của set:** `{"lm.window": "18", "s.in": "AK,Q", "sd.window": "8"}`
- **Câu mô tả (idea sentence):** When spot buyers on OKX and KuCoin pay above Binance perpetuals, or a coin was just dumped by forced long liquidations, the price is set to recover; long those coins and short the ones where perps run rich.
- **Corr pool:** 0.46

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 36.7 | 179.25 | 31.62 | 5.48 | 51 | 52 |
| semiOS | 1.34 | 0.07 | 14.07 | 207.81 | 6.06 | 1.84 | 131 | 127 |
| Total | 2.1 | 0.11 | 29.12 | 188.79 | 31.62 | 4.26 | 77 | 77 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 0.19 | 5.54 | 4.01 | 2.48 | 1.34 | 1.72 |
| ir | 0.01 | 0.29 | 0.21 | 0.13 | 0.07 | 0.09 |

XML của đúng set này (`<Nodes>` dán vào ô idea của meta pure alpha):

```xml
<Nodes>
  <Node type="load_data_resample" in="okx_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="ga"/>
  <Node type="rolling_zscore" in="ga" window="42" out="za"/>
  <Node type="universe" in="za" universeId="MinCap20MVol2M_NF10" out="zau"/>
  <Node type="csznormalize" in="zau" out="Ca"/>
  <Node type="fillna" in="Ca" value="0" out="A"/>
  <Node type="load_data_resample" in="kucoin_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gk"/>
  <Node type="rolling_zscore" in="gk" window="42" out="zk"/>
  <Node type="universe" in="zk" universeId="MinCap20MVol2M_NF10" out="zku"/>
  <Node type="csznormalize" in="zku" out="Ck"/>
  <Node type="fillna" in="Ck" value="0" out="K"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="18" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="Q,Q" out="Q2"/>
  <Node type="add" in="A,K" out="AK"/>
  <Node type="add" in="AK,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="8" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## 2. set_id 374 — 1h bar - sets 356 and 357 (pass all but 2025 IR 0.04) with the liquidation leg x1|x2 over …

- **Nơi chạy:** BitMeta meta `af-pure-liq-3` (pure alpha), idea6 (select6), set 3
- **Ngày bắt đầu:** mặc định (2021-01-01) · bar 1h
- **Tham số của set:** `{"lm.window": "12", "s.in": "BVG,Q2", "sd.window": "18"}`
- **Câu mô tả (idea sentence):** When Binance perpetuals trade rich against OKX spot, the premium widens and the coin rallies on a volume surge, late leveraged buyers have crowded in, while coins just hit by long liquidations were dumped too far; trade both reversals.
- **Corr pool:** 0.54

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 56.89 | 273.03 | 22.13 | 5.68 | 54 | 52 |
| semiOS | 1.34 | 0.07 | 16.1 | 269.3 | 7.54 | 1.64 | 130 | 127 |
| Total | 2.1 | 0.11 | 43.17 | 271.8 | 22.13 | 4.32 | 79 | 77 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 2.48 | 6.5 | 3.44 | 0.57 | 1.15 | 1.53 |
| ir | 0.13 | 0.34 | 0.18 | 0.03 | 0.06 | 0.08 |

XML của đúng set này (`<Nodes>` dán vào ô idea của meta pure alpha):

```xml
<Nodes>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_DerivativeTicker_5m.basis_bps" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="b"/>
  <Node type="rolling_mean" in="b" window="6" out="bm"/>
  <Node type="rolling_delta" in="bm" window="24" out="db"/>
  <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="dbu"/>
  <Node type="csznormalize" in="dbu" out="Cb"/>
  <Node type="flip" in="Cb" out="CbN"/>
  <Node type="fillna" in="CbN" value="0" out="B"/>
  <Node type="load_data_resample" in="quote_asset_volume_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="qv"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="rolling_sum" in="qv" window="24" out="qd"/>
  <Node type="rolling_zscore" in="qd" window="720" out="zq"/>
  <Node type="pct_change" in="px" window="24" out="ret"/>
  <Node type="universe" in="zq" universeId="MinCap20MVol2M_NF10" out="zqu"/>
  <Node type="universe" in="ret" universeId="MinCap20MVol2M_NF10" out="retu"/>
  <Node type="csrank" in="zqu" out="Rq"/>
  <Node type="csrank" in="retu" out="Rr"/>
  <Node type="add" in="Rq,Rr" out="qr"/>
  <Node type="universe" in="qr" universeId="MinCap20MVol2M_NF10" out="qru"/>
  <Node type="csznormalize" in="qru" out="Cv"/>
  <Node type="flip" in="Cv" out="CvN"/>
  <Node type="fillna" in="CvN" value="0" out="V"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_okx_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="g"/>
  <Node type="rolling_mean" in="g" window="6" out="gm"/>
  <Node type="rolling_zscore" in="gm" window="168" out="zg"/>
  <Node type="universe" in="zg" universeId="MinCap20MVol2M_NF10" out="zgu"/>
  <Node type="csznormalize" in="zgu" out="Cg"/>
  <Node type="flip" in="Cg" out="CgN"/>
  <Node type="fillna" in="CgN" value="0" out="G"/>
  <Node type="add" in="B,V" out="BV"/>
  <Node type="add" in="BV,G" out="BVG"/>
  <Node type="add" in="Q,Q" out="Q2"/>
  <Node type="add" in="BVG,Q2" out="s"/>
  <Node type="rolling_decay" in="s" window="18" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## 3. set_id 390 — 1h bar - Crypto.com spot gap z 1 week + liquidation reversal x1|x2 (12 h), csznormalize + …

- **Nơi chạy:** BitMeta meta `af-pure-cdc-1` (pure alpha), idea3 (select3), set 5
- **Ngày bắt đầu:** mặc định (2021-01-01) · bar 1h
- **Tham số của set:** `{"s.in": "C,Q2", "sd.window": "24"}`
- **Câu mô tả (idea sentence):** When spot buyers on Crypto.com pay above Binance perpetuals, or a coin was just dumped by forced long liquidations, the price is set to recover; long those coins and short the ones whose spot trades cheap against the perp.
- **Corr pool:** 0.24

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 43.64 | 296.94 | 30.19 | 4.17 | 49 | 47 |
| semiOS | 2.67 | 0.14 | 60.84 | 315.5 | 22.05 | 5.27 | 132 | 112 |
| Total | 1.91 | 0.1 | 49.14 | 303.15 | 30.19 | 4.52 | 77 | 69 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 2.48 | 0.76 | 2.1 | 2.29 | 2.87 | 2.48 |
| ir | 0.13 | 0.04 | 0.11 | 0.12 | 0.15 | 0.13 |

XML của đúng set này (`<Nodes>` dán vào ô idea của meta pure alpha):

```xml
<Nodes>
  <Node type="load_data_resample" in="cryptocom_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gc"/>
  <Node type="rolling_zscore" in="gc" window="168" out="zc"/>
  <Node type="universe" in="zc" universeId="MinCap20MVol2M_NF10" out="zcu"/>
  <Node type="csznormalize" in="zcu" out="Cc"/>
  <Node type="fillna" in="Cc" value="0" out="C"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="Q,Q" out="Q2"/>
  <Node type="add" in="C,Q2" out="s"/>
  <Node type="rolling_decay" in="s" window="24" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## 4. set_id 391 — 1h bar - set 390 recipe on KuCoin (spot over Binance perp z 1 week) + liquidation x1|x2 (1…

- **Nơi chạy:** BitMeta meta `af-pure-cdc-1` (pure alpha), idea4 (select4), set 0
- **Ngày bắt đầu:** mặc định (2021-01-01) · bar 1h
- **Tham số của set:** `{"s.in": "C,Q", "sd.window": "18"}`
- **Câu mô tả (idea sentence):** When spot buyers on KuCoin pay above Binance perpetuals, or a coin was just dumped by forced long liquidations, the price is set to recover; long those coins and short the ones whose spot trades cheap against the perp.
- **Corr pool:** 0.46

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.67 | 0.14 | 62.33 | 412.33 | 27.93 | 4.36 | 48 | 46 |
| semiOS | 2.67 | 0.14 | 27.59 | 426.16 | 10.54 | 1.77 | 154 | 123 |
| Total | 2.48 | 0.13 | 50.61 | 416.97 | 27.93 | 3.49 | 84 | 72 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 2.29 | 2.48 | 4.78 | 2.87 | 3.06 | 1.34 |
| ir | 0.12 | 0.13 | 0.25 | 0.15 | 0.16 | 0.07 |

XML của đúng set này (`<Nodes>` dán vào ô idea của meta pure alpha):

```xml
<Nodes>
  <Node type="load_data_resample" in="kucoin_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gc"/>
  <Node type="rolling_zscore" in="gc" window="168" out="zc"/>
  <Node type="universe" in="zc" universeId="MinCap20MVol2M_NF10" out="zcu"/>
  <Node type="csznormalize" in="zcu" out="Cc"/>
  <Node type="fillna" in="Cc" value="0" out="C"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="Q,Q" out="Q2"/>
  <Node type="add" in="C,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="18" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## 5. set_id 405 — 1h bar - OKX spot over Binance perp (set 232 leg, z 1 week) x1|x2 + liquidation x1 (12 h),…

- **Nơi chạy:** BitMeta meta `af-pure-cdc-2` (pure alpha), idea3 (select3), set 0
- **Ngày bắt đầu:** mặc định (2021-01-01) · bar 1h
- **Tham số của set:** `{"s.in": "A,Q", "sd.window": "18"}`
- **Câu mô tả (idea sentence):** When spot buyers on OKX pay above Binance perpetuals, or a coin was just dumped by forced long liquidations, the price is set to recover; long those coins and short the ones whose spot trades cheap against the perp.
- **Corr pool:** 0.53

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.25 | 0.17 | 61.76 | 391.68 | 23.43 | 4.33 | 52 | 48 |
| semiOS | 2.1 | 0.11 | 19.78 | 379.07 | 7.33 | 1.44 | 156 | 116 |
| Total | 2.87 | 0.15 | 47.61 | 387.49 | 23.43 | 3.35 | 87 | 71 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 2.48 | 6.88 | 3.82 | 1.91 | 2.67 | 1.15 |
| ir | 0.13 | 0.36 | 0.2 | 0.1 | 0.14 | 0.06 |

XML của đúng set này (`<Nodes>` dán vào ô idea của meta pure alpha):

```xml
<Nodes>
  <Node type="load_data_resample" in="okx_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="ga"/>
  <Node type="rolling_zscore" in="ga" window="168" out="za"/>
  <Node type="universe" in="za" universeId="MinCap20MVol2M_NF10" out="zau"/>
  <Node type="csznormalize" in="zau" out="Ca"/>
  <Node type="fillna" in="Ca" value="0" out="A"/>
  <Node type="add" in="A,A" out="A2"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="A,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="18" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## 6. set_id 411 — 1h bar - XT Binance-side gap (set 400, IR 0.12, s×m 6.05) x1|x2 + liquidation x1, longer d…

- **Nơi chạy:** BitMeta meta `af-pure-cdc-2` (pure alpha), idea4 (select4), set 2
- **Ngày bắt đầu:** mặc định (2021-01-01) · bar 1h
- **Tham số của set:** `{"s.in": "C,Q", "sd.window": "36"}`
- **Câu mô tả (idea sentence):** When Binance perpetuals trade rich against a smaller venue's spot price compared with their usual gap, leveraged buyers are ahead of real demand; short the rich perps and long the coins trading cheap or just liquidated.
- **Corr pool:** 0.41

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 38.85 | 252.05 | 29.22 | 4.22 | 53 | 48 |
| semiOS | 3.25 | 0.17 | 38.26 | 280.14 | 6.31 | 3.74 | 153 | 120 |
| Total | 2.29 | 0.12 | 38.54 | 261.44 | 29.22 | 4.04 | 87 | 72 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 1.53 | 3.82 | 2.48 | 1.53 | 3.06 | 3.63 |
| ir | 0.08 | 0.2 | 0.13 | 0.08 | 0.16 | 0.19 |

XML của đúng set này (`<Nodes>` dán vào ô idea của meta pure alpha):

```xml
<Nodes>
  <Node type="load_data_resample" in="binance_usdm_usdt_xt_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gx"/>
  <Node type="rolling_zscore" in="gx" window="168" out="zx"/>
  <Node type="universe" in="zx" universeId="MinCap20MVol2M_NF10" out="zxu"/>
  <Node type="csznormalize" in="zxu" out="Cx"/>
  <Node type="flip" in="Cx" out="CxN"/>
  <Node type="fillna" in="CxN" value="0" out="C"/>
  <Node type="add" in="C,C" out="C2"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="C,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="36" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## 7. set_id 489 — 1h bar - perp basis level against its own week (z 168 of the 6 h mean) both signs + liquid…

- **Nơi chạy:** BitMeta meta `af-pure-gap-3` (pure alpha), idea3 (select3), set 0
- **Ngày bắt đầu:** mặc định (2021-01-01) · bar 1h
- **Tham số của set:** `{"s.in": "Bn,Q", "sd.window": "24"}`
- **Câu mô tả (idea sentence):** A coin whose perpetual premium over its index sits far above its usual level is crowded with leveraged longs, one far below with shorts; rank the basis level with recent liquidations and trade against the crowded side.
- **Corr pool:** 0.54

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.87 | 0.15 | 46.96 | 251.04 | 22.67 | 5.04 | 52 | 55 |
| semiOS | 1.34 | 0.07 | 15.09 | 245.95 | 9.31 | 1.69 | 127 | 131 |
| Total | 2.48 | 0.13 | 36.24 | 249.36 | 22.67 | 3.91 | 77 | 80 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 1.34 | 7.07 | 3.25 | 1.91 | 1.15 | 2.1 |
| ir | 0.07 | 0.37 | 0.17 | 0.1 | 0.06 | 0.11 |

XML của đúng set này (`<Nodes>` dán vào ô idea của meta pure alpha):

```xml
<Nodes>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_DerivativeTicker_5m.basis_bps" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="b"/>
  <Node type="rolling_mean" in="b" window="6" out="bm"/>
  <Node type="rolling_zscore" in="bm" window="168" out="zb"/>
  <Node type="universe" in="zb" universeId="MinCap20MVol2M_NF10" out="zbu"/>
  <Node type="csznormalize" in="zbu" out="Cb"/>
  <Node type="flip" in="Cb" out="CbN"/>
  <Node type="fillna" in="Cb" value="0" out="Bp"/>
  <Node type="fillna" in="CbN" value="0" out="Bn"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="Bn,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="24" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## 8. set_id 601 — robust_probe of idea 118 set 1

- **Nơi chạy:** BitMeta meta `af-pure-usd-1` (pure alpha), idea5 (select5), set 0
- **Ngày bắt đầu:** mặc định (2021-01-01) · bar 1h
- **Tham số của set:** `{"fm.window": "16", "sd.window": "16"}`
- **Câu mô tả (idea sentence):** When a coin's perpetual funding on OKX or Gate.io pulls away from Binance's, leveraged demand is concentrating on one venue; rank the funding differential with recent liquidations and trade against the crowded venue's side.
- **Corr pool:** 0.24

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 46.94 | 246.7 | 14.93 | 5.2 | 49 | 49 |
| semiOS | 2.1 | 0.11 | 32.62 | 224.48 | 15.86 | 3.97 | 142 | 143 |
| Total | 2.1 | 0.11 | 42.12 | 239.32 | 15.86 | 4.78 | 80 | 80 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 4.01 | 2.48 | 1.91 | 0.38 | 1.15 | 4.01 |
| ir | 0.21 | 0.13 | 0.1 | 0.02 | 0.06 | 0.21 |

XML của đúng set này (`<Nodes>` dán vào ô idea của meta pure alpha):

```xml
<Nodes>
  <Node type="load_data_resample" in="okx_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fo"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fb"/>
  <Node type="flip" in="fb" out="fbN"/>
  <Node type="add" in="fo,fbN" out="fd"/>
  <Node type="rolling_mean" in="fd" window="16" out="fm"/>
  <Node type="rolling_zscore" in="fm" window="168" out="zf"/>
  <Node type="universe" in="zf" universeId="MinCap20MVol2M_NF10" out="zfu"/>
  <Node type="csznormalize" in="zfu" out="Cf"/>
  <Node type="flip" in="Cf" out="CfN"/>
  <Node type="fillna" in="Cf" value="0" out="Fp"/>
  <Node type="fillna" in="CfN" value="0" out="Fn"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="Fn,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="16" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## 9. set_id 667 — 1h bar - Coinbase USD premium x2 + liquidation x1 + a 2026 leg (601 funding differential o…

- **Nơi chạy:** BitMeta meta `af-pure-usd-2` (pure alpha), idea7 (select7), set 0
- **Ngày bắt đầu:** mặc định (2021-01-01) · bar 1h
- **Tham số của set:** `{"s.in": "P2Q,F", "sd.window": "24"}`
- **Câu mô tả (idea sentence):** When a coin trades at a premium on Coinbase against Binance perpetuals, US buyers are leading the move, more so when its longs were just liquidated or Binance funding runs below other venues; long those coins and short the opposite.
- **Corr pool:** 0.39

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 48.63 | 224.06 | 10.63 | 6.01 | 53 | 50 |
| semiOS | 2.87 | 0.15 | 24.59 | 216.43 | 6.43 | 3.1 | 149 | 135 |
| Total | 2.48 | 0.13 | 40.5 | 221.53 | 10.63 | 5.03 | 85 | 78 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 3.44 | 4.97 | 1.91 | 1.15 | 3.06 | 2.29 |
| ir | 0.18 | 0.26 | 0.1 | 0.06 | 0.16 | 0.12 |

XML của đúng set này (`<Nodes>` dán vào ô idea của meta pure alpha):

```xml
<Nodes>
  <Node type="load_data_resample" in="coinbase_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="div" in="cu,px" out="pr"/>
  <Node type="rolling_mean" in="pr" window="6" out="pm"/>
  <Node type="rolling_zscore" in="pm" window="168" out="zp"/>
  <Node type="universe" in="zp" universeId="MinCap20MVol2M_NF10" out="zpu"/>
  <Node type="csznormalize" in="zpu" out="Cp"/>
  <Node type="fillna" in="Cp" value="0" out="P"/>
  <Node type="load_data_resample" in="okx_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fo"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fb"/>
  <Node type="flip" in="fb" out="fbN"/>
  <Node type="add" in="fo,fbN" out="fd"/>
  <Node type="rolling_mean" in="fd" window="24" out="fm"/>
  <Node type="rolling_zscore" in="fm" window="168" out="zf"/>
  <Node type="universe" in="zf" universeId="MinCap20MVol2M_NF10" out="zfu"/>
  <Node type="csznormalize" in="zfu" out="Cf"/>
  <Node type="flip" in="Cf" out="CfN"/>
  <Node type="fillna" in="CfN" value="0" out="F"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_DerivativeTicker_5m.basis_bps" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="b"/>
  <Node type="rolling_mean" in="b" window="6" out="bm"/>
  <Node type="rolling_zscore" in="bm" window="168" out="zb"/>
  <Node type="universe" in="zb" universeId="MinCap20MVol2M_NF10" out="zbu"/>
  <Node type="csznormalize" in="zbu" out="cb"/>
  <Node type="flip" in="cb" out="fb2"/>
  <Node type="fillna" in="fb2" value="0" out="B"/>
  <Node type="add" in="Q,Q" out="Q2"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_xt_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gx"/>
  <Node type="rolling_zscore" in="gx" window="168" out="zx"/>
  <Node type="universe" in="zx" universeId="MinCap20MVol2M_NF10" out="ux"/>
  <Node type="csznormalize" in="ux" out="cx"/>
  <Node type="flip" in="cx" out="fx"/>
  <Node type="fillna" in="fx" value="0" out="X"/>
  <Node type="add" in="B,Q" out="BQ"/>
  <Node type="add" in="P,P" out="P2"/>
  <Node type="add" in="P2,Q" out="P2Q"/>
  <Node type="add" in="F,Q" out="FQ"/>
  <Node type="add" in="P2Q,F" out="s"/>
  <Node type="rolling_decay" in="s" window="24" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## 10. set_id 709 — 1h bar - KuCoin gap change (mrgn 10, IR 0.09) x2 + funding differential (601 leg) + liquid…

- **Nơi chạy:** BitMeta meta `af-pure-usd-4` (pure alpha), idea2 (select2), set 1
- **Ngày bắt đầu:** mặc định (2021-01-01) · bar 1h
- **Tham số của set:** `{"sd.window": "72"}`
- **Câu mô tả (idea sentence):** A coin whose spot premium over Binance perpetuals just widened while Binance funding runs below other venues is being bought by spot holders, not leverage; long it, and short the coins where Binance leverage is stretched.
- **Corr pool:** 0.28

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 52.38 | 125.6 | 15.15 | 12.6 | 55 | 56 |
| semiOS | 1.91 | 0.1 | 23.73 | 123.72 | 6.42 | 5.26 | 141 | 144 |
| Total | 1.91 | 0.1 | 42.85 | 124.98 | 15.15 | 10.15 | 84 | 85 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 4.78 | 1.53 | 0.19 | 0.96 | 1.34 | 3.63 |
| ir | 0.25 | 0.08 | 0.01 | 0.05 | 0.07 | 0.19 |

XML của đúng set này (`<Nodes>` dán vào ô idea của meta pure alpha):

```xml
<Nodes>
  <Node type="load_data_resample" in="kucoin_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="g"/>
  <Node type="rolling_mean" in="g" window="6" out="gm"/>
  <Node type="rolling_delta" in="gm" window="24" out="dg"/>
  <Node type="universe" in="dg" universeId="MinCap20MVol2M_NF10" out="dgu"/>
  <Node type="csznormalize" in="dgu" out="cd"/>
  <Node type="fillna" in="cd" value="0" out="D"/>
  <Node type="add" in="D,D" out="D2"/>
  <Node type="load_data_resample" in="okx_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fo"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fb"/>
  <Node type="flip" in="fb" out="fbN"/>
  <Node type="add" in="fo,fbN" out="fd"/>
  <Node type="rolling_mean" in="fd" window="16" out="fm"/>
  <Node type="rolling_zscore" in="fm" window="168" out="zf"/>
  <Node type="universe" in="zf" universeId="MinCap20MVol2M_NF10" out="zfu"/>
  <Node type="csznormalize" in="zfu" out="Cf"/>
  <Node type="flip" in="Cf" out="CfN"/>
  <Node type="fillna" in="CfN" value="0" out="F"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="F,Q" out="FQ"/>
  <Node type="add" in="D2,FQ" out="s"/>
  <Node type="rolling_decay" in="s" window="72" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## 11. set_id 953 — 1h bar - Gate.io perp premium flipped (IR 0.08, balanced years) x1|x2 + Coinbase USD premi…

- **Nơi chạy:** BitMeta meta `af-pure-gate-2` (pure alpha), idea2 (select2), set 0
- **Ngày bắt đầu:** mặc định (2021-01-01) · bar 1h
- **Tham số của set:** `{"s.in": "CQ,G", "sd.window": "36"}`
- **Câu mô tả (idea sentence):** Spot buyers on Coinbase or Binance paying above the Binance perpetual lead the price, while retail Gate.io perps trading rich to Binance mark a crowd that gets faded; long the spot-led coins, short the Gate-chased ones.
- **Corr pool:** 0.23

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 41.96 | 214.27 | 17.94 | 5.37 | 55 | 51 |
| semiOS | 1.91 | 0.1 | 17.2 | 204.75 | 13.87 | 2.3 | 141 | 137 |
| Total | 2.1 | 0.11 | 33.63 | 211.1 | 17.94 | 4.34 | 84 | 79 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 2.87 | 3.82 | 1.53 | 1.34 | 1.91 | 1.72 |
| ir | 0.15 | 0.2 | 0.08 | 0.07 | 0.1 | 0.09 |

XML của đúng set này (`<Nodes>` dán vào ô idea của meta pure alpha):

```xml
<Nodes>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="load_data_resample" in="gateio_usdm_usdt_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gc"/>
  <Node type="div" in="gc,px" out="gr"/>
  <Node type="rolling_mean" in="gr" window="6" out="gm"/>
  <Node type="rolling_zscore" in="gm" window="168" out="zg"/>
  <Node type="universe" in="zg" universeId="MinCap20MVol2M_NF10" out="zgu"/>
  <Node type="csznormalize" in="zgu" out="Cg"/>
  <Node type="flip" in="Cg" out="CgN"/>
  <Node type="fillna" in="CgN" value="0" out="G"/>
  <Node type="add" in="G,G" out="G2"/>
  <Node type="load_data_resample" in="coinbase_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="div" in="cu,px" out="cr"/>
  <Node type="rolling_mean" in="cr" window="6" out="cm"/>
  <Node type="rolling_zscore" in="cm" window="168" out="zc"/>
  <Node type="universe" in="zc" universeId="MinCap20MVol2M_NF10" out="zcu"/>
  <Node type="csznormalize" in="zcu" out="Cc"/>
  <Node type="fillna" in="Cc" value="0" out="C"/>
  <Node type="load_data_resample" in="binance_spot_usdt_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="sp"/>
  <Node type="div" in="sp,px" out="sr"/>
  <Node type="rolling_mean" in="sr" window="6" out="sm"/>
  <Node type="rolling_zscore" in="sm" window="168" out="zs"/>
  <Node type="universe" in="zs" universeId="MinCap20MVol2M_NF10" out="zsu"/>
  <Node type="csznormalize" in="zsu" out="Cs"/>
  <Node type="fillna" in="Cs" value="0" out="B"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="C,Q" out="CQ"/>
  <Node type="add" in="B,Q" out="BQ"/>
  <Node type="add" in="CQ,G" out="s"/>
  <Node type="rolling_decay" in="s" window="36" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## 12. set_id 985 — 1h bar - Phemex or Bitfinex premium (12 h) + Gate.io premium flipped + liq x1 (IR 0.10-0.1…

- **Nơi chạy:** BitMeta meta `af-pure-gate-2` (pure alpha), idea5 (select5), set 2
- **Ngày bắt đầu:** mặc định (2021-01-01) · bar 1h
- **Tham số của set:** `{"vu.in": "phemex_spot_usdt_close_5m", "s.in": "VQG,Hn", "sd.window": "36"}`
- **Câu mô tả (idea sentence):** Spot buyers paying above the Binance perpetual lead the price, retail Gate.io perps trading rich are faded, and the gap between Binance and Hyperliquid perps shows where on-chain traders lean; combine them with the liquidation reversal.
- **Corr pool:** 0.25

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 40.72 | 206.29 | 9.39 | 5.32 | 53 | 51 |
| semiOS | 1.91 | 0.1 | 20.54 | 186.6 | 8.41 | 2.99 | 132 | 132 |
| Total | 1.91 | 0.1 | 33.98 | 199.73 | 9.39 | 4.54 | 80 | 78 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 3.63 | 2.1 | 1.34 | 1.53 | 1.15 | 4.01 |
| ir | 0.19 | 0.11 | 0.07 | 0.08 | 0.06 | 0.21 |

XML của đúng set này (`<Nodes>` dán vào ô idea của meta pure alpha):

```xml
<Nodes>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="load_data_resample" in="gateio_usdm_usdt_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gc"/>
  <Node type="div" in="gc,px" out="gr"/>
  <Node type="rolling_mean" in="gr" window="6" out="gm"/>
  <Node type="rolling_zscore" in="gm" window="168" out="zg"/>
  <Node type="universe" in="zg" universeId="MinCap20MVol2M_NF10" out="zgu"/>
  <Node type="csznormalize" in="zgu" out="Cg"/>
  <Node type="flip" in="Cg" out="CgN"/>
  <Node type="fillna" in="CgN" value="0" out="G"/>
  <Node type="load_data_resample" in="phemex_spot_usdt_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="vu"/>
  <Node type="div" in="vu,px" out="vr"/>
  <Node type="rolling_mean" in="vr" window="12" out="vm"/>
  <Node type="rolling_zscore" in="vm" window="168" out="zv"/>
  <Node type="universe" in="zv" universeId="MinCap20MVol2M_NF10" out="zvu"/>
  <Node type="csznormalize" in="zvu" out="Cv"/>
  <Node type="fillna" in="Cv" value="0" out="V"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_hyperliquid_usdm_usdc.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="hd"/>
  <Node type="rolling_mean" in="hd" window="6" out="hm"/>
  <Node type="rolling_zscore" in="hm" window="168" out="zh"/>
  <Node type="universe" in="zh" universeId="MinCap20MVol2M_NF10" out="zhu"/>
  <Node type="csznormalize" in="zhu" out="Ch"/>
  <Node type="flip" in="Ch" out="ChN"/>
  <Node type="fillna" in="Ch" value="0" out="Hp"/>
  <Node type="fillna" in="ChN" value="0" out="Hn"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="V,Q" out="VQ"/>
  <Node type="add" in="VQ,G" out="VQG"/>
  <Node type="add" in="VQG,Hn" out="s"/>
  <Node type="rolling_decay" in="s" window="36" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## 13. set_id 1004 — 1h bar - Gate.io premium flipped + LBank, WhiteBIT or XT Binance-side gap flipped + Hyperl…

- **Nơi chạy:** BitMeta meta `af-pure-gate-3` (pure alpha), idea6 (select6), set 3
- **Ngày bắt đầu:** mặc định (2021-01-01) · bar 1h
- **Tham số của set:** `{"gx.in": "binance_usdm_usdt_whitebit_spot_usdt.delta_mean_5m", "sd.window": "48"}`
- **Câu mô tả (idea sentence):** Binance perps trading rich to small spot venues or to Hyperliquid perps, and retail Gate.io perps trading rich to Binance, all mark leveraged crowds that get faded; short those coins and long the cheap ones, with the liquidation reversal.
- **Corr pool:** 0.25

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 35.67 | 212.71 | 12.25 | 4.68 | 55 | 51 |
| semiOS | 2.1 | 0.11 | 23.1 | 175.24 | 10.34 | 3.58 | 133 | 131 |
| Total | 1.91 | 0.1 | 31.48 | 200.21 | 12.25 | 4.31 | 81 | 77 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 2.29 | 3.25 | -0.19 | 2.48 | 1.15 | 4.39 |
| ir | 0.12 | 0.17 | -0.01 | 0.13 | 0.06 | 0.23 |

XML của đúng set này (`<Nodes>` dán vào ô idea của meta pure alpha):

```xml
<Nodes>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="load_data_resample" in="gateio_usdm_usdt_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gc"/>
  <Node type="div" in="gc,px" out="gr"/>
  <Node type="rolling_mean" in="gr" window="6" out="gm"/>
  <Node type="rolling_zscore" in="gm" window="168" out="zg"/>
  <Node type="universe" in="zg" universeId="MinCap20MVol2M_NF10" out="zgu"/>
  <Node type="csznormalize" in="zgu" out="Cg"/>
  <Node type="flip" in="Cg" out="CgN"/>
  <Node type="fillna" in="CgN" value="0" out="G"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_whitebit_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gx"/>
  <Node type="rolling_zscore" in="gx" window="168" out="zx"/>
  <Node type="universe" in="zx" universeId="MinCap20MVol2M_NF10" out="zxu"/>
  <Node type="csznormalize" in="zxu" out="Cx"/>
  <Node type="flip" in="Cx" out="CxN"/>
  <Node type="fillna" in="CxN" value="0" out="X"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_hyperliquid_usdm_usdc.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="hd"/>
  <Node type="rolling_mean" in="hd" window="6" out="hm"/>
  <Node type="rolling_zscore" in="hm" window="168" out="zh"/>
  <Node type="universe" in="zh" universeId="MinCap20MVol2M_NF10" out="zhu"/>
  <Node type="csznormalize" in="zhu" out="Ch"/>
  <Node type="flip" in="Ch" out="ChN"/>
  <Node type="fillna" in="ChN" value="0" out="H"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="G,Q" out="GQ"/>
  <Node type="add" in="GQ,X" out="GQX"/>
  <Node type="add" in="GQX,H" out="s"/>
  <Node type="rolling_decay" in="s" window="48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## 14. set_id 1009 — 1h bar - no Gate leg - Binance spot premium (set 784, 2025 IR 0.00) or Coinbase USD premiu…

- **Nơi chạy:** BitMeta meta `af-pure-hl-1` (pure alpha), idea2 (select2), set 2
- **Ngày bắt đầu:** mặc định (2021-01-01) · bar 1h
- **Tham số của set:** `{"s.in": "PQ,H2", "sd.window": "36"}`
- **Câu mô tả (idea sentence):** Spot buyers on Binance or Coinbase paying above the Binance perpetual lead the price, and Binance perps trading rich to Hyperliquid perps mark a crowd that gets faded; long the spot-led coins, short the perp-rich ones, with the liquidation reversal.
- **Corr pool:** 0.48

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 35.92 | 206.17 | 18.96 | 4.68 | 52 | 54 |
| semiOS | 2.1 | 0.11 | 19.86 | 176.2 | 7.12 | 3.08 | 135 | 131 |
| Total | 2.1 | 0.11 | 30.54 | 196.17 | 18.96 | 4.14 | 80 | 79 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 2.1 | 4.97 | 0.96 | 1.15 | 1.34 | 4.01 |
| ir | 0.11 | 0.26 | 0.05 | 0.06 | 0.07 | 0.21 |

XML của đúng set này (`<Nodes>` dán vào ô idea của meta pure alpha):

```xml
<Nodes>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="load_data_resample" in="binance_spot_usdt_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="sp"/>
  <Node type="div" in="sp,px" out="sr"/>
  <Node type="rolling_mean" in="sr" window="6" out="sm"/>
  <Node type="rolling_zscore" in="sm" window="168" out="zs"/>
  <Node type="universe" in="zs" universeId="MinCap20MVol2M_NF10" out="zsu"/>
  <Node type="csznormalize" in="zsu" out="Cs"/>
  <Node type="fillna" in="Cs" value="0" out="P"/>
  <Node type="load_data_resample" in="coinbase_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="div" in="cu,px" out="cr"/>
  <Node type="rolling_mean" in="cr" window="6" out="cm"/>
  <Node type="rolling_zscore" in="cm" window="168" out="zc"/>
  <Node type="universe" in="zc" universeId="MinCap20MVol2M_NF10" out="zcu"/>
  <Node type="csznormalize" in="zcu" out="Cc"/>
  <Node type="fillna" in="Cc" value="0" out="C"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_hyperliquid_usdm_usdc.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="hd"/>
  <Node type="rolling_mean" in="hd" window="6" out="hm"/>
  <Node type="rolling_zscore" in="hm" window="168" out="zh"/>
  <Node type="universe" in="zh" universeId="MinCap20MVol2M_NF10" out="zhu"/>
  <Node type="csznormalize" in="zhu" out="Ch"/>
  <Node type="flip" in="Ch" out="ChN"/>
  <Node type="fillna" in="ChN" value="0" out="H"/>
  <Node type="add" in="H,H" out="H2"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="P,Q" out="PQ"/>
  <Node type="add" in="C,Q" out="CQ"/>
  <Node type="add" in="PQ,H2" out="s"/>
  <Node type="rolling_decay" in="s" window="36" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## 15. set_id 1045 — 1h bar - 2 x Coinbase USD premium + liq x1 + Gate.io funding differential (2026 0.03) and-…

- **Nơi chạy:** BitMeta meta `af-pure-cb-3` (pure alpha), idea4 (select4), set 4
- **Ngày bắt đầu:** mặc định (2021-01-01) · bar 1h
- **Tham số của set:** `{"s.in": "CQF,W", "sd.window": "36"}`
- **Câu mô tả (idea sentence):** Coinbase buyers paying above the Binance perpetual lead the price; a Gate.io funding rate above Binance's and a long side resting on a few large top traders mark crowds that get faded; combine them with the liquidation reversal.
- **Corr pool:** 0.36

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 33.32 | 148.93 | 25.65 | 6.02 | 52 | 53 |
| semiOS | 3.25 | 0.17 | 24.7 | 138.24 | 5.03 | 4.89 | 128 | 126 |
| Total | 2.1 | 0.11 | 30.33 | 145.37 | 25.65 | 5.62 | 77 | 77 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 1.34 | 5.73 | 0.57 | 1.53 | 3.06 | 3.25 |
| ir | 0.07 | 0.3 | 0.03 | 0.08 | 0.16 | 0.17 |

XML của đúng set này (`<Nodes>` dán vào ô idea của meta pure alpha):

```xml
<Nodes>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="load_data_resample" in="coinbase_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="div" in="cu,px" out="cr"/>
  <Node type="rolling_mean" in="cr" window="6" out="cm"/>
  <Node type="rolling_zscore" in="cm" window="168" out="zc"/>
  <Node type="universe" in="zc" universeId="MinCap20MVol2M_NF10" out="zcu"/>
  <Node type="csznormalize" in="zcu" out="Cc"/>
  <Node type="fillna" in="Cc" value="0" out="C"/>
  <Node type="add" in="C,C" out="C2"/>
  <Node type="load_data_resample" in="gateio_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fo"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fb"/>
  <Node type="flip" in="fb" out="fbN"/>
  <Node type="add" in="fo,fbN" out="fd"/>
  <Node type="rolling_mean" in="fd" window="24" out="fm"/>
  <Node type="rolling_zscore" in="fm" window="168" out="zf"/>
  <Node type="universe" in="zf" universeId="MinCap20MVol2M_NF10" out="zfu"/>
  <Node type="csznormalize" in="zfu" out="Cf"/>
  <Node type="fillna" in="Cf" value="0" out="F"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.top_long_short_position.long_short_ratio_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="tp"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.top_long_short_account.long_short_ratio_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="ta"/>
  <Node type="div" in="tp,ta" out="wr"/>
  <Node type="rolling_mean" in="wr" window="6" out="wm"/>
  <Node type="rolling_zscore" in="wm" window="168" out="zw"/>
  <Node type="universe" in="zw" universeId="MinCap20MVol2M_NF10" out="zwu"/>
  <Node type="csznormalize" in="zwu" out="Cw"/>
  <Node type="flip" in="Cw" out="CwN"/>
  <Node type="fillna" in="CwN" value="0" out="W"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="C2,Q" out="CQ"/>
  <Node type="add" in="CQ,F" out="CQF"/>
  <Node type="add" in="CQF,W" out="s"/>
  <Node type="rolling_decay" in="s" window="36" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## 16. set_id 1294 — 1h bar - set 1230 recipe plus a fourth leg (liquidation x2, title tone 3 days, body x2), d…

- **Nơi chạy:** BitMeta meta `af-pure-news-8` (pure alpha), idea8 (select8), set 2
- **Ngày bắt đầu:** mặc định (2021-01-01) · bar 1h
- **Tham số của set:** `{"s.in": "GTbQ,Q", "sd.window": "20"}`
- **Câu mô tả (idea sentence):** When the Binance perpetual runs rich against OKX spot the premium closes, coins whose news articles read upbeat keep drawing buyers, and coins just flushed by long liquidations recover; combine the three.
- **Corr pool:** 0.52

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 37.57 | 198.06 | 17.21 | 5.08 | 45 | 62 |
| semiOS | 2.87 | 0.15 | 31.2 | 213.18 | 6.16 | 4.3 | 117 | 151 |
| Total | 2.1 | 0.11 | 35.34 | 203.12 | 17.21 | 4.8 | 69 | 92 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 2.29 | 3.63 | 1.53 | 0.96 | 3.44 | 1.53 |
| ir | 0.12 | 0.19 | 0.08 | 0.05 | 0.18 | 0.08 |

XML của đúng set này (`<Nodes>` dán vào ô idea của meta pure alpha):

```xml
<Nodes>
  <Node type="load_data_resample" in="news_coin_net_body_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nb"/>
  <Node type="fillna" in="nb" value="0" out="nb0"/>
  <Node type="rolling_mean" in="nb0" window="168" out="bdm"/>
  <Node type="universe" in="bdm" universeId="MinCap20MVol2M_NF10" out="bdu"/>
  <Node type="csznormalize" in="bdu" out="Cbd"/>
  <Node type="fillna" in="Cbd" value="0" out="Tb"/>
  <Node type="load_data_resample" in="news_coin_net_title_1h_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nt"/>
  <Node type="fillna" in="nt" value="0" out="nt0"/>
  <Node type="rolling_mean" in="nt0" window="72" out="tm"/>
  <Node type="universe" in="tm" universeId="MinCap20MVol2M_NF10" out="tu"/>
  <Node type="csznormalize" in="tu" out="Ct"/>
  <Node type="fillna" in="Ct" value="0" out="T"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_okx_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="g"/>
  <Node type="rolling_mean" in="g" window="6" out="gm"/>
  <Node type="rolling_zscore" in="gm" window="168" out="zg"/>
  <Node type="universe" in="zg" universeId="MinCap20MVol2M_NF10" out="zgu"/>
  <Node type="csznormalize" in="zgu" out="Cg"/>
  <Node type="flip" in="Cg" out="CgN"/>
  <Node type="fillna" in="CgN" value="0" out="G"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="G,Tb" out="GTb"/>
  <Node type="add" in="GTb,Q" out="GTbQ"/>
  <Node type="add" in="GTbQ,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="20" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## 17. set_id 1390 — 1h bar - set 1353 (Gate premium + liq + title and body tone + basis) with one leg doubled …

- **Nơi chạy:** BitMeta meta `af-pure-news-11` (pure alpha), idea5 (select5), set 3
- **Ngày bắt đầu:** mặc định (2021-01-01) · bar 1h
- **Tham số của set:** `{"s.in": "PQNB,P", "sd.window": "36"}`
- **Câu mô tả (idea sentence):** Retail crowds on Gate.io chase coins they price above the Binance perpetual and give it back, crowded basis and liquidations unwind, and coins whose news reads upbeat keep drawing buyers; combine them.
- **Corr pool:** 0.57

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 43.53 | 169.28 | 15.04 | 6.96 | 45 | 61 |
| semiOS | 2.1 | 0.11 | 23.38 | 192.01 | 9.94 | 3.42 | 117 | 140 |
| Total | 1.91 | 0.1 | 36.84 | 176.86 | 15.04 | 5.78 | 69 | 87 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 3.06 | 2.48 | 1.34 | 1.15 | 2.1 | 2.1 |
| ir | 0.16 | 0.13 | 0.07 | 0.06 | 0.11 | 0.11 |

XML của đúng set này (`<Nodes>` dán vào ô idea của meta pure alpha):

```xml
<Nodes>
  <Node type="load_data_resample" in="news_coin_net_body_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nb"/>
  <Node type="fillna" in="nb" value="0" out="nb0"/>
  <Node type="rolling_mean" in="nb0" window="168" out="bdm"/>
  <Node type="universe" in="bdm" universeId="MinCap20MVol2M_NF10" out="bdu"/>
  <Node type="csznormalize" in="bdu" out="Cbd"/>
  <Node type="fillna" in="Cbd" value="0" out="Tb"/>
  <Node type="load_data_resample" in="news_coin_net_title_1h_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nt"/>
  <Node type="fillna" in="nt" value="0" out="nt0"/>
  <Node type="rolling_mean" in="nt0" window="72" out="tm"/>
  <Node type="universe" in="tm" universeId="MinCap20MVol2M_NF10" out="tu"/>
  <Node type="csznormalize" in="tu" out="Ct"/>
  <Node type="fillna" in="Ct" value="0" out="T"/>
  <Node type="load_data_resample" in="gateio_usdm_usdt_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gc"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="div" in="gc,px" out="pr"/>
  <Node type="rolling_mean" in="pr" window="6" out="pm"/>
  <Node type="rolling_zscore" in="pm" window="168" out="zp"/>
  <Node type="universe" in="zp" universeId="MinCap20MVol2M_NF10" out="zpu"/>
  <Node type="csznormalize" in="zpu" out="Cp"/>
  <Node type="flip" in="Cp" out="CpN"/>
  <Node type="fillna" in="CpN" value="0" out="P"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_DerivativeTicker_5m.basis_bps" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="b"/>
  <Node type="rolling_mean" in="b" window="6" out="bm"/>
  <Node type="rolling_delta" in="bm" window="24" out="db"/>
  <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="dbu"/>
  <Node type="csznormalize" in="dbu" out="Cb"/>
  <Node type="flip" in="Cb" out="CbN"/>
  <Node type="fillna" in="CbN" value="0" out="B"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_okx_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="g"/>
  <Node type="rolling_mean" in="g" window="6" out="gm"/>
  <Node type="rolling_zscore" in="gm" window="168" out="zg"/>
  <Node type="universe" in="zg" universeId="MinCap20MVol2M_NF10" out="zgu"/>
  <Node type="csznormalize" in="zgu" out="Cg"/>
  <Node type="flip" in="Cg" out="CgN"/>
  <Node type="fillna" in="CgN" value="0" out="G"/>
  <Node type="add" in="P,Q" out="PQ"/>
  <Node type="add" in="T,Tb" out="N"/>
  <Node type="add" in="PQ,N" out="PQN"/>
  <Node type="add" in="PQN,B" out="PQNB"/>
  <Node type="add" in="PQ,T" out="PQT"/>
  <Node type="add" in="PQT,B" out="PQTB"/>
  <Node type="add" in="PQNB,P" out="s"/>
  <Node type="rolling_decay" in="s" window="36" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## 18. set_id 1440 — 1h bar - set 1420 (basis level z flipped + whale flipped + title and body tone, no liquida…

- **Nơi chạy:** BitMeta meta `af-pure-news-13` (pure alpha), idea4 (select4), set 0
- **Ngày bắt đầu:** mặc định (2021-01-01) · bar 1h
- **Tham số của set:** `{"s.in": "ZWN,C", "sd.window": "24"}`
- **Câu mô tả (idea sentence):** Coinbase-style spot demand, a cheap perpetual basis against its own week and whales leaning against the crowd all point the same way as upbeat news coverage; add the slow news tone to these positioning signals, without the liquidation leg.
- **Corr pool:** 0.51

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 31.35 | 157.82 | 32.83 | 5.37 | 49 | 56 |
| semiOS | 3.25 | 0.17 | 31.69 | 168.73 | 4.75 | 5.25 | 121 | 134 |
| Total | 2.1 | 0.11 | 31.41 | 161.47 | 32.83 | 5.32 | 73 | 82 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 0.19 | 4.97 | 1.15 | 2.1 | 3.44 | 2.87 |
| ir | 0.01 | 0.26 | 0.06 | 0.11 | 0.18 | 0.15 |

XML của đúng set này (`<Nodes>` dán vào ô idea của meta pure alpha):

```xml
<Nodes>
  <Node type="load_data_resample" in="news_coin_net_body_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nb"/>
  <Node type="fillna" in="nb" value="0" out="nb0"/>
  <Node type="rolling_mean" in="nb0" window="168" out="bdm"/>
  <Node type="universe" in="bdm" universeId="MinCap20MVol2M_NF10" out="bdu"/>
  <Node type="csznormalize" in="bdu" out="Cbd"/>
  <Node type="fillna" in="Cbd" value="0" out="Tb"/>
  <Node type="load_data_resample" in="news_coin_net_title_1h_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nt"/>
  <Node type="fillna" in="nt" value="0" out="nt0"/>
  <Node type="rolling_mean" in="nt0" window="72" out="tm"/>
  <Node type="universe" in="tm" universeId="MinCap20MVol2M_NF10" out="tu"/>
  <Node type="csznormalize" in="tu" out="Ct"/>
  <Node type="fillna" in="Ct" value="0" out="T"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_DerivativeTicker_5m.basis_bps" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="bz"/>
  <Node type="rolling_mean" in="bz" window="6" out="bzm"/>
  <Node type="rolling_zscore" in="bzm" window="168" out="zb"/>
  <Node type="universe" in="zb" universeId="MinCap20MVol2M_NF10" out="zbu"/>
  <Node type="csznormalize" in="zbu" out="Cz"/>
  <Node type="flip" in="Cz" out="CzN"/>
  <Node type="fillna" in="CzN" value="0" out="Z"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.top_long_short_position.long_short_ratio_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="tp"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.top_long_short_account.long_short_ratio_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="ta"/>
  <Node type="div" in="tp,ta" out="wr"/>
  <Node type="rolling_mean" in="wr" window="6" out="wm"/>
  <Node type="rolling_zscore" in="wm" window="168" out="zw"/>
  <Node type="universe" in="zw" universeId="MinCap20MVol2M_NF10" out="zwu"/>
  <Node type="csznormalize" in="zwu" out="Cw"/>
  <Node type="flip" in="Cw" out="CwN"/>
  <Node type="fillna" in="CwN" value="0" out="W"/>
  <Node type="load_data_resample" in="coinbase_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="pxc"/>
  <Node type="div" in="cu,pxc" out="cr"/>
  <Node type="rolling_mean" in="cr" window="6" out="cm"/>
  <Node type="rolling_zscore" in="cm" window="168" out="zc"/>
  <Node type="universe" in="zc" universeId="MinCap20MVol2M_NF10" out="zcu"/>
  <Node type="csznormalize" in="zcu" out="Cc"/>
  <Node type="fillna" in="Cc" value="0" out="C"/>
  <Node type="load_data_resample" in="kucoin_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="kd"/>
  <Node type="rolling_mean" in="kd" window="6" out="kdm"/>
  <Node type="rolling_delta" in="kdm" window="24" out="dg"/>
  <Node type="universe" in="dg" universeId="MinCap20MVol2M_NF10" out="dgu"/>
  <Node type="csznormalize" in="dgu" out="cdg"/>
  <Node type="fillna" in="cdg" value="0" out="D"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_DerivativeTicker_5m.basis_bps" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="b"/>
  <Node type="rolling_mean" in="b" window="6" out="bm"/>
  <Node type="rolling_delta" in="bm" window="24" out="db"/>
  <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="dbu"/>
  <Node type="csznormalize" in="dbu" out="Cb"/>
  <Node type="flip" in="Cb" out="CbN"/>
  <Node type="fillna" in="CbN" value="0" out="B"/>
  <Node type="add" in="T,Tb" out="N"/>
  <Node type="add" in="Z,W" out="ZW"/>
  <Node type="add" in="ZW,N" out="ZWN"/>
  <Node type="add" in="ZWN,C" out="s"/>
  <Node type="rolling_decay" in="s" window="24" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## 19. set_id 1511 — 4h bar - OKX + KuCoin spot gap z42 + Hyperliquid gap flipped + one news leg (title 2 d, bo…

- **Nơi chạy:** BitMeta meta `af-pure-news-7` (pure alpha), idea13 (select13), set 0
- **Ngày bắt đầu:** mặc định (2021-01-01) · bar 4h
- **Tham số của set:** `{"s.in": "AKH,T", "sd.window": "6"}`
- **Câu mô tả (idea sentence):** Spot venues that price a coin rich against the Binance perpetual show real spot demand; combine three such venue signals and add the slow news tone as a smaller fourth leg that steadies the recent years.
- **Corr pool:** 0.33

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 35.94 | 225.29 | 20.46 | 4.24 | 48 | 58 |
| semiOS | 2.67 | 0.14 | 19.69 | 245.9 | 4.73 | 2.24 | 122 | 138 |
| Total | 2.48 | 0.13 | 30.46 | 232.18 | 20.46 | 3.56 | 73 | 85 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | -0.19 | 4.2 | 2.67 | 3.82 | 3.06 | 1.53 |
| ir | -0.01 | 0.22 | 0.14 | 0.2 | 0.16 | 0.08 |

XML của đúng set này (`<Nodes>` dán vào ô idea của meta pure alpha):

```xml
<Nodes>
  <Node type="load_data_resample" in="news_coin_net_title_1h_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nt"/>
  <Node type="fillna" in="nt" value="0" out="nt0"/>
  <Node type="rolling_mean" in="nt0" window="12" out="tm"/>
  <Node type="universe" in="tm" universeId="MinCap20MVol2M_NF10" out="tu"/>
  <Node type="csznormalize" in="tu" out="Ct"/>
  <Node type="fillna" in="Ct" value="0" out="T"/>
  <Node type="load_data_resample" in="news_coin_net_body_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nb"/>
  <Node type="fillna" in="nb" value="0" out="nb0"/>
  <Node type="rolling_mean" in="nb0" window="42" out="bdm"/>
  <Node type="universe" in="bdm" universeId="MinCap20MVol2M_NF10" out="bdu"/>
  <Node type="csznormalize" in="bdu" out="Cbd"/>
  <Node type="fillna" in="Cbd" value="0" out="Tb"/>
  <Node type="load_data_resample" in="okx_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="ga"/>
  <Node type="rolling_zscore" in="ga" window="42" out="za"/>
  <Node type="universe" in="za" universeId="MinCap20MVol2M_NF10" out="zau"/>
  <Node type="csznormalize" in="zau" out="Ca"/>
  <Node type="fillna" in="Ca" value="0" out="A"/>
  <Node type="load_data_resample" in="kucoin_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gk"/>
  <Node type="rolling_zscore" in="gk" window="42" out="zk"/>
  <Node type="universe" in="zk" universeId="MinCap20MVol2M_NF10" out="zku"/>
  <Node type="csznormalize" in="zku" out="Ck"/>
  <Node type="fillna" in="Ck" value="0" out="K"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_hyperliquid_usdm_usdc.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="hd"/>
  <Node type="rolling_mean" in="hd" window="2" out="hm"/>
  <Node type="rolling_zscore" in="hm" window="42" out="zh"/>
  <Node type="universe" in="zh" universeId="MinCap20MVol2M_NF10" out="zhu"/>
  <Node type="csznormalize" in="zhu" out="Ch"/>
  <Node type="flip" in="Ch" out="ChN"/>
  <Node type="fillna" in="ChN" value="0" out="H"/>
  <Node type="add" in="T,Tb" out="N"/>
  <Node type="add" in="A,K" out="AK"/>
  <Node type="add" in="AK,H" out="AKH"/>
  <Node type="add" in="AKH,T" out="s"/>
  <Node type="rolling_decay" in="s" window="6" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## 20. set_id 1546 — 4h bar - two venue legs (XT gap flipped, Crypto.com gap, Coinbase premium, Gate premium fl…

- **Nơi chạy:** BitMeta meta `af-pure-news-18` (pure alpha), idea2 (select2), set 5
- **Ngày bắt đầu:** mặc định (2021-01-01) · bar 4h
- **Tham số của set:** `{"s.in": "XtCH,T", "sd.window": "12"}`
- **Câu mô tả (idea sentence):** Spot venues that price a coin rich against the Binance perpetual show real spot demand and coins with upbeat headlines keep drawing buyers; combine venue signals on a 4h bar with the news title tone.
- **Corr pool:** 0.38

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 25.31 | 144.28 | 29.82 | 4.8 | 45 | 61 |
| semiOS | 3.06 | 0.16 | 25.1 | 155.7 | 3.93 | 4.53 | 120 | 141 |
| Total | 1.91 | 0.1 | 25.24 | 148.1 | 29.82 | 4.71 | 70 | 87 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | -0.57 | 3.25 | 0.76 | 3.06 | 3.44 | 2.1 |
| ir | -0.03 | 0.17 | 0.04 | 0.16 | 0.18 | 0.11 |

XML của đúng set này (`<Nodes>` dán vào ô idea của meta pure alpha):

```xml
<Nodes>
  <Node type="load_data_resample" in="news_coin_net_title_1h_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nt"/>
  <Node type="fillna" in="nt" value="0" out="nt0"/>
  <Node type="rolling_mean" in="nt0" window="12" out="tm"/>
  <Node type="universe" in="tm" universeId="MinCap20MVol2M_NF10" out="tu"/>
  <Node type="csznormalize" in="tu" out="Ct"/>
  <Node type="fillna" in="Ct" value="0" out="T"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_xt_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="Xtr"/>
  <Node type="rolling_zscore" in="Xtr" window="42" out="Xtz"/>
  <Node type="universe" in="Xtz" universeId="MinCap20MVol2M_NF10" out="Xtu"/>
  <Node type="csznormalize" in="Xtu" out="Xtc"/>
  <Node type="flip" in="Xtc" out="Xtn"/>
  <Node type="fillna" in="Xtn" value="0" out="Xt"/>
  <Node type="load_data_resample" in="cryptocom_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="Xr"/>
  <Node type="rolling_zscore" in="Xr" window="42" out="Xz"/>
  <Node type="universe" in="Xz" universeId="MinCap20MVol2M_NF10" out="Xu"/>
  <Node type="csznormalize" in="Xu" out="Xc"/>
  <Node type="fillna" in="Xc" value="0" out="X"/>
  <Node type="load_data_resample" in="coinbase_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="pxc"/>
  <Node type="div" in="cu,pxc" out="cr"/>
  <Node type="rolling_mean" in="cr" window="2" out="cm"/>
  <Node type="rolling_zscore" in="cm" window="42" out="zc"/>
  <Node type="universe" in="zc" universeId="MinCap20MVol2M_NF10" out="zcu"/>
  <Node type="csznormalize" in="zcu" out="Cc"/>
  <Node type="fillna" in="Cc" value="0" out="C"/>
  <Node type="load_data_resample" in="gateio_usdm_usdt_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gc"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="pxg"/>
  <Node type="div" in="gc,pxg" out="pr"/>
  <Node type="rolling_mean" in="pr" window="2" out="pm"/>
  <Node type="rolling_zscore" in="pm" window="42" out="zp"/>
  <Node type="universe" in="zp" universeId="MinCap20MVol2M_NF10" out="zpu"/>
  <Node type="csznormalize" in="zpu" out="Cp"/>
  <Node type="flip" in="Cp" out="CpN"/>
  <Node type="fillna" in="CpN" value="0" out="P"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_hyperliquid_usdm_usdc.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="hd"/>
  <Node type="rolling_mean" in="hd" window="2" out="hm"/>
  <Node type="rolling_zscore" in="hm" window="42" out="zh"/>
  <Node type="universe" in="zh" universeId="MinCap20MVol2M_NF10" out="zhu"/>
  <Node type="csznormalize" in="zhu" out="Ch"/>
  <Node type="flip" in="Ch" out="ChN"/>
  <Node type="fillna" in="ChN" value="0" out="H"/>
  <Node type="add" in="Xt,X" out="XtX"/>
  <Node type="add" in="XtX,H" out="XtXH"/>
  <Node type="add" in="Xt,C" out="XtC"/>
  <Node type="add" in="XtC,H" out="XtCH"/>
  <Node type="add" in="C,P" out="CP"/>
  <Node type="add" in="CP,H" out="CPH"/>
  <Node type="add" in="X,C" out="XC"/>
  <Node type="add" in="XC,H" out="XCH"/>
  <Node type="add" in="XtCH,T" out="s"/>
  <Node type="rolling_decay" in="s" window="12" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## 21. set_id 1589 — 4h bar - OKX or Gate.io minus Binance funding differential flipped + body tone 7 d + 5m ti…

- **Nơi chạy:** BitMeta meta `af-pure-newsfd-1` (pure alpha), idea2 (select2), set 2
- **Ngày bắt đầu:** mặc định (2021-01-01) · bar 4h
- **Tham số của set:** `{"fo.in": "okx_usdm_usdt.funding_rate_stats.mean_5m", "s.in": "N,F2", "sd.window": "6"}`
- **Câu mô tả (idea sentence):** Coins whose funding on OKX or Gate.io runs above Binance funding are crowded abroad and lag, while coins with good news keep rising; combine both.
- **Corr pool:** 0.34

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 38.11 | 143.2 | 9.56 | 7.34 | 42 | 63 |
| semiOS | 3.25 | 0.17 | 39.31 | 153.78 | 6.21 | 6.93 | 109 | 159 |
| Total | 2.1 | 0.11 | 38.58 | 146.74 | 9.56 | 7.22 | 64 | 95 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 3.25 | 1.72 | 0.96 | 1.91 | 2.87 | 4.39 |
| ir | 0.17 | 0.09 | 0.05 | 0.1 | 0.15 | 0.23 |

XML của đúng set này (`<Nodes>` dán vào ô idea của meta pure alpha):

```xml
<Nodes>
  <Node type="load_data_resample" in="news_coin_net_body_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nb"/>
  <Node type="fillna" in="nb" value="0" out="nb0"/>
  <Node type="rolling_mean" in="nb0" window="42" out="bdm"/>
  <Node type="universe" in="bdm" universeId="MinCap20MVol2M_NF10" out="bdu"/>
  <Node type="csznormalize" in="bdu" out="Cbd"/>
  <Node type="fillna" in="Cbd" value="0" out="B"/>
  <Node type="load_data_resample" in="news_coin_net_title_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nt"/>
  <Node type="fillna" in="nt" value="0" out="nt0"/>
  <Node type="rolling_mean" in="nt0" window="18" out="tm"/>
  <Node type="universe" in="tm" universeId="MinCap20MVol2M_NF10" out="tu"/>
  <Node type="csznormalize" in="tu" out="Ct"/>
  <Node type="fillna" in="Ct" value="0" out="T"/>
  <Node type="add" in="B,T" out="N"/>
  <Node type="load_data_resample" in="okx_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fo"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fb"/>
  <Node type="flip" in="fb" out="fbN"/>
  <Node type="add" in="fo,fbN" out="fd"/>
  <Node type="rolling_mean" in="fd" window="4" out="fm"/>
  <Node type="rolling_zscore" in="fm" window="42" out="zf"/>
  <Node type="universe" in="zf" universeId="MinCap20MVol2M_NF10" out="zfu"/>
  <Node type="csznormalize" in="zfu" out="Cf"/>
  <Node type="flip" in="Cf" out="CfN"/>
  <Node type="fillna" in="CfN" value="0" out="F"/>
  <Node type="add" in="F,F" out="F2"/>
  <Node type="add" in="N,F2" out="s"/>
  <Node type="rolling_decay" in="s" window="6" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## 22. set_id 1720 — robust_probe of idea 281 set 6

- **Nơi chạy:** BitMeta meta `af-pure-newsbd-6` (pure alpha), idea4 (select4), set 1
- **Ngày bắt đầu:** mặc định (2021-01-01) · bar 1h
- **Tham số của set:** `{"tm.window": "48", "sd.window": "72"}`
- **Câu mô tả (idea sentence):** A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- **Corr pool:** 0.40

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 48.78 | 174.79 | 10.97 | 7.78 | 50 | 55 |
| semiOS | 1.34 | 0.07 | 16.43 | 184.32 | 10.65 | 2.43 | 123 | 133 |
| Total | 2.29 | 0.12 | 37.99 | 177.97 | 10.97 | 6.0 | 75 | 81 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 3.06 | 5.16 | 1.91 | 1.34 | 1.15 | 1.53 |
| ir | 0.16 | 0.27 | 0.1 | 0.07 | 0.06 | 0.08 |

XML của đúng set này (`<Nodes>` dán vào ô idea của meta pure alpha):

```xml
<Nodes>
  <Node type="load_data_resample" in="news_coin_net_body_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nb"/>
  <Node type="fillna" in="nb" value="0" out="nb0"/>
  <Node type="rolling_mean" in="nb0" window="168" out="bdm"/>
  <Node type="universe" in="bdm" universeId="MinCap20MVol2M_NF10" out="bdu"/>
  <Node type="csznormalize" in="bdu" out="Cbd"/>
  <Node type="fillna" in="Cbd" value="0" out="B"/>
  <Node type="load_data_resample" in="news_coin_net_title_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nt"/>
  <Node type="fillna" in="nt" value="0" out="nt0"/>
  <Node type="rolling_mean" in="nt0" window="48" out="tm"/>
  <Node type="universe" in="tm" universeId="MinCap20MVol2M_NF10" out="tu"/>
  <Node type="csznormalize" in="tu" out="Ct"/>
  <Node type="fillna" in="Ct" value="0" out="T"/>
    <Node type="load_data_resample" in="BinanceUsdmUsdt_DerivativeTicker_5m.basis_bps" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="b"/>
  <Node type="rolling_mean" in="b" window="6" out="bm"/>
  <Node type="rolling_delta" in="bm" window="24" out="db"/>
  <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="dbu"/>
  <Node type="csznormalize" in="dbu" out="Cd"/>
  <Node type="flip" in="Cd" out="CdN"/>
  <Node type="fillna" in="CdN" value="0" out="D"/>
  <Node type="add" in="D,D" out="D2"/>
    <Node type="add" in="D2,D" out="D3"/>
    <Node type="add" in="T,D3" out="ND"/>
  <Node type="load_data_resample" in="okx_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fo"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fb"/>
  <Node type="flip" in="fb" out="fbN"/>
  <Node type="add" in="fo,fbN" out="fd"/>
  <Node type="rolling_mean" in="fd" window="16" out="fm"/>
  <Node type="rolling_zscore" in="fm" window="168" out="zf"/>
  <Node type="universe" in="zf" universeId="MinCap20MVol2M_NF10" out="zfu"/>
  <Node type="csznormalize" in="zfu" out="Cf"/>
  <Node type="flip" in="Cf" out="CfN"/>
  <Node type="fillna" in="CfN" value="0" out="F"/>
  <Node type="add" in="F,F" out="F2"/>
  <Node type="add" in="ND,F" out="s"/>
  <Node type="rolling_decay" in="s" window="72" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## 23. set_id 1812 — 1h bar - basis change x2 + title tone 3 d + supply growth short x1|x2, or + OKX funding di…

- **Nơi chạy:** BitMeta meta `af-pure-newsbd-8` (pure alpha), idea4 (select4), set 4
- **Ngày bắt đầu:** mặc định (2021-01-01) · bar 1h
- **Tham số của set:** `{"s.in": "NDF,U", "sd.window": "96"}`
- **Câu mô tả (idea sentence):** A basis jump reversal, title news tone and shorting coins whose circulating supply grows fast, with an optional funding-differential leg.
- **Corr pool:** 0.31

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 46.2 | 106.31 | 16.02 | 11.82 | 54 | 50 |
| semiOS | 1.91 | 0.1 | 25.64 | 119.6 | 7.47 | 5.92 | 130 | 124 |
| Total | 2.1 | 0.11 | 39.22 | 110.74 | 16.02 | 9.82 | 79 | 75 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 3.06 | 3.06 | -0.0 | 2.1 | 2.1 | 1.72 |
| ir | 0.16 | 0.16 | -0.0 | 0.11 | 0.11 | 0.09 |

XML của đúng set này (`<Nodes>` dán vào ô idea của meta pure alpha):

```xml
<Nodes>
  <Node type="load_data_resample" in="news_coin_net_body_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nb"/>
  <Node type="fillna" in="nb" value="0" out="nb0"/>
  <Node type="rolling_mean" in="nb0" window="168" out="bdm"/>
  <Node type="universe" in="bdm" universeId="MinCap20MVol2M_NF10" out="bdu"/>
  <Node type="csznormalize" in="bdu" out="Cbd"/>
  <Node type="fillna" in="Cbd" value="0" out="B"/>
  <Node type="load_data_resample" in="news_coin_net_title_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nt"/>
  <Node type="fillna" in="nt" value="0" out="nt0"/>
  <Node type="rolling_mean" in="nt0" window="72" out="tm"/>
  <Node type="universe" in="tm" universeId="MinCap20MVol2M_NF10" out="tu"/>
  <Node type="csznormalize" in="tu" out="Ct"/>
  <Node type="fillna" in="Ct" value="0" out="T"/>
    <Node type="load_data_resample" in="BinanceUsdmUsdt_DerivativeTicker_5m.basis_bps" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="b"/>
  <Node type="rolling_mean" in="b" window="6" out="bm"/>
  <Node type="rolling_delta" in="bm" window="24" out="db"/>
  <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="dbu"/>
  <Node type="csznormalize" in="dbu" out="Cd"/>
  <Node type="flip" in="Cd" out="CdN"/>
  <Node type="fillna" in="CdN" value="0" out="D"/>
  <Node type="add" in="D,D" out="D2"/>
    <Node type="add" in="D2,D" out="D3"/>
    <Node type="add" in="T,D2" out="ND"/>
  <Node type="load_data_resample" in="MarketCap.circulating_supply" intervalTime="86400000" window="1" resample_type="resample_last_valid" delay="1" out="cs"/>
  <Node type="rolling_delta" in="cs" window="720" out="dcs"/>
  <Node type="div" in="dcs,cs" out="g"/>
  <Node type="universe" in="g" universeId="MinCap20MVol2M_NF10" out="gu"/>
  <Node type="csznormalize" in="gu" out="Cgs"/>
  <Node type="flip" in="Cgs" out="CgsN"/>
  <Node type="fillna" in="CgsN" value="0" out="U"/>
  <Node type="load_data_resample" in="okx_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fo"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fb"/>
  <Node type="flip" in="fb" out="fbN"/>
  <Node type="add" in="fo,fbN" out="fd"/>
  <Node type="rolling_mean" in="fd" window="16" out="fm"/>
  <Node type="rolling_zscore" in="fm" window="168" out="zf"/>
  <Node type="universe" in="zf" universeId="MinCap20MVol2M_NF10" out="zfu"/>
  <Node type="csznormalize" in="zfu" out="Cf"/>
  <Node type="flip" in="Cf" out="CfN"/>
  <Node type="fillna" in="CfN" value="0" out="F"/>
  <Node type="add" in="ND,F" out="NDF"/>
  <Node type="add" in="U,U" out="U2"/>
  <Node type="add" in="NDF,U" out="s"/>
  <Node type="rolling_decay" in="s" window="96" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## 24. set_id 1905 — 1h bar - news tone CHANGE (body 7 d minus 30 d, or title 3 d minus 14 d) + KuCoin and OKX …

- **Nơi chạy:** BitMeta meta `af-pure-newsch-1` (pure alpha), idea2 (select2), set 0
- **Ngày bắt đầu:** mặc định (2021-01-01) · bar 1h
- **Tham số của set:** `{"ncu.in": "bc", "s.in": "NKO,Hg", "sd.window": "48"}`
- **Câu mô tả (idea sentence):** Coins whose news tone is improving against its own month catch up, together with spot prices above the Binance perp on KuCoin and OKX.
- **Corr pool:** 0.40

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 43.17 | 138.13 | 28.03 | 9.09 | 52 | 54 |
| semiOS | 2.48 | 0.13 | 20.0 | 151.36 | 3.74 | 3.7 | 138 | 128 |
| Total | 2.1 | 0.11 | 35.38 | 142.55 | 28.03 | 7.28 | 81 | 78 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 2.67 | 2.87 | 2.67 | 1.15 | 2.67 | 1.72 |
| ir | 0.14 | 0.15 | 0.14 | 0.06 | 0.14 | 0.09 |

XML của đúng set này (`<Nodes>` dán vào ô idea của meta pure alpha):

```xml
<Nodes>
  <Node type="load_data_resample" in="news_coin_net_body_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nb"/>
  <Node type="fillna" in="nb" value="0" out="nb0"/>
  <Node type="rolling_mean" in="nb0" window="168" out="bs"/>
  <Node type="rolling_mean" in="nb0" window="720" out="bl"/>
  <Node type="flip" in="bl" out="blN"/>
  <Node type="add" in="bs,blN" out="bc"/>
  <Node type="load_data_resample" in="news_coin_net_title_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nt"/>
  <Node type="fillna" in="nt" value="0" out="nt0"/>
  <Node type="rolling_mean" in="nt0" window="72" out="ts"/>
  <Node type="rolling_mean" in="nt0" window="336" out="tl"/>
  <Node type="flip" in="tl" out="tlN"/>
  <Node type="add" in="ts,tlN" out="tc"/>
  <Node type="universe" in="bc" universeId="MinCap20MVol2M_NF10" out="ncu"/>
  <Node type="csznormalize" in="ncu" out="Cn"/>
  <Node type="fillna" in="Cn" value="0" out="Nc"/>
  <Node type="load_data_resample" in="kucoin_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gk"/>
  <Node type="rolling_zscore" in="gk" window="168" out="zk"/>
  <Node type="universe" in="zk" universeId="MinCap20MVol2M_NF10" out="zku"/>
  <Node type="csznormalize" in="zku" out="Ck"/>
  <Node type="fillna" in="Ck" value="0" out="K"/>
  <Node type="load_data_resample" in="okx_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="go"/>
  <Node type="rolling_zscore" in="go" window="168" out="zo"/>
  <Node type="universe" in="zo" universeId="MinCap20MVol2M_NF10" out="zou"/>
  <Node type="csznormalize" in="zou" out="Co"/>
  <Node type="fillna" in="Co" value="0" out="O"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_hyperliquid_usdm_usdc.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="hd"/>
  <Node type="rolling_mean" in="hd" window="6" out="hm"/>
  <Node type="rolling_zscore" in="hm" window="168" out="zhd"/>
  <Node type="universe" in="zhd" universeId="MinCap20MVol2M_NF10" out="zhdu"/>
  <Node type="csznormalize" in="zhdu" out="Chd"/>
  <Node type="flip" in="Chd" out="ChdN"/>
  <Node type="fillna" in="ChdN" value="0" out="Hg"/>
  <Node type="add" in="K,O" out="KO"/>
  <Node type="add" in="Nc,KO" out="NKO"/>
  <Node type="add" in="NKO,Hg" out="s"/>
  <Node type="rolling_decay" in="s" window="48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## 25. set_id 1946 — 1h bar - news tone change (body or title) + OKX funding diff flipped + Crypto.com gap x2, …

- **Nơi chạy:** BitMeta meta `af-pure-newsch-5` (pure alpha), idea2 (select2), set 0
- **Ngày bắt đầu:** mặc định (2021-01-01) · bar 1h
- **Tham số của set:** `{"ncu.in": "bc", "s.in": "NFC,Hg", "sd.window": "36"}`
- **Câu mô tả (idea sentence):** Improving news tone, OKX funding above Binance and a Crypto.com spot price above the Binance perp each point to a lagging catch-up.
- **Corr pool:** 0.29

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 56.2 | 143.12 | 20.38 | 12.44 | 53 | 53 |
| semiOS | 3.06 | 0.16 | 35.15 | 155.04 | 4.61 | 6.09 | 138 | 131 |
| Total | 2.29 | 0.12 | 49.12 | 147.11 | 20.38 | 10.32 | 81 | 79 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 4.39 | 1.15 | 2.1 | 1.91 | 2.1 | 5.73 |
| ir | 0.23 | 0.06 | 0.11 | 0.1 | 0.11 | 0.3 |

XML của đúng set này (`<Nodes>` dán vào ô idea của meta pure alpha):

```xml
<Nodes>
  <Node type="load_data_resample" in="news_coin_net_body_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nb"/>
  <Node type="fillna" in="nb" value="0" out="nb0"/>
  <Node type="rolling_mean" in="nb0" window="168" out="bs"/>
  <Node type="rolling_mean" in="nb0" window="720" out="bl"/>
  <Node type="flip" in="bl" out="blN"/>
  <Node type="add" in="bs,blN" out="bc"/>
  <Node type="load_data_resample" in="news_coin_net_title_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nt"/>
  <Node type="fillna" in="nt" value="0" out="nt0"/>
  <Node type="rolling_mean" in="nt0" window="72" out="ts"/>
  <Node type="rolling_mean" in="nt0" window="336" out="tl"/>
  <Node type="flip" in="tl" out="tlN"/>
  <Node type="add" in="ts,tlN" out="tc"/>
  <Node type="universe" in="bc" universeId="MinCap20MVol2M_NF10" out="ncu"/>
  <Node type="csznormalize" in="ncu" out="Cn"/>
  <Node type="fillna" in="Cn" value="0" out="Nc"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_hyperliquid_usdm_usdc.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="hd"/>
  <Node type="rolling_mean" in="hd" window="6" out="hm"/>
  <Node type="rolling_zscore" in="hm" window="168" out="zhd"/>
  <Node type="universe" in="zhd" universeId="MinCap20MVol2M_NF10" out="zhdu"/>
  <Node type="csznormalize" in="zhdu" out="Chd"/>
  <Node type="flip" in="Chd" out="ChdN"/>
  <Node type="fillna" in="ChdN" value="0" out="Hg"/>
  <Node type="load_data_resample" in="cryptocom_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gc"/>
  <Node type="rolling_zscore" in="gc" window="168" out="zc"/>
  <Node type="universe" in="zc" universeId="MinCap20MVol2M_NF10" out="zcu"/>
  <Node type="csznormalize" in="zcu" out="Cc"/>
  <Node type="fillna" in="Cc" value="0" out="Cx"/>
  <Node type="add" in="Cx,Cx" out="Cx2"/>
  <Node type="load_data_resample" in="okx_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fo"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fb"/>
  <Node type="flip" in="fb" out="fbN"/>
  <Node type="add" in="fo,fbN" out="fd"/>
  <Node type="rolling_mean" in="fd" window="16" out="fm"/>
  <Node type="rolling_zscore" in="fm" window="168" out="zf"/>
  <Node type="universe" in="zf" universeId="MinCap20MVol2M_NF10" out="zfu"/>
  <Node type="csznormalize" in="zfu" out="Cf"/>
  <Node type="flip" in="Cf" out="CfN"/>
  <Node type="fillna" in="CfN" value="0" out="F"/>
  <Node type="add" in="Nc,F" out="NF"/>
  <Node type="add" in="NF,Cx2" out="NFC"/>
  <Node type="add" in="NFC,Hg" out="s"/>
  <Node type="rolling_decay" in="s" window="36" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```
