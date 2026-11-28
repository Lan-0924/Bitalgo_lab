# Alpha candidates (2026-11-28 19:45)

Every set below passed the criteria in config.yaml. Nothing has been submitted. Submit one with `alphaflow approve <set_id>`.

## set_id 2 · bitmeta · coinbase-cex-holding-claude-1 select10 · set 0 · SUBMITTED
- Title: imported coinbase-cex-holding-claude-1/select10
- Sentence: Short coins whose Base exchange inventory is high versus recent weeks, long coins whose inventory piles onto one exchange and one wallet
- Params: `{"ZT.window": "168", "D.window": "72"}`
- Pool corr: 0.17158598199581626  ·  mine: 0.10989464462356216
- Custom start date: 20240101
- IR estimated from pnl curve: 0.1031

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 74.15 | 48.64 | 13.71 | 41.77 | 3.0 | 3.0 |
| semiOS | 2.29 | 0.12 | 59.04 | 61.62 | 18.72 | 25.98 | 12.0 | 12.0 |
| Total | 2.1 | 0.11 | 62.88 | 57.28 | 18.72 | 30.57 | 9.0 | 9.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 2.1 | 0.11 | 70.1 | 48.59 | 13.71 | 39.53 |
| 2025 | 1.91 | 0.1 | 45.61 | 58.07 | 18.72 | 21.52 |
| 2026 | 3.25 | 0.17 | 72.93 | 65.18 | 5.27 | 30.65 |
| IS | 2.1 | 0.11 | 74.15 | 48.64 | 13.71 | 41.77 |
| semiOS | 2.29 | 0.12 | 59.04 | 61.62 | 18.72 | 25.98 |
| Total | 2.1 | 0.11 | 62.88 | 57.28 | 18.72 | 30.57 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- H: coins held on all exchange wallets, C: share on a single exchange, T: share of the largest wallet -->
      <Node type="load_template_data" name="coinbase.cex.holding" unit="shares" exchange="all" class="all" out="H"/>
      <Node type="load_template_data" name="coinbase.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="coinbase.cex.top_share" exchange="all" class="all" out="T"/>
      <!-- inventory high against its own recent weeks: coins ready to be sold -->
      <Node type="rolling_zscore" in="H" window="480" out="ZH"/>
      <!-- inventory piling onto one exchange and one wallet against its week -->
      <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
      <Node type="rolling_zscore" in="T" window="168|336" out="ZT"/>
      <Node type="universe" in="ZH" universeId="MinCap20MVol2M_NF10" out="UH"/>
      <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
      <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
      <Node type="csrank" in="UH" out="RH"/>
      <Node type="csrank" in="UC" out="RC"/>
      <Node type="csrank" in="UT" out="RT"/>
      <Node type="flip" in="RH" out="FH"/>
      <Node type="add" in="FH,RC" out="A1"/>
      <Node type="add" in="A1,RT" out="A"/>
      <Node type="rolling_decay" in="A" window="72|96|120" out="D"/>
      <Node type="universe" in="D" universeId="MinCap20MVol2M_NF10" out="Du"/>
      <Node type="csznormalize" in="Du" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 3 · bitmeta · coinbase-cex-holding-claude-1 select10 · set 1
- Title: imported coinbase-cex-holding-claude-1/select10
- Sentence: Short coins whose Base exchange inventory is high versus recent weeks, long coins whose inventory piles onto one exchange and one wallet
- Params: `{"ZT.window": "168", "D.window": "96"}`
- Pool corr: 0.18169461613782964  ·  mine: 0.1345065489885763
- Custom start date: 20240101
- IR estimated from pnl curve: 0.0991

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 64.47 | 42.04 | 14.75 | 42.01 | 3.0 | 3.0 |
| semiOS | 2.48 | 0.13 | 58.32 | 55.24 | 17.72 | 28.91 | 12.0 | 11.0 |
| Total | 2.1 | 0.11 | 59.1 | 50.84 | 17.72 | 32.43 | 9.0 | 8.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 1.72 | 0.09 | 60.19 | 42.02 | 14.75 | 39.24 |
| 2025 | 2.29 | 0.12 | 54.61 | 51.73 | 17.72 | 28.92 |
| 2026 | 2.67 | 0.14 | 62.5 | 58.76 | 5.65 | 29.14 |
| IS | 1.72 | 0.09 | 64.47 | 42.04 | 14.75 | 42.01 |
| semiOS | 2.48 | 0.13 | 58.32 | 55.24 | 17.72 | 28.91 |
| Total | 2.1 | 0.11 | 59.1 | 50.84 | 17.72 | 32.43 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- H: coins held on all exchange wallets, C: share on a single exchange, T: share of the largest wallet -->
      <Node type="load_template_data" name="coinbase.cex.holding" unit="shares" exchange="all" class="all" out="H"/>
      <Node type="load_template_data" name="coinbase.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="coinbase.cex.top_share" exchange="all" class="all" out="T"/>
      <!-- inventory high against its own recent weeks: coins ready to be sold -->
      <Node type="rolling_zscore" in="H" window="480" out="ZH"/>
      <!-- inventory piling onto one exchange and one wallet against its week -->
      <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
      <Node type="rolling_zscore" in="T" window="168|336" out="ZT"/>
      <Node type="universe" in="ZH" universeId="MinCap20MVol2M_NF10" out="UH"/>
      <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
      <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
      <Node type="csrank" in="UH" out="RH"/>
      <Node type="csrank" in="UC" out="RC"/>
      <Node type="csrank" in="UT" out="RT"/>
      <Node type="flip" in="RH" out="FH"/>
      <Node type="add" in="FH,RC" out="A1"/>
      <Node type="add" in="A1,RT" out="A"/>
      <Node type="rolling_decay" in="A" window="72|96|120" out="D"/>
      <Node type="universe" in="D" universeId="MinCap20MVol2M_NF10" out="Du"/>
      <Node type="csznormalize" in="Du" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 34 · bitmeta · af-bsc-cex-flow-claude-1 select2 · set 0
- Title: robust_probe of idea 5 set 0
- Sentence: BSC hot exchange wallets receiving a coin over hours and days plus cross venue shuffling signal coming selling, short it
- Params: `{"rg.window": "16"}`
- Pool corr: 0.43516384599957864  ·  mine: 0.9033121713728762
- IR estimated from pnl curve: 0.1346

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.53 | 0.08 | 32.44 | 216.9 | 16.18 | 4.41 | 18.0 | 18.0 |
| semiOS | 2.48 | 0.13 | 32.38 | 230.98 | 8.65 | 3.81 | 34.0 | 35.0 |
| Total | 1.91 | 0.1 | 32.4 | 221.59 | 16.18 | 4.21 | 23.0 | 24.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 92.58 | 193.85 | 12.78 | 13.08 |
| 2022 | 0.38 | 0.02 | 4.69 | 231.29 | 16.18 | 0.56 |
| 2023 | 2.1 | 0.11 | 21.4 | 225.57 | 6.74 | 2.6 |
| 2024 | 0.76 | 0.04 | 11.1 | 216.84 | 11.51 | 1.4 |
| 2025 | 3.06 | 0.16 | 45.85 | 235.27 | 8.03 | 5.34 |
| 2026 | 1.15 | 0.06 | 18.81 | 226.7 | 8.65 | 2.27 |
| IS | 1.53 | 0.08 | 32.44 | 216.9 | 16.18 | 4.41 |
| semiOS | 2.48 | 0.13 | 32.38 | 230.98 | 8.65 | 3.81 |
| Total | 1.91 | 0.1 | 32.4 | 221.59 | 16.18 | 4.21 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- hot wallet breadth day H and hour Ph, crossvenue X, plus a fourth leg -->
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" out="G"/>
      <Node type="rolling_sum" in="G" window="16|24|36" out="rg"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" class="hot" out="Gh"/>
      <Node type="rolling_sum" in="Gh" window="24" out="rgh"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="24" out="Hsd"/>
      <Node type="rolling_sum" in="Ht" window="24" out="Hst"/>
      <Node type="div" in="Hsd,Hst" out="Hr"/>
      <Node type="rolling_decay" in="Hr" window="72" out="Hy"/>
      <Node type="universe" in="Hy" universeId="MinCap20MVol2M_NF10" out="Hu"/>
      <Node type="csrank" in="Hu" out="Hk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" out="Xx"/>
      <Node type="rolling_sum" in="Xx" window="24" out="Xsx"/>
      <Node type="div" in="Xsx,rg" out="Xr"/>
      <Node type="rolling_decay" in="Xr" window="72" out="Xy"/>
      <Node type="universe" in="Xy" universeId="MinCap20MVol2M_NF10" out="Xu"/>
      <Node type="csrank" in="Xu" out="Xk"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" class="hot" out="Phi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" class="hot" out="Pho"/>
      <Node type="flip" in="Pho" out="Phn"/>
      <Node type="add" in="Phi,Phn" out="Phd"/>
      <Node type="add" in="Phi,Pho" out="Pht"/>
      <Node type="rolling_sum" in="Phd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Pht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="24" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="net" unit="shares" class="hot" out="Ahx"/>
      <Node type="rolling_sum" in="Ahx" window="24" out="Ahsx"/>
      <Node type="div" in="Ahsx,rgh" out="Ahr"/>
      <Node type="rolling_decay" in="Ahr" window="72" out="Ahy"/>
      <Node type="universe" in="Ahy" universeId="MinCap20MVol2M_NF10" out="Ahu"/>
      <Node type="csrank" in="Ahu" out="Ahk"/>
      <Node type="load_template_data" name="bsc.cex.largest" side="in" unit="shares" class="hot" out="Dhi"/>
      <Node type="load_template_data" name="bsc.cex.largest" side="out" unit="shares" class="hot" out="Dho"/>
      <Node type="flip" in="Dho" out="Dhn"/>
      <Node type="add" in="Dhi,Dhn" out="Dhd"/>
      <Node type="add" in="Dhi,Dho" out="Dht"/>
      <Node type="rolling_sum" in="Dhd" window="24" out="Dhsd"/>
      <Node type="rolling_sum" in="Dht" window="24" out="Dhst"/>
      <Node type="div" in="Dhsd,Dhst" out="Dhr"/>
      <Node type="rolling_decay" in="Dhr" window="48|72|108" out="Dhy"/>
      <Node type="universe" in="Dhy" universeId="MinCap20MVol2M_NF10" out="Dhu"/>
      <Node type="csrank" in="Dhu" out="Dhk"/>
      <Node type="add" in="Hk,Xk" out="s1"/>
      <Node type="add" in="s1,Phk" out="s2"/>
      <Node type="add" in="s2,Phk" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="csznormalize" in="S" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 35 · bitmeta · af-bsc-cex-flow-claude-1 select2 · set 1
- Title: robust_probe of idea 5 set 0
- Sentence: BSC hot exchange wallets receiving a coin over hours and days plus cross venue shuffling signal coming selling, short it
- Params: `{"rg.window": "24"}`
- Pool corr: 0.426817211303026  ·  mine: 0.8923715461191388
- IR estimated from pnl curve: 0.1368

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 32.96 | 216.54 | 16.1 | 4.49 | 18.0 | 18.0 |
| semiOS | 2.48 | 0.13 | 32.63 | 230.11 | 10.32 | 3.86 | 34.0 | 35.0 |
| Total | 1.91 | 0.1 | 32.84 | 221.05 | 16.1 | 4.28 | 23.0 | 24.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 93.51 | 193.56 | 12.98 | 13.24 |
| 2022 | 0.38 | 0.02 | 4.05 | 231.77 | 16.1 | 0.48 |
| 2023 | 2.29 | 0.12 | 22.77 | 224.88 | 6.64 | 2.77 |
| 2024 | 0.76 | 0.04 | 11.56 | 215.88 | 11.56 | 1.47 |
| 2025 | 3.25 | 0.17 | 46.64 | 233.97 | 8.53 | 5.46 |
| 2026 | 1.15 | 0.06 | 18.53 | 226.27 | 10.32 | 2.24 |
| IS | 1.72 | 0.09 | 32.96 | 216.54 | 16.1 | 4.49 |
| semiOS | 2.48 | 0.13 | 32.63 | 230.11 | 10.32 | 3.86 |
| Total | 1.91 | 0.1 | 32.84 | 221.05 | 16.1 | 4.28 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- hot wallet breadth day H and hour Ph, crossvenue X, plus a fourth leg -->
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" out="G"/>
      <Node type="rolling_sum" in="G" window="16|24|36" out="rg"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" class="hot" out="Gh"/>
      <Node type="rolling_sum" in="Gh" window="24" out="rgh"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="24" out="Hsd"/>
      <Node type="rolling_sum" in="Ht" window="24" out="Hst"/>
      <Node type="div" in="Hsd,Hst" out="Hr"/>
      <Node type="rolling_decay" in="Hr" window="72" out="Hy"/>
      <Node type="universe" in="Hy" universeId="MinCap20MVol2M_NF10" out="Hu"/>
      <Node type="csrank" in="Hu" out="Hk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" out="Xx"/>
      <Node type="rolling_sum" in="Xx" window="24" out="Xsx"/>
      <Node type="div" in="Xsx,rg" out="Xr"/>
      <Node type="rolling_decay" in="Xr" window="72" out="Xy"/>
      <Node type="universe" in="Xy" universeId="MinCap20MVol2M_NF10" out="Xu"/>
      <Node type="csrank" in="Xu" out="Xk"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" class="hot" out="Phi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" class="hot" out="Pho"/>
      <Node type="flip" in="Pho" out="Phn"/>
      <Node type="add" in="Phi,Phn" out="Phd"/>
      <Node type="add" in="Phi,Pho" out="Pht"/>
      <Node type="rolling_sum" in="Phd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Pht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="24" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="net" unit="shares" class="hot" out="Ahx"/>
      <Node type="rolling_sum" in="Ahx" window="24" out="Ahsx"/>
      <Node type="div" in="Ahsx,rgh" out="Ahr"/>
      <Node type="rolling_decay" in="Ahr" window="72" out="Ahy"/>
      <Node type="universe" in="Ahy" universeId="MinCap20MVol2M_NF10" out="Ahu"/>
      <Node type="csrank" in="Ahu" out="Ahk"/>
      <Node type="load_template_data" name="bsc.cex.largest" side="in" unit="shares" class="hot" out="Dhi"/>
      <Node type="load_template_data" name="bsc.cex.largest" side="out" unit="shares" class="hot" out="Dho"/>
      <Node type="flip" in="Dho" out="Dhn"/>
      <Node type="add" in="Dhi,Dhn" out="Dhd"/>
      <Node type="add" in="Dhi,Dho" out="Dht"/>
      <Node type="rolling_sum" in="Dhd" window="24" out="Dhsd"/>
      <Node type="rolling_sum" in="Dht" window="24" out="Dhst"/>
      <Node type="div" in="Dhsd,Dhst" out="Dhr"/>
      <Node type="rolling_decay" in="Dhr" window="48|72|108" out="Dhy"/>
      <Node type="universe" in="Dhy" universeId="MinCap20MVol2M_NF10" out="Dhu"/>
      <Node type="csrank" in="Dhu" out="Dhk"/>
      <Node type="add" in="Hk,Xk" out="s1"/>
      <Node type="add" in="s1,Phk" out="s2"/>
      <Node type="add" in="s2,Phk" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="csznormalize" in="S" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 37 · bitmeta · af-bsc-cex-flow-claude-1 select3 · set 0
- Title: robust_probe of idea 5 set 1
- Sentence: BSC hot exchange wallets receiving a coin over hours and days plus cross venue shuffling signal coming selling, short it
- Params: `{"rg.window": "16"}`
- Pool corr: 0.34466657398795353  ·  mine: 0.9125819666761769
- IR estimated from pnl curve: 0.1356

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.53 | 0.08 | 33.36 | 161.4 | 21.05 | 6.01 | 18.0 | 18.0 |
| semiOS | 2.67 | 0.14 | 36.12 | 183.07 | 9.72 | 5.38 | 33.0 | 36.0 |
| Total | 1.91 | 0.1 | 34.25 | 168.62 | 21.05 | 5.79 | 23.0 | 24.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.25 | 0.17 | 93.34 | 147.24 | 12.05 | 17.37 |
| 2022 | 0.19 | 0.01 | 2.54 | 170.12 | 21.05 | 0.41 |
| 2023 | 2.48 | 0.13 | 26.03 | 164.81 | 4.39 | 4.33 |
| 2024 | 0.76 | 0.04 | 11.4 | 163.42 | 11.31 | 1.91 |
| 2025 | 3.25 | 0.17 | 46.55 | 186.3 | 5.84 | 6.85 |
| 2026 | 1.53 | 0.08 | 25.63 | 179.85 | 9.72 | 3.9 |
| IS | 1.53 | 0.08 | 33.36 | 161.4 | 21.05 | 6.01 |
| semiOS | 2.67 | 0.14 | 36.12 | 183.07 | 9.72 | 5.38 |
| Total | 1.91 | 0.1 | 34.25 | 168.62 | 21.05 | 5.79 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- hot wallet breadth day H and hour Ph, crossvenue X, plus a fourth leg -->
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" out="G"/>
      <Node type="rolling_sum" in="G" window="16|24|36" out="rg"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" class="hot" out="Gh"/>
      <Node type="rolling_sum" in="Gh" window="24" out="rgh"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="24" out="Hsd"/>
      <Node type="rolling_sum" in="Ht" window="24" out="Hst"/>
      <Node type="div" in="Hsd,Hst" out="Hr"/>
      <Node type="rolling_decay" in="Hr" window="72" out="Hy"/>
      <Node type="universe" in="Hy" universeId="MinCap20MVol2M_NF10" out="Hu"/>
      <Node type="csrank" in="Hu" out="Hk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" out="Xx"/>
      <Node type="rolling_sum" in="Xx" window="24" out="Xsx"/>
      <Node type="div" in="Xsx,rg" out="Xr"/>
      <Node type="rolling_decay" in="Xr" window="72" out="Xy"/>
      <Node type="universe" in="Xy" universeId="MinCap20MVol2M_NF10" out="Xu"/>
      <Node type="csrank" in="Xu" out="Xk"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" class="hot" out="Phi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" class="hot" out="Pho"/>
      <Node type="flip" in="Pho" out="Phn"/>
      <Node type="add" in="Phi,Phn" out="Phd"/>
      <Node type="add" in="Phi,Pho" out="Pht"/>
      <Node type="rolling_sum" in="Phd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Pht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="24" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="net" unit="shares" class="hot" out="Ahx"/>
      <Node type="rolling_sum" in="Ahx" window="24" out="Ahsx"/>
      <Node type="div" in="Ahsx,rgh" out="Ahr"/>
      <Node type="rolling_decay" in="Ahr" window="72" out="Ahy"/>
      <Node type="universe" in="Ahy" universeId="MinCap20MVol2M_NF10" out="Ahu"/>
      <Node type="csrank" in="Ahu" out="Ahk"/>
      <Node type="load_template_data" name="bsc.cex.largest" side="in" unit="shares" class="hot" out="Dhi"/>
      <Node type="load_template_data" name="bsc.cex.largest" side="out" unit="shares" class="hot" out="Dho"/>
      <Node type="flip" in="Dho" out="Dhn"/>
      <Node type="add" in="Dhi,Dhn" out="Dhd"/>
      <Node type="add" in="Dhi,Dho" out="Dht"/>
      <Node type="rolling_sum" in="Dhd" window="24" out="Dhsd"/>
      <Node type="rolling_sum" in="Dht" window="24" out="Dhst"/>
      <Node type="div" in="Dhsd,Dhst" out="Dhr"/>
      <Node type="rolling_decay" in="Dhr" window="48|72|108" out="Dhy"/>
      <Node type="universe" in="Dhy" universeId="MinCap20MVol2M_NF10" out="Dhu"/>
      <Node type="csrank" in="Dhu" out="Dhk"/>
      <Node type="add" in="Hk,Xk" out="s1"/>
      <Node type="add" in="s1,Phk" out="s2"/>
      <Node type="add" in="s2,Xk" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="csznormalize" in="S" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 38 · bitmeta · af-bsc-cex-flow-claude-1 select3 · set 1
- Title: robust_probe of idea 5 set 1
- Sentence: BSC hot exchange wallets receiving a coin over hours and days plus cross venue shuffling signal coming selling, short it
- Params: `{"rg.window": "24"}`
- Pool corr: 0.3253868121972704  ·  mine: 0.950688897822408
- IR estimated from pnl curve: 0.1352

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 33.69 | 159.72 | 21.22 | 6.14 | 18.0 | 18.0 |
| semiOS | 2.67 | 0.14 | 34.39 | 177.68 | 12.0 | 5.28 | 33.0 | 35.0 |
| Total | 1.91 | 0.1 | 33.89 | 165.7 | 21.22 | 5.84 | 23.0 | 24.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 94.41 | 145.84 | 12.49 | 17.74 |
| 2022 | 0.19 | 0.01 | 1.5 | 170.31 | 21.22 | 0.24 |
| 2023 | 2.67 | 0.14 | 28.14 | 162.55 | 4.32 | 4.74 |
| 2024 | 0.76 | 0.04 | 10.6 | 160.13 | 11.65 | 1.81 |
| 2025 | 3.25 | 0.17 | 46.31 | 180.28 | 7.31 | 7.04 |
| 2026 | 1.34 | 0.07 | 22.39 | 175.09 | 12.0 | 3.5 |
| IS | 1.72 | 0.09 | 33.69 | 159.72 | 21.22 | 6.14 |
| semiOS | 2.67 | 0.14 | 34.39 | 177.68 | 12.0 | 5.28 |
| Total | 1.91 | 0.1 | 33.89 | 165.7 | 21.22 | 5.84 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- hot wallet breadth day H and hour Ph, crossvenue X, plus a fourth leg -->
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" out="G"/>
      <Node type="rolling_sum" in="G" window="16|24|36" out="rg"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" class="hot" out="Gh"/>
      <Node type="rolling_sum" in="Gh" window="24" out="rgh"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="24" out="Hsd"/>
      <Node type="rolling_sum" in="Ht" window="24" out="Hst"/>
      <Node type="div" in="Hsd,Hst" out="Hr"/>
      <Node type="rolling_decay" in="Hr" window="72" out="Hy"/>
      <Node type="universe" in="Hy" universeId="MinCap20MVol2M_NF10" out="Hu"/>
      <Node type="csrank" in="Hu" out="Hk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" out="Xx"/>
      <Node type="rolling_sum" in="Xx" window="24" out="Xsx"/>
      <Node type="div" in="Xsx,rg" out="Xr"/>
      <Node type="rolling_decay" in="Xr" window="72" out="Xy"/>
      <Node type="universe" in="Xy" universeId="MinCap20MVol2M_NF10" out="Xu"/>
      <Node type="csrank" in="Xu" out="Xk"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" class="hot" out="Phi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" class="hot" out="Pho"/>
      <Node type="flip" in="Pho" out="Phn"/>
      <Node type="add" in="Phi,Phn" out="Phd"/>
      <Node type="add" in="Phi,Pho" out="Pht"/>
      <Node type="rolling_sum" in="Phd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Pht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="24" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="net" unit="shares" class="hot" out="Ahx"/>
      <Node type="rolling_sum" in="Ahx" window="24" out="Ahsx"/>
      <Node type="div" in="Ahsx,rgh" out="Ahr"/>
      <Node type="rolling_decay" in="Ahr" window="72" out="Ahy"/>
      <Node type="universe" in="Ahy" universeId="MinCap20MVol2M_NF10" out="Ahu"/>
      <Node type="csrank" in="Ahu" out="Ahk"/>
      <Node type="load_template_data" name="bsc.cex.largest" side="in" unit="shares" class="hot" out="Dhi"/>
      <Node type="load_template_data" name="bsc.cex.largest" side="out" unit="shares" class="hot" out="Dho"/>
      <Node type="flip" in="Dho" out="Dhn"/>
      <Node type="add" in="Dhi,Dhn" out="Dhd"/>
      <Node type="add" in="Dhi,Dho" out="Dht"/>
      <Node type="rolling_sum" in="Dhd" window="24" out="Dhsd"/>
      <Node type="rolling_sum" in="Dht" window="24" out="Dhst"/>
      <Node type="div" in="Dhsd,Dhst" out="Dhr"/>
      <Node type="rolling_decay" in="Dhr" window="48|72|108" out="Dhy"/>
      <Node type="universe" in="Dhy" universeId="MinCap20MVol2M_NF10" out="Dhu"/>
      <Node type="csrank" in="Dhu" out="Dhk"/>
      <Node type="add" in="Hk,Xk" out="s1"/>
      <Node type="add" in="s1,Phk" out="s2"/>
      <Node type="add" in="s2,Xk" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="csznormalize" in="S" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 122 · bitmeta · af-bsc-cex-flow-claude-1 select4 · set 0
- Title: sweep of idea 12 set 2
- Sentence: BSC hot exchange wallets receiving a coin over hours and days plus cross venue shuffling signal coming selling, short it
- Params: `{"rg.window": "24", "Phy.window": "16"}`
- Pool corr: 0.28956466266583025  ·  mine: 0.16866960534739003
- IR estimated from pnl curve: 0.1330

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.53 | 0.08 | 32.1 | 191.09 | 21.32 | 4.97 | 18.0 | 19.0 |
| semiOS | 2.67 | 0.14 | 34.22 | 213.2 | 12.28 | 4.36 | 35.0 | 38.0 |
| Total | 1.91 | 0.1 | 32.78 | 198.45 | 21.32 | 4.76 | 24.0 | 25.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.25 | 0.17 | 91.31 | 170.36 | 12.2 | 14.68 |
| 2022 | 0.0 | 0.0 | 0.71 | 205.66 | 21.32 | 0.09 |
| 2023 | 2.29 | 0.12 | 24.77 | 196.35 | 5.62 | 3.46 |
| 2024 | 0.76 | 0.04 | 11.52 | 191.93 | 11.47 | 1.64 |
| 2025 | 3.44 | 0.18 | 46.79 | 217.83 | 7.68 | 5.88 |
| 2026 | 1.34 | 0.07 | 21.58 | 208.59 | 11.15 | 2.83 |
| IS | 1.53 | 0.08 | 32.1 | 191.09 | 21.32 | 4.97 |
| semiOS | 2.67 | 0.14 | 34.22 | 213.2 | 12.28 | 4.36 |
| Total | 1.91 | 0.1 | 32.78 | 198.45 | 21.32 | 4.76 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- hot wallet breadth day H and hour Ph, crossvenue X, plus a fourth leg -->
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" out="G"/>
      <Node type="rolling_sum" in="G" window="24|36|54" out="rg"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" class="hot" out="Gh"/>
      <Node type="rolling_sum" in="Gh" window="24" out="rgh"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="24" out="Hsd"/>
      <Node type="rolling_sum" in="Ht" window="24" out="Hst"/>
      <Node type="div" in="Hsd,Hst" out="Hr"/>
      <Node type="rolling_decay" in="Hr" window="72" out="Hy"/>
      <Node type="universe" in="Hy" universeId="MinCap20MVol2M_NF10" out="Hu"/>
      <Node type="csrank" in="Hu" out="Hk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" out="Xx"/>
      <Node type="rolling_sum" in="Xx" window="24" out="Xsx"/>
      <Node type="div" in="Xsx,rg" out="Xr"/>
      <Node type="rolling_decay" in="Xr" window="72" out="Xy"/>
      <Node type="universe" in="Xy" universeId="MinCap20MVol2M_NF10" out="Xu"/>
      <Node type="csrank" in="Xu" out="Xk"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" class="hot" out="Phi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" class="hot" out="Pho"/>
      <Node type="flip" in="Pho" out="Phn"/>
      <Node type="add" in="Phi,Phn" out="Phd"/>
      <Node type="add" in="Phi,Pho" out="Pht"/>
      <Node type="rolling_sum" in="Phd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Pht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="16|24|36" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="net" unit="shares" class="hot" out="Ahx"/>
      <Node type="rolling_sum" in="Ahx" window="24" out="Ahsx"/>
      <Node type="div" in="Ahsx,rgh" out="Ahr"/>
      <Node type="rolling_decay" in="Ahr" window="72" out="Ahy"/>
      <Node type="universe" in="Ahy" universeId="MinCap20MVol2M_NF10" out="Ahu"/>
      <Node type="csrank" in="Ahu" out="Ahk"/>
      <Node type="load_template_data" name="bsc.cex.largest" side="in" unit="shares" class="hot" out="Dhi"/>
      <Node type="load_template_data" name="bsc.cex.largest" side="out" unit="shares" class="hot" out="Dho"/>
      <Node type="flip" in="Dho" out="Dhn"/>
      <Node type="add" in="Dhi,Dhn" out="Dhd"/>
      <Node type="add" in="Dhi,Dho" out="Dht"/>
      <Node type="rolling_sum" in="Dhd" window="24" out="Dhsd"/>
      <Node type="rolling_sum" in="Dht" window="24" out="Dhst"/>
      <Node type="div" in="Dhsd,Dhst" out="Dhr"/>
      <Node type="rolling_decay" in="Dhr" window="48" out="Dhy"/>
      <Node type="universe" in="Dhy" universeId="MinCap20MVol2M_NF10" out="Dhu"/>
      <Node type="csrank" in="Dhu" out="Dhk"/>
      <Node type="add" in="Hk,Xk" out="s1"/>
      <Node type="add" in="s1,Phk" out="s2"/>
      <Node type="add" in="s2,Xk" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="csznormalize" in="S" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 123 · bitmeta · af-bsc-cex-flow-claude-1 select4 · set 1
- Title: sweep of idea 12 set 2
- Sentence: BSC hot exchange wallets receiving a coin over hours and days plus cross venue shuffling signal coming selling, short it
- Params: `{"rg.window": "24", "Phy.window": "24"}`
- Pool corr: 0.3253868121972704  ·  mine: 0.16874804263723175
- IR estimated from pnl curve: 0.1352

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 33.69 | 159.72 | 21.22 | 6.14 | 18.0 | 18.0 |
| semiOS | 2.67 | 0.14 | 34.39 | 177.68 | 12.0 | 5.28 | 33.0 | 35.0 |
| Total | 1.91 | 0.1 | 33.89 | 165.7 | 21.22 | 5.84 | 23.0 | 24.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 94.41 | 145.84 | 12.49 | 17.74 |
| 2022 | 0.19 | 0.01 | 1.5 | 170.31 | 21.22 | 0.24 |
| 2023 | 2.67 | 0.14 | 28.14 | 162.55 | 4.32 | 4.74 |
| 2024 | 0.76 | 0.04 | 10.6 | 160.13 | 11.65 | 1.81 |
| 2025 | 3.25 | 0.17 | 46.31 | 180.28 | 7.31 | 7.04 |
| 2026 | 1.34 | 0.07 | 22.39 | 175.09 | 12.0 | 3.5 |
| IS | 1.72 | 0.09 | 33.69 | 159.72 | 21.22 | 6.14 |
| semiOS | 2.67 | 0.14 | 34.39 | 177.68 | 12.0 | 5.28 |
| Total | 1.91 | 0.1 | 33.89 | 165.7 | 21.22 | 5.84 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- hot wallet breadth day H and hour Ph, crossvenue X, plus a fourth leg -->
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" out="G"/>
      <Node type="rolling_sum" in="G" window="24|36|54" out="rg"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" class="hot" out="Gh"/>
      <Node type="rolling_sum" in="Gh" window="24" out="rgh"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="24" out="Hsd"/>
      <Node type="rolling_sum" in="Ht" window="24" out="Hst"/>
      <Node type="div" in="Hsd,Hst" out="Hr"/>
      <Node type="rolling_decay" in="Hr" window="72" out="Hy"/>
      <Node type="universe" in="Hy" universeId="MinCap20MVol2M_NF10" out="Hu"/>
      <Node type="csrank" in="Hu" out="Hk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" out="Xx"/>
      <Node type="rolling_sum" in="Xx" window="24" out="Xsx"/>
      <Node type="div" in="Xsx,rg" out="Xr"/>
      <Node type="rolling_decay" in="Xr" window="72" out="Xy"/>
      <Node type="universe" in="Xy" universeId="MinCap20MVol2M_NF10" out="Xu"/>
      <Node type="csrank" in="Xu" out="Xk"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" class="hot" out="Phi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" class="hot" out="Pho"/>
      <Node type="flip" in="Pho" out="Phn"/>
      <Node type="add" in="Phi,Phn" out="Phd"/>
      <Node type="add" in="Phi,Pho" out="Pht"/>
      <Node type="rolling_sum" in="Phd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Pht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="16|24|36" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="net" unit="shares" class="hot" out="Ahx"/>
      <Node type="rolling_sum" in="Ahx" window="24" out="Ahsx"/>
      <Node type="div" in="Ahsx,rgh" out="Ahr"/>
      <Node type="rolling_decay" in="Ahr" window="72" out="Ahy"/>
      <Node type="universe" in="Ahy" universeId="MinCap20MVol2M_NF10" out="Ahu"/>
      <Node type="csrank" in="Ahu" out="Ahk"/>
      <Node type="load_template_data" name="bsc.cex.largest" side="in" unit="shares" class="hot" out="Dhi"/>
      <Node type="load_template_data" name="bsc.cex.largest" side="out" unit="shares" class="hot" out="Dho"/>
      <Node type="flip" in="Dho" out="Dhn"/>
      <Node type="add" in="Dhi,Dhn" out="Dhd"/>
      <Node type="add" in="Dhi,Dho" out="Dht"/>
      <Node type="rolling_sum" in="Dhd" window="24" out="Dhsd"/>
      <Node type="rolling_sum" in="Dht" window="24" out="Dhst"/>
      <Node type="div" in="Dhsd,Dhst" out="Dhr"/>
      <Node type="rolling_decay" in="Dhr" window="48" out="Dhy"/>
      <Node type="universe" in="Dhy" universeId="MinCap20MVol2M_NF10" out="Dhu"/>
      <Node type="csrank" in="Dhu" out="Dhk"/>
      <Node type="add" in="Hk,Xk" out="s1"/>
      <Node type="add" in="s1,Phk" out="s2"/>
      <Node type="add" in="s2,Xk" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="csznormalize" in="S" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 128 · bitmeta · af-bsc-cex-flow-claude-1 select4 · set 6
- Title: sweep of idea 12 set 2
- Sentence: BSC hot exchange wallets receiving a coin over hours and days plus cross venue shuffling signal coming selling, short it
- Params: `{"rg.window": "54", "Phy.window": "16"}`
- Pool corr: 0.2841288259774242  ·  mine: 0.17130277115843767
- IR estimated from pnl curve: 0.1310

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.53 | 0.08 | 33.8 | 191.45 | 20.57 | 5.35 | 18.0 | 19.0 |
| semiOS | 2.48 | 0.13 | 31.16 | 217.86 | 13.83 | 3.89 | 35.0 | 38.0 |
| Total | 1.91 | 0.1 | 32.89 | 200.25 | 20.57 | 4.86 | 24.0 | 25.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.63 | 0.19 | 100.0 | 166.08 | 11.4 | 16.5 |
| 2022 | -0.0 | -0.0 | -0.09 | 207.17 | 20.57 | -0.01 |
| 2023 | 2.29 | 0.12 | 23.73 | 198.51 | 5.46 | 3.28 |
| 2024 | 0.76 | 0.04 | 11.46 | 193.97 | 11.42 | 1.62 |
| 2025 | 3.25 | 0.17 | 42.92 | 222.21 | 7.44 | 5.29 |
| 2026 | 1.15 | 0.06 | 19.32 | 213.54 | 9.92 | 2.48 |
| IS | 1.53 | 0.08 | 33.8 | 191.45 | 20.57 | 5.35 |
| semiOS | 2.48 | 0.13 | 31.16 | 217.86 | 13.83 | 3.89 |
| Total | 1.91 | 0.1 | 32.89 | 200.25 | 20.57 | 4.86 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- hot wallet breadth day H and hour Ph, crossvenue X, plus a fourth leg -->
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" out="G"/>
      <Node type="rolling_sum" in="G" window="24|36|54" out="rg"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" class="hot" out="Gh"/>
      <Node type="rolling_sum" in="Gh" window="24" out="rgh"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="24" out="Hsd"/>
      <Node type="rolling_sum" in="Ht" window="24" out="Hst"/>
      <Node type="div" in="Hsd,Hst" out="Hr"/>
      <Node type="rolling_decay" in="Hr" window="72" out="Hy"/>
      <Node type="universe" in="Hy" universeId="MinCap20MVol2M_NF10" out="Hu"/>
      <Node type="csrank" in="Hu" out="Hk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" out="Xx"/>
      <Node type="rolling_sum" in="Xx" window="24" out="Xsx"/>
      <Node type="div" in="Xsx,rg" out="Xr"/>
      <Node type="rolling_decay" in="Xr" window="72" out="Xy"/>
      <Node type="universe" in="Xy" universeId="MinCap20MVol2M_NF10" out="Xu"/>
      <Node type="csrank" in="Xu" out="Xk"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" class="hot" out="Phi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" class="hot" out="Pho"/>
      <Node type="flip" in="Pho" out="Phn"/>
      <Node type="add" in="Phi,Phn" out="Phd"/>
      <Node type="add" in="Phi,Pho" out="Pht"/>
      <Node type="rolling_sum" in="Phd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Pht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="16|24|36" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="net" unit="shares" class="hot" out="Ahx"/>
      <Node type="rolling_sum" in="Ahx" window="24" out="Ahsx"/>
      <Node type="div" in="Ahsx,rgh" out="Ahr"/>
      <Node type="rolling_decay" in="Ahr" window="72" out="Ahy"/>
      <Node type="universe" in="Ahy" universeId="MinCap20MVol2M_NF10" out="Ahu"/>
      <Node type="csrank" in="Ahu" out="Ahk"/>
      <Node type="load_template_data" name="bsc.cex.largest" side="in" unit="shares" class="hot" out="Dhi"/>
      <Node type="load_template_data" name="bsc.cex.largest" side="out" unit="shares" class="hot" out="Dho"/>
      <Node type="flip" in="Dho" out="Dhn"/>
      <Node type="add" in="Dhi,Dhn" out="Dhd"/>
      <Node type="add" in="Dhi,Dho" out="Dht"/>
      <Node type="rolling_sum" in="Dhd" window="24" out="Dhsd"/>
      <Node type="rolling_sum" in="Dht" window="24" out="Dhst"/>
      <Node type="div" in="Dhsd,Dhst" out="Dhr"/>
      <Node type="rolling_decay" in="Dhr" window="48" out="Dhy"/>
      <Node type="universe" in="Dhy" universeId="MinCap20MVol2M_NF10" out="Dhu"/>
      <Node type="csrank" in="Dhu" out="Dhk"/>
      <Node type="add" in="Hk,Xk" out="s1"/>
      <Node type="add" in="s1,Phk" out="s2"/>
      <Node type="add" in="s2,Xk" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="csznormalize" in="S" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 136 · bitmeta · af-bsc-flow-holding-1 select2 · set 0
- Title: bsc flow alpha (hot breadth day + 2x 6h breadth + crossvenue) + bsc holding mix, holding weight x1|x2, holding decay 72|168
- Sentence: BSC exchange flows signalling coming selling are shorted, combined with exchange inventory high versus recent weeks shorted and inventory piling onto one exchange longed
- Params: `{"M.window": "72", "A.in": "FS,M"}`
- Pool corr: 0.31138084968188917  ·  mine: 0.689734659468993

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.53 | 0.08 | 28.18 | 198.03 | 12.03 | 3.98 | 17.0 | 17.0 |
| semiOS | 3.44 | 0.18 | 44.26 | 205.5 | 11.44 | 5.87 | 32.0 | 33.0 |
| Total | 2.1 | 0.11 | 33.49 | 200.5 | 12.03 | 4.6 | 22.0 | 23.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.87 | 0.15 | 74.8 | 189.84 | 11.76 | 10.79 |
| 2022 | 0.76 | 0.04 | 11.2 | 209.03 | 10.73 | 1.47 |
| 2023 | 2.1 | 0.11 | 22.41 | 202.52 | 8.54 | 3.03 |
| 2024 | 0.38 | 0.02 | 4.07 | 190.63 | 9.8 | 0.58 |
| 2025 | 4.2 | 0.22 | 55.84 | 209.87 | 5.38 | 7.29 |
| 2026 | 2.1 | 0.11 | 32.62 | 201.13 | 11.44 | 4.44 |
| IS | 1.53 | 0.08 | 28.18 | 198.03 | 12.03 | 3.98 |
| semiOS | 3.44 | 0.18 | 44.26 | 205.5 | 11.44 | 5.87 |
| Total | 2.1 | 0.11 | 33.49 | 200.5 | 12.03 | 4.6 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs, as in the bsc flow alpha: hot-wallet breadth over a day and 6 hours, crossvenue share -->
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" out="G"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="24" out="Hsd"/>
      <Node type="rolling_sum" in="Ht" window="24" out="Hst"/>
      <Node type="div" in="Hsd,Hst" out="Hr"/>
      <Node type="rolling_decay" in="Hr" window="72" out="Hy"/>
      <Node type="universe" in="Hy" universeId="MinCap20MVol2M_NF10" out="Hu"/>
      <Node type="csrank" in="Hu" out="Hk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" out="Xx"/>
      <Node type="rolling_sum" in="Xx" window="24" out="Xsx"/>
      <Node type="div" in="Xsx,rg" out="Xr"/>
      <Node type="rolling_decay" in="Xr" window="72" out="Xy"/>
      <Node type="universe" in="Xy" universeId="MinCap20MVol2M_NF10" out="Xu"/>
      <Node type="csrank" in="Xu" out="Xk"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="24" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="add" in="Hk,Xk" out="s1"/>
      <Node type="add" in="s1,Phk" out="s2"/>
      <Node type="add" in="s2,Phk" out="s"/>
      <!-- flow score flipped: broad deposits and venue shuffling mean coming selling -->
      <Node type="flip" in="s" out="FS"/>
      <!-- holding legs: inventory high vs its weeks (short), piling onto one exchange and one wallet (long) -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="all" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
      <Node type="rolling_zscore" in="H" window="480" out="ZH"/>
      <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
      <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
      <Node type="universe" in="ZH" universeId="MinCap20MVol2M_NF10" out="UH"/>
      <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
      <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
      <Node type="csrank" in="UH" out="RH"/>
      <Node type="csrank" in="UC" out="RC"/>
      <Node type="csrank" in="UT" out="RT"/>
      <Node type="flip" in="RH" out="FH"/>
      <Node type="add" in="FH,RC" out="M1"/>
      <Node type="add" in="M1,RT" out="M0"/>
      <Node type="rolling_decay" in="M0" window="72|168" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <!-- holding weight x1 or x2 against the flow score -->
      <Node type="add" in="FS,M|FS,M2" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 137 · bitmeta · af-bsc-flow-holding-1 select2 · set 1
- Title: bsc flow alpha (hot breadth day + 2x 6h breadth + crossvenue) + bsc holding mix, holding weight x1|x2, holding decay 72|168
- Sentence: BSC exchange flows signalling coming selling are shorted, combined with exchange inventory high versus recent weeks shorted and inventory piling onto one exchange longed
- Params: `{"M.window": "72", "A.in": "FS,M2"}`
- Pool corr: 0.2789845650224394  ·  mine: 0.5485067469324452
- IR estimated from pnl curve: 0.1374

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.34 | 0.07 | 25.96 | 166.83 | 15.72 | 4.3 | 17.0 | 17.0 |
| semiOS | 3.44 | 0.18 | 46.07 | 170.6 | 11.09 | 7.38 | 33.0 | 32.0 |
| Total | 1.91 | 0.1 | 32.6 | 168.07 | 15.72 | 5.32 | 22.0 | 22.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.87 | 0.15 | 71.97 | 162.87 | 11.18 | 12.11 |
| 2022 | 0.76 | 0.04 | 11.31 | 174.88 | 10.27 | 1.77 |
| 2023 | 1.72 | 0.09 | 17.25 | 170.62 | 11.31 | 2.77 |
| 2024 | 0.19 | 0.01 | 2.97 | 158.84 | 7.56 | 0.51 |
| 2025 | 4.2 | 0.22 | 55.41 | 172.81 | 5.66 | 8.78 |
| 2026 | 2.29 | 0.12 | 36.68 | 168.41 | 11.09 | 5.97 |
| IS | 1.34 | 0.07 | 25.96 | 166.83 | 15.72 | 4.3 |
| semiOS | 3.44 | 0.18 | 46.07 | 170.6 | 11.09 | 7.38 |
| Total | 1.91 | 0.1 | 32.6 | 168.07 | 15.72 | 5.32 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs, as in the bsc flow alpha: hot-wallet breadth over a day and 6 hours, crossvenue share -->
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" out="G"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="24" out="Hsd"/>
      <Node type="rolling_sum" in="Ht" window="24" out="Hst"/>
      <Node type="div" in="Hsd,Hst" out="Hr"/>
      <Node type="rolling_decay" in="Hr" window="72" out="Hy"/>
      <Node type="universe" in="Hy" universeId="MinCap20MVol2M_NF10" out="Hu"/>
      <Node type="csrank" in="Hu" out="Hk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" out="Xx"/>
      <Node type="rolling_sum" in="Xx" window="24" out="Xsx"/>
      <Node type="div" in="Xsx,rg" out="Xr"/>
      <Node type="rolling_decay" in="Xr" window="72" out="Xy"/>
      <Node type="universe" in="Xy" universeId="MinCap20MVol2M_NF10" out="Xu"/>
      <Node type="csrank" in="Xu" out="Xk"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="24" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="add" in="Hk,Xk" out="s1"/>
      <Node type="add" in="s1,Phk" out="s2"/>
      <Node type="add" in="s2,Phk" out="s"/>
      <!-- flow score flipped: broad deposits and venue shuffling mean coming selling -->
      <Node type="flip" in="s" out="FS"/>
      <!-- holding legs: inventory high vs its weeks (short), piling onto one exchange and one wallet (long) -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="all" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
      <Node type="rolling_zscore" in="H" window="480" out="ZH"/>
      <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
      <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
      <Node type="universe" in="ZH" universeId="MinCap20MVol2M_NF10" out="UH"/>
      <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
      <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
      <Node type="csrank" in="UH" out="RH"/>
      <Node type="csrank" in="UC" out="RC"/>
      <Node type="csrank" in="UT" out="RT"/>
      <Node type="flip" in="RH" out="FH"/>
      <Node type="add" in="FH,RC" out="M1"/>
      <Node type="add" in="M1,RT" out="M0"/>
      <Node type="rolling_decay" in="M0" window="72|168" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <!-- holding weight x1 or x2 against the flow score -->
      <Node type="add" in="FS,M|FS,M2" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 138 · bitmeta · af-bsc-flow-holding-1 select2 · set 2
- Title: bsc flow alpha (hot breadth day + 2x 6h breadth + crossvenue) + bsc holding mix, holding weight x1|x2, holding decay 72|168
- Sentence: BSC exchange flows signalling coming selling are shorted, combined with exchange inventory high versus recent weeks shorted and inventory piling onto one exchange longed
- Params: `{"M.window": "168", "A.in": "FS,M"}`
- Pool corr: 0.34073274759865135  ·  mine: 0.6253668339381006
- IR estimated from pnl curve: 0.1378

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.53 | 0.08 | 28.74 | 199.91 | 13.54 | 4.04 | 17.0 | 17.0 |
| semiOS | 3.44 | 0.18 | 41.82 | 208.5 | 11.17 | 5.44 | 31.0 | 31.0 |
| Total | 1.91 | 0.1 | 33.07 | 202.76 | 13.54 | 4.5 | 21.0 | 22.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.87 | 0.15 | 80.1 | 189.9 | 13.54 | 11.56 |
| 2022 | 0.96 | 0.05 | 13.16 | 211.77 | 12.83 | 1.7 |
| 2023 | 2.29 | 0.12 | 23.84 | 204.77 | 8.45 | 3.19 |
| 2024 | -0.19 | -0.01 | -2.28 | 193.09 | 12.94 | -0.32 |
| 2025 | 4.39 | 0.23 | 61.21 | 213.61 | 5.42 | 7.85 |
| 2026 | 1.34 | 0.07 | 22.39 | 203.42 | 11.17 | 3.02 |
| IS | 1.53 | 0.08 | 28.74 | 199.91 | 13.54 | 4.04 |
| semiOS | 3.44 | 0.18 | 41.82 | 208.5 | 11.17 | 5.44 |
| Total | 1.91 | 0.1 | 33.07 | 202.76 | 13.54 | 4.5 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs, as in the bsc flow alpha: hot-wallet breadth over a day and 6 hours, crossvenue share -->
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" out="G"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="24" out="Hsd"/>
      <Node type="rolling_sum" in="Ht" window="24" out="Hst"/>
      <Node type="div" in="Hsd,Hst" out="Hr"/>
      <Node type="rolling_decay" in="Hr" window="72" out="Hy"/>
      <Node type="universe" in="Hy" universeId="MinCap20MVol2M_NF10" out="Hu"/>
      <Node type="csrank" in="Hu" out="Hk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" out="Xx"/>
      <Node type="rolling_sum" in="Xx" window="24" out="Xsx"/>
      <Node type="div" in="Xsx,rg" out="Xr"/>
      <Node type="rolling_decay" in="Xr" window="72" out="Xy"/>
      <Node type="universe" in="Xy" universeId="MinCap20MVol2M_NF10" out="Xu"/>
      <Node type="csrank" in="Xu" out="Xk"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="24" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="add" in="Hk,Xk" out="s1"/>
      <Node type="add" in="s1,Phk" out="s2"/>
      <Node type="add" in="s2,Phk" out="s"/>
      <!-- flow score flipped: broad deposits and venue shuffling mean coming selling -->
      <Node type="flip" in="s" out="FS"/>
      <!-- holding legs: inventory high vs its weeks (short), piling onto one exchange and one wallet (long) -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="all" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
      <Node type="rolling_zscore" in="H" window="480" out="ZH"/>
      <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
      <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
      <Node type="universe" in="ZH" universeId="MinCap20MVol2M_NF10" out="UH"/>
      <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
      <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
      <Node type="csrank" in="UH" out="RH"/>
      <Node type="csrank" in="UC" out="RC"/>
      <Node type="csrank" in="UT" out="RT"/>
      <Node type="flip" in="RH" out="FH"/>
      <Node type="add" in="FH,RC" out="M1"/>
      <Node type="add" in="M1,RT" out="M0"/>
      <Node type="rolling_decay" in="M0" window="72|168" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <!-- holding weight x1 or x2 against the flow score -->
      <Node type="add" in="FS,M|FS,M2" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 140 · bitmeta · af-solana-flow-holding-1 select2 · set 0
- Title: solana flow size+breadth alpha + solana holding mix, holding weight x1|x2, holding decay 72|168
- Sentence: Solana exchange deposits by size and breadth are shorted, combined with exchange inventory high versus recent weeks shorted and inventory piling onto one exchange longed
- Params: `{"M.window": "72", "A.in": "FS,M"}`
- Pool corr: 0.3431955393464917  ·  mine: 0.42346594639715696
- IR estimated from pnl curve: 0.1133

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 67.01 | 68.86 | 22.61 | 30.81 | 2.0 | 2.0 |
| semiOS | 1.72 | 0.09 | 35.3 | 72.85 | 14.01 | 13.24 | 17.0 | 17.0 |
| Total | 1.91 | 0.1 | 53.97 | 70.44 | 22.61 | 23.65 | 8.0 | 8.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2022 | 0.38 | 0.02 | 11.7 | 83.71 | 22.61 | 3.83 |
| 2023 | 2.67 | 0.14 | 105.29 | 51.0 | 14.88 | 56.56 |
| 2024 | 2.1 | 0.11 | 82.47 | 71.78 | 13.35 | 31.48 |
| 2025 | 1.53 | 0.08 | 30.24 | 71.34 | 14.01 | 11.61 |
| 2026 | 2.48 | 0.13 | 40.15 | 74.38 | 6.83 | 14.79 |
| IS | 1.91 | 0.1 | 67.01 | 68.86 | 22.61 | 30.81 |
| semiOS | 1.72 | 0.09 | 35.3 | 72.85 | 14.01 | 13.24 |
| Total | 1.91 | 0.1 | 53.97 | 70.44 | 22.61 | 23.65 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: share of a day's flow going into exchanges, and wallet breadth, both decayed 168h -->
      <Node type="load_template_data" name="solana.cex.flow" side="net" scope="exchange" unit="shares" out="N"/>
      <Node type="load_template_data" name="solana.cex.flow" side="gross" scope="exchange" unit="shares" out="G"/>
      <Node type="load_template_data" name="solana.cex.wallets" side="in" exchange="all" class="all" out="Wi"/>
      <Node type="load_template_data" name="solana.cex.wallets" side="out" exchange="all" class="all" out="Wo"/>
      <Node type="rolling_sum" in="N" window="24" out="rn"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="div" in="rn,rg" out="r"/>
      <Node type="rolling_decay" in="r" window="168" out="dr"/>
      <Node type="flip" in="Wo" out="nWo"/>
      <Node type="add" in="Wi,nWo" out="wd"/>
      <Node type="add" in="Wi,Wo" out="wt"/>
      <Node type="rolling_sum" in="wd" window="24" out="swd"/>
      <Node type="rolling_sum" in="wt" window="24" out="swt"/>
      <Node type="div" in="swd,swt" out="b"/>
      <Node type="rolling_decay" in="b" window="168" out="db"/>
      <Node type="universe" in="dr" universeId="MinCap20MVol2M_NF10" out="dru"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="dbu"/>
      <Node type="csrank" in="dru" out="rr"/>
      <Node type="csrank" in="dbu" out="rb"/>
      <Node type="add" in="rr,rb" out="both"/>
      <Node type="flip" in="both" out="FS"/>
      <!-- holding legs: inventory high vs its weeks (short), piling onto one exchange and one wallet (long) -->
      <Node type="load_template_data" name="solana.cex.holding" unit="shares" exchange="all" class="all" out="H"/>
      <Node type="load_template_data" name="solana.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="solana.cex.top_share" exchange="all" class="all" out="T"/>
      <Node type="rolling_zscore" in="H" window="480" out="ZH"/>
      <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
      <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
      <Node type="universe" in="ZH" universeId="MinCap20MVol2M_NF10" out="UH"/>
      <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
      <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
      <Node type="csrank" in="UH" out="RH"/>
      <Node type="csrank" in="UC" out="RC"/>
      <Node type="csrank" in="UT" out="RT"/>
      <Node type="flip" in="RH" out="FH"/>
      <Node type="add" in="FH,RC" out="M1"/>
      <Node type="add" in="M1,RT" out="M0"/>
      <Node type="rolling_decay" in="M0" window="72|168" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <Node type="add" in="FS,M|FS,M2" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 142 · bitmeta · af-solana-flow-holding-1 select2 · set 2
- Title: solana flow size+breadth alpha + solana holding mix, holding weight x1|x2, holding decay 72|168
- Sentence: Solana exchange deposits by size and breadth are shorted, combined with exchange inventory high versus recent weeks shorted and inventory piling onto one exchange longed
- Params: `{"M.window": "168", "A.in": "FS,M"}`
- Pool corr: 0.34591927525786564  ·  mine: 0.3708597630627605
- IR estimated from pnl curve: 0.1184

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 69.58 | 61.18 | 36.33 | 40.78 | 2.0 | 2.0 |
| semiOS | 1.34 | 0.07 | 25.42 | 66.68 | 12.27 | 10.44 | 16.0 | 16.0 |
| Total | 1.91 | 0.1 | 51.7 | 63.36 | 36.33 | 28.58 | 8.0 | 8.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2022 | -1.34 | -0.07 | -52.05 | 73.87 | 36.33 | -19.3 |
| 2023 | 3.63 | 0.19 | 140.95 | 41.22 | 10.26 | 93.68 |
| 2024 | 3.06 | 0.16 | 118.89 | 68.35 | 16.07 | 47.66 |
| 2025 | 1.15 | 0.06 | 25.09 | 65.35 | 12.27 | 10.52 |
| 2026 | 1.53 | 0.08 | 25.63 | 68.01 | 6.63 | 10.32 |
| IS | 2.29 | 0.12 | 69.58 | 61.18 | 36.33 | 40.78 |
| semiOS | 1.34 | 0.07 | 25.42 | 66.68 | 12.27 | 10.44 |
| Total | 1.91 | 0.1 | 51.7 | 63.36 | 36.33 | 28.58 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: share of a day's flow going into exchanges, and wallet breadth, both decayed 168h -->
      <Node type="load_template_data" name="solana.cex.flow" side="net" scope="exchange" unit="shares" out="N"/>
      <Node type="load_template_data" name="solana.cex.flow" side="gross" scope="exchange" unit="shares" out="G"/>
      <Node type="load_template_data" name="solana.cex.wallets" side="in" exchange="all" class="all" out="Wi"/>
      <Node type="load_template_data" name="solana.cex.wallets" side="out" exchange="all" class="all" out="Wo"/>
      <Node type="rolling_sum" in="N" window="24" out="rn"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="div" in="rn,rg" out="r"/>
      <Node type="rolling_decay" in="r" window="168" out="dr"/>
      <Node type="flip" in="Wo" out="nWo"/>
      <Node type="add" in="Wi,nWo" out="wd"/>
      <Node type="add" in="Wi,Wo" out="wt"/>
      <Node type="rolling_sum" in="wd" window="24" out="swd"/>
      <Node type="rolling_sum" in="wt" window="24" out="swt"/>
      <Node type="div" in="swd,swt" out="b"/>
      <Node type="rolling_decay" in="b" window="168" out="db"/>
      <Node type="universe" in="dr" universeId="MinCap20MVol2M_NF10" out="dru"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="dbu"/>
      <Node type="csrank" in="dru" out="rr"/>
      <Node type="csrank" in="dbu" out="rb"/>
      <Node type="add" in="rr,rb" out="both"/>
      <Node type="flip" in="both" out="FS"/>
      <!-- holding legs: inventory high vs its weeks (short), piling onto one exchange and one wallet (long) -->
      <Node type="load_template_data" name="solana.cex.holding" unit="shares" exchange="all" class="all" out="H"/>
      <Node type="load_template_data" name="solana.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="solana.cex.top_share" exchange="all" class="all" out="T"/>
      <Node type="rolling_zscore" in="H" window="480" out="ZH"/>
      <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
      <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
      <Node type="universe" in="ZH" universeId="MinCap20MVol2M_NF10" out="UH"/>
      <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
      <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
      <Node type="csrank" in="UH" out="RH"/>
      <Node type="csrank" in="UC" out="RC"/>
      <Node type="csrank" in="UT" out="RT"/>
      <Node type="flip" in="RH" out="FH"/>
      <Node type="add" in="FH,RC" out="M1"/>
      <Node type="add" in="M1,RT" out="M0"/>
      <Node type="rolling_decay" in="M0" window="72|168" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <Node type="add" in="FS,M|FS,M2" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 153 · bitmeta · af-solana-flow-holding-1 select3 · set 5
- Title: sweep of idea 34 set 3
- Sentence: Solana exchange deposits by size and breadth are shorted, combined with exchange inventory high versus recent weeks shorted and inventory piling onto one exchange longed
- Params: `{"rn.window": "24", "M.window": "252"}`
- Pool corr: 0.2918646173403893  ·  mine: 0.8050633607688316
- IR estimated from pnl curve: 0.1174

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 69.07 | 53.2 | 25.29 | 47.17 | 2.0 | 2.0 |
| semiOS | 1.53 | 0.08 | 25.26 | 52.67 | 14.36 | 13.18 | 15.0 | 15.0 |
| Total | 1.91 | 0.1 | 51.27 | 52.97 | 25.29 | 33.45 | 7.0 | 7.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2022 | -0.57 | -0.03 | -24.07 | 69.07 | 22.7 | -9.55 |
| 2023 | 3.63 | 0.19 | 133.95 | 35.88 | 10.32 | 102.28 |
| 2024 | 2.67 | 0.14 | 96.11 | 54.57 | 25.29 | 48.25 |
| 2025 | 1.53 | 0.08 | 32.82 | 52.24 | 10.04 | 17.21 |
| 2026 | 1.15 | 0.06 | 17.53 | 53.11 | 7.56 | 9.04 |
| IS | 2.29 | 0.12 | 69.07 | 53.2 | 25.29 | 47.17 |
| semiOS | 1.53 | 0.08 | 25.26 | 52.67 | 14.36 | 13.18 |
| Total | 1.91 | 0.1 | 51.27 | 52.97 | 25.29 | 33.45 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: share of a day's flow going into exchanges, and wallet breadth, both decayed 168h -->
      <Node type="load_template_data" name="solana.cex.flow" side="net" scope="exchange" unit="shares" out="N"/>
      <Node type="load_template_data" name="solana.cex.flow" side="gross" scope="exchange" unit="shares" out="G"/>
      <Node type="load_template_data" name="solana.cex.wallets" side="in" exchange="all" class="all" out="Wi"/>
      <Node type="load_template_data" name="solana.cex.wallets" side="out" exchange="all" class="all" out="Wo"/>
      <Node type="rolling_sum" in="N" window="16|24|36" out="rn"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="div" in="rn,rg" out="r"/>
      <Node type="rolling_decay" in="r" window="168" out="dr"/>
      <Node type="flip" in="Wo" out="nWo"/>
      <Node type="add" in="Wi,nWo" out="wd"/>
      <Node type="add" in="Wi,Wo" out="wt"/>
      <Node type="rolling_sum" in="wd" window="24" out="swd"/>
      <Node type="rolling_sum" in="wt" window="24" out="swt"/>
      <Node type="div" in="swd,swt" out="b"/>
      <Node type="rolling_decay" in="b" window="168" out="db"/>
      <Node type="universe" in="dr" universeId="MinCap20MVol2M_NF10" out="dru"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="dbu"/>
      <Node type="csrank" in="dru" out="rr"/>
      <Node type="csrank" in="dbu" out="rb"/>
      <Node type="add" in="rr,rb" out="both"/>
      <Node type="flip" in="both" out="FS"/>
      <!-- holding legs: inventory high vs its weeks (short), piling onto one exchange and one wallet (long) -->
      <Node type="load_template_data" name="solana.cex.holding" unit="shares" exchange="all" class="all" out="H"/>
      <Node type="load_template_data" name="solana.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="solana.cex.top_share" exchange="all" class="all" out="T"/>
      <Node type="rolling_zscore" in="H" window="480" out="ZH"/>
      <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
      <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
      <Node type="universe" in="ZH" universeId="MinCap20MVol2M_NF10" out="UH"/>
      <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
      <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
      <Node type="csrank" in="UH" out="RH"/>
      <Node type="csrank" in="UC" out="RC"/>
      <Node type="csrank" in="UT" out="RT"/>
      <Node type="flip" in="RH" out="FH"/>
      <Node type="add" in="FH,RC" out="M1"/>
      <Node type="add" in="M1,RT" out="M0"/>
      <Node type="rolling_decay" in="M0" window="112|168|252" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <Node type="add" in="FS,M2" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 156 · bitmeta · af-solana-flow-holding-1 select3 · set 8
- Title: sweep of idea 34 set 3
- Sentence: Solana exchange deposits by size and breadth are shorted, combined with exchange inventory high versus recent weeks shorted and inventory piling onto one exchange longed
- Params: `{"rn.window": "36", "M.window": "252"}`
- Pool corr: 0.2638039685172852  ·  mine: 0.7810576420792223
- IR estimated from pnl curve: 0.1126

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 61.66 | 49.94 | 27.62 | 47.83 | 2.0 | 2.0 |
| semiOS | 1.53 | 0.08 | 27.74 | 49.26 | 15.32 | 15.42 | 15.0 | 15.0 |
| Total | 1.91 | 0.1 | 47.81 | 49.65 | 27.62 | 34.74 | 7.0 | 7.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2022 | -1.15 | -0.06 | -43.47 | 65.01 | 27.62 | -18.32 |
| 2023 | 3.44 | 0.18 | 135.61 | 32.94 | 10.18 | 112.79 |
| 2024 | 2.48 | 0.13 | 91.6 | 51.79 | 26.26 | 48.46 |
| 2025 | 1.72 | 0.09 | 33.86 | 49.31 | 9.67 | 18.81 |
| 2026 | 1.34 | 0.07 | 21.45 | 49.22 | 7.71 | 11.94 |
| IS | 2.1 | 0.11 | 61.66 | 49.94 | 27.62 | 47.83 |
| semiOS | 1.53 | 0.08 | 27.74 | 49.26 | 15.32 | 15.42 |
| Total | 1.91 | 0.1 | 47.81 | 49.65 | 27.62 | 34.74 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: share of a day's flow going into exchanges, and wallet breadth, both decayed 168h -->
      <Node type="load_template_data" name="solana.cex.flow" side="net" scope="exchange" unit="shares" out="N"/>
      <Node type="load_template_data" name="solana.cex.flow" side="gross" scope="exchange" unit="shares" out="G"/>
      <Node type="load_template_data" name="solana.cex.wallets" side="in" exchange="all" class="all" out="Wi"/>
      <Node type="load_template_data" name="solana.cex.wallets" side="out" exchange="all" class="all" out="Wo"/>
      <Node type="rolling_sum" in="N" window="16|24|36" out="rn"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="div" in="rn,rg" out="r"/>
      <Node type="rolling_decay" in="r" window="168" out="dr"/>
      <Node type="flip" in="Wo" out="nWo"/>
      <Node type="add" in="Wi,nWo" out="wd"/>
      <Node type="add" in="Wi,Wo" out="wt"/>
      <Node type="rolling_sum" in="wd" window="24" out="swd"/>
      <Node type="rolling_sum" in="wt" window="24" out="swt"/>
      <Node type="div" in="swd,swt" out="b"/>
      <Node type="rolling_decay" in="b" window="168" out="db"/>
      <Node type="universe" in="dr" universeId="MinCap20MVol2M_NF10" out="dru"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="dbu"/>
      <Node type="csrank" in="dru" out="rr"/>
      <Node type="csrank" in="dbu" out="rb"/>
      <Node type="add" in="rr,rb" out="both"/>
      <Node type="flip" in="both" out="FS"/>
      <!-- holding legs: inventory high vs its weeks (short), piling onto one exchange and one wallet (long) -->
      <Node type="load_template_data" name="solana.cex.holding" unit="shares" exchange="all" class="all" out="H"/>
      <Node type="load_template_data" name="solana.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="solana.cex.top_share" exchange="all" class="all" out="T"/>
      <Node type="rolling_zscore" in="H" window="480" out="ZH"/>
      <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
      <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
      <Node type="universe" in="ZH" universeId="MinCap20MVol2M_NF10" out="UH"/>
      <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
      <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
      <Node type="csrank" in="UH" out="RH"/>
      <Node type="csrank" in="UC" out="RC"/>
      <Node type="csrank" in="UT" out="RT"/>
      <Node type="flip" in="RH" out="FH"/>
      <Node type="add" in="FH,RC" out="M1"/>
      <Node type="add" in="M1,RT" out="M0"/>
      <Node type="rolling_decay" in="M0" window="112|168|252" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <Node type="add" in="FS,M2" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 157 · bitmeta · af-bsc-flow-holding-1 select3 · set 0
- Title: sweep of idea 33 set 3
- Sentence: BSC exchange flows signalling coming selling are shorted, combined with exchange inventory high versus recent weeks shorted and inventory piling onto one exchange longed
- Params: `{"rg.window": "16", "M.window": "112"}`
- Pool corr: 0.29314045325197796  ·  mine: 0.9024042394431696
- IR estimated from pnl curve: 0.1402

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.34 | 0.07 | 26.44 | 167.01 | 16.0 | 4.42 | 17.0 | 17.0 |
| semiOS | 3.82 | 0.2 | 50.93 | 170.66 | 7.63 | 8.14 | 32.0 | 31.0 |
| Total | 1.91 | 0.1 | 34.53 | 168.21 | 16.0 | 5.65 | 22.0 | 22.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.87 | 0.15 | 73.06 | 161.03 | 14.25 | 12.43 |
| 2022 | 0.96 | 0.05 | 12.59 | 175.6 | 11.62 | 1.96 |
| 2023 | 1.34 | 0.07 | 13.95 | 171.76 | 11.95 | 2.23 |
| 2024 | 0.38 | 0.02 | 5.77 | 159.54 | 6.59 | 0.99 |
| 2025 | 4.59 | 0.24 | 61.99 | 174.21 | 6.15 | 9.75 |
| 2026 | 2.48 | 0.13 | 39.83 | 167.13 | 7.63 | 6.53 |
| IS | 1.34 | 0.07 | 26.44 | 167.01 | 16.0 | 4.42 |
| semiOS | 3.82 | 0.2 | 50.93 | 170.66 | 7.63 | 8.14 |
| Total | 1.91 | 0.1 | 34.53 | 168.21 | 16.0 | 5.65 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs, as in the bsc flow alpha: hot-wallet breadth over a day and 6 hours, crossvenue share -->
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" out="G"/>
      <Node type="rolling_sum" in="G" window="16|24|36" out="rg"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="24" out="Hsd"/>
      <Node type="rolling_sum" in="Ht" window="24" out="Hst"/>
      <Node type="div" in="Hsd,Hst" out="Hr"/>
      <Node type="rolling_decay" in="Hr" window="72" out="Hy"/>
      <Node type="universe" in="Hy" universeId="MinCap20MVol2M_NF10" out="Hu"/>
      <Node type="csrank" in="Hu" out="Hk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" out="Xx"/>
      <Node type="rolling_sum" in="Xx" window="24" out="Xsx"/>
      <Node type="div" in="Xsx,rg" out="Xr"/>
      <Node type="rolling_decay" in="Xr" window="72" out="Xy"/>
      <Node type="universe" in="Xy" universeId="MinCap20MVol2M_NF10" out="Xu"/>
      <Node type="csrank" in="Xu" out="Xk"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="24" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="add" in="Hk,Xk" out="s1"/>
      <Node type="add" in="s1,Phk" out="s2"/>
      <Node type="add" in="s2,Phk" out="s"/>
      <!-- flow score flipped: broad deposits and venue shuffling mean coming selling -->
      <Node type="flip" in="s" out="FS"/>
      <!-- holding legs: inventory high vs its weeks (short), piling onto one exchange and one wallet (long) -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="all" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
      <Node type="rolling_zscore" in="H" window="480" out="ZH"/>
      <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
      <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
      <Node type="universe" in="ZH" universeId="MinCap20MVol2M_NF10" out="UH"/>
      <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
      <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
      <Node type="csrank" in="UH" out="RH"/>
      <Node type="csrank" in="UC" out="RC"/>
      <Node type="csrank" in="UT" out="RT"/>
      <Node type="flip" in="RH" out="FH"/>
      <Node type="add" in="FH,RC" out="M1"/>
      <Node type="add" in="M1,RT" out="M0"/>
      <Node type="rolling_decay" in="M0" window="112|168|252" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <!-- holding weight x1 or x2 against the flow score -->
      <Node type="add" in="FS,M2" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 159 · bitmeta · af-bsc-flow-holding-1 select3 · set 2
- Title: sweep of idea 33 set 3
- Sentence: BSC exchange flows signalling coming selling are shorted, combined with exchange inventory high versus recent weeks shorted and inventory piling onto one exchange longed
- Params: `{"rg.window": "16", "M.window": "252"}`
- Pool corr: 0.3165345598185924  ·  mine: 0.8117373272933408
- IR estimated from pnl curve: 0.1307

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.15 | 0.06 | 21.56 | 171.54 | 15.81 | 3.61 | 16.0 | 16.0 |
| semiOS | 3.82 | 0.2 | 48.44 | 178.62 | 8.76 | 7.36 | 30.0 | 29.0 |
| Total | 1.91 | 0.1 | 30.44 | 173.88 | 15.81 | 4.85 | 21.0 | 20.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.91 | 0.1 | 56.36 | 154.58 | 15.81 | 9.99 |
| 2022 | 0.96 | 0.05 | 14.56 | 184.38 | 11.88 | 2.16 |
| 2023 | 1.91 | 0.1 | 19.08 | 179.64 | 10.86 | 2.91 |
| 2024 | -0.38 | -0.02 | -4.19 | 167.45 | 12.77 | -0.69 |
| 2025 | 4.78 | 0.25 | 66.34 | 183.69 | 4.97 | 9.89 |
| 2026 | 1.72 | 0.09 | 30.51 | 173.55 | 8.76 | 4.82 |
| IS | 1.15 | 0.06 | 21.56 | 171.54 | 15.81 | 3.61 |
| semiOS | 3.82 | 0.2 | 48.44 | 178.62 | 8.76 | 7.36 |
| Total | 1.91 | 0.1 | 30.44 | 173.88 | 15.81 | 4.85 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs, as in the bsc flow alpha: hot-wallet breadth over a day and 6 hours, crossvenue share -->
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" out="G"/>
      <Node type="rolling_sum" in="G" window="16|24|36" out="rg"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="24" out="Hsd"/>
      <Node type="rolling_sum" in="Ht" window="24" out="Hst"/>
      <Node type="div" in="Hsd,Hst" out="Hr"/>
      <Node type="rolling_decay" in="Hr" window="72" out="Hy"/>
      <Node type="universe" in="Hy" universeId="MinCap20MVol2M_NF10" out="Hu"/>
      <Node type="csrank" in="Hu" out="Hk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" out="Xx"/>
      <Node type="rolling_sum" in="Xx" window="24" out="Xsx"/>
      <Node type="div" in="Xsx,rg" out="Xr"/>
      <Node type="rolling_decay" in="Xr" window="72" out="Xy"/>
      <Node type="universe" in="Xy" universeId="MinCap20MVol2M_NF10" out="Xu"/>
      <Node type="csrank" in="Xu" out="Xk"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="24" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="add" in="Hk,Xk" out="s1"/>
      <Node type="add" in="s1,Phk" out="s2"/>
      <Node type="add" in="s2,Phk" out="s"/>
      <!-- flow score flipped: broad deposits and venue shuffling mean coming selling -->
      <Node type="flip" in="s" out="FS"/>
      <!-- holding legs: inventory high vs its weeks (short), piling onto one exchange and one wallet (long) -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="all" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
      <Node type="rolling_zscore" in="H" window="480" out="ZH"/>
      <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
      <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
      <Node type="universe" in="ZH" universeId="MinCap20MVol2M_NF10" out="UH"/>
      <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
      <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
      <Node type="csrank" in="UH" out="RH"/>
      <Node type="csrank" in="UC" out="RC"/>
      <Node type="csrank" in="UT" out="RT"/>
      <Node type="flip" in="RH" out="FH"/>
      <Node type="add" in="FH,RC" out="M1"/>
      <Node type="add" in="M1,RT" out="M0"/>
      <Node type="rolling_decay" in="M0" window="112|168|252" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <!-- holding weight x1 or x2 against the flow score -->
      <Node type="add" in="FS,M2" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 160 · bitmeta · af-bsc-flow-holding-1 select3 · set 3
- Title: sweep of idea 33 set 3
- Sentence: BSC exchange flows signalling coming selling are shorted, combined with exchange inventory high versus recent weeks shorted and inventory piling onto one exchange longed
- Params: `{"rg.window": "24", "M.window": "112"}`
- Pool corr: 0.2940989336795648  ·  mine: 0.9193144650234661

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.53 | 0.08 | 28.67 | 168.44 | 14.97 | 4.69 | 17.0 | 17.0 |
| semiOS | 3.82 | 0.2 | 51.68 | 171.26 | 8.33 | 8.24 | 32.0 | 32.0 |
| Total | 2.1 | 0.11 | 36.28 | 169.36 | 14.97 | 5.86 | 22.0 | 22.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.06 | 0.16 | 80.36 | 166.13 | 14.34 | 13.25 |
| 2022 | 0.76 | 0.04 | 12.09 | 176.15 | 11.86 | 1.88 |
| 2023 | 1.53 | 0.08 | 15.99 | 171.98 | 11.36 | 2.55 |
| 2024 | 0.38 | 0.02 | 5.88 | 159.39 | 6.6 | 1.01 |
| 2025 | 4.59 | 0.24 | 62.96 | 174.55 | 6.1 | 9.88 |
| 2026 | 2.48 | 0.13 | 40.37 | 167.99 | 8.33 | 6.58 |
| IS | 1.53 | 0.08 | 28.67 | 168.44 | 14.97 | 4.69 |
| semiOS | 3.82 | 0.2 | 51.68 | 171.26 | 8.33 | 8.24 |
| Total | 2.1 | 0.11 | 36.28 | 169.36 | 14.97 | 5.86 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs, as in the bsc flow alpha: hot-wallet breadth over a day and 6 hours, crossvenue share -->
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" out="G"/>
      <Node type="rolling_sum" in="G" window="16|24|36" out="rg"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="24" out="Hsd"/>
      <Node type="rolling_sum" in="Ht" window="24" out="Hst"/>
      <Node type="div" in="Hsd,Hst" out="Hr"/>
      <Node type="rolling_decay" in="Hr" window="72" out="Hy"/>
      <Node type="universe" in="Hy" universeId="MinCap20MVol2M_NF10" out="Hu"/>
      <Node type="csrank" in="Hu" out="Hk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" out="Xx"/>
      <Node type="rolling_sum" in="Xx" window="24" out="Xsx"/>
      <Node type="div" in="Xsx,rg" out="Xr"/>
      <Node type="rolling_decay" in="Xr" window="72" out="Xy"/>
      <Node type="universe" in="Xy" universeId="MinCap20MVol2M_NF10" out="Xu"/>
      <Node type="csrank" in="Xu" out="Xk"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="24" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="add" in="Hk,Xk" out="s1"/>
      <Node type="add" in="s1,Phk" out="s2"/>
      <Node type="add" in="s2,Phk" out="s"/>
      <!-- flow score flipped: broad deposits and venue shuffling mean coming selling -->
      <Node type="flip" in="s" out="FS"/>
      <!-- holding legs: inventory high vs its weeks (short), piling onto one exchange and one wallet (long) -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="all" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
      <Node type="rolling_zscore" in="H" window="480" out="ZH"/>
      <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
      <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
      <Node type="universe" in="ZH" universeId="MinCap20MVol2M_NF10" out="UH"/>
      <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
      <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
      <Node type="csrank" in="UH" out="RH"/>
      <Node type="csrank" in="UC" out="RC"/>
      <Node type="csrank" in="UT" out="RT"/>
      <Node type="flip" in="RH" out="FH"/>
      <Node type="add" in="FH,RC" out="M1"/>
      <Node type="add" in="M1,RT" out="M0"/>
      <Node type="rolling_decay" in="M0" window="112|168|252" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <!-- holding weight x1 or x2 against the flow score -->
      <Node type="add" in="FS,M2" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 162 · bitmeta · af-bsc-flow-holding-1 select3 · set 5
- Title: sweep of idea 33 set 3
- Sentence: BSC exchange flows signalling coming selling are shorted, combined with exchange inventory high versus recent weeks shorted and inventory piling onto one exchange longed
- Params: `{"rg.window": "24", "M.window": "252"}`
- Pool corr: 0.31735614960869596  ·  mine: 0.8326902382217396
- IR estimated from pnl curve: 0.1331

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.15 | 0.06 | 22.08 | 171.42 | 16.03 | 3.7 | 16.0 | 16.0 |
| semiOS | 3.82 | 0.2 | 48.26 | 178.94 | 9.26 | 7.32 | 30.0 | 29.0 |
| Total | 1.91 | 0.1 | 30.74 | 173.91 | 16.03 | 4.9 | 21.0 | 20.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.1 | 0.11 | 56.78 | 153.84 | 16.03 | 10.11 |
| 2022 | 0.96 | 0.05 | 14.2 | 184.68 | 11.98 | 2.11 |
| 2023 | 2.1 | 0.11 | 21.09 | 179.74 | 10.57 | 3.21 |
| 2024 | -0.38 | -0.02 | -4.13 | 167.3 | 13.06 | -0.68 |
| 2025 | 4.97 | 0.26 | 66.94 | 183.78 | 4.9 | 9.98 |
| 2026 | 1.72 | 0.09 | 29.56 | 174.12 | 9.26 | 4.65 |
| IS | 1.15 | 0.06 | 22.08 | 171.42 | 16.03 | 3.7 |
| semiOS | 3.82 | 0.2 | 48.26 | 178.94 | 9.26 | 7.32 |
| Total | 1.91 | 0.1 | 30.74 | 173.91 | 16.03 | 4.9 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs, as in the bsc flow alpha: hot-wallet breadth over a day and 6 hours, crossvenue share -->
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" out="G"/>
      <Node type="rolling_sum" in="G" window="16|24|36" out="rg"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="24" out="Hsd"/>
      <Node type="rolling_sum" in="Ht" window="24" out="Hst"/>
      <Node type="div" in="Hsd,Hst" out="Hr"/>
      <Node type="rolling_decay" in="Hr" window="72" out="Hy"/>
      <Node type="universe" in="Hy" universeId="MinCap20MVol2M_NF10" out="Hu"/>
      <Node type="csrank" in="Hu" out="Hk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" out="Xx"/>
      <Node type="rolling_sum" in="Xx" window="24" out="Xsx"/>
      <Node type="div" in="Xsx,rg" out="Xr"/>
      <Node type="rolling_decay" in="Xr" window="72" out="Xy"/>
      <Node type="universe" in="Xy" universeId="MinCap20MVol2M_NF10" out="Xu"/>
      <Node type="csrank" in="Xu" out="Xk"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="24" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="add" in="Hk,Xk" out="s1"/>
      <Node type="add" in="s1,Phk" out="s2"/>
      <Node type="add" in="s2,Phk" out="s"/>
      <!-- flow score flipped: broad deposits and venue shuffling mean coming selling -->
      <Node type="flip" in="s" out="FS"/>
      <!-- holding legs: inventory high vs its weeks (short), piling onto one exchange and one wallet (long) -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="all" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
      <Node type="rolling_zscore" in="H" window="480" out="ZH"/>
      <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
      <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
      <Node type="universe" in="ZH" universeId="MinCap20MVol2M_NF10" out="UH"/>
      <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
      <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
      <Node type="csrank" in="UH" out="RH"/>
      <Node type="csrank" in="UC" out="RC"/>
      <Node type="csrank" in="UT" out="RT"/>
      <Node type="flip" in="RH" out="FH"/>
      <Node type="add" in="FH,RC" out="M1"/>
      <Node type="add" in="M1,RT" out="M0"/>
      <Node type="rolling_decay" in="M0" window="112|168|252" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <!-- holding weight x1 or x2 against the flow score -->
      <Node type="add" in="FS,M2" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 163 · bitmeta · af-bsc-flow-holding-1 select3 · set 6
- Title: sweep of idea 33 set 3
- Sentence: BSC exchange flows signalling coming selling are shorted, combined with exchange inventory high versus recent weeks shorted and inventory piling onto one exchange longed
- Params: `{"rg.window": "36", "M.window": "112"}`
- Pool corr: 0.29531515852944135  ·  mine: 0.9177007600040811

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.34 | 0.07 | 28.46 | 168.14 | 15.06 | 4.69 | 17.0 | 17.0 |
| semiOS | 3.82 | 0.2 | 50.73 | 171.58 | 8.26 | 8.06 | 32.0 | 32.0 |
| Total | 2.1 | 0.11 | 35.82 | 169.28 | 15.06 | 5.8 | 22.0 | 22.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.06 | 0.16 | 79.96 | 164.22 | 14.29 | 13.34 |
| 2022 | 0.76 | 0.04 | 12.02 | 176.51 | 11.96 | 1.87 |
| 2023 | 1.53 | 0.08 | 15.65 | 172.18 | 11.39 | 2.49 |
| 2024 | 0.38 | 0.02 | 5.85 | 159.56 | 6.73 | 1.0 |
| 2025 | 4.59 | 0.24 | 62.74 | 174.92 | 6.13 | 9.83 |
| 2026 | 2.29 | 0.12 | 38.68 | 168.26 | 8.26 | 6.3 |
| IS | 1.34 | 0.07 | 28.46 | 168.14 | 15.06 | 4.69 |
| semiOS | 3.82 | 0.2 | 50.73 | 171.58 | 8.26 | 8.06 |
| Total | 2.1 | 0.11 | 35.82 | 169.28 | 15.06 | 5.8 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs, as in the bsc flow alpha: hot-wallet breadth over a day and 6 hours, crossvenue share -->
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" out="G"/>
      <Node type="rolling_sum" in="G" window="16|24|36" out="rg"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="24" out="Hsd"/>
      <Node type="rolling_sum" in="Ht" window="24" out="Hst"/>
      <Node type="div" in="Hsd,Hst" out="Hr"/>
      <Node type="rolling_decay" in="Hr" window="72" out="Hy"/>
      <Node type="universe" in="Hy" universeId="MinCap20MVol2M_NF10" out="Hu"/>
      <Node type="csrank" in="Hu" out="Hk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" out="Xx"/>
      <Node type="rolling_sum" in="Xx" window="24" out="Xsx"/>
      <Node type="div" in="Xsx,rg" out="Xr"/>
      <Node type="rolling_decay" in="Xr" window="72" out="Xy"/>
      <Node type="universe" in="Xy" universeId="MinCap20MVol2M_NF10" out="Xu"/>
      <Node type="csrank" in="Xu" out="Xk"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="24" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="add" in="Hk,Xk" out="s1"/>
      <Node type="add" in="s1,Phk" out="s2"/>
      <Node type="add" in="s2,Phk" out="s"/>
      <!-- flow score flipped: broad deposits and venue shuffling mean coming selling -->
      <Node type="flip" in="s" out="FS"/>
      <!-- holding legs: inventory high vs its weeks (short), piling onto one exchange and one wallet (long) -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="all" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
      <Node type="rolling_zscore" in="H" window="480" out="ZH"/>
      <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
      <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
      <Node type="universe" in="ZH" universeId="MinCap20MVol2M_NF10" out="UH"/>
      <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
      <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
      <Node type="csrank" in="UH" out="RH"/>
      <Node type="csrank" in="UC" out="RC"/>
      <Node type="csrank" in="UT" out="RT"/>
      <Node type="flip" in="RH" out="FH"/>
      <Node type="add" in="FH,RC" out="M1"/>
      <Node type="add" in="M1,RT" out="M0"/>
      <Node type="rolling_decay" in="M0" window="112|168|252" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <!-- holding weight x1 or x2 against the flow score -->
      <Node type="add" in="FS,M2" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 177 · bitmeta · af-bsc-cex-flow-claude-1 select5 · set 0
- Title: sweep of idea 6 set 3
- Sentence: BSC hot exchange wallets receiving a coin plus cross venue shuffling and hot wallet net deposits signal coming selling, short it
- Params: `{"rg.window": "16", "Phy.window": "16"}`
- Pool corr: 0.40311580351728227  ·  mine: 0.7528459817379057
- IR estimated from pnl curve: 0.1377

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 34.03 | 220.39 | 19.15 | 4.53 | 18.0 | 19.0 |
| semiOS | 2.67 | 0.14 | 33.78 | 239.5 | 9.8 | 3.83 | 35.0 | 37.0 |
| Total | 1.91 | 0.1 | 33.92 | 226.75 | 19.15 | 4.3 | 24.0 | 25.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 96.61 | 198.2 | 11.55 | 13.35 |
| 2022 | 0.38 | 0.02 | 4.16 | 234.37 | 19.15 | 0.49 |
| 2023 | 2.1 | 0.11 | 22.12 | 228.71 | 6.89 | 2.65 |
| 2024 | 0.96 | 0.05 | 13.16 | 220.22 | 11.17 | 1.64 |
| 2025 | 3.25 | 0.17 | 46.2 | 245.69 | 7.51 | 5.15 |
| 2026 | 1.34 | 0.07 | 21.28 | 233.32 | 9.8 | 2.5 |
| IS | 1.72 | 0.09 | 34.03 | 220.39 | 19.15 | 4.53 |
| semiOS | 2.67 | 0.14 | 33.78 | 239.5 | 9.8 | 3.83 |
| Total | 1.91 | 0.1 | 33.92 | 226.75 | 19.15 | 4.3 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- hot wallet breadth H plus crossvenue X plus a third candidate leg to lower pool correlation -->
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" out="G"/>
      <Node type="rolling_sum" in="G" window="16|24|36" out="rg"/>
      <Node type="rolling_sum" in="G" window="72" out="rg3"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" class="hot" out="Gh"/>
      <Node type="rolling_sum" in="Gh" window="24" out="rgh"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="24" out="Hsd"/>
      <Node type="rolling_sum" in="Ht" window="24" out="Hst"/>
      <Node type="div" in="Hsd,Hst" out="Hr"/>
      <Node type="rolling_decay" in="Hr" window="72" out="Hy"/>
      <Node type="universe" in="Hy" universeId="MinCap20MVol2M_NF10" out="Hu"/>
      <Node type="csrank" in="Hu" out="Hk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" out="Xx"/>
      <Node type="rolling_sum" in="Xx" window="24" out="Xsx"/>
      <Node type="div" in="Xsx,rg" out="Xr"/>
      <Node type="rolling_decay" in="Xr" window="72" out="Xy"/>
      <Node type="universe" in="Xy" universeId="MinCap20MVol2M_NF10" out="Xu"/>
      <Node type="csrank" in="Xu" out="Xk"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="net" unit="shares" class="hot" out="Ahx"/>
      <Node type="rolling_sum" in="Ahx" window="24" out="Ahsx"/>
      <Node type="div" in="Ahsx,rgh" out="Ahr"/>
      <Node type="rolling_decay" in="Ahr" window="72" out="Ahy"/>
      <Node type="universe" in="Ahy" universeId="MinCap20MVol2M_NF10" out="Ahu"/>
      <Node type="csrank" in="Ahu" out="Ahk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" class="hot" out="Xhx"/>
      <Node type="rolling_sum" in="Xhx" window="24" out="Xhsx"/>
      <Node type="div" in="Xhsx,rgh" out="Xhr"/>
      <Node type="rolling_decay" in="Xhr" window="72" out="Xhy"/>
      <Node type="universe" in="Xhy" universeId="MinCap20MVol2M_NF10" out="Xhu"/>
      <Node type="csrank" in="Xhu" out="Xhk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" out="X3x"/>
      <Node type="rolling_sum" in="X3x" window="72" out="X3sx"/>
      <Node type="div" in="X3sx,rg3" out="X3r"/>
      <Node type="rolling_decay" in="X3r" window="168" out="X3y"/>
      <Node type="universe" in="X3y" universeId="MinCap20MVol2M_NF10" out="X3u"/>
      <Node type="csrank" in="X3u" out="X3k"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" class="hot" out="Phi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" class="hot" out="Pho"/>
      <Node type="flip" in="Pho" out="Phn"/>
      <Node type="add" in="Phi,Phn" out="Phd"/>
      <Node type="add" in="Phi,Pho" out="Pht"/>
      <Node type="rolling_sum" in="Phd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Pht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="16|24|36" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="bsc.cex.largest" side="in" unit="shares" class="hot" out="Dhi"/>
      <Node type="load_template_data" name="bsc.cex.largest" side="out" unit="shares" class="hot" out="Dho"/>
      <Node type="flip" in="Dho" out="Dhn"/>
      <Node type="add" in="Dhi,Dhn" out="Dhd"/>
      <Node type="add" in="Dhi,Dho" out="Dht"/>
      <Node type="rolling_sum" in="Dhd" window="24" out="Dhsd"/>
      <Node type="rolling_sum" in="Dht" window="24" out="Dhst"/>
      <Node type="div" in="Dhsd,Dhst" out="Dhr"/>
      <Node type="rolling_decay" in="Dhr" window="72" out="Dhy"/>
      <Node type="universe" in="Dhy" universeId="MinCap20MVol2M_NF10" out="Dhu"/>
      <Node type="csrank" in="Dhu" out="Dhk"/>
      <Node type="add" in="Hk,Xk" out="s1"/>
      <Node type="add" in="s1,Phk" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="csznormalize" in="S" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 178 · bitmeta · af-bsc-cex-flow-claude-1 select5 · set 1
- Title: sweep of idea 6 set 3
- Sentence: BSC hot exchange wallets receiving a coin plus cross venue shuffling and hot wallet net deposits signal coming selling, short it
- Params: `{"rg.window": "16", "Phy.window": "24"}`
- Pool corr: 0.4373876500694319  ·  mine: 0.7725031372912484
- IR estimated from pnl curve: 0.1391

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 35.1 | 178.97 | 18.78 | 5.65 | 18.0 | 18.0 |
| semiOS | 2.48 | 0.13 | 33.06 | 194.69 | 10.27 | 4.62 | 33.0 | 35.0 |
| Total | 1.91 | 0.1 | 34.4 | 184.21 | 18.78 | 5.3 | 23.0 | 24.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.63 | 0.19 | 99.76 | 165.7 | 12.12 | 16.49 |
| 2022 | 0.38 | 0.02 | 4.82 | 188.72 | 18.78 | 0.7 |
| 2023 | 2.29 | 0.12 | 23.61 | 183.35 | 5.78 | 3.53 |
| 2024 | 0.96 | 0.05 | 12.15 | 178.09 | 11.61 | 1.87 |
| 2025 | 3.25 | 0.17 | 48.44 | 198.22 | 7.2 | 6.7 |
| 2026 | 1.15 | 0.06 | 17.59 | 191.17 | 10.27 | 2.52 |
| IS | 1.72 | 0.09 | 35.1 | 178.97 | 18.78 | 5.65 |
| semiOS | 2.48 | 0.13 | 33.06 | 194.69 | 10.27 | 4.62 |
| Total | 1.91 | 0.1 | 34.4 | 184.21 | 18.78 | 5.3 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- hot wallet breadth H plus crossvenue X plus a third candidate leg to lower pool correlation -->
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" out="G"/>
      <Node type="rolling_sum" in="G" window="16|24|36" out="rg"/>
      <Node type="rolling_sum" in="G" window="72" out="rg3"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" class="hot" out="Gh"/>
      <Node type="rolling_sum" in="Gh" window="24" out="rgh"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="24" out="Hsd"/>
      <Node type="rolling_sum" in="Ht" window="24" out="Hst"/>
      <Node type="div" in="Hsd,Hst" out="Hr"/>
      <Node type="rolling_decay" in="Hr" window="72" out="Hy"/>
      <Node type="universe" in="Hy" universeId="MinCap20MVol2M_NF10" out="Hu"/>
      <Node type="csrank" in="Hu" out="Hk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" out="Xx"/>
      <Node type="rolling_sum" in="Xx" window="24" out="Xsx"/>
      <Node type="div" in="Xsx,rg" out="Xr"/>
      <Node type="rolling_decay" in="Xr" window="72" out="Xy"/>
      <Node type="universe" in="Xy" universeId="MinCap20MVol2M_NF10" out="Xu"/>
      <Node type="csrank" in="Xu" out="Xk"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="net" unit="shares" class="hot" out="Ahx"/>
      <Node type="rolling_sum" in="Ahx" window="24" out="Ahsx"/>
      <Node type="div" in="Ahsx,rgh" out="Ahr"/>
      <Node type="rolling_decay" in="Ahr" window="72" out="Ahy"/>
      <Node type="universe" in="Ahy" universeId="MinCap20MVol2M_NF10" out="Ahu"/>
      <Node type="csrank" in="Ahu" out="Ahk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" class="hot" out="Xhx"/>
      <Node type="rolling_sum" in="Xhx" window="24" out="Xhsx"/>
      <Node type="div" in="Xhsx,rgh" out="Xhr"/>
      <Node type="rolling_decay" in="Xhr" window="72" out="Xhy"/>
      <Node type="universe" in="Xhy" universeId="MinCap20MVol2M_NF10" out="Xhu"/>
      <Node type="csrank" in="Xhu" out="Xhk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" out="X3x"/>
      <Node type="rolling_sum" in="X3x" window="72" out="X3sx"/>
      <Node type="div" in="X3sx,rg3" out="X3r"/>
      <Node type="rolling_decay" in="X3r" window="168" out="X3y"/>
      <Node type="universe" in="X3y" universeId="MinCap20MVol2M_NF10" out="X3u"/>
      <Node type="csrank" in="X3u" out="X3k"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" class="hot" out="Phi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" class="hot" out="Pho"/>
      <Node type="flip" in="Pho" out="Phn"/>
      <Node type="add" in="Phi,Phn" out="Phd"/>
      <Node type="add" in="Phi,Pho" out="Pht"/>
      <Node type="rolling_sum" in="Phd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Pht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="16|24|36" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="bsc.cex.largest" side="in" unit="shares" class="hot" out="Dhi"/>
      <Node type="load_template_data" name="bsc.cex.largest" side="out" unit="shares" class="hot" out="Dho"/>
      <Node type="flip" in="Dho" out="Dhn"/>
      <Node type="add" in="Dhi,Dhn" out="Dhd"/>
      <Node type="add" in="Dhi,Dho" out="Dht"/>
      <Node type="rolling_sum" in="Dhd" window="24" out="Dhsd"/>
      <Node type="rolling_sum" in="Dht" window="24" out="Dhst"/>
      <Node type="div" in="Dhsd,Dhst" out="Dhr"/>
      <Node type="rolling_decay" in="Dhr" window="72" out="Dhy"/>
      <Node type="universe" in="Dhy" universeId="MinCap20MVol2M_NF10" out="Dhu"/>
      <Node type="csrank" in="Dhu" out="Dhk"/>
      <Node type="add" in="Hk,Xk" out="s1"/>
      <Node type="add" in="s1,Phk" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="csznormalize" in="S" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 180 · bitmeta · af-bsc-cex-flow-claude-1 select5 · set 3
- Title: sweep of idea 6 set 3
- Sentence: BSC hot exchange wallets receiving a coin plus cross venue shuffling and hot wallet net deposits signal coming selling, short it
- Params: `{"rg.window": "24", "Phy.window": "16"}`
- Pool corr: 0.3878029362278245  ·  mine: 0.7563314810708813
- IR estimated from pnl curve: 0.1384

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 34.3 | 220.62 | 19.5 | 4.56 | 18.0 | 19.0 |
| semiOS | 2.67 | 0.14 | 33.16 | 238.98 | 11.62 | 3.76 | 35.0 | 38.0 |
| Total | 1.91 | 0.1 | 33.89 | 226.73 | 19.5 | 4.29 | 24.0 | 25.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.63 | 0.19 | 98.63 | 199.48 | 11.86 | 13.55 |
| 2022 | 0.19 | 0.01 | 2.82 | 235.91 | 19.5 | 0.33 |
| 2023 | 2.1 | 0.11 | 21.95 | 228.01 | 6.97 | 2.64 |
| 2024 | 0.96 | 0.05 | 13.72 | 219.02 | 11.32 | 1.72 |
| 2025 | 3.44 | 0.18 | 47.84 | 244.62 | 8.26 | 5.36 |
| 2026 | 1.15 | 0.06 | 18.39 | 233.36 | 11.62 | 2.16 |
| IS | 1.72 | 0.09 | 34.3 | 220.62 | 19.5 | 4.56 |
| semiOS | 2.67 | 0.14 | 33.16 | 238.98 | 11.62 | 3.76 |
| Total | 1.91 | 0.1 | 33.89 | 226.73 | 19.5 | 4.29 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- hot wallet breadth H plus crossvenue X plus a third candidate leg to lower pool correlation -->
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" out="G"/>
      <Node type="rolling_sum" in="G" window="16|24|36" out="rg"/>
      <Node type="rolling_sum" in="G" window="72" out="rg3"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" class="hot" out="Gh"/>
      <Node type="rolling_sum" in="Gh" window="24" out="rgh"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="24" out="Hsd"/>
      <Node type="rolling_sum" in="Ht" window="24" out="Hst"/>
      <Node type="div" in="Hsd,Hst" out="Hr"/>
      <Node type="rolling_decay" in="Hr" window="72" out="Hy"/>
      <Node type="universe" in="Hy" universeId="MinCap20MVol2M_NF10" out="Hu"/>
      <Node type="csrank" in="Hu" out="Hk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" out="Xx"/>
      <Node type="rolling_sum" in="Xx" window="24" out="Xsx"/>
      <Node type="div" in="Xsx,rg" out="Xr"/>
      <Node type="rolling_decay" in="Xr" window="72" out="Xy"/>
      <Node type="universe" in="Xy" universeId="MinCap20MVol2M_NF10" out="Xu"/>
      <Node type="csrank" in="Xu" out="Xk"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="net" unit="shares" class="hot" out="Ahx"/>
      <Node type="rolling_sum" in="Ahx" window="24" out="Ahsx"/>
      <Node type="div" in="Ahsx,rgh" out="Ahr"/>
      <Node type="rolling_decay" in="Ahr" window="72" out="Ahy"/>
      <Node type="universe" in="Ahy" universeId="MinCap20MVol2M_NF10" out="Ahu"/>
      <Node type="csrank" in="Ahu" out="Ahk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" class="hot" out="Xhx"/>
      <Node type="rolling_sum" in="Xhx" window="24" out="Xhsx"/>
      <Node type="div" in="Xhsx,rgh" out="Xhr"/>
      <Node type="rolling_decay" in="Xhr" window="72" out="Xhy"/>
      <Node type="universe" in="Xhy" universeId="MinCap20MVol2M_NF10" out="Xhu"/>
      <Node type="csrank" in="Xhu" out="Xhk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" out="X3x"/>
      <Node type="rolling_sum" in="X3x" window="72" out="X3sx"/>
      <Node type="div" in="X3sx,rg3" out="X3r"/>
      <Node type="rolling_decay" in="X3r" window="168" out="X3y"/>
      <Node type="universe" in="X3y" universeId="MinCap20MVol2M_NF10" out="X3u"/>
      <Node type="csrank" in="X3u" out="X3k"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" class="hot" out="Phi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" class="hot" out="Pho"/>
      <Node type="flip" in="Pho" out="Phn"/>
      <Node type="add" in="Phi,Phn" out="Phd"/>
      <Node type="add" in="Phi,Pho" out="Pht"/>
      <Node type="rolling_sum" in="Phd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Pht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="16|24|36" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="bsc.cex.largest" side="in" unit="shares" class="hot" out="Dhi"/>
      <Node type="load_template_data" name="bsc.cex.largest" side="out" unit="shares" class="hot" out="Dho"/>
      <Node type="flip" in="Dho" out="Dhn"/>
      <Node type="add" in="Dhi,Dhn" out="Dhd"/>
      <Node type="add" in="Dhi,Dho" out="Dht"/>
      <Node type="rolling_sum" in="Dhd" window="24" out="Dhsd"/>
      <Node type="rolling_sum" in="Dht" window="24" out="Dhst"/>
      <Node type="div" in="Dhsd,Dhst" out="Dhr"/>
      <Node type="rolling_decay" in="Dhr" window="72" out="Dhy"/>
      <Node type="universe" in="Dhy" universeId="MinCap20MVol2M_NF10" out="Dhu"/>
      <Node type="csrank" in="Dhu" out="Dhk"/>
      <Node type="add" in="Hk,Xk" out="s1"/>
      <Node type="add" in="s1,Phk" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="csznormalize" in="S" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 198 · bitmeta · af-solana-flow-holding-2 select3 · set 8
- Title: sweep of idea 40 set 3
- Sentence: Solana whales depositing and many exchanges taking a coin in are shorted, combined with exchange inventory high versus recent weeks shorted and inventory piling onto one exchange longed
- Params: `{"Lsd.window": "36", "M.window": "252"}`
- Pool corr: 0.33396051550733696  ·  mine: 0.8332414977841002
- IR estimated from pnl curve: 0.1165

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 69.49 | 70.34 | 21.21 | 36.14 | 2.0 | 2.0 |
| semiOS | 1.34 | 0.07 | 22.43 | 69.74 | 12.75 | 8.84 | 15.0 | 15.0 |
| Total | 1.91 | 0.1 | 50.41 | 70.08 | 21.21 | 25.13 | 7.0 | 7.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2022 | -0.76 | -0.04 | -28.55 | 89.2 | 21.21 | -8.77 |
| 2023 | 3.44 | 0.18 | 138.73 | 46.74 | 14.12 | 81.32 |
| 2024 | 2.67 | 0.14 | 97.12 | 74.97 | 19.42 | 35.49 |
| 2025 | 1.34 | 0.07 | 26.2 | 68.86 | 11.13 | 10.42 |
| 2026 | 1.15 | 0.06 | 18.53 | 70.64 | 7.48 | 7.19 |
| IS | 2.29 | 0.12 | 69.49 | 70.34 | 21.21 | 36.14 |
| semiOS | 1.34 | 0.07 | 22.43 | 69.74 | 12.75 | 8.84 |
| Total | 1.91 | 0.1 | 50.41 | 70.08 | 21.21 | 25.13 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- whale flow: biggest single deposit minus biggest withdrawal over both, a day -->
      <Node type="load_template_data" name="solana.cex.largest" side="in" unit="shares" exchange="all" class="all" out="Li"/>
      <Node type="load_template_data" name="solana.cex.largest" side="out" unit="shares" exchange="all" class="all" out="Lo"/>
      <Node type="flip" in="Lo" out="nLo"/>
      <Node type="add" in="Li,nLo" out="Ld"/>
      <Node type="add" in="Li,Lo" out="Lt"/>
      <Node type="rolling_sum" in="Ld" window="16|24|36" out="Lsd"/>
      <Node type="rolling_sum" in="Lt" window="24" out="Lst"/>
      <Node type="div" in="Lsd,Lst" out="Lr"/>
      <Node type="rolling_decay" in="Lr" window="72" out="Ly"/>
      <!-- venue breadth: how many exchanges took the coin in minus let it out, over both, a day -->
      <Node type="load_template_data" name="solana.cex.exchanges" side="in" exchange="all" out="Ei"/>
      <Node type="load_template_data" name="solana.cex.exchanges" side="out" exchange="all" out="Eo"/>
      <Node type="flip" in="Eo" out="nEo"/>
      <Node type="add" in="Ei,nEo" out="Ed"/>
      <Node type="add" in="Ei,Eo" out="Et"/>
      <Node type="rolling_sum" in="Ed" window="24" out="Esd"/>
      <Node type="rolling_sum" in="Et" window="24" out="Est"/>
      <Node type="div" in="Esd,Est" out="Er"/>
      <Node type="rolling_decay" in="Er" window="72" out="Ey"/>
      <Node type="universe" in="Ly" universeId="MinCap20MVol2M_NF10" out="Lu"/>
      <Node type="universe" in="Ey" universeId="MinCap20MVol2M_NF10" out="Eu"/>
      <Node type="csrank" in="Lu" out="Lk"/>
      <Node type="csrank" in="Eu" out="Ek"/>
      <Node type="add" in="Lk,Ek" out="s"/>
      <!-- whales depositing and many venues taking the coin in: coming selling, short -->
      <Node type="flip" in="s" out="FS"/>
      <!-- holding legs: inventory high vs its weeks (short), piling onto one exchange and one wallet (long) -->
      <Node type="load_template_data" name="solana.cex.holding" unit="shares" exchange="all" class="all" out="H"/>
      <Node type="load_template_data" name="solana.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="solana.cex.top_share" exchange="all" class="all" out="T"/>
      <Node type="rolling_zscore" in="H" window="480" out="ZH"/>
      <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
      <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
      <Node type="universe" in="ZH" universeId="MinCap20MVol2M_NF10" out="UH"/>
      <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
      <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
      <Node type="csrank" in="UH" out="RH"/>
      <Node type="csrank" in="UC" out="RC"/>
      <Node type="csrank" in="UT" out="RT"/>
      <Node type="flip" in="RH" out="FH"/>
      <Node type="add" in="FH,RC" out="M1"/>
      <Node type="add" in="M1,RT" out="M0"/>
      <Node type="rolling_decay" in="M0" window="112|168|252" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <Node type="add" in="FS,M2" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 200 · bitmeta · af-bsc-cex-flow-claude-1 select6 · set 1
- Title: sweep of idea 42 set 6
- Sentence: BSC hot exchange wallets receiving a coin plus cross venue shuffling and hot wallet net deposits signal coming selling, short it
- Params: `{"rg.window": "24", "Phy.window": "16"}`
- Pool corr: 0.3878029362278245  ·  mine: 0.9817469539554952
- IR estimated from pnl curve: 0.1384

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 34.3 | 220.62 | 19.5 | 4.56 | 18.0 | 19.0 |
| semiOS | 2.67 | 0.14 | 33.16 | 238.98 | 11.62 | 3.76 | 35.0 | 38.0 |
| Total | 1.91 | 0.1 | 33.89 | 226.73 | 19.5 | 4.29 | 24.0 | 25.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.63 | 0.19 | 98.63 | 199.48 | 11.86 | 13.55 |
| 2022 | 0.19 | 0.01 | 2.82 | 235.91 | 19.5 | 0.33 |
| 2023 | 2.1 | 0.11 | 21.95 | 228.01 | 6.97 | 2.64 |
| 2024 | 0.96 | 0.05 | 13.72 | 219.02 | 11.32 | 1.72 |
| 2025 | 3.44 | 0.18 | 47.84 | 244.62 | 8.26 | 5.36 |
| 2026 | 1.15 | 0.06 | 18.39 | 233.36 | 11.62 | 2.16 |
| IS | 1.72 | 0.09 | 34.3 | 220.62 | 19.5 | 4.56 |
| semiOS | 2.67 | 0.14 | 33.16 | 238.98 | 11.62 | 3.76 |
| Total | 1.91 | 0.1 | 33.89 | 226.73 | 19.5 | 4.29 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- hot wallet breadth H plus crossvenue X plus a third candidate leg to lower pool correlation -->
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" out="G"/>
      <Node type="rolling_sum" in="G" window="24|36|54" out="rg"/>
      <Node type="rolling_sum" in="G" window="72" out="rg3"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" class="hot" out="Gh"/>
      <Node type="rolling_sum" in="Gh" window="24" out="rgh"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="24" out="Hsd"/>
      <Node type="rolling_sum" in="Ht" window="24" out="Hst"/>
      <Node type="div" in="Hsd,Hst" out="Hr"/>
      <Node type="rolling_decay" in="Hr" window="72" out="Hy"/>
      <Node type="universe" in="Hy" universeId="MinCap20MVol2M_NF10" out="Hu"/>
      <Node type="csrank" in="Hu" out="Hk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" out="Xx"/>
      <Node type="rolling_sum" in="Xx" window="24" out="Xsx"/>
      <Node type="div" in="Xsx,rg" out="Xr"/>
      <Node type="rolling_decay" in="Xr" window="72" out="Xy"/>
      <Node type="universe" in="Xy" universeId="MinCap20MVol2M_NF10" out="Xu"/>
      <Node type="csrank" in="Xu" out="Xk"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="net" unit="shares" class="hot" out="Ahx"/>
      <Node type="rolling_sum" in="Ahx" window="24" out="Ahsx"/>
      <Node type="div" in="Ahsx,rgh" out="Ahr"/>
      <Node type="rolling_decay" in="Ahr" window="72" out="Ahy"/>
      <Node type="universe" in="Ahy" universeId="MinCap20MVol2M_NF10" out="Ahu"/>
      <Node type="csrank" in="Ahu" out="Ahk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" class="hot" out="Xhx"/>
      <Node type="rolling_sum" in="Xhx" window="24" out="Xhsx"/>
      <Node type="div" in="Xhsx,rgh" out="Xhr"/>
      <Node type="rolling_decay" in="Xhr" window="72" out="Xhy"/>
      <Node type="universe" in="Xhy" universeId="MinCap20MVol2M_NF10" out="Xhu"/>
      <Node type="csrank" in="Xhu" out="Xhk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" out="X3x"/>
      <Node type="rolling_sum" in="X3x" window="72" out="X3sx"/>
      <Node type="div" in="X3sx,rg3" out="X3r"/>
      <Node type="rolling_decay" in="X3r" window="168" out="X3y"/>
      <Node type="universe" in="X3y" universeId="MinCap20MVol2M_NF10" out="X3u"/>
      <Node type="csrank" in="X3u" out="X3k"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" class="hot" out="Phi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" class="hot" out="Pho"/>
      <Node type="flip" in="Pho" out="Phn"/>
      <Node type="add" in="Phi,Phn" out="Phd"/>
      <Node type="add" in="Phi,Pho" out="Pht"/>
      <Node type="rolling_sum" in="Phd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Pht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="11|16|24" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="bsc.cex.largest" side="in" unit="shares" class="hot" out="Dhi"/>
      <Node type="load_template_data" name="bsc.cex.largest" side="out" unit="shares" class="hot" out="Dho"/>
      <Node type="flip" in="Dho" out="Dhn"/>
      <Node type="add" in="Dhi,Dhn" out="Dhd"/>
      <Node type="add" in="Dhi,Dho" out="Dht"/>
      <Node type="rolling_sum" in="Dhd" window="24" out="Dhsd"/>
      <Node type="rolling_sum" in="Dht" window="24" out="Dhst"/>
      <Node type="div" in="Dhsd,Dhst" out="Dhr"/>
      <Node type="rolling_decay" in="Dhr" window="72" out="Dhy"/>
      <Node type="universe" in="Dhy" universeId="MinCap20MVol2M_NF10" out="Dhu"/>
      <Node type="csrank" in="Dhu" out="Dhk"/>
      <Node type="add" in="Hk,Xk" out="s1"/>
      <Node type="add" in="s1,Phk" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="csznormalize" in="S" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 230 · bitmeta · af-solana-flow-holding-2 select4 · set 5
- Title: sweep of idea 43 set 7
- Sentence: Solana whales depositing and many exchanges taking a coin in are shorted, combined with exchange inventory high versus recent weeks shorted and inventory piling onto one exchange longed
- Params: `{"Lsd.window": "36", "M.window": "252"}`
- Pool corr: 0.33396051550733696  ·  mine: 0.8635165106056735
- IR estimated from pnl curve: 0.1165

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 69.49 | 70.34 | 21.21 | 36.14 | 2.0 | 2.0 |
| semiOS | 1.34 | 0.07 | 22.43 | 69.74 | 12.75 | 8.84 | 15.0 | 15.0 |
| Total | 1.91 | 0.1 | 50.41 | 70.08 | 21.21 | 25.13 | 7.0 | 7.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2022 | -0.76 | -0.04 | -28.55 | 89.2 | 21.21 | -8.77 |
| 2023 | 3.44 | 0.18 | 138.73 | 46.74 | 14.12 | 81.32 |
| 2024 | 2.67 | 0.14 | 97.12 | 74.97 | 19.42 | 35.49 |
| 2025 | 1.34 | 0.07 | 26.2 | 68.86 | 11.13 | 10.42 |
| 2026 | 1.15 | 0.06 | 18.53 | 70.64 | 7.48 | 7.19 |
| IS | 2.29 | 0.12 | 69.49 | 70.34 | 21.21 | 36.14 |
| semiOS | 1.34 | 0.07 | 22.43 | 69.74 | 12.75 | 8.84 |
| Total | 1.91 | 0.1 | 50.41 | 70.08 | 21.21 | 25.13 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- whale flow: biggest single deposit minus biggest withdrawal over both, a day -->
      <Node type="load_template_data" name="solana.cex.largest" side="in" unit="shares" exchange="all" class="all" out="Li"/>
      <Node type="load_template_data" name="solana.cex.largest" side="out" unit="shares" exchange="all" class="all" out="Lo"/>
      <Node type="flip" in="Lo" out="nLo"/>
      <Node type="add" in="Li,nLo" out="Ld"/>
      <Node type="add" in="Li,Lo" out="Lt"/>
      <Node type="rolling_sum" in="Ld" window="24|36|54" out="Lsd"/>
      <Node type="rolling_sum" in="Lt" window="24" out="Lst"/>
      <Node type="div" in="Lsd,Lst" out="Lr"/>
      <Node type="rolling_decay" in="Lr" window="72" out="Ly"/>
      <!-- venue breadth: how many exchanges took the coin in minus let it out, over both, a day -->
      <Node type="load_template_data" name="solana.cex.exchanges" side="in" exchange="all" out="Ei"/>
      <Node type="load_template_data" name="solana.cex.exchanges" side="out" exchange="all" out="Eo"/>
      <Node type="flip" in="Eo" out="nEo"/>
      <Node type="add" in="Ei,nEo" out="Ed"/>
      <Node type="add" in="Ei,Eo" out="Et"/>
      <Node type="rolling_sum" in="Ed" window="24" out="Esd"/>
      <Node type="rolling_sum" in="Et" window="24" out="Est"/>
      <Node type="div" in="Esd,Est" out="Er"/>
      <Node type="rolling_decay" in="Er" window="72" out="Ey"/>
      <Node type="universe" in="Ly" universeId="MinCap20MVol2M_NF10" out="Lu"/>
      <Node type="universe" in="Ey" universeId="MinCap20MVol2M_NF10" out="Eu"/>
      <Node type="csrank" in="Lu" out="Lk"/>
      <Node type="csrank" in="Eu" out="Ek"/>
      <Node type="add" in="Lk,Ek" out="s"/>
      <!-- whales depositing and many venues taking the coin in: coming selling, short -->
      <Node type="flip" in="s" out="FS"/>
      <!-- holding legs: inventory high vs its weeks (short), piling onto one exchange and one wallet (long) -->
      <Node type="load_template_data" name="solana.cex.holding" unit="shares" exchange="all" class="all" out="H"/>
      <Node type="load_template_data" name="solana.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="solana.cex.top_share" exchange="all" class="all" out="T"/>
      <Node type="rolling_zscore" in="H" window="480" out="ZH"/>
      <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
      <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
      <Node type="universe" in="ZH" universeId="MinCap20MVol2M_NF10" out="UH"/>
      <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
      <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
      <Node type="csrank" in="UH" out="RH"/>
      <Node type="csrank" in="UC" out="RC"/>
      <Node type="csrank" in="UT" out="RT"/>
      <Node type="flip" in="RH" out="FH"/>
      <Node type="add" in="FH,RC" out="M1"/>
      <Node type="add" in="M1,RT" out="M0"/>
      <Node type="rolling_decay" in="M0" window="112|168|252" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <Node type="add" in="FS,M2" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 360 · bitmeta · af-bsc-cex-holding-1 select5 · set 6
- Title: sweep of idea 65 set 7
- Sentence: Short bsc coins whose exchange inventory is high versus recent weeks, long coins whose exchange inventory piles onto one exchange and one wallet
- Params: `{"ZH.window": "1620", "D.window": "112"}`
- Pool corr: 0.20739200343402456  ·  mine: 0.86256115836327
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 25.07 | 39.6 | 6.4 | 17.34 | 30.0 | 30.0 |
| semiOS | 2.48 | 0.13 | 30.05 | 38.97 | 6.56 | 21.11 | 40.0 | 39.0 |
| Total | 2.29 | 0.12 | 28.23 | 39.18 | 6.56 | 19.74 | 36.0 | 36.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 1.91 | 0.1 | 24.55 | 39.61 | 6.4 | 16.98 |
| 2025 | 2.48 | 0.13 | 28.26 | 37.61 | 6.56 | 20.59 |
| 2026 | 2.29 | 0.12 | 31.88 | 40.33 | 5.45 | 21.66 |
| IS | 1.91 | 0.1 | 25.07 | 39.6 | 6.4 | 17.34 |
| semiOS | 2.48 | 0.13 | 30.05 | 38.97 | 6.56 | 21.11 |
| Total | 2.29 | 0.12 | 28.23 | 39.18 | 6.56 | 19.74 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- H: coins held on exchange wallets, C: share on a single exchange, T: share of the largest wallet -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="all" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
      <!-- inventory high against its own recent weeks: coins ready to be sold -->
      <Node type="rolling_zscore" in="H" window="720|1080|1620" out="ZH"/>
      <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
      <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
      <Node type="universe" in="ZH" universeId="MinCap20MVol2M_NF10" out="UH"/>
      <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
      <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
      <Node type="csrank" in="UH" out="RH"/>
      <Node type="csrank" in="UC" out="RC"/>
      <Node type="csrank" in="UT" out="RT"/>
      <Node type="flip" in="RH" out="FH"/>
      <Node type="add" in="FH,RC" out="A1"/>
      <Node type="add" in="A1,RT" out="A"/>
      <Node type="rolling_decay" in="A" window="112|168|252" out="D"/>
      <Node type="universe" in="D" universeId="MinCap20MVol2M_NF10" out="Du"/>
      <Node type="csznormalize" in="Du" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 361 · bitmeta · af-bsc-cex-holding-1 select5 · set 7
- Title: sweep of idea 65 set 7
- Sentence: Short bsc coins whose exchange inventory is high versus recent weeks, long coins whose exchange inventory piles onto one exchange and one wallet
- Params: `{"ZH.window": "1620", "D.window": "168"}`
- Pool corr: 0.25018881301443713  ·  mine: 0.7913737705504768
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.15 | 0.06 | 13.61 | 32.64 | 7.19 | 11.42 | 29.0 | 29.0 |
| semiOS | 2.48 | 0.13 | 31.99 | 31.79 | 7.46 | 27.56 | 38.0 | 37.0 |
| Total | 2.1 | 0.11 | 25.68 | 32.07 | 7.46 | 22.03 | 35.0 | 34.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 1.15 | 0.06 | 13.04 | 32.62 | 7.19 | 10.95 |
| 2025 | 2.67 | 0.14 | 30.39 | 30.44 | 7.46 | 27.35 |
| 2026 | 2.48 | 0.13 | 33.61 | 33.14 | 4.93 | 27.79 |
| IS | 1.15 | 0.06 | 13.61 | 32.64 | 7.19 | 11.42 |
| semiOS | 2.48 | 0.13 | 31.99 | 31.79 | 7.46 | 27.56 |
| Total | 2.1 | 0.11 | 25.68 | 32.07 | 7.46 | 22.03 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- H: coins held on exchange wallets, C: share on a single exchange, T: share of the largest wallet -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="all" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
      <!-- inventory high against its own recent weeks: coins ready to be sold -->
      <Node type="rolling_zscore" in="H" window="720|1080|1620" out="ZH"/>
      <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
      <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
      <Node type="universe" in="ZH" universeId="MinCap20MVol2M_NF10" out="UH"/>
      <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
      <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
      <Node type="csrank" in="UH" out="RH"/>
      <Node type="csrank" in="UC" out="RC"/>
      <Node type="csrank" in="UT" out="RT"/>
      <Node type="flip" in="RH" out="FH"/>
      <Node type="add" in="FH,RC" out="A1"/>
      <Node type="add" in="A1,RT" out="A"/>
      <Node type="rolling_decay" in="A" window="112|168|252" out="D"/>
      <Node type="universe" in="D" universeId="MinCap20MVol2M_NF10" out="Du"/>
      <Node type="csznormalize" in="Du" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 362 · bitmeta · af-bsc-cex-holding-1 select5 · set 8
- Title: sweep of idea 65 set 7
- Sentence: Short bsc coins whose exchange inventory is high versus recent weeks, long coins whose exchange inventory piles onto one exchange and one wallet
- Params: `{"ZH.window": "1620", "D.window": "252"}`
- Pool corr: 0.21670992493376404  ·  mine: 0.7170107909601329
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.34 | 0.07 | 15.78 | 25.87 | 6.02 | 16.71 | 28.0 | 28.0 |
| semiOS | 2.48 | 0.13 | 26.51 | 25.2 | 6.42 | 29.3 | 36.0 | 35.0 |
| Total | 2.1 | 0.11 | 22.7 | 25.41 | 6.42 | 24.87 | 33.0 | 33.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 1.34 | 0.07 | 15.08 | 25.84 | 6.02 | 15.99 |
| 2025 | 3.25 | 0.17 | 35.44 | 24.1 | 6.42 | 40.29 |
| 2026 | 1.15 | 0.06 | 17.59 | 26.3 | 5.22 | 18.32 |
| IS | 1.34 | 0.07 | 15.78 | 25.87 | 6.02 | 16.71 |
| semiOS | 2.48 | 0.13 | 26.51 | 25.2 | 6.42 | 29.3 |
| Total | 2.1 | 0.11 | 22.7 | 25.41 | 6.42 | 24.87 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- H: coins held on exchange wallets, C: share on a single exchange, T: share of the largest wallet -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="all" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
      <!-- inventory high against its own recent weeks: coins ready to be sold -->
      <Node type="rolling_zscore" in="H" window="720|1080|1620" out="ZH"/>
      <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
      <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
      <Node type="universe" in="ZH" universeId="MinCap20MVol2M_NF10" out="UH"/>
      <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
      <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
      <Node type="csrank" in="UH" out="RH"/>
      <Node type="csrank" in="UC" out="RC"/>
      <Node type="csrank" in="UT" out="RT"/>
      <Node type="flip" in="RH" out="FH"/>
      <Node type="add" in="FH,RC" out="A1"/>
      <Node type="add" in="A1,RT" out="A"/>
      <Node type="rolling_decay" in="A" window="112|168|252" out="D"/>
      <Node type="universe" in="D" universeId="MinCap20MVol2M_NF10" out="Du"/>
      <Node type="csznormalize" in="Du" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 394 · bitmeta · af-bsc-cex-holding-1 select8 · set 3
- Title: robust_probe of idea 74 set 1
- Sentence: Short bsc coins whose exchange inventory in one segment is high versus the last two months, long coins whose inventory piles onto one exchange and one wallet
- Params: `{"ZH.window": "1620", "D.window": "75"}`
- Pool corr: 0.19024152930573585  ·  mine: 0.5467867120792478
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 25.02 | 47.6 | 7.54 | 14.4 | 28.0 | 28.0 |
| semiOS | 2.67 | 0.14 | 45.66 | 44.2 | 8.94 | 28.54 | 29.0 | 29.0 |
| Total | 2.48 | 0.13 | 38.58 | 45.34 | 8.94 | 23.7 | 28.0 | 28.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 2.1 | 0.11 | 24.4 | 47.6 | 7.54 | 14.04 |
| 2025 | 1.34 | 0.07 | 14.31 | 44.73 | 8.94 | 8.76 |
| 2026 | 5.35 | 0.28 | 77.02 | 43.68 | 2.09 | 48.31 |
| IS | 2.1 | 0.11 | 25.02 | 47.6 | 7.54 | 14.4 |
| semiOS | 2.67 | 0.14 | 45.66 | 44.2 | 8.94 | 28.54 |
| Total | 2.48 | 0.13 | 38.58 | 45.34 | 8.94 | 23.7 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- H: coins held on exchange wallets, C: share on a single exchange, T: share of the largest wallet -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="us" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
      <!-- inventory high against its own recent weeks: coins ready to be sold -->
      <Node type="rolling_zscore" in="H" window="1080|1620|2430" out="ZH"/>
      <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
      <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
      <Node type="universe" in="ZH" universeId="MinCap20MVol2M_NF10" out="UH"/>
      <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
      <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
      <Node type="csrank" in="UH" out="RH"/>
      <Node type="csrank" in="UC" out="RC"/>
      <Node type="csrank" in="UT" out="RT"/>
      <Node type="flip" in="RH" out="FH"/>
      <Node type="add" in="FH,RC" out="A1"/>
      <Node type="add" in="A1,RT" out="A"/>
      <Node type="rolling_decay" in="A" window="75|112|168" out="D"/>
      <Node type="universe" in="D" universeId="MinCap20MVol2M_NF10" out="Du"/>
      <Node type="csznormalize" in="Du" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 395 · bitmeta · af-bsc-cex-holding-1 select8 · set 4
- Title: robust_probe of idea 74 set 1
- Sentence: Short bsc coins whose exchange inventory in one segment is high versus the last two months, long coins whose inventory piles onto one exchange and one wallet
- Params: `{"ZH.window": "1620", "D.window": "112"}`
- Pool corr: 0.20024828786235713  ·  mine: 0.5704952545925398
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 24.75 | 40.29 | 6.72 | 16.83 | 27.0 | 27.0 |
| semiOS | 2.67 | 0.14 | 44.22 | 36.96 | 8.91 | 33.02 | 28.0 | 28.0 |
| Total | 2.48 | 0.13 | 37.53 | 38.08 | 8.91 | 27.48 | 28.0 | 27.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 2.1 | 0.11 | 24.16 | 40.3 | 6.72 | 16.42 |
| 2025 | 1.53 | 0.08 | 17.25 | 37.4 | 8.91 | 12.64 |
| 2026 | 4.97 | 0.26 | 71.17 | 36.53 | 2.31 | 53.38 |
| IS | 2.1 | 0.11 | 24.75 | 40.29 | 6.72 | 16.83 |
| semiOS | 2.67 | 0.14 | 44.22 | 36.96 | 8.91 | 33.02 |
| Total | 2.48 | 0.13 | 37.53 | 38.08 | 8.91 | 27.48 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- H: coins held on exchange wallets, C: share on a single exchange, T: share of the largest wallet -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="us" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
      <!-- inventory high against its own recent weeks: coins ready to be sold -->
      <Node type="rolling_zscore" in="H" window="1080|1620|2430" out="ZH"/>
      <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
      <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
      <Node type="universe" in="ZH" universeId="MinCap20MVol2M_NF10" out="UH"/>
      <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
      <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
      <Node type="csrank" in="UH" out="RH"/>
      <Node type="csrank" in="UC" out="RC"/>
      <Node type="csrank" in="UT" out="RT"/>
      <Node type="flip" in="RH" out="FH"/>
      <Node type="add" in="FH,RC" out="A1"/>
      <Node type="add" in="A1,RT" out="A"/>
      <Node type="rolling_decay" in="A" window="75|112|168" out="D"/>
      <Node type="universe" in="D" universeId="MinCap20MVol2M_NF10" out="Du"/>
      <Node type="csznormalize" in="Du" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 396 · bitmeta · af-bsc-cex-holding-1 select8 · set 5
- Title: robust_probe of idea 74 set 1
- Sentence: Short bsc coins whose exchange inventory in one segment is high versus the last two months, long coins whose inventory piles onto one exchange and one wallet
- Params: `{"ZH.window": "1620", "D.window": "168"}`
- Pool corr: 0.2040166730418353  ·  mine: 0.5329851524039043
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 25.82 | 32.75 | 6.26 | 21.6 | 26.0 | 27.0 |
| semiOS | 2.48 | 0.13 | 42.02 | 30.01 | 8.1 | 38.52 | 27.0 | 27.0 |
| Total | 2.48 | 0.13 | 36.42 | 30.92 | 8.1 | 32.71 | 27.0 | 27.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 2.29 | 0.12 | 25.24 | 32.73 | 6.26 | 21.13 |
| 2025 | 1.34 | 0.07 | 16.24 | 30.22 | 8.1 | 14.72 |
| 2026 | 4.59 | 0.24 | 67.77 | 29.81 | 2.64 | 62.28 |
| IS | 2.29 | 0.12 | 25.82 | 32.75 | 6.26 | 21.6 |
| semiOS | 2.48 | 0.13 | 42.02 | 30.01 | 8.1 | 38.52 |
| Total | 2.48 | 0.13 | 36.42 | 30.92 | 8.1 | 32.71 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- H: coins held on exchange wallets, C: share on a single exchange, T: share of the largest wallet -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="us" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
      <!-- inventory high against its own recent weeks: coins ready to be sold -->
      <Node type="rolling_zscore" in="H" window="1080|1620|2430" out="ZH"/>
      <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
      <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
      <Node type="universe" in="ZH" universeId="MinCap20MVol2M_NF10" out="UH"/>
      <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
      <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
      <Node type="csrank" in="UH" out="RH"/>
      <Node type="csrank" in="UC" out="RC"/>
      <Node type="csrank" in="UT" out="RT"/>
      <Node type="flip" in="RH" out="FH"/>
      <Node type="add" in="FH,RC" out="A1"/>
      <Node type="add" in="A1,RT" out="A"/>
      <Node type="rolling_decay" in="A" window="75|112|168" out="D"/>
      <Node type="universe" in="D" universeId="MinCap20MVol2M_NF10" out="Du"/>
      <Node type="csznormalize" in="Du" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 397 · bitmeta · af-bsc-cex-holding-1 select8 · set 6
- Title: robust_probe of idea 74 set 1
- Sentence: Short bsc coins whose exchange inventory in one segment is high versus the last two months, long coins whose inventory piles onto one exchange and one wallet
- Params: `{"ZH.window": "2430", "D.window": "75"}`
- Pool corr: 0.1747991424428789  ·  mine: 0.5623733105784359
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 0.96 | 0.05 | 10.78 | 44.33 | 6.47 | 6.66 | 29.0 | 29.0 |
| semiOS | 2.87 | 0.15 | 47.07 | 43.92 | 9.43 | 29.61 | 31.0 | 30.0 |
| Total | 2.29 | 0.12 | 34.7 | 44.06 | 9.43 | 21.79 | 30.0 | 30.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 0.96 | 0.05 | 9.98 | 44.34 | 6.47 | 6.17 |
| 2025 | 1.53 | 0.08 | 15.98 | 44.45 | 9.43 | 9.85 |
| 2026 | 5.54 | 0.29 | 78.15 | 43.38 | 2.12 | 49.36 |
| IS | 0.96 | 0.05 | 10.78 | 44.33 | 6.47 | 6.66 |
| semiOS | 2.87 | 0.15 | 47.07 | 43.92 | 9.43 | 29.61 |
| Total | 2.29 | 0.12 | 34.7 | 44.06 | 9.43 | 21.79 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- H: coins held on exchange wallets, C: share on a single exchange, T: share of the largest wallet -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="us" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
      <!-- inventory high against its own recent weeks: coins ready to be sold -->
      <Node type="rolling_zscore" in="H" window="1080|1620|2430" out="ZH"/>
      <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
      <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
      <Node type="universe" in="ZH" universeId="MinCap20MVol2M_NF10" out="UH"/>
      <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
      <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
      <Node type="csrank" in="UH" out="RH"/>
      <Node type="csrank" in="UC" out="RC"/>
      <Node type="csrank" in="UT" out="RT"/>
      <Node type="flip" in="RH" out="FH"/>
      <Node type="add" in="FH,RC" out="A1"/>
      <Node type="add" in="A1,RT" out="A"/>
      <Node type="rolling_decay" in="A" window="75|112|168" out="D"/>
      <Node type="universe" in="D" universeId="MinCap20MVol2M_NF10" out="Du"/>
      <Node type="csznormalize" in="Du" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 398 · bitmeta · af-bsc-cex-holding-1 select8 · set 7
- Title: robust_probe of idea 74 set 1
- Sentence: Short bsc coins whose exchange inventory in one segment is high versus the last two months, long coins whose inventory piles onto one exchange and one wallet
- Params: `{"ZH.window": "2430", "D.window": "112"}`
- Pool corr: 0.18260792817729593  ·  mine: 0.5841135812986097
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 0.96 | 0.05 | 9.71 | 37.03 | 6.06 | 7.18 | 29.0 | 29.0 |
| semiOS | 2.87 | 0.15 | 45.22 | 36.65 | 9.42 | 34.02 | 30.0 | 30.0 |
| Total | 2.29 | 0.12 | 33.11 | 36.78 | 9.42 | 24.87 | 29.0 | 29.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 0.76 | 0.04 | 8.91 | 37.06 | 6.06 | 6.59 |
| 2025 | 1.72 | 0.09 | 18.36 | 37.02 | 9.42 | 13.59 |
| 2026 | 5.16 | 0.27 | 72.06 | 36.27 | 2.14 | 54.43 |
| IS | 0.96 | 0.05 | 9.71 | 37.03 | 6.06 | 7.18 |
| semiOS | 2.87 | 0.15 | 45.22 | 36.65 | 9.42 | 34.02 |
| Total | 2.29 | 0.12 | 33.11 | 36.78 | 9.42 | 24.87 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- H: coins held on exchange wallets, C: share on a single exchange, T: share of the largest wallet -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="us" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
      <!-- inventory high against its own recent weeks: coins ready to be sold -->
      <Node type="rolling_zscore" in="H" window="1080|1620|2430" out="ZH"/>
      <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
      <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
      <Node type="universe" in="ZH" universeId="MinCap20MVol2M_NF10" out="UH"/>
      <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
      <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
      <Node type="csrank" in="UH" out="RH"/>
      <Node type="csrank" in="UC" out="RC"/>
      <Node type="csrank" in="UT" out="RT"/>
      <Node type="flip" in="RH" out="FH"/>
      <Node type="add" in="FH,RC" out="A1"/>
      <Node type="add" in="A1,RT" out="A"/>
      <Node type="rolling_decay" in="A" window="75|112|168" out="D"/>
      <Node type="universe" in="D" universeId="MinCap20MVol2M_NF10" out="Du"/>
      <Node type="csznormalize" in="Du" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 399 · bitmeta · af-bsc-cex-holding-1 select8 · set 8
- Title: robust_probe of idea 74 set 1
- Sentence: Short bsc coins whose exchange inventory in one segment is high versus the last two months, long coins whose inventory piles onto one exchange and one wallet
- Params: `{"ZH.window": "2430", "D.window": "168"}`
- Pool corr: 0.1856752788163869  ·  mine: 0.5475810785155738
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.34 | 0.07 | 12.75 | 29.73 | 6.5 | 11.75 | 28.0 | 28.0 |
| semiOS | 2.87 | 0.15 | 45.32 | 29.65 | 8.8 | 41.98 | 29.0 | 29.0 |
| Total | 2.29 | 0.12 | 34.18 | 29.67 | 8.8 | 31.64 | 28.0 | 28.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 1.15 | 0.06 | 11.92 | 29.72 | 6.5 | 10.99 |
| 2025 | 1.91 | 0.1 | 20.41 | 29.78 | 8.8 | 18.78 |
| 2026 | 4.78 | 0.25 | 70.2 | 29.52 | 2.5 | 65.15 |
| IS | 1.34 | 0.07 | 12.75 | 29.73 | 6.5 | 11.75 |
| semiOS | 2.87 | 0.15 | 45.32 | 29.65 | 8.8 | 41.98 |
| Total | 2.29 | 0.12 | 34.18 | 29.67 | 8.8 | 31.64 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- H: coins held on exchange wallets, C: share on a single exchange, T: share of the largest wallet -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="us" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
      <!-- inventory high against its own recent weeks: coins ready to be sold -->
      <Node type="rolling_zscore" in="H" window="1080|1620|2430" out="ZH"/>
      <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
      <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
      <Node type="universe" in="ZH" universeId="MinCap20MVol2M_NF10" out="UH"/>
      <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
      <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
      <Node type="csrank" in="UH" out="RH"/>
      <Node type="csrank" in="UC" out="RC"/>
      <Node type="csrank" in="UT" out="RT"/>
      <Node type="flip" in="RH" out="FH"/>
      <Node type="add" in="FH,RC" out="A1"/>
      <Node type="add" in="A1,RT" out="A"/>
      <Node type="rolling_decay" in="A" window="75|112|168" out="D"/>
      <Node type="universe" in="D" universeId="MinCap20MVol2M_NF10" out="Du"/>
      <Node type="csznormalize" in="Du" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 405 · bitmeta · af-bsc-cex-holding-1 select11 · set 2
- Title: bsc holding mix from 2024 with inventory z on EU venues: sweep z 1080|1620|2400 x decay 72|112|168
- Sentence: Short bsc coins whose inventory on European exchanges is high versus the last months, long coins whose exchange inventory piles onto one exchange and one wallet
- Params: `{"ZH.window": "1080", "D.window": "168"}`
- Pool corr: 0.2447309880079148  ·  mine: 0.8913305037606386
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 27.23 | 37.35 | 12.53 | 19.97 | 10.0 | 10.0 |
| semiOS | 2.29 | 0.12 | 46.79 | 33.3 | 12.16 | 38.42 | 13.0 | 13.0 |
| Total | 2.1 | 0.11 | 40.06 | 34.65 | 12.53 | 32.11 | 12.0 | 12.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 1.72 | 0.09 | 26.59 | 37.33 | 12.53 | 19.51 |
| 2025 | 2.67 | 0.14 | 52.69 | 33.95 | 12.16 | 42.52 |
| 2026 | 1.72 | 0.09 | 40.91 | 32.67 | 11.19 | 34.31 |
| IS | 1.72 | 0.09 | 27.23 | 37.35 | 12.53 | 19.97 |
| semiOS | 2.29 | 0.12 | 46.79 | 33.3 | 12.16 | 38.42 |
| Total | 2.1 | 0.11 | 40.06 | 34.65 | 12.53 | 32.11 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- H: coins held on exchange wallets, C: share on a single exchange, T: share of the largest wallet -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="eu" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
      <!-- inventory high against its own recent weeks: coins ready to be sold -->
      <Node type="rolling_zscore" in="H" window="1080|1620|2400" out="ZH"/>
      <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
      <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
      <Node type="universe" in="ZH" universeId="MinCap20MVol2M_NF10" out="UH"/>
      <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
      <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
      <Node type="csrank" in="UH" out="RH"/>
      <Node type="csrank" in="UC" out="RC"/>
      <Node type="csrank" in="UT" out="RT"/>
      <Node type="flip" in="RH" out="FH"/>
      <Node type="add" in="FH,RC" out="A1"/>
      <Node type="add" in="A1,RT" out="A"/>
      <Node type="rolling_decay" in="A" window="72|112|168" out="D"/>
      <Node type="universe" in="D" universeId="MinCap20MVol2M_NF10" out="Du"/>
      <Node type="csznormalize" in="Du" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 408 · bitmeta · af-bsc-cex-holding-1 select11 · set 5
- Title: bsc holding mix from 2024 with inventory z on EU venues: sweep z 1080|1620|2400 x decay 72|112|168
- Sentence: Short bsc coins whose inventory on European exchanges is high versus the last months, long coins whose exchange inventory piles onto one exchange and one wallet
- Params: `{"ZH.window": "1620", "D.window": "168"}`
- Pool corr: 0.23725583969442443  ·  mine: 0.9487067764647438
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 32.6 | 35.3 | 11.68 | 25.3 | 11.0 | 11.0 |
| semiOS | 2.67 | 0.14 | 47.55 | 32.62 | 12.99 | 39.8 | 14.0 | 14.0 |
| Total | 2.48 | 0.13 | 42.18 | 33.51 | 12.99 | 34.67 | 13.0 | 13.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 2.1 | 0.11 | 31.45 | 35.29 | 11.68 | 24.42 |
| 2025 | 3.44 | 0.18 | 63.78 | 32.97 | 10.19 | 53.0 |
| 2026 | 1.34 | 0.07 | 31.31 | 32.27 | 12.99 | 26.58 |
| IS | 2.29 | 0.12 | 32.6 | 35.3 | 11.68 | 25.3 |
| semiOS | 2.67 | 0.14 | 47.55 | 32.62 | 12.99 | 39.8 |
| Total | 2.48 | 0.13 | 42.18 | 33.51 | 12.99 | 34.67 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- H: coins held on exchange wallets, C: share on a single exchange, T: share of the largest wallet -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="eu" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
      <!-- inventory high against its own recent weeks: coins ready to be sold -->
      <Node type="rolling_zscore" in="H" window="1080|1620|2400" out="ZH"/>
      <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
      <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
      <Node type="universe" in="ZH" universeId="MinCap20MVol2M_NF10" out="UH"/>
      <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
      <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
      <Node type="csrank" in="UH" out="RH"/>
      <Node type="csrank" in="UC" out="RC"/>
      <Node type="csrank" in="UT" out="RT"/>
      <Node type="flip" in="RH" out="FH"/>
      <Node type="add" in="FH,RC" out="A1"/>
      <Node type="add" in="A1,RT" out="A"/>
      <Node type="rolling_decay" in="A" window="72|112|168" out="D"/>
      <Node type="universe" in="D" universeId="MinCap20MVol2M_NF10" out="Du"/>
      <Node type="csznormalize" in="Du" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```
