# Pure alpha candidates (2026-11-30 14:03)

Every set below passed the criteria in purealpha.yaml. Nothing has been submitted. purealpha never submits: submit on the BitMeta web page (meta, idea and set shown below).

## set_id 317 · bitmeta · af-pure-delta-2 select6 · set 0
- Title: 4h bar - sets 303 and 307 (OKX spot gap + liquidation reversal) + KuCoin spot gap (2025 IR 0.09), all csznormalize + fillna 0, liq 18|27, decay 8|10, liq x1|x2
- Sentence: When spot buyers on OKX and KuCoin pay above Binance perpetuals, or a coin was just dumped by forced long liquidations, the price is set to recover; long those coins and short the ones where perps run rich.
- Params: `{"lm.window": "18", "s.in": "AK,Q", "sd.window": "8"}`
- Pool corr: 0.45888821558877174  ·  mine: 0.7771046444979962

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 36.7 | 179.25 | 31.62 | 5.48 | 51.0 | 52.0 |
| semiOS | 1.34 | 0.07 | 14.07 | 207.81 | 6.06 | 1.84 | 131.0 | 127.0 |
| Total | 2.1 | 0.11 | 29.12 | 188.79 | 31.62 | 4.26 | 77.0 | 77.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 0.19 | 0.01 | 5.84 | 148.48 | 31.62 | 1.08 |
| 2022 | 5.54 | 0.29 | 60.93 | 170.86 | 4.17 | 9.77 |
| 2023 | 4.01 | 0.21 | 35.27 | 203.33 | 5.08 | 4.75 |
| 2024 | 2.48 | 0.13 | 44.55 | 194.37 | 8.62 | 6.28 |
| 2025 | 1.34 | 0.07 | 10.48 | 203.23 | 6.06 | 1.41 |
| 2026 | 1.72 | 0.09 | 17.68 | 212.48 | 5.66 | 2.28 |
| IS | 2.29 | 0.12 | 36.7 | 179.25 | 31.62 | 5.48 |
| semiOS | 1.34 | 0.07 | 14.07 | 207.81 | 6.06 | 1.84 |
| Total | 2.1 | 0.11 | 29.12 | 188.79 | 31.62 | 4.26 |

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
  <Node type="rolling_mean" in="li" window="18|27" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="Q,Q" out="Q2"/>
  <Node type="add" in="A,K" out="AK"/>
  <Node type="add" in="AK,Q|AK,Q2" out="s"/>
  <Node type="rolling_decay" in="s" window="8|10" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 374 · bitmeta · af-pure-liq-3 select6 · set 3
- Title: 1h bar - sets 356 and 357 (pass all but 2025 IR 0.04) with the liquidation leg x1|x2 over 12|24 h, decay 12|18
- Sentence: When Binance perpetuals trade rich against OKX spot, the premium widens and the coin rallies on a volume surge, late leveraged buyers have crowded in, while coins just hit by long liquidations were dumped too far; trade both reversals.
- Params: `{"lm.window": "12", "s.in": "BVG,Q2", "sd.window": "18"}`
- Pool corr: 0.5405246398948962  ·  mine: 0.9614922740345974

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 56.89 | 273.03 | 22.13 | 5.68 | 54.0 | 52.0 |
| semiOS | 1.34 | 0.07 | 16.1 | 269.3 | 7.54 | 1.64 | 130.0 | 127.0 |
| Total | 2.1 | 0.11 | 43.17 | 271.8 | 22.13 | 4.32 | 79.0 | 77.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.48 | 0.13 | 98.37 | 269.81 | 22.13 | 9.99 |
| 2022 | 6.5 | 0.34 | 80.46 | 285.13 | 3.75 | 7.73 |
| 2023 | 3.44 | 0.18 | 34.41 | 267.21 | 4.77 | 3.53 |
| 2024 | 0.57 | 0.03 | 13.66 | 269.98 | 15.69 | 1.39 |
| 2025 | 1.15 | 0.06 | 13.01 | 269.93 | 7.54 | 1.32 |
| 2026 | 1.53 | 0.08 | 19.12 | 268.71 | 6.69 | 1.95 |
| IS | 2.48 | 0.13 | 56.89 | 273.03 | 22.13 | 5.68 |
| semiOS | 1.34 | 0.07 | 16.1 | 269.3 | 7.54 | 1.64 |
| Total | 2.1 | 0.11 | 43.17 | 271.8 | 22.13 | 4.32 |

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
  <Node type="rolling_mean" in="li" window="12|24" out="lm"/>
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
  <Node type="add" in="BVG,Q|BVG,Q2" out="s"/>
  <Node type="rolling_decay" in="s" window="12|18" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 377 · bitmeta · af-pure-liq-3 select6 · set 6
- Title: 1h bar - sets 356 and 357 (pass all but 2025 IR 0.04) with the liquidation leg x1|x2 over 12|24 h, decay 12|18
- Sentence: When Binance perpetuals trade rich against OKX spot, the premium widens and the coin rallies on a volume surge, late leveraged buyers have crowded in, while coins just hit by long liquidations were dumped too far; trade both reversals.
- Params: `{"lm.window": "24", "s.in": "BVG,Q2", "sd.window": "12"}`
- Pool corr: 0.5423270365483693  ·  mine: 0.9916996062730115

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 54.95 | 325.6 | 17.38 | 4.61 | 54.0 | 52.0 |
| semiOS | 1.34 | 0.07 | 16.55 | 323.53 | 7.34 | 1.4 | 131.0 | 127.0 |
| Total | 2.29 | 0.12 | 42.04 | 324.92 | 17.38 | 3.53 | 80.0 | 77.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.87 | 0.15 | 97.3 | 318.56 | 12.6 | 8.37 |
| 2022 | 6.5 | 0.34 | 82.6 | 337.51 | 3.98 | 6.71 |
| 2023 | 3.44 | 0.18 | 34.92 | 326.98 | 3.97 | 2.93 |
| 2024 | 0.19 | 0.01 | 4.41 | 319.39 | 17.38 | 0.38 |
| 2025 | 1.15 | 0.06 | 13.24 | 323.73 | 7.34 | 1.12 |
| 2026 | 1.53 | 0.08 | 19.78 | 323.36 | 6.79 | 1.68 |
| IS | 2.48 | 0.13 | 54.95 | 325.6 | 17.38 | 4.61 |
| semiOS | 1.34 | 0.07 | 16.55 | 323.53 | 7.34 | 1.4 |
| Total | 2.29 | 0.12 | 42.04 | 324.92 | 17.38 | 3.53 |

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
  <Node type="rolling_mean" in="li" window="12|24" out="lm"/>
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
  <Node type="add" in="BVG,Q|BVG,Q2" out="s"/>
  <Node type="rolling_decay" in="s" window="12|18" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 378 · bitmeta · af-pure-liq-3 select6 · set 7
- Title: 1h bar - sets 356 and 357 (pass all but 2025 IR 0.04) with the liquidation leg x1|x2 over 12|24 h, decay 12|18
- Sentence: When Binance perpetuals trade rich against OKX spot, the premium widens and the coin rallies on a volume surge, late leveraged buyers have crowded in, while coins just hit by long liquidations were dumped too far; trade both reversals.
- Params: `{"lm.window": "24", "s.in": "BVG,Q2", "sd.window": "18"}`
- Pool corr: 0.5496152012556971  ·  mine: 0.974825680511551

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 55.76 | 262.15 | 15.69 | 5.81 | 54.0 | 52.0 |
| semiOS | 1.15 | 0.06 | 15.12 | 261.36 | 8.13 | 1.58 | 130.0 | 127.0 |
| Total | 2.1 | 0.11 | 42.1 | 261.89 | 15.69 | 4.39 | 79.0 | 77.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.67 | 0.14 | 104.32 | 258.33 | 15.1 | 11.06 |
| 2022 | 6.11 | 0.32 | 77.31 | 270.77 | 3.71 | 7.82 |
| 2023 | 3.06 | 0.16 | 31.01 | 260.19 | 4.24 | 3.27 |
| 2024 | 0.38 | 0.02 | 9.78 | 259.32 | 15.69 | 1.03 |
| 2025 | 1.15 | 0.06 | 12.98 | 260.32 | 8.13 | 1.37 |
| 2026 | 1.34 | 0.07 | 17.18 | 262.42 | 6.77 | 1.79 |
| IS | 2.29 | 0.12 | 55.76 | 262.15 | 15.69 | 5.81 |
| semiOS | 1.15 | 0.06 | 15.12 | 261.36 | 8.13 | 1.58 |
| Total | 2.1 | 0.11 | 42.1 | 261.89 | 15.69 | 4.39 |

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
  <Node type="rolling_mean" in="li" window="12|24" out="lm"/>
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
  <Node type="add" in="BVG,Q|BVG,Q2" out="s"/>
  <Node type="rolling_decay" in="s" window="12|18" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 390 · bitmeta · af-pure-cdc-1 select3 · set 5
- Title: 1h bar - Crypto.com spot gap z 1 week + liquidation reversal x1|x2 (12 h), csznormalize + fillna 0, decay 12|18|24
- Sentence: When spot buyers on Crypto.com pay above Binance perpetuals, or a coin was just dumped by forced long liquidations, the price is set to recover; long those coins and short the ones whose spot trades cheap against the perp.
- Params: `{"s.in": "C,Q2", "sd.window": "24"}`
- Pool corr: 0.2371536458654678  ·  mine: 0.36095188275993517
- IR estimated from pnl curve: 0.1381

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 43.64 | 296.94 | 30.19 | 4.17 | 49.0 | 47.0 |
| semiOS | 2.67 | 0.14 | 60.84 | 315.5 | 22.05 | 5.27 | 132.0 | 112.0 |
| Total | 1.91 | 0.1 | 49.14 | 303.15 | 30.19 | 4.52 | 77.0 | 69.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.48 | 0.13 | 91.56 | 276.22 | 23.58 | 9.08 |
| 2022 | 0.76 | 0.04 | 18.68 | 307.41 | 30.19 | 1.66 |
| 2023 | 2.1 | 0.11 | 24.23 | 321.97 | 11.79 | 2.06 |
| 2024 | 2.29 | 0.12 | 39.11 | 282.25 | 7.28 | 3.8 |
| 2025 | 2.87 | 0.15 | 53.14 | 310.68 | 6.71 | 4.69 |
| 2026 | 2.48 | 0.13 | 68.11 | 320.37 | 19.41 | 5.82 |
| IS | 1.72 | 0.09 | 43.64 | 296.94 | 30.19 | 4.17 |
| semiOS | 2.67 | 0.14 | 60.84 | 315.5 | 22.05 | 5.27 |
| Total | 1.91 | 0.1 | 49.14 | 303.15 | 30.19 | 4.52 |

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
  <Node type="add" in="C,Q|C,Q2" out="s"/>
  <Node type="rolling_decay" in="s" window="12|18|24" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 391 · bitmeta · af-pure-cdc-1 select4 · set 0
- Title: 1h bar - set 390 recipe on KuCoin (spot over Binance perp z 1 week) + liquidation x1|x2 (12 h), csznormalize + fillna 0, decay 18|24
- Sentence: When spot buyers on KuCoin pay above Binance perpetuals, or a coin was just dumped by forced long liquidations, the price is set to recover; long those coins and short the ones whose spot trades cheap against the perp.
- Params: `{"s.in": "C,Q", "sd.window": "18"}`
- Pool corr: 0.4567659452594364  ·  mine: 0.6759000172432612

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.67 | 0.14 | 62.33 | 412.33 | 27.93 | 4.36 | 48.0 | 46.0 |
| semiOS | 2.67 | 0.14 | 27.59 | 426.16 | 10.54 | 1.77 | 154.0 | 123.0 |
| Total | 2.48 | 0.13 | 50.61 | 416.97 | 27.93 | 3.49 | 84.0 | 72.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.29 | 0.12 | 89.65 | 327.96 | 27.93 | 7.49 |
| 2022 | 2.48 | 0.13 | 50.2 | 418.5 | 18.36 | 3.29 |
| 2023 | 4.78 | 0.25 | 51.22 | 464.08 | 2.86 | 3.02 |
| 2024 | 2.87 | 0.15 | 57.44 | 438.94 | 7.58 | 3.59 |
| 2025 | 3.06 | 0.16 | 36.94 | 429.88 | 4.51 | 2.35 |
| 2026 | 1.34 | 0.07 | 18.18 | 422.48 | 10.54 | 1.18 |
| IS | 2.67 | 0.14 | 62.33 | 412.33 | 27.93 | 4.36 |
| semiOS | 2.67 | 0.14 | 27.59 | 426.16 | 10.54 | 1.77 |
| Total | 2.48 | 0.13 | 50.61 | 416.97 | 27.93 | 3.49 |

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
  <Node type="add" in="C,Q|C,Q2" out="s"/>
  <Node type="rolling_decay" in="s" window="18|24" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 392 · bitmeta · af-pure-cdc-1 select4 · set 1
- Title: 1h bar - set 390 recipe on KuCoin (spot over Binance perp z 1 week) + liquidation x1|x2 (12 h), csznormalize + fillna 0, decay 18|24
- Sentence: When spot buyers on KuCoin pay above Binance perpetuals, or a coin was just dumped by forced long liquidations, the price is set to recover; long those coins and short the ones whose spot trades cheap against the perp.
- Params: `{"s.in": "C,Q", "sd.window": "24"}`
- Pool corr: 0.4793009523939998  ·  mine: 0.6669277616310838

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.67 | 0.14 | 60.86 | 340.56 | 23.58 | 5.15 | 50.0 | 47.0 |
| semiOS | 2.48 | 0.13 | 26.53 | 349.6 | 10.21 | 2.08 | 156.0 | 122.0 |
| Total | 2.48 | 0.13 | 49.26 | 343.6 | 23.58 | 4.11 | 85.0 | 72.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.48 | 0.13 | 91.56 | 276.22 | 23.58 | 9.08 |
| 2022 | 2.48 | 0.13 | 48.48 | 344.93 | 16.18 | 3.85 |
| 2023 | 4.39 | 0.23 | 46.27 | 378.87 | 3.04 | 3.35 |
| 2024 | 2.87 | 0.15 | 56.22 | 362.35 | 7.19 | 4.25 |
| 2025 | 3.06 | 0.16 | 36.57 | 352.48 | 3.82 | 2.84 |
| 2026 | 1.34 | 0.07 | 16.45 | 346.76 | 10.21 | 1.3 |
| IS | 2.67 | 0.14 | 60.86 | 340.56 | 23.58 | 5.15 |
| semiOS | 2.48 | 0.13 | 26.53 | 349.6 | 10.21 | 2.08 |
| Total | 2.48 | 0.13 | 49.26 | 343.6 | 23.58 | 4.11 |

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
  <Node type="add" in="C,Q|C,Q2" out="s"/>
  <Node type="rolling_decay" in="s" window="18|24" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 393 · bitmeta · af-pure-cdc-1 select4 · set 2
- Title: 1h bar - set 390 recipe on KuCoin (spot over Binance perp z 1 week) + liquidation x1|x2 (12 h), csznormalize + fillna 0, decay 18|24
- Sentence: When spot buyers on KuCoin pay above Binance perpetuals, or a coin was just dumped by forced long liquidations, the price is set to recover; long those coins and short the ones whose spot trades cheap against the perp.
- Params: `{"s.in": "C,Q2", "sd.window": "18"}`
- Pool corr: 0.32992640658782874  ·  mine: 0.7847490717023698

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 60.66 | 401.31 | 27.93 | 4.34 | 48.0 | 46.0 |
| semiOS | 3.06 | 0.16 | 38.36 | 411.46 | 12.96 | 2.55 | 153.0 | 125.0 |
| Total | 2.48 | 0.13 | 53.05 | 404.71 | 27.93 | 3.73 | 83.0 | 72.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.29 | 0.12 | 89.65 | 327.96 | 27.93 | 7.49 |
| 2022 | 2.29 | 0.12 | 46.34 | 407.46 | 18.63 | 3.12 |
| 2023 | 4.2 | 0.22 | 50.07 | 453.51 | 4.4 | 3.02 |
| 2024 | 2.67 | 0.14 | 55.7 | 416.38 | 10.23 | 3.66 |
| 2025 | 3.44 | 0.18 | 47.18 | 412.59 | 3.92 | 3.13 |
| 2026 | 1.91 | 0.1 | 29.38 | 410.36 | 12.96 | 1.96 |
| IS | 2.48 | 0.13 | 60.66 | 401.31 | 27.93 | 4.34 |
| semiOS | 3.06 | 0.16 | 38.36 | 411.46 | 12.96 | 2.55 |
| Total | 2.48 | 0.13 | 53.05 | 404.71 | 27.93 | 3.73 |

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
  <Node type="add" in="C,Q|C,Q2" out="s"/>
  <Node type="rolling_decay" in="s" window="18|24" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 394 · bitmeta · af-pure-cdc-1 select4 · set 3
- Title: 1h bar - set 390 recipe on KuCoin (spot over Binance perp z 1 week) + liquidation x1|x2 (12 h), csznormalize + fillna 0, decay 18|24
- Sentence: When spot buyers on KuCoin pay above Binance perpetuals, or a coin was just dumped by forced long liquidations, the price is set to recover; long those coins and short the ones whose spot trades cheap against the perp.
- Params: `{"s.in": "C,Q2", "sd.window": "24"}`
- Pool corr: 0.3484956297613332  ·  mine: 0.7746267867073064

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 59.34 | 331.84 | 23.58 | 5.13 | 50.0 | 47.0 |
| semiOS | 2.87 | 0.15 | 37.73 | 338.01 | 12.61 | 3.06 | 156.0 | 125.0 |
| Total | 2.48 | 0.13 | 51.95 | 333.92 | 23.58 | 4.42 | 85.0 | 73.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.48 | 0.13 | 91.56 | 276.22 | 23.58 | 9.08 |
| 2022 | 2.29 | 0.12 | 45.24 | 335.78 | 16.5 | 3.69 |
| 2023 | 3.82 | 0.2 | 44.54 | 370.87 | 4.62 | 3.29 |
| 2024 | 2.67 | 0.14 | 55.07 | 344.59 | 10.51 | 4.38 |
| 2025 | 3.44 | 0.18 | 46.62 | 338.79 | 3.8 | 3.77 |
| 2026 | 1.91 | 0.1 | 28.68 | 337.27 | 12.61 | 2.33 |
| IS | 2.48 | 0.13 | 59.34 | 331.84 | 23.58 | 5.13 |
| semiOS | 2.87 | 0.15 | 37.73 | 338.01 | 12.61 | 3.06 |
| Total | 2.48 | 0.13 | 51.95 | 333.92 | 23.58 | 4.42 |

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
  <Node type="add" in="C,Q|C,Q2" out="s"/>
  <Node type="rolling_decay" in="s" window="18|24" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 396 · bitmeta · af-pure-cdc-1 select5 · set 1
- Title: 1h bar - set 390 recipe on the Binance-side gap against XT or LBank spot (flipped) + liquidation x2 (12 h), csznormalize + fillna 0, decay 18|24
- Sentence: When Binance perpetuals trade rich against XT or LBank spot compared with their usual gap, or a coin was just dumped by long liquidations, the leveraged side is wrong; short the rich perps and long the liquidated coins.
- Params: `{"gx.in": "binance_usdm_usdt_xt_spot_usdt.delta_mean_5m", "sd.window": "24"}`
- Pool corr: 0.3124378427309844  ·  mine: 0.6665921316737663

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 40.95 | 320.18 | 31.05 | 3.52 | 52.0 | 47.0 |
| semiOS | 3.44 | 0.18 | 46.74 | 356.17 | 8.04 | 3.59 | 152.0 | 126.0 |
| Total | 2.29 | 0.12 | 42.7 | 332.2 | 31.05 | 3.52 | 85.0 | 73.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.34 | 0.07 | 47.6 | 290.27 | 31.05 | 4.49 |
| 2022 | 3.25 | 0.17 | 49.81 | 352.79 | 12.65 | 3.87 |
| 2023 | 2.67 | 0.14 | 34.98 | 317.29 | 4.11 | 3.02 |
| 2024 | 1.72 | 0.09 | 30.57 | 320.48 | 12.86 | 2.61 |
| 2025 | 3.44 | 0.18 | 43.13 | 347.38 | 3.64 | 3.4 |
| 2026 | 3.63 | 0.19 | 50.11 | 365.0 | 8.04 | 3.76 |
| IS | 2.1 | 0.11 | 40.95 | 320.18 | 31.05 | 3.52 |
| semiOS | 3.44 | 0.18 | 46.74 | 356.17 | 8.04 | 3.59 |
| Total | 2.29 | 0.12 | 42.7 | 332.2 | 31.05 | 3.52 |

```xml
<Nodes>
  <Node type="load_data_resample" in="binance_usdm_usdt_xt_spot_usdt.delta_mean_5m|binance_usdm_usdt_lbank_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gx"/>
  <Node type="rolling_zscore" in="gx" window="168" out="zx"/>
  <Node type="universe" in="zx" universeId="MinCap20MVol2M_NF10" out="zxu"/>
  <Node type="csznormalize" in="zxu" out="Cx"/>
  <Node type="flip" in="Cx" out="CxN"/>
  <Node type="fillna" in="CxN" value="0" out="C"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="Q,Q" out="Q2"/>
  <Node type="add" in="C,Q2" out="s"/>
  <Node type="rolling_decay" in="s" window="18|24" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 405 · bitmeta · af-pure-cdc-2 select3 · set 0
- Title: 1h bar - OKX spot over Binance perp (set 232 leg, z 1 week) x1|x2 + liquidation x1 (12 h), csznormalize + fillna 0, decay 18|24
- Sentence: When spot buyers on OKX pay above Binance perpetuals, or a coin was just dumped by forced long liquidations, the price is set to recover; long those coins and short the ones whose spot trades cheap against the perp.
- Params: `{"s.in": "A,Q", "sd.window": "18"}`
- Pool corr: 0.5336587454344222  ·  mine: 0.6071810943220473

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.25 | 0.17 | 61.76 | 391.68 | 23.43 | 4.33 | 52.0 | 48.0 |
| semiOS | 2.1 | 0.11 | 19.78 | 379.07 | 7.33 | 1.44 | 156.0 | 116.0 |
| Total | 2.87 | 0.15 | 47.61 | 387.49 | 23.43 | 3.35 | 87.0 | 71.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.48 | 0.13 | 72.59 | 361.9 | 23.43 | 5.5 |
| 2022 | 6.88 | 0.36 | 89.02 | 417.82 | 6.74 | 5.84 |
| 2023 | 3.82 | 0.2 | 43.64 | 423.7 | 6.28 | 2.82 |
| 2024 | 1.91 | 0.1 | 40.99 | 363.37 | 12.9 | 3.09 |
| 2025 | 2.67 | 0.14 | 25.46 | 370.29 | 5.18 | 1.88 |
| 2026 | 1.15 | 0.06 | 13.98 | 387.89 | 7.33 | 0.99 |
| IS | 3.25 | 0.17 | 61.76 | 391.68 | 23.43 | 4.33 |
| semiOS | 2.1 | 0.11 | 19.78 | 379.07 | 7.33 | 1.44 |
| Total | 2.87 | 0.15 | 47.61 | 387.49 | 23.43 | 3.35 |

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
  <Node type="add" in="A,Q|A2,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="18|24" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 411 · bitmeta · af-pure-cdc-2 select4 · set 2
- Title: 1h bar - XT Binance-side gap (set 400, IR 0.12, s×m 6.05) x1|x2 + liquidation x1, longer decay 36|48 for margin
- Sentence: When Binance perpetuals trade rich against a smaller venue's spot price compared with their usual gap, leveraged buyers are ahead of real demand; short the rich perps and long the coins trading cheap or just liquidated.
- Params: `{"s.in": "C,Q", "sd.window": "36"}`
- Pool corr: 0.41217889131327984  ·  mine: 0.9019388260920176

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 38.85 | 252.05 | 29.22 | 4.22 | 53.0 | 48.0 |
| semiOS | 3.25 | 0.17 | 38.26 | 280.14 | 6.31 | 3.74 | 153.0 | 120.0 |
| Total | 2.29 | 0.12 | 38.54 | 261.44 | 29.22 | 4.04 | 87.0 | 72.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.53 | 0.08 | 50.47 | 232.79 | 29.22 | 5.94 |
| 2022 | 3.82 | 0.2 | 51.14 | 284.33 | 8.97 | 4.93 |
| 2023 | 2.48 | 0.13 | 26.61 | 240.5 | 4.67 | 3.03 |
| 2024 | 1.53 | 0.08 | 26.61 | 250.72 | 9.23 | 2.91 |
| 2025 | 3.06 | 0.16 | 31.71 | 274.78 | 4.53 | 3.16 |
| 2026 | 3.63 | 0.19 | 44.68 | 285.53 | 6.31 | 4.29 |
| IS | 2.1 | 0.11 | 38.85 | 252.05 | 29.22 | 4.22 |
| semiOS | 3.25 | 0.17 | 38.26 | 280.14 | 6.31 | 3.74 |
| Total | 2.29 | 0.12 | 38.54 | 261.44 | 29.22 | 4.04 |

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
  <Node type="add" in="C2,Q|C,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 412 · bitmeta · af-pure-cdc-2 select4 · set 3
- Title: 1h bar - XT Binance-side gap (set 400, IR 0.12, s×m 6.05) x1|x2 + liquidation x1, longer decay 36|48 for margin
- Sentence: When Binance perpetuals trade rich against a smaller venue's spot price compared with their usual gap, leveraged buyers are ahead of real demand; short the rich perps and long the coins trading cheap or just liquidated.
- Params: `{"s.in": "C,Q", "sd.window": "48"}`
- Pool corr: 0.40582669229218954  ·  mine: 0.8550377426652169

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 36.1 | 205.83 | 25.35 | 4.81 | 55.0 | 48.0 |
| semiOS | 3.25 | 0.17 | 37.21 | 230.5 | 6.57 | 4.41 | 155.0 | 117.0 |
| Total | 2.1 | 0.11 | 36.38 | 214.08 | 25.35 | 4.66 | 88.0 | 71.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.53 | 0.08 | 46.71 | 186.65 | 25.35 | 6.86 |
| 2022 | 3.63 | 0.19 | 47.16 | 234.31 | 7.55 | 5.51 |
| 2023 | 2.1 | 0.11 | 21.63 | 197.36 | 4.52 | 3.0 |
| 2024 | 1.34 | 0.07 | 28.51 | 205.13 | 10.5 | 3.81 |
| 2025 | 3.06 | 0.16 | 31.13 | 225.66 | 5.34 | 3.78 |
| 2026 | 3.63 | 0.19 | 43.17 | 235.36 | 6.57 | 5.03 |
| IS | 1.91 | 0.1 | 36.1 | 205.83 | 25.35 | 4.81 |
| semiOS | 3.25 | 0.17 | 37.21 | 230.5 | 6.57 | 4.41 |
| Total | 2.1 | 0.11 | 36.38 | 214.08 | 25.35 | 4.66 |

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
  <Node type="add" in="C2,Q|C,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 489 · bitmeta · af-pure-gap-3 select3 · set 0
- Title: 1h bar - perp basis level against its own week (z 168 of the 6 h mean) both signs + liquidation x1, decay 24|36
- Sentence: A coin whose perpetual premium over its index sits far above its usual level is crowded with leveraged longs, one far below with shorts; rank the basis level with recent liquidations and trade against the crowded side.
- Params: `{"s.in": "Bn,Q", "sd.window": "24"}`
- Pool corr: 0.5390012314263656  ·  mine: 0.39217267968073505

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.87 | 0.15 | 46.96 | 251.04 | 22.67 | 5.04 | 52.0 | 55.0 |
| semiOS | 1.34 | 0.07 | 15.09 | 245.95 | 9.31 | 1.69 | 127.0 | 131.0 |
| Total | 2.48 | 0.13 | 36.24 | 249.36 | 22.67 | 3.91 | 77.0 | 80.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.34 | 0.07 | 37.27 | 241.21 | 22.67 | 4.23 |
| 2022 | 7.07 | 0.37 | 84.05 | 268.98 | 3.96 | 8.56 |
| 2023 | 3.25 | 0.17 | 31.51 | 247.2 | 5.88 | 3.49 |
| 2024 | 1.91 | 0.1 | 34.47 | 246.84 | 5.82 | 3.83 |
| 2025 | 1.15 | 0.06 | 10.37 | 250.48 | 9.31 | 1.13 |
| 2026 | 2.1 | 0.11 | 19.74 | 241.45 | 3.93 | 2.24 |
| IS | 2.87 | 0.15 | 46.96 | 251.04 | 22.67 | 5.04 |
| semiOS | 1.34 | 0.07 | 15.09 | 245.95 | 9.31 | 1.69 |
| Total | 2.48 | 0.13 | 36.24 | 249.36 | 22.67 | 3.91 |

**Risks:** semiOS much weaker than IS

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
  <Node type="add" in="Bn,Q|Bp,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="24|36" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 490 · bitmeta · af-pure-gap-3 select3 · set 1
- Title: 1h bar - perp basis level against its own week (z 168 of the 6 h mean) both signs + liquidation x1, decay 24|36
- Sentence: A coin whose perpetual premium over its index sits far above its usual level is crowded with leveraged longs, one far below with shorts; rank the basis level with recent liquidations and trade against the crowded side.
- Params: `{"s.in": "Bn,Q", "sd.window": "36"}`
- Pool corr: 0.560428657968121  ·  mine: 0.38986935453308064

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.67 | 0.14 | 46.24 | 197.0 | 25.75 | 6.34 | 52.0 | 54.0 |
| semiOS | 1.34 | 0.07 | 14.67 | 191.65 | 9.51 | 2.1 | 127.0 | 130.0 |
| Total | 2.48 | 0.13 | 35.62 | 195.23 | 25.75 | 4.92 | 77.0 | 80.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.72 | 0.09 | 47.5 | 193.5 | 25.75 | 6.73 |
| 2022 | 6.69 | 0.35 | 78.02 | 210.21 | 4.21 | 10.17 |
| 2023 | 2.48 | 0.13 | 23.4 | 191.64 | 5.75 | 3.35 |
| 2024 | 2.1 | 0.11 | 35.56 | 192.72 | 6.24 | 5.06 |
| 2025 | 1.15 | 0.06 | 11.54 | 194.89 | 9.51 | 1.62 |
| 2026 | 1.91 | 0.1 | 17.73 | 188.43 | 3.92 | 2.58 |
| IS | 2.67 | 0.14 | 46.24 | 197.0 | 25.75 | 6.34 |
| semiOS | 1.34 | 0.07 | 14.67 | 191.65 | 9.51 | 2.1 |
| Total | 2.48 | 0.13 | 35.62 | 195.23 | 25.75 | 4.92 |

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
  <Node type="add" in="Bn,Q|Bp,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="24|36" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 538 · bitmeta · af-pure-gap-4 select4 · set 0
- Title: 1h bar - KuCoin gap change (set 505, mrgn 10, IR 0.09) x1|x2 + basis level vs own week flipped (489 leg) + liquidation x1, decay 72|108
- Sentence: A coin whose spot premium over Binance perpetuals just widened while its perp basis sits below its usual level is being bought by spot holders, not leverage; long it, and short the coins where leverage is stretched.
- Params: `{"s.in": "D,BQ", "sd.window": "72"}`
- Pool corr: 0.6405654948482876  ·  mine: 0.5463730004077204

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 40.41 | 134.53 | 12.07 | 8.2 | 51.0 | 54.0 |
| semiOS | 1.53 | 0.08 | 12.96 | 132.93 | 6.03 | 2.66 | 126.0 | 130.0 |
| Total | 2.1 | 0.11 | 31.21 | 134.0 | 12.07 | 6.34 | 76.0 | 79.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.1 | 0.11 | 59.8 | 128.27 | 9.75 | 12.77 |
| 2022 | 5.54 | 0.29 | 64.41 | 143.35 | 4.11 | 12.31 |
| 2023 | 1.34 | 0.07 | 12.05 | 133.33 | 5.42 | 2.48 |
| 2024 | 1.34 | 0.07 | 25.13 | 133.18 | 12.07 | 5.17 |
| 2025 | 1.72 | 0.09 | 15.72 | 134.89 | 5.81 | 3.19 |
| 2026 | 1.15 | 0.06 | 10.16 | 130.98 | 6.03 | 2.13 |
| IS | 2.29 | 0.12 | 40.41 | 134.53 | 12.07 | 8.2 |
| semiOS | 1.53 | 0.08 | 12.96 | 132.93 | 6.03 | 2.66 |
| Total | 2.1 | 0.11 | 31.21 | 134.0 | 12.07 | 6.34 |

```xml
<Nodes>
  <Node type="load_data_resample" in="kucoin_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="g"/>
  <Node type="rolling_mean" in="g" window="6" out="gm"/>
  <Node type="rolling_delta" in="gm" window="24" out="dg"/>
  <Node type="universe" in="dg" universeId="MinCap20MVol2M_NF10" out="dgu"/>
  <Node type="csznormalize" in="dgu" out="cd"/>
  <Node type="fillna" in="cd" value="0" out="D"/>
  <Node type="add" in="D,D" out="D2"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_DerivativeTicker_5m.basis_bps" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="b"/>
  <Node type="rolling_mean" in="b" window="6" out="bm"/>
  <Node type="rolling_zscore" in="bm" window="168" out="zb"/>
  <Node type="universe" in="zb" universeId="MinCap20MVol2M_NF10" out="zbu"/>
  <Node type="csznormalize" in="zbu" out="cb"/>
  <Node type="flip" in="cb" out="fb"/>
  <Node type="fillna" in="fb" value="0" out="B"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="B,Q" out="BQ"/>
  <Node type="add" in="D,BQ|D2,BQ" out="s"/>
  <Node type="rolling_decay" in="s" window="72|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 594 · bitmeta · af-pure-usd-1 select4 · set 2
- Title: sweep of idea 117 set 5
- Sentence: When a coin trades at a premium on Coinbase or Bitfinex USD spot against Binance perpetuals compared with its usual gap, US and dollar buyers are leading the move; rank the dollar premium with recent liquidations and trade with it.
- Params: `{"pm.window": "4", "sd.window": "54"}`
- Pool corr: 0.37302441467442726  ·  mine: 0.6775799612148414
- IR estimated from pnl curve: 0.1280

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 37.14 | 194.2 | 16.03 | 5.38 | 51.0 | 49.0 |
| semiOS | 2.29 | 0.12 | 55.04 | 168.84 | 20.2 | 8.98 | 136.0 | 139.0 |
| Total | 1.91 | 0.1 | 43.05 | 185.74 | 20.2 | 6.57 | 79.0 | 79.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.67 | 0.14 | 80.43 | 182.07 | 11.75 | 12.1 |
| 2022 | 3.44 | 0.18 | 46.8 | 202.67 | 10.2 | 6.33 |
| 2023 | 0.19 | 0.01 | 1.45 | 202.37 | 10.97 | 0.2 |
| 2024 | 0.96 | 0.05 | 20.02 | 189.6 | 16.03 | 2.89 |
| 2025 | 2.67 | 0.14 | 63.09 | 163.32 | 12.14 | 10.58 |
| 2026 | 1.53 | 0.08 | 46.53 | 174.38 | 15.8 | 7.31 |
| IS | 1.72 | 0.09 | 37.14 | 194.2 | 16.03 | 5.38 |
| semiOS | 2.29 | 0.12 | 55.04 | 168.84 | 20.2 | 8.98 |
| Total | 1.91 | 0.1 | 43.05 | 185.74 | 20.2 | 6.57 |

```xml
<Nodes>
  <Node type="load_data_resample" in="bitfinex_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="div" in="cu,px" out="pr"/>
  <Node type="rolling_mean" in="pr" window="4|6|9" out="pm"/>
  <Node type="rolling_zscore" in="pm" window="168" out="zp"/>
  <Node type="universe" in="zp" universeId="MinCap20MVol2M_NF10" out="zpu"/>
  <Node type="csznormalize" in="zpu" out="Cp"/>
  <Node type="flip" in="Cp" out="CpN"/>
  <Node type="fillna" in="Cp" value="0" out="Pp"/>
  <Node type="fillna" in="CpN" value="0" out="Pn"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="Pp,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="24|36|54" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 597 · bitmeta · af-pure-usd-1 select4 · set 5
- Title: sweep of idea 117 set 5
- Sentence: When a coin trades at a premium on Coinbase or Bitfinex USD spot against Binance perpetuals compared with its usual gap, US and dollar buyers are leading the move; rank the dollar premium with recent liquidations and trade with it.
- Params: `{"pm.window": "6", "sd.window": "54"}`
- Pool corr: 0.37653679564118625  ·  mine: 0.6766673579749684
- IR estimated from pnl curve: 0.1314

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 37.69 | 177.47 | 14.16 | 5.9 | 51.0 | 50.0 |
| semiOS | 2.29 | 0.12 | 53.72 | 164.6 | 19.48 | 9.0 | 136.0 | 139.0 |
| Total | 1.91 | 0.1 | 42.99 | 173.17 | 19.48 | 6.92 | 79.0 | 79.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.87 | 0.15 | 82.53 | 170.56 | 11.41 | 13.26 |
| 2022 | 3.63 | 0.19 | 47.35 | 183.37 | 10.67 | 7.07 |
| 2023 | 0.19 | 0.01 | 1.26 | 181.69 | 13.05 | 0.19 |
| 2024 | 0.96 | 0.05 | 19.78 | 174.2 | 14.16 | 3.11 |
| 2025 | 2.67 | 0.14 | 63.81 | 160.32 | 11.98 | 10.9 |
| 2026 | 1.53 | 0.08 | 43.2 | 168.89 | 14.87 | 7.01 |
| IS | 1.72 | 0.09 | 37.69 | 177.47 | 14.16 | 5.9 |
| semiOS | 2.29 | 0.12 | 53.72 | 164.6 | 19.48 | 9.0 |
| Total | 1.91 | 0.1 | 42.99 | 173.17 | 19.48 | 6.92 |

```xml
<Nodes>
  <Node type="load_data_resample" in="bitfinex_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="div" in="cu,px" out="pr"/>
  <Node type="rolling_mean" in="pr" window="4|6|9" out="pm"/>
  <Node type="rolling_zscore" in="pm" window="168" out="zp"/>
  <Node type="universe" in="zp" universeId="MinCap20MVol2M_NF10" out="zpu"/>
  <Node type="csznormalize" in="zpu" out="Cp"/>
  <Node type="flip" in="Cp" out="CpN"/>
  <Node type="fillna" in="Cp" value="0" out="Pp"/>
  <Node type="fillna" in="CpN" value="0" out="Pn"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="Pp,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="24|36|54" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 599 · bitmeta · af-pure-usd-1 select4 · set 7
- Title: sweep of idea 117 set 5
- Sentence: When a coin trades at a premium on Coinbase or Bitfinex USD spot against Binance perpetuals compared with its usual gap, US and dollar buyers are leading the move; rank the dollar premium with recent liquidations and trade with it.
- Params: `{"pm.window": "9", "sd.window": "36"}`
- Pool corr: 0.3352482136950979  ·  mine: 0.705192190452244
- IR estimated from pnl curve: 0.1300

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 35.59 | 209.89 | 16.8 | 4.63 | 48.0 | 47.0 |
| semiOS | 2.48 | 0.13 | 57.05 | 209.85 | 25.53 | 7.46 | 124.0 | 127.0 |
| Total | 1.91 | 0.1 | 42.64 | 209.87 | 25.53 | 5.56 | 73.0 | 73.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.67 | 0.14 | 80.3 | 210.96 | 11.91 | 10.43 |
| 2022 | 3.44 | 0.18 | 45.56 | 211.21 | 12.07 | 5.91 |
| 2023 | 0.19 | 0.01 | 3.6 | 209.27 | 15.11 | 0.47 |
| 2024 | 0.76 | 0.04 | 12.74 | 208.08 | 16.8 | 1.68 |
| 2025 | 2.87 | 0.15 | 69.85 | 208.08 | 10.03 | 9.2 |
| 2026 | 1.53 | 0.08 | 43.76 | 211.64 | 17.65 | 5.66 |
| IS | 1.72 | 0.09 | 35.59 | 209.89 | 16.8 | 4.63 |
| semiOS | 2.48 | 0.13 | 57.05 | 209.85 | 25.53 | 7.46 |
| Total | 1.91 | 0.1 | 42.64 | 209.87 | 25.53 | 5.56 |

```xml
<Nodes>
  <Node type="load_data_resample" in="bitfinex_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="div" in="cu,px" out="pr"/>
  <Node type="rolling_mean" in="pr" window="4|6|9" out="pm"/>
  <Node type="rolling_zscore" in="pm" window="168" out="zp"/>
  <Node type="universe" in="zp" universeId="MinCap20MVol2M_NF10" out="zpu"/>
  <Node type="csznormalize" in="zpu" out="Cp"/>
  <Node type="flip" in="Cp" out="CpN"/>
  <Node type="fillna" in="Cp" value="0" out="Pp"/>
  <Node type="fillna" in="CpN" value="0" out="Pn"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="Pp,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="24|36|54" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 600 · bitmeta · af-pure-usd-1 select4 · set 8
- Title: sweep of idea 117 set 5
- Sentence: When a coin trades at a premium on Coinbase or Bitfinex USD spot against Binance perpetuals compared with its usual gap, US and dollar buyers are leading the move; rank the dollar premium with recent liquidations and trade with it.
- Params: `{"pm.window": "9", "sd.window": "54"}`
- Pool corr: 0.3747537794699739  ·  mine: 0.6740902484801576

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 39.71 | 161.99 | 15.27 | 6.77 | 51.0 | 50.0 |
| semiOS | 2.29 | 0.12 | 53.44 | 159.76 | 18.64 | 9.2 | 136.0 | 139.0 |
| Total | 2.1 | 0.11 | 44.24 | 161.24 | 18.64 | 7.58 | 79.0 | 79.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.06 | 0.16 | 92.18 | 157.9 | 11.02 | 15.99 |
| 2022 | 3.63 | 0.19 | 47.29 | 165.82 | 10.62 | 7.81 |
| 2023 | -0.0 | -0.0 | -1.19 | 163.04 | 15.27 | -0.2 |
| 2024 | 1.15 | 0.06 | 20.75 | 161.16 | 12.5 | 3.53 |
| 2025 | 2.87 | 0.15 | 65.35 | 157.03 | 11.95 | 11.4 |
| 2026 | 1.53 | 0.08 | 41.09 | 162.51 | 13.52 | 6.93 |
| IS | 1.91 | 0.1 | 39.71 | 161.99 | 15.27 | 6.77 |
| semiOS | 2.29 | 0.12 | 53.44 | 159.76 | 18.64 | 9.2 |
| Total | 2.1 | 0.11 | 44.24 | 161.24 | 18.64 | 7.58 |

```xml
<Nodes>
  <Node type="load_data_resample" in="bitfinex_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="div" in="cu,px" out="pr"/>
  <Node type="rolling_mean" in="pr" window="4|6|9" out="pm"/>
  <Node type="rolling_zscore" in="pm" window="168" out="zp"/>
  <Node type="universe" in="zp" universeId="MinCap20MVol2M_NF10" out="zpu"/>
  <Node type="csznormalize" in="zpu" out="Cp"/>
  <Node type="flip" in="Cp" out="CpN"/>
  <Node type="fillna" in="Cp" value="0" out="Pp"/>
  <Node type="fillna" in="CpN" value="0" out="Pn"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="Pp,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="24|36|54" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 601 · bitmeta · af-pure-usd-1 select5 · set 0
- Title: robust_probe of idea 118 set 1
- Sentence: When a coin's perpetual funding on OKX or Gate.io pulls away from Binance's, leveraged demand is concentrating on one venue; rank the funding differential with recent liquidations and trade against the crowded venue's side.
- Params: `{"fm.window": "16", "sd.window": "16"}`
- Pool corr: 0.2385279624084084  ·  mine: 0.3722930095251957

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 46.94 | 246.7 | 14.93 | 5.2 | 49.0 | 49.0 |
| semiOS | 2.1 | 0.11 | 32.62 | 224.48 | 15.86 | 3.97 | 142.0 | 143.0 |
| Total | 2.1 | 0.11 | 42.12 | 239.32 | 15.86 | 4.78 | 80.0 | 80.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.01 | 0.21 | 131.39 | 245.52 | 14.93 | 14.66 |
| 2022 | 2.48 | 0.13 | 28.67 | 257.41 | 5.37 | 3.05 |
| 2023 | 1.91 | 0.1 | 19.19 | 254.5 | 6.93 | 2.07 |
| 2024 | 0.38 | 0.02 | 8.32 | 229.45 | 12.93 | 0.99 |
| 2025 | 1.15 | 0.06 | 12.12 | 223.45 | 10.2 | 1.49 |
| 2026 | 4.01 | 0.21 | 53.06 | 225.56 | 8.48 | 6.44 |
| IS | 2.1 | 0.11 | 46.94 | 246.7 | 14.93 | 5.2 |
| semiOS | 2.1 | 0.11 | 32.62 | 224.48 | 15.86 | 3.97 |
| Total | 2.1 | 0.11 | 42.12 | 239.32 | 15.86 | 4.78 |

```xml
<Nodes>
  <Node type="load_data_resample" in="okx_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fo"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fb"/>
  <Node type="flip" in="fb" out="fbN"/>
  <Node type="add" in="fo,fbN" out="fd"/>
  <Node type="rolling_mean" in="fd" window="16|24|36" out="fm"/>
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
  <Node type="rolling_decay" in="s" window="16|24|36" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 602 · bitmeta · af-pure-usd-1 select5 · set 1
- Title: robust_probe of idea 118 set 1
- Sentence: When a coin's perpetual funding on OKX or Gate.io pulls away from Binance's, leveraged demand is concentrating on one venue; rank the funding differential with recent liquidations and trade against the crowded venue's side.
- Params: `{"fm.window": "16", "sd.window": "24"}`
- Pool corr: 0.23574299017624145  ·  mine: 0.39073407538756666
- IR estimated from pnl curve: 0.1324

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 44.64 | 202.72 | 16.19 | 6.0 | 51.0 | 50.0 |
| semiOS | 2.29 | 0.12 | 33.83 | 187.95 | 13.71 | 4.91 | 144.0 | 146.0 |
| Total | 1.91 | 0.1 | 40.98 | 197.81 | 16.19 | 5.63 | 82.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.2 | 0.22 | 132.79 | 202.84 | 16.19 | 17.94 |
| 2022 | 2.48 | 0.13 | 27.5 | 209.06 | 4.87 | 3.6 |
| 2023 | 1.53 | 0.08 | 13.41 | 207.88 | 7.62 | 1.77 |
| 2024 | 0.19 | 0.01 | 4.59 | 191.18 | 14.75 | 0.66 |
| 2025 | 1.15 | 0.06 | 11.67 | 186.57 | 9.02 | 1.71 |
| 2026 | 4.59 | 0.24 | 55.9 | 189.35 | 7.67 | 8.09 |
| IS | 1.91 | 0.1 | 44.64 | 202.72 | 16.19 | 6.0 |
| semiOS | 2.29 | 0.12 | 33.83 | 187.95 | 13.71 | 4.91 |
| Total | 1.91 | 0.1 | 40.98 | 197.81 | 16.19 | 5.63 |

```xml
<Nodes>
  <Node type="load_data_resample" in="okx_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fo"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fb"/>
  <Node type="flip" in="fb" out="fbN"/>
  <Node type="add" in="fo,fbN" out="fd"/>
  <Node type="rolling_mean" in="fd" window="16|24|36" out="fm"/>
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
  <Node type="rolling_decay" in="s" window="16|24|36" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 603 · bitmeta · af-pure-usd-1 select5 · set 2
- Title: robust_probe of idea 118 set 1
- Sentence: When a coin's perpetual funding on OKX or Gate.io pulls away from Binance's, leveraged demand is concentrating on one venue; rank the funding differential with recent liquidations and trade against the crowded venue's side.
- Params: `{"fm.window": "16", "sd.window": "36"}`
- Pool corr: 0.23125429558007338  ·  mine: 0.4011677274320791

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 50.78 | 162.55 | 14.81 | 8.43 | 52.0 | 51.0 |
| semiOS | 2.29 | 0.12 | 34.06 | 151.62 | 11.13 | 6.12 | 145.0 | 146.0 |
| Total | 2.1 | 0.11 | 45.18 | 158.92 | 14.81 | 7.65 | 83.0 | 83.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.59 | 0.24 | 160.65 | 165.64 | 14.63 | 26.57 |
| 2022 | 2.1 | 0.11 | 24.04 | 166.26 | 5.83 | 3.96 |
| 2023 | 0.96 | 0.05 | 8.66 | 165.44 | 8.37 | 1.43 |
| 2024 | 0.57 | 0.03 | 9.68 | 152.92 | 14.81 | 1.73 |
| 2025 | 1.15 | 0.06 | 12.41 | 150.59 | 8.18 | 2.26 |
| 2026 | 4.78 | 0.25 | 55.62 | 152.66 | 6.06 | 9.98 |
| IS | 2.1 | 0.11 | 50.78 | 162.55 | 14.81 | 8.43 |
| semiOS | 2.29 | 0.12 | 34.06 | 151.62 | 11.13 | 6.12 |
| Total | 2.1 | 0.11 | 45.18 | 158.92 | 14.81 | 7.65 |

```xml
<Nodes>
  <Node type="load_data_resample" in="okx_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fo"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fb"/>
  <Node type="flip" in="fb" out="fbN"/>
  <Node type="add" in="fo,fbN" out="fd"/>
  <Node type="rolling_mean" in="fd" window="16|24|36" out="fm"/>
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
  <Node type="rolling_decay" in="s" window="16|24|36" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 604 · bitmeta · af-pure-usd-1 select5 · set 3
- Title: robust_probe of idea 118 set 1
- Sentence: When a coin's perpetual funding on OKX or Gate.io pulls away from Binance's, leveraged demand is concentrating on one venue; rank the funding differential with recent liquidations and trade against the crowded venue's side.
- Params: `{"fm.window": "24", "sd.window": "16"}`
- Pool corr: 0.22701425698944666  ·  mine: 0.39074333757680263
- IR estimated from pnl curve: 0.1301

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 42.94 | 207.68 | 15.49 | 5.61 | 49.0 | 48.0 |
| semiOS | 2.29 | 0.12 | 32.69 | 184.56 | 11.71 | 4.88 | 142.0 | 143.0 |
| Total | 1.91 | 0.1 | 39.45 | 199.99 | 15.49 | 5.36 | 80.0 | 80.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.01 | 0.21 | 130.45 | 210.12 | 15.49 | 17.01 |
| 2022 | 1.72 | 0.09 | 19.68 | 217.64 | 6.32 | 2.48 |
| 2023 | 0.96 | 0.05 | 9.22 | 210.21 | 8.68 | 1.2 |
| 2024 | 0.57 | 0.03 | 12.05 | 192.85 | 12.8 | 1.71 |
| 2025 | 1.34 | 0.07 | 12.98 | 186.29 | 7.75 | 1.91 |
| 2026 | 4.39 | 0.23 | 52.32 | 182.84 | 7.21 | 7.84 |
| IS | 1.91 | 0.1 | 42.94 | 207.68 | 15.49 | 5.61 |
| semiOS | 2.29 | 0.12 | 32.69 | 184.56 | 11.71 | 4.88 |
| Total | 1.91 | 0.1 | 39.45 | 199.99 | 15.49 | 5.36 |

```xml
<Nodes>
  <Node type="load_data_resample" in="okx_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fo"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fb"/>
  <Node type="flip" in="fb" out="fbN"/>
  <Node type="add" in="fo,fbN" out="fd"/>
  <Node type="rolling_mean" in="fd" window="16|24|36" out="fm"/>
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
  <Node type="rolling_decay" in="s" window="16|24|36" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 605 · bitmeta · af-pure-usd-1 select5 · set 4
- Title: robust_probe of idea 118 set 1
- Sentence: When a coin's perpetual funding on OKX or Gate.io pulls away from Binance's, leveraged demand is concentrating on one venue; rank the funding differential with recent liquidations and trade against the crowded venue's side.
- Params: `{"fm.window": "24", "sd.window": "24"}`
- Pool corr: 0.22302756310893915  ·  mine: 0.40086140363166
- IR estimated from pnl curve: 0.1274

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 42.47 | 176.68 | 15.05 | 6.48 | 50.0 | 50.0 |
| semiOS | 2.48 | 0.13 | 33.5 | 160.79 | 9.78 | 5.72 | 144.0 | 144.0 |
| Total | 1.91 | 0.1 | 39.42 | 171.4 | 15.05 | 6.22 | 82.0 | 81.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.2 | 0.22 | 136.43 | 179.97 | 15.05 | 20.77 |
| 2022 | 1.72 | 0.09 | 19.37 | 182.32 | 5.96 | 2.91 |
| 2023 | 0.57 | 0.03 | 5.68 | 178.49 | 9.6 | 0.87 |
| 2024 | 0.38 | 0.02 | 8.09 | 166.0 | 14.92 | 1.34 |
| 2025 | 1.34 | 0.07 | 13.44 | 161.2 | 7.19 | 2.28 |
| 2026 | 4.78 | 0.25 | 53.48 | 160.4 | 6.04 | 9.13 |
| IS | 1.72 | 0.09 | 42.47 | 176.68 | 15.05 | 6.48 |
| semiOS | 2.48 | 0.13 | 33.5 | 160.79 | 9.78 | 5.72 |
| Total | 1.91 | 0.1 | 39.42 | 171.4 | 15.05 | 6.22 |

```xml
<Nodes>
  <Node type="load_data_resample" in="okx_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fo"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fb"/>
  <Node type="flip" in="fb" out="fbN"/>
  <Node type="add" in="fo,fbN" out="fd"/>
  <Node type="rolling_mean" in="fd" window="16|24|36" out="fm"/>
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
  <Node type="rolling_decay" in="s" window="16|24|36" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 606 · bitmeta · af-pure-usd-1 select5 · set 5
- Title: robust_probe of idea 118 set 1
- Sentence: When a coin's perpetual funding on OKX or Gate.io pulls away from Binance's, leveraged demand is concentrating on one venue; rank the funding differential with recent liquidations and trade against the crowded venue's side.
- Params: `{"fm.window": "24", "sd.window": "36"}`
- Pool corr: 0.22313851413831456  ·  mine: 0.4012046148755891
- IR estimated from pnl curve: 0.1293

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 46.44 | 145.64 | 14.49 | 8.52 | 52.0 | 51.0 |
| semiOS | 2.48 | 0.13 | 33.2 | 134.68 | 8.23 | 6.75 | 146.0 | 145.0 |
| Total | 1.91 | 0.1 | 42.01 | 142.0 | 14.49 | 7.93 | 83.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.59 | 0.24 | 156.39 | 150.11 | 13.37 | 28.54 |
| 2022 | 1.53 | 0.08 | 16.92 | 148.42 | 6.1 | 3.12 |
| 2023 | 0.38 | 0.02 | 3.55 | 146.05 | 9.77 | 0.67 |
| 2024 | 0.57 | 0.03 | 8.88 | 138.01 | 14.49 | 1.76 |
| 2025 | 1.34 | 0.07 | 13.06 | 134.71 | 7.75 | 2.66 |
| 2026 | 4.97 | 0.26 | 53.26 | 134.68 | 4.59 | 10.83 |
| IS | 1.91 | 0.1 | 46.44 | 145.64 | 14.49 | 8.52 |
| semiOS | 2.48 | 0.13 | 33.2 | 134.68 | 8.23 | 6.75 |
| Total | 1.91 | 0.1 | 42.01 | 142.0 | 14.49 | 7.93 |

```xml
<Nodes>
  <Node type="load_data_resample" in="okx_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fo"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fb"/>
  <Node type="flip" in="fb" out="fbN"/>
  <Node type="add" in="fo,fbN" out="fd"/>
  <Node type="rolling_mean" in="fd" window="16|24|36" out="fm"/>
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
  <Node type="rolling_decay" in="s" window="16|24|36" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 607 · bitmeta · af-pure-usd-1 select5 · set 6
- Title: robust_probe of idea 118 set 1
- Sentence: When a coin's perpetual funding on OKX or Gate.io pulls away from Binance's, leveraged demand is concentrating on one venue; rank the funding differential with recent liquidations and trade against the crowded venue's side.
- Params: `{"fm.window": "36", "sd.window": "16"}`
- Pool corr: 0.2352120197560427  ·  mine: 0.39468216881238183

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 44.31 | 179.34 | 12.33 | 6.53 | 49.0 | 48.0 |
| semiOS | 2.48 | 0.13 | 33.44 | 155.01 | 8.26 | 5.98 | 141.0 | 143.0 |
| Total | 2.1 | 0.11 | 40.67 | 171.24 | 12.33 | 6.34 | 79.0 | 80.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.01 | 0.21 | 129.97 | 189.89 | 12.33 | 18.75 |
| 2022 | 1.72 | 0.09 | 19.42 | 186.91 | 5.02 | 2.85 |
| 2023 | 0.96 | 0.05 | 7.7 | 173.51 | 9.87 | 1.22 |
| 2024 | 1.15 | 0.06 | 20.09 | 167.12 | 10.06 | 3.29 |
| 2025 | 1.72 | 0.09 | 16.18 | 158.58 | 7.18 | 2.8 |
| 2026 | 4.59 | 0.24 | 50.64 | 151.46 | 4.89 | 9.16 |
| IS | 1.91 | 0.1 | 44.31 | 179.34 | 12.33 | 6.53 |
| semiOS | 2.48 | 0.13 | 33.44 | 155.01 | 8.26 | 5.98 |
| Total | 2.1 | 0.11 | 40.67 | 171.24 | 12.33 | 6.34 |

```xml
<Nodes>
  <Node type="load_data_resample" in="okx_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fo"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fb"/>
  <Node type="flip" in="fb" out="fbN"/>
  <Node type="add" in="fo,fbN" out="fd"/>
  <Node type="rolling_mean" in="fd" window="16|24|36" out="fm"/>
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
  <Node type="rolling_decay" in="s" window="16|24|36" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 608 · bitmeta · af-pure-usd-1 select5 · set 7
- Title: robust_probe of idea 118 set 1
- Sentence: When a coin's perpetual funding on OKX or Gate.io pulls away from Binance's, leveraged demand is concentrating on one venue; rank the funding differential with recent liquidations and trade against the crowded venue's side.
- Params: `{"fm.window": "36", "sd.window": "24"}`
- Pool corr: 0.22771830819712552  ·  mine: 0.40003311535266906
- IR estimated from pnl curve: 0.1388

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 43.0 | 149.42 | 12.92 | 7.6 | 50.0 | 50.0 |
| semiOS | 2.48 | 0.13 | 33.44 | 133.7 | 7.4 | 6.92 | 144.0 | 144.0 |
| Total | 1.91 | 0.1 | 39.81 | 144.19 | 12.92 | 7.37 | 81.0 | 81.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.2 | 0.22 | 129.72 | 157.6 | 12.92 | 22.55 |
| 2022 | 1.72 | 0.09 | 19.33 | 153.42 | 4.83 | 3.45 |
| 2023 | 0.76 | 0.04 | 5.74 | 144.45 | 9.77 | 1.09 |
| 2024 | 0.96 | 0.05 | 17.23 | 142.23 | 9.33 | 3.32 |
| 2025 | 1.53 | 0.08 | 14.9 | 135.85 | 7.4 | 3.0 |
| 2026 | 4.78 | 0.25 | 51.92 | 131.57 | 4.06 | 10.81 |
| IS | 1.91 | 0.1 | 43.0 | 149.42 | 12.92 | 7.6 |
| semiOS | 2.48 | 0.13 | 33.44 | 133.7 | 7.4 | 6.92 |
| Total | 1.91 | 0.1 | 39.81 | 144.19 | 12.92 | 7.37 |

```xml
<Nodes>
  <Node type="load_data_resample" in="okx_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fo"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fb"/>
  <Node type="flip" in="fb" out="fbN"/>
  <Node type="add" in="fo,fbN" out="fd"/>
  <Node type="rolling_mean" in="fd" window="16|24|36" out="fm"/>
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
  <Node type="rolling_decay" in="s" window="16|24|36" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 609 · bitmeta · af-pure-usd-1 select5 · set 8
- Title: robust_probe of idea 118 set 1
- Sentence: When a coin's perpetual funding on OKX or Gate.io pulls away from Binance's, leveraged demand is concentrating on one venue; rank the funding differential with recent liquidations and trade against the crowded venue's side.
- Params: `{"fm.window": "36", "sd.window": "36"}`
- Pool corr: 0.2347193169041033  ·  mine: 0.3946854968788887
- IR estimated from pnl curve: 0.1295

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 42.93 | 126.95 | 12.17 | 8.86 | 51.0 | 51.0 |
| semiOS | 2.48 | 0.13 | 31.79 | 115.89 | 8.09 | 7.56 | 146.0 | 143.0 |
| Total | 1.91 | 0.1 | 39.23 | 123.27 | 12.17 | 8.43 | 83.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.2 | 0.22 | 137.96 | 134.67 | 12.17 | 28.07 |
| 2022 | 1.53 | 0.08 | 16.6 | 128.4 | 4.46 | 3.54 |
| 2023 | 0.38 | 0.02 | 2.66 | 122.96 | 9.85 | 0.59 |
| 2024 | 0.76 | 0.04 | 14.68 | 121.79 | 9.74 | 3.3 |
| 2025 | 1.34 | 0.07 | 13.1 | 116.97 | 8.09 | 3.07 |
| 2026 | 4.97 | 0.26 | 50.4 | 114.82 | 2.83 | 12.03 |
| IS | 1.91 | 0.1 | 42.93 | 126.95 | 12.17 | 8.86 |
| semiOS | 2.48 | 0.13 | 31.79 | 115.89 | 8.09 | 7.56 |
| Total | 1.91 | 0.1 | 39.23 | 123.27 | 12.17 | 8.43 |

```xml
<Nodes>
  <Node type="load_data_resample" in="okx_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fo"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fb"/>
  <Node type="flip" in="fb" out="fbN"/>
  <Node type="add" in="fo,fbN" out="fd"/>
  <Node type="rolling_mean" in="fd" window="16|24|36" out="fm"/>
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
  <Node type="rolling_decay" in="s" window="16|24|36" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 610 · bitmeta · af-pure-usd-2 select2 · set 0
- Title: 1h bar - Coinbase USD premium (set 580, IR 0.13, 2026 IR -0.01) with liquidation x2 or + the OKX-minus-Binance funding differential leg (589), decay 24|36
- Sentence: When a coin trades at a premium on Coinbase against Binance perpetuals, US buyers are leading the move, more so when its longs were just liquidated or Binance funding runs below other venues; long those coins and short the opposite.
- Params: `{"s.in": "P,Q2", "sd.window": "24"}`
- Pool corr: 0.31760033478724925  ·  mine: 0.9397817429222135

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 43.13 | 271.62 | 17.16 | 4.34 | 54.0 | 46.0 |
| semiOS | 3.06 | 0.16 | 35.66 | 265.0 | 13.71 | 3.67 | 163.0 | 125.0 |
| Total | 2.29 | 0.12 | 40.44 | 269.43 | 17.16 | 4.1 | 90.0 | 72.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.91 | 0.1 | 57.19 | 262.62 | 16.67 | 5.97 |
| 2022 | 4.01 | 0.21 | 57.59 | 286.45 | 9.03 | 5.51 |
| 2023 | 2.1 | 0.11 | 26.26 | 270.02 | 7.17 | 2.66 |
| 2024 | 1.53 | 0.08 | 30.57 | 267.44 | 17.16 | 3.13 |
| 2025 | 4.01 | 0.21 | 55.43 | 267.53 | 3.56 | 5.68 |
| 2026 | 1.15 | 0.06 | 15.62 | 262.5 | 10.65 | 1.63 |
| IS | 2.1 | 0.11 | 43.13 | 271.62 | 17.16 | 4.34 |
| semiOS | 3.06 | 0.16 | 35.66 | 265.0 | 13.71 | 3.67 |
| Total | 2.29 | 0.12 | 40.44 | 269.43 | 17.16 | 4.1 |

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
  <Node type="add" in="Q,Q" out="Q2"/>
  <Node type="add" in="F,Q" out="FQ"/>
  <Node type="add" in="P,Q2|P,FQ" out="s"/>
  <Node type="rolling_decay" in="s" window="24|36" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 612 · bitmeta · af-pure-usd-2 select2 · set 2
- Title: 1h bar - Coinbase USD premium (set 580, IR 0.13, 2026 IR -0.01) with liquidation x2 or + the OKX-minus-Binance funding differential leg (589), decay 24|36
- Sentence: When a coin trades at a premium on Coinbase against Binance perpetuals, US buyers are leading the move, more so when its longs were just liquidated or Binance funding runs below other venues; long those coins and short the opposite.
- Params: `{"s.in": "P,FQ", "sd.window": "24"}`
- Pool corr: 0.24338100521707834  ·  mine: 0.8125719425361528

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 50.77 | 202.38 | 11.67 | 7.0 | 53.0 | 50.0 |
| semiOS | 2.87 | 0.15 | 29.54 | 193.04 | 7.06 | 4.2 | 148.0 | 137.0 |
| Total | 2.48 | 0.13 | 43.59 | 199.28 | 11.67 | 6.05 | 85.0 | 79.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.2 | 0.22 | 123.55 | 194.09 | 7.99 | 17.44 |
| 2022 | 4.01 | 0.21 | 47.7 | 209.63 | 5.44 | 6.23 |
| 2023 | 1.72 | 0.09 | 14.07 | 207.37 | 4.52 | 1.86 |
| 2024 | 0.96 | 0.05 | 17.24 | 198.5 | 11.67 | 2.38 |
| 2025 | 2.67 | 0.14 | 24.0 | 196.33 | 3.88 | 3.35 |
| 2026 | 3.63 | 0.19 | 35.0 | 189.77 | 4.66 | 5.05 |
| IS | 2.48 | 0.13 | 50.77 | 202.38 | 11.67 | 7.0 |
| semiOS | 2.87 | 0.15 | 29.54 | 193.04 | 7.06 | 4.2 |
| Total | 2.48 | 0.13 | 43.59 | 199.28 | 11.67 | 6.05 |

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
  <Node type="add" in="Q,Q" out="Q2"/>
  <Node type="add" in="F,Q" out="FQ"/>
  <Node type="add" in="P,Q2|P,FQ" out="s"/>
  <Node type="rolling_decay" in="s" window="24|36" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 613 · bitmeta · af-pure-usd-2 select2 · set 3
- Title: 1h bar - Coinbase USD premium (set 580, IR 0.13, 2026 IR -0.01) with liquidation x2 or + the OKX-minus-Binance funding differential leg (589), decay 24|36
- Sentence: When a coin trades at a premium on Coinbase against Binance perpetuals, US buyers are leading the move, more so when its longs were just liquidated or Binance funding runs below other venues; long those coins and short the opposite.
- Params: `{"s.in": "P,FQ", "sd.window": "36"}`
- Pool corr: 0.2369810725582432  ·  mine: 0.7631843324293758

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 54.54 | 163.08 | 10.51 | 9.21 | 54.0 | 51.0 |
| semiOS | 2.67 | 0.14 | 26.85 | 155.55 | 7.38 | 4.74 | 148.0 | 138.0 |
| Total | 2.48 | 0.13 | 45.24 | 160.58 | 10.51 | 7.71 | 85.0 | 80.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.78 | 0.25 | 143.87 | 161.06 | 7.59 | 24.47 |
| 2022 | 3.82 | 0.2 | 43.86 | 166.84 | 4.94 | 7.2 |
| 2023 | 1.34 | 0.07 | 10.59 | 165.02 | 4.87 | 1.76 |
| 2024 | 1.15 | 0.06 | 19.48 | 159.43 | 10.51 | 3.35 |
| 2025 | 2.48 | 0.13 | 21.15 | 157.7 | 4.8 | 3.67 |
| 2026 | 3.63 | 0.19 | 32.47 | 153.41 | 4.29 | 5.8 |
| IS | 2.48 | 0.13 | 54.54 | 163.08 | 10.51 | 9.21 |
| semiOS | 2.67 | 0.14 | 26.85 | 155.55 | 7.38 | 4.74 |
| Total | 2.48 | 0.13 | 45.24 | 160.58 | 10.51 | 7.71 |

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
  <Node type="add" in="Q,Q" out="Q2"/>
  <Node type="add" in="F,Q" out="FQ"/>
  <Node type="add" in="P,Q2|P,FQ" out="s"/>
  <Node type="rolling_decay" in="s" window="24|36" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 645 · bitmeta · af-pure-usd-2 select5 · set 0
- Title: 1h bar - set 628 (Coinbase premium + basis level + liquidation, IR 0.15, 2026 IR 0.05) + a quarter-weight 2026 leg (funding differential of 601, or the XT gap of 411), decay 18|24
- Sentence: When a coin trades at a premium on Coinbase against Binance perpetuals, US buyers are leading the move, more so when its longs were just liquidated or Binance funding runs below other venues; long those coins and short the opposite.
- Params: `{"s.in": "PBQ,F", "sd.window": "18"}`
- Pool corr: 0.42759250790092734  ·  mine: 0.7895132923685299

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.87 | 0.15 | 53.14 | 264.06 | 11.52 | 5.58 | 53.0 | 54.0 |
| semiOS | 2.29 | 0.12 | 22.95 | 268.47 | 4.98 | 2.36 | 126.0 | 131.0 |
| Total | 2.67 | 0.14 | 42.99 | 265.54 | 11.52 | 4.5 | 77.0 | 80.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.67 | 0.14 | 83.28 | 245.77 | 9.5 | 9.28 |
| 2022 | 7.07 | 0.37 | 83.23 | 274.35 | 3.8 | 8.31 |
| 2023 | 3.44 | 0.18 | 31.18 | 265.6 | 3.16 | 3.22 |
| 2024 | 0.76 | 0.04 | 14.37 | 270.57 | 11.52 | 1.46 |
| 2025 | 1.72 | 0.09 | 15.91 | 272.84 | 4.98 | 1.6 |
| 2026 | 3.25 | 0.17 | 29.94 | 264.12 | 2.57 | 3.11 |
| IS | 2.87 | 0.15 | 53.14 | 264.06 | 11.52 | 5.58 |
| semiOS | 2.29 | 0.12 | 22.95 | 268.47 | 4.98 | 2.36 |
| Total | 2.67 | 0.14 | 42.99 | 265.54 | 11.52 | 4.5 |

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
  <Node type="add" in="P,BQ" out="PBQ"/>
  <Node type="add" in="F,Q" out="FQ"/>
  <Node type="add" in="PBQ,F|PBQ,X" out="s"/>
  <Node type="rolling_decay" in="s" window="18|24" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 646 · bitmeta · af-pure-usd-2 select5 · set 1
- Title: 1h bar - set 628 (Coinbase premium + basis level + liquidation, IR 0.15, 2026 IR 0.05) + a quarter-weight 2026 leg (funding differential of 601, or the XT gap of 411), decay 18|24
- Sentence: When a coin trades at a premium on Coinbase against Binance perpetuals, US buyers are leading the move, more so when its longs were just liquidated or Binance funding runs below other venues; long those coins and short the opposite.
- Params: `{"s.in": "PBQ,F", "sd.window": "24"}`
- Pool corr: 0.44876291857768097  ·  mine: 0.797112468263706

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.06 | 0.16 | 53.18 | 225.32 | 9.16 | 6.5 | 52.0 | 54.0 |
| semiOS | 2.29 | 0.12 | 23.2 | 226.92 | 4.76 | 2.82 | 126.0 | 131.0 |
| Total | 2.87 | 0.15 | 43.08 | 225.86 | 9.16 | 5.26 | 77.0 | 80.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.06 | 0.16 | 82.17 | 214.94 | 8.33 | 10.47 |
| 2022 | 6.69 | 0.35 | 80.2 | 232.2 | 3.71 | 9.46 |
| 2023 | 3.06 | 0.16 | 26.16 | 224.15 | 3.2 | 3.2 |
| 2024 | 1.34 | 0.07 | 23.62 | 230.0 | 9.16 | 2.81 |
| 2025 | 1.72 | 0.09 | 15.8 | 230.06 | 4.76 | 1.88 |
| 2026 | 3.44 | 0.18 | 30.55 | 223.8 | 2.34 | 3.74 |
| IS | 3.06 | 0.16 | 53.18 | 225.32 | 9.16 | 6.5 |
| semiOS | 2.29 | 0.12 | 23.2 | 226.92 | 4.76 | 2.82 |
| Total | 2.87 | 0.15 | 43.08 | 225.86 | 9.16 | 5.26 |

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
  <Node type="add" in="P,BQ" out="PBQ"/>
  <Node type="add" in="F,Q" out="FQ"/>
  <Node type="add" in="PBQ,F|PBQ,X" out="s"/>
  <Node type="rolling_decay" in="s" window="18|24" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 647 · bitmeta · af-pure-usd-2 select5 · set 2
- Title: 1h bar - set 628 (Coinbase premium + basis level + liquidation, IR 0.15, 2026 IR 0.05) + a quarter-weight 2026 leg (funding differential of 601, or the XT gap of 411), decay 18|24
- Sentence: When a coin trades at a premium on Coinbase against Binance perpetuals, US buyers are leading the move, more so when its longs were just liquidated or Binance funding runs below other venues; long those coins and short the opposite.
- Params: `{"s.in": "PBQ,X", "sd.window": "18"}`
- Pool corr: 0.513643232302496  ·  mine: 0.933418228649747

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.06 | 0.16 | 50.45 | 303.25 | 23.34 | 4.46 | 52.0 | 55.0 |
| semiOS | 1.91 | 0.1 | 17.31 | 304.5 | 5.96 | 1.56 | 127.0 | 131.0 |
| Total | 2.87 | 0.15 | 39.29 | 303.69 | 23.34 | 3.48 | 77.0 | 80.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 0.96 | 0.05 | 30.53 | 285.32 | 23.34 | 2.93 |
| 2022 | 8.02 | 0.42 | 96.36 | 328.3 | 4.66 | 8.04 |
| 2023 | 4.2 | 0.22 | 40.32 | 300.04 | 4.72 | 3.68 |
| 2024 | 2.29 | 0.12 | 33.97 | 299.43 | 5.81 | 3.11 |
| 2025 | 1.91 | 0.1 | 18.49 | 307.72 | 5.96 | 1.65 |
| 2026 | 1.72 | 0.09 | 16.09 | 301.32 | 4.94 | 1.46 |
| IS | 3.06 | 0.16 | 50.45 | 303.25 | 23.34 | 4.46 |
| semiOS | 1.91 | 0.1 | 17.31 | 304.5 | 5.96 | 1.56 |
| Total | 2.87 | 0.15 | 39.29 | 303.69 | 23.34 | 3.48 |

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
  <Node type="add" in="P,BQ" out="PBQ"/>
  <Node type="add" in="F,Q" out="FQ"/>
  <Node type="add" in="PBQ,F|PBQ,X" out="s"/>
  <Node type="rolling_decay" in="s" window="18|24" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 648 · bitmeta · af-pure-usd-2 select5 · set 3
- Title: 1h bar - set 628 (Coinbase premium + basis level + liquidation, IR 0.15, 2026 IR 0.05) + a quarter-weight 2026 leg (funding differential of 601, or the XT gap of 411), decay 18|24
- Sentence: When a coin trades at a premium on Coinbase against Binance perpetuals, US buyers are leading the move, more so when its longs were just liquidated or Binance funding runs below other venues; long those coins and short the opposite.
- Params: `{"s.in": "PBQ,X", "sd.window": "24"}`
- Pool corr: 0.5380162475131253  ·  mine: 0.94488305043271

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.06 | 0.16 | 48.62 | 253.59 | 21.91 | 5.13 | 52.0 | 55.0 |
| semiOS | 1.91 | 0.1 | 17.06 | 253.17 | 5.79 | 1.84 | 127.0 | 131.0 |
| Total | 2.87 | 0.15 | 37.98 | 253.46 | 21.91 | 4.02 | 77.0 | 80.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 0.76 | 0.04 | 17.63 | 243.89 | 21.91 | 1.98 |
| 2022 | 7.83 | 0.41 | 94.04 | 273.82 | 4.18 | 9.41 |
| 2023 | 3.82 | 0.2 | 35.13 | 248.44 | 4.66 | 3.87 |
| 2024 | 2.29 | 0.12 | 47.0 | 248.26 | 5.97 | 5.19 |
| 2025 | 1.91 | 0.1 | 17.86 | 255.62 | 5.79 | 1.91 |
| 2026 | 1.72 | 0.09 | 16.22 | 250.74 | 4.76 | 1.77 |
| IS | 3.06 | 0.16 | 48.62 | 253.59 | 21.91 | 5.13 |
| semiOS | 1.91 | 0.1 | 17.06 | 253.17 | 5.79 | 1.84 |
| Total | 2.87 | 0.15 | 37.98 | 253.46 | 21.91 | 4.02 |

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
  <Node type="add" in="P,BQ" out="PBQ"/>
  <Node type="add" in="F,Q" out="FQ"/>
  <Node type="add" in="PBQ,F|PBQ,X" out="s"/>
  <Node type="rolling_decay" in="s" window="18|24" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 665 · bitmeta · af-pure-usd-1 select9 · set 1
- Title: smooth of idea 117 set 4
- Sentence: When a coin trades at a premium on Coinbase or Bitfinex USD spot against Binance perpetuals compared with its usual gap, US and dollar buyers are leading the move; rank the dollar premium with recent liquidations and trade with it.
- Params: `{"sd.window": "48"}`
- Pool corr: 0.3635763349432995  ·  mine: 0.4139324685501702
- IR estimated from pnl curve: 0.1294

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 36.99 | 190.83 | 15.52 | 5.39 | 50.0 | 49.0 |
| semiOS | 2.29 | 0.12 | 54.62 | 178.42 | 21.06 | 8.43 | 133.0 | 135.0 |
| Total | 1.91 | 0.1 | 42.81 | 186.69 | 21.06 | 6.39 | 78.0 | 78.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.67 | 0.14 | 81.09 | 183.12 | 11.31 | 12.13 |
| 2022 | 3.63 | 0.19 | 46.89 | 196.85 | 11.04 | 6.53 |
| 2023 | 0.19 | 0.01 | 2.72 | 195.55 | 12.54 | 0.38 |
| 2024 | 0.96 | 0.05 | 17.34 | 187.74 | 15.52 | 2.53 |
| 2025 | 2.67 | 0.14 | 64.27 | 174.18 | 11.66 | 10.11 |
| 2026 | 1.53 | 0.08 | 44.53 | 182.69 | 15.38 | 6.68 |
| IS | 1.72 | 0.09 | 36.99 | 190.83 | 15.52 | 5.39 |
| semiOS | 2.29 | 0.12 | 54.62 | 178.42 | 21.06 | 8.43 |
| Total | 1.91 | 0.1 | 42.81 | 186.69 | 21.06 | 6.39 |

```xml
<Nodes>
  <Node type="load_data_resample" in="bitfinex_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="div" in="cu,px" out="pr"/>
  <Node type="rolling_mean" in="pr" window="6" out="pm"/>
  <Node type="rolling_zscore" in="pm" window="168" out="zp"/>
  <Node type="universe" in="zp" universeId="MinCap20MVol2M_NF10" out="zpu"/>
  <Node type="csznormalize" in="zpu" out="Cp"/>
  <Node type="flip" in="Cp" out="CpN"/>
  <Node type="fillna" in="Cp" value="0" out="Pp"/>
  <Node type="fillna" in="CpN" value="0" out="Pn"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="Pp,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="24|48|72" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 666 · bitmeta · af-pure-usd-1 select9 · set 2
- Title: smooth of idea 117 set 4
- Sentence: When a coin trades at a premium on Coinbase or Bitfinex USD spot against Binance perpetuals compared with its usual gap, US and dollar buyers are leading the move; rank the dollar premium with recent liquidations and trade with it.
- Params: `{"sd.window": "72"}`
- Pool corr: 0.40436523299358057  ·  mine: 0.3873392581522649

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 42.4 | 147.89 | 13.83 | 8.04 | 52.0 | 52.0 |
| semiOS | 2.29 | 0.12 | 51.74 | 134.82 | 16.9 | 10.61 | 143.0 | 142.0 |
| Total | 2.1 | 0.11 | 45.49 | 143.53 | 16.9 | 8.89 | 82.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.25 | 0.17 | 98.59 | 139.88 | 10.69 | 19.31 |
| 2022 | 3.63 | 0.19 | 47.37 | 154.66 | 8.94 | 8.39 |
| 2023 | -0.0 | -0.0 | -0.12 | 152.04 | 13.83 | -0.02 |
| 2024 | 1.15 | 0.06 | 24.02 | 144.94 | 12.0 | 4.54 |
| 2025 | 2.87 | 0.15 | 64.69 | 130.65 | 12.04 | 13.57 |
| 2026 | 1.34 | 0.07 | 38.36 | 139.01 | 14.47 | 7.56 |
| IS | 1.91 | 0.1 | 42.4 | 147.89 | 13.83 | 8.04 |
| semiOS | 2.29 | 0.12 | 51.74 | 134.82 | 16.9 | 10.61 |
| Total | 2.1 | 0.11 | 45.49 | 143.53 | 16.9 | 8.89 |

```xml
<Nodes>
  <Node type="load_data_resample" in="bitfinex_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="div" in="cu,px" out="pr"/>
  <Node type="rolling_mean" in="pr" window="6" out="pm"/>
  <Node type="rolling_zscore" in="pm" window="168" out="zp"/>
  <Node type="universe" in="zp" universeId="MinCap20MVol2M_NF10" out="zpu"/>
  <Node type="csznormalize" in="zpu" out="Cp"/>
  <Node type="flip" in="Cp" out="CpN"/>
  <Node type="fillna" in="Cp" value="0" out="Pp"/>
  <Node type="fillna" in="CpN" value="0" out="Pn"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="Pp,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="24|48|72" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 667 · bitmeta · af-pure-usd-2 select7 · set 0
- Title: 1h bar - Coinbase USD premium x2 + liquidation x1 + a 2026 leg (601 funding differential or 411 XT gap), no basis-level leg (it tied mixes to 489), decay 24|36
- Sentence: When a coin trades at a premium on Coinbase against Binance perpetuals, US buyers are leading the move, more so when its longs were just liquidated or Binance funding runs below other venues; long those coins and short the opposite.
- Params: `{"s.in": "P2Q,F", "sd.window": "24"}`
- Pool corr: 0.39103876788269065  ·  mine: 0.7584790466697405

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 48.63 | 224.06 | 10.63 | 6.01 | 53.0 | 50.0 |
| semiOS | 2.87 | 0.15 | 24.59 | 216.43 | 6.43 | 3.1 | 149.0 | 135.0 |
| Total | 2.48 | 0.13 | 40.5 | 221.53 | 10.63 | 5.03 | 85.0 | 78.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 94.48 | 213.79 | 9.2 | 12.11 |
| 2022 | 4.97 | 0.26 | 60.3 | 233.33 | 5.52 | 7.08 |
| 2023 | 1.91 | 0.1 | 17.67 | 228.24 | 4.25 | 2.12 |
| 2024 | 1.15 | 0.06 | 21.45 | 220.92 | 10.63 | 2.66 |
| 2025 | 3.06 | 0.16 | 28.79 | 220.48 | 3.02 | 3.58 |
| 2026 | 2.29 | 0.12 | 20.33 | 212.4 | 3.92 | 2.62 |
| IS | 2.48 | 0.13 | 48.63 | 224.06 | 10.63 | 6.01 |
| semiOS | 2.87 | 0.15 | 24.59 | 216.43 | 6.43 | 3.1 |
| Total | 2.48 | 0.13 | 40.5 | 221.53 | 10.63 | 5.03 |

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
  <Node type="add" in="P2Q,F|P2Q,X" out="s"/>
  <Node type="rolling_decay" in="s" window="24|36" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 668 · bitmeta · af-pure-usd-2 select7 · set 1
- Title: 1h bar - Coinbase USD premium x2 + liquidation x1 + a 2026 leg (601 funding differential or 411 XT gap), no basis-level leg (it tied mixes to 489), decay 24|36
- Sentence: When a coin trades at a premium on Coinbase against Binance perpetuals, US buyers are leading the move, more so when its longs were just liquidated or Binance funding runs below other venues; long those coins and short the opposite.
- Params: `{"s.in": "P2Q,F", "sd.window": "36"}`
- Pool corr: 0.37727248895359805  ·  mine: 0.7276625009332439

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.67 | 0.14 | 53.72 | 177.85 | 9.73 | 8.33 | 54.0 | 51.0 |
| semiOS | 2.48 | 0.13 | 20.62 | 171.6 | 7.41 | 3.28 | 149.0 | 135.0 |
| Total | 2.67 | 0.14 | 42.58 | 175.78 | 9.73 | 6.63 | 86.0 | 79.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.2 | 0.22 | 121.1 | 173.67 | 7.92 | 19.1 |
| 2022 | 4.59 | 0.24 | 55.86 | 183.7 | 4.61 | 8.33 |
| 2023 | 1.72 | 0.09 | 13.73 | 179.13 | 4.08 | 2.1 |
| 2024 | 1.34 | 0.07 | 23.63 | 174.95 | 9.73 | 3.7 |
| 2025 | 2.87 | 0.15 | 24.75 | 174.4 | 3.98 | 3.89 |
| 2026 | 1.91 | 0.1 | 16.41 | 168.83 | 4.08 | 2.66 |
| IS | 2.67 | 0.14 | 53.72 | 177.85 | 9.73 | 8.33 |
| semiOS | 2.48 | 0.13 | 20.62 | 171.6 | 7.41 | 3.28 |
| Total | 2.67 | 0.14 | 42.58 | 175.78 | 9.73 | 6.63 |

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
  <Node type="add" in="P2Q,F|P2Q,X" out="s"/>
  <Node type="rolling_decay" in="s" window="24|36" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 708 · bitmeta · af-pure-usd-4 select2 · set 0
- Title: 1h bar - KuCoin gap change (mrgn 10, IR 0.09) x2 + funding differential (601 leg) + liquidation x1, decay 36|72
- Sentence: A coin whose spot premium over Binance perpetuals just widened while Binance funding runs below other venues is being bought by spot holders, not leverage; long it, and short the coins where Binance leverage is stretched.
- Params: `{"sd.window": "36"}`
- Pool corr: 0.2545058247518208  ·  mine: 0.5509545218873025

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 59.02 | 182.04 | 14.63 | 9.44 | 57.0 | 58.0 |
| semiOS | 1.91 | 0.1 | 24.44 | 178.96 | 8.96 | 3.75 | 148.0 | 149.0 |
| Total | 2.29 | 0.12 | 47.44 | 181.01 | 14.63 | 7.54 | 87.0 | 88.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.59 | 0.24 | 160.65 | 165.64 | 14.63 | 26.57 |
| 2022 | 2.29 | 0.12 | 25.69 | 181.17 | 5.89 | 3.88 |
| 2023 | 0.76 | 0.04 | 7.24 | 197.2 | 7.68 | 1.01 |
| 2024 | 2.1 | 0.11 | 42.14 | 184.14 | 11.33 | 6.27 |
| 2025 | 1.34 | 0.07 | 14.02 | 179.93 | 7.12 | 2.13 |
| 2026 | 3.44 | 0.18 | 34.89 | 178.0 | 6.62 | 5.37 |
| IS | 2.48 | 0.13 | 59.02 | 182.04 | 14.63 | 9.44 |
| semiOS | 1.91 | 0.1 | 24.44 | 178.96 | 8.96 | 3.75 |
| Total | 2.29 | 0.12 | 47.44 | 181.01 | 14.63 | 7.54 |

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
  <Node type="rolling_decay" in="s" window="36|72" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 709 · bitmeta · af-pure-usd-4 select2 · set 1
- Title: 1h bar - KuCoin gap change (mrgn 10, IR 0.09) x2 + funding differential (601 leg) + liquidation x1, decay 36|72
- Sentence: A coin whose spot premium over Binance perpetuals just widened while Binance funding runs below other venues is being bought by spot holders, not leverage; long it, and short the coins where Binance leverage is stretched.
- Params: `{"sd.window": "72"}`
- Pool corr: 0.28041333615880154  ·  mine: 0.48638506760146233
- IR estimated from pnl curve: 0.1311

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 52.38 | 125.6 | 15.15 | 12.6 | 55.0 | 56.0 |
| semiOS | 1.91 | 0.1 | 23.73 | 123.72 | 6.42 | 5.26 | 141.0 | 144.0 |
| Total | 1.91 | 0.1 | 42.85 | 124.98 | 15.15 | 10.15 | 84.0 | 85.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.78 | 0.25 | 171.5 | 111.35 | 13.28 | 42.2 |
| 2022 | 1.53 | 0.08 | 17.27 | 124.15 | 5.84 | 3.81 |
| 2023 | 0.19 | 0.01 | 1.93 | 137.6 | 7.26 | 0.38 |
| 2024 | 0.96 | 0.05 | 18.91 | 129.31 | 15.15 | 4.01 |
| 2025 | 1.34 | 0.07 | 14.36 | 124.32 | 5.54 | 3.16 |
| 2026 | 3.63 | 0.19 | 33.11 | 123.13 | 3.43 | 7.37 |
| IS | 1.91 | 0.1 | 52.38 | 125.6 | 15.15 | 12.6 |
| semiOS | 1.91 | 0.1 | 23.73 | 123.72 | 6.42 | 5.26 |
| Total | 1.91 | 0.1 | 42.85 | 124.98 | 15.15 | 10.15 |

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
  <Node type="rolling_decay" in="s" window="36|72" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 953 · bitmeta · af-pure-gate-2 select2 · set 0
- Title: 1h bar - Gate.io perp premium flipped (IR 0.08, balanced years) x1|x2 + Coinbase USD premium or Binance spot premium (IS strong) + liq x1
- Sentence: Spot buyers on Coinbase or Binance paying above the Binance perpetual lead the price, while retail Gate.io perps trading rich to Binance mark a crowd that gets faded; long the spot-led coins, short the Gate-chased ones.
- Params: `{"s.in": "CQ,G", "sd.window": "36"}`
- Pool corr: 0.23170944229988025  ·  mine: 0.8362932980705826

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 41.96 | 214.27 | 17.94 | 5.37 | 55.0 | 51.0 |
| semiOS | 1.91 | 0.1 | 17.2 | 204.75 | 13.87 | 2.3 | 141.0 | 137.0 |
| Total | 2.1 | 0.11 | 33.63 | 211.1 | 17.94 | 4.34 | 84.0 | 79.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.87 | 0.15 | 83.11 | 209.51 | 9.41 | 10.87 |
| 2022 | 3.82 | 0.2 | 47.02 | 224.21 | 10.09 | 5.75 |
| 2023 | 1.53 | 0.08 | 14.99 | 209.64 | 5.86 | 1.96 |
| 2024 | 1.34 | 0.07 | 22.45 | 213.73 | 17.89 | 2.88 |
| 2025 | 1.91 | 0.1 | 17.58 | 211.16 | 11.13 | 2.28 |
| 2026 | 1.72 | 0.09 | 16.64 | 198.37 | 4.54 | 2.3 |
| IS | 2.29 | 0.12 | 41.96 | 214.27 | 17.94 | 5.37 |
| semiOS | 1.91 | 0.1 | 17.2 | 204.75 | 13.87 | 2.3 |
| Total | 2.1 | 0.11 | 33.63 | 211.1 | 17.94 | 4.34 |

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
  <Node type="add" in="CQ,G|CQ,G2|BQ,G|BQ,G2" out="s"/>
  <Node type="rolling_decay" in="s" window="36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 954 · bitmeta · af-pure-gate-2 select2 · set 1
- Title: 1h bar - Gate.io perp premium flipped (IR 0.08, balanced years) x1|x2 + Coinbase USD premium or Binance spot premium (IS strong) + liq x1
- Sentence: Spot buyers on Coinbase or Binance paying above the Binance perpetual lead the price, while retail Gate.io perps trading rich to Binance mark a crowd that gets faded; long the spot-led coins, short the Gate-chased ones.
- Params: `{"s.in": "CQ,G", "sd.window": "48"}`
- Pool corr: 0.24305424223864847  ·  mine: 0.841938056051901

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 46.27 | 180.24 | 10.35 | 7.02 | 55.0 | 51.0 |
| semiOS | 1.53 | 0.08 | 15.32 | 171.38 | 13.77 | 2.45 | 139.0 | 136.0 |
| Total | 2.29 | 0.12 | 35.87 | 177.29 | 13.77 | 5.48 | 83.0 | 79.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.06 | 0.16 | 89.07 | 178.07 | 7.16 | 13.7 |
| 2022 | 3.63 | 0.19 | 46.17 | 188.34 | 10.35 | 6.72 |
| 2023 | 1.15 | 0.06 | 10.85 | 174.71 | 7.29 | 1.7 |
| 2024 | 2.48 | 0.13 | 38.63 | 179.84 | 8.6 | 5.88 |
| 2025 | 1.72 | 0.09 | 15.32 | 176.86 | 10.87 | 2.37 |
| 2026 | 1.53 | 0.08 | 15.17 | 165.92 | 3.98 | 2.5 |
| IS | 2.48 | 0.13 | 46.27 | 180.24 | 10.35 | 7.02 |
| semiOS | 1.53 | 0.08 | 15.32 | 171.38 | 13.77 | 2.45 |
| Total | 2.29 | 0.12 | 35.87 | 177.29 | 13.77 | 5.48 |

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
  <Node type="add" in="CQ,G|CQ,G2|BQ,G|BQ,G2" out="s"/>
  <Node type="rolling_decay" in="s" window="36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 982 · bitmeta · af-pure-gate-3 select3 · set 3
- Title: 1h bar - Gate.io premium flipped + Crypto.com spot gap (390 leg) or XT Binance-side gap flipped (411 leg) z 1 week + liq x1, decay 24|36
- Sentence: Spot buyers on Crypto.com paying above the Binance perpetual, or perps rich to XT spot, signal where the price goes next, while retail Gate.io perps trading rich to Binance mark a crowd that gets faded.
- Params: `{"s.in": "GQ,X", "sd.window": "36"}`
- Pool corr: 0.3109059241242186  ·  mine: 0.7931164901589769

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 39.37 | 241.3 | 14.26 | 4.52 | 54.0 | 50.0 |
| semiOS | 2.29 | 0.12 | 29.7 | 246.2 | 8.47 | 3.3 | 140.0 | 129.0 |
| Total | 2.1 | 0.11 | 36.1 | 242.95 | 14.26 | 4.11 | 82.0 | 77.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.29 | 0.12 | 64.27 | 227.75 | 14.26 | 7.73 |
| 2022 | 2.87 | 0.15 | 35.2 | 262.72 | 5.71 | 3.67 |
| 2023 | 2.1 | 0.11 | 20.2 | 234.0 | 4.13 | 2.37 |
| 2024 | 1.91 | 0.1 | 37.69 | 240.8 | 10.36 | 4.29 |
| 2025 | 1.53 | 0.08 | 13.27 | 245.41 | 8.47 | 1.48 |
| 2026 | 4.39 | 0.23 | 45.99 | 247.02 | 3.75 | 5.1 |
| IS | 2.1 | 0.11 | 39.37 | 241.3 | 14.26 | 4.52 |
| semiOS | 2.29 | 0.12 | 29.7 | 246.2 | 8.47 | 3.3 |
| Total | 2.1 | 0.11 | 36.1 | 242.95 | 14.26 | 4.11 |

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
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="load_data_resample" in="cryptocom_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gcd"/>
  <Node type="rolling_zscore" in="gcd" window="168" out="zcd"/>
  <Node type="universe" in="zcd" universeId="MinCap20MVol2M_NF10" out="zcdu"/>
  <Node type="csznormalize" in="zcdu" out="Ccd"/>
  <Node type="fillna" in="Ccd" value="0" out="K"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_xt_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gx"/>
  <Node type="rolling_zscore" in="gx" window="168" out="zx"/>
  <Node type="universe" in="zx" universeId="MinCap20MVol2M_NF10" out="zxu"/>
  <Node type="csznormalize" in="zxu" out="Cx"/>
  <Node type="flip" in="Cx" out="CxN"/>
  <Node type="fillna" in="CxN" value="0" out="X"/>
  <Node type="add" in="G,Q" out="GQ"/>
  <Node type="add" in="GQ,K|GQ,X" out="s"/>
  <Node type="rolling_decay" in="s" window="24|36" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 985 · bitmeta · af-pure-gate-2 select5 · set 2
- Title: 1h bar - Phemex or Bitfinex premium (12 h) + Gate.io premium flipped + liq x1 (IR 0.10-0.11, 2025 weak) + Hyperliquid-vs-Binance perp gap leg (from 2024-10) both signs
- Sentence: Spot buyers paying above the Binance perpetual lead the price, retail Gate.io perps trading rich are faded, and the gap between Binance and Hyperliquid perps shows where on-chain traders lean; combine them with the liquidation reversal.
- Params: `{"vu.in": "phemex_spot_usdt_close_5m", "s.in": "VQG,Hn", "sd.window": "36"}`
- Pool corr: 0.25127951166781054  ·  mine: 0.8138586943888574
- IR estimated from pnl curve: 0.1405

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 40.72 | 206.29 | 9.39 | 5.32 | 53.0 | 51.0 |
| semiOS | 1.91 | 0.1 | 20.54 | 186.6 | 8.41 | 2.99 | 132.0 | 132.0 |
| Total | 1.91 | 0.1 | 33.98 | 199.73 | 9.39 | 4.54 | 80.0 | 78.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.63 | 0.19 | 98.21 | 213.4 | 9.01 | 12.61 |
| 2022 | 2.1 | 0.11 | 22.8 | 215.81 | 6.46 | 2.89 |
| 2023 | 1.34 | 0.07 | 13.6 | 197.54 | 4.87 | 1.89 |
| 2024 | 1.53 | 0.08 | 28.32 | 198.38 | 9.39 | 3.91 |
| 2025 | 1.15 | 0.06 | 8.11 | 182.93 | 7.91 | 1.21 |
| 2026 | 4.01 | 0.21 | 32.82 | 190.3 | 1.91 | 4.73 |
| IS | 2.1 | 0.11 | 40.72 | 206.29 | 9.39 | 5.32 |
| semiOS | 1.91 | 0.1 | 20.54 | 186.6 | 8.41 | 2.99 |
| Total | 1.91 | 0.1 | 33.98 | 199.73 | 9.39 | 4.54 |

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
  <Node type="load_data_resample" in="phemex_spot_usdt_close_5m|bitfinex_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="vu"/>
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
  <Node type="add" in="VQG,Hp|VQG,Hn" out="s"/>
  <Node type="rolling_decay" in="s" window="36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 989 · bitmeta · af-pure-gate-2 select5 · set 6
- Title: 1h bar - Phemex or Bitfinex premium (12 h) + Gate.io premium flipped + liq x1 (IR 0.10-0.11, 2025 weak) + Hyperliquid-vs-Binance perp gap leg (from 2024-10) both signs
- Sentence: Spot buyers paying above the Binance perpetual lead the price, retail Gate.io perps trading rich are faded, and the gap between Binance and Hyperliquid perps shows where on-chain traders lean; combine them with the liquidation reversal.
- Params: `{"vu.in": "bitfinex_spot_usd_close_5m", "s.in": "VQG,Hn", "sd.window": "36"}`
- Pool corr: 0.24554437689030126  ·  mine: 0.8019572767244441
- IR estimated from pnl curve: 0.1366

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 38.53 | 210.09 | 16.67 | 5.03 | 52.0 | 52.0 |
| semiOS | 2.48 | 0.13 | 26.32 | 187.82 | 10.23 | 3.88 | 137.0 | 145.0 |
| Total | 1.91 | 0.1 | 34.47 | 202.66 | 16.67 | 4.65 | 80.0 | 83.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 92.39 | 208.26 | 6.62 | 12.15 |
| 2022 | 2.87 | 0.15 | 36.54 | 212.75 | 13.7 | 4.71 |
| 2023 | -0.0 | -0.0 | -0.25 | 209.1 | 8.06 | -0.03 |
| 2024 | 1.53 | 0.08 | 25.63 | 210.19 | 14.71 | 3.34 |
| 2025 | 1.72 | 0.09 | 16.03 | 192.42 | 10.1 | 2.28 |
| 2026 | 4.2 | 0.22 | 36.47 | 183.24 | 4.23 | 5.45 |
| IS | 1.91 | 0.1 | 38.53 | 210.09 | 16.67 | 5.03 |
| semiOS | 2.48 | 0.13 | 26.32 | 187.82 | 10.23 | 3.88 |
| Total | 1.91 | 0.1 | 34.47 | 202.66 | 16.67 | 4.65 |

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
  <Node type="load_data_resample" in="phemex_spot_usdt_close_5m|bitfinex_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="vu"/>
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
  <Node type="add" in="VQG,Hp|VQG,Hn" out="s"/>
  <Node type="rolling_decay" in="s" window="36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 990 · bitmeta · af-pure-gate-2 select5 · set 7
- Title: 1h bar - Phemex or Bitfinex premium (12 h) + Gate.io premium flipped + liq x1 (IR 0.10-0.11, 2025 weak) + Hyperliquid-vs-Binance perp gap leg (from 2024-10) both signs
- Sentence: Spot buyers paying above the Binance perpetual lead the price, retail Gate.io perps trading rich are faded, and the gap between Binance and Hyperliquid perps shows where on-chain traders lean; combine them with the liquidation reversal.
- Params: `{"vu.in": "bitfinex_spot_usd_close_5m", "s.in": "VQG,Hn", "sd.window": "48"}`
- Pool corr: 0.2641538010970796  ·  mine: 0.8086277850292857

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 39.48 | 176.83 | 15.42 | 6.1 | 53.0 | 53.0 |
| semiOS | 2.48 | 0.13 | 27.03 | 156.6 | 9.25 | 4.78 | 134.0 | 142.0 |
| Total | 2.1 | 0.11 | 35.36 | 170.08 | 15.42 | 5.67 | 80.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 96.78 | 176.85 | 6.22 | 14.99 |
| 2022 | 3.06 | 0.16 | 39.84 | 178.77 | 12.43 | 6.11 |
| 2023 | -0.0 | -0.0 | -0.41 | 175.05 | 7.28 | -0.06 |
| 2024 | 1.53 | 0.08 | 22.05 | 176.6 | 14.11 | 3.42 |
| 2025 | 1.53 | 0.08 | 14.55 | 160.29 | 9.25 | 2.49 |
| 2026 | 4.59 | 0.24 | 39.37 | 152.91 | 3.13 | 7.05 |
| IS | 2.1 | 0.11 | 39.48 | 176.83 | 15.42 | 6.1 |
| semiOS | 2.48 | 0.13 | 27.03 | 156.6 | 9.25 | 4.78 |
| Total | 2.1 | 0.11 | 35.36 | 170.08 | 15.42 | 5.67 |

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
  <Node type="load_data_resample" in="phemex_spot_usdt_close_5m|bitfinex_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="vu"/>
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
  <Node type="add" in="VQG,Hp|VQG,Hn" out="s"/>
  <Node type="rolling_decay" in="s" window="36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 997 · bitmeta · af-pure-gate-3 select5 · set 2
- Title: 1h bar - Gate.io premium flipped + Hyperliquid-vs-Binance gap flipped (set 985 legs) + liq x1, alone or with the Crypto.com spot gap or the Bitso USD premium
- Sentence: Retail Gate.io perps trading rich to Binance and Binance perps trading rich to Hyperliquid both mark crowds that get faded, while spot buyers on Crypto.com or Bitso paying up lead the price; combine them with the liquidation reversal.
- Params: `{"s.in": "GQH,K", "sd.window": "36"}`
- Pool corr: 0.2748749417990475  ·  mine: 0.7932302911998323
- IR estimated from pnl curve: 0.1254

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 37.75 | 228.84 | 14.89 | 4.66 | 52.0 | 51.0 |
| semiOS | 2.29 | 0.12 | 26.56 | 194.65 | 9.65 | 3.78 | 138.0 | 142.0 |
| Total | 1.91 | 0.1 | 34.0 | 217.45 | 14.89 | 4.36 | 81.0 | 81.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.25 | 0.17 | 92.9 | 218.98 | 10.57 | 11.62 |
| 2022 | 0.76 | 0.04 | 10.85 | 243.17 | 14.89 | 1.22 |
| 2023 | 1.72 | 0.09 | 16.85 | 235.72 | 5.02 | 1.96 |
| 2024 | 1.91 | 0.1 | 30.44 | 217.47 | 10.76 | 3.83 |
| 2025 | 1.72 | 0.09 | 14.83 | 199.88 | 9.01 | 2.03 |
| 2026 | 4.2 | 0.22 | 38.15 | 189.45 | 4.73 | 5.52 |
| IS | 1.91 | 0.1 | 37.75 | 228.84 | 14.89 | 4.66 |
| semiOS | 2.29 | 0.12 | 26.56 | 194.65 | 9.65 | 3.78 |
| Total | 1.91 | 0.1 | 34.0 | 217.45 | 14.89 | 4.36 |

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
  <Node type="load_data_resample" in="binance_usdm_usdt_hyperliquid_usdm_usdc.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="hd"/>
  <Node type="rolling_mean" in="hd" window="6" out="hm"/>
  <Node type="rolling_zscore" in="hm" window="168" out="zh"/>
  <Node type="universe" in="zh" universeId="MinCap20MVol2M_NF10" out="zhu"/>
  <Node type="csznormalize" in="zhu" out="Ch"/>
  <Node type="flip" in="Ch" out="ChN"/>
  <Node type="fillna" in="ChN" value="0" out="H"/>
  <Node type="load_data_resample" in="cryptocom_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gcd"/>
  <Node type="rolling_zscore" in="gcd" window="168" out="zcd"/>
  <Node type="universe" in="zcd" universeId="MinCap20MVol2M_NF10" out="zcdu"/>
  <Node type="csznormalize" in="zcdu" out="Ccd"/>
  <Node type="fillna" in="Ccd" value="0" out="K"/>
  <Node type="load_data_resample" in="bitso_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="bu"/>
  <Node type="div" in="bu,px" out="br"/>
  <Node type="rolling_mean" in="br" window="12" out="bm"/>
  <Node type="rolling_zscore" in="bm" window="168" out="zb"/>
  <Node type="universe" in="zb" universeId="MinCap20MVol2M_NF10" out="zbu"/>
  <Node type="csznormalize" in="zbu" out="Cb"/>
  <Node type="fillna" in="Cb" value="0" out="B"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="G,Q" out="GQ"/>
  <Node type="add" in="GQ,H" out="GQH"/>
  <Node type="add" in="GQH,Q|GQH,K|GQH,B" out="s"/>
  <Node type="rolling_decay" in="s" window="36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 998 · bitmeta · af-pure-gate-3 select5 · set 3
- Title: 1h bar - Gate.io premium flipped + Hyperliquid-vs-Binance gap flipped (set 985 legs) + liq x1, alone or with the Crypto.com spot gap or the Bitso USD premium
- Sentence: Retail Gate.io perps trading rich to Binance and Binance perps trading rich to Hyperliquid both mark crowds that get faded, while spot buyers on Crypto.com or Bitso paying up lead the price; combine them with the liquidation reversal.
- Params: `{"s.in": "GQH,K", "sd.window": "48"}`
- Pool corr: 0.2872077348257757  ·  mine: 0.7722704124746914
- IR estimated from pnl curve: 0.1330

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 40.16 | 190.98 | 14.7 | 5.9 | 53.0 | 52.0 |
| semiOS | 2.29 | 0.12 | 27.13 | 161.86 | 8.4 | 4.65 | 135.0 | 140.0 |
| Total | 1.91 | 0.1 | 35.82 | 181.28 | 14.7 | 5.48 | 81.0 | 81.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.25 | 0.17 | 96.94 | 185.02 | 9.04 | 14.35 |
| 2022 | 0.96 | 0.05 | 13.92 | 204.01 | 14.7 | 1.87 |
| 2023 | 1.72 | 0.09 | 15.72 | 194.24 | 5.04 | 2.22 |
| 2024 | 2.29 | 0.12 | 34.18 | 180.65 | 7.29 | 5.18 |
| 2025 | 1.53 | 0.08 | 13.52 | 166.11 | 8.4 | 2.23 |
| 2026 | 4.59 | 0.24 | 40.61 | 157.63 | 3.58 | 7.06 |
| IS | 1.91 | 0.1 | 40.16 | 190.98 | 14.7 | 5.9 |
| semiOS | 2.29 | 0.12 | 27.13 | 161.86 | 8.4 | 4.65 |
| Total | 1.91 | 0.1 | 35.82 | 181.28 | 14.7 | 5.48 |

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
  <Node type="load_data_resample" in="binance_usdm_usdt_hyperliquid_usdm_usdc.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="hd"/>
  <Node type="rolling_mean" in="hd" window="6" out="hm"/>
  <Node type="rolling_zscore" in="hm" window="168" out="zh"/>
  <Node type="universe" in="zh" universeId="MinCap20MVol2M_NF10" out="zhu"/>
  <Node type="csznormalize" in="zhu" out="Ch"/>
  <Node type="flip" in="Ch" out="ChN"/>
  <Node type="fillna" in="ChN" value="0" out="H"/>
  <Node type="load_data_resample" in="cryptocom_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gcd"/>
  <Node type="rolling_zscore" in="gcd" window="168" out="zcd"/>
  <Node type="universe" in="zcd" universeId="MinCap20MVol2M_NF10" out="zcdu"/>
  <Node type="csznormalize" in="zcdu" out="Ccd"/>
  <Node type="fillna" in="Ccd" value="0" out="K"/>
  <Node type="load_data_resample" in="bitso_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="bu"/>
  <Node type="div" in="bu,px" out="br"/>
  <Node type="rolling_mean" in="br" window="12" out="bm"/>
  <Node type="rolling_zscore" in="bm" window="168" out="zb"/>
  <Node type="universe" in="zb" universeId="MinCap20MVol2M_NF10" out="zbu"/>
  <Node type="csznormalize" in="zbu" out="Cb"/>
  <Node type="fillna" in="Cb" value="0" out="B"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="G,Q" out="GQ"/>
  <Node type="add" in="GQ,H" out="GQH"/>
  <Node type="add" in="GQH,Q|GQH,K|GQH,B" out="s"/>
  <Node type="rolling_decay" in="s" window="36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1002 · bitmeta · af-pure-gate-3 select6 · set 1
- Title: 1h bar - Gate.io premium flipped + LBank, WhiteBIT or XT Binance-side gap flipped + Hyperliquid gap flipped (985 leg) + liq x1, decay 36|48
- Sentence: Binance perps trading rich to small spot venues or to Hyperliquid perps, and retail Gate.io perps trading rich to Binance, all mark leveraged crowds that get faded; short those coins and long the cheap ones, with the liquidation reversal.
- Params: `{"gx.in": "binance_usdm_usdt_lbank_spot_usdt.delta_mean_5m", "sd.window": "48"}`
- Pool corr: 0.2659218991022435  ·  mine: 0.8252905590332802
- IR estimated from pnl curve: 0.1279

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 36.31 | 214.04 | 13.41 | 4.68 | 54.0 | 50.0 |
| semiOS | 2.48 | 0.13 | 24.96 | 178.21 | 6.12 | 3.87 | 132.0 | 128.0 |
| Total | 1.91 | 0.1 | 32.54 | 202.09 | 13.41 | 4.41 | 80.0 | 76.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.67 | 0.14 | 72.45 | 210.82 | 9.7 | 9.42 |
| 2022 | 1.91 | 0.1 | 26.31 | 220.7 | 10.71 | 3.27 |
| 2023 | 2.1 | 0.11 | 21.67 | 216.56 | 5.76 | 2.74 |
| 2024 | 1.34 | 0.07 | 24.98 | 208.02 | 13.41 | 3.29 |
| 2025 | 1.72 | 0.09 | 14.3 | 181.81 | 6.12 | 2.15 |
| 2026 | 4.2 | 0.22 | 35.51 | 174.64 | 2.43 | 5.57 |
| IS | 1.91 | 0.1 | 36.31 | 214.04 | 13.41 | 4.68 |
| semiOS | 2.48 | 0.13 | 24.96 | 178.21 | 6.12 | 3.87 |
| Total | 1.91 | 0.1 | 32.54 | 202.09 | 13.41 | 4.41 |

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
  <Node type="load_data_resample" in="binance_usdm_usdt_lbank_spot_usdt.delta_mean_5m|binance_usdm_usdt_whitebit_spot_usdt.delta_mean_5m|binance_usdm_usdt_xt_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gx"/>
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
  <Node type="rolling_decay" in="s" window="36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1004 · bitmeta · af-pure-gate-3 select6 · set 3
- Title: 1h bar - Gate.io premium flipped + LBank, WhiteBIT or XT Binance-side gap flipped + Hyperliquid gap flipped (985 leg) + liq x1, decay 36|48
- Sentence: Binance perps trading rich to small spot venues or to Hyperliquid perps, and retail Gate.io perps trading rich to Binance, all mark leveraged crowds that get faded; short those coins and long the cheap ones, with the liquidation reversal.
- Params: `{"gx.in": "binance_usdm_usdt_whitebit_spot_usdt.delta_mean_5m", "sd.window": "48"}`
- Pool corr: 0.2490893867819578  ·  mine: 0.8756571890768435
- IR estimated from pnl curve: 0.1308

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 35.67 | 212.71 | 12.25 | 4.68 | 55.0 | 51.0 |
| semiOS | 2.1 | 0.11 | 23.1 | 175.24 | 10.34 | 3.58 | 133.0 | 131.0 |
| Total | 1.91 | 0.1 | 31.48 | 200.21 | 12.25 | 4.31 | 81.0 | 77.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.29 | 0.12 | 60.27 | 197.5 | 12.25 | 8.36 |
| 2022 | 3.25 | 0.17 | 40.45 | 231.55 | 5.04 | 4.79 |
| 2023 | -0.19 | -0.01 | -1.92 | 215.22 | 10.04 | -0.24 |
| 2024 | 2.48 | 0.13 | 44.02 | 206.5 | 6.84 | 5.84 |
| 2025 | 1.15 | 0.06 | 9.47 | 171.93 | 10.34 | 1.51 |
| 2026 | 4.39 | 0.23 | 36.6 | 178.57 | 2.27 | 5.62 |
| IS | 1.91 | 0.1 | 35.67 | 212.71 | 12.25 | 4.68 |
| semiOS | 2.1 | 0.11 | 23.1 | 175.24 | 10.34 | 3.58 |
| Total | 1.91 | 0.1 | 31.48 | 200.21 | 12.25 | 4.31 |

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
  <Node type="load_data_resample" in="binance_usdm_usdt_lbank_spot_usdt.delta_mean_5m|binance_usdm_usdt_whitebit_spot_usdt.delta_mean_5m|binance_usdm_usdt_xt_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gx"/>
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
  <Node type="rolling_decay" in="s" window="36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1005 · bitmeta · af-pure-gate-3 select6 · set 4
- Title: 1h bar - Gate.io premium flipped + LBank, WhiteBIT or XT Binance-side gap flipped + Hyperliquid gap flipped (985 leg) + liq x1, decay 36|48
- Sentence: Binance perps trading rich to small spot venues or to Hyperliquid perps, and retail Gate.io perps trading rich to Binance, all mark leveraged crowds that get faded; short those coins and long the cheap ones, with the liquidation reversal.
- Params: `{"gx.in": "binance_usdm_usdt_xt_spot_usdt.delta_mean_5m", "sd.window": "36"}`
- Pool corr: 0.30136020411782666  ·  mine: 0.8182620249144525

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 39.72 | 240.42 | 14.26 | 4.58 | 54.0 | 50.0 |
| semiOS | 3.06 | 0.16 | 33.48 | 216.19 | 5.85 | 4.24 | 136.0 | 131.0 |
| Total | 2.1 | 0.11 | 37.61 | 232.35 | 14.26 | 4.46 | 81.0 | 77.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.29 | 0.12 | 64.27 | 227.75 | 14.26 | 7.73 |
| 2022 | 2.87 | 0.15 | 35.2 | 262.72 | 5.71 | 3.67 |
| 2023 | 2.1 | 0.11 | 20.2 | 234.0 | 4.13 | 2.37 |
| 2024 | 1.91 | 0.1 | 39.15 | 237.23 | 10.36 | 4.52 |
| 2025 | 2.1 | 0.11 | 18.85 | 216.15 | 5.85 | 2.39 |
| 2026 | 5.35 | 0.28 | 48.0 | 216.25 | 3.46 | 6.08 |
| IS | 2.1 | 0.11 | 39.72 | 240.42 | 14.26 | 4.58 |
| semiOS | 3.06 | 0.16 | 33.48 | 216.19 | 5.85 | 4.24 |
| Total | 2.1 | 0.11 | 37.61 | 232.35 | 14.26 | 4.46 |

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
  <Node type="load_data_resample" in="binance_usdm_usdt_lbank_spot_usdt.delta_mean_5m|binance_usdm_usdt_whitebit_spot_usdt.delta_mean_5m|binance_usdm_usdt_xt_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gx"/>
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
  <Node type="rolling_decay" in="s" window="36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1006 · bitmeta · af-pure-gate-3 select6 · set 5
- Title: 1h bar - Gate.io premium flipped + LBank, WhiteBIT or XT Binance-side gap flipped + Hyperliquid gap flipped (985 leg) + liq x1, decay 36|48
- Sentence: Binance perps trading rich to small spot venues or to Hyperliquid perps, and retail Gate.io perps trading rich to Binance, all mark leveraged crowds that get faded; short those coins and long the cheap ones, with the liquidation reversal.
- Params: `{"gx.in": "binance_usdm_usdt_xt_spot_usdt.delta_mean_5m", "sd.window": "48"}`
- Pool corr: 0.3090986966055646  ·  mine: 0.8014419693658978

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 37.63 | 200.38 | 12.16 | 5.18 | 54.0 | 51.0 |
| semiOS | 3.06 | 0.16 | 33.8 | 178.96 | 5.58 | 5.17 | 134.0 | 131.0 |
| Total | 2.29 | 0.12 | 36.35 | 193.24 | 12.16 | 5.17 | 81.0 | 77.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.1 | 0.11 | 61.73 | 191.97 | 12.16 | 8.81 |
| 2022 | 3.06 | 0.16 | 35.9 | 218.26 | 6.21 | 4.51 |
| 2023 | 1.91 | 0.1 | 17.83 | 193.56 | 3.95 | 2.52 |
| 2024 | 2.1 | 0.11 | 35.14 | 197.73 | 10.56 | 4.87 |
| 2025 | 2.1 | 0.11 | 17.98 | 178.87 | 5.58 | 2.75 |
| 2026 | 5.54 | 0.29 | 49.51 | 179.08 | 2.67 | 7.57 |
| IS | 2.1 | 0.11 | 37.63 | 200.38 | 12.16 | 5.18 |
| semiOS | 3.06 | 0.16 | 33.8 | 178.96 | 5.58 | 5.17 |
| Total | 2.29 | 0.12 | 36.35 | 193.24 | 12.16 | 5.17 |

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
  <Node type="load_data_resample" in="binance_usdm_usdt_lbank_spot_usdt.delta_mean_5m|binance_usdm_usdt_whitebit_spot_usdt.delta_mean_5m|binance_usdm_usdt_xt_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gx"/>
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
  <Node type="rolling_decay" in="s" window="36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1009 · bitmeta · af-pure-hl-1 select2 · set 2
- Title: 1h bar - no Gate leg - Binance spot premium (set 784, 2025 IR 0.00) or Coinbase USD premium (2026 weak) + liq x1 + Hyperliquid gap flipped x1|x2 for 2025-26
- Sentence: Spot buyers on Binance or Coinbase paying above the Binance perpetual lead the price, and Binance perps trading rich to Hyperliquid perps mark a crowd that gets faded; long the spot-led coins, short the perp-rich ones, with the liquidation reversal.
- Params: `{"s.in": "PQ,H2", "sd.window": "36"}`
- Pool corr: 0.48497370921202154  ·  mine: 0.5834585489572902

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 35.92 | 206.17 | 18.96 | 4.68 | 52.0 | 54.0 |
| semiOS | 2.1 | 0.11 | 19.86 | 176.2 | 7.12 | 3.08 | 135.0 | 131.0 |
| Total | 2.1 | 0.11 | 30.54 | 196.17 | 18.96 | 4.14 | 80.0 | 79.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.1 | 0.11 | 57.23 | 205.11 | 18.96 | 7.64 |
| 2022 | 4.97 | 0.26 | 59.57 | 222.71 | 5.05 | 7.33 |
| 2023 | 0.96 | 0.05 | 8.7 | 203.11 | 9.89 | 1.17 |
| 2024 | 1.15 | 0.06 | 18.09 | 193.7 | 8.76 | 2.56 |
| 2025 | 1.34 | 0.07 | 11.12 | 175.38 | 7.12 | 1.74 |
| 2026 | 4.01 | 0.21 | 28.54 | 177.03 | 2.11 | 4.42 |
| IS | 2.1 | 0.11 | 35.92 | 206.17 | 18.96 | 4.68 |
| semiOS | 2.1 | 0.11 | 19.86 | 176.2 | 7.12 | 3.08 |
| Total | 2.1 | 0.11 | 30.54 | 196.17 | 18.96 | 4.14 |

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
  <Node type="add" in="PQ,H|PQ,H2|CQ,H|CQ,H2" out="s"/>
  <Node type="rolling_decay" in="s" window="36|72" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1010 · bitmeta · af-pure-hl-1 select2 · set 3
- Title: 1h bar - no Gate leg - Binance spot premium (set 784, 2025 IR 0.00) or Coinbase USD premium (2026 weak) + liq x1 + Hyperliquid gap flipped x1|x2 for 2025-26
- Sentence: Spot buyers on Binance or Coinbase paying above the Binance perpetual lead the price, and Binance perps trading rich to Hyperliquid perps mark a crowd that gets faded; long the spot-led coins, short the perp-rich ones, with the liquidation reversal.
- Params: `{"s.in": "PQ,H2", "sd.window": "72"}`
- Pool corr: 0.46871660526228004  ·  mine: 0.559689954557867

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 39.39 | 135.5 | 10.96 | 7.92 | 52.0 | 53.0 |
| semiOS | 1.91 | 0.1 | 18.43 | 114.88 | 5.77 | 4.38 | 132.0 | 129.0 |
| Total | 2.1 | 0.11 | 32.4 | 128.63 | 10.96 | 6.74 | 78.0 | 78.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.48 | 0.13 | 66.24 | 133.73 | 10.41 | 13.57 |
| 2022 | 4.39 | 0.23 | 51.42 | 147.39 | 5.26 | 9.56 |
| 2023 | 0.19 | 0.01 | 1.63 | 133.16 | 10.96 | 0.34 |
| 2024 | 2.1 | 0.11 | 38.32 | 127.7 | 9.46 | 8.22 |
| 2025 | 1.34 | 0.07 | 10.4 | 113.74 | 5.77 | 2.51 |
| 2026 | 4.01 | 0.21 | 26.37 | 116.04 | 1.54 | 6.23 |
| IS | 2.29 | 0.12 | 39.39 | 135.5 | 10.96 | 7.92 |
| semiOS | 1.91 | 0.1 | 18.43 | 114.88 | 5.77 | 4.38 |
| Total | 2.1 | 0.11 | 32.4 | 128.63 | 10.96 | 6.74 |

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
  <Node type="add" in="PQ,H|PQ,H2|CQ,H|CQ,H2" out="s"/>
  <Node type="rolling_decay" in="s" window="36|72" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1011 · bitmeta · af-pure-hl-1 select2 · set 4
- Title: 1h bar - no Gate leg - Binance spot premium (set 784, 2025 IR 0.00) or Coinbase USD premium (2026 weak) + liq x1 + Hyperliquid gap flipped x1|x2 for 2025-26
- Sentence: Spot buyers on Binance or Coinbase paying above the Binance perpetual lead the price, and Binance perps trading rich to Hyperliquid perps mark a crowd that gets faded; long the spot-led coins, short the perp-rich ones, with the liquidation reversal.
- Params: `{"s.in": "CQ,H", "sd.window": "36"}`
- Pool corr: 0.4610300429658012  ·  mine: 0.4766577393911803

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 48.62 | 207.29 | 17.65 | 6.39 | 55.0 | 47.0 |
| semiOS | 2.87 | 0.15 | 22.42 | 179.44 | 6.02 | 3.43 | 155.0 | 139.0 |
| Total | 2.48 | 0.13 | 39.8 | 198.0 | 17.65 | 5.39 | 88.0 | 78.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.67 | 0.14 | 80.22 | 204.54 | 17.65 | 10.75 |
| 2022 | 4.78 | 0.25 | 62.82 | 219.17 | 7.0 | 7.85 |
| 2023 | 1.91 | 0.1 | 19.27 | 204.51 | 6.65 | 2.58 |
| 2024 | 1.72 | 0.09 | 31.74 | 200.87 | 10.32 | 4.33 |
| 2025 | 3.44 | 0.18 | 33.78 | 178.76 | 6.02 | 5.18 |
| 2026 | 1.34 | 0.07 | 10.96 | 180.13 | 4.26 | 1.67 |
| IS | 2.48 | 0.13 | 48.62 | 207.29 | 17.65 | 6.39 |
| semiOS | 2.87 | 0.15 | 22.42 | 179.44 | 6.02 | 3.43 |
| Total | 2.48 | 0.13 | 39.8 | 198.0 | 17.65 | 5.39 |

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
  <Node type="add" in="PQ,H|PQ,H2|CQ,H|CQ,H2" out="s"/>
  <Node type="rolling_decay" in="s" window="36|72" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1013 · bitmeta · af-pure-hl-1 select2 · set 6
- Title: 1h bar - no Gate leg - Binance spot premium (set 784, 2025 IR 0.00) or Coinbase USD premium (2026 weak) + liq x1 + Hyperliquid gap flipped x1|x2 for 2025-26
- Sentence: Spot buyers on Binance or Coinbase paying above the Binance perpetual lead the price, and Binance perps trading rich to Hyperliquid perps mark a crowd that gets faded; long the spot-led coins, short the perp-rich ones, with the liquidation reversal.
- Params: `{"s.in": "CQ,H2", "sd.window": "36"}`
- Pool corr: 0.509077405138642  ·  mine: 0.5237840015170103

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 48.2 | 206.79 | 17.65 | 6.34 | 55.0 | 47.0 |
| semiOS | 2.67 | 0.14 | 22.86 | 169.42 | 7.63 | 3.7 | 154.0 | 142.0 |
| Total | 2.48 | 0.13 | 39.71 | 194.32 | 17.65 | 5.46 | 88.0 | 79.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.67 | 0.14 | 80.22 | 204.54 | 17.65 | 10.75 |
| 2022 | 4.78 | 0.25 | 62.82 | 219.17 | 7.0 | 7.85 |
| 2023 | 1.91 | 0.1 | 19.27 | 204.51 | 6.65 | 2.58 |
| 2024 | 1.72 | 0.09 | 30.27 | 198.86 | 10.32 | 4.17 |
| 2025 | 2.87 | 0.15 | 27.69 | 167.48 | 7.63 | 4.53 |
| 2026 | 2.29 | 0.12 | 17.96 | 171.39 | 3.32 | 2.87 |
| IS | 2.48 | 0.13 | 48.2 | 206.79 | 17.65 | 6.34 |
| semiOS | 2.67 | 0.14 | 22.86 | 169.42 | 7.63 | 3.7 |
| Total | 2.48 | 0.13 | 39.71 | 194.32 | 17.65 | 5.46 |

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
  <Node type="add" in="PQ,H|PQ,H2|CQ,H|CQ,H2" out="s"/>
  <Node type="rolling_decay" in="s" window="36|72" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1014 · bitmeta · af-pure-hl-1 select2 · set 7
- Title: 1h bar - no Gate leg - Binance spot premium (set 784, 2025 IR 0.00) or Coinbase USD premium (2026 weak) + liq x1 + Hyperliquid gap flipped x1|x2 for 2025-26
- Sentence: Spot buyers on Binance or Coinbase paying above the Binance perpetual lead the price, and Binance perps trading rich to Hyperliquid perps mark a crowd that gets faded; long the spot-led coins, short the perp-rich ones, with the liquidation reversal.
- Params: `{"s.in": "CQ,H2", "sd.window": "72"}`
- Pool corr: 0.50075653642253  ·  mine: 0.5046261401243312

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 50.28 | 133.4 | 13.52 | 10.45 | 58.0 | 49.0 |
| semiOS | 2.29 | 0.12 | 18.15 | 110.02 | 5.48 | 4.54 | 146.0 | 137.0 |
| Total | 2.29 | 0.12 | 39.53 | 125.6 | 13.52 | 8.47 | 87.0 | 78.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.63 | 0.19 | 106.23 | 127.37 | 13.52 | 22.85 |
| 2022 | 3.82 | 0.2 | 51.42 | 144.1 | 8.39 | 9.78 |
| 2023 | 0.57 | 0.03 | 6.39 | 132.67 | 12.16 | 1.32 |
| 2024 | 1.91 | 0.1 | 36.91 | 129.42 | 9.56 | 7.81 |
| 2025 | 2.48 | 0.13 | 22.47 | 108.22 | 5.48 | 5.69 |
| 2026 | 1.91 | 0.1 | 13.75 | 111.83 | 4.63 | 3.37 |
| IS | 2.48 | 0.13 | 50.28 | 133.4 | 13.52 | 10.45 |
| semiOS | 2.29 | 0.12 | 18.15 | 110.02 | 5.48 | 4.54 |
| Total | 2.29 | 0.12 | 39.53 | 125.6 | 13.52 | 8.47 |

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
  <Node type="add" in="PQ,H|PQ,H2|CQ,H|CQ,H2" out="s"/>
  <Node type="rolling_decay" in="s" window="36|72" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1015 · bitmeta · af-pure-hl-1 select3 · set 0
- Title: 1h bar - no Gate leg - Phemex, Bitfinex or Bitso premium over Binance perp (12 h) + liq x1 + Hyperliquid gap flipped x2 (set 1009 recipe), decay 36|72
- Sentence: Spot buyers on Phemex, Bitfinex or Bitso paying above the Binance perpetual lead the price, and Binance perps trading rich to Hyperliquid perps mark a crowd that gets faded; long the spot-led coins, short the perp-rich ones, with the liquidation reversal.
- Params: `{"vu.in": "phemex_spot_usdt_close_5m", "sd.window": "36"}`
- Pool corr: 0.41461824548569726  ·  mine: 0.7431006618536999

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 41.09 | 192.86 | 12.11 | 5.67 | 54.0 | 50.0 |
| semiOS | 2.29 | 0.12 | 20.09 | 168.23 | 6.41 | 3.24 | 134.0 | 134.0 |
| Total | 2.1 | 0.11 | 34.07 | 184.65 | 12.11 | 4.86 | 81.0 | 78.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.06 | 0.16 | 90.08 | 207.9 | 12.11 | 11.87 |
| 2022 | 2.48 | 0.13 | 29.69 | 203.58 | 4.92 | 4.0 |
| 2023 | 1.34 | 0.07 | 13.87 | 180.78 | 5.06 | 2.1 |
| 2024 | 1.72 | 0.09 | 30.67 | 179.14 | 9.84 | 4.69 |
| 2025 | 1.91 | 0.1 | 14.34 | 163.07 | 6.41 | 2.41 |
| 2026 | 3.63 | 0.19 | 25.76 | 173.41 | 2.4 | 4.07 |
| IS | 2.1 | 0.11 | 41.09 | 192.86 | 12.11 | 5.67 |
| semiOS | 2.29 | 0.12 | 20.09 | 168.23 | 6.41 | 3.24 |
| Total | 2.1 | 0.11 | 34.07 | 184.65 | 12.11 | 4.86 |

```xml
<Nodes>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="load_data_resample" in="phemex_spot_usdt_close_5m|bitfinex_spot_usd_close_5m|bitso_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="vu"/>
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
  <Node type="fillna" in="ChN" value="0" out="H"/>
  <Node type="add" in="H,H" out="H2"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="V,Q" out="VQ"/>
  <Node type="add" in="VQ,H2" out="s"/>
  <Node type="rolling_decay" in="s" window="36|72" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1016 · bitmeta · af-pure-hl-1 select3 · set 1
- Title: 1h bar - no Gate leg - Phemex, Bitfinex or Bitso premium over Binance perp (12 h) + liq x1 + Hyperliquid gap flipped x2 (set 1009 recipe), decay 36|72
- Sentence: Spot buyers on Phemex, Bitfinex or Bitso paying above the Binance perpetual lead the price, and Binance perps trading rich to Hyperliquid perps mark a crowd that gets faded; long the spot-led coins, short the perp-rich ones, with the liquidation reversal.
- Params: `{"vu.in": "phemex_spot_usdt_close_5m", "sd.window": "72"}`
- Pool corr: 0.41214035011401484  ·  mine: 0.6804419961211512
- IR estimated from pnl curve: 0.1258

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 43.03 | 127.87 | 10.43 | 9.02 | 55.0 | 51.0 |
| semiOS | 1.91 | 0.1 | 16.1 | 111.04 | 5.32 | 3.94 | 131.0 | 133.0 |
| Total | 1.91 | 0.1 | 34.06 | 122.26 | 10.43 | 7.33 | 80.0 | 78.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.82 | 0.2 | 113.43 | 133.3 | 8.81 | 23.31 |
| 2022 | 1.91 | 0.1 | 21.25 | 137.26 | 5.37 | 4.24 |
| 2023 | 1.15 | 0.06 | 12.01 | 121.23 | 4.85 | 2.71 |
| 2024 | 1.34 | 0.07 | 25.59 | 119.66 | 10.43 | 5.86 |
| 2025 | 1.53 | 0.08 | 11.92 | 107.04 | 5.32 | 3.05 |
| 2026 | 2.87 | 0.15 | 20.15 | 115.05 | 3.44 | 4.8 |
| IS | 2.1 | 0.11 | 43.03 | 127.87 | 10.43 | 9.02 |
| semiOS | 1.91 | 0.1 | 16.1 | 111.04 | 5.32 | 3.94 |
| Total | 1.91 | 0.1 | 34.06 | 122.26 | 10.43 | 7.33 |

```xml
<Nodes>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="load_data_resample" in="phemex_spot_usdt_close_5m|bitfinex_spot_usd_close_5m|bitso_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="vu"/>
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
  <Node type="fillna" in="ChN" value="0" out="H"/>
  <Node type="add" in="H,H" out="H2"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="V,Q" out="VQ"/>
  <Node type="add" in="VQ,H2" out="s"/>
  <Node type="rolling_decay" in="s" window="36|72" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1017 · bitmeta · af-pure-hl-1 select3 · set 2
- Title: 1h bar - no Gate leg - Phemex, Bitfinex or Bitso premium over Binance perp (12 h) + liq x1 + Hyperliquid gap flipped x2 (set 1009 recipe), decay 36|72
- Sentence: Spot buyers on Phemex, Bitfinex or Bitso paying above the Binance perpetual lead the price, and Binance perps trading rich to Hyperliquid perps mark a crowd that gets faded; long the spot-led coins, short the perp-rich ones, with the liquidation reversal.
- Params: `{"vu.in": "bitfinex_spot_usd_close_5m", "sd.window": "36"}`
- Pool corr: 0.4870250464282971  ·  mine: 0.6836486307419606
- IR estimated from pnl curve: 0.1318

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 37.43 | 194.28 | 16.39 | 5.2 | 48.0 | 47.0 |
| semiOS | 2.67 | 0.14 | 25.84 | 161.53 | 9.24 | 4.38 | 145.0 | 151.0 |
| Total | 1.91 | 0.1 | 33.56 | 183.35 | 16.39 | 4.92 | 80.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.87 | 0.15 | 85.34 | 200.16 | 10.67 | 11.68 |
| 2022 | 3.44 | 0.18 | 45.22 | 195.55 | 11.19 | 6.34 |
| 2023 | 0.0 | 0.0 | 0.78 | 192.83 | 16.39 | 0.11 |
| 2024 | 1.34 | 0.07 | 18.43 | 188.48 | 14.61 | 2.68 |
| 2025 | 2.29 | 0.12 | 23.65 | 158.43 | 9.24 | 4.09 |
| 2026 | 3.63 | 0.19 | 27.96 | 164.64 | 2.8 | 4.65 |
| IS | 1.91 | 0.1 | 37.43 | 194.28 | 16.39 | 5.2 |
| semiOS | 2.67 | 0.14 | 25.84 | 161.53 | 9.24 | 4.38 |
| Total | 1.91 | 0.1 | 33.56 | 183.35 | 16.39 | 4.92 |

```xml
<Nodes>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="load_data_resample" in="phemex_spot_usdt_close_5m|bitfinex_spot_usd_close_5m|bitso_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="vu"/>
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
  <Node type="fillna" in="ChN" value="0" out="H"/>
  <Node type="add" in="H,H" out="H2"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="V,Q" out="VQ"/>
  <Node type="add" in="VQ,H2" out="s"/>
  <Node type="rolling_decay" in="s" window="36|72" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1018 · bitmeta · af-pure-hl-1 select3 · set 3
- Title: 1h bar - no Gate leg - Phemex, Bitfinex or Bitso premium over Binance perp (12 h) + liq x1 + Hyperliquid gap flipped x2 (set 1009 recipe), decay 36|72
- Sentence: Spot buyers on Phemex, Bitfinex or Bitso paying above the Binance perpetual lead the price, and Binance perps trading rich to Hyperliquid perps mark a crowd that gets faded; long the spot-led coins, short the perp-rich ones, with the liquidation reversal.
- Params: `{"vu.in": "bitfinex_spot_usd_close_5m", "sd.window": "72"}`
- Pool corr: 0.5037215895772855  ·  mine: 0.6639077943788649

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 43.46 | 126.46 | 15.86 | 9.45 | 52.0 | 52.0 |
| semiOS | 2.48 | 0.13 | 24.14 | 105.18 | 7.18 | 6.27 | 140.0 | 147.0 |
| Total | 2.1 | 0.11 | 37.05 | 119.35 | 15.86 | 8.4 | 81.0 | 83.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.63 | 0.19 | 109.18 | 124.57 | 9.83 | 24.01 |
| 2022 | 3.63 | 0.19 | 46.82 | 130.53 | 8.06 | 9.83 |
| 2023 | -0.19 | -0.01 | -3.27 | 126.97 | 15.86 | -0.71 |
| 2024 | 1.15 | 0.06 | 21.37 | 123.69 | 10.67 | 4.73 |
| 2025 | 2.1 | 0.11 | 20.17 | 102.56 | 7.18 | 5.39 |
| 2026 | 3.82 | 0.2 | 28.02 | 107.81 | 2.37 | 7.12 |
| IS | 2.1 | 0.11 | 43.46 | 126.46 | 15.86 | 9.45 |
| semiOS | 2.48 | 0.13 | 24.14 | 105.18 | 7.18 | 6.27 |
| Total | 2.1 | 0.11 | 37.05 | 119.35 | 15.86 | 8.4 |

```xml
<Nodes>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="load_data_resample" in="phemex_spot_usdt_close_5m|bitfinex_spot_usd_close_5m|bitso_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="vu"/>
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
  <Node type="fillna" in="ChN" value="0" out="H"/>
  <Node type="add" in="H,H" out="H2"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="V,Q" out="VQ"/>
  <Node type="add" in="VQ,H2" out="s"/>
  <Node type="rolling_decay" in="s" window="36|72" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1022 · bitmeta · af-pure-hl-2 select2 · set 1
- Title: 1h bar - Hyperliquid gap flipped x1 + liq x1 + one IS leg - Crypto.com spot gap, Gate.io-minus-Binance funding differential, or basis level flipped, decay 24|48
- Sentence: Binance perps trading rich to Hyperliquid perps mark a crowd that gets faded; pair that with Crypto.com spot leading, funding on Gate.io running above Binance, or a perp basis rich to its own week, and the liquidation reversal.
- Params: `{"s.in": "HQ,K", "sd.window": "48"}`
- Pool corr: 0.46259837669666376  ·  mine: 0.7468072528040524

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 53.12 | 183.16 | 20.46 | 8.28 | 51.0 | 50.0 |
| semiOS | 2.87 | 0.15 | 28.82 | 149.32 | 7.94 | 5.28 | 146.0 | 143.0 |
| Total | 2.1 | 0.11 | 44.98 | 171.87 | 20.46 | 7.27 | 83.0 | 81.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 131.65 | 172.69 | 9.84 | 20.89 |
| 2022 | 1.15 | 0.06 | 23.18 | 191.86 | 20.46 | 3.31 |
| 2023 | 1.53 | 0.08 | 16.39 | 197.76 | 12.22 | 2.27 |
| 2024 | 2.29 | 0.12 | 41.13 | 170.28 | 6.99 | 6.62 |
| 2025 | 2.48 | 0.13 | 24.89 | 148.64 | 7.94 | 4.59 |
| 2026 | 4.01 | 0.21 | 32.63 | 150.01 | 3.37 | 5.96 |
| IS | 2.1 | 0.11 | 53.12 | 183.16 | 20.46 | 8.28 |
| semiOS | 2.87 | 0.15 | 28.82 | 149.32 | 7.94 | 5.28 |
| Total | 2.1 | 0.11 | 44.98 | 171.87 | 20.46 | 7.27 |

```xml
<Nodes>
  <Node type="load_data_resample" in="binance_usdm_usdt_hyperliquid_usdm_usdc.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="hd"/>
  <Node type="rolling_mean" in="hd" window="6" out="hm"/>
  <Node type="rolling_zscore" in="hm" window="168" out="zh"/>
  <Node type="universe" in="zh" universeId="MinCap20MVol2M_NF10" out="zhu"/>
  <Node type="csznormalize" in="zhu" out="Ch"/>
  <Node type="flip" in="Ch" out="ChN"/>
  <Node type="fillna" in="ChN" value="0" out="H"/>
  <Node type="load_data_resample" in="cryptocom_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gcd"/>
  <Node type="rolling_zscore" in="gcd" window="168" out="zcd"/>
  <Node type="universe" in="zcd" universeId="MinCap20MVol2M_NF10" out="zcdu"/>
  <Node type="csznormalize" in="zcdu" out="Ccd"/>
  <Node type="fillna" in="Ccd" value="0" out="K"/>
  <Node type="load_data_resample" in="gateio_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fo"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fb"/>
  <Node type="flip" in="fb" out="fbN"/>
  <Node type="add" in="fo,fbN" out="fd"/>
  <Node type="rolling_mean" in="fd" window="24" out="fm"/>
  <Node type="rolling_zscore" in="fm" window="168" out="zf"/>
  <Node type="universe" in="zf" universeId="MinCap20MVol2M_NF10" out="zfu"/>
  <Node type="csznormalize" in="zfu" out="Cf"/>
  <Node type="fillna" in="Cf" value="0" out="F"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_DerivativeTicker_5m.basis_bps" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="b"/>
  <Node type="rolling_mean" in="b" window="6" out="bm"/>
  <Node type="rolling_zscore" in="bm" window="168" out="zb"/>
  <Node type="universe" in="zb" universeId="MinCap20MVol2M_NF10" out="zbu"/>
  <Node type="csznormalize" in="zbu" out="Cb"/>
  <Node type="flip" in="Cb" out="CbN"/>
  <Node type="fillna" in="CbN" value="0" out="Bn"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="H,Q" out="HQ"/>
  <Node type="add" in="HQ,K|HQ,F|HQ,Bn" out="s"/>
  <Node type="rolling_decay" in="s" window="24|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1025 · bitmeta · af-pure-hl-2 select2 · set 4
- Title: 1h bar - Hyperliquid gap flipped x1 + liq x1 + one IS leg - Crypto.com spot gap, Gate.io-minus-Binance funding differential, or basis level flipped, decay 24|48
- Sentence: Binance perps trading rich to Hyperliquid perps mark a crowd that gets faded; pair that with Crypto.com spot leading, funding on Gate.io running above Binance, or a perp basis rich to its own week, and the liquidation reversal.
- Params: `{"s.in": "HQ,Bn", "sd.window": "24"}`
- Pool corr: 0.44213326484434645  ·  mine: 0.7513338012797464

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.87 | 0.15 | 47.3 | 250.35 | 22.67 | 5.09 | 52.0 | 55.0 |
| semiOS | 2.1 | 0.11 | 20.55 | 234.96 | 6.5 | 2.41 | 127.0 | 130.0 |
| Total | 2.67 | 0.14 | 38.3 | 245.23 | 22.67 | 4.18 | 77.0 | 80.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.34 | 0.07 | 37.27 | 241.21 | 22.67 | 4.23 |
| 2022 | 7.07 | 0.37 | 84.05 | 268.98 | 3.96 | 8.56 |
| 2023 | 3.25 | 0.17 | 31.51 | 247.2 | 5.88 | 3.49 |
| 2024 | 1.91 | 0.1 | 35.93 | 244.04 | 5.82 | 4.03 |
| 2025 | 1.72 | 0.09 | 15.89 | 237.97 | 6.5 | 1.83 |
| 2026 | 2.87 | 0.15 | 25.16 | 231.99 | 3.28 | 2.97 |
| IS | 2.87 | 0.15 | 47.3 | 250.35 | 22.67 | 5.09 |
| semiOS | 2.1 | 0.11 | 20.55 | 234.96 | 6.5 | 2.41 |
| Total | 2.67 | 0.14 | 38.3 | 245.23 | 22.67 | 4.18 |

```xml
<Nodes>
  <Node type="load_data_resample" in="binance_usdm_usdt_hyperliquid_usdm_usdc.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="hd"/>
  <Node type="rolling_mean" in="hd" window="6" out="hm"/>
  <Node type="rolling_zscore" in="hm" window="168" out="zh"/>
  <Node type="universe" in="zh" universeId="MinCap20MVol2M_NF10" out="zhu"/>
  <Node type="csznormalize" in="zhu" out="Ch"/>
  <Node type="flip" in="Ch" out="ChN"/>
  <Node type="fillna" in="ChN" value="0" out="H"/>
  <Node type="load_data_resample" in="cryptocom_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gcd"/>
  <Node type="rolling_zscore" in="gcd" window="168" out="zcd"/>
  <Node type="universe" in="zcd" universeId="MinCap20MVol2M_NF10" out="zcdu"/>
  <Node type="csznormalize" in="zcdu" out="Ccd"/>
  <Node type="fillna" in="Ccd" value="0" out="K"/>
  <Node type="load_data_resample" in="gateio_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fo"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fb"/>
  <Node type="flip" in="fb" out="fbN"/>
  <Node type="add" in="fo,fbN" out="fd"/>
  <Node type="rolling_mean" in="fd" window="24" out="fm"/>
  <Node type="rolling_zscore" in="fm" window="168" out="zf"/>
  <Node type="universe" in="zf" universeId="MinCap20MVol2M_NF10" out="zfu"/>
  <Node type="csznormalize" in="zfu" out="Cf"/>
  <Node type="fillna" in="Cf" value="0" out="F"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_DerivativeTicker_5m.basis_bps" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="b"/>
  <Node type="rolling_mean" in="b" window="6" out="bm"/>
  <Node type="rolling_zscore" in="bm" window="168" out="zb"/>
  <Node type="universe" in="zb" universeId="MinCap20MVol2M_NF10" out="zbu"/>
  <Node type="csznormalize" in="zbu" out="Cb"/>
  <Node type="flip" in="Cb" out="CbN"/>
  <Node type="fillna" in="CbN" value="0" out="Bn"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="H,Q" out="HQ"/>
  <Node type="add" in="HQ,K|HQ,F|HQ,Bn" out="s"/>
  <Node type="rolling_decay" in="s" window="24|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1026 · bitmeta · af-pure-hl-2 select2 · set 5
- Title: 1h bar - Hyperliquid gap flipped x1 + liq x1 + one IS leg - Crypto.com spot gap, Gate.io-minus-Binance funding differential, or basis level flipped, decay 24|48
- Sentence: Binance perps trading rich to Hyperliquid perps mark a crowd that gets faded; pair that with Crypto.com spot leading, funding on Gate.io running above Binance, or a perp basis rich to its own week, and the liquidation reversal.
- Params: `{"s.in": "HQ,Bn", "sd.window": "48"}`
- Pool corr: 0.49606809845275185  ·  mine: 0.7618395840970514

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.67 | 0.14 | 45.8 | 165.39 | 16.46 | 7.49 | 52.0 | 54.0 |
| semiOS | 2.29 | 0.12 | 21.48 | 152.42 | 6.57 | 3.86 | 126.0 | 129.0 |
| Total | 2.48 | 0.13 | 37.65 | 161.07 | 16.46 | 6.28 | 76.0 | 79.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.53 | 0.08 | 42.69 | 164.44 | 16.46 | 7.11 |
| 2022 | 6.3 | 0.33 | 73.49 | 176.41 | 4.35 | 11.41 |
| 2023 | 1.91 | 0.1 | 17.98 | 160.26 | 5.42 | 3.07 |
| 2024 | 2.67 | 0.14 | 48.84 | 160.45 | 6.87 | 8.34 |
| 2025 | 1.91 | 0.1 | 16.94 | 153.42 | 6.57 | 3.03 |
| 2026 | 3.25 | 0.17 | 25.95 | 151.43 | 3.45 | 4.69 |
| IS | 2.67 | 0.14 | 45.8 | 165.39 | 16.46 | 7.49 |
| semiOS | 2.29 | 0.12 | 21.48 | 152.42 | 6.57 | 3.86 |
| Total | 2.48 | 0.13 | 37.65 | 161.07 | 16.46 | 6.28 |

```xml
<Nodes>
  <Node type="load_data_resample" in="binance_usdm_usdt_hyperliquid_usdm_usdc.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="hd"/>
  <Node type="rolling_mean" in="hd" window="6" out="hm"/>
  <Node type="rolling_zscore" in="hm" window="168" out="zh"/>
  <Node type="universe" in="zh" universeId="MinCap20MVol2M_NF10" out="zhu"/>
  <Node type="csznormalize" in="zhu" out="Ch"/>
  <Node type="flip" in="Ch" out="ChN"/>
  <Node type="fillna" in="ChN" value="0" out="H"/>
  <Node type="load_data_resample" in="cryptocom_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gcd"/>
  <Node type="rolling_zscore" in="gcd" window="168" out="zcd"/>
  <Node type="universe" in="zcd" universeId="MinCap20MVol2M_NF10" out="zcdu"/>
  <Node type="csznormalize" in="zcdu" out="Ccd"/>
  <Node type="fillna" in="Ccd" value="0" out="K"/>
  <Node type="load_data_resample" in="gateio_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fo"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fb"/>
  <Node type="flip" in="fb" out="fbN"/>
  <Node type="add" in="fo,fbN" out="fd"/>
  <Node type="rolling_mean" in="fd" window="24" out="fm"/>
  <Node type="rolling_zscore" in="fm" window="168" out="zf"/>
  <Node type="universe" in="zf" universeId="MinCap20MVol2M_NF10" out="zfu"/>
  <Node type="csznormalize" in="zfu" out="Cf"/>
  <Node type="fillna" in="Cf" value="0" out="F"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_DerivativeTicker_5m.basis_bps" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="b"/>
  <Node type="rolling_mean" in="b" window="6" out="bm"/>
  <Node type="rolling_zscore" in="bm" window="168" out="zb"/>
  <Node type="universe" in="zb" universeId="MinCap20MVol2M_NF10" out="zbu"/>
  <Node type="csznormalize" in="zbu" out="Cb"/>
  <Node type="flip" in="Cb" out="CbN"/>
  <Node type="fillna" in="CbN" value="0" out="Bn"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="H,Q" out="HQ"/>
  <Node type="add" in="HQ,K|HQ,F|HQ,Bn" out="s"/>
  <Node type="rolling_decay" in="s" window="24|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1045 · bitmeta · af-pure-cb-3 select4 · set 4
- Title: 1h bar - 2 x Coinbase USD premium + liq x1 + Gate.io funding differential (2026 0.03) and-or whale concentration flipped (semiOS 3.4), decay 36|48
- Sentence: Coinbase buyers paying above the Binance perpetual lead the price; a Gate.io funding rate above Binance's and a long side resting on a few large top traders mark crowds that get faded; combine them with the liquidation reversal.
- Params: `{"s.in": "CQF,W", "sd.window": "36"}`
- Pool corr: 0.3585809156197834  ·  mine: 0.7243471947659079

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 33.32 | 148.93 | 25.65 | 6.02 | 52.0 | 53.0 |
| semiOS | 3.25 | 0.17 | 24.7 | 138.24 | 5.03 | 4.89 | 128.0 | 126.0 |
| Total | 2.1 | 0.11 | 30.33 | 145.37 | 25.65 | 5.62 | 77.0 | 77.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.34 | 0.07 | 41.21 | 160.02 | 25.65 | 7.06 |
| 2022 | 5.73 | 0.3 | 59.71 | 153.02 | 3.68 | 10.69 |
| 2023 | 0.57 | 0.03 | 3.89 | 143.29 | 8.22 | 0.74 |
| 2024 | 1.53 | 0.08 | 27.81 | 139.38 | 10.11 | 5.47 |
| 2025 | 3.06 | 0.16 | 24.64 | 139.02 | 3.46 | 4.86 |
| 2026 | 3.25 | 0.17 | 24.72 | 137.48 | 5.03 | 4.93 |
| IS | 1.91 | 0.1 | 33.32 | 148.93 | 25.65 | 6.02 |
| semiOS | 3.25 | 0.17 | 24.7 | 138.24 | 5.03 | 4.89 |
| Total | 2.1 | 0.11 | 30.33 | 145.37 | 25.65 | 5.62 |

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
  <Node type="add" in="CQ,F|CQ,W|CQF,W" out="s"/>
  <Node type="rolling_decay" in="s" window="36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1046 · bitmeta · af-pure-cb-3 select4 · set 5
- Title: 1h bar - 2 x Coinbase USD premium + liq x1 + Gate.io funding differential (2026 0.03) and-or whale concentration flipped (semiOS 3.4), decay 36|48
- Sentence: Coinbase buyers paying above the Binance perpetual lead the price; a Gate.io funding rate above Binance's and a long side resting on a few large top traders mark crowds that get faded; combine them with the liquidation reversal.
- Params: `{"s.in": "CQF,W", "sd.window": "48"}`
- Pool corr: 0.34829989758339075  ·  mine: 0.6876034547379318
- IR estimated from pnl curve: 0.1368

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 32.69 | 125.32 | 25.18 | 7.04 | 52.0 | 52.0 |
| semiOS | 3.06 | 0.16 | 25.16 | 117.18 | 4.58 | 5.88 | 128.0 | 126.0 |
| Total | 1.91 | 0.1 | 30.05 | 122.6 | 25.18 | 6.62 | 77.0 | 77.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.34 | 0.07 | 41.54 | 135.8 | 25.18 | 8.38 |
| 2022 | 5.16 | 0.27 | 54.02 | 128.39 | 3.67 | 11.53 |
| 2023 | 0.19 | 0.01 | 1.19 | 120.17 | 8.54 | 0.27 |
| 2024 | 1.72 | 0.09 | 33.28 | 116.91 | 9.58 | 7.8 |
| 2025 | 2.87 | 0.15 | 22.4 | 117.45 | 3.51 | 5.23 |
| 2026 | 3.63 | 0.19 | 27.89 | 116.91 | 4.58 | 6.54 |
| IS | 1.91 | 0.1 | 32.69 | 125.32 | 25.18 | 7.04 |
| semiOS | 3.06 | 0.16 | 25.16 | 117.18 | 4.58 | 5.88 |
| Total | 1.91 | 0.1 | 30.05 | 122.6 | 25.18 | 6.62 |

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
  <Node type="add" in="CQ,F|CQ,W|CQF,W" out="s"/>
  <Node type="rolling_decay" in="s" window="36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```
