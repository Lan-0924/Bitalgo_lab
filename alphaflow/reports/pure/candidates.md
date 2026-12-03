# Pure alpha candidates (2026-12-03 20:43)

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

## set_id 374 · bitmeta · af-pure-liq-3 select6 · set 3 · SUBMITTED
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

## set_id 391 · bitmeta · af-pure-cdc-1 select4 · set 0 · SUBMITTED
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

## set_id 489 · bitmeta · af-pure-gap-3 select3 · set 0 · SUBMITTED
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

## set_id 667 · bitmeta · af-pure-usd-2 select7 · set 0 · SUBMITTED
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

## set_id 709 · bitmeta · af-pure-usd-4 select2 · set 1 · SUBMITTED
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

## set_id 953 · bitmeta · af-pure-gate-2 select2 · set 0 · SUBMITTED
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

## set_id 1045 · bitmeta · af-pure-cb-3 select4 · set 4 · SUBMITTED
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

## set_id 1293 · bitmeta · af-pure-news-8 select8 · set 1
- Title: 1h bar - set 1230 recipe plus a fourth leg (liquidation x2, title tone 3 days, body x2), decay 12|16|20
- Sentence: When the Binance perpetual runs rich against OKX spot the premium closes, coins whose news articles read upbeat keep drawing buyers, and coins just flushed by long liquidations recover; combine the three.
- Params: `{"s.in": "GTbQ,Q", "sd.window": "16"}`
- Pool corr: 0.5081277109113105  ·  mine: 0.9667901641129703

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 37.28 | 229.88 | 18.39 | 4.35 | 45.0 | 63.0 |
| semiOS | 2.87 | 0.15 | 31.28 | 246.6 | 7.01 | 3.7 | 117.0 | 153.0 |
| Total | 2.1 | 0.11 | 35.16 | 235.47 | 18.39 | 4.12 | 69.0 | 93.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.1 | 0.11 | 57.96 | 239.48 | 15.49 | 6.63 |
| 2022 | 3.63 | 0.19 | 48.76 | 248.45 | 5.73 | 5.38 |
| 2023 | 1.53 | 0.08 | 18.85 | 218.68 | 10.01 | 2.36 |
| 2024 | 0.96 | 0.05 | 23.06 | 212.99 | 18.39 | 2.97 |
| 2025 | 3.63 | 0.19 | 43.48 | 216.59 | 4.6 | 5.5 |
| 2026 | 1.53 | 0.08 | 18.85 | 276.63 | 7.01 | 1.87 |
| IS | 1.91 | 0.1 | 37.28 | 229.88 | 18.39 | 4.35 |
| semiOS | 2.87 | 0.15 | 31.28 | 246.6 | 7.01 | 3.7 |
| Total | 2.1 | 0.11 | 35.16 | 235.47 | 18.39 | 4.12 |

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
  <Node type="add" in="GTbQ,Q|GTbQ,T|GTbQ,Tb" out="s"/>
  <Node type="rolling_decay" in="s" window="12|16|20" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1294 · bitmeta · af-pure-news-8 select8 · set 2
- Title: 1h bar - set 1230 recipe plus a fourth leg (liquidation x2, title tone 3 days, body x2), decay 12|16|20
- Sentence: When the Binance perpetual runs rich against OKX spot the premium closes, coins whose news articles read upbeat keep drawing buyers, and coins just flushed by long liquidations recover; combine the three.
- Params: `{"s.in": "GTbQ,Q", "sd.window": "20"}`
- Pool corr: 0.5234216677199325  ·  mine: 0.9618281225057975

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 37.57 | 198.06 | 17.21 | 5.08 | 45.0 | 62.0 |
| semiOS | 2.87 | 0.15 | 31.2 | 213.18 | 6.16 | 4.3 | 117.0 | 151.0 |
| Total | 2.1 | 0.11 | 35.34 | 203.12 | 17.21 | 4.8 | 69.0 | 92.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.29 | 0.12 | 62.65 | 206.91 | 16.15 | 8.3 |
| 2022 | 3.63 | 0.19 | 47.87 | 214.1 | 5.57 | 6.13 |
| 2023 | 1.53 | 0.08 | 17.4 | 187.55 | 10.69 | 2.54 |
| 2024 | 0.96 | 0.05 | 21.93 | 183.75 | 17.21 | 3.27 |
| 2025 | 3.44 | 0.18 | 44.1 | 186.14 | 4.56 | 6.49 |
| 2026 | 1.53 | 0.08 | 18.08 | 240.24 | 6.16 | 2.06 |
| IS | 1.91 | 0.1 | 37.57 | 198.06 | 17.21 | 5.08 |
| semiOS | 2.87 | 0.15 | 31.2 | 213.18 | 6.16 | 4.3 |
| Total | 2.1 | 0.11 | 35.34 | 203.12 | 17.21 | 4.8 |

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
  <Node type="add" in="GTbQ,Q|GTbQ,T|GTbQ,Tb" out="s"/>
  <Node type="rolling_decay" in="s" window="12|16|20" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1295 · bitmeta · af-pure-news-8 select8 · set 3
- Title: 1h bar - set 1230 recipe plus a fourth leg (liquidation x2, title tone 3 days, body x2), decay 12|16|20
- Sentence: When the Binance perpetual runs rich against OKX spot the premium closes, coins whose news articles read upbeat keep drawing buyers, and coins just flushed by long liquidations recover; combine the three.
- Params: `{"s.in": "GTbQ,T", "sd.window": "12"}`
- Pool corr: 0.6444051374628337  ·  mine: 0.9528182241097303
- IR estimated from pnl curve: 0.1342

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 34.29 | 210.42 | 19.73 | 4.43 | 41.0 | 67.0 |
| semiOS | 2.87 | 0.15 | 30.28 | 252.49 | 6.89 | 3.94 | 111.0 | 158.0 |
| Total | 1.91 | 0.1 | 32.89 | 224.46 | 19.73 | 4.26 | 64.0 | 97.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.34 | 0.07 | 33.93 | 218.27 | 17.19 | 4.26 |
| 2022 | 3.25 | 0.17 | 51.16 | 232.03 | 10.7 | 6.04 |
| 2023 | 1.34 | 0.07 | 17.08 | 204.47 | 13.31 | 2.29 |
| 2024 | 1.53 | 0.08 | 34.8 | 186.97 | 13.67 | 5.1 |
| 2025 | 3.25 | 0.17 | 47.74 | 193.99 | 6.68 | 6.74 |
| 2026 | 1.15 | 0.06 | 12.62 | 311.01 | 6.89 | 1.11 |
| IS | 1.72 | 0.09 | 34.29 | 210.42 | 19.73 | 4.43 |
| semiOS | 2.87 | 0.15 | 30.28 | 252.49 | 6.89 | 3.94 |
| Total | 1.91 | 0.1 | 32.89 | 224.46 | 19.73 | 4.26 |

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
  <Node type="add" in="GTbQ,Q|GTbQ,T|GTbQ,Tb" out="s"/>
  <Node type="rolling_decay" in="s" window="12|16|20" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1296 · bitmeta · af-pure-news-8 select8 · set 4
- Title: 1h bar - set 1230 recipe plus a fourth leg (liquidation x2, title tone 3 days, body x2), decay 12|16|20
- Sentence: When the Binance perpetual runs rich against OKX spot the premium closes, coins whose news articles read upbeat keep drawing buyers, and coins just flushed by long liquidations recover; combine the three.
- Params: `{"s.in": "GTbQ,T", "sd.window": "16"}`
- Pool corr: 0.6511616537827819  ·  mine: 0.9555728586393112
- IR estimated from pnl curve: 0.1326

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 34.49 | 175.6 | 19.83 | 5.34 | 40.0 | 67.0 |
| semiOS | 2.87 | 0.15 | 30.34 | 211.16 | 7.24 | 4.8 | 111.0 | 157.0 |
| Total | 1.91 | 0.1 | 33.06 | 187.47 | 19.83 | 5.15 | 64.0 | 97.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.34 | 0.07 | 35.24 | 183.44 | 17.53 | 5.26 |
| 2022 | 3.06 | 0.16 | 50.02 | 193.74 | 10.64 | 7.07 |
| 2023 | 1.34 | 0.07 | 16.54 | 169.31 | 13.97 | 2.68 |
| 2024 | 1.53 | 0.08 | 36.05 | 155.98 | 13.04 | 6.33 |
| 2025 | 3.25 | 0.17 | 49.37 | 161.02 | 7.24 | 8.4 |
| 2026 | 1.15 | 0.06 | 11.11 | 261.32 | 6.23 | 1.16 |
| IS | 1.72 | 0.09 | 34.49 | 175.6 | 19.83 | 5.34 |
| semiOS | 2.87 | 0.15 | 30.34 | 211.16 | 7.24 | 4.8 |
| Total | 1.91 | 0.1 | 33.06 | 187.47 | 19.83 | 5.15 |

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
  <Node type="add" in="GTbQ,Q|GTbQ,T|GTbQ,Tb" out="s"/>
  <Node type="rolling_decay" in="s" window="12|16|20" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1301 · bitmeta · af-pure-news-8 select9 · set 0
- Title: 1h bar - set 1230 recipe (OKX gap z168 rev + body tone + liquidation rev), body 120|168|216 x liq 12|24 x decay 14|18
- Sentence: When the Binance perpetual runs rich against OKX spot the premium closes, coins whose news articles read upbeat keep drawing buyers, and coins just flushed by long liquidations recover; combine the three.
- Params: `{"bdm.window": "120", "lm.window": "12", "sd.window": "14"}`
- Pool corr: 0.5201799352172108  ·  mine: 0.9813768580004866

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 37.68 | 230.71 | 14.26 | 4.43 | 45.0 | 63.0 |
| semiOS | 2.67 | 0.14 | 26.12 | 256.24 | 6.6 | 3.02 | 118.0 | 150.0 |
| Total | 2.1 | 0.11 | 33.71 | 239.24 | 14.26 | 3.94 | 69.0 | 92.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.91 | 0.1 | 49.23 | 231.0 | 14.26 | 5.84 |
| 2022 | 4.01 | 0.21 | 54.33 | 248.02 | 6.69 | 6.0 |
| 2023 | 1.15 | 0.06 | 12.46 | 226.76 | 9.03 | 1.51 |
| 2024 | 1.53 | 0.08 | 34.18 | 217.17 | 12.92 | 4.31 |
| 2025 | 3.25 | 0.17 | 37.16 | 220.68 | 4.88 | 4.61 |
| 2026 | 1.53 | 0.08 | 14.9 | 291.82 | 6.6 | 1.4 |
| IS | 1.91 | 0.1 | 37.68 | 230.71 | 14.26 | 4.43 |
| semiOS | 2.67 | 0.14 | 26.12 | 256.24 | 6.6 | 3.02 |
| Total | 2.1 | 0.11 | 33.71 | 239.24 | 14.26 | 3.94 |

```xml
<Nodes>
  <Node type="load_data_resample" in="news_coin_net_body_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nb"/>
  <Node type="fillna" in="nb" value="0" out="nb0"/>
  <Node type="rolling_mean" in="nb0" window="120|168|216" out="bdm"/>
  <Node type="universe" in="bdm" universeId="MinCap20MVol2M_NF10" out="bdu"/>
  <Node type="csznormalize" in="bdu" out="Cbd"/>
  <Node type="fillna" in="Cbd" value="0" out="Tb"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_okx_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="g"/>
  <Node type="rolling_mean" in="g" window="6" out="gm"/>
  <Node type="rolling_zscore" in="gm" window="168" out="zg"/>
  <Node type="universe" in="zg" universeId="MinCap20MVol2M_NF10" out="zgu"/>
  <Node type="csznormalize" in="zgu" out="Cg"/>
  <Node type="flip" in="Cg" out="CgN"/>
  <Node type="fillna" in="CgN" value="0" out="G"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12|24" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="G,Tb" out="GTb"/>
  <Node type="add" in="GTb,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="14|18" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1302 · bitmeta · af-pure-news-8 select9 · set 1
- Title: 1h bar - set 1230 recipe (OKX gap z168 rev + body tone + liquidation rev), body 120|168|216 x liq 12|24 x decay 14|18
- Sentence: When the Binance perpetual runs rich against OKX spot the premium closes, coins whose news articles read upbeat keep drawing buyers, and coins just flushed by long liquidations recover; combine the three.
- Params: `{"bdm.window": "120", "lm.window": "12", "sd.window": "18"}`
- Pool corr: 0.5307700388924472  ·  mine: 0.9751716704415221

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 38.56 | 195.6 | 14.8 | 5.34 | 45.0 | 63.0 |
| semiOS | 2.67 | 0.14 | 25.99 | 218.32 | 5.84 | 3.56 | 118.0 | 150.0 |
| Total | 2.1 | 0.11 | 34.26 | 203.19 | 14.8 | 4.73 | 69.0 | 92.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.1 | 0.11 | 57.35 | 196.25 | 14.8 | 8.01 |
| 2022 | 3.82 | 0.2 | 53.28 | 210.58 | 7.14 | 6.93 |
| 2023 | 0.96 | 0.05 | 11.43 | 191.78 | 9.6 | 1.63 |
| 2024 | 1.34 | 0.07 | 31.74 | 183.85 | 12.26 | 4.73 |
| 2025 | 3.25 | 0.17 | 38.15 | 187.0 | 4.78 | 5.59 |
| 2026 | 1.34 | 0.07 | 13.63 | 249.66 | 5.84 | 1.5 |
| IS | 1.91 | 0.1 | 38.56 | 195.6 | 14.8 | 5.34 |
| semiOS | 2.67 | 0.14 | 25.99 | 218.32 | 5.84 | 3.56 |
| Total | 2.1 | 0.11 | 34.26 | 203.19 | 14.8 | 4.73 |

```xml
<Nodes>
  <Node type="load_data_resample" in="news_coin_net_body_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nb"/>
  <Node type="fillna" in="nb" value="0" out="nb0"/>
  <Node type="rolling_mean" in="nb0" window="120|168|216" out="bdm"/>
  <Node type="universe" in="bdm" universeId="MinCap20MVol2M_NF10" out="bdu"/>
  <Node type="csznormalize" in="bdu" out="Cbd"/>
  <Node type="fillna" in="Cbd" value="0" out="Tb"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_okx_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="g"/>
  <Node type="rolling_mean" in="g" window="6" out="gm"/>
  <Node type="rolling_zscore" in="gm" window="168" out="zg"/>
  <Node type="universe" in="zg" universeId="MinCap20MVol2M_NF10" out="zgu"/>
  <Node type="csznormalize" in="zgu" out="Cg"/>
  <Node type="flip" in="Cg" out="CgN"/>
  <Node type="fillna" in="CgN" value="0" out="G"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12|24" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="G,Tb" out="GTb"/>
  <Node type="add" in="GTb,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="14|18" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1304 · bitmeta · af-pure-news-8 select9 · set 3
- Title: 1h bar - set 1230 recipe (OKX gap z168 rev + body tone + liquidation rev), body 120|168|216 x liq 12|24 x decay 14|18
- Sentence: When the Binance perpetual runs rich against OKX spot the premium closes, coins whose news articles read upbeat keep drawing buyers, and coins just flushed by long liquidations recover; combine the three.
- Params: `{"bdm.window": "120", "lm.window": "24", "sd.window": "18"}`
- Pool corr: 0.5383424150881075  ·  mine: 0.9377398081938849
- IR estimated from pnl curve: 0.1323

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 33.15 | 186.1 | 13.83 | 4.84 | 44.0 | 63.0 |
| semiOS | 2.67 | 0.14 | 24.74 | 210.23 | 5.63 | 3.57 | 117.0 | 147.0 |
| Total | 1.91 | 0.1 | 30.25 | 194.16 | 13.83 | 4.4 | 69.0 | 91.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.72 | 0.09 | 42.27 | 186.09 | 13.83 | 6.22 |
| 2022 | 3.63 | 0.19 | 51.67 | 198.83 | 8.09 | 7.12 |
| 2023 | 0.76 | 0.04 | 8.96 | 185.65 | 9.25 | 1.32 |
| 2024 | 1.34 | 0.07 | 29.28 | 173.92 | 12.98 | 4.61 |
| 2025 | 3.06 | 0.16 | 37.57 | 178.07 | 5.63 | 5.78 |
| 2026 | 1.34 | 0.07 | 11.74 | 242.4 | 4.29 | 1.33 |
| IS | 1.72 | 0.09 | 33.15 | 186.1 | 13.83 | 4.84 |
| semiOS | 2.67 | 0.14 | 24.74 | 210.23 | 5.63 | 3.57 |
| Total | 1.91 | 0.1 | 30.25 | 194.16 | 13.83 | 4.4 |

```xml
<Nodes>
  <Node type="load_data_resample" in="news_coin_net_body_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nb"/>
  <Node type="fillna" in="nb" value="0" out="nb0"/>
  <Node type="rolling_mean" in="nb0" window="120|168|216" out="bdm"/>
  <Node type="universe" in="bdm" universeId="MinCap20MVol2M_NF10" out="bdu"/>
  <Node type="csznormalize" in="bdu" out="Cbd"/>
  <Node type="fillna" in="Cbd" value="0" out="Tb"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_okx_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="g"/>
  <Node type="rolling_mean" in="g" window="6" out="gm"/>
  <Node type="rolling_zscore" in="gm" window="168" out="zg"/>
  <Node type="universe" in="zg" universeId="MinCap20MVol2M_NF10" out="zgu"/>
  <Node type="csznormalize" in="zgu" out="Cg"/>
  <Node type="flip" in="Cg" out="CgN"/>
  <Node type="fillna" in="CgN" value="0" out="G"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12|24" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="G,Tb" out="GTb"/>
  <Node type="add" in="GTb,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="14|18" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1305 · bitmeta · af-pure-news-8 select9 · set 4
- Title: 1h bar - set 1230 recipe (OKX gap z168 rev + body tone + liquidation rev), body 120|168|216 x liq 12|24 x decay 14|18
- Sentence: When the Binance perpetual runs rich against OKX spot the premium closes, coins whose news articles read upbeat keep drawing buyers, and coins just flushed by long liquidations recover; combine the three.
- Params: `{"bdm.window": "168", "lm.window": "12", "sd.window": "14"}`
- Pool corr: 0.5425588068301542  ·  mine: 0.9986265416266716

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 36.12 | 227.61 | 18.49 | 4.29 | 45.0 | 63.0 |
| semiOS | 2.67 | 0.14 | 25.52 | 253.96 | 6.6 | 3.0 | 117.0 | 151.0 |
| Total | 2.1 | 0.11 | 32.48 | 236.42 | 18.49 | 3.84 | 69.0 | 92.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.91 | 0.1 | 51.82 | 229.13 | 13.53 | 6.2 |
| 2022 | 3.82 | 0.2 | 51.77 | 244.42 | 6.55 | 5.8 |
| 2023 | 1.53 | 0.08 | 17.45 | 224.07 | 8.5 | 2.13 |
| 2024 | 1.15 | 0.06 | 22.98 | 212.93 | 18.49 | 2.96 |
| 2025 | 3.25 | 0.17 | 37.17 | 217.66 | 5.14 | 4.68 |
| 2026 | 1.34 | 0.07 | 13.69 | 290.28 | 6.6 | 1.29 |
| IS | 1.91 | 0.1 | 36.12 | 227.61 | 18.49 | 4.29 |
| semiOS | 2.67 | 0.14 | 25.52 | 253.96 | 6.6 | 3.0 |
| Total | 2.1 | 0.11 | 32.48 | 236.42 | 18.49 | 3.84 |

```xml
<Nodes>
  <Node type="load_data_resample" in="news_coin_net_body_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nb"/>
  <Node type="fillna" in="nb" value="0" out="nb0"/>
  <Node type="rolling_mean" in="nb0" window="120|168|216" out="bdm"/>
  <Node type="universe" in="bdm" universeId="MinCap20MVol2M_NF10" out="bdu"/>
  <Node type="csznormalize" in="bdu" out="Cbd"/>
  <Node type="fillna" in="Cbd" value="0" out="Tb"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_okx_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="g"/>
  <Node type="rolling_mean" in="g" window="6" out="gm"/>
  <Node type="rolling_zscore" in="gm" window="168" out="zg"/>
  <Node type="universe" in="zg" universeId="MinCap20MVol2M_NF10" out="zgu"/>
  <Node type="csznormalize" in="zgu" out="Cg"/>
  <Node type="flip" in="Cg" out="CgN"/>
  <Node type="fillna" in="CgN" value="0" out="G"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12|24" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="G,Tb" out="GTb"/>
  <Node type="add" in="GTb,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="14|18" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1306 · bitmeta · af-pure-news-8 select9 · set 5
- Title: 1h bar - set 1230 recipe (OKX gap z168 rev + body tone + liquidation rev), body 120|168|216 x liq 12|24 x decay 14|18
- Sentence: When the Binance perpetual runs rich against OKX spot the premium closes, coins whose news articles read upbeat keep drawing buyers, and coins just flushed by long liquidations recover; combine the three.
- Params: `{"bdm.window": "168", "lm.window": "12", "sd.window": "18"}`
- Pool corr: 0.5519475963198508  ·  mine: 0.9906437468616357
- IR estimated from pnl curve: 0.1316

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 36.03 | 192.81 | 17.69 | 5.04 | 45.0 | 63.0 |
| semiOS | 2.67 | 0.14 | 25.48 | 216.18 | 5.84 | 3.55 | 117.0 | 151.0 |
| Total | 1.91 | 0.1 | 32.42 | 200.62 | 17.69 | 4.53 | 69.0 | 92.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.1 | 0.11 | 56.45 | 194.33 | 14.17 | 7.96 |
| 2022 | 3.63 | 0.19 | 50.31 | 206.99 | 7.04 | 6.66 |
| 2023 | 1.34 | 0.07 | 16.38 | 189.11 | 8.86 | 2.37 |
| 2024 | 0.96 | 0.05 | 20.61 | 180.89 | 17.69 | 3.12 |
| 2025 | 3.25 | 0.17 | 38.36 | 184.14 | 5.09 | 5.71 |
| 2026 | 1.15 | 0.06 | 12.42 | 248.25 | 5.84 | 1.37 |
| IS | 1.91 | 0.1 | 36.03 | 192.81 | 17.69 | 5.04 |
| semiOS | 2.67 | 0.14 | 25.48 | 216.18 | 5.84 | 3.55 |
| Total | 1.91 | 0.1 | 32.42 | 200.62 | 17.69 | 4.53 |

```xml
<Nodes>
  <Node type="load_data_resample" in="news_coin_net_body_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nb"/>
  <Node type="fillna" in="nb" value="0" out="nb0"/>
  <Node type="rolling_mean" in="nb0" window="120|168|216" out="bdm"/>
  <Node type="universe" in="bdm" universeId="MinCap20MVol2M_NF10" out="bdu"/>
  <Node type="csznormalize" in="bdu" out="Cbd"/>
  <Node type="fillna" in="Cbd" value="0" out="Tb"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_okx_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="g"/>
  <Node type="rolling_mean" in="g" window="6" out="gm"/>
  <Node type="rolling_zscore" in="gm" window="168" out="zg"/>
  <Node type="universe" in="zg" universeId="MinCap20MVol2M_NF10" out="zgu"/>
  <Node type="csznormalize" in="zgu" out="Cg"/>
  <Node type="flip" in="Cg" out="CgN"/>
  <Node type="fillna" in="CgN" value="0" out="G"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12|24" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="G,Tb" out="GTb"/>
  <Node type="add" in="GTb,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="14|18" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1310 · bitmeta · af-pure-news-8 select9 · set 9
- Title: 1h bar - set 1230 recipe (OKX gap z168 rev + body tone + liquidation rev), body 120|168|216 x liq 12|24 x decay 14|18
- Sentence: When the Binance perpetual runs rich against OKX spot the premium closes, coins whose news articles read upbeat keep drawing buyers, and coins just flushed by long liquidations recover; combine the three.
- Params: `{"bdm.window": "216", "lm.window": "12", "sd.window": "18"}`
- Pool corr: 0.5708338919811227  ·  mine: 0.9801586255570233
- IR estimated from pnl curve: 0.1288

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 34.23 | 190.83 | 15.21 | 4.87 | 44.0 | 63.0 |
| semiOS | 2.67 | 0.14 | 25.28 | 214.83 | 5.84 | 3.54 | 116.0 | 151.0 |
| Total | 1.91 | 0.1 | 31.16 | 198.85 | 15.21 | 4.42 | 68.0 | 92.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.34 | 0.07 | 38.43 | 191.43 | 15.21 | 5.5 |
| 2022 | 3.44 | 0.18 | 49.16 | 206.21 | 6.91 | 6.53 |
| 2023 | 1.53 | 0.08 | 18.03 | 188.38 | 7.88 | 2.62 |
| 2024 | 1.34 | 0.07 | 30.94 | 177.38 | 12.73 | 4.78 |
| 2025 | 3.06 | 0.16 | 37.65 | 182.68 | 4.38 | 5.65 |
| 2026 | 1.34 | 0.07 | 12.73 | 247.01 | 5.84 | 1.41 |
| IS | 1.72 | 0.09 | 34.23 | 190.83 | 15.21 | 4.87 |
| semiOS | 2.67 | 0.14 | 25.28 | 214.83 | 5.84 | 3.54 |
| Total | 1.91 | 0.1 | 31.16 | 198.85 | 15.21 | 4.42 |

```xml
<Nodes>
  <Node type="load_data_resample" in="news_coin_net_body_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nb"/>
  <Node type="fillna" in="nb" value="0" out="nb0"/>
  <Node type="rolling_mean" in="nb0" window="120|168|216" out="bdm"/>
  <Node type="universe" in="bdm" universeId="MinCap20MVol2M_NF10" out="bdu"/>
  <Node type="csznormalize" in="bdu" out="Cbd"/>
  <Node type="fillna" in="Cbd" value="0" out="Tb"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_okx_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="g"/>
  <Node type="rolling_mean" in="g" window="6" out="gm"/>
  <Node type="rolling_zscore" in="gm" window="168" out="zg"/>
  <Node type="universe" in="zg" universeId="MinCap20MVol2M_NF10" out="zgu"/>
  <Node type="csznormalize" in="zgu" out="Cg"/>
  <Node type="flip" in="Cg" out="CgN"/>
  <Node type="fillna" in="CgN" value="0" out="G"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12|24" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="G,Tb" out="GTb"/>
  <Node type="add" in="GTb,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="14|18" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1337 · bitmeta · af-pure-news-10 select5 · set 0
- Title: 1h bar - KuCoin spot gap z168 + body tone 7 days + liquidation x2 (no OKX gap), decay 16|20|24
- Sentence: A coin bid up on KuCoin spot against the Binance perpetual has spot demand, coins whose news articles read upbeat keep drawing buyers, and coins just flushed by long liquidations recover; combine the three.
- Params: `{"sd.window": "16"}`
- Pool corr: 0.4856113984956333  ·  mine: 0.9680091487863949
- IR estimated from pnl curve: 0.1289

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.53 | 0.08 | 34.85 | 220.94 | 18.85 | 4.45 | 47.0 | 62.0 |
| semiOS | 3.06 | 0.16 | 32.86 | 257.79 | 10.36 | 3.7 | 117.0 | 154.0 |
| Total | 1.91 | 0.1 | 34.1 | 233.25 | 18.85 | 4.19 | 70.0 | 92.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.1 | 0.11 | 63.03 | 200.1 | 14.88 | 8.63 |
| 2022 | 1.34 | 0.07 | 19.54 | 221.87 | 10.39 | 2.41 |
| 2023 | 2.29 | 0.12 | 26.89 | 230.29 | 5.96 | 3.2 |
| 2024 | 1.34 | 0.07 | 29.56 | 231.65 | 18.85 | 3.5 |
| 2025 | 3.63 | 0.19 | 47.77 | 231.34 | 4.81 | 5.66 |
| 2026 | 1.34 | 0.07 | 17.78 | 284.27 | 10.36 | 1.71 |
| IS | 1.53 | 0.08 | 34.85 | 220.94 | 18.85 | 4.45 |
| semiOS | 3.06 | 0.16 | 32.86 | 257.79 | 10.36 | 3.7 |
| Total | 1.91 | 0.1 | 34.1 | 233.25 | 18.85 | 4.19 |

```xml
<Nodes>
  <Node type="load_data_resample" in="news_coin_net_body_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nb"/>
  <Node type="fillna" in="nb" value="0" out="nb0"/>
  <Node type="rolling_mean" in="nb0" window="168" out="bdm"/>
  <Node type="universe" in="bdm" universeId="MinCap20MVol2M_NF10" out="bdu"/>
  <Node type="csznormalize" in="bdu" out="Cbd"/>
  <Node type="fillna" in="Cbd" value="0" out="Tb"/>
  <Node type="load_data_resample" in="kucoin_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gk"/>
  <Node type="rolling_mean" in="gk" window="6" out="gkm"/>
  <Node type="rolling_zscore" in="gkm" window="168" out="zk"/>
  <Node type="universe" in="zk" universeId="MinCap20MVol2M_NF10" out="zku"/>
  <Node type="csznormalize" in="zku" out="Ck"/>
  <Node type="fillna" in="Ck" value="0" out="K"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="K,Tb" out="KTb"/>
  <Node type="add" in="KTb,Q" out="KTbQ"/>
  <Node type="add" in="KTbQ,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="16|20|24" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1338 · bitmeta · af-pure-news-10 select5 · set 1
- Title: 1h bar - KuCoin spot gap z168 + body tone 7 days + liquidation x2 (no OKX gap), decay 16|20|24
- Sentence: A coin bid up on KuCoin spot against the Binance perpetual has spot demand, coins whose news articles read upbeat keep drawing buyers, and coins just flushed by long liquidations recover; combine the three.
- Params: `{"sd.window": "20"}`
- Pool corr: 0.5107907093305712  ·  mine: 0.9698099234056404
- IR estimated from pnl curve: 0.1229

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.53 | 0.08 | 33.3 | 190.89 | 19.51 | 4.88 | 46.0 | 61.0 |
| semiOS | 3.06 | 0.16 | 33.54 | 223.54 | 10.2 | 4.37 | 118.0 | 154.0 |
| Total | 1.91 | 0.1 | 33.29 | 201.8 | 19.51 | 4.7 | 70.0 | 92.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.91 | 0.1 | 57.15 | 175.07 | 17.18 | 8.94 |
| 2022 | 1.34 | 0.07 | 20.87 | 190.92 | 9.66 | 2.99 |
| 2023 | 2.1 | 0.11 | 24.78 | 197.61 | 6.81 | 3.44 |
| 2024 | 1.34 | 0.07 | 29.98 | 200.08 | 19.51 | 4.11 |
| 2025 | 3.82 | 0.2 | 48.91 | 199.21 | 5.06 | 6.73 |
| 2026 | 1.34 | 0.07 | 18.02 | 247.89 | 10.2 | 1.99 |
| IS | 1.53 | 0.08 | 33.3 | 190.89 | 19.51 | 4.88 |
| semiOS | 3.06 | 0.16 | 33.54 | 223.54 | 10.2 | 4.37 |
| Total | 1.91 | 0.1 | 33.29 | 201.8 | 19.51 | 4.7 |

```xml
<Nodes>
  <Node type="load_data_resample" in="news_coin_net_body_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nb"/>
  <Node type="fillna" in="nb" value="0" out="nb0"/>
  <Node type="rolling_mean" in="nb0" window="168" out="bdm"/>
  <Node type="universe" in="bdm" universeId="MinCap20MVol2M_NF10" out="bdu"/>
  <Node type="csznormalize" in="bdu" out="Cbd"/>
  <Node type="fillna" in="Cbd" value="0" out="Tb"/>
  <Node type="load_data_resample" in="kucoin_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gk"/>
  <Node type="rolling_mean" in="gk" window="6" out="gkm"/>
  <Node type="rolling_zscore" in="gkm" window="168" out="zk"/>
  <Node type="universe" in="zk" universeId="MinCap20MVol2M_NF10" out="zku"/>
  <Node type="csznormalize" in="zku" out="Ck"/>
  <Node type="fillna" in="Ck" value="0" out="K"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="K,Tb" out="KTb"/>
  <Node type="add" in="KTb,Q" out="KTbQ"/>
  <Node type="add" in="KTbQ,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="16|20|24" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1342 · bitmeta · af-pure-news-12 select3 · set 2
- Title: smooth of idea 228 set 5
- Sentence: A jump in a coin's perpetual basis marks crowded leveraged buying that unwinds, coins just flushed by long liquidations recover, and coins whose news reads upbeat keep drawing buyers; combine the three.
- Params: `{"sd.window": "72"}`
- Pool corr: 0.6033318608765762  ·  mine: 0.7717064084749073
- IR estimated from pnl curve: 0.1269

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 43.75 | 121.46 | 15.37 | 9.91 | 44.0 | 62.0 |
| semiOS | 2.1 | 0.11 | 29.67 | 158.07 | 12.57 | 5.64 | 107.0 | 150.0 |
| Total | 1.91 | 0.1 | 39.04 | 133.67 | 15.37 | 8.49 | 65.0 | 91.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.67 | 0.14 | 87.36 | 119.6 | 15.37 | 20.01 |
| 2022 | 2.29 | 0.12 | 34.03 | 124.75 | 6.7 | 7.47 |
| 2023 | 0.76 | 0.04 | 10.69 | 120.59 | 13.62 | 2.43 |
| 2024 | 1.91 | 0.1 | 43.12 | 120.94 | 12.87 | 9.77 |
| 2025 | 2.29 | 0.12 | 39.92 | 129.97 | 12.57 | 8.42 |
| 2026 | 1.34 | 0.07 | 19.15 | 186.18 | 10.18 | 2.82 |
| IS | 1.91 | 0.1 | 43.75 | 121.46 | 15.37 | 9.91 |
| semiOS | 2.1 | 0.11 | 29.67 | 158.07 | 12.57 | 5.64 |
| Total | 1.91 | 0.1 | 39.04 | 133.67 | 15.37 | 8.49 |

```xml
<Nodes>
  <Node type="load_data_resample" in="news_coin_net_body_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nb"/>
  <Node type="fillna" in="nb" value="0" out="nb0"/>
  <Node type="rolling_mean" in="nb0" window="168" out="bdm"/>
  <Node type="universe" in="bdm" universeId="MinCap20MVol2M_NF10" out="bdu"/>
  <Node type="csznormalize" in="bdu" out="Cbd"/>
  <Node type="fillna" in="Cbd" value="0" out="Tb"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_DerivativeTicker_5m.basis_bps" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="b"/>
  <Node type="rolling_mean" in="b" window="6" out="bm"/>
  <Node type="rolling_delta" in="bm" window="24" out="db"/>
  <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="dbu"/>
  <Node type="csznormalize" in="dbu" out="Cb"/>
  <Node type="flip" in="Cb" out="CbN"/>
  <Node type="fillna" in="CbN" value="0" out="B"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="B,Tb" out="BTb"/>
  <Node type="add" in="BTb,Q" out="BTbQ"/>
  <Node type="add" in="BTbQ,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="24|48|72" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1352 · bitmeta · af-pure-news-11 select4 · set 0
- Title: 1h bar - Gate.io premium flipped + liquidation + news title and body tone, plus basis change reversal or OKX gap, decay 24|48|72
- Sentence: Retail crowds on Gate.io chase coins they price above the Binance perpetual and give it back, crowded basis and liquidations unwind, and coins whose news reads upbeat keep drawing buyers; combine them.
- Params: `{"s.in": "PQN,B", "sd.window": "24"}`
- Pool corr: 0.6108415260562555  ·  mine: 0.8765366059466982
- IR estimated from pnl curve: 0.1212

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 42.96 | 201.9 | 19.32 | 5.84 | 45.0 | 61.0 |
| semiOS | 2.1 | 0.11 | 24.26 | 244.24 | 10.15 | 2.91 | 115.0 | 144.0 |
| Total | 1.91 | 0.1 | 36.73 | 216.03 | 19.32 | 4.86 | 68.0 | 89.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.48 | 0.13 | 88.16 | 198.05 | 12.12 | 12.2 |
| 2022 | 2.87 | 0.15 | 44.01 | 210.79 | 9.4 | 5.72 |
| 2023 | 1.72 | 0.09 | 19.38 | 200.23 | 8.06 | 2.65 |
| 2024 | 0.96 | 0.05 | 20.49 | 198.57 | 19.32 | 2.83 |
| 2025 | 2.29 | 0.12 | 33.4 | 212.13 | 10.15 | 4.31 |
| 2026 | 1.34 | 0.07 | 14.96 | 276.39 | 5.31 | 1.48 |
| IS | 1.72 | 0.09 | 42.96 | 201.9 | 19.32 | 5.84 |
| semiOS | 2.1 | 0.11 | 24.26 | 244.24 | 10.15 | 2.91 |
| Total | 1.91 | 0.1 | 36.73 | 216.03 | 19.32 | 4.86 |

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
  <Node type="add" in="PQN,B|PQN,G" out="s"/>
  <Node type="rolling_decay" in="s" window="24|48|72" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1353 · bitmeta · af-pure-news-11 select4 · set 1
- Title: 1h bar - Gate.io premium flipped + liquidation + news title and body tone, plus basis change reversal or OKX gap, decay 24|48|72
- Sentence: Retail crowds on Gate.io chase coins they price above the Binance perpetual and give it back, crowded basis and liquidations unwind, and coins whose news reads upbeat keep drawing buyers; combine them.
- Params: `{"s.in": "PQN,B", "sd.window": "48"}`
- Pool corr: 0.6488491824386232  ·  mine: 0.8792989097443009
- IR estimated from pnl curve: 0.1251

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 40.64 | 128.1 | 13.71 | 8.66 | 42.0 | 64.0 |
| semiOS | 2.29 | 0.12 | 29.4 | 162.2 | 11.48 | 5.46 | 109.0 | 148.0 |
| Total | 1.91 | 0.1 | 36.92 | 139.48 | 13.71 | 7.6 | 64.0 | 92.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.48 | 0.13 | 74.76 | 128.81 | 12.09 | 15.9 |
| 2022 | 2.29 | 0.12 | 37.76 | 134.38 | 8.44 | 7.7 |
| 2023 | 1.15 | 0.06 | 14.09 | 125.8 | 12.55 | 3.07 |
| 2024 | 1.53 | 0.08 | 36.3 | 123.44 | 13.71 | 8.06 |
| 2025 | 2.48 | 0.13 | 39.89 | 133.7 | 11.48 | 8.17 |
| 2026 | 1.72 | 0.09 | 18.71 | 190.73 | 4.58 | 2.69 |
| IS | 1.72 | 0.09 | 40.64 | 128.1 | 13.71 | 8.66 |
| semiOS | 2.29 | 0.12 | 29.4 | 162.2 | 11.48 | 5.46 |
| Total | 1.91 | 0.1 | 36.92 | 139.48 | 13.71 | 7.6 |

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
  <Node type="add" in="PQN,B|PQN,G" out="s"/>
  <Node type="rolling_decay" in="s" window="24|48|72" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1355 · bitmeta · af-pure-news-11 select4 · set 3
- Title: 1h bar - Gate.io premium flipped + liquidation + news title and body tone, plus basis change reversal or OKX gap, decay 24|48|72
- Sentence: Retail crowds on Gate.io chase coins they price above the Binance perpetual and give it back, crowded basis and liquidations unwind, and coins whose news reads upbeat keep drawing buyers; combine them.
- Params: `{"s.in": "PQN,G", "sd.window": "24"}`
- Pool corr: 0.6360270826260642  ·  mine: 0.9267682572915122
- IR estimated from pnl curve: 0.1311

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 35.14 | 158.29 | 13.6 | 6.02 | 42.0 | 65.0 |
| semiOS | 2.67 | 0.14 | 29.16 | 199.58 | 8.32 | 4.35 | 117.0 | 151.0 |
| Total | 1.91 | 0.1 | 33.13 | 172.06 | 13.6 | 5.46 | 67.0 | 94.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.91 | 0.1 | 49.4 | 160.38 | 11.87 | 8.44 |
| 2022 | 2.67 | 0.14 | 42.61 | 169.12 | 10.06 | 6.9 |
| 2023 | 1.15 | 0.06 | 14.71 | 151.52 | 13.58 | 2.66 |
| 2024 | 1.34 | 0.07 | 33.94 | 152.16 | 13.6 | 6.11 |
| 2025 | 3.06 | 0.16 | 41.13 | 169.61 | 8.32 | 6.64 |
| 2026 | 1.91 | 0.1 | 16.99 | 229.56 | 3.08 | 2.03 |
| IS | 1.72 | 0.09 | 35.14 | 158.29 | 13.6 | 6.02 |
| semiOS | 2.67 | 0.14 | 29.16 | 199.58 | 8.32 | 4.35 |
| Total | 1.91 | 0.1 | 33.13 | 172.06 | 13.6 | 5.46 |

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
  <Node type="add" in="PQN,B|PQN,G" out="s"/>
  <Node type="rolling_decay" in="s" window="24|48|72" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1356 · bitmeta · af-pure-news-11 select4 · set 4
- Title: 1h bar - Gate.io premium flipped + liquidation + news title and body tone, plus basis change reversal or OKX gap, decay 24|48|72
- Sentence: Retail crowds on Gate.io chase coins they price above the Binance perpetual and give it back, crowded basis and liquidations unwind, and coins whose news reads upbeat keep drawing buyers; combine them.
- Params: `{"s.in": "PQN,G", "sd.window": "48"}`
- Pool corr: 0.6574031337481353  ·  mine: 0.9226568880967655
- IR estimated from pnl curve: 0.1225

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 34.2 | 99.04 | 16.73 | 9.38 | 40.0 | 65.0 |
| semiOS | 2.48 | 0.13 | 29.06 | 125.66 | 8.91 | 7.02 | 111.0 | 152.0 |
| Total | 1.91 | 0.1 | 32.49 | 107.91 | 16.73 | 8.6 | 64.0 | 94.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.53 | 0.08 | 43.6 | 101.72 | 13.14 | 11.74 |
| 2022 | 2.48 | 0.13 | 38.16 | 106.29 | 10.63 | 9.84 |
| 2023 | 0.57 | 0.03 | 8.49 | 93.4 | 16.73 | 2.49 |
| 2024 | 2.1 | 0.11 | 46.81 | 94.75 | 13.18 | 13.54 |
| 2025 | 2.87 | 0.15 | 41.72 | 104.1 | 8.91 | 10.98 |
| 2026 | 1.72 | 0.09 | 16.18 | 147.22 | 2.04 | 3.01 |
| IS | 1.72 | 0.09 | 34.2 | 99.04 | 16.73 | 9.38 |
| semiOS | 2.48 | 0.13 | 29.06 | 125.66 | 8.91 | 7.02 |
| Total | 1.91 | 0.1 | 32.49 | 107.91 | 16.73 | 8.6 |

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
  <Node type="add" in="PQN,B|PQN,G" out="s"/>
  <Node type="rolling_decay" in="s" window="24|48|72" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1389 · bitmeta · af-pure-news-11 select5 · set 2
- Title: 1h bar - set 1353 (Gate premium + liq + title and body tone + basis) with one leg doubled (basis, Gate, title, OKX gap) or body dropped, decay 36|48|60
- Sentence: Retail crowds on Gate.io chase coins they price above the Binance perpetual and give it back, crowded basis and liquidations unwind, and coins whose news reads upbeat keep drawing buyers; combine them.
- Params: `{"s.in": "PQNB,B", "sd.window": "60"}`
- Pool corr: 0.6029263566959813  ·  mine: 0.9296337050295553

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 47.93 | 143.92 | 12.77 | 9.13 | 45.0 | 61.0 |
| semiOS | 1.91 | 0.1 | 24.12 | 171.76 | 11.61 | 4.11 | 113.0 | 143.0 |
| Total | 2.1 | 0.11 | 40.0 | 153.21 | 12.77 | 7.46 | 67.0 | 88.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.87 | 0.15 | 88.93 | 142.4 | 12.62 | 17.11 |
| 2022 | 3.25 | 0.17 | 47.69 | 150.1 | 7.14 | 8.7 |
| 2023 | 1.34 | 0.07 | 16.08 | 142.87 | 10.08 | 3.08 |
| 2024 | 1.72 | 0.09 | 39.23 | 140.32 | 12.77 | 7.66 |
| 2025 | 2.1 | 0.11 | 32.56 | 148.37 | 11.61 | 6.01 |
| 2026 | 1.34 | 0.07 | 15.52 | 195.18 | 5.27 | 2.18 |
| IS | 2.1 | 0.11 | 47.93 | 143.92 | 12.77 | 9.13 |
| semiOS | 1.91 | 0.1 | 24.12 | 171.76 | 11.61 | 4.11 |
| Total | 2.1 | 0.11 | 40.0 | 153.21 | 12.77 | 7.46 |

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
  <Node type="add" in="PQNB,B|PQNB,P|PQNB,T|PQNB,G|PQTB,P" out="s"/>
  <Node type="rolling_decay" in="s" window="36|48|60" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1390 · bitmeta · af-pure-news-11 select5 · set 3
- Title: 1h bar - set 1353 (Gate premium + liq + title and body tone + basis) with one leg doubled (basis, Gate, title, OKX gap) or body dropped, decay 36|48|60
- Sentence: Retail crowds on Gate.io chase coins they price above the Binance perpetual and give it back, crowded basis and liquidations unwind, and coins whose news reads upbeat keep drawing buyers; combine them.
- Params: `{"s.in": "PQNB,P", "sd.window": "36"}`
- Pool corr: 0.5723968258237371  ·  mine: 0.954204638213083
- IR estimated from pnl curve: 0.1259

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 43.53 | 169.28 | 15.04 | 6.96 | 45.0 | 61.0 |
| semiOS | 2.1 | 0.11 | 23.38 | 192.01 | 9.94 | 3.42 | 117.0 | 140.0 |
| Total | 1.91 | 0.1 | 36.84 | 176.86 | 15.04 | 5.78 | 69.0 | 87.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.06 | 0.16 | 100.63 | 172.79 | 9.26 | 15.96 |
| 2022 | 2.48 | 0.13 | 34.68 | 176.0 | 7.74 | 5.4 |
| 2023 | 1.34 | 0.07 | 14.83 | 164.97 | 8.99 | 2.46 |
| 2024 | 1.15 | 0.06 | 24.28 | 163.39 | 15.04 | 4.07 |
| 2025 | 2.1 | 0.11 | 26.98 | 174.65 | 9.94 | 4.23 |
| 2026 | 2.1 | 0.11 | 19.62 | 209.39 | 4.7 | 2.57 |
| IS | 1.91 | 0.1 | 43.53 | 169.28 | 15.04 | 6.96 |
| semiOS | 2.1 | 0.11 | 23.38 | 192.01 | 9.94 | 3.42 |
| Total | 1.91 | 0.1 | 36.84 | 176.86 | 15.04 | 5.78 |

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
  <Node type="add" in="PQNB,B|PQNB,P|PQNB,T|PQNB,G|PQTB,P" out="s"/>
  <Node type="rolling_decay" in="s" window="36|48|60" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1391 · bitmeta · af-pure-news-11 select5 · set 4
- Title: 1h bar - set 1353 (Gate premium + liq + title and body tone + basis) with one leg doubled (basis, Gate, title, OKX gap) or body dropped, decay 36|48|60
- Sentence: Retail crowds on Gate.io chase coins they price above the Binance perpetual and give it back, crowded basis and liquidations unwind, and coins whose news reads upbeat keep drawing buyers; combine them.
- Params: `{"s.in": "PQNB,P", "sd.window": "48"}`
- Pool corr: 0.5918657914167025  ·  mine: 0.9436328218172457
- IR estimated from pnl curve: 0.1271

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 39.66 | 139.5 | 12.62 | 7.73 | 44.0 | 62.0 |
| semiOS | 2.29 | 0.12 | 26.06 | 160.8 | 10.45 | 4.54 | 115.0 | 141.0 |
| Total | 1.91 | 0.1 | 35.15 | 146.61 | 12.62 | 6.67 | 67.0 | 88.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.67 | 0.14 | 79.29 | 141.93 | 8.87 | 15.31 |
| 2022 | 2.29 | 0.12 | 34.06 | 145.67 | 7.54 | 6.41 |
| 2023 | 0.96 | 0.05 | 12.62 | 135.68 | 10.6 | 2.55 |
| 2024 | 1.53 | 0.08 | 33.0 | 134.76 | 12.62 | 6.71 |
| 2025 | 2.1 | 0.11 | 29.05 | 144.18 | 10.45 | 5.52 |
| 2026 | 2.48 | 0.13 | 22.89 | 177.43 | 3.81 | 3.53 |
| IS | 1.91 | 0.1 | 39.66 | 139.5 | 12.62 | 7.73 |
| semiOS | 2.29 | 0.12 | 26.06 | 160.8 | 10.45 | 4.54 |
| Total | 1.91 | 0.1 | 35.15 | 146.61 | 12.62 | 6.67 |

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
  <Node type="add" in="PQNB,B|PQNB,P|PQNB,T|PQNB,G|PQTB,P" out="s"/>
  <Node type="rolling_decay" in="s" window="36|48|60" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1392 · bitmeta · af-pure-news-11 select5 · set 5
- Title: 1h bar - set 1353 (Gate premium + liq + title and body tone + basis) with one leg doubled (basis, Gate, title, OKX gap) or body dropped, decay 36|48|60
- Sentence: Retail crowds on Gate.io chase coins they price above the Binance perpetual and give it back, crowded basis and liquidations unwind, and coins whose news reads upbeat keep drawing buyers; combine them.
- Params: `{"s.in": "PQNB,P", "sd.window": "60"}`
- Pool corr: 0.6106230418320532  ·  mine: 0.9337962150898391
- IR estimated from pnl curve: 0.1285

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 42.2 | 121.08 | 12.75 | 9.41 | 43.0 | 62.0 |
| semiOS | 2.29 | 0.12 | 28.04 | 140.39 | 10.89 | 5.59 | 113.0 | 142.0 |
| Total | 1.91 | 0.1 | 37.51 | 127.52 | 12.75 | 8.15 | 66.0 | 89.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.87 | 0.15 | 87.77 | 125.35 | 8.11 | 19.18 |
| 2022 | 2.29 | 0.12 | 33.68 | 126.02 | 8.04 | 7.32 |
| 2023 | 0.96 | 0.05 | 11.69 | 116.78 | 11.99 | 2.74 |
| 2024 | 1.53 | 0.08 | 36.04 | 116.18 | 12.75 | 8.5 |
| 2025 | 2.1 | 0.11 | 29.98 | 124.38 | 10.89 | 6.6 |
| 2026 | 2.67 | 0.14 | 25.92 | 156.42 | 2.97 | 4.54 |
| IS | 1.91 | 0.1 | 42.2 | 121.08 | 12.75 | 9.41 |
| semiOS | 2.29 | 0.12 | 28.04 | 140.39 | 10.89 | 5.59 |
| Total | 1.91 | 0.1 | 37.51 | 127.52 | 12.75 | 8.15 |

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
  <Node type="add" in="PQNB,B|PQNB,P|PQNB,T|PQNB,G|PQTB,P" out="s"/>
  <Node type="rolling_decay" in="s" window="36|48|60" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1397 · bitmeta · af-pure-news-11 select5 · set 10
- Title: 1h bar - set 1353 (Gate premium + liq + title and body tone + basis) with one leg doubled (basis, Gate, title, OKX gap) or body dropped, decay 36|48|60
- Sentence: Retail crowds on Gate.io chase coins they price above the Binance perpetual and give it back, crowded basis and liquidations unwind, and coins whose news reads upbeat keep drawing buyers; combine them.
- Params: `{"s.in": "PQNB,G", "sd.window": "48"}`
- Pool corr: 0.6247011823089095  ·  mine: 0.9351776759196404

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 46.66 | 131.84 | 15.36 | 9.61 | 44.0 | 61.0 |
| semiOS | 2.1 | 0.11 | 22.78 | 156.39 | 8.82 | 4.4 | 112.0 | 144.0 |
| Total | 2.1 | 0.11 | 38.7 | 140.03 | 15.36 | 7.87 | 67.0 | 89.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.67 | 0.14 | 81.91 | 133.87 | 14.79 | 16.76 |
| 2022 | 3.63 | 0.19 | 53.07 | 138.0 | 8.46 | 10.54 |
| 2023 | 1.34 | 0.07 | 15.67 | 129.04 | 11.5 | 3.33 |
| 2024 | 1.72 | 0.09 | 36.11 | 126.48 | 15.36 | 7.82 |
| 2025 | 2.48 | 0.13 | 35.11 | 133.74 | 8.82 | 7.19 |
| 2026 | 1.15 | 0.06 | 10.31 | 179.05 | 4.45 | 1.58 |
| IS | 2.1 | 0.11 | 46.66 | 131.84 | 15.36 | 9.61 |
| semiOS | 2.1 | 0.11 | 22.78 | 156.39 | 8.82 | 4.4 |
| Total | 2.1 | 0.11 | 38.7 | 140.03 | 15.36 | 7.87 |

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
  <Node type="add" in="PQNB,B|PQNB,P|PQNB,T|PQNB,G|PQTB,P" out="s"/>
  <Node type="rolling_decay" in="s" window="36|48|60" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1398 · bitmeta · af-pure-news-11 select5 · set 11
- Title: 1h bar - set 1353 (Gate premium + liq + title and body tone + basis) with one leg doubled (basis, Gate, title, OKX gap) or body dropped, decay 36|48|60
- Sentence: Retail crowds on Gate.io chase coins they price above the Binance perpetual and give it back, crowded basis and liquidations unwind, and coins whose news reads upbeat keep drawing buyers; combine them.
- Params: `{"s.in": "PQNB,G", "sd.window": "60"}`
- Pool corr: 0.643186539217875  ·  mine: 0.9206623152456006

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 48.63 | 114.61 | 14.74 | 11.49 | 43.0 | 62.0 |
| semiOS | 2.1 | 0.11 | 24.16 | 136.89 | 9.35 | 5.38 | 110.0 | 146.0 |
| Total | 2.1 | 0.11 | 40.47 | 122.04 | 14.74 | 9.45 | 65.0 | 90.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.87 | 0.15 | 88.48 | 118.16 | 14.74 | 20.52 |
| 2022 | 3.44 | 0.18 | 50.31 | 119.76 | 9.03 | 11.51 |
| 2023 | 1.15 | 0.06 | 13.33 | 111.34 | 13.38 | 3.28 |
| 2024 | 1.91 | 0.1 | 42.57 | 109.18 | 13.09 | 10.68 |
| 2025 | 2.48 | 0.13 | 36.72 | 115.28 | 9.35 | 8.73 |
| 2026 | 1.15 | 0.06 | 11.43 | 158.51 | 4.38 | 1.98 |
| IS | 2.29 | 0.12 | 48.63 | 114.61 | 14.74 | 11.49 |
| semiOS | 2.1 | 0.11 | 24.16 | 136.89 | 9.35 | 5.38 |
| Total | 2.1 | 0.11 | 40.47 | 122.04 | 14.74 | 9.45 |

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
  <Node type="add" in="PQNB,B|PQNB,P|PQNB,T|PQNB,G|PQTB,P" out="s"/>
  <Node type="rolling_decay" in="s" window="36|48|60" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1399 · bitmeta · af-pure-news-11 select5 · set 12
- Title: 1h bar - set 1353 (Gate premium + liq + title and body tone + basis) with one leg doubled (basis, Gate, title, OKX gap) or body dropped, decay 36|48|60
- Sentence: Retail crowds on Gate.io chase coins they price above the Binance perpetual and give it back, crowded basis and liquidations unwind, and coins whose news reads upbeat keep drawing buyers; combine them.
- Params: `{"s.in": "PQTB,P", "sd.window": "36"}`
- Pool corr: 0.41296170070312915  ·  mine: 0.8590207091588933

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 50.69 | 202.65 | 12.68 | 6.88 | 48.0 | 58.0 |
| semiOS | 1.72 | 0.09 | 17.92 | 207.27 | 11.69 | 2.37 | 123.0 | 134.0 |
| Total | 2.29 | 0.12 | 39.77 | 204.19 | 12.68 | 5.37 | 73.0 | 83.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 113.86 | 199.29 | 12.68 | 15.65 |
| 2022 | 3.44 | 0.18 | 42.59 | 211.72 | 7.16 | 5.51 |
| 2023 | 1.91 | 0.1 | 17.6 | 197.65 | 5.53 | 2.44 |
| 2024 | 1.72 | 0.09 | 28.87 | 201.92 | 6.33 | 3.92 |
| 2025 | 1.53 | 0.08 | 16.48 | 200.67 | 9.58 | 2.25 |
| 2026 | 1.91 | 0.1 | 19.23 | 213.89 | 4.7 | 2.46 |
| IS | 2.48 | 0.13 | 50.69 | 202.65 | 12.68 | 6.88 |
| semiOS | 1.72 | 0.09 | 17.92 | 207.27 | 11.69 | 2.37 |
| Total | 2.29 | 0.12 | 39.77 | 204.19 | 12.68 | 5.37 |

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
  <Node type="add" in="PQNB,B|PQNB,P|PQNB,T|PQNB,G|PQTB,P" out="s"/>
  <Node type="rolling_decay" in="s" window="36|48|60" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1400 · bitmeta · af-pure-news-11 select5 · set 13
- Title: 1h bar - set 1353 (Gate premium + liq + title and body tone + basis) with one leg doubled (basis, Gate, title, OKX gap) or body dropped, decay 36|48|60
- Sentence: Retail crowds on Gate.io chase coins they price above the Binance perpetual and give it back, crowded basis and liquidations unwind, and coins whose news reads upbeat keep drawing buyers; combine them.
- Params: `{"s.in": "PQTB,P", "sd.window": "48"}`
- Pool corr: 0.4415380069148651  ·  mine: 0.8588356709755395

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 45.71 | 169.58 | 11.76 | 7.4 | 48.0 | 58.0 |
| semiOS | 1.91 | 0.1 | 20.3 | 174.81 | 11.75 | 3.18 | 122.0 | 135.0 |
| Total | 2.1 | 0.11 | 37.25 | 171.33 | 11.76 | 5.99 | 72.0 | 84.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.06 | 0.16 | 91.1 | 166.48 | 11.76 | 14.99 |
| 2022 | 3.44 | 0.18 | 43.45 | 178.87 | 6.83 | 6.66 |
| 2023 | 1.53 | 0.08 | 14.68 | 165.61 | 7.91 | 2.43 |
| 2024 | 1.91 | 0.1 | 33.81 | 167.37 | 9.07 | 5.53 |
| 2025 | 1.72 | 0.09 | 18.18 | 168.05 | 9.53 | 2.96 |
| 2026 | 2.29 | 0.12 | 22.29 | 181.59 | 3.81 | 3.36 |
| IS | 2.29 | 0.12 | 45.71 | 169.58 | 11.76 | 7.4 |
| semiOS | 1.91 | 0.1 | 20.3 | 174.81 | 11.75 | 3.18 |
| Total | 2.1 | 0.11 | 37.25 | 171.33 | 11.76 | 5.99 |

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
  <Node type="add" in="PQNB,B|PQNB,P|PQNB,T|PQNB,G|PQTB,P" out="s"/>
  <Node type="rolling_decay" in="s" window="36|48|60" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1401 · bitmeta · af-pure-news-11 select5 · set 14
- Title: 1h bar - set 1353 (Gate premium + liq + title and body tone + basis) with one leg doubled (basis, Gate, title, OKX gap) or body dropped, decay 36|48|60
- Sentence: Retail crowds on Gate.io chase coins they price above the Binance perpetual and give it back, crowded basis and liquidations unwind, and coins whose news reads upbeat keep drawing buyers; combine them.
- Params: `{"s.in": "PQTB,P", "sd.window": "60"}`
- Pool corr: 0.4708943658601468  ·  mine: 0.8583358514223172

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 47.96 | 149.4 | 12.82 | 8.72 | 46.0 | 59.0 |
| semiOS | 1.91 | 0.1 | 22.12 | 153.58 | 11.37 | 3.93 | 120.0 | 136.0 |
| Total | 2.1 | 0.11 | 39.36 | 150.8 | 12.82 | 7.13 | 71.0 | 85.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 103.8 | 150.48 | 11.27 | 18.9 |
| 2022 | 3.44 | 0.18 | 43.88 | 157.56 | 6.24 | 7.63 |
| 2023 | 1.34 | 0.07 | 13.34 | 144.82 | 9.47 | 2.52 |
| 2024 | 1.53 | 0.08 | 31.06 | 144.75 | 12.82 | 5.88 |
| 2025 | 1.72 | 0.09 | 18.98 | 146.8 | 9.41 | 3.54 |
| 2026 | 2.67 | 0.14 | 25.11 | 160.38 | 2.97 | 4.29 |
| IS | 2.29 | 0.12 | 47.96 | 149.4 | 12.82 | 8.72 |
| semiOS | 1.91 | 0.1 | 22.12 | 153.58 | 11.37 | 3.93 |
| Total | 2.1 | 0.11 | 39.36 | 150.8 | 12.82 | 7.13 |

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
  <Node type="add" in="PQNB,B|PQNB,P|PQNB,T|PQNB,G|PQTB,P" out="s"/>
  <Node type="rolling_decay" in="s" window="36|48|60" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1402 · bitmeta · af-pure-news-14 select2 · set 0
- Title: 1h bar - news title + body tone + liquidation x1 with two new IS legs (KuCoin gap change, basis level z flipped, funding diff, Coinbase premium), decay 24|48
- Sentence: Coins whose news reads upbeat keep drawing buyers and coins just flushed by long liquidations recover; pair both with cross-venue and positioning signals of where informed traders lean.
- Params: `{"s.in": "DZ,NQ", "sd.window": "24"}`
- Pool corr: 0.6265240235056982  ·  mine: 0.985730604936725
- IR estimated from pnl curve: 0.1317

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 32.0 | 171.1 | 18.21 | 5.04 | 45.0 | 63.0 |
| semiOS | 2.67 | 0.14 | 28.44 | 208.53 | 8.26 | 4.06 | 113.0 | 147.0 |
| Total | 1.91 | 0.1 | 30.79 | 183.6 | 18.21 | 4.7 | 67.0 | 91.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 0.57 | 0.03 | 14.13 | 159.53 | 18.21 | 2.43 |
| 2022 | 3.82 | 0.2 | 58.6 | 180.43 | 8.15 | 8.9 |
| 2023 | 1.53 | 0.08 | 18.15 | 173.14 | 9.48 | 2.87 |
| 2024 | 1.72 | 0.09 | 37.14 | 171.4 | 14.32 | 5.94 |
| 2025 | 3.06 | 0.16 | 44.28 | 182.59 | 8.26 | 6.64 |
| 2026 | 1.34 | 0.07 | 12.42 | 234.49 | 3.64 | 1.45 |
| IS | 1.72 | 0.09 | 32.0 | 171.1 | 18.21 | 5.04 |
| semiOS | 2.67 | 0.14 | 28.44 | 208.53 | 8.26 | 4.06 |
| Total | 1.91 | 0.1 | 30.79 | 183.6 | 18.21 | 4.7 |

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
  <Node type="load_data_resample" in="kucoin_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="kd"/>
  <Node type="rolling_mean" in="kd" window="6" out="kdm"/>
  <Node type="rolling_delta" in="kdm" window="24" out="dg"/>
  <Node type="universe" in="dg" universeId="MinCap20MVol2M_NF10" out="dgu"/>
  <Node type="csznormalize" in="dgu" out="cdg"/>
  <Node type="fillna" in="cdg" value="0" out="D"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_DerivativeTicker_5m.basis_bps" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="bz"/>
  <Node type="rolling_mean" in="bz" window="6" out="bzm"/>
  <Node type="rolling_zscore" in="bzm" window="168" out="zb"/>
  <Node type="universe" in="zb" universeId="MinCap20MVol2M_NF10" out="zbu"/>
  <Node type="csznormalize" in="zbu" out="Cz"/>
  <Node type="flip" in="Cz" out="CzN"/>
  <Node type="fillna" in="CzN" value="0" out="Z"/>
  <Node type="load_data_resample" in="okx_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fo"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fb"/>
  <Node type="flip" in="fb" out="fbN"/>
  <Node type="add" in="fo,fbN" out="fd"/>
  <Node type="rolling_mean" in="fd" window="16" out="fm"/>
  <Node type="rolling_zscore" in="fm" window="168" out="zf"/>
  <Node type="universe" in="zf" universeId="MinCap20MVol2M_NF10" out="zfu"/>
  <Node type="csznormalize" in="zfu" out="Cf"/>
  <Node type="fillna" in="Cf" value="0" out="F"/>
  <Node type="load_data_resample" in="coinbase_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="pxc"/>
  <Node type="div" in="cu,pxc" out="cr"/>
  <Node type="rolling_mean" in="cr" window="6" out="cm"/>
  <Node type="rolling_zscore" in="cm" window="168" out="zc"/>
  <Node type="universe" in="zc" universeId="MinCap20MVol2M_NF10" out="zcu"/>
  <Node type="csznormalize" in="zcu" out="Cc"/>
  <Node type="fillna" in="Cc" value="0" out="C"/>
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
  <Node type="add" in="T,Tb" out="N"/>
  <Node type="add" in="N,Q" out="NQ"/>
  <Node type="add" in="D,Z" out="DZ"/>
  <Node type="add" in="D,F" out="DF"/>
  <Node type="add" in="C,Z" out="CZ"/>
  <Node type="add" in="Z,F" out="ZF"/>
  <Node type="add" in="D,C" out="DC"/>
  <Node type="add" in="Z,W" out="ZW"/>
  <Node type="add" in="DZ,NQ|DF,NQ|CZ,NQ|ZF,NQ" out="s"/>
  <Node type="rolling_decay" in="s" window="24|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1440 · bitmeta · af-pure-news-13 select4 · set 0 · SUBMITTED
- Title: 1h bar - set 1420 (basis level z flipped + whale flipped + title and body tone, no liquidation) plus an IS leg (Coinbase premium, KuCoin gap change, basis level x2, basis change), decay 24|36|48
- Sentence: Coinbase-style spot demand, a cheap perpetual basis against its own week and whales leaning against the crowd all point the same way as upbeat news coverage; add the slow news tone to these positioning signals, without the liquidation leg.
- Params: `{"s.in": "ZWN,C", "sd.window": "24"}`
- Pool corr: 0.5065207957049574  ·  mine: 0.9695426573666636

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 31.35 | 157.82 | 32.83 | 5.37 | 49.0 | 56.0 |
| semiOS | 3.25 | 0.17 | 31.69 | 168.73 | 4.75 | 5.25 | 121.0 | 134.0 |
| Total | 2.1 | 0.11 | 31.41 | 161.47 | 32.83 | 5.32 | 73.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 0.19 | 0.01 | 4.73 | 156.15 | 30.54 | 0.83 |
| 2022 | 4.97 | 0.26 | 62.71 | 167.9 | 4.42 | 10.23 |
| 2023 | 1.15 | 0.06 | 10.98 | 155.17 | 8.84 | 1.94 |
| 2024 | 2.1 | 0.11 | 46.74 | 152.12 | 9.77 | 8.42 |
| 2025 | 3.44 | 0.18 | 38.65 | 157.23 | 4.73 | 6.73 |
| 2026 | 2.87 | 0.15 | 24.66 | 180.25 | 4.75 | 3.75 |
| IS | 1.91 | 0.1 | 31.35 | 157.82 | 32.83 | 5.37 |
| semiOS | 3.25 | 0.17 | 31.69 | 168.73 | 4.75 | 5.25 |
| Total | 2.1 | 0.11 | 31.41 | 161.47 | 32.83 | 5.32 |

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
  <Node type="add" in="ZWN,C|ZWN,D|ZWN,Z|ZWN,B" out="s"/>
  <Node type="rolling_decay" in="s" window="24|36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1441 · bitmeta · af-pure-news-13 select4 · set 1
- Title: 1h bar - set 1420 (basis level z flipped + whale flipped + title and body tone, no liquidation) plus an IS leg (Coinbase premium, KuCoin gap change, basis level x2, basis change), decay 24|36|48
- Sentence: Coinbase-style spot demand, a cheap perpetual basis against its own week and whales leaning against the crowd all point the same way as upbeat news coverage; add the slow news tone to these positioning signals, without the liquidation leg.
- Params: `{"s.in": "ZWN,C", "sd.window": "36"}`
- Pool corr: 0.5330138356458186  ·  mine: 0.9443354064646283
- IR estimated from pnl curve: 0.1371

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 29.58 | 121.51 | 31.57 | 6.6 | 49.0 | 56.0 |
| semiOS | 3.25 | 0.17 | 32.76 | 130.23 | 5.8 | 7.04 | 121.0 | 134.0 |
| Total | 1.91 | 0.1 | 30.58 | 124.42 | 31.57 | 6.73 | 73.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 0.38 | 0.02 | 10.63 | 121.42 | 29.66 | 2.4 |
| 2022 | 4.39 | 0.23 | 54.03 | 128.67 | 4.71 | 11.5 |
| 2023 | 0.76 | 0.04 | 7.6 | 118.37 | 10.72 | 1.76 |
| 2024 | 2.1 | 0.11 | 45.75 | 117.62 | 10.8 | 10.66 |
| 2025 | 3.44 | 0.18 | 39.02 | 120.41 | 5.8 | 8.88 |
| 2026 | 3.06 | 0.16 | 26.43 | 140.06 | 4.07 | 5.17 |
| IS | 1.72 | 0.09 | 29.58 | 121.51 | 31.57 | 6.6 |
| semiOS | 3.25 | 0.17 | 32.76 | 130.23 | 5.8 | 7.04 |
| Total | 1.91 | 0.1 | 30.58 | 124.42 | 31.57 | 6.73 |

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
  <Node type="add" in="ZWN,C|ZWN,D|ZWN,Z|ZWN,B" out="s"/>
  <Node type="rolling_decay" in="s" window="24|36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1442 · bitmeta · af-pure-news-13 select4 · set 2
- Title: 1h bar - set 1420 (basis level z flipped + whale flipped + title and body tone, no liquidation) plus an IS leg (Coinbase premium, KuCoin gap change, basis level x2, basis change), decay 24|36|48
- Sentence: Coinbase-style spot demand, a cheap perpetual basis against its own week and whales leaning against the crowd all point the same way as upbeat news coverage; add the slow news tone to these positioning signals, without the liquidation leg.
- Params: `{"s.in": "ZWN,C", "sd.window": "48"}`
- Pool corr: 0.5559466791704942  ·  mine: 0.9232119883170411
- IR estimated from pnl curve: 0.1315

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 29.76 | 101.14 | 31.86 | 8.04 | 48.0 | 56.0 |
| semiOS | 3.44 | 0.18 | 34.03 | 108.58 | 6.46 | 8.75 | 120.0 | 133.0 |
| Total | 1.91 | 0.1 | 31.12 | 103.63 | 31.86 | 8.26 | 72.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 0.57 | 0.03 | 15.44 | 102.78 | 29.82 | 4.12 |
| 2022 | 3.82 | 0.2 | 47.14 | 106.6 | 4.88 | 12.12 |
| 2023 | 0.57 | 0.03 | 5.21 | 97.98 | 12.46 | 1.46 |
| 2024 | 2.29 | 0.12 | 50.92 | 97.25 | 13.0 | 14.35 |
| 2025 | 3.44 | 0.18 | 39.13 | 99.8 | 6.46 | 10.74 |
| 2026 | 3.44 | 0.18 | 28.86 | 117.36 | 3.35 | 6.74 |
| IS | 1.72 | 0.09 | 29.76 | 101.14 | 31.86 | 8.04 |
| semiOS | 3.44 | 0.18 | 34.03 | 108.58 | 6.46 | 8.75 |
| Total | 1.91 | 0.1 | 31.12 | 103.63 | 31.86 | 8.26 |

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
  <Node type="add" in="ZWN,C|ZWN,D|ZWN,Z|ZWN,B" out="s"/>
  <Node type="rolling_decay" in="s" window="24|36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1446 · bitmeta · af-pure-news-13 select4 · set 6
- Title: 1h bar - set 1420 (basis level z flipped + whale flipped + title and body tone, no liquidation) plus an IS leg (Coinbase premium, KuCoin gap change, basis level x2, basis change), decay 24|36|48
- Sentence: Coinbase-style spot demand, a cheap perpetual basis against its own week and whales leaning against the crowd all point the same way as upbeat news coverage; add the slow news tone to these positioning signals, without the liquidation leg.
- Params: `{"s.in": "ZWN,Z", "sd.window": "24"}`
- Pool corr: 0.4477031556670312  ·  mine: 0.9549586599619441

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 34.37 | 178.56 | 27.75 | 5.16 | 50.0 | 56.0 |
| semiOS | 2.67 | 0.14 | 28.38 | 194.7 | 5.46 | 4.0 | 122.0 | 134.0 |
| Total | 2.1 | 0.11 | 32.33 | 183.96 | 27.75 | 4.77 | 74.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 0.38 | 0.02 | 12.21 | 172.25 | 27.75 | 1.94 |
| 2022 | 5.35 | 0.28 | 66.87 | 189.9 | 3.72 | 9.65 |
| 2023 | 1.53 | 0.08 | 14.91 | 175.11 | 8.96 | 2.33 |
| 2024 | 2.29 | 0.12 | 43.26 | 177.08 | 9.56 | 6.69 |
| 2025 | 2.67 | 0.14 | 27.99 | 184.78 | 5.46 | 4.15 |
| 2026 | 3.06 | 0.16 | 28.74 | 204.63 | 4.4 | 3.85 |
| IS | 2.1 | 0.11 | 34.37 | 178.56 | 27.75 | 5.16 |
| semiOS | 2.67 | 0.14 | 28.38 | 194.7 | 5.46 | 4.0 |
| Total | 2.1 | 0.11 | 32.33 | 183.96 | 27.75 | 4.77 |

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
  <Node type="add" in="ZWN,C|ZWN,D|ZWN,Z|ZWN,B" out="s"/>
  <Node type="rolling_decay" in="s" window="24|36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1447 · bitmeta · af-pure-news-13 select4 · set 7
- Title: 1h bar - set 1420 (basis level z flipped + whale flipped + title and body tone, no liquidation) plus an IS leg (Coinbase premium, KuCoin gap change, basis level x2, basis change), decay 24|36|48
- Sentence: Coinbase-style spot demand, a cheap perpetual basis against its own week and whales leaning against the crowd all point the same way as upbeat news coverage; add the slow news tone to these positioning signals, without the liquidation leg.
- Params: `{"s.in": "ZWN,Z", "sd.window": "36"}`
- Pool corr: 0.4758231806508923  ·  mine: 0.931785393282663
- IR estimated from pnl curve: 0.1310

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 29.01 | 137.08 | 26.72 | 5.68 | 49.0 | 56.0 |
| semiOS | 2.87 | 0.15 | 30.17 | 150.04 | 6.61 | 5.52 | 122.0 | 134.0 |
| Total | 1.91 | 0.1 | 29.35 | 141.42 | 26.72 | 5.62 | 73.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 0.19 | 0.01 | 8.02 | 134.11 | 26.72 | 1.64 |
| 2022 | 4.78 | 0.25 | 57.98 | 145.18 | 3.69 | 10.94 |
| 2023 | 1.15 | 0.06 | 10.39 | 133.39 | 8.84 | 2.13 |
| 2024 | 1.91 | 0.1 | 39.41 | 135.71 | 9.98 | 7.96 |
| 2025 | 2.87 | 0.15 | 29.97 | 141.33 | 6.61 | 5.81 |
| 2026 | 3.44 | 0.18 | 30.32 | 158.77 | 3.75 | 5.23 |
| IS | 1.72 | 0.09 | 29.01 | 137.08 | 26.72 | 5.68 |
| semiOS | 2.87 | 0.15 | 30.17 | 150.04 | 6.61 | 5.52 |
| Total | 1.91 | 0.1 | 29.35 | 141.42 | 26.72 | 5.62 |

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
  <Node type="add" in="ZWN,C|ZWN,D|ZWN,Z|ZWN,B" out="s"/>
  <Node type="rolling_decay" in="s" window="24|36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1448 · bitmeta · af-pure-news-13 select4 · set 8
- Title: 1h bar - set 1420 (basis level z flipped + whale flipped + title and body tone, no liquidation) plus an IS leg (Coinbase premium, KuCoin gap change, basis level x2, basis change), decay 24|36|48
- Sentence: Coinbase-style spot demand, a cheap perpetual basis against its own week and whales leaning against the crowd all point the same way as upbeat news coverage; add the slow news tone to these positioning signals, without the liquidation leg.
- Params: `{"s.in": "ZWN,Z", "sd.window": "48"}`
- Pool corr: 0.5013714781796202  ·  mine: 0.9039232675255529
- IR estimated from pnl curve: 0.1256

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 27.72 | 114.39 | 27.61 | 6.55 | 49.0 | 56.0 |
| semiOS | 3.06 | 0.16 | 32.31 | 124.92 | 7.06 | 7.1 | 121.0 | 134.0 |
| Total | 1.91 | 0.1 | 29.2 | 117.91 | 27.61 | 6.72 | 73.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 0.19 | 0.01 | 6.24 | 114.45 | 27.61 | 1.49 |
| 2022 | 4.2 | 0.22 | 51.41 | 119.98 | 3.93 | 11.74 |
| 2023 | 0.76 | 0.04 | 7.49 | 110.21 | 10.64 | 1.86 |
| 2024 | 2.29 | 0.12 | 45.53 | 112.96 | 11.49 | 11.04 |
| 2025 | 2.87 | 0.15 | 31.43 | 116.98 | 7.06 | 7.36 |
| 2026 | 3.82 | 0.2 | 33.13 | 132.86 | 3.0 | 6.83 |
| IS | 1.72 | 0.09 | 27.72 | 114.39 | 27.61 | 6.55 |
| semiOS | 3.06 | 0.16 | 32.31 | 124.92 | 7.06 | 7.1 |
| Total | 1.91 | 0.1 | 29.2 | 117.91 | 27.61 | 6.72 |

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
  <Node type="add" in="ZWN,C|ZWN,D|ZWN,Z|ZWN,B" out="s"/>
  <Node type="rolling_decay" in="s" window="24|36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1449 · bitmeta · af-pure-news-13 select4 · set 9
- Title: 1h bar - set 1420 (basis level z flipped + whale flipped + title and body tone, no liquidation) plus an IS leg (Coinbase premium, KuCoin gap change, basis level x2, basis change), decay 24|36|48
- Sentence: Coinbase-style spot demand, a cheap perpetual basis against its own week and whales leaning against the crowd all point the same way as upbeat news coverage; add the slow news tone to these positioning signals, without the liquidation leg.
- Params: `{"s.in": "ZWN,B", "sd.window": "24"}`
- Pool corr: 0.4744288811673038  ·  mine: 0.949798511754421

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 46.37 | 196.6 | 31.14 | 6.4 | 50.0 | 56.0 |
| semiOS | 2.48 | 0.13 | 26.24 | 211.19 | 5.61 | 3.42 | 123.0 | 134.0 |
| Total | 2.1 | 0.11 | 39.61 | 201.48 | 31.14 | 5.4 | 74.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.91 | 0.1 | 69.66 | 198.32 | 30.18 | 9.62 |
| 2022 | 5.16 | 0.27 | 64.21 | 203.46 | 4.65 | 8.65 |
| 2023 | 1.53 | 0.08 | 14.98 | 192.24 | 8.67 | 2.13 |
| 2024 | 1.91 | 0.1 | 36.37 | 192.46 | 9.52 | 5.18 |
| 2025 | 2.29 | 0.12 | 26.52 | 199.35 | 5.61 | 3.64 |
| 2026 | 2.48 | 0.13 | 25.92 | 223.05 | 5.07 | 3.18 |
| IS | 2.1 | 0.11 | 46.37 | 196.6 | 31.14 | 6.4 |
| semiOS | 2.48 | 0.13 | 26.24 | 211.19 | 5.61 | 3.42 |
| Total | 2.1 | 0.11 | 39.61 | 201.48 | 31.14 | 5.4 |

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
  <Node type="add" in="ZWN,C|ZWN,D|ZWN,Z|ZWN,B" out="s"/>
  <Node type="rolling_decay" in="s" window="24|36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1450 · bitmeta · af-pure-news-13 select4 · set 10
- Title: 1h bar - set 1420 (basis level z flipped + whale flipped + title and body tone, no liquidation) plus an IS leg (Coinbase premium, KuCoin gap change, basis level x2, basis change), decay 24|36|48
- Sentence: Coinbase-style spot demand, a cheap perpetual basis against its own week and whales leaning against the crowd all point the same way as upbeat news coverage; add the slow news tone to these positioning signals, without the liquidation leg.
- Params: `{"s.in": "ZWN,B", "sd.window": "36"}`
- Pool corr: 0.5053160855153652  ·  mine: 0.9471579556960121
- IR estimated from pnl curve: 0.1384

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 41.9 | 151.94 | 29.17 | 7.46 | 49.0 | 56.0 |
| semiOS | 2.67 | 0.14 | 29.34 | 163.76 | 6.98 | 4.94 | 122.0 | 134.0 |
| Total | 1.91 | 0.1 | 37.66 | 155.89 | 29.17 | 6.61 | 73.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.72 | 0.09 | 64.61 | 156.31 | 29.17 | 11.32 |
| 2022 | 4.39 | 0.23 | 55.3 | 156.62 | 3.88 | 9.67 |
| 2023 | 1.15 | 0.06 | 11.41 | 147.23 | 8.5 | 2.12 |
| 2024 | 1.72 | 0.09 | 36.02 | 147.65 | 10.13 | 6.68 |
| 2025 | 2.67 | 0.14 | 29.93 | 152.96 | 6.98 | 5.36 |
| 2026 | 2.87 | 0.15 | 28.7 | 174.57 | 4.64 | 4.5 |
| IS | 1.91 | 0.1 | 41.9 | 151.94 | 29.17 | 7.46 |
| semiOS | 2.67 | 0.14 | 29.34 | 163.76 | 6.98 | 4.94 |
| Total | 1.91 | 0.1 | 37.66 | 155.89 | 29.17 | 6.61 |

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
  <Node type="add" in="ZWN,C|ZWN,D|ZWN,Z|ZWN,B" out="s"/>
  <Node type="rolling_decay" in="s" window="24|36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1451 · bitmeta · af-pure-news-13 select4 · set 11
- Title: 1h bar - set 1420 (basis level z flipped + whale flipped + title and body tone, no liquidation) plus an IS leg (Coinbase premium, KuCoin gap change, basis level x2, basis change), decay 24|36|48
- Sentence: Coinbase-style spot demand, a cheap perpetual basis against its own week and whales leaning against the crowd all point the same way as upbeat news coverage; add the slow news tone to these positioning signals, without the liquidation leg.
- Params: `{"s.in": "ZWN,B", "sd.window": "48"}`
- Pool corr: 0.5343709449722785  ·  mine: 0.9364331220060009
- IR estimated from pnl curve: 0.1264

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 34.33 | 125.89 | 28.75 | 7.39 | 48.0 | 56.0 |
| semiOS | 2.87 | 0.15 | 32.9 | 135.89 | 7.66 | 6.66 | 121.0 | 134.0 |
| Total | 1.91 | 0.1 | 33.8 | 129.23 | 28.75 | 7.13 | 72.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.34 | 0.07 | 44.05 | 130.88 | 28.75 | 9.22 |
| 2022 | 3.82 | 0.2 | 48.73 | 129.25 | 4.06 | 10.33 |
| 2023 | 0.76 | 0.04 | 8.64 | 121.21 | 9.9 | 1.95 |
| 2024 | 1.72 | 0.09 | 35.65 | 122.27 | 14.42 | 7.99 |
| 2025 | 2.67 | 0.14 | 32.24 | 125.96 | 7.66 | 7.01 |
| 2026 | 3.44 | 0.18 | 33.5 | 145.84 | 3.95 | 6.29 |
| IS | 1.72 | 0.09 | 34.33 | 125.89 | 28.75 | 7.39 |
| semiOS | 2.87 | 0.15 | 32.9 | 135.89 | 7.66 | 6.66 |
| Total | 1.91 | 0.1 | 33.8 | 129.23 | 28.75 | 7.13 |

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
  <Node type="add" in="ZWN,C|ZWN,D|ZWN,Z|ZWN,B" out="s"/>
  <Node type="rolling_decay" in="s" window="24|36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1511 · bitmeta · af-pure-news-7 select13 · set 0
- Title: 4h bar - OKX + KuCoin spot gap z42 + Hyperliquid gap flipped + one news leg (title 2 d, body 7 d or both), no liquidation, decay 6|8|12
- Sentence: Spot venues that price a coin rich against the Binance perpetual show real spot demand; combine three such venue signals and add the slow news tone as a smaller fourth leg that steadies the recent years.
- Params: `{"s.in": "AKH,T", "sd.window": "6"}`
- Pool corr: 0.330626409167013  ·  mine: 0.4816817889334715

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 35.94 | 225.29 | 20.46 | 4.24 | 48.0 | 58.0 |
| semiOS | 2.67 | 0.14 | 19.69 | 245.9 | 4.73 | 2.24 | 122.0 | 138.0 |
| Total | 2.48 | 0.13 | 30.46 | 232.18 | 20.46 | 3.56 | 73.0 | 85.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | -0.19 | -0.01 | -3.12 | 198.83 | 19.79 | -0.43 |
| 2022 | 4.2 | 0.22 | 57.46 | 229.95 | 8.99 | 6.85 |
| 2023 | 2.67 | 0.14 | 24.15 | 243.06 | 4.8 | 2.72 |
| 2024 | 3.82 | 0.2 | 64.99 | 229.35 | 7.89 | 7.76 |
| 2025 | 3.06 | 0.16 | 26.27 | 233.12 | 4.73 | 3.09 |
| 2026 | 1.53 | 0.08 | 13.03 | 258.8 | 3.96 | 1.38 |
| IS | 2.48 | 0.13 | 35.94 | 225.29 | 20.46 | 4.24 |
| semiOS | 2.67 | 0.14 | 19.69 | 245.9 | 4.73 | 2.24 |
| Total | 2.48 | 0.13 | 30.46 | 232.18 | 20.46 | 3.56 |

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
  <Node type="add" in="AKH,T|AKH,Tb|AKH,N" out="s"/>
  <Node type="rolling_decay" in="s" window="6|8|12" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1512 · bitmeta · af-pure-news-7 select13 · set 1
- Title: 4h bar - OKX + KuCoin spot gap z42 + Hyperliquid gap flipped + one news leg (title 2 d, body 7 d or both), no liquidation, decay 6|8|12
- Sentence: Spot venues that price a coin rich against the Binance perpetual show real spot demand; combine three such venue signals and add the slow news tone as a smaller fourth leg that steadies the recent years.
- Params: `{"s.in": "AKH,T", "sd.window": "8"}`
- Pool corr: 0.3428339771679178  ·  mine: 0.5083384043690623

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 37.87 | 188.97 | 19.43 | 5.45 | 48.0 | 58.0 |
| semiOS | 2.48 | 0.13 | 18.67 | 206.24 | 5.2 | 2.54 | 121.0 | 137.0 |
| Total | 2.29 | 0.12 | 31.43 | 194.75 | 19.43 | 4.48 | 72.0 | 85.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 0.76 | 0.04 | 19.83 | 166.85 | 18.36 | 3.26 |
| 2022 | 3.82 | 0.2 | 53.17 | 194.39 | 9.28 | 7.49 |
| 2023 | 2.48 | 0.13 | 21.93 | 203.51 | 4.79 | 2.95 |
| 2024 | 2.67 | 0.14 | 56.41 | 191.17 | 10.99 | 8.08 |
| 2025 | 2.87 | 0.15 | 25.71 | 194.83 | 5.2 | 3.62 |
| 2026 | 1.34 | 0.07 | 11.55 | 217.75 | 3.93 | 1.45 |
| IS | 2.29 | 0.12 | 37.87 | 188.97 | 19.43 | 5.45 |
| semiOS | 2.48 | 0.13 | 18.67 | 206.24 | 5.2 | 2.54 |
| Total | 2.29 | 0.12 | 31.43 | 194.75 | 19.43 | 4.48 |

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
  <Node type="add" in="AKH,T|AKH,Tb|AKH,N" out="s"/>
  <Node type="rolling_decay" in="s" window="6|8|12" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1513 · bitmeta · af-pure-news-7 select13 · set 2
- Title: 4h bar - OKX + KuCoin spot gap z42 + Hyperliquid gap flipped + one news leg (title 2 d, body 7 d or both), no liquidation, decay 6|8|12
- Sentence: Spot venues that price a coin rich against the Binance perpetual show real spot demand; combine three such venue signals and add the slow news tone as a smaller fourth leg that steadies the recent years.
- Params: `{"s.in": "AKH,T", "sd.window": "12"}`
- Pool corr: 0.3831503498476484  ·  mine: 0.5441805800914651
- IR estimated from pnl curve: 0.1359

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 30.08 | 149.41 | 23.84 | 5.37 | 47.0 | 58.0 |
| semiOS | 2.48 | 0.13 | 18.77 | 160.74 | 5.65 | 3.3 | 119.0 | 136.0 |
| Total | 1.91 | 0.1 | 26.3 | 153.2 | 23.84 | 4.68 | 71.0 | 84.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | -0.38 | -0.02 | -8.11 | 135.91 | 21.04 | -1.63 |
| 2022 | 3.25 | 0.17 | 47.71 | 154.47 | 9.75 | 8.46 |
| 2023 | 2.1 | 0.11 | 19.82 | 158.66 | 5.14 | 3.42 |
| 2024 | 2.67 | 0.14 | 60.93 | 148.62 | 11.72 | 11.23 |
| 2025 | 3.06 | 0.16 | 26.78 | 151.28 | 5.65 | 4.85 |
| 2026 | 1.34 | 0.07 | 10.68 | 170.28 | 3.75 | 1.72 |
| IS | 1.91 | 0.1 | 30.08 | 149.41 | 23.84 | 5.37 |
| semiOS | 2.48 | 0.13 | 18.77 | 160.74 | 5.65 | 3.3 |
| Total | 1.91 | 0.1 | 26.3 | 153.2 | 23.84 | 4.68 |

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
  <Node type="add" in="AKH,T|AKH,Tb|AKH,N" out="s"/>
  <Node type="rolling_decay" in="s" window="6|8|12" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1522 · bitmeta · af-pure-news-16 select6 · set 2
- Title: 1h bar - three venue legs (XT gap flipped, Coinbase premium, Hyperliquid flipped, Crypto.com gap, Phemex premium) + one news leg (body or title+body), no liquidation, decay 24|36
- Sentence: Spot venues that price a coin rich against the Binance perpetual show real spot demand; combine three such venue signals and add the slow news tone as a smaller fourth leg that steadies the recent years.
- Params: `{"s.in": "XtCH,N", "sd.window": "24"}`
- Pool corr: 0.6049971332517768  ·  mine: 0.9587217082968098
- IR estimated from pnl curve: 0.1299

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.53 | 0.08 | 24.6 | 167.43 | 32.75 | 3.81 | 42.0 | 66.0 |
| semiOS | 3.44 | 0.18 | 36.11 | 218.2 | 7.2 | 5.04 | 113.0 | 153.0 |
| Total | 1.91 | 0.1 | 28.42 | 184.38 | 32.75 | 4.22 | 65.0 | 95.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | -0.96 | -0.05 | -22.83 | 156.69 | 30.81 | -3.99 |
| 2022 | 3.25 | 0.17 | 53.39 | 186.59 | 8.68 | 7.84 |
| 2023 | 1.72 | 0.09 | 19.64 | 163.42 | 10.01 | 3.29 |
| 2024 | 1.91 | 0.1 | 48.25 | 163.13 | 12.52 | 8.1 |
| 2025 | 3.82 | 0.2 | 51.46 | 179.14 | 7.2 | 7.87 |
| 2026 | 2.48 | 0.13 | 20.62 | 257.28 | 3.79 | 2.2 |
| IS | 1.53 | 0.08 | 24.6 | 167.43 | 32.75 | 3.81 |
| semiOS | 3.44 | 0.18 | 36.11 | 218.2 | 7.2 | 5.04 |
| Total | 1.91 | 0.1 | 28.42 | 184.38 | 32.75 | 4.22 |

```xml
<Nodes>
  <Node type="load_data_resample" in="news_coin_net_body_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nb"/>
  <Node type="fillna" in="nb" value="0" out="nb0"/>
  <Node type="rolling_mean" in="nb0" window="252" out="bdm"/>
  <Node type="universe" in="bdm" universeId="MinCap20MVol2M_NF10" out="bdu"/>
  <Node type="csznormalize" in="bdu" out="Cbd"/>
  <Node type="fillna" in="Cbd" value="0" out="Tb"/>
  <Node type="load_data_resample" in="news_coin_net_title_1h_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nt"/>
  <Node type="fillna" in="nt" value="0" out="nt0"/>
  <Node type="rolling_mean" in="nt0" window="72" out="tm"/>
  <Node type="universe" in="tm" universeId="MinCap20MVol2M_NF10" out="tu"/>
  <Node type="csznormalize" in="tu" out="Ct"/>
  <Node type="fillna" in="Ct" value="0" out="T"/>
  <Node type="load_data_resample" in="cryptocom_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gcx"/>
  <Node type="rolling_zscore" in="gcx" window="168" out="zcx"/>
  <Node type="universe" in="zcx" universeId="MinCap20MVol2M_NF10" out="zcxu"/>
  <Node type="csznormalize" in="zcxu" out="Ccx"/>
  <Node type="fillna" in="Ccx" value="0" out="X"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_xt_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gx"/>
  <Node type="rolling_zscore" in="gx" window="168" out="zx"/>
  <Node type="universe" in="zx" universeId="MinCap20MVol2M_NF10" out="zxu"/>
  <Node type="csznormalize" in="zxu" out="Cx"/>
  <Node type="flip" in="Cx" out="CxN"/>
  <Node type="fillna" in="CxN" value="0" out="Xt"/>
  <Node type="load_data_resample" in="coinbase_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="pxc"/>
  <Node type="div" in="cu,pxc" out="cr"/>
  <Node type="rolling_mean" in="cr" window="6" out="cm"/>
  <Node type="rolling_zscore" in="cm" window="168" out="zc"/>
  <Node type="universe" in="zc" universeId="MinCap20MVol2M_NF10" out="zcu"/>
  <Node type="csznormalize" in="zcu" out="Cc"/>
  <Node type="fillna" in="Cc" value="0" out="C"/>
  <Node type="load_data_resample" in="phemex_spot_usdt_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="vu"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="pxp"/>
  <Node type="div" in="vu,pxp" out="vr"/>
  <Node type="rolling_mean" in="vr" window="12" out="vm"/>
  <Node type="rolling_zscore" in="vm" window="168" out="zv"/>
  <Node type="universe" in="zv" universeId="MinCap20MVol2M_NF10" out="zvu"/>
  <Node type="csznormalize" in="zvu" out="Cv"/>
  <Node type="fillna" in="Cv" value="0" out="Ph"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_hyperliquid_usdm_usdc.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="hd"/>
  <Node type="rolling_mean" in="hd" window="6" out="hm"/>
  <Node type="rolling_zscore" in="hm" window="168" out="zh"/>
  <Node type="universe" in="zh" universeId="MinCap20MVol2M_NF10" out="zhu"/>
  <Node type="csznormalize" in="zhu" out="Ch"/>
  <Node type="flip" in="Ch" out="ChN"/>
  <Node type="fillna" in="ChN" value="0" out="H"/>
  <Node type="add" in="T,Tb" out="N"/>
  <Node type="add" in="Xt,C" out="XtC"/>
  <Node type="add" in="XtC,H" out="XtCH"/>
  <Node type="add" in="XtC,X" out="XtCX"/>
  <Node type="add" in="XtC,Ph" out="XtCP"/>
  <Node type="add" in="Xt,X" out="XtX"/>
  <Node type="add" in="XtX,H" out="XtXH"/>
  <Node type="add" in="XtCH,Tb|XtCH,N|XtCX,Tb|XtCP,Tb|XtXH,Tb|XtXH,N" out="s"/>
  <Node type="rolling_decay" in="s" window="24|36" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1546 · bitmeta · af-pure-news-18 select2 · set 5 · SUBMITTED
- Title: 4h bar - two venue legs (XT gap flipped, Crypto.com gap, Coinbase premium, Gate premium flipped) + Hyperliquid flipped + title tone 2 d, no liquidation, decay 6|8|12
- Sentence: Spot venues that price a coin rich against the Binance perpetual show real spot demand and coins with upbeat headlines keep drawing buyers; combine venue signals on a 4h bar with the news title tone.
- Params: `{"s.in": "XtCH,T", "sd.window": "12"}`
- Pool corr: 0.38166247302144657  ·  mine: 0.6884495893155649
- IR estimated from pnl curve: 0.1305

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 25.31 | 144.28 | 29.82 | 4.8 | 45.0 | 61.0 |
| semiOS | 3.06 | 0.16 | 25.1 | 155.7 | 3.93 | 4.53 | 120.0 | 141.0 |
| Total | 1.91 | 0.1 | 25.24 | 148.1 | 29.82 | 4.71 | 70.0 | 87.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | -0.57 | -0.03 | -15.51 | 143.49 | 28.39 | -2.96 |
| 2022 | 3.25 | 0.17 | 42.05 | 154.31 | 7.04 | 7.47 |
| 2023 | 0.76 | 0.04 | 6.96 | 139.96 | 8.42 | 1.36 |
| 2024 | 3.06 | 0.16 | 67.88 | 139.41 | 10.99 | 13.34 |
| 2025 | 3.44 | 0.18 | 31.65 | 143.97 | 3.93 | 6.02 |
| 2026 | 2.1 | 0.11 | 18.44 | 167.48 | 3.93 | 3.02 |
| IS | 1.72 | 0.09 | 25.31 | 144.28 | 29.82 | 4.8 |
| semiOS | 3.06 | 0.16 | 25.1 | 155.7 | 3.93 | 4.53 |
| Total | 1.91 | 0.1 | 25.24 | 148.1 | 29.82 | 4.71 |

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
  <Node type="add" in="XtXH,T|XtCH,T|CPH,T|XCH,T" out="s"/>
  <Node type="rolling_decay" in="s" window="6|8|12" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1589 · bitmeta · af-pure-newsfd-1 select2 · set 2
- Title: 4h bar - OKX or Gate.io minus Binance funding differential flipped + body tone 7 d + 5m title tone 3 d, no liquidation
- Sentence: Coins whose funding on OKX or Gate.io runs above Binance funding are crowded abroad and lag, while coins with good news keep rising; combine both.
- Params: `{"fo.in": "okx_usdm_usdt.funding_rate_stats.mean_5m", "s.in": "N,F2", "sd.window": "6"}`
- Pool corr: 0.3389333797866365  ·  mine: 0.5278357792648456

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 38.11 | 143.2 | 9.56 | 7.34 | 42.0 | 63.0 |
| semiOS | 3.25 | 0.17 | 39.31 | 153.78 | 6.21 | 6.93 | 109.0 | 159.0 |
| Total | 2.1 | 0.11 | 38.58 | 146.74 | 9.56 | 7.22 | 64.0 | 95.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.25 | 0.17 | 79.97 | 145.78 | 9.56 | 15.03 |
| 2022 | 1.72 | 0.09 | 23.47 | 148.87 | 6.24 | 4.32 |
| 2023 | 0.96 | 0.05 | 8.71 | 146.59 | 9.25 | 1.63 |
| 2024 | 1.91 | 0.1 | 40.81 | 131.57 | 8.62 | 8.5 |
| 2025 | 2.87 | 0.15 | 30.54 | 132.07 | 5.1 | 6.34 |
| 2026 | 4.39 | 0.23 | 48.0 | 175.57 | 4.24 | 7.49 |
| IS | 1.91 | 0.1 | 38.11 | 143.2 | 9.56 | 7.34 |
| semiOS | 3.25 | 0.17 | 39.31 | 153.78 | 6.21 | 6.93 |
| Total | 2.1 | 0.11 | 38.58 | 146.74 | 9.56 | 7.22 |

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
  <Node type="load_data_resample" in="okx_usdm_usdt.funding_rate_stats.mean_5m|gateio_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fo"/>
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
  <Node type="add" in="N,F|N,F2" out="s"/>
  <Node type="rolling_decay" in="s" window="6|12" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1590 · bitmeta · af-pure-newsfd-1 select2 · set 3
- Title: 4h bar - OKX or Gate.io minus Binance funding differential flipped + body tone 7 d + 5m title tone 3 d, no liquidation
- Sentence: Coins whose funding on OKX or Gate.io runs above Binance funding are crowded abroad and lag, while coins with good news keep rising; combine both.
- Params: `{"fo.in": "okx_usdm_usdt.funding_rate_stats.mean_5m", "s.in": "N,F2", "sd.window": "12"}`
- Pool corr: 0.3997497987167219  ·  mine: 0.5924796983724391
- IR estimated from pnl curve: 0.1295

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.53 | 0.08 | 34.3 | 97.24 | 13.87 | 9.6 | 42.0 | 63.0 |
| semiOS | 3.44 | 0.18 | 41.16 | 106.51 | 5.03 | 10.55 | 110.0 | 157.0 |
| Total | 1.91 | 0.1 | 36.72 | 100.34 | 13.87 | 9.96 | 64.0 | 94.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.25 | 0.17 | 83.55 | 100.46 | 9.72 | 22.79 |
| 2022 | 1.34 | 0.07 | 18.16 | 100.55 | 6.74 | 4.95 |
| 2023 | 0.38 | 0.02 | 4.8 | 97.72 | 12.12 | 1.35 |
| 2024 | 1.34 | 0.07 | 31.51 | 90.25 | 13.87 | 9.57 |
| 2025 | 3.06 | 0.16 | 33.99 | 90.61 | 5.03 | 10.28 |
| 2026 | 4.78 | 0.25 | 48.29 | 122.46 | 2.25 | 10.8 |
| IS | 1.53 | 0.08 | 34.3 | 97.24 | 13.87 | 9.6 |
| semiOS | 3.44 | 0.18 | 41.16 | 106.51 | 5.03 | 10.55 |
| Total | 1.91 | 0.1 | 36.72 | 100.34 | 13.87 | 9.96 |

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
  <Node type="load_data_resample" in="okx_usdm_usdt.funding_rate_stats.mean_5m|gateio_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fo"/>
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
  <Node type="add" in="N,F|N,F2" out="s"/>
  <Node type="rolling_decay" in="s" window="6|12" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1607 · bitmeta · af-pure-newsfd-4 select2 · set 0
- Title: 1h bar - set 1589 recipe on 1h (OKX minus Binance funding diff flipped x1 or x2, z 1 week) + body tone 7 d + title tone 3 d, no liquidation
- Sentence: Coins whose OKX funding runs above Binance funding lag, coins with good news keep rising; the same pair on an hourly book.
- Params: `{"s.in": "N,F", "sd.window": "12"}`
- Pool corr: 0.5241477143884534  ·  mine: 0.7457490194276134

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 38.38 | 155.46 | 15.07 | 6.96 | 41.0 | 67.0 |
| semiOS | 3.06 | 0.16 | 43.59 | 178.28 | 10.08 | 6.93 | 108.0 | 162.0 |
| Total | 2.1 | 0.11 | 40.16 | 163.07 | 15.07 | 6.96 | 63.0 | 99.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.87 | 0.15 | 66.3 | 158.76 | 15.07 | 11.44 |
| 2022 | 1.72 | 0.09 | 26.74 | 165.66 | 9.72 | 4.42 |
| 2023 | 0.57 | 0.03 | 7.15 | 161.95 | 11.06 | 1.21 |
| 2024 | 2.1 | 0.11 | 53.7 | 135.5 | 10.63 | 10.86 |
| 2025 | 2.87 | 0.15 | 39.99 | 138.49 | 7.91 | 7.91 |
| 2026 | 3.63 | 0.19 | 47.07 | 218.09 | 6.48 | 5.91 |
| IS | 1.91 | 0.1 | 38.38 | 155.46 | 15.07 | 6.96 |
| semiOS | 3.06 | 0.16 | 43.59 | 178.28 | 10.08 | 6.93 |
| Total | 2.1 | 0.11 | 40.16 | 163.07 | 15.07 | 6.96 |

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
  <Node type="add" in="B,T" out="N"/>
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
  <Node type="add" in="N,F|N,F2" out="s"/>
  <Node type="rolling_decay" in="s" window="12|24|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1608 · bitmeta · af-pure-newsfd-4 select2 · set 1
- Title: 1h bar - set 1589 recipe on 1h (OKX minus Binance funding diff flipped x1 or x2, z 1 week) + body tone 7 d + title tone 3 d, no liquidation
- Sentence: Coins whose OKX funding runs above Binance funding lag, coins with good news keep rising; the same pair on an hourly book.
- Params: `{"s.in": "N,F", "sd.window": "24"}`
- Pool corr: 0.5426311982153086  ·  mine: 0.7479931411235309
- IR estimated from pnl curve: 0.1289

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.53 | 0.08 | 32.06 | 115.2 | 14.53 | 7.73 | 40.0 | 66.0 |
| semiOS | 3.25 | 0.17 | 45.34 | 138.34 | 8.27 | 9.3 | 109.0 | 164.0 |
| Total | 1.91 | 0.1 | 36.52 | 122.92 | 14.53 | 8.26 | 63.0 | 99.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.48 | 0.13 | 54.52 | 119.89 | 13.8 | 12.46 |
| 2022 | 1.53 | 0.08 | 24.39 | 121.02 | 9.55 | 5.52 |
| 2023 | 0.38 | 0.02 | 3.82 | 116.42 | 12.88 | 0.9 |
| 2024 | 1.72 | 0.09 | 45.83 | 103.51 | 13.6 | 12.13 |
| 2025 | 2.87 | 0.15 | 41.11 | 106.0 | 8.14 | 10.63 |
| 2026 | 4.2 | 0.22 | 49.43 | 170.7 | 5.59 | 7.93 |
| IS | 1.53 | 0.08 | 32.06 | 115.2 | 14.53 | 7.73 |
| semiOS | 3.25 | 0.17 | 45.34 | 138.34 | 8.27 | 9.3 |
| Total | 1.91 | 0.1 | 36.52 | 122.92 | 14.53 | 8.26 |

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
  <Node type="add" in="B,T" out="N"/>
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
  <Node type="add" in="N,F|N,F2" out="s"/>
  <Node type="rolling_decay" in="s" window="12|24|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1610 · bitmeta · af-pure-newsfd-4 select2 · set 3
- Title: 1h bar - set 1589 recipe on 1h (OKX minus Binance funding diff flipped x1 or x2, z 1 week) + body tone 7 d + title tone 3 d, no liquidation
- Sentence: Coins whose OKX funding runs above Binance funding lag, coins with good news keep rising; the same pair on an hourly book.
- Params: `{"s.in": "N,F2", "sd.window": "12"}`
- Pool corr: 0.38917491006728155  ·  mine: 0.7168378124305375

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 50.12 | 192.98 | 14.47 | 7.28 | 43.0 | 65.0 |
| semiOS | 2.87 | 0.15 | 37.97 | 197.02 | 11.42 | 5.19 | 112.0 | 158.0 |
| Total | 2.48 | 0.13 | 46.1 | 194.34 | 14.47 | 6.59 | 66.0 | 96.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.82 | 0.2 | 97.3 | 195.91 | 14.47 | 13.61 |
| 2022 | 2.29 | 0.12 | 29.41 | 202.37 | 7.04 | 3.98 |
| 2023 | 1.15 | 0.06 | 10.86 | 202.65 | 7.01 | 1.47 |
| 2024 | 2.87 | 0.15 | 63.15 | 171.03 | 9.54 | 10.12 |
| 2025 | 2.48 | 0.13 | 28.3 | 170.27 | 7.16 | 4.55 |
| 2026 | 3.82 | 0.2 | 47.57 | 223.81 | 6.6 | 5.82 |
| IS | 2.48 | 0.13 | 50.12 | 192.98 | 14.47 | 7.28 |
| semiOS | 2.87 | 0.15 | 37.97 | 197.02 | 11.42 | 5.19 |
| Total | 2.48 | 0.13 | 46.1 | 194.34 | 14.47 | 6.59 |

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
  <Node type="add" in="B,T" out="N"/>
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
  <Node type="add" in="N,F|N,F2" out="s"/>
  <Node type="rolling_decay" in="s" window="12|24|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1611 · bitmeta · af-pure-newsfd-4 select2 · set 4
- Title: 1h bar - set 1589 recipe on 1h (OKX minus Binance funding diff flipped x1 or x2, z 1 week) + body tone 7 d + title tone 3 d, no liquidation
- Sentence: Coins whose OKX funding runs above Binance funding lag, coins with good news keep rising; the same pair on an hourly book.
- Params: `{"s.in": "N,F2", "sd.window": "24"}`
- Pool corr: 0.41519359441551457  ·  mine: 0.7351739601452671

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 40.48 | 143.49 | 13.03 | 7.78 | 43.0 | 64.0 |
| semiOS | 3.06 | 0.16 | 39.56 | 153.46 | 9.46 | 6.92 | 113.0 | 160.0 |
| Total | 2.1 | 0.11 | 40.19 | 146.82 | 13.03 | 7.5 | 66.0 | 96.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.63 | 0.19 | 87.12 | 146.01 | 13.03 | 16.35 |
| 2022 | 1.91 | 0.1 | 26.36 | 148.7 | 6.83 | 4.86 |
| 2023 | 0.57 | 0.03 | 5.94 | 147.05 | 8.92 | 1.11 |
| 2024 | 1.91 | 0.1 | 42.68 | 132.23 | 10.52 | 8.84 |
| 2025 | 2.48 | 0.13 | 28.56 | 131.54 | 6.23 | 5.95 |
| 2026 | 4.2 | 0.22 | 50.46 | 175.4 | 5.84 | 7.88 |
| IS | 1.91 | 0.1 | 40.48 | 143.49 | 13.03 | 7.78 |
| semiOS | 3.06 | 0.16 | 39.56 | 153.46 | 9.46 | 6.92 |
| Total | 2.1 | 0.11 | 40.19 | 146.82 | 13.03 | 7.5 |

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
  <Node type="add" in="B,T" out="N"/>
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
  <Node type="add" in="N,F|N,F2" out="s"/>
  <Node type="rolling_decay" in="s" window="12|24|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1612 · bitmeta · af-pure-newsfd-4 select2 · set 5
- Title: 1h bar - set 1589 recipe on 1h (OKX minus Binance funding diff flipped x1 or x2, z 1 week) + body tone 7 d + title tone 3 d, no liquidation
- Sentence: Coins whose OKX funding runs above Binance funding lag, coins with good news keep rising; the same pair on an hourly book.
- Params: `{"s.in": "N,F2", "sd.window": "48"}`
- Pool corr: 0.4672819417300989  ·  mine: 0.7239633358778543
- IR estimated from pnl curve: 0.1321

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 34.08 | 96.3 | 13.3 | 9.64 | 42.0 | 64.0 |
| semiOS | 3.25 | 0.17 | 41.28 | 105.19 | 7.06 | 10.66 | 112.0 | 159.0 |
| Total | 1.91 | 0.1 | 36.52 | 99.26 | 13.3 | 9.99 | 65.0 | 96.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.06 | 0.16 | 73.19 | 100.81 | 13.3 | 19.89 |
| 2022 | 1.53 | 0.08 | 20.51 | 98.54 | 6.72 | 5.7 |
| 2023 | 0.19 | 0.01 | 2.34 | 96.2 | 11.99 | 0.67 |
| 2024 | 1.72 | 0.09 | 40.66 | 89.66 | 12.57 | 12.42 |
| 2025 | 2.67 | 0.14 | 32.57 | 89.33 | 7.06 | 9.99 |
| 2026 | 4.59 | 0.24 | 49.88 | 121.05 | 3.39 | 11.29 |
| IS | 1.72 | 0.09 | 34.08 | 96.3 | 13.3 | 9.64 |
| semiOS | 3.25 | 0.17 | 41.28 | 105.19 | 7.06 | 10.66 |
| Total | 1.91 | 0.1 | 36.52 | 99.26 | 13.3 | 9.99 |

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
  <Node type="add" in="B,T" out="N"/>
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
  <Node type="add" in="N,F|N,F2" out="s"/>
  <Node type="rolling_decay" in="s" window="12|24|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1617 · bitmeta · af-pure-newsfd-6 select2 · set 0
- Title: 4h bar - body tone 7 d + title tone 3 d + OKX funding diff flipped + Crypto.com spot gap z 7 d, no liquidation
- Sentence: Good news, OKX funding above Binance and a Crypto.com spot price above the Binance perp each predict a lagging catch-up on a 4h book.
- Params: `{"s.in": "NF,C", "sd.window": "6"}`
- Pool corr: 0.4584038396437542  ·  mine: 0.9763775315919442
- IR estimated from pnl curve: 0.1280

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.53 | 0.08 | 29.33 | 138.98 | 13.35 | 5.98 | 45.0 | 60.0 |
| semiOS | 3.44 | 0.18 | 43.44 | 176.02 | 8.41 | 6.82 | 109.0 | 156.0 |
| Total | 1.91 | 0.1 | 34.12 | 151.35 | 13.35 | 6.28 | 66.0 | 92.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.91 | 0.1 | 42.02 | 120.12 | 10.43 | 9.58 |
| 2022 | 1.15 | 0.06 | 18.28 | 130.21 | 7.55 | 3.85 |
| 2023 | 1.15 | 0.06 | 11.99 | 159.51 | 13.03 | 2.06 |
| 2024 | 1.91 | 0.1 | 45.65 | 146.13 | 13.19 | 8.56 |
| 2025 | 3.06 | 0.16 | 38.41 | 147.31 | 8.41 | 7.14 |
| 2026 | 4.78 | 0.25 | 48.34 | 204.81 | 3.69 | 6.47 |
| IS | 1.53 | 0.08 | 29.33 | 138.98 | 13.35 | 5.98 |
| semiOS | 3.44 | 0.18 | 43.44 | 176.02 | 8.41 | 6.82 |
| Total | 1.91 | 0.1 | 34.12 | 151.35 | 13.35 | 6.28 |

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
  <Node type="load_data_resample" in="cryptocom_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gc"/>
  <Node type="rolling_zscore" in="gc" window="42" out="zc"/>
  <Node type="universe" in="zc" universeId="MinCap20MVol2M_NF10" out="zcu"/>
  <Node type="csznormalize" in="zcu" out="Cc"/>
  <Node type="fillna" in="Cc" value="0" out="C"/>
  <Node type="add" in="N,F" out="NF"/>
  <Node type="add" in="NF,C|N,C" out="s"/>
  <Node type="rolling_decay" in="s" window="6|12" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1687 · bitmeta · af-pure-newsbd-5 select2 · set 0
- Title: 1h bar - basis change x2 + whale flipped + body and title tone + OKX funding diff flipped x1, decay 2-4 d
- Sentence: News drift, a basis jump reversal and crowded top traders, plus coins whose OKX funding runs above Binance funding lagging after.
- Params: `{"sd.window": "48"}`
- Pool corr: 0.45729973795950385  ·  mine: 0.9652395873059941
- IR estimated from pnl curve: 0.1298

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 36.19 | 142.88 | 15.19 | 6.87 | 49.0 | 56.0 |
| semiOS | 2.87 | 0.15 | 35.67 | 149.09 | 5.88 | 6.49 | 121.0 | 134.0 |
| Total | 1.91 | 0.1 | 35.98 | 144.96 | 15.19 | 6.73 | 73.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.91 | 0.1 | 60.03 | 148.78 | 15.19 | 11.05 |
| 2022 | 3.63 | 0.19 | 45.11 | 143.63 | 4.08 | 8.6 |
| 2023 | 0.76 | 0.04 | 7.85 | 141.15 | 7.88 | 1.52 |
| 2024 | 1.53 | 0.08 | 31.56 | 138.02 | 13.89 | 6.26 |
| 2025 | 2.48 | 0.13 | 27.6 | 139.74 | 5.88 | 5.41 |
| 2026 | 4.2 | 0.22 | 43.71 | 158.46 | 3.36 | 7.56 |
| IS | 1.72 | 0.09 | 36.19 | 142.88 | 15.19 | 6.87 |
| semiOS | 2.87 | 0.15 | 35.67 | 149.09 | 5.88 | 6.49 |
| Total | 1.91 | 0.1 | 35.98 | 144.96 | 15.19 | 6.73 |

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
  <Node type="add" in="B,T" out="N"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_DerivativeTicker_5m.basis_bps" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="b"/>
  <Node type="rolling_mean" in="b" window="6" out="bm"/>
  <Node type="rolling_delta" in="bm" window="24" out="db"/>
  <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="dbu"/>
  <Node type="csznormalize" in="dbu" out="Cd"/>
  <Node type="flip" in="Cd" out="CdN"/>
  <Node type="fillna" in="CdN" value="0" out="D"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.top_long_short_position.long_short_ratio_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="tp"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.top_long_short_account.long_short_ratio_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="ta"/>
  <Node type="div" in="tp,ta" out="wr"/>
  <Node type="rolling_mean" in="wr" window="6" out="wm"/>
  <Node type="rolling_zscore" in="wm" window="168" out="zw"/>
  <Node type="universe" in="zw" universeId="MinCap20MVol2M_NF10" out="zwu"/>
  <Node type="csznormalize" in="zwu" out="Cw"/>
  <Node type="flip" in="Cw" out="CwN"/>
  <Node type="fillna" in="CwN" value="0" out="W"/>
  <Node type="add" in="D,D" out="D2"/>
    <Node type="add" in="D2,D" out="D3"/>
    <Node type="add" in="N,D2" out="ND"/>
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
  <Node type="add" in="ND,W" out="NDW"/>
  <Node type="add" in="NDW,F" out="s"/>
  <Node type="rolling_decay" in="s" window="48|72|96" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1688 · bitmeta · af-pure-newsbd-5 select2 · set 1
- Title: 1h bar - basis change x2 + whale flipped + body and title tone + OKX funding diff flipped x1, decay 2-4 d
- Sentence: News drift, a basis jump reversal and crowded top traders, plus coins whose OKX funding runs above Binance funding lagging after.
- Params: `{"sd.window": "72"}`
- Pool corr: 0.5110126285917165  ·  mine: 0.9512145657170654
- IR estimated from pnl curve: 0.1268

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 34.81 | 111.03 | 14.12 | 8.5 | 48.0 | 56.0 |
| semiOS | 3.25 | 0.17 | 40.09 | 116.66 | 7.32 | 9.3 | 120.0 | 134.0 |
| Total | 1.91 | 0.1 | 36.54 | 112.92 | 14.12 | 8.76 | 72.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.91 | 0.1 | 61.65 | 116.12 | 14.12 | 14.55 |
| 2022 | 3.06 | 0.16 | 37.84 | 111.75 | 4.24 | 9.28 |
| 2023 | 0.38 | 0.02 | 4.31 | 109.54 | 10.42 | 1.08 |
| 2024 | 1.53 | 0.08 | 35.37 | 106.74 | 13.93 | 9.08 |
| 2025 | 2.48 | 0.13 | 30.6 | 107.95 | 7.32 | 7.77 |
| 2026 | 5.16 | 0.27 | 49.5 | 125.39 | 2.51 | 10.82 |
| IS | 1.72 | 0.09 | 34.81 | 111.03 | 14.12 | 8.5 |
| semiOS | 3.25 | 0.17 | 40.09 | 116.66 | 7.32 | 9.3 |
| Total | 1.91 | 0.1 | 36.54 | 112.92 | 14.12 | 8.76 |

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
  <Node type="add" in="B,T" out="N"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_DerivativeTicker_5m.basis_bps" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="b"/>
  <Node type="rolling_mean" in="b" window="6" out="bm"/>
  <Node type="rolling_delta" in="bm" window="24" out="db"/>
  <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="dbu"/>
  <Node type="csznormalize" in="dbu" out="Cd"/>
  <Node type="flip" in="Cd" out="CdN"/>
  <Node type="fillna" in="CdN" value="0" out="D"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.top_long_short_position.long_short_ratio_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="tp"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.top_long_short_account.long_short_ratio_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="ta"/>
  <Node type="div" in="tp,ta" out="wr"/>
  <Node type="rolling_mean" in="wr" window="6" out="wm"/>
  <Node type="rolling_zscore" in="wm" window="168" out="zw"/>
  <Node type="universe" in="zw" universeId="MinCap20MVol2M_NF10" out="zwu"/>
  <Node type="csznormalize" in="zwu" out="Cw"/>
  <Node type="flip" in="Cw" out="CwN"/>
  <Node type="fillna" in="CwN" value="0" out="W"/>
  <Node type="add" in="D,D" out="D2"/>
    <Node type="add" in="D2,D" out="D3"/>
    <Node type="add" in="N,D2" out="ND"/>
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
  <Node type="add" in="ND,W" out="NDW"/>
  <Node type="add" in="NDW,F" out="s"/>
  <Node type="rolling_decay" in="s" window="48|72|96" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1696 · bitmeta · af-pure-newsbd-6 select2 · set 0
- Title: 1h bar - basis change 1 d reversal x2 or x3 + OKX funding diff flipped x1 + body and title tone, no whale, decay 2-4 d
- Sentence: News drift plus a basis jump reversal plus coins whose OKX funding runs above Binance funding lagging after; no top-trader leg.
- Params: `{"ND.in": "N,D2", "sd.window": "48"}`
- Pool corr: 0.487446751017791  ·  mine: 0.9125049837319108

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 44.32 | 156.18 | 14.74 | 7.83 | 47.0 | 58.0 |
| semiOS | 1.91 | 0.1 | 23.86 | 181.03 | 7.86 | 3.68 | 117.0 | 140.0 |
| Total | 2.1 | 0.11 | 37.51 | 164.48 | 14.74 | 6.44 | 70.0 | 86.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.87 | 0.15 | 85.46 | 152.33 | 11.98 | 15.37 |
| 2022 | 3.44 | 0.18 | 48.25 | 159.26 | 5.55 | 8.3 |
| 2023 | 1.53 | 0.08 | 14.75 | 157.8 | 6.48 | 2.56 |
| 2024 | 1.15 | 0.06 | 28.94 | 155.38 | 14.74 | 5.1 |
| 2025 | 1.91 | 0.1 | 25.29 | 162.43 | 7.86 | 4.27 |
| 2026 | 1.91 | 0.1 | 22.36 | 199.65 | 6.01 | 3.07 |
| IS | 2.1 | 0.11 | 44.32 | 156.18 | 14.74 | 7.83 |
| semiOS | 1.91 | 0.1 | 23.86 | 181.03 | 7.86 | 3.68 |
| Total | 2.1 | 0.11 | 37.51 | 164.48 | 14.74 | 6.44 |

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
  <Node type="add" in="B,T" out="N"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_DerivativeTicker_5m.basis_bps" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="b"/>
  <Node type="rolling_mean" in="b" window="6" out="bm"/>
  <Node type="rolling_delta" in="bm" window="24" out="db"/>
  <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="dbu"/>
  <Node type="csznormalize" in="dbu" out="Cd"/>
  <Node type="flip" in="Cd" out="CdN"/>
  <Node type="fillna" in="CdN" value="0" out="D"/>
  <Node type="add" in="D,D" out="D2"/>
    <Node type="add" in="D2,D" out="D3"/>
    <Node type="add" in="N,D2|N,D3" out="ND"/>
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
  <Node type="add" in="ND,F" out="s"/>
  <Node type="rolling_decay" in="s" window="48|72|96" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1697 · bitmeta · af-pure-newsbd-6 select2 · set 1
- Title: 1h bar - basis change 1 d reversal x2 or x3 + OKX funding diff flipped x1 + body and title tone, no whale, decay 2-4 d
- Sentence: News drift plus a basis jump reversal plus coins whose OKX funding runs above Binance funding lagging after; no top-trader leg.
- Params: `{"ND.in": "N,D2", "sd.window": "72"}`
- Pool corr: 0.5396078142795091  ·  mine: 0.8921175928124141

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 43.93 | 124.55 | 13.26 | 9.72 | 45.0 | 60.0 |
| semiOS | 2.1 | 0.11 | 27.86 | 148.32 | 9.23 | 5.31 | 113.0 | 143.0 |
| Total | 2.1 | 0.11 | 38.61 | 132.48 | 13.26 | 8.26 | 67.0 | 88.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.87 | 0.15 | 85.2 | 121.89 | 12.61 | 19.15 |
| 2022 | 2.87 | 0.15 | 42.28 | 126.27 | 6.9 | 9.17 |
| 2023 | 0.96 | 0.05 | 10.27 | 125.03 | 10.98 | 2.25 |
| 2024 | 1.53 | 0.08 | 38.28 | 125.04 | 13.26 | 8.39 |
| 2025 | 2.1 | 0.11 | 30.85 | 129.16 | 9.23 | 6.54 |
| 2026 | 2.29 | 0.12 | 24.77 | 167.48 | 4.64 | 4.05 |
| IS | 1.91 | 0.1 | 43.93 | 124.55 | 13.26 | 9.72 |
| semiOS | 2.1 | 0.11 | 27.86 | 148.32 | 9.23 | 5.31 |
| Total | 2.1 | 0.11 | 38.61 | 132.48 | 13.26 | 8.26 |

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
  <Node type="add" in="B,T" out="N"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_DerivativeTicker_5m.basis_bps" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="b"/>
  <Node type="rolling_mean" in="b" window="6" out="bm"/>
  <Node type="rolling_delta" in="bm" window="24" out="db"/>
  <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="dbu"/>
  <Node type="csznormalize" in="dbu" out="Cd"/>
  <Node type="flip" in="Cd" out="CdN"/>
  <Node type="fillna" in="CdN" value="0" out="D"/>
  <Node type="add" in="D,D" out="D2"/>
    <Node type="add" in="D2,D" out="D3"/>
    <Node type="add" in="N,D2|N,D3" out="ND"/>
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
  <Node type="add" in="ND,F" out="s"/>
  <Node type="rolling_decay" in="s" window="48|72|96" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1698 · bitmeta · af-pure-newsbd-6 select2 · set 2
- Title: 1h bar - basis change 1 d reversal x2 or x3 + OKX funding diff flipped x1 + body and title tone, no whale, decay 2-4 d
- Sentence: News drift plus a basis jump reversal plus coins whose OKX funding runs above Binance funding lagging after; no top-trader leg.
- Params: `{"ND.in": "N,D2", "sd.window": "96"}`
- Pool corr: 0.5746370861736817  ·  mine: 0.8587515659455658

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 44.05 | 106.55 | 15.58 | 11.3 | 43.0 | 61.0 |
| semiOS | 2.29 | 0.12 | 27.74 | 129.24 | 9.56 | 6.27 | 109.0 | 146.0 |
| Total | 2.1 | 0.11 | 38.65 | 114.12 | 15.58 | 9.63 | 65.0 | 89.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.87 | 0.15 | 83.78 | 107.08 | 15.13 | 21.44 |
| 2022 | 2.67 | 0.14 | 38.7 | 106.99 | 7.36 | 9.91 |
| 2023 | 0.57 | 0.03 | 6.31 | 105.82 | 13.93 | 1.63 |
| 2024 | 1.91 | 0.1 | 47.76 | 106.32 | 12.71 | 12.31 |
| 2025 | 2.29 | 0.12 | 35.07 | 109.46 | 9.56 | 8.78 |
| 2026 | 1.91 | 0.1 | 20.28 | 149.05 | 4.56 | 3.73 |
| IS | 1.91 | 0.1 | 44.05 | 106.55 | 15.58 | 11.3 |
| semiOS | 2.29 | 0.12 | 27.74 | 129.24 | 9.56 | 6.27 |
| Total | 2.1 | 0.11 | 38.65 | 114.12 | 15.58 | 9.63 |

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
  <Node type="add" in="B,T" out="N"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_DerivativeTicker_5m.basis_bps" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="b"/>
  <Node type="rolling_mean" in="b" window="6" out="bm"/>
  <Node type="rolling_delta" in="bm" window="24" out="db"/>
  <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="dbu"/>
  <Node type="csznormalize" in="dbu" out="Cd"/>
  <Node type="flip" in="Cd" out="CdN"/>
  <Node type="fillna" in="CdN" value="0" out="D"/>
  <Node type="add" in="D,D" out="D2"/>
    <Node type="add" in="D2,D" out="D3"/>
    <Node type="add" in="N,D2|N,D3" out="ND"/>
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
  <Node type="add" in="ND,F" out="s"/>
  <Node type="rolling_decay" in="s" window="48|72|96" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1699 · bitmeta · af-pure-newsbd-6 select2 · set 3
- Title: 1h bar - basis change 1 d reversal x2 or x3 + OKX funding diff flipped x1 + body and title tone, no whale, decay 2-4 d
- Sentence: News drift plus a basis jump reversal plus coins whose OKX funding runs above Binance funding lagging after; no top-trader leg.
- Params: `{"ND.in": "N,D3", "sd.window": "48"}`
- Pool corr: 0.422313119330943  ·  mine: 0.9054318207702673
- IR estimated from pnl curve: 0.1340

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 44.42 | 179.69 | 16.77 | 6.84 | 49.0 | 57.0 |
| semiOS | 1.53 | 0.08 | 17.55 | 200.98 | 9.22 | 2.41 | 120.0 | 137.0 |
| Total | 1.91 | 0.1 | 35.45 | 186.8 | 16.77 | 5.36 | 72.0 | 84.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.87 | 0.15 | 87.56 | 173.02 | 11.14 | 13.86 |
| 2022 | 4.39 | 0.23 | 54.75 | 184.14 | 3.72 | 8.15 |
| 2023 | 1.91 | 0.1 | 17.8 | 180.71 | 5.37 | 2.7 |
| 2024 | 0.76 | 0.04 | 17.55 | 180.93 | 16.77 | 2.66 |
| 2025 | 1.53 | 0.08 | 18.22 | 186.42 | 9.22 | 2.68 |
| 2026 | 1.34 | 0.07 | 16.84 | 215.56 | 7.13 | 2.14 |
| IS | 2.1 | 0.11 | 44.42 | 179.69 | 16.77 | 6.84 |
| semiOS | 1.53 | 0.08 | 17.55 | 200.98 | 9.22 | 2.41 |
| Total | 1.91 | 0.1 | 35.45 | 186.8 | 16.77 | 5.36 |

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
  <Node type="add" in="B,T" out="N"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_DerivativeTicker_5m.basis_bps" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="b"/>
  <Node type="rolling_mean" in="b" window="6" out="bm"/>
  <Node type="rolling_delta" in="bm" window="24" out="db"/>
  <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="dbu"/>
  <Node type="csznormalize" in="dbu" out="Cd"/>
  <Node type="flip" in="Cd" out="CdN"/>
  <Node type="fillna" in="CdN" value="0" out="D"/>
  <Node type="add" in="D,D" out="D2"/>
    <Node type="add" in="D2,D" out="D3"/>
    <Node type="add" in="N,D2|N,D3" out="ND"/>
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
  <Node type="add" in="ND,F" out="s"/>
  <Node type="rolling_decay" in="s" window="48|72|96" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1700 · bitmeta · af-pure-newsbd-6 select2 · set 4
- Title: 1h bar - basis change 1 d reversal x2 or x3 + OKX funding diff flipped x1 + body and title tone, no whale, decay 2-4 d
- Sentence: News drift plus a basis jump reversal plus coins whose OKX funding runs above Binance funding lagging after; no top-trader leg.
- Params: `{"ND.in": "N,D3", "sd.window": "72"}`
- Pool corr: 0.48149284920888913  ·  mine: 0.8980358892079133

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 46.4 | 146.32 | 14.57 | 8.78 | 47.0 | 58.0 |
| semiOS | 1.72 | 0.09 | 21.92 | 168.4 | 9.54 | 3.63 | 116.0 | 140.0 |
| Total | 2.1 | 0.11 | 38.25 | 153.69 | 14.57 | 7.06 | 70.0 | 85.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.06 | 0.16 | 85.96 | 140.53 | 10.51 | 16.76 |
| 2022 | 3.63 | 0.19 | 49.04 | 149.73 | 5.44 | 8.97 |
| 2023 | 1.34 | 0.07 | 13.46 | 146.86 | 8.23 | 2.51 |
| 2024 | 1.53 | 0.08 | 37.29 | 148.21 | 14.57 | 6.89 |
| 2025 | 1.91 | 0.1 | 24.02 | 152.43 | 9.54 | 4.32 |
| 2026 | 1.72 | 0.09 | 19.72 | 184.39 | 5.61 | 2.93 |
| IS | 2.29 | 0.12 | 46.4 | 146.32 | 14.57 | 8.78 |
| semiOS | 1.72 | 0.09 | 21.92 | 168.4 | 9.54 | 3.63 |
| Total | 2.1 | 0.11 | 38.25 | 153.69 | 14.57 | 7.06 |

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
  <Node type="add" in="B,T" out="N"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_DerivativeTicker_5m.basis_bps" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="b"/>
  <Node type="rolling_mean" in="b" window="6" out="bm"/>
  <Node type="rolling_delta" in="bm" window="24" out="db"/>
  <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="dbu"/>
  <Node type="csznormalize" in="dbu" out="Cd"/>
  <Node type="flip" in="Cd" out="CdN"/>
  <Node type="fillna" in="CdN" value="0" out="D"/>
  <Node type="add" in="D,D" out="D2"/>
    <Node type="add" in="D2,D" out="D3"/>
    <Node type="add" in="N,D2|N,D3" out="ND"/>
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
  <Node type="add" in="ND,F" out="s"/>
  <Node type="rolling_decay" in="s" window="48|72|96" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1701 · bitmeta · af-pure-newsbd-6 select2 · set 5
- Title: 1h bar - basis change 1 d reversal x2 or x3 + OKX funding diff flipped x1 + body and title tone, no whale, decay 2-4 d
- Sentence: News drift plus a basis jump reversal plus coins whose OKX funding runs above Binance funding lagging after; no top-trader leg.
- Params: `{"ND.in": "N,D3", "sd.window": "96"}`
- Pool corr: 0.5254703745207852  ·  mine: 0.8788052306224239
- IR estimated from pnl curve: 0.1300

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 44.39 | 126.98 | 14.4 | 9.6 | 46.0 | 59.0 |
| semiOS | 1.91 | 0.1 | 22.54 | 149.26 | 9.8 | 4.34 | 114.0 | 142.0 |
| Total | 1.91 | 0.1 | 37.13 | 134.41 | 14.4 | 7.85 | 68.0 | 87.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.06 | 0.16 | 87.72 | 125.46 | 12.13 | 19.16 |
| 2022 | 3.25 | 0.17 | 45.34 | 129.08 | 6.18 | 9.62 |
| 2023 | 0.96 | 0.05 | 9.31 | 126.64 | 11.59 | 2.01 |
| 2024 | 1.53 | 0.08 | 35.43 | 126.75 | 14.4 | 7.66 |
| 2025 | 2.1 | 0.11 | 28.85 | 131.96 | 9.8 | 5.99 |
| 2026 | 1.34 | 0.07 | 16.12 | 166.58 | 5.34 | 2.65 |
| IS | 2.1 | 0.11 | 44.39 | 126.98 | 14.4 | 9.6 |
| semiOS | 1.91 | 0.1 | 22.54 | 149.26 | 9.8 | 4.34 |
| Total | 1.91 | 0.1 | 37.13 | 134.41 | 14.4 | 7.85 |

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
  <Node type="add" in="B,T" out="N"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_DerivativeTicker_5m.basis_bps" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="b"/>
  <Node type="rolling_mean" in="b" window="6" out="bm"/>
  <Node type="rolling_delta" in="bm" window="24" out="db"/>
  <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="dbu"/>
  <Node type="csznormalize" in="dbu" out="Cd"/>
  <Node type="flip" in="Cd" out="CdN"/>
  <Node type="fillna" in="CdN" value="0" out="D"/>
  <Node type="add" in="D,D" out="D2"/>
    <Node type="add" in="D2,D" out="D3"/>
    <Node type="add" in="N,D2|N,D3" out="ND"/>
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
  <Node type="add" in="ND,F" out="s"/>
  <Node type="rolling_decay" in="s" window="48|72|96" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1720 · bitmeta · af-pure-newsbd-6 select4 · set 1
- Title: robust_probe of idea 281 set 6
- Sentence: A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- Params: `{"tm.window": "48", "sd.window": "72"}`
- Pool corr: 0.39613943256710843  ·  mine: 0.9223049253451167

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 48.78 | 174.79 | 10.97 | 7.78 | 50.0 | 55.0 |
| semiOS | 1.34 | 0.07 | 16.43 | 184.32 | 10.65 | 2.43 | 123.0 | 133.0 |
| Total | 2.29 | 0.12 | 37.99 | 177.97 | 10.97 | 6.0 | 75.0 | 81.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.06 | 0.16 | 91.96 | 163.37 | 8.12 | 15.42 |
| 2022 | 5.16 | 0.27 | 60.43 | 181.56 | 2.66 | 9.12 |
| 2023 | 1.91 | 0.1 | 17.28 | 175.17 | 5.26 | 2.7 |
| 2024 | 1.34 | 0.07 | 25.43 | 179.08 | 10.97 | 3.89 |
| 2025 | 1.15 | 0.06 | 13.53 | 179.13 | 10.65 | 2.07 |
| 2026 | 1.53 | 0.08 | 19.3 | 189.53 | 6.5 | 2.79 |
| IS | 2.48 | 0.13 | 48.78 | 174.79 | 10.97 | 7.78 |
| semiOS | 1.34 | 0.07 | 16.43 | 184.32 | 10.65 | 2.43 |
| Total | 2.29 | 0.12 | 37.99 | 177.97 | 10.97 | 6.0 |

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
  <Node type="rolling_mean" in="nt0" window="48|72|108" out="tm"/>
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
  <Node type="rolling_decay" in="s" window="48|72|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1721 · bitmeta · af-pure-newsbd-6 select4 · set 2
- Title: robust_probe of idea 281 set 6
- Sentence: A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- Params: `{"tm.window": "48", "sd.window": "108"}`
- Pool corr: 0.38054694559692986  ·  mine: 0.9202214753456347

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 49.23 | 150.32 | 12.01 | 9.08 | 49.0 | 56.0 |
| semiOS | 1.53 | 0.08 | 17.06 | 159.5 | 9.08 | 2.96 | 121.0 | 134.0 |
| Total | 2.29 | 0.12 | 38.51 | 153.38 | 12.01 | 7.04 | 73.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 101.6 | 144.03 | 8.62 | 19.33 |
| 2022 | 4.78 | 0.25 | 56.01 | 155.21 | 3.34 | 9.89 |
| 2023 | 1.34 | 0.07 | 11.62 | 149.15 | 7.28 | 2.13 |
| 2024 | 1.34 | 0.07 | 27.82 | 152.88 | 12.01 | 4.99 |
| 2025 | 1.72 | 0.09 | 19.81 | 153.06 | 9.08 | 3.55 |
| 2026 | 1.15 | 0.06 | 14.23 | 165.95 | 5.32 | 2.35 |
| IS | 2.48 | 0.13 | 49.23 | 150.32 | 12.01 | 9.08 |
| semiOS | 1.53 | 0.08 | 17.06 | 159.5 | 9.08 | 2.96 |
| Total | 2.29 | 0.12 | 38.51 | 153.38 | 12.01 | 7.04 |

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
  <Node type="rolling_mean" in="nt0" window="48|72|108" out="tm"/>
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
  <Node type="rolling_decay" in="s" window="48|72|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1723 · bitmeta · af-pure-newsbd-6 select4 · set 4
- Title: robust_probe of idea 281 set 6
- Sentence: A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- Params: `{"tm.window": "72", "sd.window": "72"}`
- Pool corr: 0.38969087540780445  ·  mine: 0.9392494535806832

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 49.47 | 172.26 | 11.86 | 8.02 | 50.0 | 55.0 |
| semiOS | 1.34 | 0.07 | 15.74 | 182.61 | 10.84 | 2.34 | 123.0 | 134.0 |
| Total | 2.1 | 0.11 | 38.22 | 175.72 | 11.86 | 6.13 | 74.0 | 81.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.25 | 0.17 | 99.32 | 162.35 | 7.96 | 16.76 |
| 2022 | 4.97 | 0.26 | 58.57 | 176.28 | 2.34 | 9.1 |
| 2023 | 1.91 | 0.1 | 16.11 | 171.41 | 5.32 | 2.57 |
| 2024 | 1.15 | 0.06 | 23.9 | 179.03 | 11.86 | 3.66 |
| 2025 | 1.15 | 0.06 | 12.42 | 176.32 | 10.84 | 1.93 |
| 2026 | 1.53 | 0.08 | 19.03 | 188.93 | 6.43 | 2.76 |
| IS | 2.48 | 0.13 | 49.47 | 172.26 | 11.86 | 8.02 |
| semiOS | 1.34 | 0.07 | 15.74 | 182.61 | 10.84 | 2.34 |
| Total | 2.1 | 0.11 | 38.22 | 175.72 | 11.86 | 6.13 |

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
  <Node type="rolling_mean" in="nt0" window="48|72|108" out="tm"/>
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
  <Node type="rolling_decay" in="s" window="48|72|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1724 · bitmeta · af-pure-newsbd-6 select4 · set 5
- Title: robust_probe of idea 281 set 6
- Sentence: A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- Params: `{"tm.window": "72", "sd.window": "108"}`
- Pool corr: 0.39198200726713306  ·  mine: 0.9356848494099798

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 47.05 | 146.45 | 17.89 | 8.91 | 49.0 | 56.0 |
| semiOS | 1.53 | 0.08 | 16.18 | 157.66 | 9.09 | 2.84 | 121.0 | 135.0 |
| Total | 2.1 | 0.11 | 36.77 | 150.19 | 17.89 | 6.89 | 73.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.25 | 0.17 | 99.78 | 140.99 | 8.18 | 19.39 |
| 2022 | 4.59 | 0.24 | 53.67 | 149.29 | 3.44 | 9.85 |
| 2023 | 1.15 | 0.06 | 10.26 | 145.01 | 7.82 | 1.94 |
| 2024 | 1.15 | 0.06 | 24.65 | 150.51 | 17.89 | 4.49 |
| 2025 | 1.72 | 0.09 | 18.3 | 150.05 | 9.09 | 3.34 |
| 2026 | 1.15 | 0.06 | 13.98 | 165.28 | 5.32 | 2.32 |
| IS | 2.29 | 0.12 | 47.05 | 146.45 | 17.89 | 8.91 |
| semiOS | 1.53 | 0.08 | 16.18 | 157.66 | 9.09 | 2.84 |
| Total | 2.1 | 0.11 | 36.77 | 150.19 | 17.89 | 6.89 |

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
  <Node type="rolling_mean" in="nt0" window="48|72|108" out="tm"/>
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
  <Node type="rolling_decay" in="s" window="48|72|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1727 · bitmeta · af-pure-newsbd-6 select4 · set 8
- Title: robust_probe of idea 281 set 6
- Sentence: A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- Params: `{"tm.window": "108", "sd.window": "108"}`
- Pool corr: 0.4047761665911567  ·  mine: 0.9498549894685224

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 51.17 | 142.15 | 12.33 | 9.96 | 48.0 | 57.0 |
| semiOS | 1.34 | 0.07 | 15.28 | 155.92 | 9.38 | 2.7 | 119.0 | 135.0 |
| Total | 2.1 | 0.11 | 39.21 | 146.75 | 12.33 | 7.54 | 72.0 | 83.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.63 | 0.19 | 106.56 | 137.45 | 7.32 | 21.24 |
| 2022 | 4.39 | 0.23 | 52.49 | 145.03 | 3.2 | 9.92 |
| 2023 | 0.96 | 0.05 | 8.27 | 141.66 | 8.77 | 1.6 |
| 2024 | 1.72 | 0.09 | 37.49 | 144.49 | 12.33 | 7.11 |
| 2025 | 1.53 | 0.08 | 16.52 | 147.28 | 9.38 | 3.07 |
| 2026 | 1.15 | 0.06 | 13.95 | 164.57 | 5.32 | 2.32 |
| IS | 2.48 | 0.13 | 51.17 | 142.15 | 12.33 | 9.96 |
| semiOS | 1.34 | 0.07 | 15.28 | 155.92 | 9.38 | 2.7 |
| Total | 2.1 | 0.11 | 39.21 | 146.75 | 12.33 | 7.54 |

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
  <Node type="rolling_mean" in="nt0" window="48|72|108" out="tm"/>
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
  <Node type="rolling_decay" in="s" window="48|72|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1729 · bitmeta · af-pure-newsbd-6 select5 · set 1
- Title: robust_probe of idea 281 set 7
- Sentence: A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- Params: `{"tm.window": "48", "sd.window": "72"}`
- Pool corr: 0.36378866894851025  ·  mine: 0.9496476560913611

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 49.91 | 157.48 | 17.64 | 8.8 | 51.0 | 54.0 |
| semiOS | 1.72 | 0.09 | 20.42 | 159.42 | 8.18 | 3.48 | 124.0 | 131.0 |
| Total | 2.29 | 0.12 | 40.09 | 158.13 | 17.64 | 7.03 | 75.0 | 80.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.01 | 0.21 | 121.35 | 152.96 | 9.5 | 21.74 |
| 2022 | 4.59 | 0.24 | 51.2 | 159.54 | 2.84 | 8.79 |
| 2023 | 1.72 | 0.09 | 14.65 | 157.77 | 4.71 | 2.54 |
| 2024 | 0.57 | 0.03 | 12.51 | 159.68 | 17.64 | 2.15 |
| 2025 | 1.15 | 0.06 | 11.64 | 156.52 | 8.18 | 2.04 |
| 2026 | 2.67 | 0.14 | 29.19 | 162.33 | 4.73 | 4.93 |
| IS | 2.48 | 0.13 | 49.91 | 157.48 | 17.64 | 8.8 |
| semiOS | 1.72 | 0.09 | 20.42 | 159.42 | 8.18 | 3.48 |
| Total | 2.29 | 0.12 | 40.09 | 158.13 | 17.64 | 7.03 |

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
  <Node type="rolling_mean" in="nt0" window="48|72|108" out="tm"/>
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
  <Node type="add" in="ND,F2" out="s"/>
  <Node type="rolling_decay" in="s" window="48|72|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1730 · bitmeta · af-pure-newsbd-6 select5 · set 2
- Title: robust_probe of idea 281 set 7
- Sentence: A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- Params: `{"tm.window": "48", "sd.window": "108"}`
- Pool corr: 0.3378286459922974  ·  mine: 0.8966878083362455

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 47.78 | 132.66 | 19.4 | 9.92 | 50.0 | 55.0 |
| semiOS | 1.91 | 0.1 | 19.45 | 134.16 | 8.5 | 3.96 | 122.0 | 132.0 |
| Total | 2.1 | 0.11 | 38.36 | 133.16 | 19.4 | 7.94 | 74.0 | 80.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.82 | 0.2 | 117.8 | 131.12 | 9.31 | 24.61 |
| 2022 | 4.2 | 0.22 | 45.9 | 133.21 | 2.11 | 9.44 |
| 2023 | 1.15 | 0.06 | 9.33 | 131.98 | 7.46 | 1.94 |
| 2024 | 0.96 | 0.05 | 18.3 | 134.32 | 19.4 | 3.73 |
| 2025 | 1.72 | 0.09 | 17.52 | 130.78 | 7.57 | 3.67 |
| 2026 | 2.1 | 0.11 | 21.32 | 137.56 | 4.27 | 4.25 |
| IS | 2.29 | 0.12 | 47.78 | 132.66 | 19.4 | 9.92 |
| semiOS | 1.91 | 0.1 | 19.45 | 134.16 | 8.5 | 3.96 |
| Total | 2.1 | 0.11 | 38.36 | 133.16 | 19.4 | 7.94 |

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
  <Node type="rolling_mean" in="nt0" window="48|72|108" out="tm"/>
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
  <Node type="add" in="ND,F2" out="s"/>
  <Node type="rolling_decay" in="s" window="48|72|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1732 · bitmeta · af-pure-newsbd-6 select5 · set 4
- Title: robust_probe of idea 281 set 7
- Sentence: A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- Params: `{"tm.window": "72", "sd.window": "72"}`
- Pool corr: 0.3587132621614731  ·  mine: 0.9501404357293778

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 49.9 | 155.67 | 21.21 | 8.93 | 50.0 | 54.0 |
| semiOS | 1.53 | 0.08 | 19.88 | 158.25 | 8.34 | 3.41 | 123.0 | 132.0 |
| Total | 2.1 | 0.11 | 39.9 | 156.54 | 21.21 | 7.09 | 75.0 | 80.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.2 | 0.22 | 127.01 | 151.27 | 9.33 | 23.0 |
| 2022 | 4.59 | 0.24 | 50.02 | 156.0 | 2.62 | 8.78 |
| 2023 | 1.72 | 0.09 | 13.93 | 155.2 | 4.56 | 2.46 |
| 2024 | 0.38 | 0.02 | 8.72 | 160.23 | 21.21 | 1.49 |
| 2025 | 1.15 | 0.06 | 10.82 | 154.61 | 8.34 | 1.92 |
| 2026 | 2.67 | 0.14 | 28.93 | 161.91 | 4.69 | 4.9 |
| IS | 2.29 | 0.12 | 49.9 | 155.67 | 21.21 | 8.93 |
| semiOS | 1.53 | 0.08 | 19.88 | 158.25 | 8.34 | 3.41 |
| Total | 2.1 | 0.11 | 39.9 | 156.54 | 21.21 | 7.09 |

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
  <Node type="rolling_mean" in="nt0" window="48|72|108" out="tm"/>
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
  <Node type="add" in="ND,F2" out="s"/>
  <Node type="rolling_decay" in="s" window="48|72|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1733 · bitmeta · af-pure-newsbd-6 select5 · set 5
- Title: robust_probe of idea 281 set 7
- Sentence: A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- Params: `{"tm.window": "72", "sd.window": "108"}`
- Pool corr: 0.3445556974446733  ·  mine: 0.9133330496538876
- IR estimated from pnl curve: 0.1365

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 44.62 | 130.43 | 22.8 | 9.43 | 49.0 | 55.0 |
| semiOS | 1.72 | 0.09 | 18.74 | 132.98 | 8.91 | 3.85 | 122.0 | 132.0 |
| Total | 1.91 | 0.1 | 36.02 | 131.28 | 22.8 | 7.57 | 74.0 | 81.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.63 | 0.19 | 110.56 | 129.22 | 11.84 | 23.44 |
| 2022 | 4.01 | 0.21 | 44.68 | 129.47 | 2.4 | 9.45 |
| 2023 | 0.96 | 0.05 | 8.48 | 129.27 | 7.85 | 1.8 |
| 2024 | 0.76 | 0.04 | 15.0 | 133.75 | 22.8 | 3.07 |
| 2025 | 1.72 | 0.09 | 16.34 | 128.83 | 7.79 | 3.47 |
| 2026 | 2.1 | 0.11 | 21.09 | 137.13 | 4.27 | 4.21 |
| IS | 2.1 | 0.11 | 44.62 | 130.43 | 22.8 | 9.43 |
| semiOS | 1.72 | 0.09 | 18.74 | 132.98 | 8.91 | 3.85 |
| Total | 1.91 | 0.1 | 36.02 | 131.28 | 22.8 | 7.57 |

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
  <Node type="rolling_mean" in="nt0" window="48|72|108" out="tm"/>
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
  <Node type="add" in="ND,F2" out="s"/>
  <Node type="rolling_decay" in="s" window="48|72|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1736 · bitmeta · af-pure-newsbd-6 select5 · set 8
- Title: robust_probe of idea 281 set 7
- Sentence: A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- Params: `{"tm.window": "108", "sd.window": "108"}`
- Pool corr: 0.34919057883863924  ·  mine: 0.9285995496362961

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 51.27 | 128.76 | 12.38 | 10.84 | 49.0 | 56.0 |
| semiOS | 1.72 | 0.09 | 18.0 | 131.83 | 9.12 | 3.72 | 122.0 | 133.0 |
| Total | 2.29 | 0.12 | 40.2 | 129.79 | 12.38 | 8.47 | 73.0 | 81.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.82 | 0.2 | 113.99 | 130.6 | 7.95 | 23.91 |
| 2022 | 4.01 | 0.21 | 44.06 | 126.72 | 2.45 | 9.53 |
| 2023 | 0.76 | 0.04 | 7.03 | 127.01 | 8.6 | 1.52 |
| 2024 | 1.91 | 0.1 | 40.17 | 130.71 | 12.38 | 8.42 |
| 2025 | 1.53 | 0.08 | 14.95 | 127.02 | 8.07 | 3.22 |
| 2026 | 2.1 | 0.11 | 21.0 | 136.66 | 4.27 | 4.21 |
| IS | 2.48 | 0.13 | 51.27 | 128.76 | 12.38 | 10.84 |
| semiOS | 1.72 | 0.09 | 18.0 | 131.83 | 9.12 | 3.72 |
| Total | 2.29 | 0.12 | 40.2 | 129.79 | 12.38 | 8.47 |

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
  <Node type="rolling_mean" in="nt0" window="48|72|108" out="tm"/>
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
  <Node type="add" in="ND,F2" out="s"/>
  <Node type="rolling_decay" in="s" window="48|72|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1737 · bitmeta · af-pure-newsbd-6 select6 · set 0
- Title: robust probe of set 1716 - title tone 3 d + basis change x2 + OKX funding diff x2, decay 48-96
- Sentence: A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- Params: `{"sd.window": "48"}`
- Pool corr: 0.30915630493031027  ·  mine: 0.9755101877511109

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 52.17 | 168.46 | 21.33 | 8.57 | 50.0 | 55.0 |
| semiOS | 1.91 | 0.1 | 21.82 | 171.38 | 7.97 | 3.44 | 124.0 | 132.0 |
| Total | 2.1 | 0.11 | 42.05 | 169.44 | 21.33 | 6.86 | 75.0 | 81.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.39 | 0.23 | 136.36 | 165.77 | 10.57 | 22.54 |
| 2022 | 4.39 | 0.23 | 49.53 | 168.67 | 2.92 | 8.05 |
| 2023 | 1.91 | 0.1 | 15.99 | 169.49 | 4.27 | 2.58 |
| 2024 | 0.38 | 0.02 | 6.78 | 169.94 | 21.33 | 1.09 |
| 2025 | 1.15 | 0.06 | 11.01 | 166.62 | 6.32 | 1.81 |
| 2026 | 3.06 | 0.16 | 32.65 | 176.17 | 5.25 | 5.08 |
| IS | 2.29 | 0.12 | 52.17 | 168.46 | 21.33 | 8.57 |
| semiOS | 1.91 | 0.1 | 21.82 | 171.38 | 7.97 | 3.44 |
| Total | 2.1 | 0.11 | 42.05 | 169.44 | 21.33 | 6.86 |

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
  <Node type="add" in="ND,F2" out="s"/>
  <Node type="rolling_decay" in="s" window="48|60|72|84|96" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1738 · bitmeta · af-pure-newsbd-6 select6 · set 1
- Title: robust probe of set 1716 - title tone 3 d + basis change x2 + OKX funding diff x2, decay 48-96
- Sentence: A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- Params: `{"sd.window": "60"}`
- Pool corr: 0.30959474571041906  ·  mine: 0.9532050095890563

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 55.02 | 151.55 | 15.88 | 9.95 | 50.0 | 55.0 |
| semiOS | 2.1 | 0.11 | 24.02 | 152.96 | 7.31 | 4.25 | 123.0 | 132.0 |
| Total | 2.29 | 0.12 | 44.7 | 152.02 | 15.88 | 8.05 | 74.0 | 81.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.78 | 0.25 | 146.98 | 151.94 | 10.68 | 26.5 |
| 2022 | 4.2 | 0.22 | 45.9 | 149.8 | 2.77 | 8.39 |
| 2023 | 1.53 | 0.08 | 12.87 | 150.76 | 4.82 | 2.34 |
| 2024 | 0.76 | 0.04 | 14.43 | 153.71 | 15.88 | 2.57 |
| 2025 | 1.34 | 0.07 | 13.06 | 148.2 | 6.59 | 2.41 |
| 2026 | 3.44 | 0.18 | 34.98 | 157.74 | 4.15 | 6.08 |
| IS | 2.48 | 0.13 | 55.02 | 151.55 | 15.88 | 9.95 |
| semiOS | 2.1 | 0.11 | 24.02 | 152.96 | 7.31 | 4.25 |
| Total | 2.29 | 0.12 | 44.7 | 152.02 | 15.88 | 8.05 |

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
  <Node type="add" in="ND,F2" out="s"/>
  <Node type="rolling_decay" in="s" window="48|60|72|84|96" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1739 · bitmeta · af-pure-newsbd-6 select6 · set 2
- Title: robust probe of set 1716 - title tone 3 d + basis change x2 + OKX funding diff x2, decay 48-96
- Sentence: A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- Params: `{"sd.window": "72"}`
- Pool corr: 0.32327939433453384  ·  mine: 0.9185141926321398

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 52.19 | 137.33 | 11.49 | 10.44 | 50.0 | 55.0 |
| semiOS | 2.1 | 0.11 | 24.08 | 139.7 | 7.82 | 4.66 | 122.0 | 133.0 |
| Total | 2.29 | 0.12 | 42.85 | 138.13 | 11.49 | 8.52 | 74.0 | 81.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.39 | 0.23 | 133.96 | 136.76 | 10.66 | 26.84 |
| 2022 | 3.82 | 0.2 | 42.89 | 136.27 | 2.44 | 8.62 |
| 2023 | 1.34 | 0.07 | 10.92 | 137.37 | 6.12 | 2.18 |
| 2024 | 0.96 | 0.05 | 21.18 | 138.95 | 11.49 | 4.18 |
| 2025 | 1.53 | 0.08 | 14.63 | 134.95 | 7.39 | 2.97 |
| 2026 | 3.44 | 0.18 | 33.5 | 144.48 | 3.54 | 6.35 |
| IS | 2.48 | 0.13 | 52.19 | 137.33 | 11.49 | 10.44 |
| semiOS | 2.1 | 0.11 | 24.08 | 139.7 | 7.82 | 4.66 |
| Total | 2.29 | 0.12 | 42.85 | 138.13 | 11.49 | 8.52 |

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
  <Node type="add" in="ND,F2" out="s"/>
  <Node type="rolling_decay" in="s" window="48|60|72|84|96" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1740 · bitmeta · af-pure-newsbd-6 select6 · set 3
- Title: robust probe of set 1716 - title tone 3 d + basis change x2 + OKX funding diff x2, decay 48-96
- Sentence: A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- Params: `{"sd.window": "84"}`
- Pool corr: 0.33715968168424953  ·  mine: 0.8998595885755349

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 51.7 | 127.33 | 13.43 | 11.1 | 49.0 | 56.0 |
| semiOS | 2.1 | 0.11 | 23.3 | 129.62 | 7.87 | 4.88 | 121.0 | 133.0 |
| Total | 2.29 | 0.12 | 42.26 | 128.1 | 13.43 | 9.03 | 73.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.2 | 0.22 | 129.89 | 128.1 | 10.59 | 27.78 |
| 2022 | 3.63 | 0.19 | 41.23 | 126.0 | 2.46 | 8.96 |
| 2023 | 0.96 | 0.05 | 8.66 | 127.18 | 7.22 | 1.87 |
| 2024 | 1.34 | 0.07 | 27.22 | 128.08 | 13.43 | 5.82 |
| 2025 | 1.72 | 0.09 | 16.59 | 124.83 | 7.72 | 3.64 |
| 2026 | 3.06 | 0.16 | 29.95 | 134.42 | 3.21 | 6.1 |
| IS | 2.48 | 0.13 | 51.7 | 127.33 | 13.43 | 11.1 |
| semiOS | 2.1 | 0.11 | 23.3 | 129.62 | 7.87 | 4.88 |
| Total | 2.29 | 0.12 | 42.26 | 128.1 | 13.43 | 9.03 |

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
  <Node type="add" in="ND,F2" out="s"/>
  <Node type="rolling_decay" in="s" window="48|60|72|84|96" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1741 · bitmeta · af-pure-newsbd-6 select6 · set 4
- Title: robust probe of set 1716 - title tone 3 d + basis change x2 + OKX funding diff x2, decay 48-96
- Sentence: A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- Params: `{"sd.window": "96"}`
- Pool corr: 0.3504414038284786  ·  mine: 0.8899834646326628

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 50.14 | 119.43 | 13.62 | 11.41 | 49.0 | 56.0 |
| semiOS | 2.1 | 0.11 | 22.78 | 121.74 | 8.01 | 5.1 | 121.0 | 134.0 |
| Total | 2.29 | 0.12 | 41.05 | 120.21 | 13.62 | 9.31 | 73.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.01 | 0.21 | 125.57 | 121.65 | 10.24 | 28.28 |
| 2022 | 3.63 | 0.19 | 39.3 | 117.92 | 2.55 | 9.13 |
| 2023 | 0.76 | 0.04 | 6.77 | 119.1 | 8.18 | 1.56 |
| 2024 | 1.34 | 0.07 | 29.17 | 119.06 | 13.62 | 6.71 |
| 2025 | 1.91 | 0.1 | 18.53 | 116.89 | 7.75 | 4.34 |
| 2026 | 2.87 | 0.15 | 26.98 | 126.62 | 3.16 | 5.84 |
| IS | 2.29 | 0.12 | 50.14 | 119.43 | 13.62 | 11.41 |
| semiOS | 2.1 | 0.11 | 22.78 | 121.74 | 8.01 | 5.1 |
| Total | 2.29 | 0.12 | 41.05 | 120.21 | 13.62 | 9.31 |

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
  <Node type="add" in="ND,F2" out="s"/>
  <Node type="rolling_decay" in="s" window="48|60|72|84|96" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1742 · bitmeta · af-pure-newsbd-6 select7 · set 0
- Title: robust_probe of idea 281 set 4
- Sentence: A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- Params: `{"tm.window": "48", "sd.window": "48"}`
- Pool corr: 0.35842962184838845  ·  mine: 0.9852831047165486

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 51.72 | 188.54 | 24.81 | 7.64 | 50.0 | 55.0 |
| semiOS | 1.53 | 0.08 | 17.96 | 198.42 | 8.66 | 2.46 | 123.0 | 134.0 |
| Total | 2.1 | 0.11 | 40.45 | 191.84 | 24.81 | 5.92 | 75.0 | 81.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.82 | 0.2 | 111.75 | 180.01 | 10.31 | 17.01 |
| 2022 | 5.16 | 0.27 | 59.37 | 193.26 | 2.66 | 8.42 |
| 2023 | 2.1 | 0.11 | 18.01 | 189.12 | 4.52 | 2.61 |
| 2024 | 0.76 | 0.04 | 17.65 | 191.81 | 24.81 | 2.52 |
| 2025 | 1.34 | 0.07 | 14.07 | 191.69 | 8.66 | 2.01 |
| 2026 | 1.91 | 0.1 | 21.84 | 205.16 | 6.96 | 2.92 |
| IS | 2.48 | 0.13 | 51.72 | 188.54 | 24.81 | 7.64 |
| semiOS | 1.53 | 0.08 | 17.96 | 198.42 | 8.66 | 2.46 |
| Total | 2.1 | 0.11 | 40.45 | 191.84 | 24.81 | 5.92 |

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
  <Node type="rolling_mean" in="nt0" window="48|72|108" out="tm"/>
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
  <Node type="rolling_decay" in="s" window="48|72|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1743 · bitmeta · af-pure-newsbd-6 select7 · set 1
- Title: robust_probe of idea 281 set 4
- Sentence: A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- Params: `{"tm.window": "48", "sd.window": "72"}`
- Pool corr: 0.3584487111924675  ·  mine: 0.9339530391024635

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 49.96 | 157.16 | 10.01 | 8.82 | 49.0 | 56.0 |
| semiOS | 1.91 | 0.1 | 21.92 | 165.89 | 8.38 | 3.6 | 121.0 | 135.0 |
| Total | 2.29 | 0.12 | 40.62 | 160.08 | 10.01 | 7.08 | 73.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.25 | 0.17 | 95.39 | 150.06 | 10.01 | 17.42 |
| 2022 | 4.59 | 0.24 | 53.88 | 160.31 | 3.34 | 9.21 |
| 2023 | 1.72 | 0.09 | 14.61 | 156.33 | 5.12 | 2.56 |
| 2024 | 1.72 | 0.09 | 36.05 | 161.96 | 8.27 | 6.1 |
| 2025 | 1.72 | 0.09 | 19.49 | 158.64 | 8.38 | 3.37 |
| 2026 | 2.1 | 0.11 | 24.3 | 173.16 | 5.52 | 3.84 |
| IS | 2.48 | 0.13 | 49.96 | 157.16 | 10.01 | 8.82 |
| semiOS | 1.91 | 0.1 | 21.92 | 165.89 | 8.38 | 3.6 |
| Total | 2.29 | 0.12 | 40.62 | 160.08 | 10.01 | 7.08 |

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
  <Node type="rolling_mean" in="nt0" window="48|72|108" out="tm"/>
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
  <Node type="rolling_decay" in="s" window="48|72|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1744 · bitmeta · af-pure-newsbd-6 select7 · set 2
- Title: robust_probe of idea 281 set 4
- Sentence: A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- Params: `{"tm.window": "48", "sd.window": "108"}`
- Pool corr: 0.4002707719966599  ·  mine: 0.9198138143182005

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 48.78 | 131.48 | 12.77 | 10.25 | 48.0 | 57.0 |
| semiOS | 2.1 | 0.11 | 21.75 | 140.2 | 8.47 | 4.31 | 119.0 | 136.0 |
| Total | 2.29 | 0.12 | 39.79 | 134.38 | 12.77 | 8.27 | 71.0 | 83.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.25 | 0.17 | 97.02 | 127.02 | 10.1 | 20.93 |
| 2022 | 4.01 | 0.21 | 49.28 | 133.8 | 4.57 | 10.09 |
| 2023 | 0.96 | 0.05 | 8.71 | 130.0 | 9.16 | 1.84 |
| 2024 | 1.91 | 0.1 | 40.33 | 135.09 | 12.77 | 8.18 |
| 2025 | 2.29 | 0.12 | 25.69 | 131.95 | 7.69 | 5.33 |
| 2026 | 1.72 | 0.09 | 17.72 | 148.45 | 4.74 | 3.27 |
| IS | 2.29 | 0.12 | 48.78 | 131.48 | 12.77 | 10.25 |
| semiOS | 2.1 | 0.11 | 21.75 | 140.2 | 8.47 | 4.31 |
| Total | 2.29 | 0.12 | 39.79 | 134.38 | 12.77 | 8.27 |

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
  <Node type="rolling_mean" in="nt0" window="48|72|108" out="tm"/>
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
  <Node type="rolling_decay" in="s" window="48|72|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1745 · bitmeta · af-pure-newsbd-6 select7 · set 3
- Title: robust_probe of idea 281 set 4
- Sentence: A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- Params: `{"tm.window": "72", "sd.window": "48"}`
- Pool corr: 0.3524859888375886  ·  mine: 0.9783463393968719

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 49.76 | 184.4 | 22.23 | 7.51 | 50.0 | 56.0 |
| semiOS | 1.53 | 0.08 | 17.52 | 196.36 | 8.78 | 2.42 | 123.0 | 134.0 |
| Total | 2.1 | 0.11 | 39.01 | 188.4 | 22.23 | 5.81 | 74.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 103.88 | 176.71 | 9.9 | 16.11 |
| 2022 | 4.97 | 0.26 | 57.31 | 187.3 | 2.7 | 8.38 |
| 2023 | 2.1 | 0.11 | 18.42 | 184.6 | 4.53 | 2.73 |
| 2024 | 0.76 | 0.04 | 19.38 | 189.03 | 22.23 | 2.81 |
| 2025 | 1.34 | 0.07 | 13.4 | 188.28 | 8.78 | 1.95 |
| 2026 | 1.91 | 0.1 | 21.64 | 204.47 | 6.88 | 2.9 |
| IS | 2.29 | 0.12 | 49.76 | 184.4 | 22.23 | 7.51 |
| semiOS | 1.53 | 0.08 | 17.52 | 196.36 | 8.78 | 2.42 |
| Total | 2.1 | 0.11 | 39.01 | 188.4 | 22.23 | 5.81 |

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
  <Node type="rolling_mean" in="nt0" window="48|72|108" out="tm"/>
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
  <Node type="rolling_decay" in="s" window="48|72|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1746 · bitmeta · af-pure-newsbd-6 select7 · set 4
- Title: robust_probe of idea 281 set 4
- Sentence: A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- Params: `{"tm.window": "72", "sd.window": "72"}`
- Pool corr: 0.3724043908267889  ·  mine: 0.9528862422537613

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 51.57 | 152.09 | 11.84 | 9.4 | 49.0 | 57.0 |
| semiOS | 1.72 | 0.09 | 21.06 | 163.82 | 8.57 | 3.5 | 121.0 | 135.0 |
| Total | 2.29 | 0.12 | 41.41 | 156.01 | 11.84 | 7.44 | 73.0 | 83.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 103.97 | 146.48 | 9.76 | 19.45 |
| 2022 | 4.39 | 0.23 | 51.9 | 154.03 | 3.52 | 9.23 |
| 2023 | 1.53 | 0.08 | 13.1 | 151.64 | 5.59 | 2.37 |
| 2024 | 1.72 | 0.09 | 37.42 | 156.24 | 11.84 | 6.56 |
| 2025 | 1.53 | 0.08 | 18.1 | 155.2 | 8.37 | 3.2 |
| 2026 | 2.1 | 0.11 | 23.96 | 172.45 | 5.44 | 3.81 |
| IS | 2.48 | 0.13 | 51.57 | 152.09 | 11.84 | 9.4 |
| semiOS | 1.72 | 0.09 | 21.06 | 163.82 | 8.57 | 3.5 |
| Total | 2.29 | 0.12 | 41.41 | 156.01 | 11.84 | 7.44 |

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
  <Node type="rolling_mean" in="nt0" window="48|72|108" out="tm"/>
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
  <Node type="rolling_decay" in="s" window="48|72|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1747 · bitmeta · af-pure-newsbd-6 select7 · set 5
- Title: robust_probe of idea 281 set 4
- Sentence: A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- Params: `{"tm.window": "72", "sd.window": "108"}`
- Pool corr: 0.42320695649953394  ·  mine: 0.9346489711486683

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 49.98 | 126.24 | 12.0 | 10.86 | 47.0 | 58.0 |
| semiOS | 1.91 | 0.1 | 20.68 | 138.14 | 9.03 | 4.16 | 118.0 | 137.0 |
| Total | 2.29 | 0.12 | 40.24 | 130.21 | 12.0 | 8.63 | 71.0 | 84.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 100.74 | 125.16 | 9.52 | 22.05 |
| 2022 | 3.82 | 0.2 | 46.82 | 127.35 | 4.7 | 10.07 |
| 2023 | 0.76 | 0.04 | 7.12 | 125.26 | 9.77 | 1.56 |
| 2024 | 2.1 | 0.11 | 45.49 | 127.19 | 12.0 | 9.8 |
| 2025 | 2.1 | 0.11 | 23.86 | 128.56 | 7.6 | 5.08 |
| 2026 | 1.72 | 0.09 | 17.42 | 147.72 | 4.74 | 3.23 |
| IS | 2.29 | 0.12 | 49.98 | 126.24 | 12.0 | 10.86 |
| semiOS | 1.91 | 0.1 | 20.68 | 138.14 | 9.03 | 4.16 |
| Total | 2.29 | 0.12 | 40.24 | 130.21 | 12.0 | 8.63 |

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
  <Node type="rolling_mean" in="nt0" window="48|72|108" out="tm"/>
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
  <Node type="rolling_decay" in="s" window="48|72|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1748 · bitmeta · af-pure-newsbd-6 select7 · set 6
- Title: robust_probe of idea 281 set 4
- Sentence: A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- Params: `{"tm.window": "108", "sd.window": "48"}`
- Pool corr: 0.3425882364618043  ·  mine: 0.9666803232466493

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 54.76 | 181.08 | 13.58 | 8.38 | 49.0 | 56.0 |
| semiOS | 1.34 | 0.07 | 16.44 | 194.77 | 9.24 | 2.28 | 122.0 | 134.0 |
| Total | 2.29 | 0.12 | 41.97 | 185.65 | 13.58 | 6.35 | 74.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.82 | 0.2 | 115.4 | 174.92 | 10.46 | 18.07 |
| 2022 | 5.16 | 0.27 | 59.02 | 183.95 | 2.6 | 8.79 |
| 2023 | 1.72 | 0.09 | 14.53 | 181.98 | 5.14 | 2.19 |
| 2024 | 1.34 | 0.07 | 29.98 | 183.5 | 13.58 | 4.48 |
| 2025 | 1.15 | 0.06 | 11.41 | 185.74 | 8.95 | 1.68 |
| 2026 | 1.91 | 0.1 | 21.46 | 203.82 | 6.72 | 2.88 |
| IS | 2.48 | 0.13 | 54.76 | 181.08 | 13.58 | 8.38 |
| semiOS | 1.34 | 0.07 | 16.44 | 194.77 | 9.24 | 2.28 |
| Total | 2.29 | 0.12 | 41.97 | 185.65 | 13.58 | 6.35 |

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
  <Node type="rolling_mean" in="nt0" window="48|72|108" out="tm"/>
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
  <Node type="rolling_decay" in="s" window="48|72|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1749 · bitmeta · af-pure-newsbd-6 select7 · set 7
- Title: robust_probe of idea 281 set 4
- Sentence: A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- Params: `{"tm.window": "108", "sd.window": "72"}`
- Pool corr: 0.38880382803365693  ·  mine: 0.9713955708072779

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.67 | 0.14 | 55.92 | 147.12 | 12.93 | 10.53 | 48.0 | 57.0 |
| semiOS | 1.53 | 0.08 | 19.78 | 161.94 | 9.3 | 3.32 | 120.0 | 136.0 |
| Total | 2.48 | 0.13 | 43.88 | 152.07 | 12.93 | 8.13 | 72.0 | 83.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.82 | 0.2 | 113.62 | 142.25 | 7.5 | 21.88 |
| 2022 | 4.39 | 0.23 | 53.15 | 149.71 | 3.4 | 9.73 |
| 2023 | 1.15 | 0.06 | 10.03 | 148.17 | 6.73 | 1.85 |
| 2024 | 2.1 | 0.11 | 46.99 | 148.38 | 12.93 | 8.68 |
| 2025 | 1.34 | 0.07 | 15.64 | 152.2 | 8.64 | 2.82 |
| 2026 | 2.1 | 0.11 | 23.86 | 171.7 | 5.24 | 3.81 |
| IS | 2.67 | 0.14 | 55.92 | 147.12 | 12.93 | 10.53 |
| semiOS | 1.53 | 0.08 | 19.78 | 161.94 | 9.3 | 3.32 |
| Total | 2.48 | 0.13 | 43.88 | 152.07 | 12.93 | 8.13 |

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
  <Node type="rolling_mean" in="nt0" window="48|72|108" out="tm"/>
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
  <Node type="rolling_decay" in="s" window="48|72|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1750 · bitmeta · af-pure-newsbd-6 select7 · set 8
- Title: robust_probe of idea 281 set 4
- Sentence: A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- Params: `{"tm.window": "108", "sd.window": "108"}`
- Pool corr: 0.4550476888487329  ·  mine: 0.9486901601815226

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 52.27 | 121.8 | 12.62 | 11.77 | 47.0 | 58.0 |
| semiOS | 1.72 | 0.09 | 19.54 | 136.16 | 9.29 | 3.99 | 117.0 | 138.0 |
| Total | 2.29 | 0.12 | 41.38 | 126.59 | 12.62 | 9.18 | 70.0 | 84.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.82 | 0.2 | 109.33 | 121.02 | 8.63 | 24.75 |
| 2022 | 3.63 | 0.19 | 45.38 | 122.45 | 4.49 | 10.15 |
| 2023 | 0.57 | 0.03 | 4.78 | 121.34 | 10.9 | 1.08 |
| 2024 | 2.1 | 0.11 | 49.81 | 122.42 | 12.31 | 11.15 |
| 2025 | 1.91 | 0.1 | 21.64 | 125.38 | 7.93 | 4.73 |
| 2026 | 1.72 | 0.09 | 17.33 | 146.95 | 4.74 | 3.23 |
| IS | 2.48 | 0.13 | 52.27 | 121.8 | 12.62 | 11.77 |
| semiOS | 1.72 | 0.09 | 19.54 | 136.16 | 9.29 | 3.99 |
| Total | 2.29 | 0.12 | 41.38 | 126.59 | 12.62 | 9.18 |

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
  <Node type="rolling_mean" in="nt0" window="48|72|108" out="tm"/>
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
  <Node type="rolling_decay" in="s" window="48|72|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1751 · bitmeta · af-pure-newsbd-6 select8 · set 0
- Title: robust_probe of idea 281 set 5
- Sentence: A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- Params: `{"tm.window": "48", "sd.window": "48"}`
- Pool corr: 0.31285056743530165  ·  mine: 0.9947532217492714

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.67 | 0.14 | 57.31 | 170.96 | 21.15 | 9.28 | 51.0 | 54.0 |
| semiOS | 1.91 | 0.1 | 22.08 | 172.7 | 7.8 | 3.46 | 124.0 | 132.0 |
| Total | 2.48 | 0.13 | 45.56 | 171.55 | 21.15 | 7.34 | 75.0 | 80.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.78 | 0.25 | 142.01 | 167.33 | 10.4 | 23.25 |
| 2022 | 4.59 | 0.24 | 50.87 | 172.48 | 3.14 | 8.08 |
| 2023 | 1.91 | 0.1 | 15.51 | 172.44 | 4.68 | 2.46 |
| 2024 | 0.96 | 0.05 | 20.79 | 171.62 | 21.15 | 3.32 |
| 2025 | 1.34 | 0.07 | 11.34 | 168.81 | 6.25 | 1.84 |
| 2026 | 3.06 | 0.16 | 32.84 | 176.62 | 5.29 | 5.09 |
| IS | 2.67 | 0.14 | 57.31 | 170.96 | 21.15 | 9.28 |
| semiOS | 1.91 | 0.1 | 22.08 | 172.7 | 7.8 | 3.46 |
| Total | 2.48 | 0.13 | 45.56 | 171.55 | 21.15 | 7.34 |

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
  <Node type="rolling_mean" in="nt0" window="48|72|108" out="tm"/>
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
  <Node type="add" in="ND,F2" out="s"/>
  <Node type="rolling_decay" in="s" window="48|72|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1752 · bitmeta · af-pure-newsbd-6 select8 · set 1
- Title: robust_probe of idea 281 set 5
- Sentence: A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- Params: `{"tm.window": "48", "sd.window": "72"}`
- Pool corr: 0.3087227134264915  ·  mine: 0.9608582547849677

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 52.31 | 140.3 | 20.85 | 10.28 | 50.0 | 55.0 |
| semiOS | 2.1 | 0.11 | 24.68 | 141.0 | 7.5 | 4.76 | 123.0 | 132.0 |
| Total | 2.29 | 0.12 | 43.12 | 140.54 | 20.85 | 8.44 | 74.0 | 81.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.59 | 0.24 | 139.97 | 138.99 | 10.92 | 27.59 |
| 2022 | 4.01 | 0.21 | 43.93 | 140.18 | 2.68 | 8.59 |
| 2023 | 1.34 | 0.07 | 11.73 | 140.37 | 5.62 | 2.29 |
| 2024 | 0.57 | 0.03 | 13.78 | 141.67 | 20.85 | 2.66 |
| 2025 | 1.72 | 0.09 | 15.56 | 137.08 | 7.18 | 3.11 |
| 2026 | 3.44 | 0.18 | 33.78 | 144.93 | 3.58 | 6.39 |
| IS | 2.29 | 0.12 | 52.31 | 140.3 | 20.85 | 10.28 |
| semiOS | 2.1 | 0.11 | 24.68 | 141.0 | 7.5 | 4.76 |
| Total | 2.29 | 0.12 | 43.12 | 140.54 | 20.85 | 8.44 |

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
  <Node type="rolling_mean" in="nt0" window="48|72|108" out="tm"/>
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
  <Node type="add" in="ND,F2" out="s"/>
  <Node type="rolling_decay" in="s" window="48|72|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1753 · bitmeta · af-pure-newsbd-6 select8 · set 2
- Title: robust_probe of idea 281 set 5
- Sentence: A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- Params: `{"tm.window": "48", "sd.window": "108"}`
- Pool corr: 0.34240577609447514  ·  mine: 0.8814971420283598

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 49.03 | 115.98 | 17.34 | 11.49 | 49.0 | 56.0 |
| semiOS | 2.29 | 0.12 | 22.81 | 116.64 | 8.14 | 5.35 | 121.0 | 133.0 |
| Total | 2.1 | 0.11 | 40.33 | 116.2 | 17.34 | 9.46 | 73.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.2 | 0.22 | 126.39 | 117.66 | 10.29 | 29.43 |
| 2022 | 3.44 | 0.18 | 38.84 | 115.23 | 2.6 | 9.23 |
| 2023 | 0.76 | 0.04 | 6.53 | 115.47 | 8.71 | 1.55 |
| 2024 | 1.15 | 0.06 | 24.65 | 115.59 | 17.34 | 5.84 |
| 2025 | 2.1 | 0.11 | 21.15 | 112.48 | 7.51 | 5.15 |
| 2026 | 2.67 | 0.14 | 24.39 | 120.8 | 3.58 | 5.53 |
| IS | 2.29 | 0.12 | 49.03 | 115.98 | 17.34 | 11.49 |
| semiOS | 2.29 | 0.12 | 22.81 | 116.64 | 8.14 | 5.35 |
| Total | 2.1 | 0.11 | 40.33 | 116.2 | 17.34 | 9.46 |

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
  <Node type="rolling_mean" in="nt0" window="48|72|108" out="tm"/>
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
  <Node type="add" in="ND,F2" out="s"/>
  <Node type="rolling_decay" in="s" window="48|72|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1754 · bitmeta · af-pure-newsbd-6 select8 · set 3
- Title: robust_probe of idea 281 set 5
- Sentence: A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- Params: `{"tm.window": "72", "sd.window": "48"}`
- Pool corr: 0.30915630493031027  ·  mine: 1.0

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 52.17 | 168.46 | 21.33 | 8.57 | 50.0 | 55.0 |
| semiOS | 1.91 | 0.1 | 21.82 | 171.38 | 7.97 | 3.44 | 124.0 | 132.0 |
| Total | 2.1 | 0.11 | 42.05 | 169.44 | 21.33 | 6.86 | 75.0 | 81.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.39 | 0.23 | 136.36 | 165.77 | 10.57 | 22.54 |
| 2022 | 4.39 | 0.23 | 49.53 | 168.67 | 2.92 | 8.05 |
| 2023 | 1.91 | 0.1 | 15.99 | 169.49 | 4.27 | 2.58 |
| 2024 | 0.38 | 0.02 | 6.78 | 169.94 | 21.33 | 1.09 |
| 2025 | 1.15 | 0.06 | 11.01 | 166.62 | 6.32 | 1.81 |
| 2026 | 3.06 | 0.16 | 32.65 | 176.17 | 5.25 | 5.08 |
| IS | 2.29 | 0.12 | 52.17 | 168.46 | 21.33 | 8.57 |
| semiOS | 1.91 | 0.1 | 21.82 | 171.38 | 7.97 | 3.44 |
| Total | 2.1 | 0.11 | 42.05 | 169.44 | 21.33 | 6.86 |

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
  <Node type="rolling_mean" in="nt0" window="48|72|108" out="tm"/>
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
  <Node type="add" in="ND,F2" out="s"/>
  <Node type="rolling_decay" in="s" window="48|72|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1755 · bitmeta · af-pure-newsbd-6 select8 · set 4
- Title: robust_probe of idea 281 set 5
- Sentence: A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- Params: `{"tm.window": "72", "sd.window": "72"}`
- Pool corr: 0.32327939433453384  ·  mine: 0.959874119264478

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 52.19 | 137.33 | 11.49 | 10.44 | 50.0 | 55.0 |
| semiOS | 2.1 | 0.11 | 24.08 | 139.7 | 7.82 | 4.66 | 122.0 | 133.0 |
| Total | 2.29 | 0.12 | 42.85 | 138.13 | 11.49 | 8.52 | 74.0 | 81.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.39 | 0.23 | 133.96 | 136.76 | 10.66 | 26.84 |
| 2022 | 3.82 | 0.2 | 42.89 | 136.27 | 2.44 | 8.62 |
| 2023 | 1.34 | 0.07 | 10.92 | 137.37 | 6.12 | 2.18 |
| 2024 | 0.96 | 0.05 | 21.18 | 138.95 | 11.49 | 4.18 |
| 2025 | 1.53 | 0.08 | 14.63 | 134.95 | 7.39 | 2.97 |
| 2026 | 3.44 | 0.18 | 33.5 | 144.48 | 3.54 | 6.35 |
| IS | 2.48 | 0.13 | 52.19 | 137.33 | 11.49 | 10.44 |
| semiOS | 2.1 | 0.11 | 24.08 | 139.7 | 7.82 | 4.66 |
| Total | 2.29 | 0.12 | 42.85 | 138.13 | 11.49 | 8.52 |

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
  <Node type="rolling_mean" in="nt0" window="48|72|108" out="tm"/>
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
  <Node type="add" in="ND,F2" out="s"/>
  <Node type="rolling_decay" in="s" window="48|72|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1756 · bitmeta · af-pure-newsbd-6 select8 · set 5
- Title: robust_probe of idea 281 set 5
- Sentence: A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- Params: `{"tm.window": "72", "sd.window": "108"}`
- Pool corr: 0.3654315954820929  ·  mine: 0.8795553228737691

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 49.91 | 112.93 | 13.33 | 12.01 | 48.0 | 56.0 |
| semiOS | 2.1 | 0.11 | 22.02 | 115.4 | 8.62 | 5.22 | 120.0 | 134.0 |
| Total | 2.1 | 0.11 | 40.65 | 113.76 | 13.33 | 9.75 | 72.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.01 | 0.21 | 123.62 | 115.02 | 9.83 | 29.45 |
| 2022 | 3.44 | 0.18 | 37.7 | 111.4 | 2.8 | 9.27 |
| 2023 | 0.57 | 0.03 | 5.64 | 112.56 | 9.16 | 1.37 |
| 2024 | 1.53 | 0.08 | 32.99 | 112.73 | 13.33 | 8.02 |
| 2025 | 2.1 | 0.11 | 19.83 | 110.45 | 7.77 | 4.92 |
| 2026 | 2.48 | 0.13 | 24.13 | 120.37 | 3.58 | 5.49 |
| IS | 2.29 | 0.12 | 49.91 | 112.93 | 13.33 | 12.01 |
| semiOS | 2.1 | 0.11 | 22.02 | 115.4 | 8.62 | 5.22 |
| Total | 2.1 | 0.11 | 40.65 | 113.76 | 13.33 | 9.75 |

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
  <Node type="rolling_mean" in="nt0" window="48|72|108" out="tm"/>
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
  <Node type="add" in="ND,F2" out="s"/>
  <Node type="rolling_decay" in="s" window="48|72|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1757 · bitmeta · af-pure-newsbd-6 select8 · set 6
- Title: robust_probe of idea 281 set 5
- Sentence: A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- Params: `{"tm.window": "108", "sd.window": "48"}`
- Pool corr: 0.300560120918643  ·  mine: 0.9950626092264876

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.67 | 0.14 | 59.37 | 166.39 | 13.04 | 9.82 | 50.0 | 55.0 |
| semiOS | 1.72 | 0.09 | 21.02 | 170.34 | 8.49 | 3.32 | 123.0 | 132.0 |
| Total | 2.48 | 0.13 | 46.58 | 167.72 | 13.04 | 7.65 | 74.0 | 81.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.97 | 0.26 | 153.62 | 165.17 | 9.54 | 25.48 |
| 2022 | 4.59 | 0.24 | 50.99 | 166.68 | 3.1 | 8.38 |
| 2023 | 1.53 | 0.08 | 13.09 | 167.81 | 4.45 | 2.14 |
| 2024 | 0.96 | 0.05 | 19.75 | 165.96 | 13.04 | 3.26 |
| 2025 | 1.15 | 0.06 | 9.53 | 164.99 | 6.63 | 1.58 |
| 2026 | 3.06 | 0.16 | 32.51 | 175.72 | 5.13 | 5.07 |
| IS | 2.67 | 0.14 | 59.37 | 166.39 | 13.04 | 9.82 |
| semiOS | 1.72 | 0.09 | 21.02 | 170.34 | 8.49 | 3.32 |
| Total | 2.48 | 0.13 | 46.58 | 167.72 | 13.04 | 7.65 |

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
  <Node type="rolling_mean" in="nt0" window="48|72|108" out="tm"/>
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
  <Node type="add" in="ND,F2" out="s"/>
  <Node type="rolling_decay" in="s" window="48|72|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1758 · bitmeta · af-pure-newsbd-6 select8 · set 7
- Title: robust_probe of idea 281 set 5
- Sentence: A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- Params: `{"tm.window": "108", "sd.window": "72"}`
- Pool corr: 0.33228690480561257  ·  mine: 0.9525532386670968

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.67 | 0.14 | 58.5 | 134.38 | 12.84 | 11.91 | 49.0 | 56.0 |
| semiOS | 1.91 | 0.1 | 23.1 | 138.54 | 8.34 | 4.5 | 122.0 | 133.0 |
| Total | 2.48 | 0.13 | 46.71 | 135.77 | 12.84 | 9.44 | 73.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.78 | 0.25 | 145.99 | 134.97 | 8.95 | 29.63 |
| 2022 | 4.01 | 0.21 | 44.05 | 133.66 | 2.68 | 9.03 |
| 2023 | 0.96 | 0.05 | 8.62 | 135.17 | 6.75 | 1.75 |
| 2024 | 1.53 | 0.08 | 35.46 | 133.73 | 12.84 | 7.26 |
| 2025 | 1.34 | 0.07 | 12.81 | 133.07 | 7.93 | 2.64 |
| 2026 | 3.44 | 0.18 | 33.35 | 144.01 | 3.42 | 6.34 |
| IS | 2.67 | 0.14 | 58.5 | 134.38 | 12.84 | 11.91 |
| semiOS | 1.91 | 0.1 | 23.1 | 138.54 | 8.34 | 4.5 |
| Total | 2.48 | 0.13 | 46.71 | 135.77 | 12.84 | 9.44 |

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
  <Node type="rolling_mean" in="nt0" window="48|72|108" out="tm"/>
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
  <Node type="add" in="ND,F2" out="s"/>
  <Node type="rolling_decay" in="s" window="48|72|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1759 · bitmeta · af-pure-newsbd-6 select8 · set 8
- Title: robust_probe of idea 281 set 5
- Sentence: A basis jump reversal and OKX funding above Binance lead, with one news-tone leg as the recent-years stabiliser.
- Params: `{"tm.window": "108", "sd.window": "108"}`
- Pool corr: 0.38631752253723955  ·  mine: 0.8956491747857812

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 51.96 | 110.78 | 12.01 | 12.61 | 48.0 | 57.0 |
| semiOS | 2.1 | 0.11 | 21.14 | 114.2 | 8.9 | 5.05 | 119.0 | 135.0 |
| Total | 2.29 | 0.12 | 41.72 | 111.92 | 12.01 | 10.1 | 72.0 | 83.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.01 | 0.21 | 123.12 | 115.98 | 8.93 | 29.08 |
| 2022 | 3.25 | 0.17 | 36.88 | 108.45 | 2.8 | 9.32 |
| 2023 | 0.38 | 0.02 | 4.0 | 110.09 | 10.09 | 1.0 |
| 2024 | 1.91 | 0.1 | 44.09 | 108.63 | 12.01 | 11.12 |
| 2025 | 1.91 | 0.1 | 18.2 | 108.5 | 8.12 | 4.6 |
| 2026 | 2.48 | 0.13 | 24.0 | 119.9 | 3.58 | 5.48 |
| IS | 2.48 | 0.13 | 51.96 | 110.78 | 12.01 | 12.61 |
| semiOS | 2.1 | 0.11 | 21.14 | 114.2 | 8.9 | 5.05 |
| Total | 2.29 | 0.12 | 41.72 | 111.92 | 12.01 | 10.1 |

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
  <Node type="rolling_mean" in="nt0" window="48|72|108" out="tm"/>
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
  <Node type="add" in="ND,F2" out="s"/>
  <Node type="rolling_decay" in="s" window="48|72|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1812 · bitmeta · af-pure-newsbd-8 select4 · set 4
- Title: 1h bar - basis change x2 + title tone 3 d + supply growth short x1|x2, or + OKX funding diff x1, decay 4-5 d
- Sentence: A basis jump reversal, title news tone and shorting coins whose circulating supply grows fast, with an optional funding-differential leg.
- Params: `{"s.in": "NDF,U", "sd.window": "96"}`
- Pool corr: 0.31485353596621074  ·  mine: 0.9371902796145528

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 46.2 | 106.31 | 16.02 | 11.82 | 54.0 | 50.0 |
| semiOS | 1.91 | 0.1 | 25.64 | 119.6 | 7.47 | 5.92 | 130.0 | 124.0 |
| Total | 2.1 | 0.11 | 39.22 | 110.74 | 16.02 | 9.82 | 79.0 | 75.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.06 | 0.16 | 94.61 | 107.45 | 11.43 | 24.12 |
| 2022 | 3.06 | 0.16 | 43.18 | 105.42 | 9.38 | 11.22 |
| 2023 | -0.0 | -0.0 | -0.88 | 104.51 | 9.7 | -0.23 |
| 2024 | 2.1 | 0.11 | 47.11 | 107.86 | 16.02 | 11.97 |
| 2025 | 2.1 | 0.11 | 29.16 | 114.05 | 7.47 | 7.0 |
| 2026 | 1.72 | 0.09 | 22.17 | 125.17 | 4.06 | 4.85 |
| IS | 2.1 | 0.11 | 46.2 | 106.31 | 16.02 | 11.82 |
| semiOS | 1.91 | 0.1 | 25.64 | 119.6 | 7.47 | 5.92 |
| Total | 2.1 | 0.11 | 39.22 | 110.74 | 16.02 | 9.82 |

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
  <Node type="add" in="ND,U|ND,U2|NDF,U" out="s"/>
  <Node type="rolling_decay" in="s" window="96|120" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1813 · bitmeta · af-pure-newsbd-8 select4 · set 5
- Title: 1h bar - basis change x2 + title tone 3 d + supply growth short x1|x2, or + OKX funding diff x1, decay 4-5 d
- Sentence: A basis jump reversal, title news tone and shorting coins whose circulating supply grows fast, with an optional funding-differential leg.
- Params: `{"s.in": "NDF,U", "sd.window": "120"}`
- Pool corr: 0.3361167973386463  ·  mine: 0.9151184865474151
- IR estimated from pnl curve: 0.1372

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 45.59 | 92.96 | 16.36 | 13.34 | 55.0 | 50.0 |
| semiOS | 2.1 | 0.11 | 26.71 | 106.2 | 7.25 | 6.99 | 131.0 | 123.0 |
| Total | 1.91 | 0.1 | 39.17 | 97.37 | 16.36 | 11.19 | 80.0 | 74.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.87 | 0.15 | 92.15 | 93.2 | 13.57 | 27.09 |
| 2022 | 2.67 | 0.14 | 39.37 | 92.03 | 9.51 | 11.72 |
| 2023 | -0.38 | -0.02 | -4.1 | 91.28 | 13.05 | -1.23 |
| 2024 | 2.29 | 0.12 | 54.13 | 95.32 | 16.36 | 15.56 |
| 2025 | 2.29 | 0.12 | 33.06 | 100.67 | 7.25 | 9.0 |
| 2026 | 1.53 | 0.08 | 20.41 | 111.74 | 4.36 | 5.0 |
| IS | 1.91 | 0.1 | 45.59 | 92.96 | 16.36 | 13.34 |
| semiOS | 2.1 | 0.11 | 26.71 | 106.2 | 7.25 | 6.99 |
| Total | 1.91 | 0.1 | 39.17 | 97.37 | 16.36 | 11.19 |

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
  <Node type="add" in="ND,U|ND,U2|NDF,U" out="s"/>
  <Node type="rolling_decay" in="s" window="96|120" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1814 · bitmeta · af-pure-newsfd-6 select3 · set 0
- Title: 4h bar - title tone 3 d (one news leg) + OKX funding diff flipped + Crypto.com spot gap z 7 d x1|x2
- Sentence: Title news tone, OKX funding above Binance and a Crypto.com spot price above the Binance perp each predict a lagging catch-up; the gap leg leads.
- Params: `{"s.in": "NF,C", "sd.window": "6"}`
- Pool corr: 0.28718000636745655  ·  mine: 0.487793430707022

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 41.43 | 168.82 | 9.75 | 7.12 | 46.0 | 59.0 |
| semiOS | 3.44 | 0.18 | 37.81 | 196.52 | 5.58 | 5.2 | 117.0 | 149.0 |
| Total | 2.48 | 0.13 | 40.26 | 178.07 | 9.75 | 6.49 | 70.0 | 89.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 84.54 | 146.62 | 9.75 | 15.8 |
| 2022 | 1.72 | 0.09 | 22.52 | 157.72 | 7.18 | 3.91 |
| 2023 | 1.72 | 0.09 | 15.78 | 191.12 | 9.06 | 2.26 |
| 2024 | 2.48 | 0.13 | 43.25 | 179.86 | 7.1 | 6.59 |
| 2025 | 3.06 | 0.16 | 28.32 | 182.16 | 4.69 | 4.26 |
| 2026 | 4.59 | 0.24 | 47.12 | 210.96 | 4.11 | 6.12 |
| IS | 2.29 | 0.12 | 41.43 | 168.82 | 9.75 | 7.12 |
| semiOS | 3.44 | 0.18 | 37.81 | 196.52 | 5.58 | 5.2 |
| Total | 2.48 | 0.13 | 40.26 | 178.07 | 9.75 | 6.49 |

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
  <Node type="add" in="T,T" out="N"/>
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
  <Node type="load_data_resample" in="cryptocom_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gc"/>
  <Node type="rolling_zscore" in="gc" window="42" out="zc"/>
  <Node type="universe" in="zc" universeId="MinCap20MVol2M_NF10" out="zcu"/>
  <Node type="csznormalize" in="zcu" out="Cc"/>
  <Node type="fillna" in="Cc" value="0" out="C"/>
  <Node type="add" in="T,F" out="NF"/>
    <Node type="add" in="C,C" out="C2"/>
  <Node type="add" in="NF,C|NF,C2" out="s"/>
  <Node type="rolling_decay" in="s" window="6|12" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1815 · bitmeta · af-pure-newsfd-6 select3 · set 1
- Title: 4h bar - title tone 3 d (one news leg) + OKX funding diff flipped + Crypto.com spot gap z 7 d x1|x2
- Sentence: Title news tone, OKX funding above Binance and a Crypto.com spot price above the Binance perp each predict a lagging catch-up; the gap leg leads.
- Params: `{"s.in": "NF,C", "sd.window": "12"}`
- Pool corr: 0.35068805144598586  ·  mine: 0.5158449836043031

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 39.93 | 113.87 | 12.42 | 9.99 | 45.0 | 60.0 |
| semiOS | 3.63 | 0.19 | 36.95 | 132.02 | 5.29 | 7.64 | 117.0 | 146.0 |
| Total | 2.29 | 0.12 | 39.0 | 119.93 | 12.42 | 9.22 | 69.0 | 89.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.06 | 0.16 | 74.97 | 101.79 | 9.61 | 20.18 |
| 2022 | 1.53 | 0.08 | 19.2 | 108.28 | 7.2 | 4.86 |
| 2023 | 1.15 | 0.06 | 9.96 | 126.24 | 12.42 | 2.16 |
| 2024 | 2.48 | 0.13 | 56.08 | 119.19 | 8.26 | 12.89 |
| 2025 | 3.06 | 0.16 | 31.67 | 120.91 | 5.29 | 7.18 |
| 2026 | 4.59 | 0.24 | 42.1 | 143.18 | 2.72 | 8.06 |
| IS | 2.1 | 0.11 | 39.93 | 113.87 | 12.42 | 9.99 |
| semiOS | 3.63 | 0.19 | 36.95 | 132.02 | 5.29 | 7.64 |
| Total | 2.29 | 0.12 | 39.0 | 119.93 | 12.42 | 9.22 |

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
  <Node type="add" in="T,T" out="N"/>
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
  <Node type="load_data_resample" in="cryptocom_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gc"/>
  <Node type="rolling_zscore" in="gc" window="42" out="zc"/>
  <Node type="universe" in="zc" universeId="MinCap20MVol2M_NF10" out="zcu"/>
  <Node type="csznormalize" in="zcu" out="Cc"/>
  <Node type="fillna" in="Cc" value="0" out="C"/>
  <Node type="add" in="T,F" out="NF"/>
    <Node type="add" in="C,C" out="C2"/>
  <Node type="add" in="NF,C|NF,C2" out="s"/>
  <Node type="rolling_decay" in="s" window="6|12" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1816 · bitmeta · af-pure-newsfd-6 select3 · set 2
- Title: 4h bar - title tone 3 d (one news leg) + OKX funding diff flipped + Crypto.com spot gap z 7 d x1|x2
- Sentence: Title news tone, OKX funding above Binance and a Crypto.com spot price above the Binance perp each predict a lagging catch-up; the gap leg leads.
- Params: `{"s.in": "NF,C2", "sd.window": "6"}`
- Pool corr: 0.26844962874156214  ·  mine: 0.4415973835266507

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 39.67 | 184.04 | 10.4 | 6.58 | 47.0 | 59.0 |
| semiOS | 3.25 | 0.17 | 33.68 | 230.87 | 4.65 | 3.95 | 119.0 | 149.0 |
| Total | 2.29 | 0.12 | 37.69 | 199.69 | 10.4 | 5.7 | 71.0 | 89.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 84.54 | 146.62 | 9.75 | 15.8 |
| 2022 | 1.72 | 0.09 | 22.66 | 163.27 | 7.18 | 3.8 |
| 2023 | 1.91 | 0.1 | 17.09 | 219.91 | 9.88 | 2.13 |
| 2024 | 1.91 | 0.1 | 34.68 | 206.49 | 10.4 | 4.6 |
| 2025 | 2.67 | 0.14 | 22.99 | 220.37 | 4.28 | 2.86 |
| 2026 | 4.59 | 0.24 | 44.16 | 241.47 | 3.53 | 5.01 |
| IS | 2.1 | 0.11 | 39.67 | 184.04 | 10.4 | 6.58 |
| semiOS | 3.25 | 0.17 | 33.68 | 230.87 | 4.65 | 3.95 |
| Total | 2.29 | 0.12 | 37.69 | 199.69 | 10.4 | 5.7 |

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
  <Node type="add" in="T,T" out="N"/>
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
  <Node type="load_data_resample" in="cryptocom_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gc"/>
  <Node type="rolling_zscore" in="gc" window="42" out="zc"/>
  <Node type="universe" in="zc" universeId="MinCap20MVol2M_NF10" out="zcu"/>
  <Node type="csznormalize" in="zcu" out="Cc"/>
  <Node type="fillna" in="Cc" value="0" out="C"/>
  <Node type="add" in="T,F" out="NF"/>
    <Node type="add" in="C,C" out="C2"/>
  <Node type="add" in="NF,C|NF,C2" out="s"/>
  <Node type="rolling_decay" in="s" window="6|12" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1817 · bitmeta · af-pure-newsfd-6 select3 · set 3
- Title: 4h bar - title tone 3 d (one news leg) + OKX funding diff flipped + Crypto.com spot gap z 7 d x1|x2
- Sentence: Title news tone, OKX funding above Binance and a Crypto.com spot price above the Binance perp each predict a lagging catch-up; the gap leg leads.
- Params: `{"s.in": "NF,C2", "sd.window": "12"}`
- Pool corr: 0.3292106642404601  ·  mine: 0.4790046441770811

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 40.77 | 122.91 | 13.49 | 9.68 | 46.0 | 59.0 |
| semiOS | 3.25 | 0.17 | 30.37 | 153.17 | 5.35 | 5.4 | 118.0 | 144.0 |
| Total | 2.29 | 0.12 | 37.32 | 133.02 | 13.49 | 8.25 | 70.0 | 87.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.06 | 0.16 | 74.97 | 101.79 | 9.61 | 20.18 |
| 2022 | 1.34 | 0.07 | 18.06 | 111.69 | 7.2 | 4.43 |
| 2023 | 1.34 | 0.07 | 11.14 | 143.3 | 13.49 | 2.13 |
| 2024 | 2.67 | 0.14 | 59.17 | 134.94 | 8.55 | 12.01 |
| 2025 | 2.67 | 0.14 | 24.82 | 144.53 | 5.35 | 4.7 |
| 2026 | 4.39 | 0.23 | 35.74 | 161.87 | 2.72 | 6.05 |
| IS | 2.1 | 0.11 | 40.77 | 122.91 | 13.49 | 9.68 |
| semiOS | 3.25 | 0.17 | 30.37 | 153.17 | 5.35 | 5.4 |
| Total | 2.29 | 0.12 | 37.32 | 133.02 | 13.49 | 8.25 |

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
  <Node type="add" in="T,T" out="N"/>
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
  <Node type="load_data_resample" in="cryptocom_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gc"/>
  <Node type="rolling_zscore" in="gc" window="42" out="zc"/>
  <Node type="universe" in="zc" universeId="MinCap20MVol2M_NF10" out="zcu"/>
  <Node type="csznormalize" in="zcu" out="Cc"/>
  <Node type="fillna" in="Cc" value="0" out="C"/>
  <Node type="add" in="T,F" out="NF"/>
    <Node type="add" in="C,C" out="C2"/>
  <Node type="add" in="NF,C|NF,C2" out="s"/>
  <Node type="rolling_decay" in="s" window="6|12" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1845 · bitmeta · af-pure-newssu-2 select2 · set 6
- Title: 1h bar - title tone 3 d + supply growth short + one spot premium z 1 week (Coinbase USD, or OKX or KuCoin gap) x2, with or without OKX funding diff, no basis
- Sentence: Coins whose spot price sits above the Binance perp catch up, helped by good title news, while fast supply dilution lags; an optional funding-differential leg.
- Params: `{"go.in": "okx_spot_usdt_binance_usdm_usdt.delta_mean_5m", "P2.in": "Po,Po", "s.in": "TUF,P2", "sd.window": "48"}`
- Pool corr: 0.2961591025584179  ·  mine: 0.8030768145810379

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 47.52 | 128.38 | 12.43 | 10.15 | 58.0 | 47.0 |
| semiOS | 2.29 | 0.12 | 26.33 | 132.44 | 7.37 | 5.48 | 141.0 | 119.0 |
| Total | 2.48 | 0.13 | 40.33 | 129.74 | 12.43 | 8.56 | 85.0 | 71.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.25 | 0.17 | 66.32 | 130.71 | 8.08 | 13.9 |
| 2022 | 4.2 | 0.22 | 56.04 | 131.27 | 7.77 | 11.7 |
| 2023 | 0.57 | 0.03 | 8.23 | 128.28 | 12.43 | 1.76 |
| 2024 | 2.48 | 0.13 | 58.65 | 123.3 | 9.0 | 13.03 |
| 2025 | 2.29 | 0.12 | 28.21 | 124.78 | 7.37 | 6.19 |
| 2026 | 2.29 | 0.12 | 24.52 | 140.11 | 3.48 | 4.79 |
| IS | 2.48 | 0.13 | 47.52 | 128.38 | 12.43 | 10.15 |
| semiOS | 2.29 | 0.12 | 26.33 | 132.44 | 7.37 | 5.48 |
| Total | 2.48 | 0.13 | 40.33 | 129.74 | 12.43 | 8.56 |

```xml
<Nodes>
  <Node type="load_data_resample" in="news_coin_net_title_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nt"/>
  <Node type="fillna" in="nt" value="0" out="nt0"/>
  <Node type="rolling_mean" in="nt0" window="72" out="tm"/>
  <Node type="universe" in="tm" universeId="MinCap20MVol2M_NF10" out="tu"/>
  <Node type="csznormalize" in="tu" out="Ct"/>
  <Node type="fillna" in="Ct" value="0" out="T"/>
  <Node type="load_data_resample" in="MarketCap.circulating_supply" intervalTime="86400000" window="1" resample_type="resample_last_valid" delay="1" out="cs"/>
  <Node type="rolling_delta" in="cs" window="720" out="dcs"/>
  <Node type="div" in="dcs,cs" out="g"/>
  <Node type="universe" in="g" universeId="MinCap20MVol2M_NF10" out="gu"/>
  <Node type="csznormalize" in="gu" out="Cgs"/>
  <Node type="flip" in="Cgs" out="CgsN"/>
  <Node type="fillna" in="CgsN" value="0" out="Us"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="load_data_resample" in="coinbase_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="div" in="cu,px" out="pr"/>
  <Node type="rolling_mean" in="pr" window="6" out="prm"/>
  <Node type="rolling_zscore" in="prm" window="168" out="zp"/>
  <Node type="universe" in="zp" universeId="MinCap20MVol2M_NF10" out="zpu"/>
  <Node type="csznormalize" in="zpu" out="Cp"/>
  <Node type="fillna" in="Cp" value="0" out="Pc"/>
  <Node type="load_data_resample" in="okx_spot_usdt_binance_usdm_usdt.delta_mean_5m|kucoin_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="go"/>
  <Node type="rolling_zscore" in="go" window="168" out="zo"/>
  <Node type="universe" in="zo" universeId="MinCap20MVol2M_NF10" out="zou"/>
  <Node type="csznormalize" in="zou" out="Co"/>
  <Node type="fillna" in="Co" value="0" out="Po"/>
  <Node type="add" in="Pc,Pc|Po,Po" out="P2"/>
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
  <Node type="add" in="T,Us" out="TU"/>
  <Node type="add" in="TU,F" out="TUF"/>
  <Node type="add" in="TU,P2|TUF,P2" out="s"/>
  <Node type="rolling_decay" in="s" window="48|96" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1853 · bitmeta · af-pure-newssu-2 select2 · set 14
- Title: 1h bar - title tone 3 d + supply growth short + one spot premium z 1 week (Coinbase USD, or OKX or KuCoin gap) x2, with or without OKX funding diff, no basis
- Sentence: Coins whose spot price sits above the Binance perp catch up, helped by good title news, while fast supply dilution lags; an optional funding-differential leg.
- Params: `{"go.in": "kucoin_spot_usdt_binance_usdm_usdt.delta_mean_5m", "P2.in": "Po,Po", "s.in": "TUF,P2", "sd.window": "48"}`
- Pool corr: 0.3069446636627236  ·  mine: 0.8189271832489181

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 44.98 | 119.14 | 14.3 | 10.83 | 56.0 | 48.0 |
| semiOS | 2.67 | 0.14 | 31.78 | 144.65 | 5.2 | 6.04 | 137.0 | 122.0 |
| Total | 2.48 | 0.13 | 40.44 | 127.65 | 14.3 | 9.2 | 83.0 | 73.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.29 | 0.12 | 54.29 | 87.48 | 14.3 | 17.0 |
| 2022 | 2.48 | 0.13 | 35.05 | 106.51 | 11.37 | 9.02 |
| 2023 | 1.15 | 0.06 | 14.11 | 137.95 | 8.43 | 2.8 |
| 2024 | 3.25 | 0.17 | 75.51 | 144.66 | 8.83 | 14.3 |
| 2025 | 2.87 | 0.15 | 35.85 | 141.35 | 5.2 | 6.95 |
| 2026 | 2.29 | 0.12 | 27.83 | 147.97 | 3.77 | 5.15 |
| IS | 2.29 | 0.12 | 44.98 | 119.14 | 14.3 | 10.83 |
| semiOS | 2.67 | 0.14 | 31.78 | 144.65 | 5.2 | 6.04 |
| Total | 2.48 | 0.13 | 40.44 | 127.65 | 14.3 | 9.2 |

```xml
<Nodes>
  <Node type="load_data_resample" in="news_coin_net_title_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nt"/>
  <Node type="fillna" in="nt" value="0" out="nt0"/>
  <Node type="rolling_mean" in="nt0" window="72" out="tm"/>
  <Node type="universe" in="tm" universeId="MinCap20MVol2M_NF10" out="tu"/>
  <Node type="csznormalize" in="tu" out="Ct"/>
  <Node type="fillna" in="Ct" value="0" out="T"/>
  <Node type="load_data_resample" in="MarketCap.circulating_supply" intervalTime="86400000" window="1" resample_type="resample_last_valid" delay="1" out="cs"/>
  <Node type="rolling_delta" in="cs" window="720" out="dcs"/>
  <Node type="div" in="dcs,cs" out="g"/>
  <Node type="universe" in="g" universeId="MinCap20MVol2M_NF10" out="gu"/>
  <Node type="csznormalize" in="gu" out="Cgs"/>
  <Node type="flip" in="Cgs" out="CgsN"/>
  <Node type="fillna" in="CgsN" value="0" out="Us"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="load_data_resample" in="coinbase_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="div" in="cu,px" out="pr"/>
  <Node type="rolling_mean" in="pr" window="6" out="prm"/>
  <Node type="rolling_zscore" in="prm" window="168" out="zp"/>
  <Node type="universe" in="zp" universeId="MinCap20MVol2M_NF10" out="zpu"/>
  <Node type="csznormalize" in="zpu" out="Cp"/>
  <Node type="fillna" in="Cp" value="0" out="Pc"/>
  <Node type="load_data_resample" in="okx_spot_usdt_binance_usdm_usdt.delta_mean_5m|kucoin_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="go"/>
  <Node type="rolling_zscore" in="go" window="168" out="zo"/>
  <Node type="universe" in="zo" universeId="MinCap20MVol2M_NF10" out="zou"/>
  <Node type="csznormalize" in="zou" out="Co"/>
  <Node type="fillna" in="Co" value="0" out="Po"/>
  <Node type="add" in="Pc,Pc|Po,Po" out="P2"/>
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
  <Node type="add" in="T,Us" out="TU"/>
  <Node type="add" in="TU,F" out="TUF"/>
  <Node type="add" in="TU,P2|TUF,P2" out="s"/>
  <Node type="rolling_decay" in="s" window="48|96" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1865 · bitmeta · af-pure-newshl-2 select2 · set 2
- Title: 1h bar - basis change 1 d reversal x2 + body tone 7 d + Hyperliquid-vs-Binance perp gap flipped x1|x2, no venue spot gap, no liquidation
- Sentence: A basis jump reversal and body news tone, with the Hyperliquid perp gap carrying 2025 and 2026; no spot venue and no liquidation leg.
- Params: `{"s.in": "ND,Hg2", "sd.window": "72"}`
- Pool corr: 0.3984353880707351  ·  mine: 0.868350586844514
- IR estimated from pnl curve: 0.1219

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 38.86 | 156.66 | 13.86 | 6.85 | 49.0 | 57.0 |
| semiOS | 1.91 | 0.1 | 18.63 | 146.29 | 9.45 | 3.51 | 121.0 | 135.0 |
| Total | 1.91 | 0.1 | 32.12 | 153.2 | 13.86 | 5.74 | 73.0 | 83.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.91 | 0.1 | 59.83 | 149.69 | 13.86 | 10.95 |
| 2022 | 3.44 | 0.18 | 45.16 | 161.56 | 4.64 | 7.66 |
| 2023 | 1.53 | 0.08 | 16.03 | 158.93 | 6.63 | 2.76 |
| 2024 | 1.72 | 0.09 | 34.54 | 156.44 | 12.88 | 6.05 |
| 2025 | 1.91 | 0.1 | 19.51 | 138.19 | 9.45 | 3.87 |
| 2026 | 1.91 | 0.1 | 17.68 | 154.4 | 4.33 | 3.14 |
| IS | 1.91 | 0.1 | 38.86 | 156.66 | 13.86 | 6.85 |
| semiOS | 1.91 | 0.1 | 18.63 | 146.29 | 9.45 | 3.51 |
| Total | 1.91 | 0.1 | 32.12 | 153.2 | 13.86 | 5.74 |

```xml
<Nodes>
  <Node type="load_data_resample" in="news_coin_net_body_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nb"/>
  <Node type="fillna" in="nb" value="0" out="nb0"/>
  <Node type="rolling_mean" in="nb0" window="168" out="bdm"/>
  <Node type="universe" in="bdm" universeId="MinCap20MVol2M_NF10" out="bdu"/>
  <Node type="csznormalize" in="bdu" out="Cbd"/>
  <Node type="fillna" in="Cbd" value="0" out="B"/>
    <Node type="load_data_resample" in="BinanceUsdmUsdt_DerivativeTicker_5m.basis_bps" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="b"/>
  <Node type="rolling_mean" in="b" window="6" out="bm"/>
  <Node type="rolling_delta" in="bm" window="24" out="db"/>
  <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="dbu"/>
  <Node type="csznormalize" in="dbu" out="Cd"/>
  <Node type="flip" in="Cd" out="CdN"/>
  <Node type="fillna" in="CdN" value="0" out="D"/>
  <Node type="add" in="D,D" out="D2"/>
    <Node type="add" in="D2,D" out="D3"/>
    <Node type="add" in="B,D2" out="ND"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_hyperliquid_usdm_usdc.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="hd"/>
  <Node type="rolling_mean" in="hd" window="6" out="hm"/>
  <Node type="rolling_zscore" in="hm" window="168" out="zhd"/>
  <Node type="universe" in="zhd" universeId="MinCap20MVol2M_NF10" out="zhdu"/>
  <Node type="csznormalize" in="zhdu" out="Chd"/>
  <Node type="flip" in="Chd" out="ChdN"/>
  <Node type="fillna" in="ChdN" value="0" out="Hg"/>
  <Node type="add" in="Hg,Hg" out="Hg2"/>
  <Node type="add" in="ND,Hg|ND,Hg2" out="s"/>
  <Node type="rolling_decay" in="s" window="72|96" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1866 · bitmeta · af-pure-newshl-2 select2 · set 3
- Title: 1h bar - basis change 1 d reversal x2 + body tone 7 d + Hyperliquid-vs-Binance perp gap flipped x1|x2, no venue spot gap, no liquidation
- Sentence: A basis jump reversal and body news tone, with the Hyperliquid perp gap carrying 2025 and 2026; no spot venue and no liquidation leg.
- Params: `{"s.in": "ND,Hg2", "sd.window": "96"}`
- Pool corr: 0.42087701443796705  ·  mine: 0.8536692331151983
- IR estimated from pnl curve: 0.1199

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 38.18 | 136.36 | 14.68 | 7.73 | 48.0 | 58.0 |
| semiOS | 1.91 | 0.1 | 18.21 | 126.66 | 9.6 | 4.0 | 119.0 | 137.0 |
| Total | 1.91 | 0.1 | 31.54 | 133.12 | 14.68 | 6.49 | 71.0 | 84.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.91 | 0.1 | 56.54 | 130.4 | 14.68 | 11.88 |
| 2022 | 2.87 | 0.15 | 40.8 | 140.1 | 5.39 | 7.98 |
| 2023 | 1.15 | 0.06 | 12.49 | 138.03 | 9.7 | 2.48 |
| 2024 | 2.1 | 0.11 | 43.07 | 136.88 | 12.99 | 8.62 |
| 2025 | 1.91 | 0.1 | 20.93 | 118.15 | 9.6 | 4.85 |
| 2026 | 1.72 | 0.09 | 15.39 | 135.17 | 3.69 | 3.12 |
| IS | 1.91 | 0.1 | 38.18 | 136.36 | 14.68 | 7.73 |
| semiOS | 1.91 | 0.1 | 18.21 | 126.66 | 9.6 | 4.0 |
| Total | 1.91 | 0.1 | 31.54 | 133.12 | 14.68 | 6.49 |

```xml
<Nodes>
  <Node type="load_data_resample" in="news_coin_net_body_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nb"/>
  <Node type="fillna" in="nb" value="0" out="nb0"/>
  <Node type="rolling_mean" in="nb0" window="168" out="bdm"/>
  <Node type="universe" in="bdm" universeId="MinCap20MVol2M_NF10" out="bdu"/>
  <Node type="csznormalize" in="bdu" out="Cbd"/>
  <Node type="fillna" in="Cbd" value="0" out="B"/>
    <Node type="load_data_resample" in="BinanceUsdmUsdt_DerivativeTicker_5m.basis_bps" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="b"/>
  <Node type="rolling_mean" in="b" window="6" out="bm"/>
  <Node type="rolling_delta" in="bm" window="24" out="db"/>
  <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="dbu"/>
  <Node type="csznormalize" in="dbu" out="Cd"/>
  <Node type="flip" in="Cd" out="CdN"/>
  <Node type="fillna" in="CdN" value="0" out="D"/>
  <Node type="add" in="D,D" out="D2"/>
    <Node type="add" in="D2,D" out="D3"/>
    <Node type="add" in="B,D2" out="ND"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_hyperliquid_usdm_usdc.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="hd"/>
  <Node type="rolling_mean" in="hd" window="6" out="hm"/>
  <Node type="rolling_zscore" in="hm" window="168" out="zhd"/>
  <Node type="universe" in="zhd" universeId="MinCap20MVol2M_NF10" out="zhdu"/>
  <Node type="csznormalize" in="zhdu" out="Chd"/>
  <Node type="flip" in="Chd" out="ChdN"/>
  <Node type="fillna" in="ChdN" value="0" out="Hg"/>
  <Node type="add" in="Hg,Hg" out="Hg2"/>
  <Node type="add" in="ND,Hg|ND,Hg2" out="s"/>
  <Node type="rolling_decay" in="s" window="72|96" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1901 · bitmeta · af-pure-newssu-3 select4 · set 4
- Title: 1h bar - body tone 7 d + supply short + KuCoin gap x2 or KuCoin + OKX gaps, with Hyperliquid gap flipped or heavier body+supply
- Sentence: Good body news and spot prices above the Binance perp on KuCoin and OKX lead, fast supply dilution lags, the Hyperliquid perp gap helps the recent years.
- Params: `{"XX.in": "X,O", "s.in": "BUX,Hg", "sd.window": "48"}`
- Pool corr: 0.364921903537962  ·  mine: 0.9751782133956074
- IR estimated from pnl curve: 0.1324

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 35.1 | 104.84 | 12.29 | 9.3 | 58.0 | 47.0 |
| semiOS | 2.29 | 0.12 | 24.74 | 126.56 | 8.79 | 5.5 | 138.0 | 121.0 |
| Total | 1.91 | 0.1 | 31.51 | 112.08 | 12.29 | 8.0 | 85.0 | 71.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.53 | 0.08 | 32.88 | 84.57 | 9.35 | 10.65 |
| 2022 | 2.48 | 0.13 | 40.05 | 99.39 | 12.15 | 11.04 |
| 2023 | 0.76 | 0.04 | 10.42 | 115.51 | 12.29 | 2.47 |
| 2024 | 2.29 | 0.12 | 56.14 | 119.9 | 12.07 | 12.83 |
| 2025 | 2.67 | 0.14 | 35.75 | 120.17 | 8.79 | 8.15 |
| 2026 | 1.34 | 0.07 | 13.81 | 132.95 | 4.91 | 2.85 |
| IS | 1.91 | 0.1 | 35.1 | 104.84 | 12.29 | 9.3 |
| semiOS | 2.29 | 0.12 | 24.74 | 126.56 | 8.79 | 5.5 |
| Total | 1.91 | 0.1 | 31.51 | 112.08 | 12.29 | 8.0 |

```xml
<Nodes>
  <Node type="load_data_resample" in="news_coin_net_body_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nb"/>
  <Node type="fillna" in="nb" value="0" out="nb0"/>
  <Node type="rolling_mean" in="nb0" window="168" out="bdm"/>
  <Node type="universe" in="bdm" universeId="MinCap20MVol2M_NF10" out="bdu"/>
  <Node type="csznormalize" in="bdu" out="Cbd"/>
  <Node type="fillna" in="Cbd" value="0" out="B"/>
  <Node type="load_data_resample" in="MarketCap.circulating_supply" intervalTime="86400000" window="1" resample_type="resample_last_valid" delay="1" out="cs"/>
  <Node type="rolling_delta" in="cs" window="720" out="dcs"/>
  <Node type="div" in="dcs,cs" out="g"/>
  <Node type="universe" in="g" universeId="MinCap20MVol2M_NF10" out="gu"/>
  <Node type="csznormalize" in="gu" out="Cgs"/>
  <Node type="flip" in="Cgs" out="CgsN"/>
  <Node type="fillna" in="CgsN" value="0" out="Us"/>
  <Node type="load_data_resample" in="kucoin_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gx"/>
  <Node type="rolling_zscore" in="gx" window="168" out="zx"/>
  <Node type="universe" in="zx" universeId="MinCap20MVol2M_NF10" out="zxu"/>
  <Node type="csznormalize" in="zxu" out="Cx"/>
  <Node type="fillna" in="Cx" value="0" out="X"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_hyperliquid_usdm_usdc.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="hd"/>
  <Node type="rolling_mean" in="hd" window="6" out="hm"/>
  <Node type="rolling_zscore" in="hm" window="168" out="zhd"/>
  <Node type="universe" in="zhd" universeId="MinCap20MVol2M_NF10" out="zhdu"/>
  <Node type="csznormalize" in="zhdu" out="Chd"/>
  <Node type="flip" in="Chd" out="ChdN"/>
  <Node type="fillna" in="ChdN" value="0" out="Hg"/>
  <Node type="load_data_resample" in="okx_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="go"/>
  <Node type="rolling_zscore" in="go" window="168" out="zo"/>
  <Node type="universe" in="zo" universeId="MinCap20MVol2M_NF10" out="zou"/>
  <Node type="csznormalize" in="zou" out="Co"/>
  <Node type="fillna" in="Co" value="0" out="O"/>
  <Node type="add" in="X,X|X,O" out="XX"/>
  <Node type="add" in="B,Us" out="BU"/>
  <Node type="add" in="BU,XX" out="BUX"/>
  <Node type="add" in="BUX,Hg|BUX,BU" out="s"/>
  <Node type="rolling_decay" in="s" window="48|72" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1905 · bitmeta · af-pure-newsch-1 select2 · set 0
- Title: 1h bar - news tone CHANGE (body 7 d minus 30 d, or title 3 d minus 14 d) + KuCoin and OKX spot gaps z 1 week, with or without Hyperliquid gap flipped
- Sentence: Coins whose news tone is improving against its own month catch up, together with spot prices above the Binance perp on KuCoin and OKX.
- Params: `{"ncu.in": "bc", "s.in": "NKO,Hg", "sd.window": "48"}`
- Pool corr: 0.40085868065360303  ·  mine: 0.4706856594250493

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 43.17 | 138.13 | 28.03 | 9.09 | 52.0 | 54.0 |
| semiOS | 2.48 | 0.13 | 20.0 | 151.36 | 3.74 | 3.7 | 138.0 | 128.0 |
| Total | 2.1 | 0.11 | 35.38 | 142.55 | 28.03 | 7.28 | 81.0 | 78.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.67 | 0.14 | 75.54 | 115.47 | 8.49 | 17.92 |
| 2022 | 2.87 | 0.15 | 42.06 | 137.7 | 10.01 | 8.37 |
| 2023 | 2.67 | 0.14 | 28.01 | 151.81 | 7.09 | 5.05 |
| 2024 | 1.15 | 0.06 | 26.59 | 147.58 | 28.03 | 4.94 |
| 2025 | 2.67 | 0.14 | 26.21 | 142.07 | 3.39 | 5.05 |
| 2026 | 1.72 | 0.09 | 13.87 | 160.67 | 3.74 | 2.37 |
| IS | 2.1 | 0.11 | 43.17 | 138.13 | 28.03 | 9.09 |
| semiOS | 2.48 | 0.13 | 20.0 | 151.36 | 3.74 | 3.7 |
| Total | 2.1 | 0.11 | 35.38 | 142.55 | 28.03 | 7.28 |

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
  <Node type="universe" in="bc|tc" universeId="MinCap20MVol2M_NF10" out="ncu"/>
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
  <Node type="add" in="NKO,Hg|NKO,Nc" out="s"/>
  <Node type="rolling_decay" in="s" window="48|72" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1906 · bitmeta · af-pure-newsch-1 select2 · set 1
- Title: 1h bar - news tone CHANGE (body 7 d minus 30 d, or title 3 d minus 14 d) + KuCoin and OKX spot gaps z 1 week, with or without Hyperliquid gap flipped
- Sentence: Coins whose news tone is improving against its own month catch up, together with spot prices above the Binance perp on KuCoin and OKX.
- Params: `{"ncu.in": "bc", "s.in": "NKO,Hg", "sd.window": "72"}`
- Pool corr: 0.37794293715975413  ·  mine: 0.438518738919117
- IR estimated from pnl curve: 0.1317

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 39.94 | 104.34 | 25.21 | 11.11 | 52.0 | 54.0 |
| semiOS | 2.48 | 0.13 | 19.34 | 115.33 | 4.07 | 4.73 | 136.0 | 125.0 |
| Total | 1.91 | 0.1 | 33.01 | 108.01 | 25.21 | 8.97 | 80.0 | 77.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.67 | 0.14 | 76.26 | 89.27 | 8.47 | 23.4 |
| 2022 | 2.1 | 0.11 | 32.18 | 103.08 | 10.62 | 8.55 |
| 2023 | 2.29 | 0.12 | 24.42 | 112.9 | 6.98 | 5.93 |
| 2024 | 1.15 | 0.06 | 26.45 | 112.14 | 25.21 | 6.46 |
| 2025 | 2.67 | 0.14 | 26.6 | 107.66 | 4.07 | 6.77 |
| 2026 | 1.53 | 0.08 | 12.16 | 123.02 | 3.48 | 2.71 |
| IS | 1.91 | 0.1 | 39.94 | 104.34 | 25.21 | 11.11 |
| semiOS | 2.48 | 0.13 | 19.34 | 115.33 | 4.07 | 4.73 |
| Total | 1.91 | 0.1 | 33.01 | 108.01 | 25.21 | 8.97 |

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
  <Node type="universe" in="bc|tc" universeId="MinCap20MVol2M_NF10" out="ncu"/>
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
  <Node type="add" in="NKO,Hg|NKO,Nc" out="s"/>
  <Node type="rolling_decay" in="s" window="48|72" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1936 · bitmeta · af-pure-newsch-2 select4 · set 2
- Title: 1h bar - body tone change + Crypto.com gap x2 + Hyperliquid gap flipped + one IS leg (Coinbase premium or OKX gap) or news x2, decay 36|48
- Sentence: Coins whose body news tone improves against its own month catch up, together with a Crypto.com or Coinbase spot price above the Binance perp.
- Params: `{"s.in": "NPH,O", "sd.window": "36"}`
- Pool corr: 0.38193895423812324  ·  mine: 0.9093024072780295

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 42.34 | 168.8 | 27.6 | 7.36 | 53.0 | 53.0 |
| semiOS | 2.1 | 0.11 | 18.62 | 180.22 | 4.07 | 2.88 | 142.0 | 125.0 |
| Total | 2.1 | 0.11 | 34.34 | 172.62 | 27.6 | 5.85 | 83.0 | 77.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.67 | 0.14 | 72.17 | 140.09 | 8.37 | 14.11 |
| 2022 | 2.67 | 0.14 | 40.37 | 159.99 | 9.94 | 6.91 |
| 2023 | 2.48 | 0.13 | 24.28 | 199.05 | 8.69 | 3.34 |
| 2024 | 1.53 | 0.08 | 31.94 | 176.09 | 27.6 | 4.97 |
| 2025 | 2.29 | 0.12 | 21.84 | 168.3 | 4.07 | 3.56 |
| 2026 | 2.1 | 0.11 | 15.45 | 192.17 | 2.81 | 2.2 |
| IS | 2.1 | 0.11 | 42.34 | 168.8 | 27.6 | 7.36 |
| semiOS | 2.1 | 0.11 | 18.62 | 180.22 | 4.07 | 2.88 |
| Total | 2.1 | 0.11 | 34.34 | 172.62 | 27.6 | 5.85 |

```xml
<Nodes>
  <Node type="load_data_resample" in="news_coin_net_body_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nb"/>
  <Node type="fillna" in="nb" value="0" out="nb0"/>
  <Node type="rolling_mean" in="nb0" window="168" out="bs"/>
  <Node type="rolling_mean" in="nb0" window="720" out="bl"/>
  <Node type="flip" in="bl" out="blN"/>
  <Node type="add" in="bs,blN" out="bc"/>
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
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="load_data_resample" in="coinbase_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="div" in="cu,px" out="cr"/>
  <Node type="rolling_mean" in="cr" window="6" out="cm"/>
  <Node type="rolling_zscore" in="cm" window="168" out="zcb"/>
  <Node type="universe" in="zcb" universeId="MinCap20MVol2M_NF10" out="zcbu"/>
  <Node type="csznormalize" in="zcbu" out="Ccb"/>
  <Node type="fillna" in="Ccb" value="0" out="Cb"/>
  <Node type="add" in="Cx,Cx" out="P2"/>
  <Node type="load_data_resample" in="okx_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="go"/>
  <Node type="rolling_zscore" in="go" window="168" out="zo"/>
  <Node type="universe" in="zo" universeId="MinCap20MVol2M_NF10" out="zou"/>
  <Node type="csznormalize" in="zou" out="Co"/>
  <Node type="fillna" in="Co" value="0" out="O"/>
  <Node type="add" in="Nc,P2" out="NP"/>
  <Node type="add" in="NP,Hg" out="NPH"/>
  <Node type="add" in="NPH,Cb|NPH,O|NPH,Nc" out="s"/>
  <Node type="rolling_decay" in="s" window="36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1937 · bitmeta · af-pure-newsch-2 select4 · set 3
- Title: 1h bar - body tone change + Crypto.com gap x2 + Hyperliquid gap flipped + one IS leg (Coinbase premium or OKX gap) or news x2, decay 36|48
- Sentence: Coins whose body news tone improves against its own month catch up, together with a Crypto.com or Coinbase spot price above the Binance perp.
- Params: `{"s.in": "NPH,O", "sd.window": "48"}`
- Pool corr: 0.35949244993369933  ·  mine: 0.922797971315423
- IR estimated from pnl curve: 0.1297

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 40.25 | 137.42 | 29.23 | 8.62 | 52.0 | 53.0 |
| semiOS | 2.1 | 0.11 | 18.13 | 147.2 | 3.82 | 3.43 | 142.0 | 125.0 |
| Total | 1.91 | 0.1 | 32.79 | 140.68 | 29.23 | 6.87 | 82.0 | 77.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.67 | 0.14 | 75.54 | 115.47 | 8.49 | 17.92 |
| 2022 | 2.1 | 0.11 | 33.23 | 129.17 | 10.01 | 7.05 |
| 2023 | 2.29 | 0.12 | 21.51 | 161.0 | 9.64 | 3.66 |
| 2024 | 1.34 | 0.07 | 30.15 | 144.05 | 29.23 | 5.73 |
| 2025 | 2.1 | 0.11 | 21.11 | 137.03 | 3.82 | 4.22 |
| 2026 | 2.1 | 0.11 | 15.2 | 157.38 | 2.65 | 2.65 |
| IS | 1.91 | 0.1 | 40.25 | 137.42 | 29.23 | 8.62 |
| semiOS | 2.1 | 0.11 | 18.13 | 147.2 | 3.82 | 3.43 |
| Total | 1.91 | 0.1 | 32.79 | 140.68 | 29.23 | 6.87 |

```xml
<Nodes>
  <Node type="load_data_resample" in="news_coin_net_body_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nb"/>
  <Node type="fillna" in="nb" value="0" out="nb0"/>
  <Node type="rolling_mean" in="nb0" window="168" out="bs"/>
  <Node type="rolling_mean" in="nb0" window="720" out="bl"/>
  <Node type="flip" in="bl" out="blN"/>
  <Node type="add" in="bs,blN" out="bc"/>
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
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="load_data_resample" in="coinbase_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="div" in="cu,px" out="cr"/>
  <Node type="rolling_mean" in="cr" window="6" out="cm"/>
  <Node type="rolling_zscore" in="cm" window="168" out="zcb"/>
  <Node type="universe" in="zcb" universeId="MinCap20MVol2M_NF10" out="zcbu"/>
  <Node type="csznormalize" in="zcbu" out="Ccb"/>
  <Node type="fillna" in="Ccb" value="0" out="Cb"/>
  <Node type="add" in="Cx,Cx" out="P2"/>
  <Node type="load_data_resample" in="okx_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="go"/>
  <Node type="rolling_zscore" in="go" window="168" out="zo"/>
  <Node type="universe" in="zo" universeId="MinCap20MVol2M_NF10" out="zou"/>
  <Node type="csznormalize" in="zou" out="Co"/>
  <Node type="fillna" in="Co" value="0" out="O"/>
  <Node type="add" in="Nc,P2" out="NP"/>
  <Node type="add" in="NP,Hg" out="NPH"/>
  <Node type="add" in="NPH,Cb|NPH,O|NPH,Nc" out="s"/>
  <Node type="rolling_decay" in="s" window="36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1942 · bitmeta · af-pure-newsch-4 select2 · set 2
- Title: 1h bar - body tone change + Crypto.com gap x2 + Coinbase premium + a 2026 leg (whale flipped, Hyperliquid gap x2, or both), no OKX/KuCoin
- Sentence: Improving body news tone, Crypto.com and Coinbase spot prices above the Binance perp, with crowded top traders or the Hyperliquid perp gap carrying 2026.
- Params: `{"s.in": "NPC,Hg2", "sd.window": "36"}`
- Pool corr: 0.42303973464576494  ·  mine: 0.9511540388711087

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 43.0 | 148.64 | 27.79 | 9.01 | 53.0 | 54.0 |
| semiOS | 2.67 | 0.14 | 20.76 | 161.66 | 5.03 | 3.57 | 141.0 | 132.0 |
| Total | 2.1 | 0.11 | 35.51 | 152.98 | 27.79 | 7.18 | 82.0 | 80.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.06 | 0.16 | 84.53 | 113.15 | 11.16 | 20.47 |
| 2022 | 2.29 | 0.12 | 34.02 | 131.55 | 6.31 | 7.09 |
| 2023 | 2.29 | 0.12 | 20.21 | 182.94 | 9.32 | 3.03 |
| 2024 | 1.53 | 0.08 | 32.75 | 166.89 | 27.79 | 5.38 |
| 2025 | 2.87 | 0.15 | 26.86 | 154.51 | 5.03 | 4.76 |
| 2026 | 2.1 | 0.11 | 14.68 | 168.82 | 3.05 | 2.38 |
| IS | 2.1 | 0.11 | 43.0 | 148.64 | 27.79 | 9.01 |
| semiOS | 2.67 | 0.14 | 20.76 | 161.66 | 5.03 | 3.57 |
| Total | 2.1 | 0.11 | 35.51 | 152.98 | 27.79 | 7.18 |

```xml
<Nodes>
  <Node type="load_data_resample" in="news_coin_net_body_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nb"/>
  <Node type="fillna" in="nb" value="0" out="nb0"/>
  <Node type="rolling_mean" in="nb0" window="168" out="bs"/>
  <Node type="rolling_mean" in="nb0" window="720" out="bl"/>
  <Node type="flip" in="bl" out="blN"/>
  <Node type="add" in="bs,blN" out="bc"/>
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
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="load_data_resample" in="coinbase_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="div" in="cu,px" out="cr"/>
  <Node type="rolling_mean" in="cr" window="6" out="cm"/>
  <Node type="rolling_zscore" in="cm" window="168" out="zcb"/>
  <Node type="universe" in="zcb" universeId="MinCap20MVol2M_NF10" out="zcbu"/>
  <Node type="csznormalize" in="zcbu" out="Ccb"/>
  <Node type="fillna" in="Ccb" value="0" out="Cb"/>
  <Node type="add" in="Cx,Cx" out="P2"/>
  <Node type="add" in="Nc,P2" out="NP"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.top_long_short_position.long_short_ratio_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="tp"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.top_long_short_account.long_short_ratio_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="ta"/>
  <Node type="div" in="tp,ta" out="wr"/>
  <Node type="rolling_mean" in="wr" window="6" out="wm"/>
  <Node type="rolling_zscore" in="wm" window="168" out="zw"/>
  <Node type="universe" in="zw" universeId="MinCap20MVol2M_NF10" out="zwu"/>
  <Node type="csznormalize" in="zwu" out="Cw"/>
  <Node type="flip" in="Cw" out="CwN"/>
  <Node type="fillna" in="CwN" value="0" out="W"/>
  <Node type="add" in="Hg,Hg" out="Hg2"/>
  <Node type="add" in="Hg,W" out="HW"/>
  <Node type="add" in="NP,Cb" out="NPC"/>
  <Node type="add" in="NPC,W|NPC,Hg2|NPC,HW" out="s"/>
  <Node type="rolling_decay" in="s" window="36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1943 · bitmeta · af-pure-newsch-4 select2 · set 3
- Title: 1h bar - body tone change + Crypto.com gap x2 + Coinbase premium + a 2026 leg (whale flipped, Hyperliquid gap x2, or both), no OKX/KuCoin
- Sentence: Improving body news tone, Crypto.com and Coinbase spot prices above the Binance perp, with crowded top traders or the Hyperliquid perp gap carrying 2026.
- Params: `{"s.in": "NPC,Hg2", "sd.window": "48"}`
- Pool corr: 0.41209381458969335  ·  mine: 0.9482692371799485

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 42.53 | 122.52 | 24.19 | 10.7 | 53.0 | 53.0 |
| semiOS | 2.48 | 0.13 | 19.7 | 133.48 | 4.27 | 4.1 | 141.0 | 131.0 |
| Total | 2.1 | 0.11 | 34.85 | 126.17 | 24.19 | 8.49 | 82.0 | 79.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.06 | 0.16 | 87.97 | 95.5 | 8.78 | 25.24 |
| 2022 | 1.91 | 0.1 | 27.51 | 107.98 | 6.59 | 6.98 |
| 2023 | 1.91 | 0.1 | 17.46 | 148.82 | 10.44 | 3.21 |
| 2024 | 1.72 | 0.09 | 36.72 | 137.78 | 24.19 | 7.3 |
| 2025 | 2.67 | 0.14 | 24.8 | 127.28 | 4.27 | 5.34 |
| 2026 | 2.1 | 0.11 | 14.64 | 139.68 | 3.2 | 2.87 |
| IS | 2.1 | 0.11 | 42.53 | 122.52 | 24.19 | 10.7 |
| semiOS | 2.48 | 0.13 | 19.7 | 133.48 | 4.27 | 4.1 |
| Total | 2.1 | 0.11 | 34.85 | 126.17 | 24.19 | 8.49 |

```xml
<Nodes>
  <Node type="load_data_resample" in="news_coin_net_body_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nb"/>
  <Node type="fillna" in="nb" value="0" out="nb0"/>
  <Node type="rolling_mean" in="nb0" window="168" out="bs"/>
  <Node type="rolling_mean" in="nb0" window="720" out="bl"/>
  <Node type="flip" in="bl" out="blN"/>
  <Node type="add" in="bs,blN" out="bc"/>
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
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="load_data_resample" in="coinbase_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="div" in="cu,px" out="cr"/>
  <Node type="rolling_mean" in="cr" window="6" out="cm"/>
  <Node type="rolling_zscore" in="cm" window="168" out="zcb"/>
  <Node type="universe" in="zcb" universeId="MinCap20MVol2M_NF10" out="zcbu"/>
  <Node type="csznormalize" in="zcbu" out="Ccb"/>
  <Node type="fillna" in="Ccb" value="0" out="Cb"/>
  <Node type="add" in="Cx,Cx" out="P2"/>
  <Node type="add" in="Nc,P2" out="NP"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.top_long_short_position.long_short_ratio_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="tp"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.top_long_short_account.long_short_ratio_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="ta"/>
  <Node type="div" in="tp,ta" out="wr"/>
  <Node type="rolling_mean" in="wr" window="6" out="wm"/>
  <Node type="rolling_zscore" in="wm" window="168" out="zw"/>
  <Node type="universe" in="zw" universeId="MinCap20MVol2M_NF10" out="zwu"/>
  <Node type="csznormalize" in="zwu" out="Cw"/>
  <Node type="flip" in="Cw" out="CwN"/>
  <Node type="fillna" in="CwN" value="0" out="W"/>
  <Node type="add" in="Hg,Hg" out="Hg2"/>
  <Node type="add" in="Hg,W" out="HW"/>
  <Node type="add" in="NP,Cb" out="NPC"/>
  <Node type="add" in="NPC,W|NPC,Hg2|NPC,HW" out="s"/>
  <Node type="rolling_decay" in="s" window="36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1944 · bitmeta · af-pure-newsch-4 select2 · set 4
- Title: 1h bar - body tone change + Crypto.com gap x2 + Coinbase premium + a 2026 leg (whale flipped, Hyperliquid gap x2, or both), no OKX/KuCoin
- Sentence: Improving body news tone, Crypto.com and Coinbase spot prices above the Binance perp, with crowded top traders or the Hyperliquid perp gap carrying 2026.
- Params: `{"s.in": "NPC,HW", "sd.window": "36"}`
- Pool corr: 0.3201970393993756  ·  mine: 0.7411326899760413
- IR estimated from pnl curve: 0.1269

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 31.62 | 135.48 | 31.86 | 6.7 | 53.0 | 52.0 |
| semiOS | 3.44 | 0.18 | 29.25 | 127.94 | 3.84 | 6.26 | 131.0 | 123.0 |
| Total | 1.91 | 0.1 | 30.71 | 132.97 | 31.86 | 6.53 | 79.0 | 75.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.53 | 0.08 | 46.69 | 119.48 | 28.15 | 10.71 |
| 2022 | 2.48 | 0.13 | 29.06 | 121.76 | 5.64 | 6.54 |
| 2023 | 1.15 | 0.06 | 9.22 | 157.12 | 9.34 | 1.61 |
| 2024 | 1.91 | 0.1 | 40.76 | 143.55 | 22.24 | 7.78 |
| 2025 | 3.25 | 0.17 | 27.07 | 127.94 | 3.84 | 5.8 |
| 2026 | 4.2 | 0.22 | 31.47 | 127.97 | 2.35 | 6.74 |
| IS | 1.72 | 0.09 | 31.62 | 135.48 | 31.86 | 6.7 |
| semiOS | 3.44 | 0.18 | 29.25 | 127.94 | 3.84 | 6.26 |
| Total | 1.91 | 0.1 | 30.71 | 132.97 | 31.86 | 6.53 |

```xml
<Nodes>
  <Node type="load_data_resample" in="news_coin_net_body_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="12" out="nb"/>
  <Node type="fillna" in="nb" value="0" out="nb0"/>
  <Node type="rolling_mean" in="nb0" window="168" out="bs"/>
  <Node type="rolling_mean" in="nb0" window="720" out="bl"/>
  <Node type="flip" in="bl" out="blN"/>
  <Node type="add" in="bs,blN" out="bc"/>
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
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="load_data_resample" in="coinbase_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="div" in="cu,px" out="cr"/>
  <Node type="rolling_mean" in="cr" window="6" out="cm"/>
  <Node type="rolling_zscore" in="cm" window="168" out="zcb"/>
  <Node type="universe" in="zcb" universeId="MinCap20MVol2M_NF10" out="zcbu"/>
  <Node type="csznormalize" in="zcbu" out="Ccb"/>
  <Node type="fillna" in="Ccb" value="0" out="Cb"/>
  <Node type="add" in="Cx,Cx" out="P2"/>
  <Node type="add" in="Nc,P2" out="NP"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.top_long_short_position.long_short_ratio_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="tp"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.top_long_short_account.long_short_ratio_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="ta"/>
  <Node type="div" in="tp,ta" out="wr"/>
  <Node type="rolling_mean" in="wr" window="6" out="wm"/>
  <Node type="rolling_zscore" in="wm" window="168" out="zw"/>
  <Node type="universe" in="zw" universeId="MinCap20MVol2M_NF10" out="zwu"/>
  <Node type="csznormalize" in="zwu" out="Cw"/>
  <Node type="flip" in="Cw" out="CwN"/>
  <Node type="fillna" in="CwN" value="0" out="W"/>
  <Node type="add" in="Hg,Hg" out="Hg2"/>
  <Node type="add" in="Hg,W" out="HW"/>
  <Node type="add" in="NP,Cb" out="NPC"/>
  <Node type="add" in="NPC,W|NPC,Hg2|NPC,HW" out="s"/>
  <Node type="rolling_decay" in="s" window="36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1946 · bitmeta · af-pure-newsch-5 select2 · set 0
- Title: 1h bar - news tone change (body or title) + OKX funding diff flipped + Crypto.com gap x2, with Hyperliquid gap flipped or news x2
- Sentence: Improving news tone, OKX funding above Binance and a Crypto.com spot price above the Binance perp each point to a lagging catch-up.
- Params: `{"ncu.in": "bc", "s.in": "NFC,Hg", "sd.window": "36"}`
- Pool corr: 0.2941592634043992  ·  mine: 0.7801454221494132

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 56.2 | 143.12 | 20.38 | 12.44 | 53.0 | 53.0 |
| semiOS | 3.06 | 0.16 | 35.15 | 155.04 | 4.61 | 6.09 | 138.0 | 131.0 |
| Total | 2.29 | 0.12 | 49.12 | 147.11 | 20.38 | 10.32 | 81.0 | 79.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.39 | 0.23 | 149.61 | 112.33 | 9.56 | 36.49 |
| 2022 | 1.15 | 0.06 | 14.89 | 119.21 | 6.37 | 3.42 |
| 2023 | 2.1 | 0.11 | 18.13 | 177.66 | 9.37 | 2.8 |
| 2024 | 1.91 | 0.1 | 41.73 | 163.35 | 20.38 | 7.0 |
| 2025 | 2.1 | 0.11 | 19.96 | 146.83 | 4.61 | 3.72 |
| 2026 | 5.73 | 0.3 | 50.4 | 163.26 | 2.7 | 8.46 |
| IS | 2.29 | 0.12 | 56.2 | 143.12 | 20.38 | 12.44 |
| semiOS | 3.06 | 0.16 | 35.15 | 155.04 | 4.61 | 6.09 |
| Total | 2.29 | 0.12 | 49.12 | 147.11 | 20.38 | 10.32 |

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
  <Node type="universe" in="bc|tc" universeId="MinCap20MVol2M_NF10" out="ncu"/>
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
  <Node type="add" in="NFC,Hg|NFC,Nc" out="s"/>
  <Node type="rolling_decay" in="s" window="36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1947 · bitmeta · af-pure-newsch-5 select2 · set 1
- Title: 1h bar - news tone change (body or title) + OKX funding diff flipped + Crypto.com gap x2, with Hyperliquid gap flipped or news x2
- Sentence: Improving news tone, OKX funding above Binance and a Crypto.com spot price above the Binance perp each point to a lagging catch-up.
- Params: `{"ncu.in": "bc", "s.in": "NFC,Hg", "sd.window": "48"}`
- Pool corr: 0.28498947013150105  ·  mine: 0.7959868295259538

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 55.42 | 119.26 | 20.33 | 14.39 | 53.0 | 53.0 |
| semiOS | 3.06 | 0.16 | 35.31 | 128.88 | 4.64 | 7.34 | 135.0 | 130.0 |
| Total | 2.29 | 0.12 | 48.67 | 122.48 | 20.33 | 12.03 | 80.0 | 78.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.59 | 0.24 | 151.9 | 97.15 | 9.16 | 42.84 |
| 2022 | 0.76 | 0.04 | 10.98 | 99.18 | 6.81 | 3.03 |
| 2023 | 1.91 | 0.1 | 16.8 | 145.35 | 10.39 | 3.17 |
| 2024 | 1.91 | 0.1 | 41.64 | 135.39 | 20.33 | 8.43 |
| 2025 | 2.1 | 0.11 | 19.71 | 121.67 | 4.64 | 4.44 |
| 2026 | 5.73 | 0.3 | 50.98 | 136.12 | 2.22 | 10.26 |
| IS | 2.29 | 0.12 | 55.42 | 119.26 | 20.33 | 14.39 |
| semiOS | 3.06 | 0.16 | 35.31 | 128.88 | 4.64 | 7.34 |
| Total | 2.29 | 0.12 | 48.67 | 122.48 | 20.33 | 12.03 |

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
  <Node type="universe" in="bc|tc" universeId="MinCap20MVol2M_NF10" out="ncu"/>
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
  <Node type="add" in="NFC,Hg|NFC,Nc" out="s"/>
  <Node type="rolling_decay" in="s" window="36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1948 · bitmeta · af-pure-newsch-5 select2 · set 2
- Title: 1h bar - news tone change (body or title) + OKX funding diff flipped + Crypto.com gap x2, with Hyperliquid gap flipped or news x2
- Sentence: Improving news tone, OKX funding above Binance and a Crypto.com spot price above the Binance perp each point to a lagging catch-up.
- Params: `{"ncu.in": "bc", "s.in": "NFC,Nc", "sd.window": "36"}`
- Pool corr: 0.30245528582875997  ·  mine: 0.7149106982217586

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 50.1 | 116.41 | 20.37 | 13.69 | 53.0 | 53.0 |
| semiOS | 2.48 | 0.13 | 36.3 | 133.61 | 7.11 | 7.23 | 140.0 | 130.0 |
| Total | 2.1 | 0.11 | 45.41 | 122.15 | 20.37 | 11.52 | 82.0 | 79.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.2 | 0.22 | 120.67 | 86.52 | 10.66 | 38.21 |
| 2022 | 0.76 | 0.04 | 10.66 | 93.67 | 11.42 | 3.12 |
| 2023 | 1.53 | 0.08 | 16.77 | 145.91 | 11.17 | 3.15 |
| 2024 | 2.29 | 0.12 | 51.69 | 139.55 | 20.37 | 10.15 |
| 2025 | 1.91 | 0.1 | 24.09 | 114.87 | 7.11 | 5.75 |
| 2026 | 4.78 | 0.25 | 48.57 | 152.36 | 2.81 | 8.73 |
| IS | 2.1 | 0.11 | 50.1 | 116.41 | 20.37 | 13.69 |
| semiOS | 2.48 | 0.13 | 36.3 | 133.61 | 7.11 | 7.23 |
| Total | 2.1 | 0.11 | 45.41 | 122.15 | 20.37 | 11.52 |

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
  <Node type="universe" in="bc|tc" universeId="MinCap20MVol2M_NF10" out="ncu"/>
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
  <Node type="add" in="NFC,Hg|NFC,Nc" out="s"/>
  <Node type="rolling_decay" in="s" window="36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1949 · bitmeta · af-pure-newsch-5 select2 · set 3
- Title: 1h bar - news tone change (body or title) + OKX funding diff flipped + Crypto.com gap x2, with Hyperliquid gap flipped or news x2
- Sentence: Improving news tone, OKX funding above Binance and a Crypto.com spot price above the Binance perp each point to a lagging catch-up.
- Params: `{"ncu.in": "bc", "s.in": "NFC,Nc", "sd.window": "48"}`
- Pool corr: 0.3044807467975539  ·  mine: 0.7218401096491454

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 50.22 | 96.91 | 20.31 | 16.11 | 53.0 | 53.0 |
| semiOS | 2.48 | 0.13 | 35.85 | 111.51 | 7.19 | 8.57 | 140.0 | 128.0 |
| Total | 2.1 | 0.11 | 45.35 | 101.78 | 20.31 | 13.58 | 82.0 | 78.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.39 | 0.23 | 125.54 | 74.99 | 10.37 | 45.87 |
| 2022 | 0.38 | 0.02 | 7.15 | 78.13 | 12.5 | 2.51 |
| 2023 | 1.53 | 0.08 | 15.86 | 118.83 | 12.14 | 3.66 |
| 2024 | 2.29 | 0.12 | 51.73 | 115.7 | 20.31 | 12.25 |
| 2025 | 1.91 | 0.1 | 24.31 | 95.34 | 7.19 | 6.99 |
| 2026 | 4.78 | 0.25 | 47.49 | 127.69 | 2.3 | 10.19 |
| IS | 2.1 | 0.11 | 50.22 | 96.91 | 20.31 | 16.11 |
| semiOS | 2.48 | 0.13 | 35.85 | 111.51 | 7.19 | 8.57 |
| Total | 2.1 | 0.11 | 45.35 | 101.78 | 20.31 | 13.58 |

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
  <Node type="universe" in="bc|tc" universeId="MinCap20MVol2M_NF10" out="ncu"/>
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
  <Node type="add" in="NFC,Hg|NFC,Nc" out="s"/>
  <Node type="rolling_decay" in="s" window="36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1950 · bitmeta · af-pure-newsch-5 select2 · set 4
- Title: 1h bar - news tone change (body or title) + OKX funding diff flipped + Crypto.com gap x2, with Hyperliquid gap flipped or news x2
- Sentence: Improving news tone, OKX funding above Binance and a Crypto.com spot price above the Binance perp each point to a lagging catch-up.
- Params: `{"ncu.in": "tc", "s.in": "NFC,Hg", "sd.window": "36"}`
- Pool corr: 0.32949070953286125  ·  mine: 0.438786889847123

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 40.65 | 155.44 | 16.94 | 7.63 | 54.0 | 54.0 |
| semiOS | 3.25 | 0.17 | 34.22 | 161.8 | 5.65 | 5.72 | 136.0 | 138.0 |
| Total | 2.1 | 0.11 | 38.49 | 157.57 | 16.94 | 6.99 | 82.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.29 | 0.12 | 68.46 | 128.01 | 16.94 | 14.65 |
| 2022 | 1.91 | 0.1 | 25.93 | 134.82 | 6.63 | 5.27 |
| 2023 | 2.48 | 0.13 | 21.63 | 187.3 | 7.73 | 3.16 |
| 2024 | 2.29 | 0.12 | 46.51 | 171.65 | 13.2 | 7.42 |
| 2025 | 2.48 | 0.13 | 23.15 | 154.3 | 5.65 | 4.11 |
| 2026 | 4.78 | 0.25 | 45.26 | 169.32 | 3.61 | 7.32 |
| IS | 2.1 | 0.11 | 40.65 | 155.44 | 16.94 | 7.63 |
| semiOS | 3.25 | 0.17 | 34.22 | 161.8 | 5.65 | 5.72 |
| Total | 2.1 | 0.11 | 38.49 | 157.57 | 16.94 | 6.99 |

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
  <Node type="universe" in="bc|tc" universeId="MinCap20MVol2M_NF10" out="ncu"/>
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
  <Node type="add" in="NFC,Hg|NFC,Nc" out="s"/>
  <Node type="rolling_decay" in="s" window="36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1951 · bitmeta · af-pure-newsch-5 select2 · set 5
- Title: 1h bar - news tone change (body or title) + OKX funding diff flipped + Crypto.com gap x2, with Hyperliquid gap flipped or news x2
- Sentence: Improving news tone, OKX funding above Binance and a Crypto.com spot price above the Binance perp each point to a lagging catch-up.
- Params: `{"ncu.in": "tc", "s.in": "NFC,Hg", "sd.window": "48"}`
- Pool corr: 0.3207314776311314  ·  mine: 0.4543428969649384

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 39.48 | 131.45 | 15.97 | 8.65 | 54.0 | 53.0 |
| semiOS | 3.25 | 0.17 | 34.66 | 135.41 | 4.72 | 6.92 | 134.0 | 137.0 |
| Total | 2.1 | 0.11 | 37.88 | 132.78 | 15.97 | 8.08 | 81.0 | 81.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.48 | 0.13 | 68.8 | 112.51 | 15.97 | 16.75 |
| 2022 | 1.72 | 0.09 | 23.65 | 114.53 | 6.44 | 5.66 |
| 2023 | 2.29 | 0.12 | 19.74 | 154.82 | 8.65 | 3.49 |
| 2024 | 2.29 | 0.12 | 45.76 | 143.99 | 13.85 | 8.71 |
| 2025 | 2.67 | 0.14 | 23.6 | 129.18 | 4.72 | 5.01 |
| 2026 | 4.97 | 0.26 | 45.7 | 141.66 | 2.58 | 8.84 |
| IS | 2.1 | 0.11 | 39.48 | 131.45 | 15.97 | 8.65 |
| semiOS | 3.25 | 0.17 | 34.66 | 135.41 | 4.72 | 6.92 |
| Total | 2.1 | 0.11 | 37.88 | 132.78 | 15.97 | 8.08 |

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
  <Node type="universe" in="bc|tc" universeId="MinCap20MVol2M_NF10" out="ncu"/>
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
  <Node type="add" in="NFC,Hg|NFC,Nc" out="s"/>
  <Node type="rolling_decay" in="s" window="36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1952 · bitmeta · af-pure-newsch-5 select2 · set 6
- Title: 1h bar - news tone change (body or title) + OKX funding diff flipped + Crypto.com gap x2, with Hyperliquid gap flipped or news x2
- Sentence: Improving news tone, OKX funding above Binance and a Crypto.com spot price above the Binance perp each point to a lagging catch-up.
- Params: `{"ncu.in": "tc", "s.in": "NFC,Nc", "sd.window": "36"}`
- Pool corr: 0.2544539067399231  ·  mine: 0.2996329961637828
- IR estimated from pnl curve: 0.1366

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 36.47 | 138.05 | 16.88 | 7.45 | 55.0 | 54.0 |
| semiOS | 3.06 | 0.16 | 35.79 | 148.41 | 6.89 | 6.6 | 139.0 | 139.0 |
| Total | 1.91 | 0.1 | 36.23 | 141.51 | 16.88 | 7.16 | 83.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.72 | 0.09 | 45.98 | 116.23 | 16.88 | 10.84 |
| 2022 | 1.53 | 0.08 | 26.13 | 118.07 | 10.68 | 6.06 |
| 2023 | 2.48 | 0.13 | 22.42 | 164.2 | 7.76 | 3.74 |
| 2024 | 2.29 | 0.12 | 51.36 | 153.72 | 15.15 | 9.15 |
| 2025 | 2.67 | 0.14 | 31.45 | 132.25 | 6.12 | 6.52 |
| 2026 | 3.82 | 0.2 | 40.05 | 164.58 | 4.24 | 6.67 |
| IS | 1.91 | 0.1 | 36.47 | 138.05 | 16.88 | 7.45 |
| semiOS | 3.06 | 0.16 | 35.79 | 148.41 | 6.89 | 6.6 |
| Total | 1.91 | 0.1 | 36.23 | 141.51 | 16.88 | 7.16 |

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
  <Node type="universe" in="bc|tc" universeId="MinCap20MVol2M_NF10" out="ncu"/>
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
  <Node type="add" in="NFC,Hg|NFC,Nc" out="s"/>
  <Node type="rolling_decay" in="s" window="36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 1953 · bitmeta · af-pure-newsch-5 select2 · set 7
- Title: 1h bar - news tone change (body or title) + OKX funding diff flipped + Crypto.com gap x2, with Hyperliquid gap flipped or news x2
- Sentence: Improving news tone, OKX funding above Binance and a Crypto.com spot price above the Binance perp each point to a lagging catch-up.
- Params: `{"ncu.in": "tc", "s.in": "NFC,Nc", "sd.window": "48"}`
- Pool corr: 0.26007281820042333  ·  mine: 0.3332240815332147
- IR estimated from pnl curve: 0.1356

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 35.58 | 117.75 | 17.14 | 8.43 | 55.0 | 54.0 |
| semiOS | 3.06 | 0.16 | 35.94 | 125.28 | 5.58 | 7.88 | 138.0 | 138.0 |
| Total | 1.91 | 0.1 | 35.69 | 120.26 | 17.14 | 8.25 | 83.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.53 | 0.08 | 44.74 | 103.62 | 17.14 | 11.83 |
| 2022 | 1.53 | 0.08 | 25.24 | 101.45 | 9.67 | 6.82 |
| 2023 | 2.1 | 0.11 | 20.45 | 136.32 | 8.51 | 4.11 |
| 2024 | 2.29 | 0.12 | 51.91 | 129.63 | 12.39 | 10.97 |
| 2025 | 2.87 | 0.15 | 32.94 | 112.02 | 5.39 | 8.06 |
| 2026 | 3.82 | 0.2 | 38.87 | 138.55 | 3.23 | 7.69 |
| IS | 1.72 | 0.09 | 35.58 | 117.75 | 17.14 | 8.43 |
| semiOS | 3.06 | 0.16 | 35.94 | 125.28 | 5.58 | 7.88 |
| Total | 1.91 | 0.1 | 35.69 | 120.26 | 17.14 | 8.25 |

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
  <Node type="universe" in="bc|tc" universeId="MinCap20MVol2M_NF10" out="ncu"/>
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
  <Node type="add" in="NFC,Hg|NFC,Nc" out="s"/>
  <Node type="rolling_decay" in="s" window="36|48" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2017 · bitmeta · af-pure-dnew-9 select2 · set 0
- Title: Set 1981 (five-venue gap change flipped + liq x1) plus a 2026 leg, XT or LBank Binance-side gap level flipped z168, weight 1/3 or 1/2, decay 108|162
- Sentence: A Binance perp premium over small spot venues that widened over the last day closes again, and coins whose perp already trades rich to XT or LBank spot are shorted as well, which carries the recent years.
- Params: `{"s.in": "DL2,X", "sd.window": "108"}`
- Pool corr: 0.3616103520420302  ·  mine: 0.9410466394185144
- IR estimated from pnl curve: 0.1388

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 32.76 | 141.81 | 15.52 | 6.28 | 52.0 | 55.0 |
| semiOS | 2.48 | 0.13 | 27.78 | 149.25 | 9.32 | 5.14 | 128.0 | 127.0 |
| Total | 1.91 | 0.1 | 31.09 | 144.3 | 15.52 | 5.9 | 77.0 | 79.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.72 | 0.09 | 48.18 | 141.48 | 13.02 | 9.33 |
| 2022 | 3.06 | 0.16 | 43.0 | 152.81 | 9.24 | 7.71 |
| 2023 | 0.76 | 0.04 | 7.3 | 139.14 | 6.19 | 1.44 |
| 2024 | 1.91 | 0.1 | 32.49 | 133.85 | 15.52 | 6.65 |
| 2025 | 2.87 | 0.15 | 37.49 | 146.06 | 5.96 | 7.03 |
| 2026 | 1.34 | 0.07 | 18.09 | 152.45 | 9.32 | 3.25 |
| IS | 1.72 | 0.09 | 32.76 | 141.81 | 15.52 | 6.28 |
| semiOS | 2.48 | 0.13 | 27.78 | 149.25 | 9.32 | 5.14 |
| Total | 1.91 | 0.1 | 31.09 | 144.3 | 15.52 | 5.9 |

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
  <Node type="load_data_resample" in="binance_usdm_usdt_xt_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="Xr"/>
  <Node type="rolling_zscore" in="Xr" window="168" out="Xz"/>
  <Node type="universe" in="Xz" universeId="MinCap20MVol2M_NF10" out="Xu"/>
  <Node type="csznormalize" in="Xu" out="Xc"/>
  <Node type="flip" in="Xc" out="Xn"/>
  <Node type="fillna" in="Xn" value="0" out="X"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_lbank_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="Br"/>
  <Node type="rolling_zscore" in="Br" window="168" out="Bz"/>
  <Node type="universe" in="Bz" universeId="MinCap20MVol2M_NF10" out="Bu"/>
  <Node type="csznormalize" in="Bu" out="Bc"/>
  <Node type="flip" in="Bc" out="Bn"/>
  <Node type="fillna" in="Bn" value="0" out="B"/>
  <Node type="add" in="DL2,X|DL2,B|DL,X|DL,B" out="s"/>
  <Node type="rolling_decay" in="s" window="108|162" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2025 · bitmeta · af-pure-dnew-11 select2 · set 0 · SUBMITTED
- Title: Set 2017 decorrelated from 411, gap change + liq with XT level at 1/4, slow XT level z504 at 1/3, or WhiteBIT level at 1/3 or 1/2, decay 108|135
- Sentence: A Binance perp premium over small spot venues that widened over the last day closes again, and a light weight on the weekly perp premium over XT or WhiteBIT spot carries the recent years.
- Params: `{"s.in": "DL3,X", "sd.window": "108"}`
- Pool corr: 0.3697876982158169  ·  mine: 0.9870140089015674

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 37.88 | 144.67 | 15.71 | 7.18 | 52.0 | 56.0 |
| semiOS | 2.48 | 0.13 | 30.18 | 150.46 | 9.98 | 5.56 | 128.0 | 130.0 |
| Total | 2.1 | 0.11 | 35.3 | 146.61 | 15.71 | 6.64 | 77.0 | 81.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.1 | 0.11 | 59.0 | 146.63 | 11.76 | 11.02 |
| 2022 | 2.87 | 0.15 | 42.29 | 153.69 | 9.45 | 7.54 |
| 2023 | 0.57 | 0.03 | 6.3 | 144.53 | 6.82 | 1.19 |
| 2024 | 2.29 | 0.12 | 43.85 | 133.86 | 15.71 | 8.97 |
| 2025 | 2.87 | 0.15 | 42.36 | 146.76 | 6.43 | 7.91 |
| 2026 | 1.34 | 0.07 | 18.01 | 154.19 | 9.98 | 3.2 |
| IS | 1.91 | 0.1 | 37.88 | 144.67 | 15.71 | 7.18 |
| semiOS | 2.48 | 0.13 | 30.18 | 150.46 | 9.98 | 5.56 |
| Total | 2.1 | 0.11 | 35.3 | 146.61 | 15.71 | 6.64 |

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
  <Node type="add" in="DL3,X|DL2,Y|DL2,W|DL,W" out="s"/>
  <Node type="rolling_decay" in="s" window="108|135" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2027 · bitmeta · af-pure-dnew-11 select2 · set 2
- Title: Set 2017 decorrelated from 411, gap change + liq with XT level at 1/4, slow XT level z504 at 1/3, or WhiteBIT level at 1/3 or 1/2, decay 108|135
- Sentence: A Binance perp premium over small spot venues that widened over the last day closes again, and a light weight on the weekly perp premium over XT or WhiteBIT spot carries the recent years.
- Params: `{"s.in": "DL2,Y", "sd.window": "108"}`
- Pool corr: 0.3743715075030603  ·  mine: 0.8585911344768321
- IR estimated from pnl curve: 0.1428

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 35.19 | 110.98 | 14.41 | 8.49 | 51.0 | 55.0 |
| semiOS | 2.48 | 0.13 | 25.58 | 97.24 | 5.64 | 7.19 | 124.0 | 127.0 |
| Total | 1.91 | 0.1 | 31.94 | 106.4 | 14.41 | 8.04 | 75.0 | 79.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.1 | 0.11 | 61.44 | 127.49 | 9.39 | 13.2 |
| 2022 | 3.06 | 0.16 | 38.07 | 114.83 | 10.18 | 9.08 |
| 2023 | 0.57 | 0.03 | 6.96 | 106.64 | 6.99 | 1.79 |
| 2024 | 2.1 | 0.11 | 33.98 | 94.97 | 14.41 | 9.8 |
| 2025 | 2.67 | 0.14 | 31.41 | 98.34 | 5.18 | 8.75 |
| 2026 | 1.72 | 0.09 | 19.79 | 96.16 | 5.64 | 5.64 |
| IS | 1.91 | 0.1 | 35.19 | 110.98 | 14.41 | 8.49 |
| semiOS | 2.48 | 0.13 | 25.58 | 97.24 | 5.64 | 7.19 |
| Total | 1.91 | 0.1 | 31.94 | 106.4 | 14.41 | 8.04 |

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
  <Node type="add" in="DL3,X|DL2,Y|DL2,W|DL,W" out="s"/>
  <Node type="rolling_decay" in="s" window="108|135" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2048 · bitmeta · af-pure-cbd-1 select2 · set 1
- Title: Coinbase USD premium change (Coinbase close over Binance perp close, 6h mean, 24h change) both signs, + liq x1, decay 48|108
- Sentence: A day-on-day change in the price US buyers pay on Coinbase over the Binance perp shows fresh US demand or supply that the perp follows with a lag across the cross section.
- Params: `{"s.in": "P,Q", "sd.window": "108"}`
- Pool corr: 0.35781469345637484  ·  mine: 0.6858587918140829
- IR estimated from pnl curve: 0.1333

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 41.16 | 174.04 | 22.33 | 6.96 | 58.0 | 51.0 |
| semiOS | 2.87 | 0.15 | 34.2 | 176.24 | 10.53 | 5.36 | 158.0 | 120.0 |
| Total | 1.91 | 0.1 | 38.79 | 174.77 | 22.33 | 6.42 | 91.0 | 74.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.1 | 0.11 | 80.01 | 145.73 | 17.7 | 15.04 |
| 2022 | 3.82 | 0.2 | 55.23 | 185.99 | 5.61 | 8.14 |
| 2023 | 0.57 | 0.03 | 6.49 | 197.55 | 8.18 | 0.9 |
| 2024 | 1.15 | 0.06 | 22.85 | 166.88 | 21.89 | 3.75 |
| 2025 | 3.44 | 0.18 | 44.88 | 171.68 | 6.34 | 7.16 |
| 2026 | 1.53 | 0.08 | 23.26 | 180.81 | 9.68 | 3.52 |
| IS | 1.72 | 0.09 | 41.16 | 174.04 | 22.33 | 6.96 |
| semiOS | 2.87 | 0.15 | 34.2 | 176.24 | 10.53 | 5.36 |
| Total | 1.91 | 0.1 | 38.79 | 174.77 | 22.33 | 6.42 |

```xml
<Nodes>
  <Node type="load_data_resample" in="coinbase_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="div" in="cu,px" out="pr"/>
  <Node type="rolling_mean" in="pr" window="6" out="pm"/>
  <Node type="rolling_delta" in="pm" window="24" out="pd"/>
  <Node type="universe" in="pd" universeId="MinCap20MVol2M_NF10" out="pdu"/>
  <Node type="csznormalize" in="pdu" out="Cp"/>
  <Node type="fillna" in="Cp" value="0" out="P"/>
  <Node type="flip" in="P" out="PN"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="P,Q|PN,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="48|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2074 · bitmeta · af-pure-cbd-2 select3 · set 0 · SUBMITTED
- Title: sweep of idea 327 set 2
- Sentence: A day-on-day rise in the price US buyers pay on Coinbase over the Binance perp shows fresh US demand that the perp follows with a lag, so those coins are bought and the ones losing their premium are shorted.
- Params: `{"pm.window": "4", "sd.window": "108"}`
- Pool corr: 0.3120997155535896  ·  mine: 0.9859674577980309
- IR estimated from pnl curve: 0.1281

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 39.24 | 216.26 | 22.18 | 5.24 | 59.0 | 51.0 |
| semiOS | 2.87 | 0.15 | 28.6 | 221.34 | 8.94 | 3.58 | 162.0 | 114.0 |
| Total | 1.91 | 0.1 | 35.64 | 217.96 | 22.18 | 4.67 | 93.0 | 72.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.91 | 0.1 | 71.52 | 183.34 | 19.75 | 10.69 |
| 2022 | 4.2 | 0.22 | 58.81 | 233.29 | 5.0 | 6.91 |
| 2023 | 0.96 | 0.05 | 10.21 | 241.77 | 6.62 | 1.16 |
| 2024 | 0.76 | 0.04 | 16.3 | 206.69 | 21.35 | 2.16 |
| 2025 | 3.63 | 0.19 | 42.29 | 217.24 | 5.47 | 5.33 |
| 2026 | 1.15 | 0.06 | 14.71 | 225.46 | 8.94 | 1.79 |
| IS | 1.72 | 0.09 | 39.24 | 216.26 | 22.18 | 5.24 |
| semiOS | 2.87 | 0.15 | 28.6 | 221.34 | 8.94 | 3.58 |
| Total | 1.91 | 0.1 | 35.64 | 217.96 | 22.18 | 4.67 |

```xml
<Nodes>
  <Node type="load_data_resample" in="coinbase_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="div" in="cu,px" out="pr"/>
  <Node type="rolling_mean" in="pr" window="4|6|9" out="pm"/>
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
  <Node type="rolling_decay" in="PQ2" window="108|162|243" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2091 · bitmeta · af-pure-cbd-4 select3 · set 0
- Title: sweep of idea 330 set 2
- Sentence: Rising US prices on Coinbase over the Binance perp together with US takers buying a larger share of volume mark fresh US demand that the perp prices with a lag across the cross section.
- Params: `{"pm.window": "4", "sd.window": "72"}`
- Pool corr: 0.3245019296848999  ·  mine: 0.9123795334540618
- IR estimated from pnl curve: 0.1244

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 36.54 | 181.03 | 17.81 | 5.68 | 58.0 | 50.0 |
| semiOS | 2.29 | 0.12 | 17.92 | 182.13 | 6.2 | 2.7 | 161.0 | 127.0 |
| Total | 1.91 | 0.1 | 30.28 | 181.41 | 17.81 | 4.68 | 92.0 | 75.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.48 | 0.13 | 75.41 | 167.38 | 17.81 | 12.34 |
| 2022 | 4.39 | 0.23 | 52.16 | 187.76 | 6.57 | 7.61 |
| 2023 | 1.15 | 0.06 | 9.96 | 190.83 | 3.39 | 1.43 |
| 2024 | 0.38 | 0.02 | 8.41 | 178.2 | 15.05 | 1.29 |
| 2025 | 2.67 | 0.14 | 23.59 | 181.73 | 5.13 | 3.56 |
| 2026 | 1.34 | 0.07 | 12.17 | 182.55 | 4.69 | 1.83 |
| IS | 1.91 | 0.1 | 36.54 | 181.03 | 17.81 | 5.68 |
| semiOS | 2.29 | 0.12 | 17.92 | 182.13 | 6.2 | 2.7 |
| Total | 1.91 | 0.1 | 30.28 | 181.41 | 17.81 | 4.68 |

```xml
<Nodes>
  <Node type="load_data_resample" in="coinbase_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="div" in="cu,px" out="pr"/>
  <Node type="rolling_mean" in="pr" window="4|6|9" out="pm"/>
  <Node type="rolling_delta" in="pm" window="24" out="pd"/>
  <Node type="universe" in="pd" universeId="MinCap20MVol2M_NF10" out="pdu"/>
  <Node type="csznormalize" in="pdu" out="Cp"/>
  <Node type="fillna" in="Cp" value="0" out="P"/>
  <Node type="load_data_resample" in="coinbase_spot_usd_taker_buy_quote_asset_volume_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="tb"/>
  <Node type="load_data_resample" in="coinbase_spot_usd_quote_asset_volume_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="qv"/>
  <Node type="rolling_sum" in="tb" window="24" out="tbs"/>
  <Node type="rolling_sum" in="qv" window="24" out="qvs"/>
  <Node type="div" in="tbs,qvs" out="bs"/>
  <Node type="rolling_zscore" in="bs" window="168" out="bz"/>
  <Node type="universe" in="bz" universeId="MinCap20MVol2M_NF10" out="bzu"/>
  <Node type="csznormalize" in="bzu" out="Cb"/>
  <Node type="fillna" in="Cb" value="0" out="B"/>
  <Node type="add" in="P,B" out="PB"/>
  <Node type="add" in="P,P" out="P2"/>
  <Node type="add" in="P2,B" out="P2B"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="P2B,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="72|108|162" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2119 · bitmeta · af-pure-dhl-1 select2 · set 7 · SUBMITTED
- Title: Binance perp over Hyperliquid perp gap, level z168 or 24h change, both signs, + liq x1, decay 48|108
- Sentence: Hyperliquid perps are traded by on-chain leverage traders; when the Binance perp drifts rich or cheap to them against its own week, one venue is leading and the cross section follows.
- Params: `{"s.in": "HCN,Q", "sd.window": "108"}`
- Pool corr: 0.3203158700902985  ·  mine: 0.6249713427615171
- IR estimated from pnl curve: 0.1281

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 54.0 | 101.35 | 24.21 | 15.08 | 49.0 | 51.0 |
| semiOS | 2.48 | 0.13 | 57.26 | 134.82 | 14.07 | 11.66 | 151.0 | 158.0 |
| Total | 1.91 | 0.1 | 55.08 | 112.52 | 24.21 | 13.94 | 83.0 | 86.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.25 | 0.17 | 131.66 | 95.87 | 10.5 | 37.63 |
| 2022 | 1.53 | 0.08 | 30.46 | 107.43 | 15.53 | 7.77 |
| 2023 | 0.57 | 0.03 | 15.16 | 105.51 | 13.31 | 3.94 |
| 2024 | 1.34 | 0.07 | 39.12 | 96.66 | 24.21 | 11.09 |
| 2025 | 2.48 | 0.13 | 54.42 | 125.45 | 14.07 | 11.88 |
| 2026 | 2.29 | 0.12 | 59.67 | 144.2 | 8.16 | 11.34 |
| IS | 1.72 | 0.09 | 54.0 | 101.35 | 24.21 | 15.08 |
| semiOS | 2.48 | 0.13 | 57.26 | 134.82 | 14.07 | 11.66 |
| Total | 1.91 | 0.1 | 55.08 | 112.52 | 24.21 | 13.94 |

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
  <Node type="add" in="HL,Q|HLN,Q|HC,Q|HCN,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="48|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2124 · bitmeta · af-pure-dhl-2 select2 · set 4
- Title: Hyperliquid and BTCTurk gap legs flipped (level and 24h change pairs) + liq x1, decay 108|162
- Sentence: The Binance perp premium over Hyperliquid perps and over BTCTurk lira spot, in level or one-day change, marks venue-specific flow that closes back across the cross section.
- Params: `{"g.in": "HLN,HCN", "sd.window": "108"}`
- Pool corr: 0.4011739153491912  ·  mine: 0.3904433125529138

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.82 | 0.2 | 59.28 | 86.2 | 3.41 | 18.84 | 108.0 | 128.0 |
| semiOS | 1.91 | 0.1 | 21.1 | 91.02 | 9.53 | 6.33 | 130.0 | 130.0 |
| Total | 2.1 | 0.11 | 34.28 | 89.41 | 9.53 | 10.64 | 122.0 | 130.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 4.01 | 0.21 | 60.76 | 86.2 | 3.41 | 19.31 |
| 2025 | 1.53 | 0.08 | 17.64 | 88.46 | 9.53 | 5.46 |
| 2026 | 3.06 | 0.16 | 24.45 | 93.58 | 3.23 | 7.16 |
| IS | 3.82 | 0.2 | 59.28 | 86.2 | 3.41 | 18.84 |
| semiOS | 1.91 | 0.1 | 21.1 | 91.02 | 9.53 | 6.33 |
| Total | 2.1 | 0.11 | 34.28 | 89.41 | 9.53 | 10.64 |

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
  <Node type="load_data_resample" in="binance_usdm_usdt_btcturk_spot_try.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="Tr"/>
  <Node type="rolling_mean" in="Tr" window="6" out="Tm"/>
  <Node type="rolling_zscore" in="Tm" window="168" out="Tz"/>
  <Node type="universe" in="Tz" universeId="MinCap20MVol2M_NF10" out="Tzu"/>
  <Node type="csznormalize" in="Tzu" out="Tzc"/>
  <Node type="fillna" in="Tzc" value="0" out="TL"/>
  <Node type="flip" in="TL" out="TLN"/>
  <Node type="rolling_delta" in="Tm" window="24" out="Td"/>
  <Node type="universe" in="Td" universeId="MinCap20MVol2M_NF10" out="Tdu"/>
  <Node type="csznormalize" in="Tdu" out="Tdc"/>
  <Node type="fillna" in="Tdc" value="0" out="TC"/>
  <Node type="flip" in="TC" out="TCN"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="HLN,TCN|HCN,TCN|HLN,HCN|TLN,TCN" out="g"/>
  <Node type="universe" in="g" universeId="MinCap20MVol2M_NF10" out="gu"/>
  <Node type="csznormalize" in="gu" out="G"/>
  <Node type="add" in="G,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="108|162" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2125 · bitmeta · af-pure-dhl-2 select2 · set 5
- Title: Hyperliquid and BTCTurk gap legs flipped (level and 24h change pairs) + liq x1, decay 108|162
- Sentence: The Binance perp premium over Hyperliquid perps and over BTCTurk lira spot, in level or one-day change, marks venue-specific flow that closes back across the cross section.
- Params: `{"g.in": "HLN,HCN", "sd.window": "162"}`
- Pool corr: 0.3891310620861224  ·  mine: 0.3967036185389606

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 4.2 | 0.22 | 62.42 | 69.56 | 3.75 | 24.59 | 103.0 | 127.0 |
| semiOS | 1.72 | 0.09 | 16.3 | 74.66 | 9.27 | 6.02 | 123.0 | 121.0 |
| Total | 2.1 | 0.11 | 32.17 | 72.95 | 9.27 | 12.4 | 116.0 | 123.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 4.39 | 0.23 | 64.04 | 69.53 | 3.75 | 25.23 |
| 2025 | 1.72 | 0.09 | 18.44 | 72.3 | 9.27 | 6.99 |
| 2026 | 1.72 | 0.09 | 14.02 | 77.03 | 4.89 | 4.99 |
| IS | 4.2 | 0.22 | 62.42 | 69.56 | 3.75 | 24.59 |
| semiOS | 1.72 | 0.09 | 16.3 | 74.66 | 9.27 | 6.02 |
| Total | 2.1 | 0.11 | 32.17 | 72.95 | 9.27 | 12.4 |

**Risks:** semiOS much weaker than IS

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
  <Node type="load_data_resample" in="binance_usdm_usdt_btcturk_spot_try.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="Tr"/>
  <Node type="rolling_mean" in="Tr" window="6" out="Tm"/>
  <Node type="rolling_zscore" in="Tm" window="168" out="Tz"/>
  <Node type="universe" in="Tz" universeId="MinCap20MVol2M_NF10" out="Tzu"/>
  <Node type="csznormalize" in="Tzu" out="Tzc"/>
  <Node type="fillna" in="Tzc" value="0" out="TL"/>
  <Node type="flip" in="TL" out="TLN"/>
  <Node type="rolling_delta" in="Tm" window="24" out="Td"/>
  <Node type="universe" in="Td" universeId="MinCap20MVol2M_NF10" out="Tdu"/>
  <Node type="csznormalize" in="Tdu" out="Tdc"/>
  <Node type="fillna" in="Tdc" value="0" out="TC"/>
  <Node type="flip" in="TC" out="TCN"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="HLN,TCN|HCN,TCN|HLN,HCN|TLN,TCN" out="g"/>
  <Node type="universe" in="g" universeId="MinCap20MVol2M_NF10" out="gu"/>
  <Node type="csznormalize" in="gu" out="G"/>
  <Node type="add" in="G,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="108|162" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2132 · bitmeta · af-pure-dbyb-1 select2 · set 4
- Title: Binance perp over Bybit perp or Bybit spot gap, 24h change, both signs, + liq x1, decay 108|162 (the set-2119 recipe on Bybit)
- Sentence: A one-day change in the Binance perp premium over Bybit perps or Bybit spot marks venue-specific flow that the cross section prices with a lag, as it does against Hyperliquid perps.
- Params: `{"s.in": "SCN,Q", "sd.window": "108"}`
- Pool corr: 0.3917661363660016  ·  mine: 0.7903210569966893
- IR estimated from pnl curve: 0.1284

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.53 | 0.08 | 49.02 | 134.9 | 15.25 | 12.6 | 56.0 | 61.0 |
| semiOS | 2.87 | 0.15 | 54.9 | 150.21 | 12.57 | 10.12 | 154.0 | 162.0 |
| Total | 1.91 | 0.1 | 50.87 | 139.99 | 15.25 | 11.75 | 89.0 | 95.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.25 | 0.17 | 131.66 | 95.87 | 10.5 | 37.63 |
| 2022 | 1.53 | 0.08 | 27.38 | 157.68 | 11.21 | 4.76 |
| 2023 | -0.19 | -0.01 | -3.26 | 157.51 | 15.01 | -0.57 |
| 2024 | 1.53 | 0.08 | 39.77 | 128.44 | 15.25 | 8.48 |
| 2025 | 3.25 | 0.17 | 64.87 | 143.01 | 10.88 | 12.43 |
| 2026 | 1.91 | 0.1 | 44.78 | 157.42 | 12.57 | 7.79 |
| IS | 1.53 | 0.08 | 49.02 | 134.9 | 15.25 | 12.6 |
| semiOS | 2.87 | 0.15 | 54.9 | 150.21 | 12.57 | 10.12 |
| Total | 1.91 | 0.1 | 50.87 | 139.99 | 15.25 | 11.75 |

```xml
<Nodes>
  <Node type="load_data_resample" in="binance_usdm_usdt_bybit_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="Pr"/>
  <Node type="rolling_mean" in="Pr" window="6" out="Pm"/>
  <Node type="rolling_zscore" in="Pm" window="168" out="Pz"/>
  <Node type="universe" in="Pz" universeId="MinCap20MVol2M_NF10" out="Pzu"/>
  <Node type="csznormalize" in="Pzu" out="Pzc"/>
  <Node type="fillna" in="Pzc" value="0" out="PL"/>
  <Node type="flip" in="PL" out="PLN"/>
  <Node type="rolling_delta" in="Pm" window="24" out="Pd"/>
  <Node type="universe" in="Pd" universeId="MinCap20MVol2M_NF10" out="Pdu"/>
  <Node type="csznormalize" in="Pdu" out="Pdc"/>
  <Node type="fillna" in="Pdc" value="0" out="PC"/>
  <Node type="flip" in="PC" out="PCN"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_bybit_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="Sr"/>
  <Node type="rolling_mean" in="Sr" window="6" out="Sm"/>
  <Node type="rolling_zscore" in="Sm" window="168" out="Sz"/>
  <Node type="universe" in="Sz" universeId="MinCap20MVol2M_NF10" out="Szu"/>
  <Node type="csznormalize" in="Szu" out="Szc"/>
  <Node type="fillna" in="Szc" value="0" out="SL"/>
  <Node type="flip" in="SL" out="SLN"/>
  <Node type="rolling_delta" in="Sm" window="24" out="Sd"/>
  <Node type="universe" in="Sd" universeId="MinCap20MVol2M_NF10" out="Sdu"/>
  <Node type="csznormalize" in="Sdu" out="Sdc"/>
  <Node type="fillna" in="Sdc" value="0" out="SC"/>
  <Node type="flip" in="SC" out="SCN"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="PCN,Q|PC,Q|SCN,Q|SC,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="108|162" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2133 · bitmeta · af-pure-dbyb-1 select2 · set 5
- Title: Binance perp over Bybit perp or Bybit spot gap, 24h change, both signs, + liq x1, decay 108|162 (the set-2119 recipe on Bybit)
- Sentence: A one-day change in the Binance perp premium over Bybit perps or Bybit spot marks venue-specific flow that the cross section prices with a lag, as it does against Hyperliquid perps.
- Params: `{"s.in": "SCN,Q", "sd.window": "162"}`
- Pool corr: 0.4333042046808298  ·  mine: 0.7684034039973661
- IR estimated from pnl curve: 0.1314

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.53 | 0.08 | 44.31 | 108.43 | 13.43 | 14.06 | 54.0 | 60.0 |
| semiOS | 2.87 | 0.15 | 58.6 | 120.4 | 11.8 | 13.49 | 148.0 | 156.0 |
| Total | 1.91 | 0.1 | 48.99 | 112.41 | 13.43 | 13.85 | 85.0 | 92.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.48 | 0.13 | 99.32 | 73.85 | 13.43 | 36.85 |
| 2022 | 1.15 | 0.06 | 21.45 | 127.84 | 9.44 | 4.6 |
| 2023 | 0.38 | 0.02 | 5.47 | 129.47 | 10.34 | 1.16 |
| 2024 | 1.91 | 0.1 | 50.61 | 102.48 | 10.55 | 13.53 |
| 2025 | 3.25 | 0.17 | 65.14 | 112.73 | 8.42 | 15.83 |
| 2026 | 2.29 | 0.12 | 51.92 | 128.07 | 11.8 | 11.11 |
| IS | 1.53 | 0.08 | 44.31 | 108.43 | 13.43 | 14.06 |
| semiOS | 2.87 | 0.15 | 58.6 | 120.4 | 11.8 | 13.49 |
| Total | 1.91 | 0.1 | 48.99 | 112.41 | 13.43 | 13.85 |

```xml
<Nodes>
  <Node type="load_data_resample" in="binance_usdm_usdt_bybit_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="Pr"/>
  <Node type="rolling_mean" in="Pr" window="6" out="Pm"/>
  <Node type="rolling_zscore" in="Pm" window="168" out="Pz"/>
  <Node type="universe" in="Pz" universeId="MinCap20MVol2M_NF10" out="Pzu"/>
  <Node type="csznormalize" in="Pzu" out="Pzc"/>
  <Node type="fillna" in="Pzc" value="0" out="PL"/>
  <Node type="flip" in="PL" out="PLN"/>
  <Node type="rolling_delta" in="Pm" window="24" out="Pd"/>
  <Node type="universe" in="Pd" universeId="MinCap20MVol2M_NF10" out="Pdu"/>
  <Node type="csznormalize" in="Pdu" out="Pdc"/>
  <Node type="fillna" in="Pdc" value="0" out="PC"/>
  <Node type="flip" in="PC" out="PCN"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_bybit_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="Sr"/>
  <Node type="rolling_mean" in="Sr" window="6" out="Sm"/>
  <Node type="rolling_zscore" in="Sm" window="168" out="Sz"/>
  <Node type="universe" in="Sz" universeId="MinCap20MVol2M_NF10" out="Szu"/>
  <Node type="csznormalize" in="Szu" out="Szc"/>
  <Node type="fillna" in="Szc" value="0" out="SL"/>
  <Node type="flip" in="SL" out="SLN"/>
  <Node type="rolling_delta" in="Sm" window="24" out="Sd"/>
  <Node type="universe" in="Sd" universeId="MinCap20MVol2M_NF10" out="Sdu"/>
  <Node type="csznormalize" in="Sdu" out="Sdc"/>
  <Node type="fillna" in="Sdc" value="0" out="SC"/>
  <Node type="flip" in="SC" out="SCN"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="PCN,Q|PC,Q|SCN,Q|SC,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="108|162" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2136 · bitmeta · af-pure-dhl-3 select2 · set 0
- Title: Set 2125 (Hyperliquid gap level + change flipped + liq) decorrelated from 2119, liq at 1/2, 1/3, 1/4 and level-heavy mixes, decay 162|243
- Sentence: The Binance perp premium over Hyperliquid perps, both its weekly level and its one-day change, closes back across the cross section; a lighter liquidation leg keeps it apart from the change-only book.
- Params: `{"s.in": "G,Q", "sd.window": "162"}`
- Pool corr: 0.3891310620861224  ·  mine: 0.8764196497545071

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 4.2 | 0.22 | 62.42 | 69.56 | 3.75 | 24.59 | 103.0 | 127.0 |
| semiOS | 1.72 | 0.09 | 16.3 | 74.66 | 9.27 | 6.02 | 123.0 | 121.0 |
| Total | 2.1 | 0.11 | 32.17 | 72.95 | 9.27 | 12.4 | 116.0 | 123.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 4.39 | 0.23 | 64.04 | 69.53 | 3.75 | 25.23 |
| 2025 | 1.72 | 0.09 | 18.44 | 72.3 | 9.27 | 6.99 |
| 2026 | 1.72 | 0.09 | 14.02 | 77.03 | 4.89 | 4.99 |
| IS | 4.2 | 0.22 | 62.42 | 69.56 | 3.75 | 24.59 |
| semiOS | 1.72 | 0.09 | 16.3 | 74.66 | 9.27 | 6.02 |
| Total | 2.1 | 0.11 | 32.17 | 72.95 | 9.27 | 12.4 |

**Risks:** semiOS much weaker than IS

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
  <Node type="add" in="HLN,HCN" out="g"/>
  <Node type="universe" in="g" universeId="MinCap20MVol2M_NF10" out="gu"/>
  <Node type="csznormalize" in="gu" out="G"/>
  <Node type="add" in="G,G" out="G2"/>
  <Node type="add" in="G2,G" out="G3"/>
  <Node type="add" in="HLN,HLN" out="HL2"/>
  <Node type="add" in="HL2,HCN" out="gl"/>
  <Node type="universe" in="gl" universeId="MinCap20MVol2M_NF10" out="glu"/>
  <Node type="csznormalize" in="glu" out="GL"/>
  <Node type="add" in="GL,GL" out="GL2"/>
  <Node type="add" in="G,Q|G2,Q|G3,Q|GL,Q|GL2,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="162|243" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2184 · bitmeta · af-pure-dmix-6 select2 · set 0
- Title: Set 2154 recipe with the Hyperliquid level leg cut to 1/4 or 1/7 of the venue part (to leave 1009), plus liq at 1/3 or 1/4, decay 96|108|120
- Sentence: One-day changes in the Binance perp premium over small spot venues and Hyperliquid perps and in the Coinbase USD premium close back with a lag; a light weekly Hyperliquid premium and liquidation-reversal leg carry the recent years.
- Params: `{"s.in": "W1x2,Q", "sd.window": "96"}`
- Pool corr: 0.45168059586879744  ·  mine: 0.9920019929691155
- IR estimated from pnl curve: 0.1436

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 38.78 | 211.95 | 17.01 | 5.07 | 54.0 | 57.0 |
| semiOS | 2.29 | 0.12 | 18.83 | 126.8 | 6.02 | 4.08 | 129.0 | 126.0 |
| Total | 1.91 | 0.1 | 32.14 | 183.54 | 17.01 | 4.74 | 79.0 | 80.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.72 | 0.09 | 53.23 | 204.87 | 17.01 | 7.12 |
| 2022 | 4.2 | 0.22 | 61.38 | 225.57 | 6.45 | 7.46 |
| 2023 | 0.19 | 0.01 | 1.46 | 223.96 | 7.42 | 0.18 |
| 2024 | 2.1 | 0.11 | 39.17 | 193.2 | 8.61 | 5.55 |
| 2025 | 2.29 | 0.12 | 21.35 | 124.67 | 6.02 | 4.69 |
| 2026 | 2.1 | 0.11 | 16.26 | 128.96 | 2.63 | 3.45 |
| IS | 1.91 | 0.1 | 38.78 | 211.95 | 17.01 | 5.07 |
| semiOS | 2.29 | 0.12 | 18.83 | 126.8 | 6.02 | 4.08 |
| Total | 1.91 | 0.1 | 32.14 | 183.54 | 17.01 | 4.74 |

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
  <Node type="add" in="W1x2,Q|W1x3,Q|W2x2,Q|W2x3,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="96|108|120" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2185 · bitmeta · af-pure-dmix-6 select2 · set 1
- Title: Set 2154 recipe with the Hyperliquid level leg cut to 1/4 or 1/7 of the venue part (to leave 1009), plus liq at 1/3 or 1/4, decay 96|108|120
- Sentence: One-day changes in the Binance perp premium over small spot venues and Hyperliquid perps and in the Coinbase USD premium close back with a lag; a light weekly Hyperliquid premium and liquidation-reversal leg carry the recent years.
- Params: `{"s.in": "W1x2,Q", "sd.window": "108"}`
- Pool corr: 0.45500766564420525  ·  mine: 1.0
- IR estimated from pnl curve: 0.1376

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 35.22 | 205.91 | 16.23 | 4.73 | 54.0 | 56.0 |
| semiOS | 2.1 | 0.11 | 18.04 | 119.19 | 5.6 | 4.16 | 128.0 | 124.0 |
| Total | 1.91 | 0.1 | 29.52 | 176.97 | 16.23 | 4.54 | 78.0 | 79.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.34 | 0.07 | 39.45 | 201.46 | 16.23 | 5.36 |
| 2022 | 4.2 | 0.22 | 60.46 | 217.83 | 6.95 | 7.6 |
| 2023 | 0.19 | 0.01 | 1.95 | 216.69 | 7.72 | 0.25 |
| 2024 | 2.1 | 0.11 | 39.19 | 187.46 | 9.2 | 5.73 |
| 2025 | 2.1 | 0.11 | 20.52 | 117.12 | 5.6 | 4.8 |
| 2026 | 2.1 | 0.11 | 15.53 | 121.27 | 3.16 | 3.51 |
| IS | 1.91 | 0.1 | 35.22 | 205.91 | 16.23 | 4.73 |
| semiOS | 2.1 | 0.11 | 18.04 | 119.19 | 5.6 | 4.16 |
| Total | 1.91 | 0.1 | 29.52 | 176.97 | 16.23 | 4.54 |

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
  <Node type="add" in="W1x2,Q|W1x3,Q|W2x2,Q|W2x3,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="96|108|120" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2187 · bitmeta · af-pure-dmix-6 select2 · set 3
- Title: Set 2154 recipe with the Hyperliquid level leg cut to 1/4 or 1/7 of the venue part (to leave 1009), plus liq at 1/3 or 1/4, decay 96|108|120
- Sentence: One-day changes in the Binance perp premium over small spot venues and Hyperliquid perps and in the Coinbase USD premium close back with a lag; a light weekly Hyperliquid premium and liquidation-reversal leg carry the recent years.
- Params: `{"s.in": "W1x3,Q", "sd.window": "96"}`
- Pool corr: 0.46070991678817635  ·  mine: 0.9854249458353183
- IR estimated from pnl curve: 0.1417

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 36.83 | 218.57 | 19.04 | 4.64 | 55.0 | 57.0 |
| semiOS | 2.1 | 0.11 | 17.34 | 127.02 | 6.09 | 3.75 | 129.0 | 125.0 |
| Total | 1.91 | 0.1 | 30.35 | 188.02 | 19.04 | 4.34 | 79.0 | 79.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.53 | 0.08 | 43.61 | 212.36 | 19.04 | 5.63 |
| 2022 | 4.39 | 0.23 | 64.68 | 234.32 | 5.73 | 7.56 |
| 2023 | 0.0 | 0.0 | 0.01 | 227.92 | 8.14 | 0.0 |
| 2024 | 2.1 | 0.11 | 39.12 | 199.46 | 9.03 | 5.37 |
| 2025 | 2.1 | 0.11 | 19.52 | 124.79 | 6.09 | 4.29 |
| 2026 | 2.1 | 0.11 | 15.14 | 129.27 | 2.29 | 3.21 |
| IS | 1.91 | 0.1 | 36.83 | 218.57 | 19.04 | 4.64 |
| semiOS | 2.1 | 0.11 | 17.34 | 127.02 | 6.09 | 3.75 |
| Total | 1.91 | 0.1 | 30.35 | 188.02 | 19.04 | 4.34 |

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
  <Node type="add" in="W1x2,Q|W1x3,Q|W2x2,Q|W2x3,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="96|108|120" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2190 · bitmeta · af-pure-dmix-6 select2 · set 6
- Title: Set 2154 recipe with the Hyperliquid level leg cut to 1/4 or 1/7 of the venue part (to leave 1009), plus liq at 1/3 or 1/4, decay 96|108|120
- Sentence: One-day changes in the Binance perp premium over small spot venues and Hyperliquid perps and in the Coinbase USD premium close back with a lag; a light weekly Hyperliquid premium and liquidation-reversal leg carry the recent years.
- Params: `{"s.in": "W2x2,Q", "sd.window": "96"}`
- Pool corr: 0.3969759659816526  ·  mine: 0.9512453467884457
- IR estimated from pnl curve: 0.1457

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 38.7 | 212.9 | 17.01 | 5.04 | 54.0 | 57.0 |
| semiOS | 2.29 | 0.12 | 19.79 | 153.79 | 5.23 | 3.54 | 129.0 | 127.0 |
| Total | 1.91 | 0.1 | 32.39 | 193.17 | 17.01 | 4.54 | 79.0 | 80.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.72 | 0.09 | 53.23 | 204.87 | 17.01 | 7.12 |
| 2022 | 4.2 | 0.22 | 61.38 | 225.57 | 6.45 | 7.46 |
| 2023 | 0.19 | 0.01 | 1.46 | 223.96 | 7.42 | 0.18 |
| 2024 | 2.1 | 0.11 | 38.74 | 197.04 | 8.61 | 5.39 |
| 2025 | 2.67 | 0.14 | 27.02 | 151.55 | 5.23 | 4.88 |
| 2026 | 1.53 | 0.08 | 12.53 | 156.05 | 2.94 | 2.2 |
| IS | 1.91 | 0.1 | 38.7 | 212.9 | 17.01 | 5.04 |
| semiOS | 2.29 | 0.12 | 19.79 | 153.79 | 5.23 | 3.54 |
| Total | 1.91 | 0.1 | 32.39 | 193.17 | 17.01 | 4.54 |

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
  <Node type="add" in="W1x2,Q|W1x3,Q|W2x2,Q|W2x3,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="96|108|120" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2191 · bitmeta · af-pure-dmix-6 select2 · set 7 · SUBMITTED
- Title: Set 2154 recipe with the Hyperliquid level leg cut to 1/4 or 1/7 of the venue part (to leave 1009), plus liq at 1/3 or 1/4, decay 96|108|120
- Sentence: One-day changes in the Binance perp premium over small spot venues and Hyperliquid perps and in the Coinbase USD premium close back with a lag; a light weekly Hyperliquid premium and liquidation-reversal leg carry the recent years.
- Params: `{"s.in": "W2x2,Q", "sd.window": "108"}`
- Pool corr: 0.40637743296667767  ·  mine: 0.9635273692540123
- IR estimated from pnl curve: 0.1406

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 35.14 | 206.81 | 16.23 | 4.69 | 54.0 | 56.0 |
| semiOS | 2.29 | 0.12 | 19.6 | 145.26 | 5.01 | 3.72 | 128.0 | 125.0 |
| Total | 1.91 | 0.1 | 29.97 | 186.27 | 16.23 | 4.37 | 78.0 | 79.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.34 | 0.07 | 39.45 | 201.46 | 16.23 | 5.36 |
| 2022 | 4.2 | 0.22 | 60.46 | 217.83 | 6.95 | 7.6 |
| 2023 | 0.19 | 0.01 | 1.95 | 216.69 | 7.72 | 0.25 |
| 2024 | 2.1 | 0.11 | 38.76 | 191.11 | 9.2 | 5.56 |
| 2025 | 2.67 | 0.14 | 26.67 | 143.03 | 5.01 | 5.11 |
| 2026 | 1.53 | 0.08 | 12.5 | 147.51 | 3.63 | 2.32 |
| IS | 1.91 | 0.1 | 35.14 | 206.81 | 16.23 | 4.69 |
| semiOS | 2.29 | 0.12 | 19.6 | 145.26 | 5.01 | 3.72 |
| Total | 1.91 | 0.1 | 29.97 | 186.27 | 16.23 | 4.37 |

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
  <Node type="add" in="W1x2,Q|W1x3,Q|W2x2,Q|W2x3,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="96|108|120" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2204 · bitmeta · af-pure-dmix-7 select2 · set 8
- Title: Intraday changes (2h mean, 6h change) of the Hyperliquid perp gap (flipped) and the Coinbase USD premium, + liq at 1/2 or 1/3, decay 48|72|108
- Sentence: Within-day moves of the Binance perp against Hyperliquid perps and of the Coinbase USD premium mark fresh venue-specific flow that the cross section absorbs over the next days.
- Params: `{"s.in": "HCN,Q", "sd.window": "108"}`
- Pool corr: 0.38523538983816896  ·  mine: 0.8205167662326931
- IR estimated from pnl curve: 0.1297

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 54.44 | 101.78 | 24.21 | 15.16 | 49.0 | 50.0 |
| semiOS | 2.48 | 0.13 | 63.06 | 175.78 | 17.76 | 9.86 | 152.0 | 160.0 |
| Total | 1.91 | 0.1 | 57.24 | 126.47 | 24.21 | 13.37 | 84.0 | 87.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.25 | 0.17 | 131.66 | 95.87 | 10.5 | 37.63 |
| 2022 | 1.53 | 0.08 | 30.46 | 107.43 | 15.53 | 7.77 |
| 2023 | 0.57 | 0.03 | 15.16 | 105.51 | 13.31 | 3.94 |
| 2024 | 1.34 | 0.07 | 40.38 | 98.43 | 24.21 | 11.24 |
| 2025 | 2.67 | 0.14 | 57.9 | 157.06 | 11.39 | 10.1 |
| 2026 | 2.29 | 0.12 | 67.89 | 194.52 | 17.76 | 9.56 |
| IS | 1.72 | 0.09 | 54.44 | 101.78 | 24.21 | 15.16 |
| semiOS | 2.48 | 0.13 | 63.06 | 175.78 | 17.76 | 9.86 |
| Total | 1.91 | 0.1 | 57.24 | 126.47 | 24.21 | 13.37 |

```xml
<Nodes>
  <Node type="load_data_resample" in="binance_usdm_usdt_hyperliquid_usdm_usdc.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="Hr"/>
  <Node type="rolling_mean" in="Hr" window="2" out="Hm"/>
  <Node type="rolling_delta" in="Hm" window="6" out="Hd"/>
  <Node type="universe" in="Hd" universeId="MinCap20MVol2M_NF10" out="Hdu"/>
  <Node type="csznormalize" in="Hdu" out="Hdc"/>
  <Node type="fillna" in="Hdc" value="0" out="HC"/>
  <Node type="flip" in="HC" out="HCN"/>
  <Node type="load_data_resample" in="coinbase_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="div" in="cu,px" out="pr"/>
  <Node type="rolling_mean" in="pr" window="2" out="pm"/>
  <Node type="rolling_delta" in="pm" window="6" out="pd"/>
  <Node type="universe" in="pd" universeId="MinCap20MVol2M_NF10" out="pdu"/>
  <Node type="csznormalize" in="pdu" out="Cp"/>
  <Node type="fillna" in="Cp" value="0" out="P"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="HCN,P" out="hp"/>
  <Node type="universe" in="hp" universeId="MinCap20MVol2M_NF10" out="hpu"/>
  <Node type="csznormalize" in="hpu" out="HP"/>
  <Node type="add" in="HP,HP" out="HP2"/>
  <Node type="add" in="HP,Q|HP2,Q|HCN,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="48|72|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2212 · bitmeta · af-pure-dbyb-2 select2 · set 7
- Title: Binance perp over Bybit and OKX spot gap, intraday change (2h mean, 6h change) flipped, + liq at 1/2 or 1/3, decay 72|108|162
- Sentence: A within-day jump of the Binance perp over the large spot venues Bybit and OKX is leverage running ahead of spot, which closes back over the next days.
- Params: `{"s.in": "SCN,Q", "sd.window": "108"}`
- Pool corr: 0.37771890256318374  ·  mine: 0.906708600554394
- IR estimated from pnl curve: 0.1307

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 52.12 | 188.96 | 21.41 | 11.95 | 58.0 | 63.0 |
| semiOS | 2.48 | 0.13 | 57.7 | 207.69 | 16.94 | 7.75 | 167.0 | 169.0 |
| Total | 1.91 | 0.1 | 53.91 | 195.19 | 21.41 | 10.54 | 94.0 | 98.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.25 | 0.17 | 131.66 | 95.87 | 10.5 | 37.63 |
| 2022 | 1.53 | 0.08 | 29.82 | 209.68 | 12.19 | 3.9 |
| 2023 | 0.96 | 0.05 | 18.49 | 273.25 | 11.24 | 1.85 |
| 2024 | 0.96 | 0.05 | 28.46 | 176.95 | 21.41 | 4.41 |
| 2025 | 2.87 | 0.15 | 60.75 | 185.4 | 9.95 | 8.98 |
| 2026 | 2.1 | 0.11 | 54.28 | 230.0 | 16.94 | 6.47 |
| IS | 1.72 | 0.09 | 52.12 | 188.96 | 21.41 | 11.95 |
| semiOS | 2.48 | 0.13 | 57.7 | 207.69 | 16.94 | 7.75 |
| Total | 1.91 | 0.1 | 53.91 | 195.19 | 21.41 | 10.54 |

```xml
<Nodes>
  <Node type="load_data_resample" in="binance_usdm_usdt_bybit_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="Sr"/>
  <Node type="rolling_mean" in="Sr" window="2" out="Sm"/>
  <Node type="rolling_delta" in="Sm" window="6" out="Sd"/>
  <Node type="universe" in="Sd" universeId="MinCap20MVol2M_NF10" out="Sdu"/>
  <Node type="csznormalize" in="Sdu" out="Sdc"/>
  <Node type="fillna" in="Sdc" value="0" out="SC"/>
  <Node type="flip" in="SC" out="SCN"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_okx_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="Or"/>
  <Node type="rolling_mean" in="Or" window="2" out="Om"/>
  <Node type="rolling_delta" in="Om" window="6" out="Od"/>
  <Node type="universe" in="Od" universeId="MinCap20MVol2M_NF10" out="Odu"/>
  <Node type="csznormalize" in="Odu" out="Odc"/>
  <Node type="fillna" in="Odc" value="0" out="OC"/>
  <Node type="flip" in="OC" out="OCN"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="SCN,OCN" out="so"/>
  <Node type="universe" in="so" universeId="MinCap20MVol2M_NF10" out="sou"/>
  <Node type="csznormalize" in="sou" out="SO"/>
  <Node type="add" in="SO,SO" out="SO2"/>
  <Node type="add" in="SO,Q|SO2,Q|SCN,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="72|108|162" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2213 · bitmeta · af-pure-dbyb-2 select2 · set 8
- Title: Binance perp over Bybit and OKX spot gap, intraday change (2h mean, 6h change) flipped, + liq at 1/2 or 1/3, decay 72|108|162
- Sentence: A within-day jump of the Binance perp over the large spot venues Bybit and OKX is leverage running ahead of spot, which closes back over the next days.
- Params: `{"s.in": "SCN,Q", "sd.window": "162"}`
- Pool corr: 0.42016525179534964  ·  mine: 0.8546323999622457
- IR estimated from pnl curve: 0.1318

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.53 | 0.08 | 45.93 | 146.66 | 18.28 | 12.94 | 55.0 | 61.0 |
| semiOS | 2.67 | 0.14 | 60.59 | 157.08 | 16.59 | 10.72 | 156.0 | 162.0 |
| Total | 1.91 | 0.1 | 50.77 | 150.12 | 18.28 | 12.19 | 89.0 | 95.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.48 | 0.13 | 99.32 | 73.85 | 13.43 | 36.85 |
| 2022 | 1.34 | 0.07 | 25.02 | 162.36 | 12.01 | 4.22 |
| 2023 | 0.96 | 0.05 | 16.8 | 213.85 | 12.62 | 2.15 |
| 2024 | 1.72 | 0.09 | 42.64 | 136.48 | 18.28 | 8.56 |
| 2025 | 2.87 | 0.15 | 60.56 | 138.76 | 9.28 | 11.96 |
| 2026 | 2.29 | 0.12 | 60.26 | 175.41 | 16.59 | 9.41 |
| IS | 1.53 | 0.08 | 45.93 | 146.66 | 18.28 | 12.94 |
| semiOS | 2.67 | 0.14 | 60.59 | 157.08 | 16.59 | 10.72 |
| Total | 1.91 | 0.1 | 50.77 | 150.12 | 18.28 | 12.19 |

```xml
<Nodes>
  <Node type="load_data_resample" in="binance_usdm_usdt_bybit_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="Sr"/>
  <Node type="rolling_mean" in="Sr" window="2" out="Sm"/>
  <Node type="rolling_delta" in="Sm" window="6" out="Sd"/>
  <Node type="universe" in="Sd" universeId="MinCap20MVol2M_NF10" out="Sdu"/>
  <Node type="csznormalize" in="Sdu" out="Sdc"/>
  <Node type="fillna" in="Sdc" value="0" out="SC"/>
  <Node type="flip" in="SC" out="SCN"/>
  <Node type="load_data_resample" in="binance_usdm_usdt_okx_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="Or"/>
  <Node type="rolling_mean" in="Or" window="2" out="Om"/>
  <Node type="rolling_delta" in="Om" window="6" out="Od"/>
  <Node type="universe" in="Od" universeId="MinCap20MVol2M_NF10" out="Odu"/>
  <Node type="csznormalize" in="Odu" out="Odc"/>
  <Node type="fillna" in="Odc" value="0" out="OC"/>
  <Node type="flip" in="OC" out="OCN"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="SCN,OCN" out="so"/>
  <Node type="universe" in="so" universeId="MinCap20MVol2M_NF10" out="sou"/>
  <Node type="csznormalize" in="sou" out="SO"/>
  <Node type="add" in="SO,SO" out="SO2"/>
  <Node type="add" in="SO,Q|SO2,Q|SCN,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="72|108|162" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2214 · bitmeta · af-pure-cbd-5 select2 · set 0
- Title: Coinbase USD premium intraday change (2h mean, 6h change) + liq at 1/2 or 1/3, decay 72|108|162
- Sentence: A within-day rise in the price US buyers pay on Coinbase over the Binance perp is fresh US demand that the perp prices over the next days.
- Params: `{"s.in": "P,Q", "sd.window": "72"}`
- Pool corr: 0.37950531625103734  ·  mine: 0.8936606081139365

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 59.38 | 379.4 | 19.48 | 5.1 | 60.0 | 51.0 |
| semiOS | 3.25 | 0.17 | 62.48 | 391.1 | 13.02 | 4.38 | 165.0 | 118.0 |
| Total | 2.48 | 0.13 | 60.36 | 383.29 | 19.48 | 4.86 | 95.0 | 73.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.63 | 0.19 | 133.94 | 274.36 | 10.05 | 13.38 |
| 2022 | 2.1 | 0.11 | 34.84 | 372.5 | 13.43 | 2.56 |
| 2023 | 2.48 | 0.13 | 36.66 | 523.41 | 7.99 | 1.92 |
| 2024 | 1.34 | 0.07 | 32.14 | 347.25 | 19.48 | 2.54 |
| 2025 | 3.44 | 0.18 | 59.65 | 362.86 | 8.13 | 4.5 |
| 2026 | 3.06 | 0.16 | 64.93 | 419.38 | 13.02 | 4.24 |
| IS | 2.29 | 0.12 | 59.38 | 379.4 | 19.48 | 5.1 |
| semiOS | 3.25 | 0.17 | 62.48 | 391.1 | 13.02 | 4.38 |
| Total | 2.48 | 0.13 | 60.36 | 383.29 | 19.48 | 4.86 |

```xml
<Nodes>
  <Node type="load_data_resample" in="coinbase_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="div" in="cu,px" out="pr"/>
  <Node type="rolling_mean" in="pr" window="2" out="pm"/>
  <Node type="rolling_delta" in="pm" window="6" out="pd"/>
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
  <Node type="add" in="P,Q|P2,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="72|108|162" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2215 · bitmeta · af-pure-cbd-5 select2 · set 1
- Title: Coinbase USD premium intraday change (2h mean, 6h change) + liq at 1/2 or 1/3, decay 72|108|162
- Sentence: A within-day rise in the price US buyers pay on Coinbase over the Binance perp is fresh US demand that the perp prices over the next days.
- Params: `{"s.in": "P,Q", "sd.window": "108"}`
- Pool corr: 0.41363310156553945  ·  mine: 0.8578662301317821

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 56.53 | 306.38 | 17.43 | 6.16 | 59.0 | 51.0 |
| semiOS | 3.25 | 0.17 | 65.26 | 311.24 | 14.41 | 5.76 | 161.0 | 115.0 |
| Total | 2.29 | 0.12 | 59.4 | 307.99 | 17.43 | 6.03 | 93.0 | 72.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.25 | 0.17 | 123.77 | 214.5 | 8.29 | 15.81 |
| 2022 | 1.91 | 0.1 | 32.33 | 300.01 | 13.22 | 2.95 |
| 2023 | 1.91 | 0.1 | 30.27 | 438.24 | 9.57 | 1.89 |
| 2024 | 1.53 | 0.08 | 39.91 | 272.68 | 17.43 | 4.01 |
| 2025 | 3.44 | 0.18 | 62.56 | 285.75 | 6.96 | 6.0 |
| 2026 | 3.06 | 0.16 | 67.58 | 336.77 | 14.41 | 5.5 |
| IS | 2.1 | 0.11 | 56.53 | 306.38 | 17.43 | 6.16 |
| semiOS | 3.25 | 0.17 | 65.26 | 311.24 | 14.41 | 5.76 |
| Total | 2.29 | 0.12 | 59.4 | 307.99 | 17.43 | 6.03 |

```xml
<Nodes>
  <Node type="load_data_resample" in="coinbase_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="div" in="cu,px" out="pr"/>
  <Node type="rolling_mean" in="pr" window="2" out="pm"/>
  <Node type="rolling_delta" in="pm" window="6" out="pd"/>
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
  <Node type="add" in="P,Q|P2,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="72|108|162" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2216 · bitmeta · af-pure-cbd-5 select2 · set 2
- Title: Coinbase USD premium intraday change (2h mean, 6h change) + liq at 1/2 or 1/3, decay 72|108|162
- Sentence: A within-day rise in the price US buyers pay on Coinbase over the Binance perp is fresh US demand that the perp prices over the next days.
- Params: `{"s.in": "P,Q", "sd.window": "162"}`
- Pool corr: 0.44557418896485784  ·  mine: 0.8255726947501935

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 48.8 | 244.71 | 15.42 | 6.66 | 57.0 | 50.0 |
| semiOS | 3.25 | 0.17 | 65.46 | 244.06 | 14.35 | 7.38 | 157.0 | 111.0 |
| Total | 2.1 | 0.11 | 54.33 | 244.48 | 15.42 | 6.9 | 90.0 | 71.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.29 | 0.12 | 89.45 | 167.67 | 13.97 | 14.62 |
| 2022 | 1.72 | 0.09 | 29.09 | 239.59 | 12.52 | 3.33 |
| 2023 | 1.53 | 0.08 | 23.82 | 360.84 | 11.81 | 1.81 |
| 2024 | 2.1 | 0.11 | 53.08 | 210.65 | 15.42 | 6.9 |
| 2025 | 3.44 | 0.18 | 62.72 | 221.34 | 7.5 | 7.76 |
| 2026 | 2.87 | 0.15 | 67.82 | 266.81 | 14.35 | 6.96 |
| IS | 1.91 | 0.1 | 48.8 | 244.71 | 15.42 | 6.66 |
| semiOS | 3.25 | 0.17 | 65.46 | 244.06 | 14.35 | 7.38 |
| Total | 2.1 | 0.11 | 54.33 | 244.48 | 15.42 | 6.9 |

```xml
<Nodes>
  <Node type="load_data_resample" in="coinbase_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="div" in="cu,px" out="pr"/>
  <Node type="rolling_mean" in="pr" window="2" out="pm"/>
  <Node type="rolling_delta" in="pm" window="6" out="pd"/>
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
  <Node type="add" in="P,Q|P2,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="72|108|162" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2217 · bitmeta · af-pure-cbd-5 select2 · set 3
- Title: Coinbase USD premium intraday change (2h mean, 6h change) + liq at 1/2 or 1/3, decay 72|108|162
- Sentence: A within-day rise in the price US buyers pay on Coinbase over the Binance perp is fresh US demand that the perp prices over the next days.
- Params: `{"s.in": "P2,Q", "sd.window": "72"}`
- Pool corr: 0.3461405189043767  ·  mine: 0.8853846860320452

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 59.0 | 502.16 | 15.92 | 3.67 | 61.0 | 50.0 |
| semiOS | 3.63 | 0.19 | 56.46 | 513.09 | 10.05 | 3.02 | 168.0 | 114.0 |
| Total | 2.67 | 0.14 | 58.11 | 505.81 | 15.92 | 3.45 | 97.0 | 72.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.63 | 0.19 | 131.24 | 382.89 | 11.71 | 9.39 |
| 2022 | 2.29 | 0.12 | 33.67 | 509.75 | 13.22 | 1.81 |
| 2023 | 3.25 | 0.17 | 41.63 | 646.29 | 4.73 | 1.76 |
| 2024 | 1.34 | 0.07 | 29.49 | 469.7 | 15.92 | 1.72 |
| 2025 | 3.82 | 0.2 | 56.24 | 486.17 | 5.77 | 3.17 |
| 2026 | 3.44 | 0.18 | 56.36 | 540.06 | 10.05 | 2.86 |
| IS | 2.48 | 0.13 | 59.0 | 502.16 | 15.92 | 3.67 |
| semiOS | 3.63 | 0.19 | 56.46 | 513.09 | 10.05 | 3.02 |
| Total | 2.67 | 0.14 | 58.11 | 505.81 | 15.92 | 3.45 |

```xml
<Nodes>
  <Node type="load_data_resample" in="coinbase_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="div" in="cu,px" out="pr"/>
  <Node type="rolling_mean" in="pr" window="2" out="pm"/>
  <Node type="rolling_delta" in="pm" window="6" out="pd"/>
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
  <Node type="add" in="P,Q|P2,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="72|108|162" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2218 · bitmeta · af-pure-cbd-5 select2 · set 4
- Title: Coinbase USD premium intraday change (2h mean, 6h change) + liq at 1/2 or 1/3, decay 72|108|162
- Sentence: A within-day rise in the price US buyers pay on Coinbase over the Binance perp is fresh US demand that the perp prices over the next days.
- Params: `{"s.in": "P2,Q", "sd.window": "108"}`
- Pool corr: 0.400032698535657  ·  mine: 0.832583288752715

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 56.42 | 421.32 | 13.91 | 4.27 | 60.0 | 50.0 |
| semiOS | 3.82 | 0.2 | 58.44 | 424.8 | 11.29 | 3.79 | 165.0 | 107.0 |
| Total | 2.48 | 0.13 | 57.06 | 422.48 | 13.91 | 4.11 | 95.0 | 69.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.25 | 0.17 | 121.42 | 311.9 | 8.88 | 10.67 |
| 2022 | 2.1 | 0.11 | 31.54 | 427.83 | 13.55 | 2.02 |
| 2023 | 2.67 | 0.14 | 35.36 | 562.46 | 6.55 | 1.72 |
| 2024 | 1.72 | 0.09 | 37.49 | 383.05 | 13.91 | 2.68 |
| 2025 | 4.01 | 0.21 | 59.5 | 398.53 | 5.28 | 4.09 |
| 2026 | 3.25 | 0.17 | 57.06 | 451.11 | 11.29 | 3.47 |
| IS | 2.29 | 0.12 | 56.42 | 421.32 | 13.91 | 4.27 |
| semiOS | 3.82 | 0.2 | 58.44 | 424.8 | 11.29 | 3.79 |
| Total | 2.48 | 0.13 | 57.06 | 422.48 | 13.91 | 4.11 |

```xml
<Nodes>
  <Node type="load_data_resample" in="coinbase_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="div" in="cu,px" out="pr"/>
  <Node type="rolling_mean" in="pr" window="2" out="pm"/>
  <Node type="rolling_delta" in="pm" window="6" out="pd"/>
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
  <Node type="add" in="P,Q|P2,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="72|108|162" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2219 · bitmeta · af-pure-cbd-5 select2 · set 5
- Title: Coinbase USD premium intraday change (2h mean, 6h change) + liq at 1/2 or 1/3, decay 72|108|162
- Sentence: A within-day rise in the price US buyers pay on Coinbase over the Binance perp is fresh US demand that the perp prices over the next days.
- Params: `{"s.in": "P2,Q", "sd.window": "162"}`
- Pool corr: 0.4456816471466067  ·  mine: 0.7938904437828352

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 48.64 | 348.03 | 13.15 | 4.46 | 59.0 | 50.0 |
| semiOS | 3.63 | 0.19 | 58.59 | 345.4 | 11.76 | 4.69 | 160.0 | 106.0 |
| Total | 2.29 | 0.12 | 51.94 | 347.14 | 13.15 | 4.53 | 93.0 | 68.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.29 | 0.12 | 86.22 | 251.49 | 13.15 | 9.39 |
| 2022 | 1.91 | 0.1 | 30.08 | 353.93 | 12.95 | 2.33 |
| 2023 | 2.1 | 0.11 | 27.53 | 480.86 | 9.0 | 1.57 |
| 2024 | 2.1 | 0.11 | 50.96 | 305.75 | 12.12 | 4.57 |
| 2025 | 3.82 | 0.2 | 60.42 | 320.06 | 6.1 | 5.17 |
| 2026 | 3.06 | 0.16 | 56.43 | 370.78 | 11.76 | 4.17 |
| IS | 1.91 | 0.1 | 48.64 | 348.03 | 13.15 | 4.46 |
| semiOS | 3.63 | 0.19 | 58.59 | 345.4 | 11.76 | 4.69 |
| Total | 2.29 | 0.12 | 51.94 | 347.14 | 13.15 | 4.53 |

```xml
<Nodes>
  <Node type="load_data_resample" in="coinbase_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="div" in="cu,px" out="pr"/>
  <Node type="rolling_mean" in="pr" window="2" out="pm"/>
  <Node type="rolling_delta" in="pm" window="6" out="pd"/>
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
  <Node type="add" in="P,Q|P2,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="72|108|162" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2221 · bitmeta · af-pure-cbd-6 select2 · set 1
- Title: Coinbase USD premium intraday change (2h mean, 6h change) with liq cut to 1/4, 1/5 or none, decay 72|108|162
- Sentence: A within-day rise in the price US buyers pay on Coinbase over the Binance perp is fresh US demand that the perp prices over the next days; a thin liquidation leg only smooths the book.
- Params: `{"sd.in": "PQ3", "sd.window": "108"}`
- Pool corr: 0.3858125461126532  ·  mine: 0.9235728247758495

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 55.85 | 494.28 | 13.83 | 3.5 | 61.0 | 50.0 |
| semiOS | 4.01 | 0.21 | 54.18 | 493.62 | 10.05 | 3.03 | 167.0 | 106.0 |
| Total | 2.67 | 0.14 | 55.26 | 494.08 | 13.83 | 3.34 | 96.0 | 68.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 119.26 | 380.7 | 9.43 | 8.58 |
| 2022 | 2.1 | 0.11 | 31.02 | 513.38 | 13.83 | 1.66 |
| 2023 | 3.06 | 0.16 | 37.95 | 627.43 | 4.89 | 1.66 |
| 2024 | 1.72 | 0.09 | 35.25 | 455.66 | 11.8 | 2.12 |
| 2025 | 4.2 | 0.22 | 57.22 | 470.84 | 4.15 | 3.33 |
| 2026 | 3.44 | 0.18 | 50.84 | 516.45 | 10.05 | 2.7 |
| IS | 2.29 | 0.12 | 55.85 | 494.28 | 13.83 | 3.5 |
| semiOS | 4.01 | 0.21 | 54.18 | 493.62 | 10.05 | 3.03 |
| Total | 2.67 | 0.14 | 55.26 | 494.08 | 13.83 | 3.34 |

```xml
<Nodes>
  <Node type="load_data_resample" in="coinbase_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="div" in="cu,px" out="pr"/>
  <Node type="rolling_mean" in="pr" window="2" out="pm"/>
  <Node type="rolling_delta" in="pm" window="6" out="pd"/>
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
  <Node type="add" in="P2,P2" out="P4"/>
  <Node type="add" in="P3,Q" out="PQ3"/>
  <Node type="add" in="P4,Q" out="PQ4"/>
  <Node type="rolling_decay" in="PQ3|PQ4|P" window="72|108|162" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2222 · bitmeta · af-pure-cbd-6 select2 · set 2
- Title: Coinbase USD premium intraday change (2h mean, 6h change) with liq cut to 1/4, 1/5 or none, decay 72|108|162
- Sentence: A within-day rise in the price US buyers pay on Coinbase over the Binance perp is fresh US demand that the perp prices over the next days; a thin liquidation leg only smooths the book.
- Params: `{"sd.in": "PQ3", "sd.window": "162"}`
- Pool corr: 0.4377191134511479  ·  mine: 0.882705559090864

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 49.55 | 416.82 | 13.14 | 3.7 | 60.0 | 49.0 |
| semiOS | 3.82 | 0.2 | 54.22 | 410.2 | 10.31 | 3.65 | 162.0 | 106.0 |
| Total | 2.48 | 0.13 | 51.09 | 414.61 | 13.14 | 3.68 | 94.0 | 68.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.48 | 0.13 | 88.47 | 314.14 | 10.38 | 7.72 |
| 2022 | 2.1 | 0.11 | 30.67 | 434.88 | 13.14 | 1.93 |
| 2023 | 2.29 | 0.12 | 29.51 | 546.67 | 6.96 | 1.48 |
| 2024 | 2.29 | 0.12 | 49.75 | 371.55 | 10.8 | 3.67 |
| 2025 | 4.2 | 0.22 | 58.53 | 387.03 | 5.09 | 4.14 |
| 2026 | 3.06 | 0.16 | 49.62 | 433.4 | 10.31 | 3.14 |
| IS | 2.1 | 0.11 | 49.55 | 416.82 | 13.14 | 3.7 |
| semiOS | 3.82 | 0.2 | 54.22 | 410.2 | 10.31 | 3.65 |
| Total | 2.48 | 0.13 | 51.09 | 414.61 | 13.14 | 3.68 |

```xml
<Nodes>
  <Node type="load_data_resample" in="coinbase_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="div" in="cu,px" out="pr"/>
  <Node type="rolling_mean" in="pr" window="2" out="pm"/>
  <Node type="rolling_delta" in="pm" window="6" out="pd"/>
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
  <Node type="add" in="P2,P2" out="P4"/>
  <Node type="add" in="P3,Q" out="PQ3"/>
  <Node type="add" in="P4,Q" out="PQ4"/>
  <Node type="rolling_decay" in="PQ3|PQ4|P" window="72|108|162" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2225 · bitmeta · af-pure-cbd-6 select2 · set 5
- Title: Coinbase USD premium intraday change (2h mean, 6h change) with liq cut to 1/4, 1/5 or none, decay 72|108|162
- Sentence: A within-day rise in the price US buyers pay on Coinbase over the Binance perp is fresh US demand that the perp prices over the next days; a thin liquidation leg only smooths the book.
- Params: `{"sd.in": "PQ4", "sd.window": "162"}`
- Pool corr: 0.42210934290998503  ·  mine: 0.8524614270304229

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 50.11 | 465.81 | 12.87 | 3.29 | 60.0 | 49.0 |
| semiOS | 4.01 | 0.21 | 51.07 | 455.01 | 9.74 | 3.1 | 165.0 | 104.0 |
| Total | 2.48 | 0.13 | 50.41 | 462.23 | 12.87 | 3.23 | 95.0 | 67.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.67 | 0.14 | 90.97 | 360.9 | 9.28 | 6.91 |
| 2022 | 2.29 | 0.12 | 31.31 | 494.2 | 12.87 | 1.74 |
| 2023 | 2.67 | 0.14 | 30.78 | 587.91 | 6.0 | 1.43 |
| 2024 | 2.29 | 0.12 | 47.55 | 420.28 | 10.03 | 3.1 |
| 2025 | 4.39 | 0.23 | 56.98 | 435.17 | 4.33 | 3.59 |
| 2026 | 3.06 | 0.16 | 44.89 | 474.9 | 9.74 | 2.59 |
| IS | 2.29 | 0.12 | 50.11 | 465.81 | 12.87 | 3.29 |
| semiOS | 4.01 | 0.21 | 51.07 | 455.01 | 9.74 | 3.1 |
| Total | 2.48 | 0.13 | 50.41 | 462.23 | 12.87 | 3.23 |

```xml
<Nodes>
  <Node type="load_data_resample" in="coinbase_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="div" in="cu,px" out="pr"/>
  <Node type="rolling_mean" in="pr" window="2" out="pm"/>
  <Node type="rolling_delta" in="pm" window="6" out="pd"/>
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
  <Node type="add" in="P2,P2" out="P4"/>
  <Node type="add" in="P3,Q" out="PQ3"/>
  <Node type="add" in="P4,Q" out="PQ4"/>
  <Node type="rolling_decay" in="PQ3|PQ4|P" window="72|108|162" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2272 · bitmeta · af-pure-cbd-12 select2 · set 2
- Title: Coinbase USD premium intraday change (2h mean, 6h change) + a slow liquidation-imbalance leg (48|96h mean, flipped) at 1/2 or 1/3, decay 48|72|108
- Sentence: Within-day rises in the Coinbase USD premium mark fresh US demand, and coins whose shorts were liquidated over the last days tend to give back; together they predict the next days across the cross section.
- Params: `{"lm.window": "48", "s.in": "P,Q", "sd.window": "108"}`
- Pool corr: 0.4078460510454595  ·  mine: 0.6315865405941823

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 53.98 | 428.02 | 29.68 | 4.48 | 65.0 | 46.0 |
| semiOS | 2.87 | 0.15 | 59.86 | 395.56 | 10.29 | 4.18 | 180.0 | 100.0 |
| Total | 2.1 | 0.11 | 55.91 | 417.21 | 29.68 | 4.38 | 103.0 | 64.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.06 | 0.16 | 119.63 | 288.09 | 8.13 | 11.38 |
| 2022 | 1.15 | 0.06 | 22.85 | 444.67 | 27.55 | 1.41 |
| 2023 | 1.15 | 0.06 | 21.02 | 640.0 | 15.61 | 0.9 |
| 2024 | 1.91 | 0.1 | 52.82 | 339.31 | 17.98 | 4.26 |
| 2025 | 2.67 | 0.14 | 56.17 | 350.77 | 10.13 | 4.39 |
| 2026 | 3.06 | 0.16 | 62.98 | 440.4 | 10.29 | 3.92 |
| IS | 1.72 | 0.09 | 53.98 | 428.02 | 29.68 | 4.48 |
| semiOS | 2.87 | 0.15 | 59.86 | 395.56 | 10.29 | 4.18 |
| Total | 2.1 | 0.11 | 55.91 | 417.21 | 29.68 | 4.38 |

```xml
<Nodes>
  <Node type="load_data_resample" in="coinbase_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="div" in="cu,px" out="pr"/>
  <Node type="rolling_mean" in="pr" window="2" out="pm"/>
  <Node type="rolling_delta" in="pm" window="6" out="pd"/>
  <Node type="universe" in="pd" universeId="MinCap20MVol2M_NF10" out="pdu"/>
  <Node type="csznormalize" in="pdu" out="Cp"/>
  <Node type="fillna" in="Cp" value="0" out="P"/>
  <Node type="add" in="P,P" out="P2"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="48|96" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="P,Q|P2,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="48|72|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2315 · bitmeta · af-pure-fix-1720 select2 · set 3 · SUBMITTED
- Title: repair of set 1720 (production refused: no news data, news legs removed), final decay x1 to x4 for a margin buffer
- Sentence: A Binance perp basis and an OKX-over-Binance funding gap that sit high against their own week mark crowded longs that give back over the following days.
- Params: `{"sd.window": "216"}`
- Pool corr: None  ·  mine: None

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 52.71 | 148.62 | 12.07 | 9.98 | 52.0 | 52.0 |
| semiOS | 0.19 | 0.01 | 2.42 | 146.79 | 12.27 | 0.46 | 126.0 | 128.0 |
| Total | 2.1 | 0.11 | 35.92 | 148.02 | 13.02 | 6.8 | 77.0 | 78.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 113.07 | 138.69 | 8.14 | 22.34 |
| 2022 | 4.97 | 0.26 | 56.01 | 152.77 | 3.05 | 10.04 |
| 2023 | 1.91 | 0.1 | 16.23 | 148.49 | 6.62 | 2.99 |
| 2024 | 1.34 | 0.07 | 25.37 | 154.59 | 12.07 | 4.5 |
| 2025 | 0.0 | 0.0 | 0.87 | 151.47 | 12.27 | 0.16 |
| 2026 | 0.38 | 0.02 | 3.95 | 142.13 | 7.37 | 0.76 |
| IS | 2.48 | 0.13 | 52.71 | 148.62 | 12.07 | 9.98 |
| semiOS | 0.19 | 0.01 | 2.42 | 146.79 | 12.27 | 0.46 |
| Total | 2.1 | 0.11 | 35.92 | 148.02 | 13.02 | 6.8 |

**Risks:** semiOS much weaker than IS

```xml
<Nodes>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_DerivativeTicker_5m.basis_bps" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="b"/>
  <Node type="rolling_mean" in="b" window="6" out="bm"/>
  <Node type="rolling_delta" in="bm" window="24" out="db"/>
  <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="dbu"/>
  <Node type="csznormalize" in="dbu" out="Cd"/>
  <Node type="flip" in="Cd" out="CdN"/>
  <Node type="fillna" in="CdN" value="0" out="D"/>
  <Node type="add" in="D,D" out="D2"/>
  <Node type="add" in="D2,D" out="D3"/>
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
  <Node type="add" in="D3,F" out="s"/>
  <Node type="rolling_decay" in="s" window="72|108|144|216|288" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2336 · bitmeta · af-pure-fix-2272 select2 · set 4 · SUBMITTED
- Title: repair of set 2272 (production refused: sharpe*mrgn below 8), final decay x1 to x4 for a margin buffer
- Sentence: Within-day rises in the Coinbase USD premium mark fresh US demand, and coins whose shorts were liquidated over the last days tend to give back; together they predict the next days across the cross section.
- Params: `{"sd.window": "432"}`
- Pool corr: None  ·  mine: None

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.53 | 0.08 | 43.24 | 214.29 | 28.88 | 8.06 | 64.0 | 44.0 |
| semiOS | 2.48 | 0.13 | 51.36 | 177.66 | 12.46 | 8.88 | 165.0 | 98.0 |
| Total | 1.91 | 0.1 | 45.9 | 202.05 | 28.88 | 8.33 | 98.0 | 62.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.72 | 0.09 | 59.62 | 116.98 | 12.03 | 13.96 |
| 2022 | 1.34 | 0.07 | 23.81 | 208.17 | 23.99 | 3.13 |
| 2023 | 0.57 | 0.03 | 12.58 | 384.11 | 19.54 | 0.9 |
| 2024 | 2.48 | 0.13 | 77.19 | 147.72 | 19.64 | 14.32 |
| 2025 | 3.06 | 0.16 | 74.38 | 145.12 | 12.46 | 14.04 |
| 2026 | 1.34 | 0.07 | 27.82 | 210.2 | 10.63 | 3.63 |
| IS | 1.53 | 0.08 | 43.24 | 214.29 | 28.88 | 8.06 |
| semiOS | 2.48 | 0.13 | 51.36 | 177.66 | 12.46 | 8.88 |
| Total | 1.91 | 0.1 | 45.9 | 202.05 | 28.88 | 8.33 |

```xml
<Nodes>
  <Node type="load_data_resample" in="coinbase_spot_usd_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="cu"/>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="div" in="cu,px" out="pr"/>
  <Node type="rolling_mean" in="pr" window="2" out="pm"/>
  <Node type="rolling_delta" in="pm" window="6" out="pd"/>
  <Node type="universe" in="pd" universeId="MinCap20MVol2M_NF10" out="pdu"/>
  <Node type="csznormalize" in="pdu" out="Cp"/>
  <Node type="fillna" in="Cp" value="0" out="P"/>
  <Node type="add" in="P,P" out="P2"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="48" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="add" in="P,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="108|162|216|324|432" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2345 · bitmeta · af-pure-fix-390 select2 · set 3
- Title: repair of set 390 (production refused: sharpe*mrgn below 8), final decay x1 to x4 for a margin buffer
- Sentence: When spot buyers on Crypto.com pay above Binance perpetuals, or a coin was just dumped by forced long liquidations, the price is set to recover; long those coins and short the ones whose spot trades cheap against the perp.
- Params: `{"sd.window": "72"}`
- Pool corr: 0.33961109515150395  ·  mine: 0.5326882802108275
- IR estimated from pnl curve: 0.1511

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 58.83 | 138.84 | 14.69 | 12.24 | 52.0 | 51.0 |
| semiOS | 2.29 | 0.12 | 48.08 | 145.53 | 14.04 | 9.04 | 151.0 | 135.0 |
| Total | 2.29 | 0.12 | 55.12 | 141.08 | 14.69 | 11.15 | 85.0 | 79.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.63 | 0.19 | 144.9 | 126.8 | 9.12 | 31.31 |
| 2022 | 1.53 | 0.08 | 30.39 | 144.47 | 14.69 | 5.76 |
| 2023 | 1.53 | 0.08 | 16.48 | 149.98 | 11.31 | 3.01 |
| 2024 | 2.29 | 0.12 | 43.13 | 134.16 | 7.22 | 8.81 |
| 2025 | 2.48 | 0.13 | 45.45 | 143.85 | 9.74 | 8.66 |
| 2026 | 2.1 | 0.11 | 50.35 | 147.22 | 14.04 | 9.37 |
| IS | 2.29 | 0.12 | 58.83 | 138.84 | 14.69 | 12.24 |
| semiOS | 2.29 | 0.12 | 48.08 | 145.53 | 14.04 | 9.04 |
| Total | 2.29 | 0.12 | 55.12 | 141.08 | 14.69 | 11.15 |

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
  <Node type="rolling_decay" in="s" window="24|36|48|72|96" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2346 · bitmeta · af-pure-fix-390 select2 · set 4 · SUBMITTED
- Title: repair of set 390 (production refused: sharpe*mrgn below 8), final decay x1 to x4 for a margin buffer
- Sentence: When spot buyers on Crypto.com pay above Binance perpetuals, or a coin was just dumped by forced long liquidations, the price is set to recover; long those coins and short the ones whose spot trades cheap against the perp.
- Params: `{"sd.window": "96"}`
- Pool corr: None  ·  mine: None

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 55.06 | 114.7 | 14.09 | 13.92 | 53.0 | 52.0 |
| semiOS | 2.48 | 0.13 | 48.04 | 119.12 | 15.54 | 11.05 | 149.0 | 139.0 |
| Total | 2.1 | 0.11 | 52.59 | 116.19 | 15.54 | 12.94 | 85.0 | 81.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.25 | 0.17 | 131.56 | 103.64 | 9.88 | 34.78 |
| 2022 | 1.53 | 0.08 | 29.53 | 118.86 | 14.09 | 6.81 |
| 2023 | 1.53 | 0.08 | 15.92 | 124.81 | 9.68 | 3.49 |
| 2024 | 2.29 | 0.12 | 42.78 | 111.53 | 7.34 | 10.51 |
| 2025 | 2.67 | 0.14 | 47.16 | 117.96 | 8.59 | 10.95 |
| 2026 | 2.1 | 0.11 | 48.61 | 120.31 | 15.54 | 11.07 |
| IS | 2.1 | 0.11 | 55.06 | 114.7 | 14.09 | 13.92 |
| semiOS | 2.48 | 0.13 | 48.04 | 119.12 | 15.54 | 11.05 |
| Total | 2.1 | 0.11 | 52.59 | 116.19 | 15.54 | 12.94 |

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
  <Node type="rolling_decay" in="s" window="24|36|48|72|96" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2362 · bitmeta · af-pure-fix-985 select2 · set 0 · SUBMITTED
- Title: repair of set 985 (production refused: sharpe*mrgn below 8), final decay x1 to x4 for a margin buffer
- Sentence: Spot buyers paying above the Binance perpetual lead the price, retail Gate.io perps trading rich are faded, and the gap between Binance and Hyperliquid perps shows where on-chain traders lean; combine them with the liquidation reversal.
- Params: `{"sd.window": "36"}`
- Pool corr: None  ·  mine: None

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
  <Node type="rolling_decay" in="s" window="36|54|72|108|144" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2404 · bitmeta · af-pure-fix-1009 select3 · set 7 · SUBMITTED
- Title: repair round 2 of set 1009, around idea 355 set 2, final decay and the next window x2/3, 1, 1.5
- Sentence: Spot buyers on Binance or Coinbase paying above the Binance perpetual lead the price, and Binance perps trading rich to Hyperliquid perps mark a crowd that gets faded; long the spot-led coins, short the perp-rich ones, with the liquidation reversal.
- Params: `{"sm.window": "9", "sd.window": "72"}`
- Pool corr: None  ·  mine: None

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 37.01 | 121.94 | 12.54 | 8.26 | 51.0 | 53.0 |
| semiOS | 1.91 | 0.1 | 17.43 | 110.34 | 5.82 | 4.3 | 132.0 | 129.0 |
| Total | 2.1 | 0.11 | 30.48 | 118.08 | 12.54 | 6.94 | 78.0 | 78.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.29 | 0.12 | 62.76 | 119.9 | 10.54 | 14.34 |
| 2022 | 4.2 | 0.22 | 48.34 | 131.49 | 4.93 | 10.07 |
| 2023 | -0.0 | -0.0 | -0.53 | 118.88 | 12.54 | -0.12 |
| 2024 | 2.67 | 0.14 | 37.51 | 117.49 | 6.66 | 8.75 |
| 2025 | 1.15 | 0.06 | 9.52 | 108.89 | 5.82 | 2.4 |
| 2026 | 3.82 | 0.2 | 25.27 | 111.81 | 1.56 | 6.19 |
| IS | 2.29 | 0.12 | 37.01 | 121.94 | 12.54 | 8.26 |
| semiOS | 1.91 | 0.1 | 17.43 | 110.34 | 5.82 | 4.3 |
| Total | 2.1 | 0.11 | 30.48 | 118.08 | 12.54 | 6.94 |

```xml
<Nodes>
  <Node type="load_data_resample" in="close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="px"/>
  <Node type="load_data_resample" in="binance_spot_usdt_close_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="sp"/>
  <Node type="div" in="sp,px" out="sr"/>
  <Node type="rolling_mean" in="sr" window="4|6|9" out="sm"/>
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
  <Node type="rolling_decay" in="s" window="48|72|108" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2450 · bitmeta · af-pure-fix-1812 select3 · set 3 · SUBMITTED
- Title: repair round 2 of set 1812, around idea 361 set 0, final decay and the next window x2/3, 1, 1.5
- Sentence: Coins whose Binance perp basis and OKX-over-Binance funding gap are stretched against their own history carry crowded leverage that unwinds, scaled by market cap.
- Params: `{"bm.window": "6", "sd.window": "64"}`
- Pool corr: None  ·  mine: None

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 53.87 | 149.56 | 16.84 | 10.14 | 57.0 | 48.0 |
| semiOS | 0.96 | 0.05 | 16.64 | 158.95 | 14.36 | 2.9 | 135.0 | 121.0 |
| Total | 2.1 | 0.11 | 41.32 | 152.7 | 16.84 | 7.7 | 83.0 | 72.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.2 | 0.22 | 129.64 | 141.07 | 11.47 | 25.18 |
| 2022 | 3.82 | 0.2 | 52.41 | 153.58 | 10.99 | 9.35 |
| 2023 | 0.76 | 0.04 | 9.78 | 151.32 | 6.64 | 1.77 |
| 2024 | 1.15 | 0.06 | 22.59 | 152.3 | 16.84 | 4.06 |
| 2025 | 0.38 | 0.02 | 5.13 | 160.87 | 14.36 | 0.87 |
| 2026 | 2.29 | 0.12 | 28.35 | 157.06 | 3.12 | 4.95 |
| IS | 2.48 | 0.13 | 53.87 | 149.56 | 16.84 | 10.14 |
| semiOS | 0.96 | 0.05 | 16.64 | 158.95 | 14.36 | 2.9 |
| Total | 2.1 | 0.11 | 41.32 | 152.7 | 16.84 | 7.7 |

**Risks:** semiOS much weaker than IS

```xml
<Nodes>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_DerivativeTicker_5m.basis_bps" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="b"/>
  <Node type="rolling_mean" in="b" window="4|6|9" out="bm"/>
  <Node type="rolling_delta" in="bm" window="24" out="db"/>
  <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="dbu"/>
  <Node type="csznormalize" in="dbu" out="Cd"/>
  <Node type="flip" in="Cd" out="CdN"/>
  <Node type="fillna" in="CdN" value="0" out="D"/>
  <Node type="add" in="D,D" out="D2"/>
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
  <Node type="add" in="D2,F" out="NDF"/>
  <Node type="add" in="NDF,U" out="s"/>
  <Node type="rolling_decay" in="s" window="64|96|144" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2492 · bitmeta · af-pure-fix-411 select3 · set 2 · SUBMITTED
- Title: repair round 2 of set 411, around idea 368 set 1, final decay and the next window x2/3, 1, 1.5
- Sentence: When Binance perpetuals trade rich against a smaller venue's spot price compared with their usual gap, leveraged buyers are ahead of real demand; short the rich perps and long the coins trading cheap or just liquidated.
- Params: `{"zx.window": "112", "sd.window": "81"}`
- Pool corr: None  ·  mine: None

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 37.91 | 161.0 | 23.2 | 6.58 | 56.0 | 49.0 |
| semiOS | 3.25 | 0.17 | 34.57 | 180.74 | 7.26 | 5.26 | 152.0 | 115.0 |
| Total | 2.1 | 0.11 | 36.76 | 167.6 | 23.2 | 6.13 | 88.0 | 71.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.91 | 0.1 | 60.12 | 143.44 | 23.2 | 11.48 |
| 2022 | 3.06 | 0.16 | 40.11 | 182.7 | 8.33 | 6.01 |
| 2023 | 1.91 | 0.1 | 18.83 | 157.38 | 5.78 | 3.28 |
| 2024 | 1.53 | 0.08 | 32.49 | 160.6 | 9.46 | 5.54 |
| 2025 | 3.63 | 0.19 | 37.34 | 175.65 | 4.78 | 5.82 |
| 2026 | 2.67 | 0.14 | 31.66 | 185.84 | 7.26 | 4.67 |
| IS | 1.91 | 0.1 | 37.91 | 161.0 | 23.2 | 6.58 |
| semiOS | 3.25 | 0.17 | 34.57 | 180.74 | 7.26 | 5.26 |
| Total | 2.1 | 0.11 | 36.76 | 167.6 | 23.2 | 6.13 |

```xml
<Nodes>
  <Node type="load_data_resample" in="binance_usdm_usdt_xt_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="gx"/>
  <Node type="rolling_zscore" in="gx" window="112|168|252" out="zx"/>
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
  <Node type="rolling_decay" in="s" window="36|54|81" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2520 · bitmeta · af-pure-fix-1294 select5 · set 3 · SUBMITTED
- Title: sweep of idea 376 set 6
- Sentence: When the Binance perp trades rich to OKX spot and one side was just liquidated, the crowded side keeps unwinding; short those coins and buy the opposite.
- Params: `{"gm.window": "6", "sd.window": "27"}`
- Pool corr: None  ·  mine: None
- IR estimated from pnl curve: 0.1531

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 43.63 | 219.16 | 21.29 | 5.41 | 54.0 | 50.0 |
| semiOS | 2.1 | 0.11 | 20.42 | 209.89 | 7.09 | 2.66 | 159.0 | 124.0 |
| Total | 2.29 | 0.12 | 35.72 | 216.08 | 21.29 | 4.47 | 89.0 | 74.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.1 | 0.11 | 58.67 | 218.47 | 21.29 | 7.36 |
| 2022 | 4.59 | 0.24 | 60.78 | 231.78 | 8.04 | 7.18 |
| 2023 | 2.29 | 0.12 | 26.01 | 218.35 | 5.94 | 3.26 |
| 2024 | 1.53 | 0.08 | 28.24 | 208.08 | 15.75 | 3.72 |
| 2025 | 2.67 | 0.14 | 27.49 | 209.88 | 4.51 | 3.59 |
| 2026 | 1.15 | 0.06 | 13.16 | 209.92 | 6.46 | 1.72 |
| IS | 2.29 | 0.12 | 43.63 | 219.16 | 21.29 | 5.41 |
| semiOS | 2.1 | 0.11 | 20.42 | 209.89 | 7.09 | 2.66 |
| Total | 2.29 | 0.12 | 35.72 | 216.08 | 21.29 | 4.47 |

```xml
<Nodes>
  <Node type="load_data_resample" in="binance_usdm_usdt_okx_spot_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="g"/>
  <Node type="rolling_mean" in="g" window="4|6|9" out="gm"/>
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
  <Node type="add" in="G,Q" out="GTbQ"/>
  <Node type="add" in="GTbQ,Q" out="s"/>
  <Node type="rolling_decay" in="s" window="27|40|60" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2545 · bitmeta · af-pure-fix-1946 select5 · set 7 · SUBMITTED
- Title: sweep of idea 383 set 7
- Sentence: OKX funding above Binance funding, a Binance perp trading rich to Hyperliquid perps and Crypto.com spot printing above the Binance perp each point to a lagging catch-up across the cross section.
- Params: `{"hm.window": "14", "sd.window": "36"}`
- Pool corr: None  ·  mine: None
- IR estimated from pnl curve: 0.1545

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 47.47 | 181.32 | 14.1 | 7.79 | 53.0 | 50.0 |
| semiOS | 2.29 | 0.12 | 27.52 | 165.53 | 5.42 | 4.59 | 142.0 | 141.0 |
| Total | 2.29 | 0.12 | 40.8 | 176.06 | 14.1 | 6.72 | 83.0 | 80.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.82 | 0.2 | 114.94 | 156.16 | 14.1 | 20.17 |
| 2022 | 1.91 | 0.1 | 23.16 | 167.22 | 6.6 | 3.79 |
| 2023 | 2.29 | 0.12 | 19.39 | 212.74 | 7.07 | 2.5 |
| 2024 | 1.72 | 0.09 | 32.28 | 189.17 | 11.82 | 4.68 |
| 2025 | 0.96 | 0.05 | 7.99 | 167.33 | 5.42 | 1.31 |
| 2026 | 5.35 | 0.28 | 47.07 | 163.75 | 3.37 | 7.88 |
| IS | 2.29 | 0.12 | 47.47 | 181.32 | 14.1 | 7.79 |
| semiOS | 2.29 | 0.12 | 27.52 | 165.53 | 5.42 | 4.59 |
| Total | 2.29 | 0.12 | 40.8 | 176.06 | 14.1 | 6.72 |

```xml
<Nodes>
  <Node type="load_data_resample" in="binance_usdm_usdt_hyperliquid_usdm_usdc.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="hd"/>
  <Node type="rolling_mean" in="hd" window="6|9|14" out="hm"/>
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
  <Node type="add" in="F,Cx2" out="NFC"/>
  <Node type="add" in="NFC,Hg" out="s"/>
  <Node type="rolling_decay" in="s" window="24|36|54" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2552 · bitmeta · af-pure-fix-601 select4 · set 5 · SUBMITTED
- Title: sweep of idea 388 set 2
- Sentence: When a coin's perpetual funding on OKX or Gate.io pulls away from Binance's, leveraged demand is concentrating on one venue; rank the funding differential with recent liquidations and trade against the crowded venue's side.
- Params: `{"fm.window": "11", "sd.window": "72"}`
- Pool corr: None  ·  mine: None

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 52.73 | 124.35 | 21.63 | 11.71 | 53.0 | 52.0 |
| semiOS | 2.48 | 0.13 | 33.95 | 111.96 | 8.58 | 8.26 | 141.0 | 144.0 |
| Total | 2.1 | 0.11 | 46.5 | 120.23 | 21.63 | 10.57 | 82.0 | 83.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.97 | 0.26 | 175.86 | 122.86 | 13.49 | 39.22 |
| 2022 | 1.91 | 0.1 | 21.57 | 127.71 | 6.05 | 4.63 |
| 2023 | 0.76 | 0.04 | 6.86 | 132.83 | 8.0 | 1.41 |
| 2024 | 0.38 | 0.02 | 6.92 | 114.05 | 21.63 | 1.66 |
| 2025 | 1.34 | 0.07 | 13.51 | 110.79 | 8.58 | 3.34 |
| 2026 | 4.78 | 0.25 | 54.29 | 113.13 | 3.44 | 13.15 |
| IS | 2.1 | 0.11 | 52.73 | 124.35 | 21.63 | 11.71 |
| semiOS | 2.48 | 0.13 | 33.95 | 111.96 | 8.58 | 8.26 |
| Total | 2.1 | 0.11 | 46.5 | 120.23 | 21.63 | 10.57 |

```xml
<Nodes>
  <Node type="load_data_resample" in="okx_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fo"/>
  <Node type="load_data_resample" in="binance_usdm_usdt.funding_rate_stats.mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="fb"/>
  <Node type="flip" in="fb" out="fbN"/>
  <Node type="add" in="fo,fbN" out="fd"/>
  <Node type="rolling_mean" in="fd" window="7|11|16" out="fm"/>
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
  <Node type="rolling_decay" in="s" window="32|48|72" out="sd"/>
  <Node type="universe" in="sd" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2990 · bitmeta · af-pure-stack-1 select17 · set 0
- Title: fast new-data part (OKX-side gap z + Hyperliquid share z, decay 24|36) plus slow liquidation-imbalance reversal (12 or 48 h mean, decay 108), summed 2-1, 1-1, 1-2
- Sentence: Binance perp richness against OKX spot and perp volume moving to Hyperliquid pick where leveraged buyers crowd, and coins whose recent liquidations were mostly forced long exits tend to rebound; each part is smoothed at its own speed and the two are summed.
- Params: `{"ghd.window": "24", "lm.window": "12", "Su.in": "X21"}`
- Pool corr: 0.6464925288520075  ·  mine: 0.6250883049355077

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.67 | 0.14 | 52.84 | 195.25 | 12.02 | 7.43 | 54.0 | 53.0 |
| semiOS | 1.72 | 0.09 | 17.12 | 174.3 | 9.04 | 2.69 | 142.0 | 141.0 |
| Total | 2.48 | 0.13 | 40.83 | 188.27 | 12.02 | 5.84 | 83.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.48 | 0.13 | 70.55 | 189.52 | 12.02 | 10.2 |
| 2022 | 5.54 | 0.29 | 72.31 | 207.69 | 5.2 | 9.54 |
| 2023 | 2.1 | 0.11 | 22.99 | 202.64 | 4.56 | 3.11 |
| 2024 | 2.1 | 0.11 | 44.94 | 181.14 | 10.25 | 6.8 |
| 2025 | 1.91 | 0.1 | 16.99 | 171.7 | 6.08 | 2.71 |
| 2026 | 1.53 | 0.08 | 17.18 | 176.93 | 9.04 | 2.66 |
| IS | 2.67 | 0.14 | 52.84 | 195.25 | 12.02 | 7.43 |
| semiOS | 1.72 | 0.09 | 17.12 | 174.3 | 9.04 | 2.69 |
| Total | 2.48 | 0.13 | 40.83 | 188.27 | 12.02 | 5.84 |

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
  <Node type="rolling_decay" in="GH" window="24|36" out="ghd"/>
  <Node type="universe" in="ghd" universeId="MinCap20MVol2M_NF10" out="ghu"/>
  <Node type="csznormalize" in="ghu" out="Fz"/>
  <Node type="fillna" in="Fz" value="0" out="F"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12|48" out="lm"/>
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
  <Node type="universe" in="X21|X11|X12" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2991 · bitmeta · af-pure-stack-1 select17 · set 1
- Title: fast new-data part (OKX-side gap z + Hyperliquid share z, decay 24|36) plus slow liquidation-imbalance reversal (12 or 48 h mean, decay 108), summed 2-1, 1-1, 1-2
- Sentence: Binance perp richness against OKX spot and perp volume moving to Hyperliquid pick where leveraged buyers crowd, and coins whose recent liquidations were mostly forced long exits tend to rebound; each part is smoothed at its own speed and the two are summed.
- Params: `{"ghd.window": "24", "lm.window": "12", "Su.in": "X11"}`
- Pool corr: 0.651285582564866  ·  mine: 0.4866899949921819

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 53.12 | 181.94 | 17.15 | 7.95 | 54.0 | 53.0 |
| semiOS | 2.29 | 0.12 | 28.78 | 160.08 | 9.42 | 4.92 | 139.0 | 141.0 |
| Total | 2.48 | 0.13 | 44.91 | 174.65 | 17.15 | 6.92 | 82.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.87 | 0.15 | 89.08 | 185.74 | 11.87 | 13.14 |
| 2022 | 4.78 | 0.25 | 67.13 | 186.79 | 6.01 | 9.85 |
| 2023 | 1.72 | 0.09 | 21.15 | 185.77 | 5.36 | 3.12 |
| 2024 | 1.53 | 0.08 | 34.73 | 169.42 | 17.15 | 5.62 |
| 2025 | 2.48 | 0.13 | 27.34 | 157.1 | 6.76 | 4.77 |
| 2026 | 2.1 | 0.11 | 30.06 | 163.09 | 9.42 | 5.05 |
| IS | 2.48 | 0.13 | 53.12 | 181.94 | 17.15 | 7.95 |
| semiOS | 2.29 | 0.12 | 28.78 | 160.08 | 9.42 | 4.92 |
| Total | 2.48 | 0.13 | 44.91 | 174.65 | 17.15 | 6.92 |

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
  <Node type="rolling_decay" in="GH" window="24|36" out="ghd"/>
  <Node type="universe" in="ghd" universeId="MinCap20MVol2M_NF10" out="ghu"/>
  <Node type="csznormalize" in="ghu" out="Fz"/>
  <Node type="fillna" in="Fz" value="0" out="F"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12|48" out="lm"/>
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
  <Node type="universe" in="X21|X11|X12" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2992 · bitmeta · af-pure-stack-1 select17 · set 2
- Title: fast new-data part (OKX-side gap z + Hyperliquid share z, decay 24|36) plus slow liquidation-imbalance reversal (12 or 48 h mean, decay 108), summed 2-1, 1-1, 1-2
- Sentence: Binance perp richness against OKX spot and perp volume moving to Hyperliquid pick where leveraged buyers crowd, and coins whose recent liquidations were mostly forced long exits tend to rebound; each part is smoothed at its own speed and the two are summed.
- Params: `{"ghd.window": "24", "lm.window": "12", "Su.in": "X12"}`
- Pool corr: 0.6132374300523334  ·  mine: 0.35386759099397413
- IR estimated from pnl curve: 0.1609

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 56.9 | 149.59 | 18.63 | 10.77 | 53.0 | 53.0 |
| semiOS | 2.48 | 0.13 | 43.02 | 141.34 | 9.93 | 8.33 | 135.0 | 141.0 |
| Total | 2.29 | 0.12 | 52.19 | 146.84 | 18.63 | 9.94 | 80.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 112.81 | 137.48 | 9.63 | 22.48 |
| 2022 | 3.63 | 0.19 | 57.86 | 159.16 | 6.56 | 9.96 |
| 2023 | 1.34 | 0.07 | 19.39 | 162.11 | 7.17 | 3.28 |
| 2024 | 1.53 | 0.08 | 37.31 | 139.59 | 18.63 | 7.32 |
| 2025 | 2.67 | 0.14 | 39.32 | 138.07 | 8.08 | 7.8 |
| 2026 | 2.29 | 0.12 | 46.47 | 144.64 | 9.93 | 8.8 |
| IS | 2.29 | 0.12 | 56.9 | 149.59 | 18.63 | 10.77 |
| semiOS | 2.48 | 0.13 | 43.02 | 141.34 | 9.93 | 8.33 |
| Total | 2.29 | 0.12 | 52.19 | 146.84 | 18.63 | 9.94 |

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
  <Node type="rolling_decay" in="GH" window="24|36" out="ghd"/>
  <Node type="universe" in="ghd" universeId="MinCap20MVol2M_NF10" out="ghu"/>
  <Node type="csznormalize" in="ghu" out="Fz"/>
  <Node type="fillna" in="Fz" value="0" out="F"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12|48" out="lm"/>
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
  <Node type="universe" in="X21|X11|X12" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2996 · bitmeta · af-pure-stack-1 select17 · set 6
- Title: fast new-data part (OKX-side gap z + Hyperliquid share z, decay 24|36) plus slow liquidation-imbalance reversal (12 or 48 h mean, decay 108), summed 2-1, 1-1, 1-2
- Sentence: Binance perp richness against OKX spot and perp volume moving to Hyperliquid pick where leveraged buyers crowd, and coins whose recent liquidations were mostly forced long exits tend to rebound; each part is smoothed at its own speed and the two are summed.
- Params: `{"ghd.window": "36", "lm.window": "12", "Su.in": "X21"}`
- Pool corr: 0.6313890830319329  ·  mine: 0.610890818816973

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.67 | 0.14 | 46.79 | 156.5 | 11.44 | 8.16 | 54.0 | 53.0 |
| semiOS | 1.91 | 0.1 | 16.16 | 141.44 | 9.22 | 3.14 | 141.0 | 140.0 |
| Total | 2.48 | 0.13 | 36.48 | 151.48 | 11.44 | 6.47 | 83.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.48 | 0.13 | 70.05 | 155.17 | 11.44 | 12.37 |
| 2022 | 5.35 | 0.28 | 66.22 | 165.0 | 5.01 | 11.0 |
| 2023 | 1.72 | 0.09 | 17.72 | 160.5 | 4.77 | 3.02 |
| 2024 | 1.91 | 0.1 | 32.66 | 145.34 | 11.12 | 6.16 |
| 2025 | 2.1 | 0.11 | 18.7 | 139.38 | 6.22 | 3.68 |
| 2026 | 1.15 | 0.06 | 13.53 | 143.51 | 9.22 | 2.58 |
| IS | 2.67 | 0.14 | 46.79 | 156.5 | 11.44 | 8.16 |
| semiOS | 1.91 | 0.1 | 16.16 | 141.44 | 9.22 | 3.14 |
| Total | 2.48 | 0.13 | 36.48 | 151.48 | 11.44 | 6.47 |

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
  <Node type="rolling_decay" in="GH" window="24|36" out="ghd"/>
  <Node type="universe" in="ghd" universeId="MinCap20MVol2M_NF10" out="ghu"/>
  <Node type="csznormalize" in="ghu" out="Fz"/>
  <Node type="fillna" in="Fz" value="0" out="F"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12|48" out="lm"/>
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
  <Node type="universe" in="X21|X11|X12" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2997 · bitmeta · af-pure-stack-1 select17 · set 7
- Title: fast new-data part (OKX-side gap z + Hyperliquid share z, decay 24|36) plus slow liquidation-imbalance reversal (12 or 48 h mean, decay 108), summed 2-1, 1-1, 1-2
- Sentence: Binance perp richness against OKX spot and perp volume moving to Hyperliquid pick where leveraged buyers crowd, and coins whose recent liquidations were mostly forced long exits tend to rebound; each part is smoothed at its own speed and the two are summed.
- Params: `{"ghd.window": "36", "lm.window": "12", "Su.in": "X11"}`
- Pool corr: 0.6413874292600008  ·  mine: 0.4766085601301265

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.67 | 0.14 | 51.46 | 154.09 | 12.9 | 9.01 | 54.0 | 53.0 |
| semiOS | 2.29 | 0.12 | 27.9 | 133.14 | 9.71 | 5.74 | 139.0 | 139.0 |
| Total | 2.48 | 0.13 | 43.51 | 147.1 | 12.9 | 7.9 | 82.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.87 | 0.15 | 83.9 | 167.76 | 10.52 | 13.7 |
| 2022 | 4.59 | 0.24 | 62.12 | 153.66 | 5.64 | 11.08 |
| 2023 | 1.34 | 0.07 | 16.86 | 151.41 | 5.74 | 3.05 |
| 2024 | 2.29 | 0.12 | 42.55 | 143.49 | 12.9 | 8.12 |
| 2025 | 2.67 | 0.14 | 28.73 | 130.82 | 7.31 | 6.02 |
| 2026 | 1.91 | 0.1 | 26.92 | 135.48 | 9.71 | 5.44 |
| IS | 2.67 | 0.14 | 51.46 | 154.09 | 12.9 | 9.01 |
| semiOS | 2.29 | 0.12 | 27.9 | 133.14 | 9.71 | 5.74 |
| Total | 2.48 | 0.13 | 43.51 | 147.1 | 12.9 | 7.9 |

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
  <Node type="rolling_decay" in="GH" window="24|36" out="ghd"/>
  <Node type="universe" in="ghd" universeId="MinCap20MVol2M_NF10" out="ghu"/>
  <Node type="csznormalize" in="ghu" out="Fz"/>
  <Node type="fillna" in="Fz" value="0" out="F"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12|48" out="lm"/>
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
  <Node type="universe" in="X21|X11|X12" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 2998 · bitmeta · af-pure-stack-1 select17 · set 8
- Title: fast new-data part (OKX-side gap z + Hyperliquid share z, decay 24|36) plus slow liquidation-imbalance reversal (12 or 48 h mean, decay 108), summed 2-1, 1-1, 1-2
- Sentence: Binance perp richness against OKX spot and perp volume moving to Hyperliquid pick where leveraged buyers crowd, and coins whose recent liquidations were mostly forced long exits tend to rebound; each part is smoothed at its own speed and the two are summed.
- Params: `{"ghd.window": "36", "lm.window": "12", "Su.in": "X12"}`
- Pool corr: 0.607495323605757  ·  mine: 0.34801862516670334
- IR estimated from pnl curve: 0.1594

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 55.63 | 129.36 | 18.63 | 12.1 | 53.0 | 53.0 |
| semiOS | 2.48 | 0.13 | 42.38 | 122.12 | 10.19 | 9.5 | 136.0 | 141.0 |
| Total | 2.29 | 0.12 | 51.13 | 126.94 | 18.63 | 11.21 | 81.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 113.05 | 121.49 | 9.96 | 25.49 |
| 2022 | 3.44 | 0.18 | 54.59 | 138.0 | 6.47 | 10.84 |
| 2023 | 1.15 | 0.06 | 16.23 | 138.05 | 8.5 | 3.22 |
| 2024 | 1.53 | 0.08 | 38.43 | 119.89 | 18.63 | 8.78 |
| 2025 | 2.67 | 0.14 | 40.28 | 119.63 | 8.54 | 9.22 |
| 2026 | 2.29 | 0.12 | 44.21 | 124.61 | 10.19 | 9.72 |
| IS | 2.29 | 0.12 | 55.63 | 129.36 | 18.63 | 12.1 |
| semiOS | 2.48 | 0.13 | 42.38 | 122.12 | 10.19 | 9.5 |
| Total | 2.29 | 0.12 | 51.13 | 126.94 | 18.63 | 11.21 |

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
  <Node type="rolling_decay" in="GH" window="24|36" out="ghd"/>
  <Node type="universe" in="ghd" universeId="MinCap20MVol2M_NF10" out="ghu"/>
  <Node type="csznormalize" in="ghu" out="Fz"/>
  <Node type="fillna" in="Fz" value="0" out="F"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12|48" out="lm"/>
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
  <Node type="universe" in="X21|X11|X12" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 3018 · bitmeta · af-pure-stack-1 select19 · set 1
- Title: fix of set 2998 for production - OKX-side gap z only as the fast part (no Hyperliquid base data, no TradeStat) plus slow liquidation-imbalance reversal
- Sentence: Binance perp richness against OKX spot relative to its own week picks where leveraged buyers crowd, and coins whose recent liquidations were mostly forced long exits tend to rebound; each part is smoothed at its own speed and the two are summed.
- Params: `{"ghd.window": "24", "Su.in": "X12"}`
- Pool corr: 0.651505437221731  ·  mine: 0.9447780611008229
- IR estimated from pnl curve: 0.1603

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 55.97 | 149.82 | 18.63 | 10.58 | 53.0 | 53.0 |
| semiOS | 2.67 | 0.14 | 43.73 | 148.74 | 10.68 | 8.06 | 145.0 | 136.0 |
| Total | 2.29 | 0.12 | 51.83 | 149.47 | 18.63 | 9.72 | 84.0 | 81.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 112.81 | 137.48 | 9.63 | 22.48 |
| 2022 | 3.63 | 0.19 | 57.86 | 159.16 | 6.56 | 9.96 |
| 2023 | 1.34 | 0.07 | 19.39 | 162.11 | 7.17 | 3.28 |
| 2024 | 1.34 | 0.07 | 33.71 | 140.54 | 18.63 | 6.57 |
| 2025 | 2.87 | 0.15 | 42.97 | 144.58 | 7.18 | 8.14 |
| 2026 | 2.1 | 0.11 | 44.23 | 152.93 | 10.68 | 7.92 |
| IS | 2.29 | 0.12 | 55.97 | 149.82 | 18.63 | 10.58 |
| semiOS | 2.67 | 0.14 | 43.73 | 148.74 | 10.68 | 8.06 |
| Total | 2.29 | 0.12 | 51.83 | 149.47 | 18.63 | 9.72 |

```xml
<Nodes>
  <Node type="load_data_resample" in="okx_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="g"/>
  <Node type="rolling_mean" in="g" window="6" out="gm"/>
  <Node type="rolling_zscore" in="gm" window="168" out="gz"/>
  <Node type="universe" in="gz" universeId="MinCap20MVol2M_NF10" out="gu"/>
  <Node type="csznormalize" in="gu" out="Cg"/>
  <Node type="fillna" in="Cg" value="0" out="G"/>
  <Node type="rolling_decay" in="G" window="24|36" out="ghd"/>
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
  <Node type="add" in="S,S" out="S2"/>
  <Node type="add" in="F,S" out="X11"/>
  <Node type="add" in="F,S2" out="X12"/>
  <Node type="universe" in="X11|X12" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 3020 · bitmeta · af-pure-stack-1 select19 · set 3
- Title: fix of set 2998 for production - OKX-side gap z only as the fast part (no Hyperliquid base data, no TradeStat) plus slow liquidation-imbalance reversal
- Sentence: Binance perp richness against OKX spot relative to its own week picks where leveraged buyers crowd, and coins whose recent liquidations were mostly forced long exits tend to rebound; each part is smoothed at its own speed and the two are summed.
- Params: `{"ghd.window": "36", "Su.in": "X12"}`
- Pool corr: 0.6493248562158321  ·  mine: 0.9419283354986745
- IR estimated from pnl curve: 0.1575

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 54.73 | 129.51 | 18.63 | 11.88 | 53.0 | 53.0 |
| semiOS | 2.48 | 0.13 | 41.98 | 126.07 | 11.31 | 9.12 | 145.0 | 134.0 |
| Total | 2.29 | 0.12 | 50.42 | 128.36 | 18.63 | 10.95 | 84.0 | 80.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 113.05 | 121.49 | 9.96 | 25.49 |
| 2022 | 3.44 | 0.18 | 54.59 | 138.0 | 6.47 | 10.84 |
| 2023 | 1.15 | 0.06 | 16.23 | 138.05 | 8.5 | 3.22 |
| 2024 | 1.53 | 0.08 | 34.95 | 120.5 | 18.63 | 7.95 |
| 2025 | 2.87 | 0.15 | 41.36 | 123.02 | 7.63 | 9.21 |
| 2026 | 2.1 | 0.11 | 42.34 | 129.13 | 11.31 | 8.98 |
| IS | 2.29 | 0.12 | 54.73 | 129.51 | 18.63 | 11.88 |
| semiOS | 2.48 | 0.13 | 41.98 | 126.07 | 11.31 | 9.12 |
| Total | 2.29 | 0.12 | 50.42 | 128.36 | 18.63 | 10.95 |

```xml
<Nodes>
  <Node type="load_data_resample" in="okx_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="g"/>
  <Node type="rolling_mean" in="g" window="6" out="gm"/>
  <Node type="rolling_zscore" in="gm" window="168" out="gz"/>
  <Node type="universe" in="gz" universeId="MinCap20MVol2M_NF10" out="gu"/>
  <Node type="csznormalize" in="gu" out="Cg"/>
  <Node type="fillna" in="Cg" value="0" out="G"/>
  <Node type="rolling_decay" in="G" window="24|36" out="ghd"/>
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
  <Node type="add" in="S,S" out="S2"/>
  <Node type="add" in="F,S" out="X11"/>
  <Node type="add" in="F,S2" out="X12"/>
  <Node type="universe" in="X11|X12" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 3021 · bitmeta · af-pure-stack-1 select20 · set 0
- Title: fix of set 2998 for production - Hyperliquid volume share over Binance perp volume_5m (BaseData instead of TradeStat) plus OKX-side gap z, plus slow liquidation-imbalance reversal
- Sentence: Binance perp richness against OKX spot and perp volume moving to Hyperliquid pick where leveraged buyers crowd, and coins whose recent liquidations were mostly forced long exits tend to rebound; each part is smoothed at its own speed and the two are summed.
- Params: `{"ghd.window": "24", "Su.in": "X11"}`
- Pool corr: 0.651285582564866  ·  mine: 0.9510998451082671

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 53.12 | 181.94 | 17.15 | 7.95 | 54.0 | 53.0 |
| semiOS | 2.29 | 0.12 | 29.62 | 160.27 | 9.3 | 5.06 | 139.0 | 141.0 |
| Total | 2.48 | 0.13 | 45.2 | 174.71 | 17.15 | 6.97 | 82.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.87 | 0.15 | 89.08 | 185.74 | 11.87 | 13.14 |
| 2022 | 4.78 | 0.25 | 67.13 | 186.79 | 6.01 | 9.85 |
| 2023 | 1.72 | 0.09 | 21.15 | 185.77 | 5.36 | 3.12 |
| 2024 | 1.53 | 0.08 | 34.73 | 169.42 | 17.15 | 5.62 |
| 2025 | 2.48 | 0.13 | 27.34 | 157.1 | 6.76 | 4.77 |
| 2026 | 2.1 | 0.11 | 31.75 | 163.46 | 9.3 | 5.32 |
| IS | 2.48 | 0.13 | 53.12 | 181.94 | 17.15 | 7.95 |
| semiOS | 2.29 | 0.12 | 29.62 | 160.27 | 9.3 | 5.06 |
| Total | 2.48 | 0.13 | 45.2 | 174.71 | 17.15 | 6.97 |

```xml
<Nodes>
  <Node type="load_data_resample" in="okx_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="g"/>
  <Node type="rolling_mean" in="g" window="6" out="gm"/>
  <Node type="rolling_zscore" in="gm" window="168" out="gz"/>
  <Node type="universe" in="gz" universeId="MinCap20MVol2M_NF10" out="gu"/>
  <Node type="csznormalize" in="gu" out="Cg"/>
  <Node type="fillna" in="Cg" value="0" out="G"/>
  <Node type="load_data_resample" in="hyperliquid_usdm_usdc_volume_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="hv"/>
  <Node type="load_data_resample" in="volume_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="bq"/>
  <Node type="rolling_mean" in="hv" window="24" out="hm"/>
  <Node type="rolling_mean" in="bq" window="24" out="bm"/>
  <Node type="div" in="hm,bm" out="sh"/>
  <Node type="rolling_zscore" in="sh" window="336" out="hz"/>
  <Node type="universe" in="hz" universeId="MinCap20MVol2M_NF10" out="hu"/>
  <Node type="csznormalize" in="hu" out="Ch"/>
  <Node type="fillna" in="Ch" value="0" out="H"/>
  <Node type="add" in="G,H" out="GH"/>
  <Node type="rolling_decay" in="GH" window="24|36" out="ghd"/>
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
  <Node type="add" in="S,S" out="S2"/>
  <Node type="add" in="F,S" out="X11"/>
  <Node type="add" in="F,S2" out="X12"/>
  <Node type="universe" in="X11|X12" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 3022 · bitmeta · af-pure-stack-1 select20 · set 1
- Title: fix of set 2998 for production - Hyperliquid volume share over Binance perp volume_5m (BaseData instead of TradeStat) plus OKX-side gap z, plus slow liquidation-imbalance reversal
- Sentence: Binance perp richness against OKX spot and perp volume moving to Hyperliquid pick where leveraged buyers crowd, and coins whose recent liquidations were mostly forced long exits tend to rebound; each part is smoothed at its own speed and the two are summed.
- Params: `{"ghd.window": "24", "Su.in": "X12"}`
- Pool corr: 0.6132374300523334  ·  mine: 0.9366836627123768
- IR estimated from pnl curve: 0.1613

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 56.9 | 149.59 | 18.63 | 10.77 | 53.0 | 53.0 |
| semiOS | 2.48 | 0.13 | 43.8 | 141.44 | 9.87 | 8.47 | 135.0 | 141.0 |
| Total | 2.29 | 0.12 | 52.45 | 146.87 | 18.63 | 9.99 | 80.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 112.81 | 137.48 | 9.63 | 22.48 |
| 2022 | 3.63 | 0.19 | 57.86 | 159.16 | 6.56 | 9.96 |
| 2023 | 1.34 | 0.07 | 19.39 | 162.11 | 7.17 | 3.28 |
| 2024 | 1.53 | 0.08 | 37.31 | 139.59 | 18.63 | 7.32 |
| 2025 | 2.67 | 0.14 | 39.32 | 138.07 | 8.08 | 7.8 |
| 2026 | 2.48 | 0.13 | 48.02 | 144.83 | 9.87 | 9.08 |
| IS | 2.29 | 0.12 | 56.9 | 149.59 | 18.63 | 10.77 |
| semiOS | 2.48 | 0.13 | 43.8 | 141.44 | 9.87 | 8.47 |
| Total | 2.29 | 0.12 | 52.45 | 146.87 | 18.63 | 9.99 |

```xml
<Nodes>
  <Node type="load_data_resample" in="okx_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="g"/>
  <Node type="rolling_mean" in="g" window="6" out="gm"/>
  <Node type="rolling_zscore" in="gm" window="168" out="gz"/>
  <Node type="universe" in="gz" universeId="MinCap20MVol2M_NF10" out="gu"/>
  <Node type="csznormalize" in="gu" out="Cg"/>
  <Node type="fillna" in="Cg" value="0" out="G"/>
  <Node type="load_data_resample" in="hyperliquid_usdm_usdc_volume_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="hv"/>
  <Node type="load_data_resample" in="volume_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="bq"/>
  <Node type="rolling_mean" in="hv" window="24" out="hm"/>
  <Node type="rolling_mean" in="bq" window="24" out="bm"/>
  <Node type="div" in="hm,bm" out="sh"/>
  <Node type="rolling_zscore" in="sh" window="336" out="hz"/>
  <Node type="universe" in="hz" universeId="MinCap20MVol2M_NF10" out="hu"/>
  <Node type="csznormalize" in="hu" out="Ch"/>
  <Node type="fillna" in="Ch" value="0" out="H"/>
  <Node type="add" in="G,H" out="GH"/>
  <Node type="rolling_decay" in="GH" window="24|36" out="ghd"/>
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
  <Node type="add" in="S,S" out="S2"/>
  <Node type="add" in="F,S" out="X11"/>
  <Node type="add" in="F,S2" out="X12"/>
  <Node type="universe" in="X11|X12" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 3023 · bitmeta · af-pure-stack-1 select20 · set 2
- Title: fix of set 2998 for production - Hyperliquid volume share over Binance perp volume_5m (BaseData instead of TradeStat) plus OKX-side gap z, plus slow liquidation-imbalance reversal
- Sentence: Binance perp richness against OKX spot and perp volume moving to Hyperliquid pick where leveraged buyers crowd, and coins whose recent liquidations were mostly forced long exits tend to rebound; each part is smoothed at its own speed and the two are summed.
- Params: `{"ghd.window": "36", "Su.in": "X11"}`
- Pool corr: 0.6413874292600008  ·  mine: 0.9414840209168758

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.67 | 0.14 | 51.46 | 154.09 | 12.9 | 9.01 | 54.0 | 53.0 |
| semiOS | 2.29 | 0.12 | 28.7 | 133.19 | 9.66 | 5.9 | 140.0 | 139.0 |
| Total | 2.48 | 0.13 | 43.78 | 147.12 | 12.9 | 7.95 | 82.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.87 | 0.15 | 83.9 | 167.76 | 10.52 | 13.7 |
| 2022 | 4.59 | 0.24 | 62.12 | 153.66 | 5.64 | 11.08 |
| 2023 | 1.34 | 0.07 | 16.86 | 151.41 | 5.74 | 3.05 |
| 2024 | 2.29 | 0.12 | 42.55 | 143.49 | 12.9 | 8.12 |
| 2025 | 2.67 | 0.14 | 28.73 | 130.82 | 7.31 | 6.02 |
| 2026 | 1.91 | 0.1 | 28.52 | 135.58 | 9.66 | 5.76 |
| IS | 2.67 | 0.14 | 51.46 | 154.09 | 12.9 | 9.01 |
| semiOS | 2.29 | 0.12 | 28.7 | 133.19 | 9.66 | 5.9 |
| Total | 2.48 | 0.13 | 43.78 | 147.12 | 12.9 | 7.95 |

```xml
<Nodes>
  <Node type="load_data_resample" in="okx_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="g"/>
  <Node type="rolling_mean" in="g" window="6" out="gm"/>
  <Node type="rolling_zscore" in="gm" window="168" out="gz"/>
  <Node type="universe" in="gz" universeId="MinCap20MVol2M_NF10" out="gu"/>
  <Node type="csznormalize" in="gu" out="Cg"/>
  <Node type="fillna" in="Cg" value="0" out="G"/>
  <Node type="load_data_resample" in="hyperliquid_usdm_usdc_volume_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="hv"/>
  <Node type="load_data_resample" in="volume_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="bq"/>
  <Node type="rolling_mean" in="hv" window="24" out="hm"/>
  <Node type="rolling_mean" in="bq" window="24" out="bm"/>
  <Node type="div" in="hm,bm" out="sh"/>
  <Node type="rolling_zscore" in="sh" window="336" out="hz"/>
  <Node type="universe" in="hz" universeId="MinCap20MVol2M_NF10" out="hu"/>
  <Node type="csznormalize" in="hu" out="Ch"/>
  <Node type="fillna" in="Ch" value="0" out="H"/>
  <Node type="add" in="G,H" out="GH"/>
  <Node type="rolling_decay" in="GH" window="24|36" out="ghd"/>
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
  <Node type="add" in="S,S" out="S2"/>
  <Node type="add" in="F,S" out="X11"/>
  <Node type="add" in="F,S2" out="X12"/>
  <Node type="universe" in="X11|X12" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 3024 · bitmeta · af-pure-stack-1 select20 · set 3
- Title: fix of set 2998 for production - Hyperliquid volume share over Binance perp volume_5m (BaseData instead of TradeStat) plus OKX-side gap z, plus slow liquidation-imbalance reversal
- Sentence: Binance perp richness against OKX spot and perp volume moving to Hyperliquid pick where leveraged buyers crowd, and coins whose recent liquidations were mostly forced long exits tend to rebound; each part is smoothed at its own speed and the two are summed.
- Params: `{"ghd.window": "36", "Su.in": "X12"}`
- Pool corr: 0.607495323605757  ·  mine: 0.9334909343968084
- IR estimated from pnl curve: 0.1598

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 55.63 | 129.36 | 18.63 | 12.1 | 53.0 | 53.0 |
| semiOS | 2.48 | 0.13 | 43.12 | 122.12 | 10.15 | 9.67 | 136.0 | 140.0 |
| Total | 2.29 | 0.12 | 51.38 | 126.95 | 18.63 | 11.27 | 81.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 113.05 | 121.49 | 9.96 | 25.49 |
| 2022 | 3.44 | 0.18 | 54.59 | 138.0 | 6.47 | 10.84 |
| 2023 | 1.15 | 0.06 | 16.23 | 138.05 | 8.5 | 3.22 |
| 2024 | 1.53 | 0.08 | 38.43 | 119.89 | 18.63 | 8.78 |
| 2025 | 2.67 | 0.14 | 40.28 | 119.63 | 8.54 | 9.22 |
| 2026 | 2.29 | 0.12 | 45.7 | 124.63 | 10.15 | 10.05 |
| IS | 2.29 | 0.12 | 55.63 | 129.36 | 18.63 | 12.1 |
| semiOS | 2.48 | 0.13 | 43.12 | 122.12 | 10.15 | 9.67 |
| Total | 2.29 | 0.12 | 51.38 | 126.95 | 18.63 | 11.27 |

```xml
<Nodes>
  <Node type="load_data_resample" in="okx_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="g"/>
  <Node type="rolling_mean" in="g" window="6" out="gm"/>
  <Node type="rolling_zscore" in="gm" window="168" out="gz"/>
  <Node type="universe" in="gz" universeId="MinCap20MVol2M_NF10" out="gu"/>
  <Node type="csznormalize" in="gu" out="Cg"/>
  <Node type="fillna" in="Cg" value="0" out="G"/>
  <Node type="load_data_resample" in="hyperliquid_usdm_usdc_volume_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="hv"/>
  <Node type="load_data_resample" in="volume_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="bq"/>
  <Node type="rolling_mean" in="hv" window="24" out="hm"/>
  <Node type="rolling_mean" in="bq" window="24" out="bm"/>
  <Node type="div" in="hm,bm" out="sh"/>
  <Node type="rolling_zscore" in="sh" window="336" out="hz"/>
  <Node type="universe" in="hz" universeId="MinCap20MVol2M_NF10" out="hu"/>
  <Node type="csznormalize" in="hu" out="Ch"/>
  <Node type="fillna" in="Ch" value="0" out="H"/>
  <Node type="add" in="G,H" out="GH"/>
  <Node type="rolling_decay" in="GH" window="24|36" out="ghd"/>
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
  <Node type="add" in="S,S" out="S2"/>
  <Node type="add" in="F,S" out="X11"/>
  <Node type="add" in="F,S2" out="X12"/>
  <Node type="universe" in="X11|X12" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 3025 · bitmeta · af-pure-stack-1 select21 · set 0
- Title: set 3020 window sweep to lower pool corr - OKX-side gap mean 3|6|12 h and z 336|504 h, liq imbalance mean 12|24 h, 1-2 weights, decay 36 and 108
- Sentence: Binance perp richness against OKX spot relative to its own weeks picks where leveraged buyers crowd, and coins whose recent liquidations were mostly forced long exits tend to rebound; each part is smoothed at its own speed and the two are summed.
- Params: `{"gm.window": "3", "gz.window": "336", "lm.window": "12"}`
- Pool corr: 0.6398961388592447  ·  mine: 0.9636361765047744
- IR estimated from pnl curve: 0.1550

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 54.1 | 132.32 | 19.92 | 11.6 | 54.0 | 53.0 |
| semiOS | 2.48 | 0.13 | 41.6 | 128.58 | 11.5 | 8.86 | 147.0 | 135.0 |
| Total | 2.29 | 0.12 | 49.86 | 131.08 | 19.92 | 10.67 | 85.0 | 80.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.63 | 0.19 | 115.94 | 120.7 | 11.71 | 26.32 |
| 2022 | 3.63 | 0.19 | 56.87 | 141.83 | 5.99 | 10.99 |
| 2023 | 1.15 | 0.06 | 18.49 | 142.97 | 7.84 | 3.54 |
| 2024 | 1.15 | 0.06 | 24.88 | 123.79 | 19.92 | 5.51 |
| 2025 | 2.67 | 0.14 | 40.35 | 125.64 | 8.79 | 8.8 |
| 2026 | 2.1 | 0.11 | 42.61 | 131.54 | 11.5 | 8.87 |
| IS | 2.29 | 0.12 | 54.1 | 132.32 | 19.92 | 11.6 |
| semiOS | 2.48 | 0.13 | 41.6 | 128.58 | 11.5 | 8.86 |
| Total | 2.29 | 0.12 | 49.86 | 131.08 | 19.92 | 10.67 |

```xml
<Nodes>
  <Node type="load_data_resample" in="okx_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="g"/>
  <Node type="rolling_mean" in="g" window="3|6|12" out="gm"/>
  <Node type="rolling_zscore" in="gm" window="336|504" out="gz"/>
  <Node type="universe" in="gz" universeId="MinCap20MVol2M_NF10" out="gu"/>
  <Node type="csznormalize" in="gu" out="Cg"/>
  <Node type="fillna" in="Cg" value="0" out="G"/>
  <Node type="rolling_decay" in="G" window="36" out="ghd"/>
  <Node type="universe" in="ghd" universeId="MinCap20MVol2M_NF10" out="ghu"/>
  <Node type="csznormalize" in="ghu" out="Fz"/>
  <Node type="fillna" in="Fz" value="0" out="F"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12|24" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="rolling_decay" in="Q" window="108" out="qd"/>
  <Node type="universe" in="qd" universeId="MinCap20MVol2M_NF10" out="qdu"/>
  <Node type="csznormalize" in="qdu" out="Qz"/>
  <Node type="fillna" in="Qz" value="0" out="S"/>
  <Node type="add" in="S,S" out="S2"/>
  <Node type="add" in="F,S2" out="X12"/>
  <Node type="universe" in="X12" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 3027 · bitmeta · af-pure-stack-1 select21 · set 2
- Title: set 3020 window sweep to lower pool corr - OKX-side gap mean 3|6|12 h and z 336|504 h, liq imbalance mean 12|24 h, 1-2 weights, decay 36 and 108
- Sentence: Binance perp richness against OKX spot relative to its own weeks picks where leveraged buyers crowd, and coins whose recent liquidations were mostly forced long exits tend to rebound; each part is smoothed at its own speed and the two are summed.
- Params: `{"gm.window": "3", "gz.window": "504", "lm.window": "12"}`
- Pool corr: 0.6338477453595217  ·  mine: 0.9595103695564609
- IR estimated from pnl curve: 0.1533

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 53.2 | 129.06 | 18.35 | 11.6 | 54.0 | 53.0 |
| semiOS | 2.48 | 0.13 | 41.86 | 123.68 | 12.37 | 9.28 | 147.0 | 135.0 |
| Total | 2.29 | 0.12 | 49.34 | 127.27 | 18.35 | 10.81 | 85.0 | 80.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 112.58 | 120.37 | 12.43 | 25.62 |
| 2022 | 3.44 | 0.18 | 53.21 | 137.22 | 6.71 | 10.62 |
| 2023 | 1.15 | 0.06 | 17.68 | 137.81 | 7.59 | 3.51 |
| 2024 | 1.34 | 0.07 | 29.07 | 120.86 | 18.35 | 6.59 |
| 2025 | 2.67 | 0.14 | 41.42 | 121.24 | 9.1 | 9.36 |
| 2026 | 1.91 | 0.1 | 42.08 | 126.13 | 12.37 | 9.14 |
| IS | 2.29 | 0.12 | 53.2 | 129.06 | 18.35 | 11.6 |
| semiOS | 2.48 | 0.13 | 41.86 | 123.68 | 12.37 | 9.28 |
| Total | 2.29 | 0.12 | 49.34 | 127.27 | 18.35 | 10.81 |

```xml
<Nodes>
  <Node type="load_data_resample" in="okx_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="g"/>
  <Node type="rolling_mean" in="g" window="3|6|12" out="gm"/>
  <Node type="rolling_zscore" in="gm" window="336|504" out="gz"/>
  <Node type="universe" in="gz" universeId="MinCap20MVol2M_NF10" out="gu"/>
  <Node type="csznormalize" in="gu" out="Cg"/>
  <Node type="fillna" in="Cg" value="0" out="G"/>
  <Node type="rolling_decay" in="G" window="36" out="ghd"/>
  <Node type="universe" in="ghd" universeId="MinCap20MVol2M_NF10" out="ghu"/>
  <Node type="csznormalize" in="ghu" out="Fz"/>
  <Node type="fillna" in="Fz" value="0" out="F"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12|24" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="rolling_decay" in="Q" window="108" out="qd"/>
  <Node type="universe" in="qd" universeId="MinCap20MVol2M_NF10" out="qdu"/>
  <Node type="csznormalize" in="qdu" out="Qz"/>
  <Node type="fillna" in="Qz" value="0" out="S"/>
  <Node type="add" in="S,S" out="S2"/>
  <Node type="add" in="F,S2" out="X12"/>
  <Node type="universe" in="X12" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 3038 · bitmeta · af-pure-stack-1 select22 · set 1
- Title: set 3020 decay sweep to lower pool corr - OKX-side gap decay 24|48|72, liq imbalance decay 72|162|243, 1-2 weights
- Sentence: Binance perp richness against OKX spot relative to its own weeks picks where leveraged buyers crowd, and coins whose recent liquidations were mostly forced long exits tend to rebound; each part is smoothed at its own speed and the two are summed.
- Params: `{"ghd.window": "24", "qd.window": "162"}`
- Pool corr: 0.6096531072382544  ·  mine: 0.9713229859226516
- IR estimated from pnl curve: 0.1601

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 50.67 | 136.2 | 15.1 | 10.5 | 53.0 | 54.0 |
| semiOS | 2.67 | 0.14 | 43.86 | 136.12 | 10.01 | 8.84 | 141.0 | 137.0 |
| Total | 2.29 | 0.12 | 48.35 | 136.18 | 15.1 | 9.94 | 83.0 | 82.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.48 | 0.13 | 84.76 | 124.66 | 14.42 | 18.63 |
| 2022 | 3.63 | 0.19 | 55.26 | 144.55 | 6.2 | 10.47 |
| 2023 | 1.15 | 0.06 | 17.91 | 147.57 | 8.23 | 3.33 |
| 2024 | 1.91 | 0.1 | 44.67 | 128.02 | 15.1 | 9.56 |
| 2025 | 2.87 | 0.15 | 42.94 | 131.79 | 5.53 | 8.93 |
| 2026 | 2.29 | 0.12 | 44.53 | 140.47 | 10.01 | 8.69 |
| IS | 2.1 | 0.11 | 50.67 | 136.2 | 15.1 | 10.5 |
| semiOS | 2.67 | 0.14 | 43.86 | 136.12 | 10.01 | 8.84 |
| Total | 2.29 | 0.12 | 48.35 | 136.18 | 15.1 | 9.94 |

```xml
<Nodes>
  <Node type="load_data_resample" in="okx_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="g"/>
  <Node type="rolling_mean" in="g" window="6" out="gm"/>
  <Node type="rolling_zscore" in="gm" window="168" out="gz"/>
  <Node type="universe" in="gz" universeId="MinCap20MVol2M_NF10" out="gu"/>
  <Node type="csznormalize" in="gu" out="Cg"/>
  <Node type="fillna" in="Cg" value="0" out="G"/>
  <Node type="rolling_decay" in="G" window="24|48|72" out="ghd"/>
  <Node type="universe" in="ghd" universeId="MinCap20MVol2M_NF10" out="ghu"/>
  <Node type="csznormalize" in="ghu" out="Fz"/>
  <Node type="fillna" in="Fz" value="0" out="F"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="rolling_decay" in="Q" window="72|162|243" out="qd"/>
  <Node type="universe" in="qd" universeId="MinCap20MVol2M_NF10" out="qdu"/>
  <Node type="csznormalize" in="qdu" out="Qz"/>
  <Node type="fillna" in="Qz" value="0" out="S"/>
  <Node type="add" in="S,S" out="S2"/>
  <Node type="add" in="F,S2" out="X12"/>
  <Node type="universe" in="X12" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 3039 · bitmeta · af-pure-stack-1 select22 · set 2
- Title: set 3020 decay sweep to lower pool corr - OKX-side gap decay 24|48|72, liq imbalance decay 72|162|243, 1-2 weights
- Sentence: Binance perp richness against OKX spot relative to its own weeks picks where leveraged buyers crowd, and coins whose recent liquidations were mostly forced long exits tend to rebound; each part is smoothed at its own speed and the two are summed.
- Params: `{"ghd.window": "24", "qd.window": "243"}`
- Pool corr: 0.5687550471352969  ·  mine: 0.9204336443406973
- IR estimated from pnl curve: 0.1583

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 46.19 | 126.3 | 24.82 | 10.22 | 53.0 | 55.0 |
| semiOS | 2.67 | 0.14 | 41.85 | 126.94 | 8.75 | 9.05 | 140.0 | 131.0 |
| Total | 2.29 | 0.12 | 44.69 | 126.52 | 24.82 | 9.81 | 82.0 | 80.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.72 | 0.09 | 56.43 | 115.75 | 24.82 | 13.36 |
| 2022 | 3.82 | 0.2 | 57.11 | 133.67 | 6.05 | 11.71 |
| 2023 | 1.53 | 0.08 | 20.32 | 136.81 | 7.07 | 4.07 |
| 2024 | 2.29 | 0.12 | 50.83 | 118.99 | 11.88 | 11.7 |
| 2025 | 2.87 | 0.15 | 42.99 | 122.78 | 5.24 | 9.59 |
| 2026 | 2.1 | 0.11 | 40.45 | 131.12 | 8.75 | 8.45 |
| IS | 2.1 | 0.11 | 46.19 | 126.3 | 24.82 | 10.22 |
| semiOS | 2.67 | 0.14 | 41.85 | 126.94 | 8.75 | 9.05 |
| Total | 2.29 | 0.12 | 44.69 | 126.52 | 24.82 | 9.81 |

```xml
<Nodes>
  <Node type="load_data_resample" in="okx_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="g"/>
  <Node type="rolling_mean" in="g" window="6" out="gm"/>
  <Node type="rolling_zscore" in="gm" window="168" out="gz"/>
  <Node type="universe" in="gz" universeId="MinCap20MVol2M_NF10" out="gu"/>
  <Node type="csznormalize" in="gu" out="Cg"/>
  <Node type="fillna" in="Cg" value="0" out="G"/>
  <Node type="rolling_decay" in="G" window="24|48|72" out="ghd"/>
  <Node type="universe" in="ghd" universeId="MinCap20MVol2M_NF10" out="ghu"/>
  <Node type="csznormalize" in="ghu" out="Fz"/>
  <Node type="fillna" in="Fz" value="0" out="F"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="rolling_decay" in="Q" window="72|162|243" out="qd"/>
  <Node type="universe" in="qd" universeId="MinCap20MVol2M_NF10" out="qdu"/>
  <Node type="csznormalize" in="qdu" out="Qz"/>
  <Node type="fillna" in="Qz" value="0" out="S"/>
  <Node type="add" in="S,S" out="S2"/>
  <Node type="add" in="F,S2" out="X12"/>
  <Node type="universe" in="X12" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 3041 · bitmeta · af-pure-stack-1 select22 · set 4
- Title: set 3020 decay sweep to lower pool corr - OKX-side gap decay 24|48|72, liq imbalance decay 72|162|243, 1-2 weights
- Sentence: Binance perp richness against OKX spot relative to its own weeks picks where leveraged buyers crowd, and coins whose recent liquidations were mostly forced long exits tend to rebound; each part is smoothed at its own speed and the two are summed.
- Params: `{"ghd.window": "48", "qd.window": "162"}`
- Pool corr: 0.6029433262773064  ·  mine: 0.9733317950844612
- IR estimated from pnl curve: 0.1537

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 49.09 | 104.32 | 15.08 | 13.2 | 53.0 | 54.0 |
| semiOS | 2.48 | 0.13 | 41.8 | 100.64 | 11.03 | 11.39 | 142.0 | 133.0 |
| Total | 2.29 | 0.12 | 46.61 | 103.09 | 15.08 | 12.58 | 83.0 | 80.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.67 | 0.14 | 84.78 | 99.02 | 12.17 | 23.46 |
| 2022 | 3.25 | 0.17 | 49.85 | 111.17 | 6.16 | 12.29 |
| 2023 | 0.76 | 0.04 | 12.38 | 110.2 | 10.58 | 3.08 |
| 2024 | 2.1 | 0.11 | 49.28 | 96.87 | 15.08 | 13.94 |
| 2025 | 2.87 | 0.15 | 41.29 | 97.89 | 6.5 | 11.56 |
| 2026 | 2.1 | 0.11 | 42.06 | 103.41 | 11.03 | 11.14 |
| IS | 2.1 | 0.11 | 49.09 | 104.32 | 15.08 | 13.2 |
| semiOS | 2.48 | 0.13 | 41.8 | 100.64 | 11.03 | 11.39 |
| Total | 2.29 | 0.12 | 46.61 | 103.09 | 15.08 | 12.58 |

```xml
<Nodes>
  <Node type="load_data_resample" in="okx_spot_usdt_binance_usdm_usdt.delta_mean_5m" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="g"/>
  <Node type="rolling_mean" in="g" window="6" out="gm"/>
  <Node type="rolling_zscore" in="gm" window="168" out="gz"/>
  <Node type="universe" in="gz" universeId="MinCap20MVol2M_NF10" out="gu"/>
  <Node type="csznormalize" in="gu" out="Cg"/>
  <Node type="fillna" in="Cg" value="0" out="G"/>
  <Node type="rolling_decay" in="G" window="24|48|72" out="ghd"/>
  <Node type="universe" in="ghd" universeId="MinCap20MVol2M_NF10" out="ghu"/>
  <Node type="csznormalize" in="ghu" out="Fz"/>
  <Node type="fillna" in="Fz" value="0" out="F"/>
  <Node type="load_data_resample" in="BinanceUsdmUsdt_Liquidations_5m.liq_imbalance" intervalTime="300000" window="12" resample_type="resample_last_valid" delay="1" out="li"/>
  <Node type="rolling_mean" in="li" window="12" out="lm"/>
  <Node type="universe" in="lm" universeId="MinCap20MVol2M_NF10" out="lmu"/>
  <Node type="csznormalize" in="lmu" out="Cl"/>
  <Node type="flip" in="Cl" out="ClN"/>
  <Node type="fillna" in="ClN" value="0" out="Q"/>
  <Node type="rolling_decay" in="Q" window="72|162|243" out="qd"/>
  <Node type="universe" in="qd" universeId="MinCap20MVol2M_NF10" out="qdu"/>
  <Node type="csznormalize" in="qdu" out="Qz"/>
  <Node type="fillna" in="Qz" value="0" out="S"/>
  <Node type="add" in="S,S" out="S2"/>
  <Node type="add" in="F,S2" out="X12"/>
  <Node type="universe" in="X12" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 3058 · bitmeta · af-pure-stack-1 select24 · set 0
- Title: decorrelate 3039 from set 2119 - OKX-side gap part plus slow long-liquidation-notional leg plus liquidation-imbalance leg (12|48 h), weights 1-1-1, 2-1-1, 1-1-2
- Sentence: Binance perp richness against OKX spot picks where leveraged buyers crowd, heavy long liquidations mark coins whose longs are still being flushed, and a tilt of recent liquidations toward forced long exits marks coins likely to rebound; each part is smoothed at its own speed and the three are summed.
- Params: `{"lm.window": "12", "Su.in": "FLS"}`
- Pool corr: 0.6173783338484868  ·  mine: 0.8556456089127347

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.67 | 0.14 | 49.47 | 128.81 | 14.09 | 10.57 | 56.0 | 47.0 |
| semiOS | 2.29 | 0.12 | 28.7 | 108.64 | 5.33 | 7.24 | 141.0 | 111.0 |
| Total | 2.48 | 0.13 | 42.4 | 122.09 | 14.09 | 9.43 | 84.0 | 68.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.72 | 0.09 | 50.31 | 141.6 | 14.09 | 9.73 |
| 2022 | 5.16 | 0.27 | 60.04 | 132.87 | 6.06 | 12.38 |
| 2023 | 2.48 | 0.13 | 26.7 | 124.07 | 3.89 | 5.9 |
| 2024 | 2.87 | 0.15 | 60.12 | 116.7 | 6.97 | 14.11 |
| 2025 | 2.48 | 0.13 | 27.77 | 106.59 | 5.27 | 7.14 |
| 2026 | 2.29 | 0.12 | 29.49 | 110.71 | 5.33 | 7.3 |
| IS | 2.67 | 0.14 | 49.47 | 128.81 | 14.09 | 10.57 |
| semiOS | 2.29 | 0.12 | 28.7 | 108.64 | 5.33 | 7.24 |
| Total | 2.48 | 0.13 | 42.4 | 122.09 | 14.09 | 9.43 |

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
  <Node type="rolling_mean" in="li" window="12|48" out="lm"/>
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
  <Node type="universe" in="FLS|F2LS|FLS2" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 3059 · bitmeta · af-pure-stack-1 select24 · set 1
- Title: decorrelate 3039 from set 2119 - OKX-side gap part plus slow long-liquidation-notional leg plus liquidation-imbalance leg (12|48 h), weights 1-1-1, 2-1-1, 1-1-2
- Sentence: Binance perp richness against OKX spot picks where leveraged buyers crowd, heavy long liquidations mark coins whose longs are still being flushed, and a tilt of recent liquidations toward forced long exits marks coins likely to rebound; each part is smoothed at its own speed and the three are summed.
- Params: `{"lm.window": "12", "Su.in": "F2LS"}`
- Pool corr: 0.5913694364979462  ·  mine: 0.8476029074357173

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.67 | 0.14 | 49.14 | 166.9 | 14.09 | 8.12 | 56.0 | 48.0 |
| semiOS | 2.1 | 0.11 | 20.58 | 146.11 | 4.47 | 3.86 | 144.0 | 109.0 |
| Total | 2.48 | 0.13 | 39.49 | 159.97 | 14.09 | 6.68 | 86.0 | 68.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.34 | 0.07 | 40.34 | 176.59 | 14.09 | 6.26 |
| 2022 | 5.73 | 0.3 | 69.69 | 177.37 | 5.09 | 10.76 |
| 2023 | 2.67 | 0.14 | 27.54 | 165.22 | 3.73 | 4.57 |
| 2024 | 2.67 | 0.14 | 58.27 | 148.42 | 10.0 | 10.76 |
| 2025 | 2.29 | 0.12 | 22.3 | 143.86 | 4.02 | 4.25 |
| 2026 | 1.72 | 0.09 | 18.78 | 148.37 | 4.47 | 3.47 |
| IS | 2.67 | 0.14 | 49.14 | 166.9 | 14.09 | 8.12 |
| semiOS | 2.1 | 0.11 | 20.58 | 146.11 | 4.47 | 3.86 |
| Total | 2.48 | 0.13 | 39.49 | 159.97 | 14.09 | 6.68 |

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
  <Node type="rolling_mean" in="li" window="12|48" out="lm"/>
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
  <Node type="universe" in="FLS|F2LS|FLS2" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 3060 · bitmeta · af-pure-stack-1 select24 · set 2
- Title: decorrelate 3039 from set 2119 - OKX-side gap part plus slow long-liquidation-notional leg plus liquidation-imbalance leg (12|48 h), weights 1-1-1, 2-1-1, 1-1-2
- Sentence: Binance perp richness against OKX spot picks where leveraged buyers crowd, heavy long liquidations mark coins whose longs are still being flushed, and a tilt of recent liquidations toward forced long exits marks coins likely to rebound; each part is smoothed at its own speed and the three are summed.
- Params: `{"lm.window": "12", "Su.in": "FLS2"}`
- Pool corr: 0.6018814054755685  ·  mine: 0.8540381246242514
- IR estimated from pnl curve: 0.1652

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 50.37 | 116.98 | 11.17 | 11.69 | 58.0 | 46.0 |
| semiOS | 2.67 | 0.14 | 38.08 | 96.54 | 6.8 | 10.8 | 144.0 | 109.0 |
| Total | 2.29 | 0.12 | 46.16 | 110.16 | 11.17 | 11.36 | 86.0 | 67.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.72 | 0.09 | 64.36 | 130.91 | 11.17 | 13.47 |
| 2022 | 4.39 | 0.23 | 54.84 | 114.12 | 5.92 | 13.17 |
| 2023 | 1.91 | 0.1 | 24.82 | 109.71 | 6.4 | 6.2 |
| 2024 | 2.67 | 0.14 | 56.99 | 113.15 | 9.66 | 13.8 |
| 2025 | 2.67 | 0.14 | 36.84 | 94.16 | 5.48 | 10.72 |
| 2026 | 2.48 | 0.13 | 39.12 | 98.94 | 6.8 | 10.83 |
| IS | 2.29 | 0.12 | 50.37 | 116.98 | 11.17 | 11.69 |
| semiOS | 2.67 | 0.14 | 38.08 | 96.54 | 6.8 | 10.8 |
| Total | 2.29 | 0.12 | 46.16 | 110.16 | 11.17 | 11.36 |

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
  <Node type="rolling_mean" in="li" window="12|48" out="lm"/>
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
  <Node type="universe" in="FLS|F2LS|FLS2" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 3073 · bitmeta · af-pure-stack-1 select26 · set 0
- Title: decorrelate from 2119 and 2336 - liquidation-imbalance 12 h at low weight (1/5 to 1/7) with OKX-side gap part and slow long-liquidation-notional leg, liq decay 243|324
- Sentence: Binance perp richness against OKX spot picks where leveraged buyers crowd, heavy long liquidations mark coins whose longs are still being flushed, and a tilt of recent liquidations toward forced long exits marks coins likely to rebound; each part is smoothed at its own speed and the three are summed.
- Params: `{"qd.window": "243", "Su.in": "F2L2S"}`
- Pool corr: 0.5948268553217598  ·  mine: 0.972000020511296
- IR estimated from pnl curve: 0.1472

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 45.89 | 135.98 | 22.45 | 9.27 | 55.0 | 48.0 |
| semiOS | 1.91 | 0.1 | 21.72 | 115.84 | 5.53 | 5.14 | 140.0 | 112.0 |
| Total | 2.29 | 0.12 | 37.68 | 129.27 | 22.45 | 7.86 | 83.0 | 69.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.34 | 0.07 | 41.5 | 145.84 | 22.45 | 7.8 |
| 2022 | 5.16 | 0.27 | 60.86 | 142.55 | 5.78 | 11.7 |
| 2023 | 2.87 | 0.15 | 27.75 | 131.59 | 3.77 | 5.78 |
| 2024 | 2.67 | 0.14 | 52.61 | 123.93 | 8.27 | 11.63 |
| 2025 | 1.91 | 0.1 | 20.94 | 113.78 | 5.53 | 5.04 |
| 2026 | 1.91 | 0.1 | 22.42 | 117.92 | 4.41 | 5.21 |
| IS | 2.48 | 0.13 | 45.89 | 135.98 | 22.45 | 9.27 |
| semiOS | 1.91 | 0.1 | 21.72 | 115.84 | 5.53 | 5.14 |
| Total | 2.29 | 0.12 | 37.68 | 129.27 | 22.45 | 7.86 |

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
  <Node type="rolling_decay" in="Q" window="243|324" out="qd"/>
  <Node type="universe" in="qd" universeId="MinCap20MVol2M_NF10" out="qdu"/>
  <Node type="csznormalize" in="qdu" out="Qz"/>
  <Node type="fillna" in="Qz" value="0" out="S"/>
  <Node type="add" in="F,L" out="FL"/>
  <Node type="add" in="FL,S" out="FLS"/>
  <Node type="add" in="FLS,F" out="F2LS"/>
  <Node type="add" in="F2LS,L" out="F2L2S"/>
  <Node type="add" in="F2L2S,F" out="F3L2S"/>
  <Node type="add" in="F2L2S,L" out="F2L3S"/>
  <Node type="add" in="F3L2S,L" out="F3L3S"/>
  <Node type="universe" in="F2L2S|F3L2S|F2L3S|F3L3S" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 3074 · bitmeta · af-pure-stack-1 select26 · set 1
- Title: decorrelate from 2119 and 2336 - liquidation-imbalance 12 h at low weight (1/5 to 1/7) with OKX-side gap part and slow long-liquidation-notional leg, liq decay 243|324
- Sentence: Binance perp richness against OKX spot picks where leveraged buyers crowd, heavy long liquidations mark coins whose longs are still being flushed, and a tilt of recent liquidations toward forced long exits marks coins likely to rebound; each part is smoothed at its own speed and the three are summed.
- Params: `{"qd.window": "243", "Su.in": "F3L2S"}`
- Pool corr: 0.5482226197785885  ·  mine: 0.9500387523862143
- IR estimated from pnl curve: 0.1474

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 45.98 | 159.43 | 22.45 | 7.96 | 55.0 | 48.0 |
| semiOS | 1.91 | 0.1 | 17.85 | 138.82 | 5.66 | 3.52 | 142.0 | 111.0 |
| Total | 2.29 | 0.12 | 36.46 | 152.56 | 22.45 | 6.45 | 84.0 | 69.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.15 | 0.06 | 33.29 | 168.55 | 22.45 | 5.41 |
| 2022 | 5.73 | 0.3 | 67.02 | 170.04 | 5.1 | 10.8 |
| 2023 | 2.87 | 0.15 | 28.31 | 157.32 | 4.19 | 4.93 |
| 2024 | 2.48 | 0.13 | 54.47 | 141.81 | 9.56 | 10.52 |
| 2025 | 1.91 | 0.1 | 18.76 | 136.6 | 5.66 | 3.76 |
| 2026 | 1.53 | 0.08 | 16.88 | 141.06 | 4.03 | 3.28 |
| IS | 2.48 | 0.13 | 45.98 | 159.43 | 22.45 | 7.96 |
| semiOS | 1.91 | 0.1 | 17.85 | 138.82 | 5.66 | 3.52 |
| Total | 2.29 | 0.12 | 36.46 | 152.56 | 22.45 | 6.45 |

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
  <Node type="rolling_decay" in="Q" window="243|324" out="qd"/>
  <Node type="universe" in="qd" universeId="MinCap20MVol2M_NF10" out="qdu"/>
  <Node type="csznormalize" in="qdu" out="Qz"/>
  <Node type="fillna" in="Qz" value="0" out="S"/>
  <Node type="add" in="F,L" out="FL"/>
  <Node type="add" in="FL,S" out="FLS"/>
  <Node type="add" in="FLS,F" out="F2LS"/>
  <Node type="add" in="F2LS,L" out="F2L2S"/>
  <Node type="add" in="F2L2S,F" out="F3L2S"/>
  <Node type="add" in="F2L2S,L" out="F2L3S"/>
  <Node type="add" in="F3L2S,L" out="F3L3S"/>
  <Node type="universe" in="F2L2S|F3L2S|F2L3S|F3L3S" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 3077 · bitmeta · af-pure-stack-1 select26 · set 4
- Title: decorrelate from 2119 and 2336 - liquidation-imbalance 12 h at low weight (1/5 to 1/7) with OKX-side gap part and slow long-liquidation-notional leg, liq decay 243|324
- Sentence: Binance perp richness against OKX spot picks where leveraged buyers crowd, heavy long liquidations mark coins whose longs are still being flushed, and a tilt of recent liquidations toward forced long exits marks coins likely to rebound; each part is smoothed at its own speed and the three are summed.
- Params: `{"qd.window": "324", "Su.in": "F2L2S"}`
- Pool corr: 0.6014407573283388  ·  mine: 0.9686694952410457
- IR estimated from pnl curve: 0.1444

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 44.34 | 135.82 | 22.45 | 8.98 | 55.0 | 48.0 |
| semiOS | 1.91 | 0.1 | 21.14 | 115.3 | 5.86 | 5.03 | 140.0 | 112.0 |
| Total | 2.29 | 0.12 | 36.46 | 128.98 | 22.45 | 7.62 | 83.0 | 69.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.15 | 0.06 | 37.93 | 146.61 | 22.45 | 7.09 |
| 2022 | 5.16 | 0.27 | 60.56 | 142.17 | 5.71 | 11.67 |
| 2023 | 2.87 | 0.15 | 27.5 | 130.98 | 3.92 | 5.75 |
| 2024 | 2.67 | 0.14 | 50.54 | 123.49 | 8.15 | 11.21 |
| 2025 | 1.91 | 0.1 | 20.85 | 113.29 | 5.86 | 5.04 |
| 2026 | 1.91 | 0.1 | 21.36 | 117.31 | 4.13 | 4.99 |
| IS | 2.48 | 0.13 | 44.34 | 135.82 | 22.45 | 8.98 |
| semiOS | 1.91 | 0.1 | 21.14 | 115.3 | 5.86 | 5.03 |
| Total | 2.29 | 0.12 | 36.46 | 128.98 | 22.45 | 7.62 |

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
  <Node type="rolling_decay" in="Q" window="243|324" out="qd"/>
  <Node type="universe" in="qd" universeId="MinCap20MVol2M_NF10" out="qdu"/>
  <Node type="csznormalize" in="qdu" out="Qz"/>
  <Node type="fillna" in="Qz" value="0" out="S"/>
  <Node type="add" in="F,L" out="FL"/>
  <Node type="add" in="FL,S" out="FLS"/>
  <Node type="add" in="FLS,F" out="F2LS"/>
  <Node type="add" in="F2LS,L" out="F2L2S"/>
  <Node type="add" in="F2L2S,F" out="F3L2S"/>
  <Node type="add" in="F2L2S,L" out="F2L3S"/>
  <Node type="add" in="F3L2S,L" out="F3L3S"/>
  <Node type="universe" in="F2L2S|F3L2S|F2L3S|F3L3S" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```

## set_id 3078 · bitmeta · af-pure-stack-1 select26 · set 5
- Title: decorrelate from 2119 and 2336 - liquidation-imbalance 12 h at low weight (1/5 to 1/7) with OKX-side gap part and slow long-liquidation-notional leg, liq decay 243|324
- Sentence: Binance perp richness against OKX spot picks where leveraged buyers crowd, heavy long liquidations mark coins whose longs are still being flushed, and a tilt of recent liquidations toward forced long exits marks coins likely to rebound; each part is smoothed at its own speed and the three are summed.
- Params: `{"qd.window": "324", "Su.in": "F3L2S"}`
- Pool corr: 0.5556302021802245  ·  mine: 0.94929442625228
- IR estimated from pnl curve: 0.1446

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.48 | 0.13 | 44.52 | 159.52 | 22.45 | 7.72 | 55.0 | 48.0 |
| semiOS | 1.72 | 0.09 | 17.37 | 138.46 | 5.94 | 3.44 | 142.0 | 111.0 |
| Total | 2.29 | 0.12 | 35.32 | 152.5 | 22.45 | 6.26 | 84.0 | 69.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 0.96 | 0.05 | 28.87 | 170.04 | 22.45 | 4.65 |
| 2022 | 5.54 | 0.29 | 66.76 | 169.86 | 5.03 | 10.77 |
| 2023 | 2.87 | 0.15 | 28.09 | 156.93 | 4.29 | 4.9 |
| 2024 | 2.48 | 0.13 | 53.53 | 141.24 | 9.27 | 10.38 |
| 2025 | 1.91 | 0.1 | 18.69 | 136.31 | 5.94 | 3.76 |
| 2026 | 1.53 | 0.08 | 16.0 | 140.63 | 3.81 | 3.12 |
| IS | 2.48 | 0.13 | 44.52 | 159.52 | 22.45 | 7.72 |
| semiOS | 1.72 | 0.09 | 17.37 | 138.46 | 5.94 | 3.44 |
| Total | 2.29 | 0.12 | 35.32 | 152.5 | 22.45 | 6.26 |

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
  <Node type="rolling_decay" in="Q" window="243|324" out="qd"/>
  <Node type="universe" in="qd" universeId="MinCap20MVol2M_NF10" out="qdu"/>
  <Node type="csznormalize" in="qdu" out="Qz"/>
  <Node type="fillna" in="Qz" value="0" out="S"/>
  <Node type="add" in="F,L" out="FL"/>
  <Node type="add" in="FL,S" out="FLS"/>
  <Node type="add" in="FLS,F" out="F2LS"/>
  <Node type="add" in="F2LS,L" out="F2L2S"/>
  <Node type="add" in="F2L2S,F" out="F3L2S"/>
  <Node type="add" in="F2L2S,L" out="F2L3S"/>
  <Node type="add" in="F3L2S,L" out="F3L3S"/>
  <Node type="universe" in="F2L2S|F3L2S|F2L3S|F3L3S" universeId="MinCap20MVol2M_NF10" out="Su"/>
  <Node type="csznormalize" in="Su" out="alpha"/>
</Nodes>
```
