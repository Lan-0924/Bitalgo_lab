# Pure alpha thành phẩm — tổng hợp (2026-12-04 17:08)

Campaign pure #9 đã dừng: stopped by user. Alpha mới trong campaign này: 3223.

16 pure alpha khác biệt, đạt đủ tiêu chí trong `purealpha.yaml`. Đã nộp: 14.

Tiêu chí: IS và semiOS sharpe ≥ 0.0 · Total IR ≥ 0.12 (≥ 0.19 khi đọc dataset onchain ethereum) · sharpe×mrgn ≥ 12.0 · corr pool < 0.3 · IR năm 2025 và 2026 ≥ 0.06 · ≥ 3 long và 3 short · các bộ lân cận đạt IR ≥ 80% ngưỡng · universe MinCap20MVol2M_NF10. Hai alpha được coi là khác biệt khi corr PnL theo ngày (từ 2025) < 0.65.

**purealpha không bao giờ nộp.** Nộp trên web BitMeta, đúng meta/idea/set ghi dưới đây. Production chạy lại pure alpha trong simulator của họ: kiểm tra hiệu suất ở đó sau khi nộp.

## Tổng quan

| # | set_id | Alpha | Meta · idea · set | Sharpe | IR | IS / semiOS | IR 2025 / 2026 | maxDD | tvr | coin mỗi phía | corr pool | đã nộp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 374 | 1h bar - sets 356 and 357 (pass all but 2025 IR 0.04) with the liquidation leg x1|x2 over … | `af-pure-liq-3` · idea6 · set 3 | 2.1 | 0.11 | 2.48 / 1.34 | 0.06 / 0.08 | 22.13 | 271.8 | 79/77 | 0.54 | có |
| 2 | 391 | 1h bar - set 390 recipe on KuCoin (spot over Binance perp z 1 week) + liquidation x1|x2 (1… | `af-pure-cdc-1` · idea4 · set 0 | 2.48 | 0.13 | 2.67 / 2.67 | 0.16 / 0.07 | 27.93 | 416.97 | 84/72 | 0.46 | có |
| 3 | 489 | 1h bar - perp basis level against its own week (z 168 of the 6 h mean) both signs + liquid… | `af-pure-gap-3` · idea3 · set 0 | 2.48 | 0.13 | 2.87 / 1.34 | 0.06 / 0.11 | 22.67 | 249.36 | 77/80 | 0.54 | có |
| 4 | 667 | 1h bar - Coinbase USD premium x2 + liquidation x1 + a 2026 leg (601 funding differential o… | `af-pure-usd-2` · idea7 · set 0 | 2.48 | 0.13 | 2.48 / 2.87 | 0.16 / 0.12 | 10.63 | 221.53 | 85/78 | 0.39 | có |
| 5 | 709 | 1h bar - KuCoin gap change (mrgn 10, IR 0.09) x2 + funding differential (601 leg) + liquid… | `af-pure-usd-4` · idea2 · set 1 | 1.91 | 0.1 | 1.91 / 1.91 | 0.07 / 0.19 | 15.15 | 124.98 | 84/85 | 0.28 | có |
| 6 | 953 | 1h bar - Gate.io perp premium flipped (IR 0.08, balanced years) x1|x2 + Coinbase USD premi… | `af-pure-gate-2` · idea2 · set 0 | 2.1 | 0.11 | 2.29 / 1.91 | 0.1 / 0.09 | 17.94 | 211.1 | 84/79 | 0.23 | có |
| 7 | 1045 | 1h bar - 2 x Coinbase USD premium + liq x1 + Gate.io funding differential (2026 0.03) and-… | `af-pure-cb-3` · idea4 · set 4 | 2.1 | 0.11 | 1.91 / 3.25 | 0.16 / 0.17 | 25.65 | 145.37 | 77/77 | 0.36 | có |
| 8 | 1440 | 1h bar - set 1420 (basis level z flipped + whale flipped + title and body tone, no liquida… | `af-pure-news-13` · idea4 · set 0 | 2.1 | 0.11 | 1.91 / 3.25 | 0.18 / 0.15 | 32.83 | 161.47 | 73/82 | 0.51 | có |
| 9 | 1546 | 4h bar - two venue legs (XT gap flipped, Crypto.com gap, Coinbase premium, Gate premium fl… | `af-pure-news-18` · idea2 · set 5 | 1.91 | 0.1 | 1.72 / 3.06 | 0.18 / 0.11 | 29.82 | 148.1 | 70/87 | 0.38 | có |
| 10 | 2025 | Set 2017 decorrelated from 411, gap change + liq with XT level at 1/4, slow XT level z504 … | `af-pure-dnew-11` · idea2 · set 0 | 2.1 | 0.11 | 1.91 / 2.48 | 0.15 / 0.07 | 15.71 | 146.61 | 77/81 | 0.37 | có |
| 11 | 2074 | sweep of idea 327 set 2 | `af-pure-cbd-2` · idea3 · set 0 | 1.91 | 0.1 | 1.72 / 2.87 | 0.19 / 0.06 | 22.18 | 217.96 | 93/72 | 0.31 | có |
| 12 | 2119 | Binance perp over Hyperliquid perp gap, level z168 or 24h change, both signs, + liq x1, de… | `af-pure-dhl-1` · idea2 · set 7 | 1.91 | 0.1 | 1.72 / 2.48 | 0.13 / 0.12 | 24.21 | 112.52 | 83/86 | 0.32 | có |
| 13 | 2191 | Set 2154 recipe with the Hyperliquid level leg cut to 1/4 or 1/7 of the venue part (to lea… | `af-pure-dmix-6` · idea2 · set 7 | 1.91 | 0.1 | 1.91 / 2.29 | 0.14 / 0.08 | 16.23 | 186.27 | 78/79 | 0.41 | có |
| 14 | 2990 | fast new-data part (OKX-side gap z + Hyperliquid share z, decay 24|36) plus slow liquidati… | `af-pure-stack-1` · idea17 · set 0 | 2.48 | 0.13 | 2.67 / 1.72 | 0.1 / 0.08 | 12.02 | 188.27 | 83/82 | 0.65 | chưa |
| 15 | 3058 | decorrelate 3039 from set 2119 - OKX-side gap part plus slow long-liquidation-notional leg… | `af-pure-stack-1` · idea24 · set 0 | 2.48 | 0.13 | 2.67 / 2.29 | 0.13 / 0.12 | 14.09 | 122.09 | 84/68 | 0.62 | có |
| 16 | 3223 | robustness neighbours of set 3219 (Q2RUUF, pool 0.293) - volume window 6|9|12, reversal de… | `af-pure-ix-9` · idea3 · set 0 | 2.29 | 0.12 | 2.1 / 3.44 | 0.15 / 0.27 | 17.67 | 255.67 | 87/72 | 0.30 | chưa |

## Corr PnL theo ngày giữa các alpha (từ 2025-01-01)

| set_id | 374 | 391 | 489 | 667 | 709 | 953 | 1045 | 1440 | 1546 | 2025 | 2074 | 2119 | 2191 | 2990 | 3058 | 3223 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **374** | 1.00 | 0.16 | 0.43 | -0.03 | -0.09 | 0.00 | 0.05 | 0.23 | 0.04 | -0.01 | 0.08 | 0.16 | -0.03 | 0.41 | 0.12 | 0.12 |
| **391** | 0.16 | 1.00 | 0.61 | 0.40 | 0.28 | 0.16 | 0.30 | 0.19 | 0.26 | 0.43 | 0.44 | 0.34 | 0.41 | 0.37 | 0.27 | 0.12 |
| **489** | 0.43 | 0.61 | 1.00 | 0.39 | 0.18 | 0.04 | 0.37 | 0.46 | 0.35 | 0.37 | 0.34 | 0.26 | 0.32 | 0.36 | 0.26 | 0.12 |
| **667** | -0.03 | 0.40 | 0.39 | 1.00 | 0.55 | 0.40 | 0.33 | 0.19 | 0.21 | 0.34 | 0.41 | 0.10 | 0.31 | 0.14 | 0.03 | 0.02 |
| **709** | -0.09 | 0.28 | 0.18 | 0.55 | 1.00 | 0.19 | -0.05 | 0.09 | 0.12 | 0.44 | 0.29 | 0.22 | 0.21 | 0.24 | 0.11 | 0.09 |
| **953** | 0.00 | 0.16 | 0.04 | 0.40 | 0.19 | 1.00 | 0.17 | 0.04 | 0.08 | 0.31 | 0.34 | 0.26 | 0.28 | 0.15 | 0.11 | 0.09 |
| **1045** | 0.05 | 0.30 | 0.37 | 0.33 | -0.05 | 0.17 | 1.00 | 0.51 | 0.15 | 0.24 | 0.31 | 0.16 | 0.31 | 0.15 | 0.26 | 0.04 |
| **1440** | 0.23 | 0.19 | 0.46 | 0.19 | 0.09 | 0.04 | 0.51 | 1.00 | 0.55 | 0.34 | 0.31 | 0.24 | 0.25 | 0.27 | 0.40 | 0.14 |
| **1546** | 0.04 | 0.26 | 0.35 | 0.21 | 0.12 | 0.08 | 0.15 | 0.55 | 1.00 | 0.36 | 0.33 | 0.20 | 0.34 | 0.27 | 0.29 | 0.18 |
| **2025** | -0.01 | 0.43 | 0.37 | 0.34 | 0.44 | 0.31 | 0.24 | 0.34 | 0.36 | 1.00 | 0.59 | 0.55 | 0.61 | 0.50 | 0.51 | 0.27 |
| **2074** | 0.08 | 0.44 | 0.34 | 0.41 | 0.29 | 0.34 | 0.31 | 0.31 | 0.33 | 0.59 | 1.00 | 0.60 | 0.65 | 0.58 | 0.48 | 0.28 |
| **2119** | 0.16 | 0.34 | 0.26 | 0.10 | 0.22 | 0.26 | 0.16 | 0.24 | 0.20 | 0.55 | 0.60 | 1.00 | 0.60 | 0.64 | 0.59 | 0.47 |
| **2191** | -0.03 | 0.41 | 0.32 | 0.31 | 0.21 | 0.28 | 0.31 | 0.25 | 0.34 | 0.61 | 0.65 | 0.60 | 1.00 | 0.41 | 0.40 | 0.19 |
| **2990** | 0.41 | 0.37 | 0.36 | 0.14 | 0.24 | 0.15 | 0.15 | 0.27 | 0.27 | 0.50 | 0.58 | 0.64 | 0.41 | 1.00 | 0.58 | 0.35 |
| **3058** | 0.12 | 0.27 | 0.26 | 0.03 | 0.11 | 0.11 | 0.26 | 0.40 | 0.29 | 0.51 | 0.48 | 0.59 | 0.40 | 0.58 | 1.00 | 0.37 |
| **3223** | 0.12 | 0.12 | 0.12 | 0.02 | 0.09 | 0.09 | 0.04 | 0.14 | 0.18 | 0.27 | 0.28 | 0.47 | 0.19 | 0.35 | 0.37 | 1.00 |

## 1. set_id 374 — 1h bar - sets 356 and 357 (pass all but 2025 IR 0.04) with the liquidation leg x1|x2 over …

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

## 2. set_id 391 — 1h bar - set 390 recipe on KuCoin (spot over Binance perp z 1 week) + liquidation x1|x2 (1…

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

## 3. set_id 489 — 1h bar - perp basis level against its own week (z 168 of the 6 h mean) both signs + liquid…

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

## 4. set_id 667 — 1h bar - Coinbase USD premium x2 + liquidation x1 + a 2026 leg (601 funding differential o…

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

## 5. set_id 709 — 1h bar - KuCoin gap change (mrgn 10, IR 0.09) x2 + funding differential (601 leg) + liquid…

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

## 6. set_id 953 — 1h bar - Gate.io perp premium flipped (IR 0.08, balanced years) x1|x2 + Coinbase USD premi…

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

## 7. set_id 1045 — 1h bar - 2 x Coinbase USD premium + liq x1 + Gate.io funding differential (2026 0.03) and-…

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

## 8. set_id 1440 — 1h bar - set 1420 (basis level z flipped + whale flipped + title and body tone, no liquida…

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

## 9. set_id 1546 — 4h bar - two venue legs (XT gap flipped, Crypto.com gap, Coinbase premium, Gate premium fl…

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

## 10. set_id 2025 — Set 2017 decorrelated from 411, gap change + liq with XT level at 1/4, slow XT level z504 …

- **Nơi chạy:** BitMeta meta `af-pure-dnew-11` (pure alpha), idea2 (select2), set 0
- **Ngày bắt đầu:** mặc định (2021-01-01) · bar 1h
- **Tham số của set:** `{"s.in": "DL3,X", "sd.window": "108"}`
- **Câu mô tả (idea sentence):** A Binance perp premium over small spot venues that widened over the last day closes again, and a light weight on the weekly perp premium over XT or WhiteBIT spot carries the recent years.
- **Corr pool:** 0.37

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 37.88 | 144.67 | 15.71 | 7.18 | 52 | 56 |
| semiOS | 2.48 | 0.13 | 30.18 | 150.46 | 9.98 | 5.56 | 128 | 130 |
| Total | 2.1 | 0.11 | 35.3 | 146.61 | 15.71 | 6.64 | 77 | 81 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 2.1 | 2.87 | 0.57 | 2.29 | 2.87 | 1.34 |
| ir | 0.11 | 0.15 | 0.03 | 0.12 | 0.15 | 0.07 |

XML của đúng set này (`<Nodes>` dán vào ô idea của meta pure alpha):

```xml
<Nodes>
  <Node type="load_data_resample" in="binance_usdm_usdt_lbank_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="D0r"/>
  <Node type="rolling_mean" in="D0r" window="6" out="D0m"/>
  <Node type="rolling_delta" in="D0m" window="24" out="D0z"/>
  <Node type="universe" in="D0z" universeId="MinCap20MVol2M_NF10" out="D0u"/>
  <Node type="csznormalize" in="D0u" out="D0c"/>
  <Node type="fillna" in="D0c" value="0" out="D0"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_bigone_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="D1r"/>
  <Node type="rolling_mean" in="D1r" window="6" out="D1m"/>
  <Node type="rolling_delta" in="D1m" window="24" out="D1z"/>
  <Node type="universe" in="D1z" universeId="MinCap20MVol2M_NF10" out="D1u"/>
  <Node type="csznormalize" in="D1u" out="D1c"/>
  <Node type="fillna" in="D1c" value="0" out="D1"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_btcturk_spot_try.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="D2r"/>
  <Node type="rolling_mean" in="D2r" window="6" out="D2m"/>
  <Node type="rolling_delta" in="D2m" window="24" out="D2z"/>
  <Node type="universe" in="D2z" universeId="MinCap20MVol2M_NF10" out="D2u"/>
  <Node type="csznormalize" in="D2u" out="D2c"/>
  <Node type="fillna" in="D2c" value="0" out="D2"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_whitebit_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="D3r"/>
  <Node type="rolling_mean" in="D3r" window="6" out="D3m"/>
  <Node type="rolling_delta" in="D3m" window="24" out="D3z"/>
  <Node type="universe" in="D3z" universeId="MinCap20MVol2M_NF10" out="D3u"/>
  <Node type="csznormalize" in="D3u" out="D3c"/>
  <Node type="fillna" in="D3c" value="0" out="D3"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_xt_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="D4r"/>
  <Node type="rolling_mean" in="D4r" window="6" out="D4m"/>
  <Node type="rolling_delta" in="D4m" window="24" out="D4z"/>
  <Node type="universe" in="D4z" universeId="MinCap20MVol2M_NF10" out="D4u"/>
  <Node type="csznormalize" in="D4u" out="D4c"/>
  <Node type="fillna" in="D4c" value="0" out="D4"/>
  <Node type="add" in="D0,D1" out="Ds0"/>
  <Node type="add" in="Ds0,D2" out="Ds1"/>
  <Node type="add" in="Ds1,D3" out="Ds2"/>
  <Node type="add" in="Ds2,D4" out="Ds3"/>
  <Node type="universe" in="Ds3" universeId="MinCap20MVol2M_NF10" out="DU"/>
  <Node type="csznormalize" in="DU" out="DC"/>
  <Node type="flip" in="DC" out="DN"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="DN,Q" out="DL"/>
  <Node type="add" in="DL,DL" out="DL2"/>
  <Node type="add" in="DL2,DL" out="DL3"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_xt_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="Xr"/>
  <Node type="rolling_zscore" in="Xr" window="168" out="Xz"/>
  <Node type="universe" in="Xz" universeId="MinCap20MVol2M_NF10" out="Xu"/>
  <Node type="csznormalize" in="Xu" out="Xc"/>
  <Node type="flip" in="Xc" out="Xn"/>
  <Node type="fillna" in="Xn" value="0" out="X"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_xt_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="Yr"/>
  <Node type="rolling_mean" in="Yr" window="6" out="Ym"/>
  <Node type="rolling_zscore" in="Ym" window="504" out="Yz"/>
  <Node type="universe" in="Yz" universeId="MinCap20MVol2M_NF10" out="Yu"/>
  <Node type="csznormalize" in="Yu" out="Yc"/>
  <Node type="flip" in="Yc" out="Yn"/>
  <Node type="fillna" in="Yn" value="0" out="Y"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_whitebit_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="Wr"/>
  <Node type="rolling_zscore" in="Wr" window="168" out="Wz"/>
  <Node type="universe" in="Wz" universeId="MinCap20MVol2M_NF10" out="Wu"/>
  <Node type="csznormalize" in="Wu" out="Wc"/>
  <Node type="flip" in="Wc" out="Wn"/>
  <Node type="fillna" in="Wn" value="0" out="W"/>
  <Node type="add" in="DL3,X" out="s"/>
  <Node type="rolling_decay" in="s" window="108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## 11. set_id 2074 — sweep of idea 327 set 2

- **Nơi chạy:** BitMeta meta `af-pure-cbd-2` (pure alpha), idea3 (select3), set 0
- **Ngày bắt đầu:** mặc định (2021-01-01) · bar 1h
- **Tham số của set:** `{"pm.window": "4", "sd.window": "108"}`
- **Câu mô tả (idea sentence):** A day-on-day rise in the price US buyers pay on Coinbase over the Binance perp shows fresh US demand that the perp follows with a lag, so those coins are bought and the ones losing their premium are shorted.
- **Corr pool:** 0.31

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 39.24 | 216.26 | 22.18 | 5.24 | 59 | 51 |
| semiOS | 2.87 | 0.15 | 28.6 | 221.34 | 8.94 | 3.58 | 162 | 114 |
| Total | 1.91 | 0.1 | 35.64 | 217.96 | 22.18 | 4.67 | 93 | 72 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 1.91 | 4.2 | 0.96 | 0.76 | 3.63 | 1.15 |
| ir | 0.1 | 0.22 | 0.05 | 0.04 | 0.19 | 0.06 |

XML của đúng set này (`<Nodes>` dán vào ô idea của meta pure alpha):

```xml
<Nodes>
  <Node type="load_data_resample" in="coinbase_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="div" in="cu,px" out="pr"/>
  <Node type="rolling_mean" in="pr" window="4" out="pm"/>
  <Node type="rolling_delta" in="pm" window="24" out="pd"/>
  <Node type="universe" in="pd" universeId="MinCap20MVol2M_NF10" out="pdu"/>
  <Node type="csznormalize" in="pdu" out="Cp"/>
  <Node type="fillna" in="Cp" value="0" out="P"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="P,P" out="P2"/>
  <Node type="add" in="P2,P" out="P3"/>
  <Node type="add" in="P2,Q" out="PQ2"/>
  <Node type="add" in="P3,Q" out="PQ3"/>
  <Node type="rolling_decay" in="PQ2" window="108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## 12. set_id 2119 — Binance perp over Hyperliquid perp gap, level z168 or 24h change, both signs, + liq x1, de…

- **Nơi chạy:** BitMeta meta `af-pure-dhl-1` (pure alpha), idea2 (select2), set 7
- **Ngày bắt đầu:** mặc định (2021-01-01) · bar 1h
- **Tham số của set:** `{"s.in": "HCN,Q", "sd.window": "108"}`
- **Câu mô tả (idea sentence):** Hyperliquid perps are traded by on-chain leverage traders; when the Binance perp drifts rich or cheap to them against its own week, one venue is leading and the cross section follows.
- **Corr pool:** 0.32

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 54.0 | 101.35 | 24.21 | 15.08 | 49 | 51 |
| semiOS | 2.48 | 0.13 | 57.26 | 134.82 | 14.07 | 11.66 | 151 | 158 |
| Total | 1.91 | 0.1 | 55.08 | 112.52 | 24.21 | 13.94 | 83 | 86 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 3.25 | 1.53 | 0.57 | 1.34 | 2.48 | 2.29 |
| ir | 0.17 | 0.08 | 0.03 | 0.07 | 0.13 | 0.12 |

XML của đúng set này (`<Nodes>` dán vào ô idea của meta pure alpha):

```xml
<Nodes>
  <Node type="load_data_resample" in="binance_usdm_usdt_hyperliquid_usdm_usdc.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="Hr"/>
  <Node type="rolling_mean" in="Hr" window="6" out="Hm"/>
  <Node type="rolling_zscore" in="Hm" window="168" out="Hz"/>
  <Node type="universe" in="Hz" universeId="MinCap20MVol2M_NF10" out="Hzu"/>
  <Node type="csznormalize" in="Hzu" out="Hzc"/>
  <Node type="fillna" in="Hzc" value="0" out="HL"/>
  <Node type="flip" in="HL" out="HLN"/>
  <Node type="rolling_delta" in="Hm" window="24" out="Hd"/>
  <Node type="universe" in="Hd" universeId="MinCap20MVol2M_NF10" out="Hdu"/>
  <Node type="csznormalize" in="Hdu" out="Hdc"/>
  <Node type="fillna" in="Hdc" value="0" out="HC"/>
  <Node type="flip" in="HC" out="HCN"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="HCN,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## 13. set_id 2191 — Set 2154 recipe with the Hyperliquid level leg cut to 1/4 or 1/7 of the venue part (to lea…

- **Nơi chạy:** BitMeta meta `af-pure-dmix-6` (pure alpha), idea2 (select2), set 7
- **Ngày bắt đầu:** mặc định (2021-01-01) · bar 1h
- **Tham số của set:** `{"s.in": "W2x2,Q", "sd.window": "108"}`
- **Câu mô tả (idea sentence):** One-day changes in the Binance perp premium over small spot venues and Hyperliquid perps and in the Coinbase USD premium close back with a lag; a light weekly Hyperliquid premium and liquidation-reversal leg carry the recent years.
- **Corr pool:** 0.41

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 35.14 | 206.81 | 16.23 | 4.69 | 54 | 56 |
| semiOS | 2.29 | 0.12 | 19.6 | 145.26 | 5.01 | 3.72 | 128 | 125 |
| Total | 1.91 | 0.1 | 29.97 | 186.27 | 16.23 | 4.37 | 78 | 79 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 1.34 | 4.2 | 0.19 | 2.1 | 2.67 | 1.53 |
| ir | 0.07 | 0.22 | 0.01 | 0.11 | 0.14 | 0.08 |

XML của đúng set này (`<Nodes>` dán vào ô idea của meta pure alpha):

```xml
<Nodes>
  <Node type="load_data_resample" in="binance_usdm_usdt_lbank_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="D0r"/>
  <Node type="rolling_mean" in="D0r" window="6" out="D0m"/>
  <Node type="rolling_delta" in="D0m" window="24" out="D0z"/>
  <Node type="universe" in="D0z" universeId="MinCap20MVol2M_NF10" out="D0u"/>
  <Node type="csznormalize" in="D0u" out="D0c"/>
  <Node type="fillna" in="D0c" value="0" out="D0"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_bigone_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="D1r"/>
  <Node type="rolling_mean" in="D1r" window="6" out="D1m"/>
  <Node type="rolling_delta" in="D1m" window="24" out="D1z"/>
  <Node type="universe" in="D1z" universeId="MinCap20MVol2M_NF10" out="D1u"/>
  <Node type="csznormalize" in="D1u" out="D1c"/>
  <Node type="fillna" in="D1c" value="0" out="D1"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_btcturk_spot_try.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="D2r"/>
  <Node type="rolling_mean" in="D2r" window="6" out="D2m"/>
  <Node type="rolling_delta" in="D2m" window="24" out="D2z"/>
  <Node type="universe" in="D2z" universeId="MinCap20MVol2M_NF10" out="D2u"/>
  <Node type="csznormalize" in="D2u" out="D2c"/>
  <Node type="fillna" in="D2c" value="0" out="D2"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_whitebit_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="D3r"/>
  <Node type="rolling_mean" in="D3r" window="6" out="D3m"/>
  <Node type="rolling_delta" in="D3m" window="24" out="D3z"/>
  <Node type="universe" in="D3z" universeId="MinCap20MVol2M_NF10" out="D3u"/>
  <Node type="csznormalize" in="D3u" out="D3c"/>
  <Node type="fillna" in="D3c" value="0" out="D3"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_xt_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="D4r"/>
  <Node type="rolling_mean" in="D4r" window="6" out="D4m"/>
  <Node type="rolling_delta" in="D4m" window="24" out="D4z"/>
  <Node type="universe" in="D4z" universeId="MinCap20MVol2M_NF10" out="D4u"/>
  <Node type="csznormalize" in="D4u" out="D4c"/>
  <Node type="fillna" in="D4c" value="0" out="D4"/>
  <Node type="add" in="D0,D1" out="Ds0"/>
  <Node type="add" in="Ds0,D2" out="Ds1"/>
  <Node type="add" in="Ds1,D3" out="Ds2"/>
  <Node type="add" in="Ds2,D4" out="Ds3"/>
  <Node type="universe" in="Ds3" universeId="MinCap20MVol2M_NF10" out="DU"/>
  <Node type="csznormalize" in="DU" out="DC"/>
  <Node type="flip" in="DC" out="DN"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_hyperliquid_usdm_usdc.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="Hr"/>
  <Node type="rolling_mean" in="Hr" window="6" out="Hm"/>
  <Node type="rolling_zscore" in="Hm" window="168" out="Hz"/>
  <Node type="universe" in="Hz" universeId="MinCap20MVol2M_NF10" out="Hzu"/>
  <Node type="csznormalize" in="Hzu" out="Hzc"/>
  <Node type="fillna" in="Hzc" value="0" out="HL"/>
  <Node type="flip" in="HL" out="HLN"/>
  <Node type="rolling_delta" in="Hm" window="24" out="Hd"/>
  <Node type="universe" in="Hd" universeId="MinCap20MVol2M_NF10" out="Hdu"/>
  <Node type="csznormalize" in="Hdu" out="Hdc"/>
  <Node type="fillna" in="Hdc" value="0" out="HC"/>
  <Node type="flip" in="HC" out="HCN"/>
  <Node type="load_data_resample" in="coinbase_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="div" in="cu,px" out="pr"/>
  <Node type="rolling_mean" in="pr" window="4" out="pm"/>
  <Node type="rolling_delta" in="pm" window="24" out="pd"/>
  <Node type="universe" in="pd" universeId="MinCap20MVol2M_NF10" out="pdu"/>
  <Node type="csznormalize" in="pdu" out="Cp"/>
  <Node type="fillna" in="Cp" value="0" out="P"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="DN,HCN" out="dh"/>
  <Node type="add" in="dh,P" out="c3"/>
  <Node type="add" in="c3,c3" out="c6"/>
  <Node type="add" in="c3,HLN" out="w1"/>
  <Node type="add" in="c6,HLN" out="w2"/>
  <Node type="universe" in="w1" universeId="MinCap20MVol2M_NF10" out="w1u"/>
  <Node type="csznormalize" in="w1u" out="W1"/>
  <Node type="universe" in="w2" universeId="MinCap20MVol2M_NF10" out="w2u"/>
  <Node type="csznormalize" in="w2u" out="W2"/>
  <Node type="add" in="W1,W1" out="W1x2"/>
  <Node type="add" in="W1x2,W1" out="W1x3"/>
  <Node type="add" in="W2,W2" out="W2x2"/>
  <Node type="add" in="W2x2,W2" out="W2x3"/>
  <Node type="add" in="W2x2,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## 14. set_id 2990 — fast new-data part (OKX-side gap z + Hyperliquid share z, decay 24|36) plus slow liquidati…

- **Nơi chạy:** BitMeta meta `af-pure-stack-1` (pure alpha), idea17 (select17), set 0
- **Ngày bắt đầu:** mặc định (2021-01-01) · bar 1h
- **Tham số của set:** `{"ghd.window": "24", "lm.window": "12", "Su.in": "X21"}`
- **Câu mô tả (idea sentence):** Binance perp richness against OKX spot and perp volume moving to Hyperliquid pick where leveraged buyers crowd, and coins whose recent liquidations were mostly forced long exits tend to rebound; each part is smoothed at its own speed and the two are summed.
- **Corr pool:** 0.65

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.67 | 0.14 | 52.84 | 195.25 | 12.02 | 7.43 | 54 | 53 |
| semiOS | 1.72 | 0.09 | 17.12 | 174.3 | 9.04 | 2.69 | 142 | 141 |
| Total | 2.48 | 0.13 | 40.83 | 188.27 | 12.02 | 5.84 | 83 | 82 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 2.48 | 5.54 | 2.1 | 2.1 | 1.91 | 1.53 |
| ir | 0.13 | 0.29 | 0.11 | 0.11 | 0.1 | 0.08 |

XML của đúng set này (`<Nodes>` dán vào ô idea của meta pure alpha):

```xml
<Nodes>
  <Node type="load_data_resample" in="okx_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="g"/>
  <Node type="rolling_mean" in="g" window="6" out="gm"/>
  <Node type="rolling_zscore" in="gm" window="168" out="gz"/>
  <Node type="universe" in="gz" universeId="MinCap20MVol2M_NF10" out="gu"/>
  <Node type="csznormalize" in="gu" out="Cg"/>
  <Node type="fillna" in="Cg" value="0" out="G"/>
  <Node type="load_data_resample" in="hyperliquid_usdm_usdc_volume_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="hv"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_quantity_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="bq"/>
  <Node type="rolling_mean" in="hv" window="24" out="hm"/>
  <Node type="rolling_mean" in="bq" window="24" out="bm"/>
  <Node type="div" in="hm,bm" out="sh"/>
  <Node type="rolling_zscore" in="sh" window="336" out="hz"/>
  <Node type="universe" in="hz" universeId="MinCap20MVol2M_NF10" out="hu"/>
  <Node type="csznormalize" in="hu" out="Ch"/>
  <Node type="fillna" in="Ch" value="0" out="H"/>
  <Node type="add" in="G,H" out="GH"/>
  <Node type="rolling_decay" in="GH" window="24" out="ghd"/>
  <Node type="universe" in="ghd" universeId="MinCap20MVol2M_NF10" out="ghu"/>
  <Node type="csznormalize" in="ghu" out="Fz"/>
  <Node type="fillna" in="Fz" value="0" out="F"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="rolling_decay" in="Q" window="108" out="qd"/>
  <Node type="universe" in="qd" universeId="MinCap20MVol2M_NF10" out="qdu"/>
  <Node type="csznormalize" in="qdu" out="Qz"/>
  <Node type="fillna" in="Qz" value="0" out="S"/>
  <Node type="add" in="F,F" out="F2"/>
  <Node type="add" in="S,S" out="S2"/>
  <Node type="add" in="F2,S" out="X21"/>
  <Node type="add" in="F,S" out="X11"/>
  <Node type="add" in="F,S2" out="X12"/>
  <Node type="universe" in="X21" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## 15. set_id 3058 — decorrelate 3039 from set 2119 - OKX-side gap part plus slow long-liquidation-notional leg…

- **Nơi chạy:** BitMeta meta `af-pure-stack-1` (pure alpha), idea24 (select24), set 0
- **Ngày bắt đầu:** mặc định (2021-01-01) · bar 1h
- **Tham số của set:** `{"lm.window": "12", "Su.in": "FLS"}`
- **Câu mô tả (idea sentence):** Binance perp richness against OKX spot picks where leveraged buyers crowd, heavy long liquidations mark coins whose longs are still being flushed, and a tilt of recent liquidations toward forced long exits marks coins likely to rebound; each part is smoothed at its own speed and the three are summed.
- **Corr pool:** 0.62

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.67 | 0.14 | 49.47 | 128.81 | 14.09 | 10.57 | 56 | 47 |
| semiOS | 2.29 | 0.12 | 28.7 | 108.64 | 5.33 | 7.24 | 141 | 111 |
| Total | 2.48 | 0.13 | 42.4 | 122.09 | 14.09 | 9.43 | 84 | 68 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 1.72 | 5.16 | 2.48 | 2.87 | 2.48 | 2.29 |
| ir | 0.09 | 0.27 | 0.13 | 0.15 | 0.13 | 0.12 |

XML của đúng set này (`<Nodes>` dán vào ô idea của meta pure alpha):

```xml
<Nodes>
  <Node type="load_data_resample" in="okx_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="g"/>
  <Node type="rolling_mean" in="g" window="6" out="gm"/>
  <Node type="rolling_zscore" in="gm" window="168" out="gz"/>
  <Node type="universe" in="gz" universeId="MinCap20MVol2M_NF10" out="gu"/>
  <Node type="csznormalize" in="gu" out="Cg"/>
  <Node type="fillna" in="Cg" value="0" out="G"/>
  <Node type="rolling_decay" in="G" window="24" out="ghd"/>
  <Node type="universe" in="ghd" universeId="MinCap20MVol2M_NF10" out="ghu"/>
  <Node type="csznormalize" in="ghu" out="Fz"/>
  <Node type="fillna" in="Fz" value="0" out="F"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_long_notional" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="l"/>
  <Node type="fillna" in="l" value="0" out="l0"/>
  <Node type="rolling_mean" in="l0" window="48" out="lnm"/>
  <Node type="universe" in="lnm" universeId="MinCap20MVol2M_NF10" out="lnu"/>
  <Node type="csrank" in="lnu" out="R"/>
  <Node type="csznormalize" in="R" out="Cln"/>
  <Node type="flip" in="Cln" out="ClnN"/>
  <Node type="fillna" in="ClnN" value="0" out="Ln"/>
  <Node type="rolling_decay" in="Ln" window="162" out="lnd"/>
  <Node type="universe" in="lnd" universeId="MinCap20MVol2M_NF10" out="lndu"/>
  <Node type="csznormalize" in="lndu" out="Lz"/>
  <Node type="fillna" in="Lz" value="0" out="L"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="rolling_decay" in="Q" window="243" out="qd"/>
  <Node type="universe" in="qd" universeId="MinCap20MVol2M_NF10" out="qdu"/>
  <Node type="csznormalize" in="qdu" out="Qz"/>
  <Node type="fillna" in="Qz" value="0" out="S"/>
  <Node type="add" in="F,L" out="FL"/>
  <Node type="add" in="FL,S" out="FLS"/>
  <Node type="add" in="FLS,F" out="F2LS"/>
  <Node type="add" in="FLS,S" out="FLS2"/>
  <Node type="universe" in="FLS" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## 16. set_id 3223 — robustness neighbours of set 3219 (Q2RUUF, pool 0.293) - volume window 6|9|12, reversal de…

- **Nơi chạy:** BitMeta meta `af-pure-ix-9` (pure alpha), idea3 (select3), set 0
- **Ngày bắt đầu:** mặc định (2021-01-01) · bar 1h
- **Tham số của set:** `{"vs.window": "6", "Qd.window": "108", "Rd.window": "16"}`
- **Câu mô tả (idea sentence):** The supply-heavy quiet-reversal book is diluted toward data the pool does not trade, and a fourth leg (funding crowding on Binance relative to OKX, or concentrated top-trader positioning) adds its own return.
- **Corr pool:** 0.30

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 47.75 | 245.73 | 17.67 | 5.5 | 60 | 48 |
| semiOS | 3.44 | 0.18 | 61.08 | 275.54 | 9.67 | 6.04 | 143 | 121 |
| Total | 2.29 | 0.12 | 52.1 | 255.67 | 17.67 | 5.67 | 87 | 72 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 3.06 | 2.87 | 0.76 | 1.72 | 2.87 | 5.16 |
| ir | 0.16 | 0.15 | 0.04 | 0.09 | 0.15 | 0.27 |

XML của đúng set này (`<Nodes>` dán vào ô idea của meta pure alpha):

```xml
<Nodes>
  <Node type="load_data_resample" in="quote_asset_volume_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="qv"/>
  <Node type="rolling_mean" in="qv" window="6" out="vs"/>
  <Node type="rolling_mean" in="qv" window="168" out="vl"/>
  <Node type="div" in="vl,vs" out="vr"/>
  <Node type="universe" in="vr" universeId="MinCap20MVol2M_NF10" out="vru"/>
  <Node type="csrank" in="vru" out="W"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="mul" in="ClN,W" out="q0"/>
  <Node type="universe" in="q0" universeId="MinCap20MVol2M_NF10" out="q0u"/>
  <Node type="csznormalize" in="q0u" out="q0z"/>
  <Node type="fillna" in="q0z" value="0" out="Q"/>
  <Node type="load_data_resample" in="MarketCap.circulating_supply" intervalTime="86400000" window="1" resample_type="resample_last_valid" delay="1" out="cs"/>
  <Node type="rolling_delta" in="cs" window="720" out="dcs"/>
  <Node type="div" in="dcs,cs" out="g"/>
  <Node type="flip" in="g" out="gN"/>
  <Node type="universe" in="gN" universeId="MinCap20MVol2M_NF10" out="gNu"/>
  <Node type="csznormalize" in="gNu" out="gNz"/>
  <Node type="fillna" in="gNz" value="0" out="Us"/>
  <Node type="load_data_resample" in="okx_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fo"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fb"/>
  <Node type="flip" in="fo" out="foN"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="pct_change" in="px" window="6" out="rt"/>
  <Node type="flip" in="rt" out="rtN"/>
  <Node type="universe" in="rtN" universeId="MinCap20MVol2M_NF10" out="rtu"/>
  <Node type="csznormalize" in="rtu" out="Cr"/>
  <Node type="mul" in="Cr,W" out="r0"/>
  <Node type="universe" in="r0" universeId="MinCap20MVol2M_NF10" out="r0u"/>
  <Node type="csznormalize" in="r0u" out="r0z"/>
  <Node type="fillna" in="r0z" value="0" out="R"/>
  <Node type="rolling_decay" in="Q" window="108" out="Qd"/>
  <Node type="universe" in="Qd" universeId="MinCap20MVol2M_NF10" out="Qdu"/>
  <Node type="csznormalize" in="Qdu" out="Qdz"/>
  <Node type="fillna" in="Qdz" value="0" out="Qs"/>
  <Node type="rolling_decay" in="R" window="16" out="Rd"/>
  <Node type="universe" in="Rd" universeId="MinCap20MVol2M_NF10" out="Rdu"/>
  <Node type="csznormalize" in="Rdu" out="Rdz"/>
  <Node type="fillna" in="Rdz" value="0" out="Rs"/>
  <Node type="add" in="Qs,Rs" out="QR"/>
  <Node type="add" in="QR,Us" out="QRU"/>
  <Node type="add" in="QRU,Qs" out="Q2RU"/>
  <Node type="add" in="Q2RU,Us" out="Q2RUU"/>
  <Node type="add" in="Q2RU,Rs" out="Q2R2U"/>
  <Node type="add" in="Q2R2U,Us" out="Q2R2UU"/>
  <Node type="add" in="Q2R2U,Qs" out="Q3R2U"/>
  <Node type="add" in="Q3R2U,Us" out="Q3R2UU"/>
  <Node type="add" in="Q2RUU,Us" out="Q2RU3"/>
  <Node type="add" in="fb,foN" out="fd"/>
  <Node type="rolling_mean" in="fd" window="16" out="fm"/>
  <Node type="rolling_zscore" in="fm" window="168" out="zf"/>
  <Node type="universe" in="zf" universeId="MinCap20MVol2M_NF10" out="zfu"/>
  <Node type="csznormalize" in="zfu" out="zfz"/>
  <Node type="fillna" in="zfz" value="0" out="F"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.top_long_short_account.long_short_ratio_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="wa"/>
  <Node type="rolling_mean" in="wa" window="24" out="wam"/>
  <Node type="universe" in="wam" universeId="MinCap20MVol2M_NF10" out="wau"/>
  <Node type="csznormalize" in="wau" out="waz"/>
  <Node type="flip" in="waz" out="wazN"/>
  <Node type="fillna" in="wazN" value="0" out="Wh"/>
  <Node type="add" in="Q2RUU,F" out="Q2RUUF"/>
  <Node type="add" in="Q2RUU,Wh" out="Q2RUUW"/>
  <Node type="add" in="Q2RU,F" out="Q2RUF"/>
  <Node type="add" in="Q2RUF,Wh" out="Q2RUFW"/>
  <Node type="add" in="Q2RUUF,Wh" out="Q2RUUFW"/>
  <Node type="universe" in="Q2RUUF" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```
