# Alpha candidates (2026-11-29 17:54)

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

## set_id 423 · bitmeta · af-bsc-flow-holding-3 select2 · set 0
- Title: bsc flow legs (137) + long-z holding mix (360, ZH 1620) from 2024, holding weight x1|x2, holding decay 112|168
- Sentence: From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, and short coins whose exchange inventory is high versus two months, long inventory piling onto one exchange
- Params: `{"M.window": "112", "A.in": "FS,M"}`
- Pool corr: 0.2806218966405026  ·  mine: 0.4305155955887693
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.53 | 0.08 | 21.08 | 188.65 | 5.84 | 3.06 | 25.0 | 26.0 |
| semiOS | 3.63 | 0.19 | 46.46 | 205.6 | 9.64 | 6.14 | 32.0 | 32.0 |
| Total | 2.87 | 0.15 | 37.86 | 199.92 | 9.64 | 5.09 | 29.0 | 30.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 1.53 | 0.08 | 20.72 | 188.55 | 5.84 | 3.01 |
| 2025 | 4.59 | 0.24 | 64.58 | 210.05 | 7.16 | 8.42 |
| 2026 | 1.72 | 0.09 | 28.29 | 201.17 | 9.64 | 3.85 |
| IS | 1.53 | 0.08 | 21.08 | 188.65 | 5.84 | 3.06 |
| semiOS | 3.63 | 0.19 | 46.46 | 205.6 | 9.64 | 6.14 |
| Total | 2.87 | 0.15 | 37.86 | 199.92 | 9.64 | 5.09 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: hot-wallet breadth over a day and 6 hours, crossvenue share -->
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
      <Node type="flip" in="s" out="FS"/>
      <!-- holding legs with the long inventory z of candidate 360 -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="all" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
      <Node type="rolling_zscore" in="H" window="1620" out="ZH"/>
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
      <Node type="rolling_decay" in="M0" window="112|168" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <!-- holding weight x1 or x2 against the flow score -->
      <Node type="add" in="FS,M|FS,M2" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 424 · bitmeta · af-bsc-flow-holding-3 select2 · set 1
- Title: bsc flow legs (137) + long-z holding mix (360, ZH 1620) from 2024, holding weight x1|x2, holding decay 112|168
- Sentence: From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, and short coins whose exchange inventory is high versus two months, long inventory piling onto one exchange
- Params: `{"M.window": "112", "A.in": "FS,M2"}`
- Pool corr: 0.2529478973002609  ·  mine: 0.5990573397168438
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.53 | 0.08 | 21.32 | 155.79 | 6.1 | 3.75 | 25.0 | 26.0 |
| semiOS | 3.82 | 0.2 | 48.44 | 169.62 | 9.42 | 7.79 | 32.0 | 32.0 |
| Total | 3.06 | 0.16 | 39.2 | 164.97 | 9.42 | 6.41 | 29.0 | 30.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 1.53 | 0.08 | 20.77 | 155.68 | 6.1 | 3.66 |
| 2025 | 4.78 | 0.25 | 66.67 | 171.75 | 7.96 | 10.64 |
| 2026 | 1.91 | 0.1 | 30.17 | 167.49 | 9.42 | 4.94 |
| IS | 1.53 | 0.08 | 21.32 | 155.79 | 6.1 | 3.75 |
| semiOS | 3.82 | 0.2 | 48.44 | 169.62 | 9.42 | 7.79 |
| Total | 3.06 | 0.16 | 39.2 | 164.97 | 9.42 | 6.41 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: hot-wallet breadth over a day and 6 hours, crossvenue share -->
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
      <Node type="flip" in="s" out="FS"/>
      <!-- holding legs with the long inventory z of candidate 360 -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="all" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
      <Node type="rolling_zscore" in="H" window="1620" out="ZH"/>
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
      <Node type="rolling_decay" in="M0" window="112|168" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <!-- holding weight x1 or x2 against the flow score -->
      <Node type="add" in="FS,M|FS,M2" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 426 · bitmeta · af-bsc-flow-holding-3 select2 · set 3
- Title: bsc flow legs (137) + long-z holding mix (360, ZH 1620) from 2024, holding weight x1|x2, holding decay 112|168
- Sentence: From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, and short coins whose exchange inventory is high versus two months, long inventory piling onto one exchange
- Params: `{"M.window": "168", "A.in": "FS,M2"}`
- Pool corr: 0.27463218213150015  ·  mine: 0.5257465421611824
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 0.76 | 0.04 | 9.47 | 158.54 | 6.11 | 1.64 | 25.0 | 26.0 |
| semiOS | 3.44 | 0.18 | 42.64 | 172.36 | 8.83 | 6.74 | 31.0 | 31.0 |
| Total | 2.48 | 0.13 | 31.44 | 167.72 | 8.83 | 5.01 | 29.0 | 29.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 0.76 | 0.04 | 9.06 | 158.43 | 6.11 | 1.57 |
| 2025 | 4.39 | 0.23 | 63.22 | 174.7 | 7.88 | 9.91 |
| 2026 | 1.34 | 0.07 | 22.05 | 170.03 | 8.83 | 3.55 |
| IS | 0.76 | 0.04 | 9.47 | 158.54 | 6.11 | 1.64 |
| semiOS | 3.44 | 0.18 | 42.64 | 172.36 | 8.83 | 6.74 |
| Total | 2.48 | 0.13 | 31.44 | 167.72 | 8.83 | 5.01 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: hot-wallet breadth over a day and 6 hours, crossvenue share -->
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
      <Node type="flip" in="s" out="FS"/>
      <!-- holding legs with the long inventory z of candidate 360 -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="all" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
      <Node type="rolling_zscore" in="H" window="1620" out="ZH"/>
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
      <Node type="rolling_decay" in="M0" window="112|168" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <!-- holding weight x1 or x2 against the flow score -->
      <Node type="add" in="FS,M|FS,M2" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 442 · bitmeta · af-bsc-flow-holding-3 select4 · set 7
- Title: sweep of idea 82 set 7
- Sentence: From 2024, short bsc coins that took net deposits onto exchanges over the last month or more, long coins whose exchange inventory piles onto one exchange and one wallet
- Params: `{"Ns.window": "1620", "D.window": "112"}`
- Pool corr: 0.22993828006442052  ·  mine: 0.8019761818848582
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 26.36 | 39.45 | 5.7 | 18.31 | 30.0 | 29.0 |
| semiOS | 2.1 | 0.11 | 29.18 | 39.55 | 7.93 | 20.1 | 39.0 | 40.0 |
| Total | 2.1 | 0.11 | 27.93 | 39.52 | 7.93 | 19.28 | 36.0 | 36.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 1.91 | 0.1 | 25.43 | 39.46 | 5.7 | 17.66 |
| 2025 | 1.91 | 0.1 | 23.79 | 37.97 | 7.93 | 17.17 |
| 2026 | 2.48 | 0.13 | 34.57 | 41.14 | 4.36 | 23.02 |
| IS | 2.1 | 0.11 | 26.36 | 39.45 | 5.7 | 18.31 |
| semiOS | 2.1 | 0.11 | 29.18 | 39.55 | 7.93 | 20.1 |
| Total | 2.1 | 0.11 | 27.93 | 39.52 | 7.93 | 19.28 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- net deposits as a share of gross flow over a month or more: slow inventory build-up -->
      <Node type="load_template_data" name="bsc.cex.flow" side="net" unit="shares" out="N"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" out="G"/>
      <Node type="rolling_sum" in="N" window="720|1080|1620" out="Ns"/>
      <Node type="rolling_sum" in="G" window="1080" out="Gs"/>
      <Node type="div" in="Ns,Gs" out="Nr"/>
      <Node type="universe" in="Nr" universeId="MinCap20MVol2M_NF10" out="UN"/>
      <Node type="csrank" in="UN" out="RN"/>
      <Node type="flip" in="RN" out="FN"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
      <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
      <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
      <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
      <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
      <Node type="csrank" in="UC" out="RC"/>
      <Node type="csrank" in="UT" out="RT"/>
      <Node type="add" in="FN,RC" out="A1"/>
      <Node type="add" in="A1,RT" out="A"/>
      <Node type="rolling_decay" in="A" window="75|112|168" out="D"/>
      <Node type="universe" in="D" universeId="MinCap20MVol2M_NF10" out="Du"/>
      <Node type="csznormalize" in="Du" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 448 · bitmeta · af-bsc-flow-holding-3 select6 · set 0
- Title: bsc flow legs (137) + month net-deposit share mix (idea 82 set 7) from 2024, weight x1|x2, decay 112|168
- Sentence: From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, and short coins that took net exchange deposits over the last six weeks
- Params: `{"M.window": "112", "A.in": "FS,M"}`
- Pool corr: 0.271423321218587  ·  mine: 0.989471635581103
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 0.57 | 0.03 | 10.02 | 191.88 | 14.43 | 1.43 | 25.0 | 26.0 |
| semiOS | 3.44 | 0.18 | 44.04 | 208.12 | 10.33 | 5.74 | 32.0 | 32.0 |
| Total | 2.48 | 0.13 | 32.53 | 202.67 | 14.43 | 4.28 | 29.0 | 30.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 0.57 | 0.03 | 9.57 | 191.78 | 14.43 | 1.37 |
| 2025 | 4.59 | 0.24 | 63.81 | 213.32 | 6.74 | 8.2 |
| 2026 | 1.53 | 0.08 | 24.21 | 202.92 | 10.33 | 3.27 |
| IS | 0.57 | 0.03 | 10.02 | 191.88 | 14.43 | 1.43 |
| semiOS | 3.44 | 0.18 | 44.04 | 208.12 | 10.33 | 5.74 |
| Total | 2.48 | 0.13 | 32.53 | 202.67 | 14.43 | 4.28 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: hot-wallet breadth over a day and 6 hours, crossvenue share -->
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
      <Node type="flip" in="s" out="FS"/>
      <!-- month net-deposit share (flipped) + concentration + top share, as idea 82 set 7 -->
        <Node type="load_template_data" name="bsc.cex.flow" side="net" unit="shares" out="N"/>
        <Node type="rolling_sum" in="N" window="1080" out="Ns"/>
        <Node type="rolling_sum" in="G" window="1080" out="Gs"/>
        <Node type="div" in="Ns,Gs" out="Nr"/>
        <Node type="universe" in="Nr" universeId="MinCap20MVol2M_NF10" out="UN"/>
        <Node type="csrank" in="UN" out="RN"/>
        <Node type="flip" in="RN" out="FN"/>
        <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
        <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
        <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
        <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
        <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
        <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
        <Node type="csrank" in="UC" out="RC"/>
        <Node type="csrank" in="UT" out="RT"/>
        <Node type="add" in="FN,RC" out="M1"/>
        <Node type="add" in="M1,RT" out="M0"/>
        <Node type="rolling_decay" in="M0" window="112|168" out="M"/>
        <Node type="add" in="M,M" out="M2"/>
        <Node type="add" in="FS,M|FS,M2" out="A"/>
        <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
        <Node type="csznormalize" in="Au" out="alpha"/>
      </Nodes>
    </Mnp>
  </Combo>
```

## set_id 449 · bitmeta · af-bsc-flow-holding-3 select6 · set 1
- Title: bsc flow legs (137) + month net-deposit share mix (idea 82 set 7) from 2024, weight x1|x2, decay 112|168
- Sentence: From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, and short coins that took net exchange deposits over the last six weeks
- Params: `{"M.window": "112", "A.in": "FS,M2"}`
- Pool corr: 0.24717175610824133  ·  mine: 0.9406913659564287
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 0.76 | 0.04 | 12.58 | 159.43 | 13.4 | 2.16 | 25.0 | 25.0 |
| semiOS | 3.63 | 0.19 | 44.96 | 173.81 | 10.78 | 7.02 | 32.0 | 32.0 |
| Total | 2.48 | 0.13 | 33.92 | 168.99 | 13.4 | 5.36 | 29.0 | 29.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 0.76 | 0.04 | 11.88 | 159.33 | 13.4 | 2.04 |
| 2025 | 4.59 | 0.24 | 66.11 | 177.2 | 7.45 | 10.22 |
| 2026 | 1.53 | 0.08 | 23.77 | 170.43 | 10.78 | 3.82 |
| IS | 0.76 | 0.04 | 12.58 | 159.43 | 13.4 | 2.16 |
| semiOS | 3.63 | 0.19 | 44.96 | 173.81 | 10.78 | 7.02 |
| Total | 2.48 | 0.13 | 33.92 | 168.99 | 13.4 | 5.36 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: hot-wallet breadth over a day and 6 hours, crossvenue share -->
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
      <Node type="flip" in="s" out="FS"/>
      <!-- month net-deposit share (flipped) + concentration + top share, as idea 82 set 7 -->
        <Node type="load_template_data" name="bsc.cex.flow" side="net" unit="shares" out="N"/>
        <Node type="rolling_sum" in="N" window="1080" out="Ns"/>
        <Node type="rolling_sum" in="G" window="1080" out="Gs"/>
        <Node type="div" in="Ns,Gs" out="Nr"/>
        <Node type="universe" in="Nr" universeId="MinCap20MVol2M_NF10" out="UN"/>
        <Node type="csrank" in="UN" out="RN"/>
        <Node type="flip" in="RN" out="FN"/>
        <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
        <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
        <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
        <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
        <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
        <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
        <Node type="csrank" in="UC" out="RC"/>
        <Node type="csrank" in="UT" out="RT"/>
        <Node type="add" in="FN,RC" out="M1"/>
        <Node type="add" in="M1,RT" out="M0"/>
        <Node type="rolling_decay" in="M0" window="112|168" out="M"/>
        <Node type="add" in="M,M" out="M2"/>
        <Node type="add" in="FS,M|FS,M2" out="A"/>
        <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
        <Node type="csznormalize" in="Au" out="alpha"/>
      </Nodes>
    </Mnp>
  </Combo>
```

## set_id 456 · bitmeta · af-bsc-flow-holding-3 select7 · set 4
- Title: robust_probe of idea 84 set 2: bsc flow + long-z holding on eu venues (eu-x1), ZH 1080|1620|2400 x M decay 75|112|168
- Sentence: From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, and short coins whose US or EU exchange inventory is high versus two months
- Params: `{"ZH.window": "1620", "M.window": "112"}`
- Pool corr: 0.2362285790527736  ·  mine: 0.5928574209126194
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.53 | 0.08 | 27.55 | 193.64 | 11.2 | 3.9 | 11.0 | 12.0 |
| semiOS | 2.67 | 0.14 | 56.54 | 204.86 | 17.19 | 7.56 | 13.0 | 15.0 |
| Total | 2.29 | 0.12 | 46.86 | 201.12 | 17.19 | 6.34 | 12.0 | 14.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 1.53 | 0.08 | 27.51 | 193.62 | 11.2 | 3.89 |
| 2025 | 3.25 | 0.17 | 58.21 | 203.55 | 9.67 | 7.83 |
| 2026 | 1.91 | 0.1 | 54.85 | 206.2 | 17.19 | 7.29 |
| IS | 1.53 | 0.08 | 27.55 | 193.64 | 11.2 | 3.9 |
| semiOS | 2.67 | 0.14 | 56.54 | 204.86 | 17.19 | 7.56 |
| Total | 2.29 | 0.12 | 46.86 | 201.12 | 17.19 | 6.34 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: hot-wallet breadth over a day and 6 hours, crossvenue share -->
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
      <Node type="flip" in="s" out="FS"/>
      <!-- holding legs with the long inventory z of candidate 360 -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="eu" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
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
      <Node type="add" in="FH,RC" out="M1"/>
      <Node type="add" in="M1,RT" out="M0"/>
      <Node type="rolling_decay" in="M0" window="75|112|168" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <!-- holding weight x1 or x2 against the flow score -->
      <Node type="add" in="FS,M" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 457 · bitmeta · af-bsc-flow-holding-3 select7 · set 5
- Title: robust_probe of idea 84 set 2: bsc flow + long-z holding on eu venues (eu-x1), ZH 1080|1620|2400 x M decay 75|112|168
- Sentence: From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, and short coins whose US or EU exchange inventory is high versus two months
- Params: `{"ZH.window": "1620", "M.window": "168"}`
- Pool corr: 0.262358987812747  ·  mine: 0.5436736597962012
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.15 | 0.06 | 20.82 | 196.56 | 11.96 | 2.9 | 11.0 | 12.0 |
| semiOS | 2.67 | 0.14 | 59.22 | 208.55 | 20.63 | 7.78 | 13.0 | 14.0 |
| Total | 2.29 | 0.12 | 46.41 | 204.56 | 20.63 | 6.16 | 12.0 | 13.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 1.15 | 0.06 | 20.86 | 196.55 | 11.96 | 2.91 |
| 2025 | 3.44 | 0.18 | 61.73 | 207.09 | 10.93 | 8.17 |
| 2026 | 1.91 | 0.1 | 56.65 | 210.03 | 20.63 | 7.39 |
| IS | 1.15 | 0.06 | 20.82 | 196.56 | 11.96 | 2.9 |
| semiOS | 2.67 | 0.14 | 59.22 | 208.55 | 20.63 | 7.78 |
| Total | 2.29 | 0.12 | 46.41 | 204.56 | 20.63 | 6.16 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: hot-wallet breadth over a day and 6 hours, crossvenue share -->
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
      <Node type="flip" in="s" out="FS"/>
      <!-- holding legs with the long inventory z of candidate 360 -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="eu" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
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
      <Node type="add" in="FH,RC" out="M1"/>
      <Node type="add" in="M1,RT" out="M0"/>
      <Node type="rolling_decay" in="M0" window="75|112|168" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <!-- holding weight x1 or x2 against the flow score -->
      <Node type="add" in="FS,M" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 458 · bitmeta · af-bsc-flow-holding-3 select7 · set 6
- Title: robust_probe of idea 84 set 2: bsc flow + long-z holding on eu venues (eu-x1), ZH 1080|1620|2400 x M decay 75|112|168
- Sentence: From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, and short coins whose US or EU exchange inventory is high versus two months
- Params: `{"ZH.window": "2400", "M.window": "75"}`
- Pool corr: 0.2591239732199644  ·  mine: 0.598149244930149
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 26.52 | 192.97 | 8.38 | 3.77 | 13.0 | 14.0 |
| semiOS | 2.29 | 0.12 | 41.86 | 199.56 | 18.64 | 5.76 | 15.0 | 16.0 |
| Total | 2.1 | 0.11 | 36.57 | 197.33 | 18.64 | 5.07 | 14.0 | 15.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 1.72 | 0.09 | 26.04 | 192.85 | 8.38 | 3.7 |
| 2025 | 2.87 | 0.15 | 46.47 | 197.27 | 9.37 | 6.45 |
| 2026 | 1.34 | 0.07 | 37.2 | 201.87 | 18.64 | 5.05 |
| IS | 1.72 | 0.09 | 26.52 | 192.97 | 8.38 | 3.77 |
| semiOS | 2.29 | 0.12 | 41.86 | 199.56 | 18.64 | 5.76 |
| Total | 2.1 | 0.11 | 36.57 | 197.33 | 18.64 | 5.07 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: hot-wallet breadth over a day and 6 hours, crossvenue share -->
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
      <Node type="flip" in="s" out="FS"/>
      <!-- holding legs with the long inventory z of candidate 360 -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="eu" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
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
      <Node type="add" in="FH,RC" out="M1"/>
      <Node type="add" in="M1,RT" out="M0"/>
      <Node type="rolling_decay" in="M0" window="75|112|168" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <!-- holding weight x1 or x2 against the flow score -->
      <Node type="add" in="FS,M" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 459 · bitmeta · af-bsc-flow-holding-3 select7 · set 7
- Title: robust_probe of idea 84 set 2: bsc flow + long-z holding on eu venues (eu-x1), ZH 1080|1620|2400 x M decay 75|112|168
- Sentence: From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, and short coins whose US or EU exchange inventory is high versus two months
- Params: `{"ZH.window": "2400", "M.window": "112"}`
- Pool corr: 0.2761860211742647  ·  mine: 0.6263700757293367
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.53 | 0.08 | 23.33 | 193.15 | 9.61 | 3.31 | 12.0 | 14.0 |
| semiOS | 2.67 | 0.14 | 47.02 | 200.89 | 15.15 | 6.42 | 15.0 | 16.0 |
| Total | 2.29 | 0.12 | 38.98 | 198.28 | 15.15 | 5.37 | 14.0 | 15.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 1.53 | 0.08 | 22.95 | 193.05 | 9.61 | 3.26 |
| 2025 | 3.25 | 0.17 | 54.38 | 198.61 | 9.13 | 7.5 |
| 2026 | 1.72 | 0.09 | 39.61 | 203.18 | 15.15 | 5.34 |
| IS | 1.53 | 0.08 | 23.33 | 193.15 | 9.61 | 3.31 |
| semiOS | 2.67 | 0.14 | 47.02 | 200.89 | 15.15 | 6.42 |
| Total | 2.29 | 0.12 | 38.98 | 198.28 | 15.15 | 5.37 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: hot-wallet breadth over a day and 6 hours, crossvenue share -->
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
      <Node type="flip" in="s" out="FS"/>
      <!-- holding legs with the long inventory z of candidate 360 -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="eu" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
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
      <Node type="add" in="FH,RC" out="M1"/>
      <Node type="add" in="M1,RT" out="M0"/>
      <Node type="rolling_decay" in="M0" window="75|112|168" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <!-- holding weight x1 or x2 against the flow score -->
      <Node type="add" in="FS,M" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 460 · bitmeta · af-bsc-flow-holding-3 select7 · set 8
- Title: robust_probe of idea 84 set 2: bsc flow + long-z holding on eu venues (eu-x1), ZH 1080|1620|2400 x M decay 75|112|168
- Sentence: From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, and short coins whose US or EU exchange inventory is high versus two months
- Params: `{"ZH.window": "2400", "M.window": "168"}`
- Pool corr: 0.29022555504734604  ·  mine: 0.5773915490417945
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.34 | 0.07 | 20.31 | 194.93 | 10.17 | 2.85 | 12.0 | 13.0 |
| semiOS | 2.67 | 0.14 | 48.24 | 204.05 | 17.95 | 6.49 | 15.0 | 16.0 |
| Total | 2.29 | 0.12 | 38.8 | 200.99 | 17.95 | 5.26 | 14.0 | 15.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 1.34 | 0.07 | 20.0 | 194.85 | 10.17 | 2.81 |
| 2025 | 3.44 | 0.18 | 56.82 | 201.3 | 9.93 | 7.73 |
| 2026 | 1.53 | 0.08 | 39.59 | 206.82 | 17.95 | 5.24 |
| IS | 1.34 | 0.07 | 20.31 | 194.93 | 10.17 | 2.85 |
| semiOS | 2.67 | 0.14 | 48.24 | 204.05 | 17.95 | 6.49 |
| Total | 2.29 | 0.12 | 38.8 | 200.99 | 17.95 | 5.26 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: hot-wallet breadth over a day and 6 hours, crossvenue share -->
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
      <Node type="flip" in="s" out="FS"/>
      <!-- holding legs with the long inventory z of candidate 360 -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="eu" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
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
      <Node type="add" in="FH,RC" out="M1"/>
      <Node type="add" in="M1,RT" out="M0"/>
      <Node type="rolling_decay" in="M0" window="75|112|168" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <!-- holding weight x1 or x2 against the flow score -->
      <Node type="add" in="FS,M" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 461 · bitmeta · af-bsc-flow-holding-3 select8 · set 0
- Title: robust_probe of idea 84 set 1: bsc flow + long-z holding on us venues (us-x2), ZH 1080|1620|2400 x M decay 75|112|168
- Sentence: From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, and short coins whose US or EU exchange inventory is high versus two months
- Params: `{"ZH.window": "1080", "M.window": "75"}`
- Pool corr: 0.21036742460036328  ·  mine: 0.8436535383602933
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 0.96 | 0.05 | 15.47 | 162.39 | 8.26 | 2.61 | 23.0 | 23.0 |
| semiOS | 3.25 | 0.17 | 52.26 | 162.94 | 7.73 | 8.85 | 23.0 | 23.0 |
| Total | 2.48 | 0.13 | 39.86 | 162.74 | 8.26 | 6.75 | 23.0 | 23.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 0.96 | 0.05 | 15.12 | 162.32 | 8.26 | 2.55 |
| 2025 | 3.25 | 0.17 | 43.81 | 168.99 | 7.73 | 7.1 |
| 2026 | 3.63 | 0.19 | 60.65 | 156.91 | 6.14 | 10.59 |
| IS | 0.96 | 0.05 | 15.47 | 162.39 | 8.26 | 2.61 |
| semiOS | 3.25 | 0.17 | 52.26 | 162.94 | 7.73 | 8.85 |
| Total | 2.48 | 0.13 | 39.86 | 162.74 | 8.26 | 6.75 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: hot-wallet breadth over a day and 6 hours, crossvenue share -->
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
      <Node type="flip" in="s" out="FS"/>
      <!-- holding legs with the long inventory z of candidate 360 -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="us" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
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
      <Node type="add" in="FH,RC" out="M1"/>
      <Node type="add" in="M1,RT" out="M0"/>
      <Node type="rolling_decay" in="M0" window="75|112|168" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <!-- holding weight x1 or x2 against the flow score -->
      <Node type="add" in="FS,M2" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 462 · bitmeta · af-bsc-flow-holding-3 select8 · set 1
- Title: robust_probe of idea 84 set 1: bsc flow + long-z holding on us venues (us-x2), ZH 1080|1620|2400 x M decay 75|112|168
- Sentence: From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, and short coins whose US or EU exchange inventory is high versus two months
- Params: `{"ZH.window": "1080", "M.window": "112"}`
- Pool corr: 0.20857889959280537  ·  mine: 0.8988551900693047
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 0.76 | 0.04 | 11.89 | 163.32 | 8.86 | 1.99 | 23.0 | 22.0 |
| semiOS | 3.25 | 0.17 | 47.84 | 163.88 | 8.07 | 8.02 | 23.0 | 23.0 |
| Total | 2.29 | 0.12 | 35.76 | 163.67 | 8.86 | 6.0 | 23.0 | 23.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 0.76 | 0.04 | 11.64 | 163.23 | 8.86 | 1.95 |
| 2025 | 3.44 | 0.18 | 46.63 | 171.04 | 8.07 | 7.47 |
| 2026 | 2.87 | 0.15 | 49.0 | 156.73 | 6.3 | 8.57 |
| IS | 0.76 | 0.04 | 11.89 | 163.32 | 8.86 | 1.99 |
| semiOS | 3.25 | 0.17 | 47.84 | 163.88 | 8.07 | 8.02 |
| Total | 2.29 | 0.12 | 35.76 | 163.67 | 8.86 | 6.0 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: hot-wallet breadth over a day and 6 hours, crossvenue share -->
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
      <Node type="flip" in="s" out="FS"/>
      <!-- holding legs with the long inventory z of candidate 360 -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="us" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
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
      <Node type="add" in="FH,RC" out="M1"/>
      <Node type="add" in="M1,RT" out="M0"/>
      <Node type="rolling_decay" in="M0" window="75|112|168" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <!-- holding weight x1 or x2 against the flow score -->
      <Node type="add" in="FS,M2" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 463 · bitmeta · af-bsc-flow-holding-3 select8 · set 2
- Title: robust_probe of idea 84 set 1: bsc flow + long-z holding on us venues (us-x2), ZH 1080|1620|2400 x M decay 75|112|168
- Sentence: From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, and short coins whose US or EU exchange inventory is high versus two months
- Params: `{"ZH.window": "1080", "M.window": "168"}`
- Pool corr: 0.21606145468161203  ·  mine: 0.8680825024722311
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 0.38 | 0.02 | 5.8 | 166.78 | 9.62 | 0.95 | 22.0 | 22.0 |
| semiOS | 2.87 | 0.15 | 44.56 | 166.77 | 12.1 | 7.35 | 22.0 | 22.0 |
| Total | 2.1 | 0.11 | 31.62 | 166.75 | 12.1 | 5.22 | 22.0 | 22.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 0.38 | 0.02 | 5.78 | 166.68 | 9.62 | 0.95 |
| 2025 | 3.06 | 0.16 | 42.47 | 174.77 | 9.04 | 6.66 |
| 2026 | 2.67 | 0.14 | 46.6 | 158.79 | 6.01 | 8.04 |
| IS | 0.38 | 0.02 | 5.8 | 166.78 | 9.62 | 0.95 |
| semiOS | 2.87 | 0.15 | 44.56 | 166.77 | 12.1 | 7.35 |
| Total | 2.1 | 0.11 | 31.62 | 166.75 | 12.1 | 5.22 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: hot-wallet breadth over a day and 6 hours, crossvenue share -->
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
      <Node type="flip" in="s" out="FS"/>
      <!-- holding legs with the long inventory z of candidate 360 -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="us" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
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
      <Node type="add" in="FH,RC" out="M1"/>
      <Node type="add" in="M1,RT" out="M0"/>
      <Node type="rolling_decay" in="M0" window="75|112|168" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <!-- holding weight x1 or x2 against the flow score -->
      <Node type="add" in="FS,M2" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 464 · bitmeta · af-bsc-flow-holding-3 select8 · set 3
- Title: robust_probe of idea 84 set 1: bsc flow + long-z holding on us venues (us-x2), ZH 1080|1620|2400 x M decay 75|112|168
- Sentence: From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, and short coins whose US or EU exchange inventory is high versus two months
- Params: `{"ZH.window": "1620", "M.window": "75"}`
- Pool corr: 0.21066348668948642  ·  mine: 0.885825536294148
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 20.18 | 161.24 | 8.7 | 3.43 | 24.0 | 24.0 |
| semiOS | 4.01 | 0.21 | 59.12 | 163.87 | 5.86 | 9.93 | 25.0 | 24.0 |
| Total | 3.25 | 0.17 | 46.04 | 162.97 | 8.7 | 7.75 | 24.0 | 24.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 1.72 | 0.09 | 19.94 | 161.16 | 8.7 | 3.39 |
| 2025 | 4.2 | 0.22 | 53.42 | 170.33 | 5.6 | 8.59 |
| 2026 | 4.01 | 0.21 | 64.77 | 157.42 | 5.86 | 11.27 |
| IS | 1.72 | 0.09 | 20.18 | 161.24 | 8.7 | 3.43 |
| semiOS | 4.01 | 0.21 | 59.12 | 163.87 | 5.86 | 9.93 |
| Total | 3.25 | 0.17 | 46.04 | 162.97 | 8.7 | 7.75 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: hot-wallet breadth over a day and 6 hours, crossvenue share -->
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
      <Node type="flip" in="s" out="FS"/>
      <!-- holding legs with the long inventory z of candidate 360 -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="us" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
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
      <Node type="add" in="FH,RC" out="M1"/>
      <Node type="add" in="M1,RT" out="M0"/>
      <Node type="rolling_decay" in="M0" window="75|112|168" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <!-- holding weight x1 or x2 against the flow score -->
      <Node type="add" in="FS,M2" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 465 · bitmeta · af-bsc-flow-holding-3 select8 · set 4
- Title: robust_probe of idea 84 set 1: bsc flow + long-z holding on us venues (us-x2), ZH 1080|1620|2400 x M decay 75|112|168
- Sentence: From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, and short coins whose US or EU exchange inventory is high versus two months
- Params: `{"ZH.window": "1620", "M.window": "112"}`
- Pool corr: 0.21828388212281413  ·  mine: 0.9307551327130658
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.34 | 0.07 | 15.8 | 162.03 | 8.82 | 2.67 | 24.0 | 24.0 |
| semiOS | 3.82 | 0.2 | 55.16 | 165.06 | 8.3 | 9.18 | 24.0 | 24.0 |
| Total | 3.06 | 0.16 | 41.97 | 164.03 | 8.82 | 7.0 | 24.0 | 24.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 1.34 | 0.07 | 15.65 | 161.95 | 8.82 | 2.65 |
| 2025 | 4.2 | 0.22 | 54.47 | 172.54 | 6.48 | 8.65 |
| 2026 | 3.44 | 0.18 | 55.8 | 157.59 | 6.33 | 9.7 |
| IS | 1.34 | 0.07 | 15.8 | 162.03 | 8.82 | 2.67 |
| semiOS | 3.82 | 0.2 | 55.16 | 165.06 | 8.3 | 9.18 |
| Total | 3.06 | 0.16 | 41.97 | 164.03 | 8.82 | 7.0 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: hot-wallet breadth over a day and 6 hours, crossvenue share -->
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
      <Node type="flip" in="s" out="FS"/>
      <!-- holding legs with the long inventory z of candidate 360 -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="us" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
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
      <Node type="add" in="FH,RC" out="M1"/>
      <Node type="add" in="M1,RT" out="M0"/>
      <Node type="rolling_decay" in="M0" window="75|112|168" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <!-- holding weight x1 or x2 against the flow score -->
      <Node type="add" in="FS,M2" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 466 · bitmeta · af-bsc-flow-holding-3 select8 · set 5
- Title: robust_probe of idea 84 set 1: bsc flow + long-z holding on us venues (us-x2), ZH 1080|1620|2400 x M decay 75|112|168
- Sentence: From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, and short coins whose US or EU exchange inventory is high versus two months
- Params: `{"ZH.window": "1620", "M.window": "168"}`
- Pool corr: 0.22200742529012285  ·  mine: 0.9019643844418292
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.15 | 0.06 | 12.99 | 164.69 | 8.33 | 2.16 | 24.0 | 24.0 |
| semiOS | 3.44 | 0.18 | 50.32 | 168.0 | 11.95 | 8.24 | 23.0 | 23.0 |
| Total | 2.67 | 0.14 | 37.88 | 166.87 | 11.95 | 6.22 | 23.0 | 23.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 1.15 | 0.06 | 13.05 | 164.6 | 8.33 | 2.17 |
| 2025 | 3.63 | 0.19 | 47.8 | 176.07 | 7.57 | 7.44 |
| 2026 | 3.25 | 0.17 | 52.79 | 159.95 | 6.24 | 9.04 |
| IS | 1.15 | 0.06 | 12.99 | 164.69 | 8.33 | 2.16 |
| semiOS | 3.44 | 0.18 | 50.32 | 168.0 | 11.95 | 8.24 |
| Total | 2.67 | 0.14 | 37.88 | 166.87 | 11.95 | 6.22 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: hot-wallet breadth over a day and 6 hours, crossvenue share -->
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
      <Node type="flip" in="s" out="FS"/>
      <!-- holding legs with the long inventory z of candidate 360 -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="us" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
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
      <Node type="add" in="FH,RC" out="M1"/>
      <Node type="add" in="M1,RT" out="M0"/>
      <Node type="rolling_decay" in="M0" window="75|112|168" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <!-- holding weight x1 or x2 against the flow score -->
      <Node type="add" in="FS,M2" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 467 · bitmeta · af-bsc-flow-holding-3 select8 · set 6
- Title: robust_probe of idea 84 set 1: bsc flow + long-z holding on us venues (us-x2), ZH 1080|1620|2400 x M decay 75|112|168
- Sentence: From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, and short coins whose US or EU exchange inventory is high versus two months
- Params: `{"ZH.window": "2400", "M.window": "75"}`
- Pool corr: 0.19882563714952747  ·  mine: 0.8385274478684869
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.15 | 0.06 | 13.53 | 159.76 | 5.61 | 2.32 | 25.0 | 25.0 |
| semiOS | 4.01 | 0.21 | 57.5 | 164.84 | 6.58 | 9.61 | 26.0 | 26.0 |
| Total | 3.06 | 0.16 | 42.7 | 163.12 | 6.58 | 7.16 | 25.0 | 25.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 1.15 | 0.06 | 13.17 | 159.67 | 5.61 | 2.26 |
| 2025 | 4.01 | 0.21 | 51.9 | 171.39 | 6.12 | 8.3 |
| 2026 | 3.82 | 0.2 | 63.03 | 158.31 | 6.58 | 10.91 |
| IS | 1.15 | 0.06 | 13.53 | 159.76 | 5.61 | 2.32 |
| semiOS | 4.01 | 0.21 | 57.5 | 164.84 | 6.58 | 9.61 |
| Total | 3.06 | 0.16 | 42.7 | 163.12 | 6.58 | 7.16 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: hot-wallet breadth over a day and 6 hours, crossvenue share -->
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
      <Node type="flip" in="s" out="FS"/>
      <!-- holding legs with the long inventory z of candidate 360 -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="us" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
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
      <Node type="add" in="FH,RC" out="M1"/>
      <Node type="add" in="M1,RT" out="M0"/>
      <Node type="rolling_decay" in="M0" window="75|112|168" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <!-- holding weight x1 or x2 against the flow score -->
      <Node type="add" in="FS,M2" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 468 · bitmeta · af-bsc-flow-holding-3 select8 · set 7
- Title: robust_probe of idea 84 set 1: bsc flow + long-z holding on us venues (us-x2), ZH 1080|1620|2400 x M decay 75|112|168
- Sentence: From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, and short coins whose US or EU exchange inventory is high versus two months
- Params: `{"ZH.window": "2400", "M.window": "112"}`
- Pool corr: 0.20882019667643503  ·  mine: 0.8817682675561518
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.15 | 0.06 | 13.26 | 160.27 | 5.74 | 2.27 | 25.0 | 25.0 |
| semiOS | 3.82 | 0.2 | 53.47 | 165.84 | 7.16 | 8.86 | 26.0 | 26.0 |
| Total | 3.06 | 0.16 | 39.95 | 163.96 | 7.16 | 6.64 | 25.0 | 25.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 1.15 | 0.06 | 12.95 | 160.17 | 5.74 | 2.22 |
| 2025 | 4.2 | 0.22 | 52.85 | 173.27 | 7.06 | 8.36 |
| 2026 | 3.25 | 0.17 | 54.05 | 158.43 | 6.92 | 9.35 |
| IS | 1.15 | 0.06 | 13.26 | 160.27 | 5.74 | 2.27 |
| semiOS | 3.82 | 0.2 | 53.47 | 165.84 | 7.16 | 8.86 |
| Total | 3.06 | 0.16 | 39.95 | 163.96 | 7.16 | 6.64 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: hot-wallet breadth over a day and 6 hours, crossvenue share -->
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
      <Node type="flip" in="s" out="FS"/>
      <!-- holding legs with the long inventory z of candidate 360 -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="us" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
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
      <Node type="add" in="FH,RC" out="M1"/>
      <Node type="add" in="M1,RT" out="M0"/>
      <Node type="rolling_decay" in="M0" window="75|112|168" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <!-- holding weight x1 or x2 against the flow score -->
      <Node type="add" in="FS,M2" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 469 · bitmeta · af-bsc-flow-holding-3 select8 · set 8
- Title: robust_probe of idea 84 set 1: bsc flow + long-z holding on us venues (us-x2), ZH 1080|1620|2400 x M decay 75|112|168
- Sentence: From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, and short coins whose US or EU exchange inventory is high versus two months
- Params: `{"ZH.window": "2400", "M.window": "168"}`
- Pool corr: 0.20847646935841985  ·  mine: 0.8637313186870136
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 0.96 | 0.05 | 9.95 | 163.13 | 5.61 | 1.67 | 25.0 | 25.0 |
| semiOS | 3.63 | 0.19 | 50.16 | 168.45 | 8.82 | 8.18 | 25.0 | 25.0 |
| Total | 2.87 | 0.15 | 36.71 | 166.64 | 8.82 | 6.0 | 25.0 | 25.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 0.96 | 0.05 | 9.84 | 163.02 | 5.61 | 1.65 |
| 2025 | 3.82 | 0.2 | 49.36 | 176.51 | 7.87 | 7.66 |
| 2026 | 3.06 | 0.16 | 50.94 | 160.4 | 7.11 | 8.7 |
| IS | 0.96 | 0.05 | 9.95 | 163.13 | 5.61 | 1.67 |
| semiOS | 3.63 | 0.19 | 50.16 | 168.45 | 8.82 | 8.18 |
| Total | 2.87 | 0.15 | 36.71 | 166.64 | 8.82 | 6.0 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: hot-wallet breadth over a day and 6 hours, crossvenue share -->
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
      <Node type="flip" in="s" out="FS"/>
      <!-- holding legs with the long inventory z of candidate 360 -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="us" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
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
      <Node type="add" in="FH,RC" out="M1"/>
      <Node type="add" in="M1,RT" out="M0"/>
      <Node type="rolling_decay" in="M0" window="75|112|168" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <!-- holding weight x1 or x2 against the flow score -->
      <Node type="add" in="FS,M2" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 482 · bitmeta · af-bsc-flow-holding-3 select11 · set 0
- Title: robust_probe of idea 88 set 2: bsc size+breadth flow legs + long-z holding on us venues, ZH 1080|1620|2400 x M 75|112|168
- Sentence: From 2024, short bsc coins whose daily exchange flow is net deposits with broad depositing wallets, and coins whose exchange inventory is high versus two months
- Params: `{"ZH.window": "1080", "M.window": "75"}`
- Pool corr: 0.2764301640165197  ·  mine: 0.7028193343705977
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.34 | 0.07 | 20.13 | 69.45 | 6.85 | 7.94 | 26.0 | 25.0 |
| semiOS | 2.67 | 0.14 | 46.85 | 63.75 | 5.7 | 20.38 | 26.0 | 26.0 |
| Total | 2.29 | 0.12 | 37.6 | 65.64 | 6.85 | 16.11 | 26.0 | 25.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 1.34 | 0.07 | 19.17 | 69.41 | 6.85 | 7.57 |
| 2025 | 2.29 | 0.12 | 28.49 | 65.67 | 5.7 | 11.89 |
| 2026 | 3.44 | 0.18 | 65.15 | 61.84 | 5.3 | 28.86 |
| IS | 1.34 | 0.07 | 20.13 | 69.45 | 6.85 | 7.94 |
| semiOS | 2.67 | 0.14 | 46.85 | 63.75 | 5.7 | 20.38 |
| Total | 2.29 | 0.12 | 37.6 | 65.64 | 6.85 | 16.11 |

```xml
<Combo>
<Mnp moduleId="mnpStar" booksize="20e6">
  <Nodes>
    <!-- flow legs: share of a day's flow going into exchanges, and wallet breadth, both decayed 168h -->
    <Node type="load_template_data" name="bsc.cex.flow" side="net" scope="exchange" unit="shares" out="N"/>
    <Node type="load_template_data" name="bsc.cex.flow" side="gross" scope="exchange" unit="shares" out="G"/>
    <Node type="load_template_data" name="bsc.cex.wallets" side="in" exchange="all" class="all" out="Wi"/>
    <Node type="load_template_data" name="bsc.cex.wallets" side="out" exchange="all" class="all" out="Wo"/>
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
    <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="us" class="all" out="H"/>
    <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
    <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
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
    <Node type="add" in="FH,RC" out="M1"/>
    <Node type="add" in="M1,RT" out="M0"/>
    <Node type="rolling_decay" in="M0" window="75|112|168" out="M"/>
    <Node type="add" in="M,M" out="M2"/>
    <Node type="add" in="FS,M" out="A"/>
    <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
    <Node type="csznormalize" in="Au" out="alpha"/>
  </Nodes>
</Mnp>
</Combo>
```

## set_id 483 · bitmeta · af-bsc-flow-holding-3 select11 · set 1
- Title: robust_probe of idea 88 set 2: bsc size+breadth flow legs + long-z holding on us venues, ZH 1080|1620|2400 x M 75|112|168
- Sentence: From 2024, short bsc coins whose daily exchange flow is net deposits with broad depositing wallets, and coins whose exchange inventory is high versus two months
- Params: `{"ZH.window": "1080", "M.window": "112"}`
- Pool corr: 0.2735616911360377  ·  mine: 0.6699599147485953
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.53 | 0.08 | 19.51 | 66.49 | 8.21 | 8.04 | 25.0 | 24.0 |
| semiOS | 2.67 | 0.14 | 42.06 | 60.54 | 6.07 | 19.26 | 25.0 | 26.0 |
| Total | 2.1 | 0.11 | 34.22 | 62.51 | 8.21 | 15.38 | 25.0 | 25.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 1.34 | 0.07 | 18.6 | 66.44 | 8.21 | 7.67 |
| 2025 | 2.48 | 0.13 | 30.92 | 62.85 | 4.83 | 13.48 |
| 2026 | 3.06 | 0.16 | 53.14 | 58.24 | 6.07 | 25.0 |
| IS | 1.53 | 0.08 | 19.51 | 66.49 | 8.21 | 8.04 |
| semiOS | 2.67 | 0.14 | 42.06 | 60.54 | 6.07 | 19.26 |
| Total | 2.1 | 0.11 | 34.22 | 62.51 | 8.21 | 15.38 |

```xml
<Combo>
<Mnp moduleId="mnpStar" booksize="20e6">
  <Nodes>
    <!-- flow legs: share of a day's flow going into exchanges, and wallet breadth, both decayed 168h -->
    <Node type="load_template_data" name="bsc.cex.flow" side="net" scope="exchange" unit="shares" out="N"/>
    <Node type="load_template_data" name="bsc.cex.flow" side="gross" scope="exchange" unit="shares" out="G"/>
    <Node type="load_template_data" name="bsc.cex.wallets" side="in" exchange="all" class="all" out="Wi"/>
    <Node type="load_template_data" name="bsc.cex.wallets" side="out" exchange="all" class="all" out="Wo"/>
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
    <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="us" class="all" out="H"/>
    <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
    <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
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
    <Node type="add" in="FH,RC" out="M1"/>
    <Node type="add" in="M1,RT" out="M0"/>
    <Node type="rolling_decay" in="M0" window="75|112|168" out="M"/>
    <Node type="add" in="M,M" out="M2"/>
    <Node type="add" in="FS,M" out="A"/>
    <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
    <Node type="csznormalize" in="Au" out="alpha"/>
  </Nodes>
</Mnp>
</Combo>
```

## set_id 484 · bitmeta · af-bsc-flow-holding-3 select11 · set 2
- Title: robust_probe of idea 88 set 2: bsc size+breadth flow legs + long-z holding on us venues, ZH 1080|1620|2400 x M 75|112|168
- Sentence: From 2024, short bsc coins whose daily exchange flow is net deposits with broad depositing wallets, and coins whose exchange inventory is high versus two months
- Params: `{"ZH.window": "1080", "M.window": "168"}`
- Pool corr: 0.2911032196181139  ·  mine: 0.6208798529263314
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.34 | 0.07 | 18.51 | 64.02 | 7.31 | 7.92 | 25.0 | 24.0 |
| semiOS | 2.48 | 0.13 | 40.52 | 58.73 | 5.97 | 19.19 | 24.0 | 25.0 |
| Total | 2.1 | 0.11 | 32.89 | 60.47 | 7.31 | 15.31 | 24.0 | 24.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 1.34 | 0.07 | 17.69 | 63.95 | 7.31 | 7.58 |
| 2025 | 2.1 | 0.11 | 26.73 | 61.07 | 5.97 | 11.99 |
| 2026 | 3.06 | 0.16 | 54.25 | 56.4 | 5.56 | 26.35 |
| IS | 1.34 | 0.07 | 18.51 | 64.02 | 7.31 | 7.92 |
| semiOS | 2.48 | 0.13 | 40.52 | 58.73 | 5.97 | 19.19 |
| Total | 2.1 | 0.11 | 32.89 | 60.47 | 7.31 | 15.31 |

```xml
<Combo>
<Mnp moduleId="mnpStar" booksize="20e6">
  <Nodes>
    <!-- flow legs: share of a day's flow going into exchanges, and wallet breadth, both decayed 168h -->
    <Node type="load_template_data" name="bsc.cex.flow" side="net" scope="exchange" unit="shares" out="N"/>
    <Node type="load_template_data" name="bsc.cex.flow" side="gross" scope="exchange" unit="shares" out="G"/>
    <Node type="load_template_data" name="bsc.cex.wallets" side="in" exchange="all" class="all" out="Wi"/>
    <Node type="load_template_data" name="bsc.cex.wallets" side="out" exchange="all" class="all" out="Wo"/>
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
    <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="us" class="all" out="H"/>
    <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
    <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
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
    <Node type="add" in="FH,RC" out="M1"/>
    <Node type="add" in="M1,RT" out="M0"/>
    <Node type="rolling_decay" in="M0" window="75|112|168" out="M"/>
    <Node type="add" in="M,M" out="M2"/>
    <Node type="add" in="FS,M" out="A"/>
    <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
    <Node type="csznormalize" in="Au" out="alpha"/>
  </Nodes>
</Mnp>
</Combo>
```

## set_id 485 · bitmeta · af-bsc-flow-holding-3 select11 · set 3
- Title: robust_probe of idea 88 set 2: bsc size+breadth flow legs + long-z holding on us venues, ZH 1080|1620|2400 x M 75|112|168
- Sentence: From 2024, short bsc coins whose daily exchange flow is net deposits with broad depositing wallets, and coins whose exchange inventory is high versus two months
- Params: `{"ZH.window": "1620", "M.window": "75"}`
- Pool corr: 0.28707213447869545  ·  mine: 0.663606085593478
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 18.82 | 66.41 | 6.73 | 7.76 | 27.0 | 26.0 |
| semiOS | 3.25 | 0.17 | 51.42 | 63.25 | 5.8 | 22.5 | 27.0 | 28.0 |
| Total | 2.67 | 0.14 | 40.22 | 64.29 | 6.73 | 17.46 | 27.0 | 27.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 1.53 | 0.08 | 17.88 | 66.37 | 6.73 | 7.38 |
| 2025 | 3.06 | 0.16 | 35.72 | 65.22 | 5.8 | 15.01 |
| 2026 | 3.82 | 0.2 | 67.06 | 61.28 | 5.02 | 29.98 |
| IS | 1.72 | 0.09 | 18.82 | 66.41 | 6.73 | 7.76 |
| semiOS | 3.25 | 0.17 | 51.42 | 63.25 | 5.8 | 22.5 |
| Total | 2.67 | 0.14 | 40.22 | 64.29 | 6.73 | 17.46 |

```xml
<Combo>
<Mnp moduleId="mnpStar" booksize="20e6">
  <Nodes>
    <!-- flow legs: share of a day's flow going into exchanges, and wallet breadth, both decayed 168h -->
    <Node type="load_template_data" name="bsc.cex.flow" side="net" scope="exchange" unit="shares" out="N"/>
    <Node type="load_template_data" name="bsc.cex.flow" side="gross" scope="exchange" unit="shares" out="G"/>
    <Node type="load_template_data" name="bsc.cex.wallets" side="in" exchange="all" class="all" out="Wi"/>
    <Node type="load_template_data" name="bsc.cex.wallets" side="out" exchange="all" class="all" out="Wo"/>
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
    <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="us" class="all" out="H"/>
    <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
    <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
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
    <Node type="add" in="FH,RC" out="M1"/>
    <Node type="add" in="M1,RT" out="M0"/>
    <Node type="rolling_decay" in="M0" window="75|112|168" out="M"/>
    <Node type="add" in="M,M" out="M2"/>
    <Node type="add" in="FS,M" out="A"/>
    <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
    <Node type="csznormalize" in="Au" out="alpha"/>
  </Nodes>
</Mnp>
</Combo>
```

## set_id 486 · bitmeta · af-bsc-flow-holding-3 select11 · set 4
- Title: robust_probe of idea 88 set 2: bsc size+breadth flow legs + long-z holding on us venues, ZH 1080|1620|2400 x M 75|112|168
- Sentence: From 2024, short bsc coins whose daily exchange flow is net deposits with broad depositing wallets, and coins whose exchange inventory is high versus two months
- Params: `{"ZH.window": "1620", "M.window": "112"}`
- Pool corr: 0.2827769174209333  ·  mine: 0.6392678388069334
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.53 | 0.08 | 17.06 | 63.5 | 6.57 | 7.36 | 27.0 | 26.0 |
| semiOS | 3.25 | 0.17 | 46.82 | 60.18 | 5.92 | 21.52 | 27.0 | 27.0 |
| Total | 2.67 | 0.14 | 36.58 | 61.27 | 6.57 | 16.66 | 27.0 | 27.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 1.53 | 0.08 | 16.16 | 63.45 | 6.57 | 6.98 |
| 2025 | 3.06 | 0.16 | 37.5 | 62.52 | 5.26 | 16.43 |
| 2026 | 3.25 | 0.17 | 56.08 | 57.83 | 5.92 | 26.57 |
| IS | 1.53 | 0.08 | 17.06 | 63.5 | 6.57 | 7.36 |
| semiOS | 3.25 | 0.17 | 46.82 | 60.18 | 5.92 | 21.52 |
| Total | 2.67 | 0.14 | 36.58 | 61.27 | 6.57 | 16.66 |

```xml
<Combo>
<Mnp moduleId="mnpStar" booksize="20e6">
  <Nodes>
    <!-- flow legs: share of a day's flow going into exchanges, and wallet breadth, both decayed 168h -->
    <Node type="load_template_data" name="bsc.cex.flow" side="net" scope="exchange" unit="shares" out="N"/>
    <Node type="load_template_data" name="bsc.cex.flow" side="gross" scope="exchange" unit="shares" out="G"/>
    <Node type="load_template_data" name="bsc.cex.wallets" side="in" exchange="all" class="all" out="Wi"/>
    <Node type="load_template_data" name="bsc.cex.wallets" side="out" exchange="all" class="all" out="Wo"/>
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
    <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="us" class="all" out="H"/>
    <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
    <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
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
    <Node type="add" in="FH,RC" out="M1"/>
    <Node type="add" in="M1,RT" out="M0"/>
    <Node type="rolling_decay" in="M0" window="75|112|168" out="M"/>
    <Node type="add" in="M,M" out="M2"/>
    <Node type="add" in="FS,M" out="A"/>
    <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
    <Node type="csznormalize" in="Au" out="alpha"/>
  </Nodes>
</Mnp>
</Combo>
```

## set_id 487 · bitmeta · af-bsc-flow-holding-3 select11 · set 5
- Title: robust_probe of idea 88 set 2: bsc size+breadth flow legs + long-z holding on us venues, ZH 1080|1620|2400 x M 75|112|168
- Sentence: From 2024, short bsc coins whose daily exchange flow is net deposits with broad depositing wallets, and coins whose exchange inventory is high versus two months
- Params: `{"ZH.window": "1620", "M.window": "168"}`
- Pool corr: 0.2906984348178989  ·  mine: 0.6081621976145786
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 19.25 | 60.76 | 5.82 | 8.68 | 26.0 | 25.0 |
| semiOS | 2.87 | 0.15 | 44.12 | 58.31 | 5.89 | 20.96 | 26.0 | 27.0 |
| Total | 2.48 | 0.13 | 35.53 | 59.11 | 5.89 | 16.74 | 26.0 | 26.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 1.72 | 0.09 | 18.41 | 60.71 | 5.82 | 8.31 |
| 2025 | 2.67 | 0.14 | 33.04 | 60.6 | 5.89 | 14.94 |
| 2026 | 3.25 | 0.17 | 55.14 | 56.03 | 5.39 | 26.96 |
| IS | 1.72 | 0.09 | 19.25 | 60.76 | 5.82 | 8.68 |
| semiOS | 2.87 | 0.15 | 44.12 | 58.31 | 5.89 | 20.96 |
| Total | 2.48 | 0.13 | 35.53 | 59.11 | 5.89 | 16.74 |

```xml
<Combo>
<Mnp moduleId="mnpStar" booksize="20e6">
  <Nodes>
    <!-- flow legs: share of a day's flow going into exchanges, and wallet breadth, both decayed 168h -->
    <Node type="load_template_data" name="bsc.cex.flow" side="net" scope="exchange" unit="shares" out="N"/>
    <Node type="load_template_data" name="bsc.cex.flow" side="gross" scope="exchange" unit="shares" out="G"/>
    <Node type="load_template_data" name="bsc.cex.wallets" side="in" exchange="all" class="all" out="Wi"/>
    <Node type="load_template_data" name="bsc.cex.wallets" side="out" exchange="all" class="all" out="Wo"/>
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
    <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="us" class="all" out="H"/>
    <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
    <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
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
    <Node type="add" in="FH,RC" out="M1"/>
    <Node type="add" in="M1,RT" out="M0"/>
    <Node type="rolling_decay" in="M0" window="75|112|168" out="M"/>
    <Node type="add" in="M,M" out="M2"/>
    <Node type="add" in="FS,M" out="A"/>
    <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
    <Node type="csznormalize" in="Au" out="alpha"/>
  </Nodes>
</Mnp>
</Combo>
```

## set_id 488 · bitmeta · af-bsc-flow-holding-3 select11 · set 6
- Title: robust_probe of idea 88 set 2: bsc size+breadth flow legs + long-z holding on us venues, ZH 1080|1620|2400 x M 75|112|168
- Sentence: From 2024, short bsc coins whose daily exchange flow is net deposits with broad depositing wallets, and coins whose exchange inventory is high versus two months
- Params: `{"ZH.window": "2400", "M.window": "75"}`
- Pool corr: 0.28506735425450674  ·  mine: 0.6716444153859167
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.53 | 0.08 | 16.27 | 62.8 | 5.3 | 7.1 | 28.0 | 28.0 |
| semiOS | 3.25 | 0.17 | 50.65 | 63.17 | 5.94 | 22.2 | 29.0 | 29.0 |
| Total | 2.67 | 0.14 | 38.8 | 63.04 | 5.94 | 16.99 | 29.0 | 29.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 1.53 | 0.08 | 15.17 | 62.77 | 5.3 | 6.62 |
| 2025 | 3.06 | 0.16 | 35.11 | 65.13 | 3.95 | 14.77 |
| 2026 | 3.82 | 0.2 | 66.13 | 61.22 | 5.94 | 29.59 |
| IS | 1.53 | 0.08 | 16.27 | 62.8 | 5.3 | 7.1 |
| semiOS | 3.25 | 0.17 | 50.65 | 63.17 | 5.94 | 22.2 |
| Total | 2.67 | 0.14 | 38.8 | 63.04 | 5.94 | 16.99 |

```xml
<Combo>
<Mnp moduleId="mnpStar" booksize="20e6">
  <Nodes>
    <!-- flow legs: share of a day's flow going into exchanges, and wallet breadth, both decayed 168h -->
    <Node type="load_template_data" name="bsc.cex.flow" side="net" scope="exchange" unit="shares" out="N"/>
    <Node type="load_template_data" name="bsc.cex.flow" side="gross" scope="exchange" unit="shares" out="G"/>
    <Node type="load_template_data" name="bsc.cex.wallets" side="in" exchange="all" class="all" out="Wi"/>
    <Node type="load_template_data" name="bsc.cex.wallets" side="out" exchange="all" class="all" out="Wo"/>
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
    <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="us" class="all" out="H"/>
    <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
    <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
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
    <Node type="add" in="FH,RC" out="M1"/>
    <Node type="add" in="M1,RT" out="M0"/>
    <Node type="rolling_decay" in="M0" window="75|112|168" out="M"/>
    <Node type="add" in="M,M" out="M2"/>
    <Node type="add" in="FS,M" out="A"/>
    <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
    <Node type="csznormalize" in="Au" out="alpha"/>
  </Nodes>
</Mnp>
</Combo>
```

## set_id 489 · bitmeta · af-bsc-flow-holding-3 select11 · set 7
- Title: robust_probe of idea 88 set 2: bsc size+breadth flow legs + long-z holding on us venues, ZH 1080|1620|2400 x M 75|112|168
- Sentence: From 2024, short bsc coins whose daily exchange flow is net deposits with broad depositing wallets, and coins whose exchange inventory is high versus two months
- Params: `{"ZH.window": "2400", "M.window": "112"}`
- Pool corr: 0.27440703198188016  ·  mine: 0.6826661389599277
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.34 | 0.07 | 14.47 | 59.85 | 5.08 | 6.62 | 28.0 | 27.0 |
| semiOS | 3.25 | 0.17 | 45.82 | 60.1 | 6.7 | 21.06 | 28.0 | 29.0 |
| Total | 2.67 | 0.14 | 34.99 | 60.01 | 6.7 | 16.08 | 28.0 | 28.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 1.34 | 0.07 | 13.39 | 59.81 | 5.08 | 6.13 |
| 2025 | 3.25 | 0.17 | 36.84 | 62.35 | 3.89 | 16.19 |
| 2026 | 3.25 | 0.17 | 54.73 | 57.86 | 6.7 | 25.92 |
| IS | 1.34 | 0.07 | 14.47 | 59.85 | 5.08 | 6.62 |
| semiOS | 3.25 | 0.17 | 45.82 | 60.1 | 6.7 | 21.06 |
| Total | 2.67 | 0.14 | 34.99 | 60.01 | 6.7 | 16.08 |

```xml
<Combo>
<Mnp moduleId="mnpStar" booksize="20e6">
  <Nodes>
    <!-- flow legs: share of a day's flow going into exchanges, and wallet breadth, both decayed 168h -->
    <Node type="load_template_data" name="bsc.cex.flow" side="net" scope="exchange" unit="shares" out="N"/>
    <Node type="load_template_data" name="bsc.cex.flow" side="gross" scope="exchange" unit="shares" out="G"/>
    <Node type="load_template_data" name="bsc.cex.wallets" side="in" exchange="all" class="all" out="Wi"/>
    <Node type="load_template_data" name="bsc.cex.wallets" side="out" exchange="all" class="all" out="Wo"/>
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
    <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="us" class="all" out="H"/>
    <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
    <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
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
    <Node type="add" in="FH,RC" out="M1"/>
    <Node type="add" in="M1,RT" out="M0"/>
    <Node type="rolling_decay" in="M0" window="75|112|168" out="M"/>
    <Node type="add" in="M,M" out="M2"/>
    <Node type="add" in="FS,M" out="A"/>
    <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
    <Node type="csznormalize" in="Au" out="alpha"/>
  </Nodes>
</Mnp>
</Combo>
```

## set_id 490 · bitmeta · af-bsc-flow-holding-3 select11 · set 8
- Title: robust_probe of idea 88 set 2: bsc size+breadth flow legs + long-z holding on us venues, ZH 1080|1620|2400 x M 75|112|168
- Sentence: From 2024, short bsc coins whose daily exchange flow is net deposits with broad depositing wallets, and coins whose exchange inventory is high versus two months
- Params: `{"ZH.window": "2400", "M.window": "168"}`
- Pool corr: 0.2545032966829272  ·  mine: 0.6470281210670666
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.53 | 0.08 | 16.95 | 57.76 | 4.81 | 8.04 | 27.0 | 27.0 |
| semiOS | 3.06 | 0.16 | 44.08 | 58.23 | 5.92 | 20.92 | 27.0 | 28.0 |
| Total | 2.67 | 0.14 | 34.67 | 58.06 | 5.92 | 16.46 | 27.0 | 28.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 1.53 | 0.08 | 15.92 | 57.71 | 4.81 | 7.56 |
| 2025 | 3.06 | 0.16 | 34.91 | 60.39 | 3.44 | 15.84 |
| 2026 | 3.06 | 0.16 | 53.19 | 56.07 | 5.92 | 25.99 |
| IS | 1.53 | 0.08 | 16.95 | 57.76 | 4.81 | 8.04 |
| semiOS | 3.06 | 0.16 | 44.08 | 58.23 | 5.92 | 20.92 |
| Total | 2.67 | 0.14 | 34.67 | 58.06 | 5.92 | 16.46 |

```xml
<Combo>
<Mnp moduleId="mnpStar" booksize="20e6">
  <Nodes>
    <!-- flow legs: share of a day's flow going into exchanges, and wallet breadth, both decayed 168h -->
    <Node type="load_template_data" name="bsc.cex.flow" side="net" scope="exchange" unit="shares" out="N"/>
    <Node type="load_template_data" name="bsc.cex.flow" side="gross" scope="exchange" unit="shares" out="G"/>
    <Node type="load_template_data" name="bsc.cex.wallets" side="in" exchange="all" class="all" out="Wi"/>
    <Node type="load_template_data" name="bsc.cex.wallets" side="out" exchange="all" class="all" out="Wo"/>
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
    <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="us" class="all" out="H"/>
    <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
    <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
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
    <Node type="add" in="FH,RC" out="M1"/>
    <Node type="add" in="M1,RT" out="M0"/>
    <Node type="rolling_decay" in="M0" window="75|112|168" out="M"/>
    <Node type="add" in="M,M" out="M2"/>
    <Node type="add" in="FS,M" out="A"/>
    <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
    <Node type="csznormalize" in="Au" out="alpha"/>
  </Nodes>
</Mnp>
</Combo>
```

## set_id 543 · bitmeta · af-bsc-flow-holding-3 select14 · set 6
- Title: robust_probe of idea 98 set 3: bsc flow legs + z(share of inventory on eu venues) unflipped, ZH 1080|1620|2400 x M 75|112|168
- Sentence: From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, and long coins whose inventory share on EU exchanges rose over two months
- Params: `{"ZH.window": "2400", "M.window": "75"}`
- Pool corr: 0.22724555077381695  ·  mine: 0.543332862786419
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 33.25 | 197.94 | 6.81 | 4.6 | 14.0 | 14.0 |
| semiOS | 2.1 | 0.11 | 46.95 | 206.88 | 8.84 | 6.27 | 18.0 | 19.0 |
| Total | 2.1 | 0.11 | 42.43 | 203.85 | 8.84 | 5.72 | 16.0 | 17.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 2.1 | 0.11 | 33.4 | 197.78 | 6.81 | 4.63 |
| 2025 | 1.72 | 0.09 | 24.91 | 210.22 | 8.84 | 3.25 |
| 2026 | 3.06 | 0.16 | 68.99 | 203.56 | 8.27 | 9.29 |
| IS | 2.1 | 0.11 | 33.25 | 197.94 | 6.81 | 4.6 |
| semiOS | 2.1 | 0.11 | 46.95 | 206.88 | 8.84 | 6.27 |
| Total | 2.1 | 0.11 | 42.43 | 203.85 | 8.84 | 5.72 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: hot-wallet breadth over a day and 6 hours, crossvenue share -->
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
      <Node type="flip" in="s" out="FS"/>
      <!-- holding legs with the long inventory z of candidate 360 -->
      <Node type="load_template_data" name="bsc.cex.share" exchange="eu" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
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
      <Node type="add" in="RH,RC" out="M1"/>
      <Node type="add" in="M1,RT" out="M0"/>
      <Node type="rolling_decay" in="M0" window="75|112|168" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <!-- holding weight x1 or x2 against the flow score -->
      <Node type="add" in="FS,M" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 544 · bitmeta · af-bsc-flow-holding-3 select14 · set 7
- Title: robust_probe of idea 98 set 3: bsc flow legs + z(share of inventory on eu venues) unflipped, ZH 1080|1620|2400 x M 75|112|168
- Sentence: From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, and long coins whose inventory share on EU exchanges rose over two months
- Params: `{"ZH.window": "2400", "M.window": "112"}`
- Pool corr: 0.24706041327809417  ·  mine: 0.5664216550873156
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 33.4 | 198.76 | 7.18 | 4.6 | 14.0 | 14.0 |
| semiOS | 2.48 | 0.13 | 48.37 | 208.54 | 9.34 | 6.4 | 17.0 | 18.0 |
| Total | 2.29 | 0.12 | 43.43 | 205.23 | 9.34 | 5.81 | 16.0 | 16.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 2.29 | 0.12 | 33.57 | 198.58 | 7.18 | 4.63 |
| 2025 | 1.91 | 0.1 | 28.81 | 212.35 | 9.34 | 3.72 |
| 2026 | 3.25 | 0.17 | 67.91 | 204.75 | 7.0 | 9.09 |
| IS | 2.29 | 0.12 | 33.4 | 198.76 | 7.18 | 4.6 |
| semiOS | 2.48 | 0.13 | 48.37 | 208.54 | 9.34 | 6.4 |
| Total | 2.29 | 0.12 | 43.43 | 205.23 | 9.34 | 5.81 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: hot-wallet breadth over a day and 6 hours, crossvenue share -->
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
      <Node type="flip" in="s" out="FS"/>
      <!-- holding legs with the long inventory z of candidate 360 -->
      <Node type="load_template_data" name="bsc.cex.share" exchange="eu" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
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
      <Node type="add" in="RH,RC" out="M1"/>
      <Node type="add" in="M1,RT" out="M0"/>
      <Node type="rolling_decay" in="M0" window="75|112|168" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <!-- holding weight x1 or x2 against the flow score -->
      <Node type="add" in="FS,M" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 545 · bitmeta · af-bsc-flow-holding-3 select14 · set 8
- Title: robust_probe of idea 98 set 3: bsc flow legs + z(share of inventory on eu venues) unflipped, ZH 1080|1620|2400 x M 75|112|168
- Sentence: From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, and long coins whose inventory share on EU exchanges rose over two months
- Params: `{"ZH.window": "2400", "M.window": "168"}`
- Pool corr: 0.27310355519598284  ·  mine: 0.5437506159420503
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 29.95 | 199.84 | 7.6 | 4.11 | 13.0 | 14.0 |
| semiOS | 2.29 | 0.12 | 45.25 | 211.31 | 9.62 | 5.9 | 17.0 | 17.0 |
| Total | 2.29 | 0.12 | 40.2 | 207.43 | 9.62 | 5.31 | 15.0 | 16.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 2.1 | 0.11 | 30.13 | 199.65 | 7.6 | 4.13 |
| 2025 | 2.1 | 0.11 | 31.35 | 215.38 | 9.55 | 3.99 |
| 2026 | 2.87 | 0.15 | 59.12 | 207.25 | 9.62 | 7.82 |
| IS | 2.1 | 0.11 | 29.95 | 199.84 | 7.6 | 4.11 |
| semiOS | 2.29 | 0.12 | 45.25 | 211.31 | 9.62 | 5.9 |
| Total | 2.29 | 0.12 | 40.2 | 207.43 | 9.62 | 5.31 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: hot-wallet breadth over a day and 6 hours, crossvenue share -->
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
      <Node type="flip" in="s" out="FS"/>
      <!-- holding legs with the long inventory z of candidate 360 -->
      <Node type="load_template_data" name="bsc.cex.share" exchange="eu" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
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
      <Node type="add" in="RH,RC" out="M1"/>
      <Node type="add" in="M1,RT" out="M0"/>
      <Node type="rolling_decay" in="M0" window="75|112|168" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <!-- holding weight x1 or x2 against the flow score -->
      <Node type="add" in="FS,M" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 618 · bitmeta · af-bsc-cex-holding-2 select6 · set 1
- Title: robust_probe of idea 109 set 2
- Sentence: From 2024, long bsc coins held by more exchange wallets on fewer exchanges over two months, with inventory piling onto one wallet and one exchange
- Params: `{"ZHo.window": "720", "D.window": "168"}`
- Pool corr: 0.24021328585669594  ·  mine: 0.7822738345105774
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.67 | 0.14 | 31.39 | 34.03 | 4.67 | 25.27 | 25.0 | 26.0 |
| semiOS | 1.91 | 0.1 | 29.6 | 35.09 | 7.64 | 23.08 | 24.0 | 23.0 |
| Total | 2.1 | 0.11 | 30.17 | 34.73 | 7.64 | 23.8 | 24.0 | 24.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 2.67 | 0.14 | 31.31 | 34.0 | 4.67 | 25.23 |
| 2025 | 1.91 | 0.1 | 27.71 | 33.69 | 6.78 | 22.53 |
| 2026 | 2.1 | 0.11 | 31.48 | 36.49 | 7.64 | 23.64 |
| IS | 2.67 | 0.14 | 31.39 | 34.03 | 4.67 | 25.27 |
| semiOS | 1.91 | 0.1 | 29.6 | 35.09 | 7.64 | 23.08 |
| Total | 2.1 | 0.11 | 30.17 | 34.73 | 7.64 | 23.8 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
        <!-- exchange wallets holding the coin, number of exchanges listing it, largest wallet share: long windows -->
        <Node type="load_template_data" name="bsc.cex.holders" exchange="all" class="hot" out="Ho"/>
        <Node type="load_template_data" name="bsc.cex.venues" exchange="all" class="all" out="Ve"/>
        <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
        <Node type="rolling_zscore" in="Ho" window="720|1080|1620" out="ZHo"/>
        <Node type="rolling_zscore" in="Ve" window="1620" out="ZVe"/>
        <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
        <Node type="universe" in="ZHo" universeId="MinCap20MVol2M_NF10" out="UHo"/>
        <Node type="csrank" in="UHo" out="RHo"/>
        <Node type="flip" in="RHo" out="FHo"/>
        <Node type="universe" in="ZVe" universeId="MinCap20MVol2M_NF10" out="UVe"/>
        <Node type="csrank" in="UVe" out="RVe"/>
        <Node type="flip" in="RVe" out="FVe"/>
        <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
        <Node type="csrank" in="UT" out="RT"/>
        <Node type="flip" in="RT" out="FT"/>
        <Node type="add" in="RHo,FVe" out="A1"/>
        <Node type="add" in="A1,RT" out="A"/>
        <!-- 4th leg: inventory piling onto one exchange (long) or spreading out (long), against its week -->
        <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
        <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
        <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
        <Node type="csrank" in="UC" out="RC"/>
        <Node type="flip" in="RC" out="FC"/>
        <Node type="add" in="A,RC" out="A4"/>
        <Node type="rolling_decay" in="A4" window="112|168|252" out="D"/>
        <Node type="universe" in="D" universeId="MinCap20MVol2M_NF10" out="Du"/>
        <Node type="csznormalize" in="Du" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 619 · bitmeta · af-bsc-cex-holding-2 select6 · set 2
- Title: robust_probe of idea 109 set 2
- Sentence: From 2024, long bsc coins held by more exchange wallets on fewer exchanges over two months, with inventory piling onto one wallet and one exchange
- Params: `{"ZHo.window": "720", "D.window": "252"}`
- Pool corr: 0.25623992930007805  ·  mine: 0.6705954873759161
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.53 | 0.08 | 17.96 | 28.65 | 5.71 | 17.17 | 24.0 | 24.0 |
| semiOS | 2.29 | 0.12 | 32.66 | 28.49 | 7.95 | 31.59 | 22.0 | 22.0 |
| Total | 2.1 | 0.11 | 27.72 | 28.53 | 7.95 | 26.75 | 23.0 | 23.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 1.53 | 0.08 | 17.85 | 28.62 | 5.71 | 17.09 |
| 2025 | 2.48 | 0.13 | 36.34 | 27.42 | 7.12 | 36.31 |
| 2026 | 1.72 | 0.09 | 28.96 | 29.56 | 7.95 | 26.84 |
| IS | 1.53 | 0.08 | 17.96 | 28.65 | 5.71 | 17.17 |
| semiOS | 2.29 | 0.12 | 32.66 | 28.49 | 7.95 | 31.59 |
| Total | 2.1 | 0.11 | 27.72 | 28.53 | 7.95 | 26.75 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
        <!-- exchange wallets holding the coin, number of exchanges listing it, largest wallet share: long windows -->
        <Node type="load_template_data" name="bsc.cex.holders" exchange="all" class="hot" out="Ho"/>
        <Node type="load_template_data" name="bsc.cex.venues" exchange="all" class="all" out="Ve"/>
        <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
        <Node type="rolling_zscore" in="Ho" window="720|1080|1620" out="ZHo"/>
        <Node type="rolling_zscore" in="Ve" window="1620" out="ZVe"/>
        <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
        <Node type="universe" in="ZHo" universeId="MinCap20MVol2M_NF10" out="UHo"/>
        <Node type="csrank" in="UHo" out="RHo"/>
        <Node type="flip" in="RHo" out="FHo"/>
        <Node type="universe" in="ZVe" universeId="MinCap20MVol2M_NF10" out="UVe"/>
        <Node type="csrank" in="UVe" out="RVe"/>
        <Node type="flip" in="RVe" out="FVe"/>
        <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
        <Node type="csrank" in="UT" out="RT"/>
        <Node type="flip" in="RT" out="FT"/>
        <Node type="add" in="RHo,FVe" out="A1"/>
        <Node type="add" in="A1,RT" out="A"/>
        <!-- 4th leg: inventory piling onto one exchange (long) or spreading out (long), against its week -->
        <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
        <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
        <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
        <Node type="csrank" in="UC" out="RC"/>
        <Node type="flip" in="RC" out="FC"/>
        <Node type="add" in="A,RC" out="A4"/>
        <Node type="rolling_decay" in="A4" window="112|168|252" out="D"/>
        <Node type="universe" in="D" universeId="MinCap20MVol2M_NF10" out="Du"/>
        <Node type="csznormalize" in="Du" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 621 · bitmeta · af-bsc-cex-holding-2 select6 · set 4
- Title: robust_probe of idea 109 set 2
- Sentence: From 2024, long bsc coins held by more exchange wallets on fewer exchanges over two months, with inventory piling onto one wallet and one exchange
- Params: `{"ZHo.window": "1080", "D.window": "168"}`
- Pool corr: 0.2762553586790842  ·  mine: 0.9093060021203664
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.87 | 0.15 | 34.67 | 33.3 | 4.94 | 28.52 | 27.0 | 26.0 |
| semiOS | 1.72 | 0.09 | 31.67 | 33.96 | 10.57 | 25.3 | 26.0 | 26.0 |
| Total | 2.1 | 0.11 | 32.67 | 33.73 | 10.57 | 26.39 | 26.0 | 26.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 2.87 | 0.15 | 34.72 | 33.27 | 4.94 | 28.59 |
| 2025 | 1.72 | 0.09 | 23.25 | 32.45 | 9.82 | 19.63 |
| 2026 | 2.1 | 0.11 | 40.05 | 35.46 | 10.57 | 30.94 |
| IS | 2.87 | 0.15 | 34.67 | 33.3 | 4.94 | 28.52 |
| semiOS | 1.72 | 0.09 | 31.67 | 33.96 | 10.57 | 25.3 |
| Total | 2.1 | 0.11 | 32.67 | 33.73 | 10.57 | 26.39 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
        <!-- exchange wallets holding the coin, number of exchanges listing it, largest wallet share: long windows -->
        <Node type="load_template_data" name="bsc.cex.holders" exchange="all" class="hot" out="Ho"/>
        <Node type="load_template_data" name="bsc.cex.venues" exchange="all" class="all" out="Ve"/>
        <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
        <Node type="rolling_zscore" in="Ho" window="720|1080|1620" out="ZHo"/>
        <Node type="rolling_zscore" in="Ve" window="1620" out="ZVe"/>
        <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
        <Node type="universe" in="ZHo" universeId="MinCap20MVol2M_NF10" out="UHo"/>
        <Node type="csrank" in="UHo" out="RHo"/>
        <Node type="flip" in="RHo" out="FHo"/>
        <Node type="universe" in="ZVe" universeId="MinCap20MVol2M_NF10" out="UVe"/>
        <Node type="csrank" in="UVe" out="RVe"/>
        <Node type="flip" in="RVe" out="FVe"/>
        <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
        <Node type="csrank" in="UT" out="RT"/>
        <Node type="flip" in="RT" out="FT"/>
        <Node type="add" in="RHo,FVe" out="A1"/>
        <Node type="add" in="A1,RT" out="A"/>
        <!-- 4th leg: inventory piling onto one exchange (long) or spreading out (long), against its week -->
        <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
        <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
        <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
        <Node type="csrank" in="UC" out="RC"/>
        <Node type="flip" in="RC" out="FC"/>
        <Node type="add" in="A,RC" out="A4"/>
        <Node type="rolling_decay" in="A4" window="112|168|252" out="D"/>
        <Node type="universe" in="D" universeId="MinCap20MVol2M_NF10" out="Du"/>
        <Node type="csznormalize" in="Du" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 624 · bitmeta · af-bsc-cex-holding-2 select6 · set 7
- Title: robust_probe of idea 109 set 2
- Sentence: From 2024, long bsc coins held by more exchange wallets on fewer exchanges over two months, with inventory piling onto one wallet and one exchange
- Params: `{"ZHo.window": "1620", "D.window": "168"}`
- Pool corr: 0.24752466524821165  ·  mine: 0.9038759890212582
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.67 | 0.14 | 33.05 | 33.06 | 5.54 | 27.39 | 28.0 | 27.0 |
| semiOS | 2.1 | 0.11 | 37.72 | 33.87 | 10.29 | 29.9 | 28.0 | 28.0 |
| Total | 2.29 | 0.12 | 36.24 | 33.59 | 10.29 | 29.13 | 28.0 | 27.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 2.67 | 0.14 | 33.32 | 33.04 | 5.54 | 27.63 |
| 2025 | 1.53 | 0.08 | 21.38 | 32.07 | 10.29 | 18.26 |
| 2026 | 3.06 | 0.16 | 54.03 | 35.67 | 9.59 | 41.5 |
| IS | 2.67 | 0.14 | 33.05 | 33.06 | 5.54 | 27.39 |
| semiOS | 2.1 | 0.11 | 37.72 | 33.87 | 10.29 | 29.9 |
| Total | 2.29 | 0.12 | 36.24 | 33.59 | 10.29 | 29.13 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
        <!-- exchange wallets holding the coin, number of exchanges listing it, largest wallet share: long windows -->
        <Node type="load_template_data" name="bsc.cex.holders" exchange="all" class="hot" out="Ho"/>
        <Node type="load_template_data" name="bsc.cex.venues" exchange="all" class="all" out="Ve"/>
        <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
        <Node type="rolling_zscore" in="Ho" window="720|1080|1620" out="ZHo"/>
        <Node type="rolling_zscore" in="Ve" window="1620" out="ZVe"/>
        <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
        <Node type="universe" in="ZHo" universeId="MinCap20MVol2M_NF10" out="UHo"/>
        <Node type="csrank" in="UHo" out="RHo"/>
        <Node type="flip" in="RHo" out="FHo"/>
        <Node type="universe" in="ZVe" universeId="MinCap20MVol2M_NF10" out="UVe"/>
        <Node type="csrank" in="UVe" out="RVe"/>
        <Node type="flip" in="RVe" out="FVe"/>
        <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
        <Node type="csrank" in="UT" out="RT"/>
        <Node type="flip" in="RT" out="FT"/>
        <Node type="add" in="RHo,FVe" out="A1"/>
        <Node type="add" in="A1,RT" out="A"/>
        <!-- 4th leg: inventory piling onto one exchange (long) or spreading out (long), against its week -->
        <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
        <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
        <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
        <Node type="csrank" in="UC" out="RC"/>
        <Node type="flip" in="RC" out="FC"/>
        <Node type="add" in="A,RC" out="A4"/>
        <Node type="rolling_decay" in="A4" window="112|168|252" out="D"/>
        <Node type="universe" in="D" universeId="MinCap20MVol2M_NF10" out="Du"/>
        <Node type="csznormalize" in="Du" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 625 · bitmeta · af-bsc-cex-holding-2 select6 · set 8
- Title: robust_probe of idea 109 set 2
- Sentence: From 2024, long bsc coins held by more exchange wallets on fewer exchanges over two months, with inventory piling onto one wallet and one exchange
- Params: `{"ZHo.window": "1620", "D.window": "252"}`
- Pool corr: 0.2474493899901778  ·  mine: 0.8176433930971235
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 23.78 | 27.34 | 5.93 | 23.83 | 26.0 | 26.0 |
| semiOS | 2.1 | 0.11 | 38.3 | 27.29 | 12.6 | 37.8 | 26.0 | 26.0 |
| Total | 2.1 | 0.11 | 33.52 | 27.3 | 12.6 | 33.22 | 26.0 | 26.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 1.91 | 0.1 | 24.03 | 27.32 | 5.93 | 24.1 |
| 2025 | 1.91 | 0.1 | 24.26 | 25.83 | 12.6 | 25.73 |
| 2026 | 2.67 | 0.14 | 52.28 | 28.75 | 10.44 | 49.82 |
| IS | 1.91 | 0.1 | 23.78 | 27.34 | 5.93 | 23.83 |
| semiOS | 2.1 | 0.11 | 38.3 | 27.29 | 12.6 | 37.8 |
| Total | 2.1 | 0.11 | 33.52 | 27.3 | 12.6 | 33.22 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
        <!-- exchange wallets holding the coin, number of exchanges listing it, largest wallet share: long windows -->
        <Node type="load_template_data" name="bsc.cex.holders" exchange="all" class="hot" out="Ho"/>
        <Node type="load_template_data" name="bsc.cex.venues" exchange="all" class="all" out="Ve"/>
        <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
        <Node type="rolling_zscore" in="Ho" window="720|1080|1620" out="ZHo"/>
        <Node type="rolling_zscore" in="Ve" window="1620" out="ZVe"/>
        <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
        <Node type="universe" in="ZHo" universeId="MinCap20MVol2M_NF10" out="UHo"/>
        <Node type="csrank" in="UHo" out="RHo"/>
        <Node type="flip" in="RHo" out="FHo"/>
        <Node type="universe" in="ZVe" universeId="MinCap20MVol2M_NF10" out="UVe"/>
        <Node type="csrank" in="UVe" out="RVe"/>
        <Node type="flip" in="RVe" out="FVe"/>
        <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
        <Node type="csrank" in="UT" out="RT"/>
        <Node type="flip" in="RT" out="FT"/>
        <Node type="add" in="RHo,FVe" out="A1"/>
        <Node type="add" in="A1,RT" out="A"/>
        <!-- 4th leg: inventory piling onto one exchange (long) or spreading out (long), against its week -->
        <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
        <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
        <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
        <Node type="csrank" in="UC" out="RC"/>
        <Node type="flip" in="RC" out="FC"/>
        <Node type="add" in="A,RC" out="A4"/>
        <Node type="rolling_decay" in="A4" window="112|168|252" out="D"/>
        <Node type="universe" in="D" universeId="MinCap20MVol2M_NF10" out="Du"/>
        <Node type="csznormalize" in="Du" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 631 · bitmeta · af-bsc-cex-holding-2 select8 · set 2
- Title: sweep of idea 109 set 0
- Sentence: From 2024, long bsc coins held by more exchange wallets on fewer exchanges over two months, with inventory piling onto one wallet and one exchange
- Params: `{"ZHo.window": "720", "D.window": "252"}`
- Pool corr: 0.3138610257334158  ·  mine: 0.8574307186645465
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 0.76 | 0.04 | 9.72 | 28.58 | 5.72 | 9.32 | 26.0 | 26.0 |
| semiOS | 2.67 | 0.14 | 43.51 | 28.39 | 8.1 | 41.85 | 24.0 | 25.0 |
| Total | 2.1 | 0.11 | 32.14 | 28.44 | 8.1 | 30.9 | 25.0 | 25.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 0.76 | 0.04 | 9.43 | 28.55 | 5.72 | 9.05 |
| 2025 | 2.87 | 0.15 | 36.94 | 27.62 | 6.53 | 36.64 |
| 2026 | 2.29 | 0.12 | 50.04 | 29.16 | 8.1 | 47.02 |
| IS | 0.76 | 0.04 | 9.72 | 28.58 | 5.72 | 9.32 |
| semiOS | 2.67 | 0.14 | 43.51 | 28.39 | 8.1 | 41.85 |
| Total | 2.1 | 0.11 | 32.14 | 28.44 | 8.1 | 30.9 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
        <!-- exchange wallets holding the coin, number of exchanges listing it, largest wallet share: long windows -->
        <Node type="load_template_data" name="bsc.cex.holders" exchange="all" class="all" out="Ho"/>
        <Node type="load_template_data" name="bsc.cex.venues" exchange="all" class="all" out="Ve"/>
        <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
        <Node type="rolling_zscore" in="Ho" window="720|1080|1620" out="ZHo"/>
        <Node type="rolling_zscore" in="Ve" window="1620" out="ZVe"/>
        <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
        <Node type="universe" in="ZHo" universeId="MinCap20MVol2M_NF10" out="UHo"/>
        <Node type="csrank" in="UHo" out="RHo"/>
        <Node type="flip" in="RHo" out="FHo"/>
        <Node type="universe" in="ZVe" universeId="MinCap20MVol2M_NF10" out="UVe"/>
        <Node type="csrank" in="UVe" out="RVe"/>
        <Node type="flip" in="RVe" out="FVe"/>
        <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
        <Node type="csrank" in="UT" out="RT"/>
        <Node type="flip" in="RT" out="FT"/>
        <Node type="add" in="RHo,FVe" out="A1"/>
        <Node type="add" in="A1,RT" out="A"/>
        <!-- 4th leg: inventory piling onto one exchange (long) or spreading out (long), against its week -->
        <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
        <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
        <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
        <Node type="csrank" in="UC" out="RC"/>
        <Node type="flip" in="RC" out="FC"/>
        <Node type="add" in="A,RC" out="A4"/>
        <Node type="rolling_decay" in="A4" window="112|168|252" out="D"/>
        <Node type="universe" in="D" universeId="MinCap20MVol2M_NF10" out="Du"/>
        <Node type="csznormalize" in="Du" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 636 · bitmeta · af-bsc-cex-holding-2 select8 · set 7
- Title: sweep of idea 109 set 0
- Sentence: From 2024, long bsc coins held by more exchange wallets on fewer exchanges over two months, with inventory piling onto one wallet and one exchange
- Params: `{"ZHo.window": "1620", "D.window": "168"}`
- Pool corr: 0.26728805882611806  ·  mine: 0.9594139457066763
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 22.28 | 34.89 | 6.19 | 17.5 | 27.0 | 28.0 |
| semiOS | 2.29 | 0.12 | 41.34 | 34.78 | 8.77 | 31.92 | 29.0 | 30.0 |
| Total | 2.1 | 0.11 | 34.98 | 34.8 | 8.77 | 27.11 | 28.0 | 29.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 1.91 | 0.1 | 22.29 | 34.86 | 6.19 | 17.52 |
| 2025 | 1.53 | 0.08 | 20.01 | 33.31 | 6.85 | 16.46 |
| 2026 | 3.63 | 0.19 | 62.63 | 36.24 | 8.77 | 47.35 |
| IS | 1.91 | 0.1 | 22.28 | 34.89 | 6.19 | 17.5 |
| semiOS | 2.29 | 0.12 | 41.34 | 34.78 | 8.77 | 31.92 |
| Total | 2.1 | 0.11 | 34.98 | 34.8 | 8.77 | 27.11 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
        <!-- exchange wallets holding the coin, number of exchanges listing it, largest wallet share: long windows -->
        <Node type="load_template_data" name="bsc.cex.holders" exchange="all" class="all" out="Ho"/>
        <Node type="load_template_data" name="bsc.cex.venues" exchange="all" class="all" out="Ve"/>
        <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
        <Node type="rolling_zscore" in="Ho" window="720|1080|1620" out="ZHo"/>
        <Node type="rolling_zscore" in="Ve" window="1620" out="ZVe"/>
        <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
        <Node type="universe" in="ZHo" universeId="MinCap20MVol2M_NF10" out="UHo"/>
        <Node type="csrank" in="UHo" out="RHo"/>
        <Node type="flip" in="RHo" out="FHo"/>
        <Node type="universe" in="ZVe" universeId="MinCap20MVol2M_NF10" out="UVe"/>
        <Node type="csrank" in="UVe" out="RVe"/>
        <Node type="flip" in="RVe" out="FVe"/>
        <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
        <Node type="csrank" in="UT" out="RT"/>
        <Node type="flip" in="RT" out="FT"/>
        <Node type="add" in="RHo,FVe" out="A1"/>
        <Node type="add" in="A1,RT" out="A"/>
        <!-- 4th leg: inventory piling onto one exchange (long) or spreading out (long), against its week -->
        <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
        <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
        <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
        <Node type="csrank" in="UC" out="RC"/>
        <Node type="flip" in="RC" out="FC"/>
        <Node type="add" in="A,RC" out="A4"/>
        <Node type="rolling_decay" in="A4" window="112|168|252" out="D"/>
        <Node type="universe" in="D" universeId="MinCap20MVol2M_NF10" out="Du"/>
        <Node type="csznormalize" in="Du" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 644 · bitmeta · af-bsc-flow-holding-4 select6 · set 0
- Title: bsc flow legs (137) + hot-holders mix (618), holders weight 1.5x flow, holders decay 168|252, from 2024
- Sentence: From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, long coins held by more hot exchange wallets on fewer exchanges
- Params: `{"M.window": "168"}`
- Pool corr: 0.3353935768188846  ·  mine: 0.9863266119986801
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.15 | 0.06 | 14.28 | 180.79 | 8.94 | 2.16 | 23.0 | 23.0 |
| semiOS | 3.25 | 0.17 | 47.15 | 178.9 | 9.45 | 7.13 | 22.0 | 22.0 |
| Total | 2.67 | 0.14 | 36.18 | 179.5 | 9.45 | 5.47 | 22.0 | 22.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 1.15 | 0.06 | 14.3 | 180.68 | 8.94 | 2.17 |
| 2025 | 4.2 | 0.22 | 70.59 | 183.68 | 7.71 | 10.53 |
| 2026 | 1.34 | 0.07 | 23.66 | 174.13 | 9.45 | 3.72 |
| IS | 1.15 | 0.06 | 14.28 | 180.79 | 8.94 | 2.16 |
| semiOS | 3.25 | 0.17 | 47.15 | 178.9 | 9.45 | 7.13 |
| Total | 2.67 | 0.14 | 36.18 | 179.5 | 9.45 | 5.47 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: hot-wallet breadth over a day and 6 hours, crossvenue share -->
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
      <Node type="flip" in="s" out="FS"/>
      <!-- hot-holders part (candidate 618) -->
        <!-- exchange wallets holding the coin, number of exchanges listing it, largest wallet share: long windows -->
        <Node type="load_template_data" name="bsc.cex.holders" exchange="all" class="hot" out="Hh"/>
        <Node type="load_template_data" name="bsc.cex.venues" exchange="all" class="all" out="Ve"/>
        <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
        <Node type="rolling_zscore" in="Hh" window="720" out="ZHo"/>
        <Node type="rolling_zscore" in="Ve" window="1620" out="ZVe"/>
        <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
        <Node type="universe" in="ZHo" universeId="MinCap20MVol2M_NF10" out="UHo"/>
        <Node type="csrank" in="UHo" out="RHo"/>
        <Node type="flip" in="RHo" out="FHo"/>
        <Node type="universe" in="ZVe" universeId="MinCap20MVol2M_NF10" out="UVe"/>
        <Node type="csrank" in="UVe" out="RVe"/>
        <Node type="flip" in="RVe" out="FVe"/>
        <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
        <Node type="csrank" in="UT" out="RT"/>
        <Node type="flip" in="RT" out="FT"/>
        <Node type="add" in="RHo,FVe" out="Ah1"/>
        <Node type="add" in="Ah1,RT" out="Ah"/>
        <!-- 4th leg: inventory piling onto one exchange (long) or spreading out (long), against its week -->
        <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
        <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
        <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
        <Node type="csrank" in="UC" out="RC"/>
        <Node type="flip" in="RC" out="FC"/>
        <Node type="add" in="Ah,RC" out="Ah4"/>
        <Node type="rolling_decay" in="Ah4" window="168|252" out="M"/>
        
            <Node type="add" in="M,M" out="M2"/>
        <Node type="add" in="M2,M" out="M3"/>
        <Node type="add" in="FS,FS" out="FS2"/>
        <!-- holders weight 1.5x the flow score -->
        <Node type="add" in="FS2,M3" out="A"/>
        <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
        <Node type="csznormalize" in="Au" out="alpha"/>
      </Nodes>
    </Mnp>
  </Combo>
```

## set_id 648 · bitmeta · af-bsc-cex-holding-2 select10 · set 2
- Title: sweep of idea 114 set 2: holders on "other" wallets (618 recipe), ZHo 720|1080|1620 x D 112|168|252
- Sentence: From 2024, long bsc coins held by more non-hot exchange wallets on fewer exchanges over one to two months, with inventory piling onto one wallet and exchange
- Params: `{"ZHo.window": "720", "D.window": "252"}`
- Pool corr: 0.3483137148946444  ·  mine: 0.6128521298809155
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 0.57 | 0.03 | 6.84 | 33.33 | 7.62 | 5.62 | 19.0 | 20.0 |
| semiOS | 3.06 | 0.16 | 70.09 | 33.89 | 5.63 | 56.12 | 16.0 | 16.0 |
| Total | 2.29 | 0.12 | 48.94 | 33.69 | 7.62 | 39.23 | 17.0 | 17.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 0.57 | 0.03 | 6.69 | 33.29 | 7.62 | 5.51 |
| 2025 | 3.25 | 0.17 | 54.4 | 31.96 | 5.19 | 46.63 |
| 2026 | 2.87 | 0.15 | 85.74 | 35.83 | 5.63 | 65.56 |
| IS | 0.57 | 0.03 | 6.84 | 33.33 | 7.62 | 5.62 |
| semiOS | 3.06 | 0.16 | 70.09 | 33.89 | 5.63 | 56.12 |
| Total | 2.29 | 0.12 | 48.94 | 33.69 | 7.62 | 39.23 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
        <!-- exchange wallets holding the coin, number of exchanges listing it, largest wallet share: long windows -->
        <Node type="load_template_data" name="bsc.cex.holders" exchange="all" class="other" out="Ho"/>
        <Node type="load_template_data" name="bsc.cex.venues" exchange="all" class="all" out="Ve"/>
        <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
        <Node type="rolling_zscore" in="Ho" window="720|1080|1620" out="ZHo"/>
        <Node type="rolling_zscore" in="Ve" window="1620" out="ZVe"/>
        <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
        <Node type="universe" in="ZHo" universeId="MinCap20MVol2M_NF10" out="UHo"/>
        <Node type="csrank" in="UHo" out="RHo"/>
        <Node type="flip" in="RHo" out="FHo"/>
        <Node type="universe" in="ZVe" universeId="MinCap20MVol2M_NF10" out="UVe"/>
        <Node type="csrank" in="UVe" out="RVe"/>
        <Node type="flip" in="RVe" out="FVe"/>
        <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
        <Node type="csrank" in="UT" out="RT"/>
        <Node type="flip" in="RT" out="FT"/>
        <Node type="add" in="RHo,FVe" out="A1"/>
        <Node type="add" in="A1,RT" out="A"/>
        <!-- 4th leg: inventory piling onto one exchange (long) or spreading out (long), against its week -->
        <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
        <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
        <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
        <Node type="csrank" in="UC" out="RC"/>
        <Node type="flip" in="RC" out="FC"/>
        <Node type="add" in="A,RC" out="A4"/>
        <Node type="rolling_decay" in="A4" window="112|168|252" out="D"/>
        <Node type="universe" in="D" universeId="MinCap20MVol2M_NF10" out="Du"/>
        <Node type="csznormalize" in="Du" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 662 · bitmeta · af-bsc-flow-holding-4 select10 · set 1
- Title: robust_probe of idea 120 set 1: ZHo 480|720|1080 x holders decay 168|252|336, weight FS,M2
- Sentence: From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, long coins held by more non-hot exchange wallets on fewer exchanges
- Params: `{"ZHo.window": "480", "M.window": "252"}`
- Pool corr: 0.20370305518400647  ·  mine: 0.695783362811107
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 0.38 | 0.02 | 6.41 | 171.26 | 13.06 | 1.03 | 14.0 | 14.0 |
| semiOS | 3.44 | 0.18 | 69.21 | 165.82 | 13.85 | 11.4 | 11.0 | 11.0 |
| Total | 2.67 | 0.14 | 48.33 | 167.6 | 13.85 | 7.95 | 12.0 | 12.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 0.38 | 0.02 | 6.61 | 171.14 | 13.06 | 1.06 |
| 2025 | 4.2 | 0.22 | 76.12 | 174.16 | 5.56 | 11.97 |
| 2026 | 2.48 | 0.13 | 62.25 | 157.49 | 13.85 | 10.83 |
| IS | 0.38 | 0.02 | 6.41 | 171.26 | 13.06 | 1.03 |
| semiOS | 3.44 | 0.18 | 69.21 | 165.82 | 13.85 | 11.4 |
| Total | 2.67 | 0.14 | 48.33 | 167.6 | 13.85 | 7.95 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: hot-wallet breadth over a day and 6 hours, crossvenue share -->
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
      <Node type="flip" in="s" out="FS"/>
      <!-- hot-holders part (candidate 618) -->
        <!-- exchange wallets holding the coin, number of exchanges listing it, largest wallet share: long windows -->
        <Node type="load_template_data" name="bsc.cex.holders" exchange="all" class="other" out="Hh"/>
        <Node type="load_template_data" name="bsc.cex.venues" exchange="all" class="all" out="Ve"/>
        <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
        <Node type="rolling_zscore" in="Hh" window="480|720|1080" out="ZHo"/>
        <Node type="rolling_zscore" in="Ve" window="1620" out="ZVe"/>
        <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
        <Node type="universe" in="ZHo" universeId="MinCap20MVol2M_NF10" out="UHo"/>
        <Node type="csrank" in="UHo" out="RHo"/>
        <Node type="flip" in="RHo" out="FHo"/>
        <Node type="universe" in="ZVe" universeId="MinCap20MVol2M_NF10" out="UVe"/>
        <Node type="csrank" in="UVe" out="RVe"/>
        <Node type="flip" in="RVe" out="FVe"/>
        <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
        <Node type="csrank" in="UT" out="RT"/>
        <Node type="flip" in="RT" out="FT"/>
        <Node type="add" in="RHo,FVe" out="Ah1"/>
        <Node type="add" in="Ah1,RT" out="Ah"/>
        <!-- 4th leg: inventory piling onto one exchange (long) or spreading out (long), against its week -->
        <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
        <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
        <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
        <Node type="csrank" in="UC" out="RC"/>
        <Node type="flip" in="RC" out="FC"/>
        <Node type="add" in="Ah,RC" out="Ah4"/>
        <Node type="rolling_decay" in="Ah4" window="168|252|336" out="M"/>
        
            <Node type="add" in="M,M" out="M2"/>
        <Node type="add" in="FS,M2" out="A"/>
        <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
        <Node type="csznormalize" in="Au" out="alpha"/>
      </Nodes>
    </Mnp>
  </Combo>
```

## set_id 664 · bitmeta · af-bsc-flow-holding-4 select10 · set 3
- Title: robust_probe of idea 120 set 1: ZHo 480|720|1080 x holders decay 168|252|336, weight FS,M2
- Sentence: From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, long coins held by more non-hot exchange wallets on fewer exchanges
- Params: `{"ZHo.window": "720", "M.window": "168"}`
- Pool corr: 0.329338423844428  ·  mine: 0.7201256097443006
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 0.57 | 0.03 | 8.97 | 170.26 | 5.61 | 1.44 | 19.0 | 19.0 |
| semiOS | 2.87 | 0.15 | 60.84 | 163.86 | 16.73 | 10.22 | 16.0 | 17.0 |
| Total | 2.1 | 0.11 | 43.61 | 165.98 | 16.73 | 7.3 | 17.0 | 18.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 0.57 | 0.03 | 9.22 | 170.22 | 5.61 | 1.48 |
| 2025 | 2.87 | 0.15 | 56.22 | 170.75 | 16.73 | 9.02 |
| 2026 | 2.67 | 0.14 | 65.39 | 156.98 | 10.22 | 11.41 |
| IS | 0.57 | 0.03 | 8.97 | 170.26 | 5.61 | 1.44 |
| semiOS | 2.87 | 0.15 | 60.84 | 163.86 | 16.73 | 10.22 |
| Total | 2.1 | 0.11 | 43.61 | 165.98 | 16.73 | 7.3 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: hot-wallet breadth over a day and 6 hours, crossvenue share -->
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
      <Node type="flip" in="s" out="FS"/>
      <!-- hot-holders part (candidate 618) -->
        <!-- exchange wallets holding the coin, number of exchanges listing it, largest wallet share: long windows -->
        <Node type="load_template_data" name="bsc.cex.holders" exchange="all" class="other" out="Hh"/>
        <Node type="load_template_data" name="bsc.cex.venues" exchange="all" class="all" out="Ve"/>
        <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
        <Node type="rolling_zscore" in="Hh" window="480|720|1080" out="ZHo"/>
        <Node type="rolling_zscore" in="Ve" window="1620" out="ZVe"/>
        <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
        <Node type="universe" in="ZHo" universeId="MinCap20MVol2M_NF10" out="UHo"/>
        <Node type="csrank" in="UHo" out="RHo"/>
        <Node type="flip" in="RHo" out="FHo"/>
        <Node type="universe" in="ZVe" universeId="MinCap20MVol2M_NF10" out="UVe"/>
        <Node type="csrank" in="UVe" out="RVe"/>
        <Node type="flip" in="RVe" out="FVe"/>
        <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
        <Node type="csrank" in="UT" out="RT"/>
        <Node type="flip" in="RT" out="FT"/>
        <Node type="add" in="RHo,FVe" out="Ah1"/>
        <Node type="add" in="Ah1,RT" out="Ah"/>
        <!-- 4th leg: inventory piling onto one exchange (long) or spreading out (long), against its week -->
        <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
        <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
        <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
        <Node type="csrank" in="UC" out="RC"/>
        <Node type="flip" in="RC" out="FC"/>
        <Node type="add" in="Ah,RC" out="Ah4"/>
        <Node type="rolling_decay" in="Ah4" window="168|252|336" out="M"/>
        
            <Node type="add" in="M,M" out="M2"/>
        <Node type="add" in="FS,M2" out="A"/>
        <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
        <Node type="csznormalize" in="Au" out="alpha"/>
      </Nodes>
    </Mnp>
  </Combo>
```

## set_id 665 · bitmeta · af-bsc-flow-holding-4 select10 · set 4
- Title: robust_probe of idea 120 set 1: ZHo 480|720|1080 x holders decay 168|252|336, weight FS,M2
- Sentence: From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, long coins held by more non-hot exchange wallets on fewer exchanges
- Params: `{"ZHo.window": "720", "M.window": "252"}`
- Pool corr: 0.2376674107549093  ·  mine: 0.902565609905654
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 0.57 | 0.03 | 8.22 | 171.79 | 8.91 | 1.31 | 18.0 | 18.0 |
| semiOS | 3.63 | 0.19 | 72.04 | 168.09 | 10.28 | 11.8 | 15.0 | 15.0 |
| Total | 2.87 | 0.15 | 50.81 | 169.31 | 10.28 | 8.31 | 16.0 | 16.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 0.57 | 0.03 | 8.42 | 171.73 | 8.91 | 1.34 |
| 2025 | 4.01 | 0.21 | 66.46 | 175.21 | 6.18 | 10.39 |
| 2026 | 3.25 | 0.17 | 77.56 | 160.98 | 10.28 | 13.2 |
| IS | 0.57 | 0.03 | 8.22 | 171.79 | 8.91 | 1.31 |
| semiOS | 3.63 | 0.19 | 72.04 | 168.09 | 10.28 | 11.8 |
| Total | 2.87 | 0.15 | 50.81 | 169.31 | 10.28 | 8.31 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: hot-wallet breadth over a day and 6 hours, crossvenue share -->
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
      <Node type="flip" in="s" out="FS"/>
      <!-- hot-holders part (candidate 618) -->
        <!-- exchange wallets holding the coin, number of exchanges listing it, largest wallet share: long windows -->
        <Node type="load_template_data" name="bsc.cex.holders" exchange="all" class="other" out="Hh"/>
        <Node type="load_template_data" name="bsc.cex.venues" exchange="all" class="all" out="Ve"/>
        <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
        <Node type="rolling_zscore" in="Hh" window="480|720|1080" out="ZHo"/>
        <Node type="rolling_zscore" in="Ve" window="1620" out="ZVe"/>
        <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
        <Node type="universe" in="ZHo" universeId="MinCap20MVol2M_NF10" out="UHo"/>
        <Node type="csrank" in="UHo" out="RHo"/>
        <Node type="flip" in="RHo" out="FHo"/>
        <Node type="universe" in="ZVe" universeId="MinCap20MVol2M_NF10" out="UVe"/>
        <Node type="csrank" in="UVe" out="RVe"/>
        <Node type="flip" in="RVe" out="FVe"/>
        <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
        <Node type="csrank" in="UT" out="RT"/>
        <Node type="flip" in="RT" out="FT"/>
        <Node type="add" in="RHo,FVe" out="Ah1"/>
        <Node type="add" in="Ah1,RT" out="Ah"/>
        <!-- 4th leg: inventory piling onto one exchange (long) or spreading out (long), against its week -->
        <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
        <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
        <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
        <Node type="csrank" in="UC" out="RC"/>
        <Node type="flip" in="RC" out="FC"/>
        <Node type="add" in="Ah,RC" out="Ah4"/>
        <Node type="rolling_decay" in="Ah4" window="168|252|336" out="M"/>
        
            <Node type="add" in="M,M" out="M2"/>
        <Node type="add" in="FS,M2" out="A"/>
        <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
        <Node type="csznormalize" in="Au" out="alpha"/>
      </Nodes>
    </Mnp>
  </Combo>
```

## set_id 666 · bitmeta · af-bsc-flow-holding-4 select10 · set 5
- Title: robust_probe of idea 120 set 1: ZHo 480|720|1080 x holders decay 168|252|336, weight FS,M2
- Sentence: From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, long coins held by more non-hot exchange wallets on fewer exchanges
- Params: `{"ZHo.window": "720", "M.window": "336"}`
- Pool corr: 0.23045323285006028  ·  mine: 0.8462148567840212
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 0.57 | 0.03 | 7.58 | 175.55 | 11.07 | 1.18 | 17.0 | 17.0 |
| semiOS | 3.63 | 0.19 | 75.22 | 171.67 | 13.19 | 12.1 | 14.0 | 14.0 |
| Total | 2.67 | 0.14 | 52.73 | 172.95 | 13.19 | 8.47 | 15.0 | 15.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 0.57 | 0.03 | 7.82 | 175.5 | 11.07 | 1.22 |
| 2025 | 3.63 | 0.19 | 60.78 | 177.84 | 10.28 | 9.36 |
| 2026 | 3.63 | 0.19 | 89.58 | 165.5 | 6.88 | 14.83 |
| IS | 0.57 | 0.03 | 7.58 | 175.55 | 11.07 | 1.18 |
| semiOS | 3.63 | 0.19 | 75.22 | 171.67 | 13.19 | 12.1 |
| Total | 2.67 | 0.14 | 52.73 | 172.95 | 13.19 | 8.47 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: hot-wallet breadth over a day and 6 hours, crossvenue share -->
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
      <Node type="flip" in="s" out="FS"/>
      <!-- hot-holders part (candidate 618) -->
        <!-- exchange wallets holding the coin, number of exchanges listing it, largest wallet share: long windows -->
        <Node type="load_template_data" name="bsc.cex.holders" exchange="all" class="other" out="Hh"/>
        <Node type="load_template_data" name="bsc.cex.venues" exchange="all" class="all" out="Ve"/>
        <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
        <Node type="rolling_zscore" in="Hh" window="480|720|1080" out="ZHo"/>
        <Node type="rolling_zscore" in="Ve" window="1620" out="ZVe"/>
        <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
        <Node type="universe" in="ZHo" universeId="MinCap20MVol2M_NF10" out="UHo"/>
        <Node type="csrank" in="UHo" out="RHo"/>
        <Node type="flip" in="RHo" out="FHo"/>
        <Node type="universe" in="ZVe" universeId="MinCap20MVol2M_NF10" out="UVe"/>
        <Node type="csrank" in="UVe" out="RVe"/>
        <Node type="flip" in="RVe" out="FVe"/>
        <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
        <Node type="csrank" in="UT" out="RT"/>
        <Node type="flip" in="RT" out="FT"/>
        <Node type="add" in="RHo,FVe" out="Ah1"/>
        <Node type="add" in="Ah1,RT" out="Ah"/>
        <!-- 4th leg: inventory piling onto one exchange (long) or spreading out (long), against its week -->
        <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
        <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
        <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
        <Node type="csrank" in="UC" out="RC"/>
        <Node type="flip" in="RC" out="FC"/>
        <Node type="add" in="Ah,RC" out="Ah4"/>
        <Node type="rolling_decay" in="Ah4" window="168|252|336" out="M"/>
        
            <Node type="add" in="M,M" out="M2"/>
        <Node type="add" in="FS,M2" out="A"/>
        <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
        <Node type="csznormalize" in="Au" out="alpha"/>
      </Nodes>
    </Mnp>
  </Combo>
```

## set_id 667 · bitmeta · af-bsc-flow-holding-4 select10 · set 6
- Title: robust_probe of idea 120 set 1: ZHo 480|720|1080 x holders decay 168|252|336, weight FS,M2
- Sentence: From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, long coins held by more non-hot exchange wallets on fewer exchanges
- Params: `{"ZHo.window": "1080", "M.window": "168"}`
- Pool corr: 0.254309509907684  ·  mine: 0.7019184973085631
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 0.38 | 0.02 | 4.09 | 172.19 | 8.84 | 0.65 | 22.0 | 22.0 |
| semiOS | 3.25 | 0.17 | 50.84 | 164.48 | 7.44 | 8.43 | 20.0 | 20.0 |
| Total | 2.29 | 0.12 | 35.3 | 167.04 | 8.84 | 5.84 | 21.0 | 21.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 0.38 | 0.02 | 4.26 | 172.15 | 8.84 | 0.68 |
| 2025 | 4.2 | 0.22 | 59.4 | 171.04 | 7.24 | 9.51 |
| 2026 | 1.91 | 0.1 | 42.25 | 157.93 | 7.44 | 7.33 |
| IS | 0.38 | 0.02 | 4.09 | 172.19 | 8.84 | 0.65 |
| semiOS | 3.25 | 0.17 | 50.84 | 164.48 | 7.44 | 8.43 |
| Total | 2.29 | 0.12 | 35.3 | 167.04 | 8.84 | 5.84 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: hot-wallet breadth over a day and 6 hours, crossvenue share -->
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
      <Node type="flip" in="s" out="FS"/>
      <!-- hot-holders part (candidate 618) -->
        <!-- exchange wallets holding the coin, number of exchanges listing it, largest wallet share: long windows -->
        <Node type="load_template_data" name="bsc.cex.holders" exchange="all" class="other" out="Hh"/>
        <Node type="load_template_data" name="bsc.cex.venues" exchange="all" class="all" out="Ve"/>
        <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
        <Node type="rolling_zscore" in="Hh" window="480|720|1080" out="ZHo"/>
        <Node type="rolling_zscore" in="Ve" window="1620" out="ZVe"/>
        <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
        <Node type="universe" in="ZHo" universeId="MinCap20MVol2M_NF10" out="UHo"/>
        <Node type="csrank" in="UHo" out="RHo"/>
        <Node type="flip" in="RHo" out="FHo"/>
        <Node type="universe" in="ZVe" universeId="MinCap20MVol2M_NF10" out="UVe"/>
        <Node type="csrank" in="UVe" out="RVe"/>
        <Node type="flip" in="RVe" out="FVe"/>
        <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
        <Node type="csrank" in="UT" out="RT"/>
        <Node type="flip" in="RT" out="FT"/>
        <Node type="add" in="RHo,FVe" out="Ah1"/>
        <Node type="add" in="Ah1,RT" out="Ah"/>
        <!-- 4th leg: inventory piling onto one exchange (long) or spreading out (long), against its week -->
        <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
        <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
        <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
        <Node type="csrank" in="UC" out="RC"/>
        <Node type="flip" in="RC" out="FC"/>
        <Node type="add" in="Ah,RC" out="Ah4"/>
        <Node type="rolling_decay" in="Ah4" window="168|252|336" out="M"/>
        
            <Node type="add" in="M,M" out="M2"/>
        <Node type="add" in="FS,M2" out="A"/>
        <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
        <Node type="csznormalize" in="Au" out="alpha"/>
      </Nodes>
    </Mnp>
  </Combo>
```

## set_id 668 · bitmeta · af-bsc-flow-holding-4 select10 · set 7
- Title: robust_probe of idea 120 set 1: ZHo 480|720|1080 x holders decay 168|252|336, weight FS,M2
- Sentence: From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, long coins held by more non-hot exchange wallets on fewer exchanges
- Params: `{"ZHo.window": "1080", "M.window": "252"}`
- Pool corr: 0.2381981347027395  ·  mine: 0.7614167877094538
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 0.19 | 0.01 | 1.69 | 170.66 | 10.33 | 0.27 | 21.0 | 21.0 |
| semiOS | 3.25 | 0.17 | 49.93 | 168.43 | 7.79 | 8.07 | 19.0 | 19.0 |
| Total | 2.29 | 0.12 | 33.88 | 169.16 | 10.33 | 5.48 | 19.0 | 20.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 0.19 | 0.01 | 1.82 | 170.61 | 10.33 | 0.29 |
| 2025 | 4.01 | 0.21 | 59.23 | 175.7 | 4.97 | 9.24 |
| 2026 | 1.91 | 0.1 | 40.59 | 161.18 | 7.29 | 6.9 |
| IS | 0.19 | 0.01 | 1.69 | 170.66 | 10.33 | 0.27 |
| semiOS | 3.25 | 0.17 | 49.93 | 168.43 | 7.79 | 8.07 |
| Total | 2.29 | 0.12 | 33.88 | 169.16 | 10.33 | 5.48 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: hot-wallet breadth over a day and 6 hours, crossvenue share -->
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
      <Node type="flip" in="s" out="FS"/>
      <!-- hot-holders part (candidate 618) -->
        <!-- exchange wallets holding the coin, number of exchanges listing it, largest wallet share: long windows -->
        <Node type="load_template_data" name="bsc.cex.holders" exchange="all" class="other" out="Hh"/>
        <Node type="load_template_data" name="bsc.cex.venues" exchange="all" class="all" out="Ve"/>
        <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
        <Node type="rolling_zscore" in="Hh" window="480|720|1080" out="ZHo"/>
        <Node type="rolling_zscore" in="Ve" window="1620" out="ZVe"/>
        <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
        <Node type="universe" in="ZHo" universeId="MinCap20MVol2M_NF10" out="UHo"/>
        <Node type="csrank" in="UHo" out="RHo"/>
        <Node type="flip" in="RHo" out="FHo"/>
        <Node type="universe" in="ZVe" universeId="MinCap20MVol2M_NF10" out="UVe"/>
        <Node type="csrank" in="UVe" out="RVe"/>
        <Node type="flip" in="RVe" out="FVe"/>
        <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
        <Node type="csrank" in="UT" out="RT"/>
        <Node type="flip" in="RT" out="FT"/>
        <Node type="add" in="RHo,FVe" out="Ah1"/>
        <Node type="add" in="Ah1,RT" out="Ah"/>
        <!-- 4th leg: inventory piling onto one exchange (long) or spreading out (long), against its week -->
        <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
        <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
        <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
        <Node type="csrank" in="UC" out="RC"/>
        <Node type="flip" in="RC" out="FC"/>
        <Node type="add" in="Ah,RC" out="Ah4"/>
        <Node type="rolling_decay" in="Ah4" window="168|252|336" out="M"/>
        
            <Node type="add" in="M,M" out="M2"/>
        <Node type="add" in="FS,M2" out="A"/>
        <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
        <Node type="csznormalize" in="Au" out="alpha"/>
      </Nodes>
    </Mnp>
  </Combo>
```

## set_id 669 · bitmeta · af-bsc-flow-holding-4 select10 · set 8
- Title: robust_probe of idea 120 set 1: ZHo 480|720|1080 x holders decay 168|252|336, weight FS,M2
- Sentence: From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, long coins held by more non-hot exchange wallets on fewer exchanges
- Params: `{"ZHo.window": "1080", "M.window": "336"}`
- Pool corr: 0.24651581270701833  ·  mine: 0.7156421656014273
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 0.38 | 0.02 | 4.95 | 174.71 | 9.94 | 0.78 | 20.0 | 20.0 |
| semiOS | 2.87 | 0.15 | 46.72 | 172.18 | 12.78 | 7.44 | 18.0 | 18.0 |
| Total | 2.1 | 0.11 | 32.89 | 173.01 | 12.78 | 5.23 | 18.0 | 19.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 0.38 | 0.02 | 5.32 | 174.65 | 9.94 | 0.83 |
| 2025 | 3.25 | 0.17 | 48.72 | 179.06 | 8.79 | 7.45 |
| 2026 | 2.1 | 0.11 | 44.64 | 165.32 | 6.87 | 7.4 |
| IS | 0.38 | 0.02 | 4.95 | 174.71 | 9.94 | 0.78 |
| semiOS | 2.87 | 0.15 | 46.72 | 172.18 | 12.78 | 7.44 |
| Total | 2.1 | 0.11 | 32.89 | 173.01 | 12.78 | 5.23 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- flow legs: hot-wallet breadth over a day and 6 hours, crossvenue share -->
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
      <Node type="flip" in="s" out="FS"/>
      <!-- hot-holders part (candidate 618) -->
        <!-- exchange wallets holding the coin, number of exchanges listing it, largest wallet share: long windows -->
        <Node type="load_template_data" name="bsc.cex.holders" exchange="all" class="other" out="Hh"/>
        <Node type="load_template_data" name="bsc.cex.venues" exchange="all" class="all" out="Ve"/>
        <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
        <Node type="rolling_zscore" in="Hh" window="480|720|1080" out="ZHo"/>
        <Node type="rolling_zscore" in="Ve" window="1620" out="ZVe"/>
        <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
        <Node type="universe" in="ZHo" universeId="MinCap20MVol2M_NF10" out="UHo"/>
        <Node type="csrank" in="UHo" out="RHo"/>
        <Node type="flip" in="RHo" out="FHo"/>
        <Node type="universe" in="ZVe" universeId="MinCap20MVol2M_NF10" out="UVe"/>
        <Node type="csrank" in="UVe" out="RVe"/>
        <Node type="flip" in="RVe" out="FVe"/>
        <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
        <Node type="csrank" in="UT" out="RT"/>
        <Node type="flip" in="RT" out="FT"/>
        <Node type="add" in="RHo,FVe" out="Ah1"/>
        <Node type="add" in="Ah1,RT" out="Ah"/>
        <!-- 4th leg: inventory piling onto one exchange (long) or spreading out (long), against its week -->
        <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
        <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
        <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
        <Node type="csrank" in="UC" out="RC"/>
        <Node type="flip" in="RC" out="FC"/>
        <Node type="add" in="Ah,RC" out="Ah4"/>
        <Node type="rolling_decay" in="Ah4" window="168|252|336" out="M"/>
        
            <Node type="add" in="M,M" out="M2"/>
        <Node type="add" in="FS,M2" out="A"/>
        <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
        <Node type="csznormalize" in="Au" out="alpha"/>
      </Nodes>
    </Mnp>
  </Combo>
```

## set_id 671 · bitmeta · af-bsc-flow-holding-4 select11 · set 1
- Title: robust_probe of idea 121 set 0: ZHo 480|720|1080 x holders decay 168|252|336, weight FS,M
- Sentence: From 2024, short bsc coins whose daily exchange flow is net deposits with broad depositing wallets, long coins held by more non-hot exchange wallets on fewer exchanges
- Params: `{"ZHo.window": "480", "M.window": "252"}`
- Pool corr: 0.2893471856138933  ·  mine: 0.757213528128164
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 0.57 | 0.03 | 8.91 | 72.69 | 9.2 | 3.36 | 15.0 | 15.0 |
| semiOS | 3.44 | 0.18 | 68.5 | 75.56 | 8.67 | 24.8 | 11.0 | 12.0 |
| Total | 2.67 | 0.14 | 48.49 | 74.57 | 9.2 | 17.6 | 12.0 | 13.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 0.57 | 0.03 | 8.52 | 72.59 | 9.2 | 3.22 |
| 2025 | 3.82 | 0.2 | 77.05 | 76.71 | 7.7 | 27.52 |
| 2026 | 2.67 | 0.14 | 59.9 | 74.41 | 8.67 | 22.05 |
| IS | 0.57 | 0.03 | 8.91 | 72.69 | 9.2 | 3.36 |
| semiOS | 3.44 | 0.18 | 68.5 | 75.56 | 8.67 | 24.8 |
| Total | 2.67 | 0.14 | 48.49 | 74.57 | 9.2 | 17.6 |

```xml
<Combo>
<Mnp moduleId="mnpStar" booksize="20e6">
  <Nodes>
    <!-- flow legs: share of a day's flow going into exchanges, and wallet breadth, both decayed 168h -->
    <Node type="load_template_data" name="bsc.cex.flow" side="net" scope="exchange" unit="shares" out="N"/>
    <Node type="load_template_data" name="bsc.cex.flow" side="gross" scope="exchange" unit="shares" out="G"/>
    <Node type="load_template_data" name="bsc.cex.wallets" side="in" exchange="all" class="all" out="Wi"/>
    <Node type="load_template_data" name="bsc.cex.wallets" side="out" exchange="all" class="all" out="Wo"/>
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
    <!-- hot-holders part (candidate 618) -->
        <!-- exchange wallets holding the coin, number of exchanges listing it, largest wallet share: long windows -->
        <Node type="load_template_data" name="bsc.cex.holders" exchange="all" class="other" out="Hh"/>
        <Node type="load_template_data" name="bsc.cex.venues" exchange="all" class="all" out="Ve"/>
        <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
        <Node type="rolling_zscore" in="Hh" window="480|720|1080" out="ZHo"/>
        <Node type="rolling_zscore" in="Ve" window="1620" out="ZVe"/>
        <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
        <Node type="universe" in="ZHo" universeId="MinCap20MVol2M_NF10" out="UHo"/>
        <Node type="csrank" in="UHo" out="RHo"/>
        <Node type="flip" in="RHo" out="FHo"/>
        <Node type="universe" in="ZVe" universeId="MinCap20MVol2M_NF10" out="UVe"/>
        <Node type="csrank" in="UVe" out="RVe"/>
        <Node type="flip" in="RVe" out="FVe"/>
        <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
        <Node type="csrank" in="UT" out="RT"/>
        <Node type="flip" in="RT" out="FT"/>
        <Node type="add" in="RHo,FVe" out="Ah1"/>
        <Node type="add" in="Ah1,RT" out="Ah"/>
        <!-- 4th leg: inventory piling onto one exchange (long) or spreading out (long), against its week -->
        <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
        <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
        <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
        <Node type="csrank" in="UC" out="RC"/>
        <Node type="flip" in="RC" out="FC"/>
        <Node type="add" in="Ah,RC" out="Ah4"/>
        <Node type="rolling_decay" in="Ah4" window="168|252|336" out="M"/>
        
            <Node type="add" in="M,M" out="M2"/>
        <Node type="add" in="FS,M" out="A"/>
        <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
        <Node type="csznormalize" in="Au" out="alpha"/>
      </Nodes>
    </Mnp>
  </Combo>
```

## set_id 672 · bitmeta · af-bsc-flow-holding-4 select11 · set 2
- Title: robust_probe of idea 121 set 0: ZHo 480|720|1080 x holders decay 168|252|336, weight FS,M
- Sentence: From 2024, short bsc coins whose daily exchange flow is net deposits with broad depositing wallets, long coins held by more non-hot exchange wallets on fewer exchanges
- Params: `{"ZHo.window": "480", "M.window": "336"}`
- Pool corr: 0.27314706165071223  ·  mine: 0.6656753910614194
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 0.38 | 0.02 | 6.45 | 75.31 | 8.5 | 2.35 | 13.0 | 13.0 |
| semiOS | 3.06 | 0.16 | 62.53 | 79.6 | 12.4 | 21.5 | 10.0 | 10.0 |
| Total | 2.29 | 0.12 | 43.73 | 78.13 | 12.4 | 15.08 | 11.0 | 11.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | 0.38 | 0.02 | 6.17 | 75.21 | 8.5 | 2.25 |
| 2025 | 3.25 | 0.17 | 68.96 | 80.71 | 12.4 | 23.41 |
| 2026 | 2.67 | 0.14 | 56.07 | 78.48 | 8.45 | 19.57 |
| IS | 0.38 | 0.02 | 6.45 | 75.31 | 8.5 | 2.35 |
| semiOS | 3.06 | 0.16 | 62.53 | 79.6 | 12.4 | 21.5 |
| Total | 2.29 | 0.12 | 43.73 | 78.13 | 12.4 | 15.08 |

```xml
<Combo>
<Mnp moduleId="mnpStar" booksize="20e6">
  <Nodes>
    <!-- flow legs: share of a day's flow going into exchanges, and wallet breadth, both decayed 168h -->
    <Node type="load_template_data" name="bsc.cex.flow" side="net" scope="exchange" unit="shares" out="N"/>
    <Node type="load_template_data" name="bsc.cex.flow" side="gross" scope="exchange" unit="shares" out="G"/>
    <Node type="load_template_data" name="bsc.cex.wallets" side="in" exchange="all" class="all" out="Wi"/>
    <Node type="load_template_data" name="bsc.cex.wallets" side="out" exchange="all" class="all" out="Wo"/>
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
    <!-- hot-holders part (candidate 618) -->
        <!-- exchange wallets holding the coin, number of exchanges listing it, largest wallet share: long windows -->
        <Node type="load_template_data" name="bsc.cex.holders" exchange="all" class="other" out="Hh"/>
        <Node type="load_template_data" name="bsc.cex.venues" exchange="all" class="all" out="Ve"/>
        <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
        <Node type="rolling_zscore" in="Hh" window="480|720|1080" out="ZHo"/>
        <Node type="rolling_zscore" in="Ve" window="1620" out="ZVe"/>
        <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
        <Node type="universe" in="ZHo" universeId="MinCap20MVol2M_NF10" out="UHo"/>
        <Node type="csrank" in="UHo" out="RHo"/>
        <Node type="flip" in="RHo" out="FHo"/>
        <Node type="universe" in="ZVe" universeId="MinCap20MVol2M_NF10" out="UVe"/>
        <Node type="csrank" in="UVe" out="RVe"/>
        <Node type="flip" in="RVe" out="FVe"/>
        <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
        <Node type="csrank" in="UT" out="RT"/>
        <Node type="flip" in="RT" out="FT"/>
        <Node type="add" in="RHo,FVe" out="Ah1"/>
        <Node type="add" in="Ah1,RT" out="Ah"/>
        <!-- 4th leg: inventory piling onto one exchange (long) or spreading out (long), against its week -->
        <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
        <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
        <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
        <Node type="csrank" in="UC" out="RC"/>
        <Node type="flip" in="RC" out="FC"/>
        <Node type="add" in="Ah,RC" out="Ah4"/>
        <Node type="rolling_decay" in="Ah4" window="168|252|336" out="M"/>
        
            <Node type="add" in="M,M" out="M2"/>
        <Node type="add" in="FS,M" out="A"/>
        <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
        <Node type="csznormalize" in="Au" out="alpha"/>
      </Nodes>
    </Mnp>
  </Combo>
```

## set_id 674 · bitmeta · af-bsc-flow-holding-4 select11 · set 4
- Title: robust_probe of idea 121 set 0: ZHo 480|720|1080 x holders decay 168|252|336, weight FS,M
- Sentence: From 2024, short bsc coins whose daily exchange flow is net deposits with broad depositing wallets, long coins held by more non-hot exchange wallets on fewer exchanges
- Params: `{"ZHo.window": "720", "M.window": "252"}`
- Pool corr: 0.30943207185138366  ·  mine: 1.0
- Custom start date: 20240101

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | -0.0 | -0.0 | -1.02 | 66.07 | 10.41 | -0.42 | 19.0 | 19.0 |
| semiOS | 3.25 | 0.17 | 59.16 | 69.25 | 8.0 | 23.39 | 16.0 | 16.0 |
| Total | 2.29 | 0.12 | 39.05 | 68.16 | 10.41 | 15.43 | 17.0 | 17.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2024 | -0.0 | -0.0 | -1.11 | 65.99 | 10.41 | -0.46 |
| 2025 | 3.82 | 0.2 | 65.14 | 69.77 | 8.0 | 25.58 |
| 2026 | 2.48 | 0.13 | 53.13 | 68.73 | 5.78 | 21.18 |
| IS | -0.0 | -0.0 | -1.02 | 66.07 | 10.41 | -0.42 |
| semiOS | 3.25 | 0.17 | 59.16 | 69.25 | 8.0 | 23.39 |
| Total | 2.29 | 0.12 | 39.05 | 68.16 | 10.41 | 15.43 |

```xml
<Combo>
<Mnp moduleId="mnpStar" booksize="20e6">
  <Nodes>
    <!-- flow legs: share of a day's flow going into exchanges, and wallet breadth, both decayed 168h -->
    <Node type="load_template_data" name="bsc.cex.flow" side="net" scope="exchange" unit="shares" out="N"/>
    <Node type="load_template_data" name="bsc.cex.flow" side="gross" scope="exchange" unit="shares" out="G"/>
    <Node type="load_template_data" name="bsc.cex.wallets" side="in" exchange="all" class="all" out="Wi"/>
    <Node type="load_template_data" name="bsc.cex.wallets" side="out" exchange="all" class="all" out="Wo"/>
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
    <!-- hot-holders part (candidate 618) -->
        <!-- exchange wallets holding the coin, number of exchanges listing it, largest wallet share: long windows -->
        <Node type="load_template_data" name="bsc.cex.holders" exchange="all" class="other" out="Hh"/>
        <Node type="load_template_data" name="bsc.cex.venues" exchange="all" class="all" out="Ve"/>
        <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
        <Node type="rolling_zscore" in="Hh" window="480|720|1080" out="ZHo"/>
        <Node type="rolling_zscore" in="Ve" window="1620" out="ZVe"/>
        <Node type="rolling_zscore" in="T" window="168" out="ZT"/>
        <Node type="universe" in="ZHo" universeId="MinCap20MVol2M_NF10" out="UHo"/>
        <Node type="csrank" in="UHo" out="RHo"/>
        <Node type="flip" in="RHo" out="FHo"/>
        <Node type="universe" in="ZVe" universeId="MinCap20MVol2M_NF10" out="UVe"/>
        <Node type="csrank" in="UVe" out="RVe"/>
        <Node type="flip" in="RVe" out="FVe"/>
        <Node type="universe" in="ZT" universeId="MinCap20MVol2M_NF10" out="UT"/>
        <Node type="csrank" in="UT" out="RT"/>
        <Node type="flip" in="RT" out="FT"/>
        <Node type="add" in="RHo,FVe" out="Ah1"/>
        <Node type="add" in="Ah1,RT" out="Ah"/>
        <!-- 4th leg: inventory piling onto one exchange (long) or spreading out (long), against its week -->
        <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
        <Node type="rolling_zscore" in="C" window="168" out="ZC"/>
        <Node type="universe" in="ZC" universeId="MinCap20MVol2M_NF10" out="UC"/>
        <Node type="csrank" in="UC" out="RC"/>
        <Node type="flip" in="RC" out="FC"/>
        <Node type="add" in="Ah,RC" out="Ah4"/>
        <Node type="rolling_decay" in="Ah4" window="168|252|336" out="M"/>
        
            <Node type="add" in="M,M" out="M2"/>
        <Node type="add" in="FS,M" out="A"/>
        <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
        <Node type="csznormalize" in="Au" out="alpha"/>
      </Nodes>
    </Mnp>
  </Combo>
```

## set_id 918 · bitmeta · af-eth-cex-flow-5 select2 · set 0
- Title: eth fast net deposit share on hot exchange wallets only + hot breadth 6h, short
- Sentence: Coins that hot exchange wallets on ethereum take in on balance over a few hours, received by more hot wallets than send them, are about to be sold; short them, long the coins being withdrawn.
- Params: `{"N.scope": "wallet", "rn.window": "2", "d.window": "16"}`
- Pool corr: 0.4677689841176657  ·  mine: 0.7720461927093232
- IR estimated from pnl curve: 0.2638

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.25 | 0.17 | 67.09 | 524.25 | 14.61 | 3.56 | 24.0 | 24.0 |
| semiOS | 6.88 | 0.36 | 51.96 | 494.64 | 6.68 | 2.92 | 52.0 | 49.0 |
| Total | 3.63 | 0.19 | 62.04 | 514.39 | 14.61 | 3.34 | 33.0 | 33.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.72 | 0.09 | 65.09 | 578.55 | 14.61 | 3.08 |
| 2022 | 3.44 | 0.18 | 49.73 | 537.29 | 7.29 | 2.54 |
| 2023 | 6.5 | 0.34 | 71.55 | 511.53 | 4.67 | 3.83 |
| 2024 | 4.2 | 0.22 | 81.98 | 469.62 | 7.38 | 4.78 |
| 2025 | 9.36 | 0.49 | 86.84 | 485.03 | 2.23 | 4.91 |
| 2026 | 1.72 | 0.09 | 17.03 | 504.3 | 6.68 | 0.93 |
| IS | 3.25 | 0.17 | 67.09 | 524.25 | 14.61 | 3.56 |
| semiOS | 6.88 | 0.36 | 51.96 | 494.64 | 6.68 | 2.92 |
| Total | 3.63 | 0.19 | 62.04 | 514.39 | 14.61 | 3.34 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- net share measured on hot wallets only (where selling happens), wallet or exchange scope -->
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="wallet|exchange" exchange="offshore" class="hot" out="N"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="G"/>
      <Node type="rolling_sum" in="N" window="2|4" out="rn"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="div" in="rn,rg" out="r"/>
      <Node type="rolling_decay" in="r" window="16|24" out="d"/>
      <Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
      <Node type="csrank" in="du" out="Nk"/>
      <Node type="add" in="Nk,Nk" out="N2"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="72" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="add" in="N2,Phk" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 922 · bitmeta · af-eth-cex-flow-5 select2 · set 4
- Title: eth fast net deposit share on hot exchange wallets only + hot breadth 6h, short
- Sentence: Coins that hot exchange wallets on ethereum take in on balance over a few hours, received by more hot wallets than send them, are about to be sold; short them, long the coins being withdrawn.
- Params: `{"N.scope": "exchange", "rn.window": "2", "d.window": "16"}`
- Pool corr: 0.4677626417021597  ·  mine: 0.772049837952206
- IR estimated from pnl curve: 0.2638

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.25 | 0.17 | 67.09 | 524.25 | 14.61 | 3.56 | 24.0 | 24.0 |
| semiOS | 6.88 | 0.36 | 51.95 | 494.65 | 6.68 | 2.92 | 52.0 | 49.0 |
| Total | 3.63 | 0.19 | 62.04 | 514.39 | 14.61 | 3.34 | 33.0 | 33.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.72 | 0.09 | 65.09 | 578.55 | 14.61 | 3.08 |
| 2022 | 3.44 | 0.18 | 49.73 | 537.29 | 7.29 | 2.54 |
| 2023 | 6.5 | 0.34 | 71.55 | 511.53 | 4.67 | 3.83 |
| 2024 | 4.2 | 0.22 | 81.98 | 469.62 | 7.38 | 4.78 |
| 2025 | 9.36 | 0.49 | 86.84 | 485.04 | 2.23 | 4.91 |
| 2026 | 1.72 | 0.09 | 17.03 | 504.3 | 6.68 | 0.93 |
| IS | 3.25 | 0.17 | 67.09 | 524.25 | 14.61 | 3.56 |
| semiOS | 6.88 | 0.36 | 51.95 | 494.65 | 6.68 | 2.92 |
| Total | 3.63 | 0.19 | 62.04 | 514.39 | 14.61 | 3.34 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- net share measured on hot wallets only (where selling happens), wallet or exchange scope -->
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="wallet|exchange" exchange="offshore" class="hot" out="N"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="G"/>
      <Node type="rolling_sum" in="N" window="2|4" out="rn"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="div" in="rn,rg" out="r"/>
      <Node type="rolling_decay" in="r" window="16|24" out="d"/>
      <Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
      <Node type="csrank" in="du" out="Nk"/>
      <Node type="add" in="Nk,Nk" out="N2"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="72" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="add" in="N2,Phk" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 970 · bitmeta · af-eth-flow-holding-2 select2 · set 0
- Title: eth hot-wallet fast net share x2 + hot breadth 6h + exchange inventory z, short
- Sentence: Coins that hot exchange wallets on ethereum take in on balance over a few hours, received by more hot wallets, while exchange inventory builds up against its month, are about to be sold; short them, long the rest.
- Params: `{"d.window": "12", "ZHh.window": "480"}`
- Pool corr: 0.4576452612160026  ·  mine: 0.9298686623488174

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.82 | 0.2 | 69.29 | 569.56 | 18.99 | 3.38 | 25.0 | 25.0 |
| semiOS | 7.83 | 0.41 | 66.89 | 542.45 | 5.89 | 3.4 | 52.0 | 50.0 |
| Total | 4.39 | 0.23 | 68.52 | 560.53 | 18.99 | 3.39 | 34.0 | 33.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.34 | 0.07 | 46.68 | 614.94 | 18.99 | 2.08 |
| 2022 | 4.78 | 0.25 | 68.25 | 581.61 | 7.29 | 3.21 |
| 2023 | 7.45 | 0.39 | 80.28 | 561.64 | 4.87 | 3.92 |
| 2024 | 4.59 | 0.24 | 82.18 | 520.05 | 7.32 | 4.33 |
| 2025 | 10.51 | 0.55 | 100.96 | 534.13 | 1.84 | 5.18 |
| 2026 | 2.87 | 0.15 | 32.76 | 550.81 | 5.89 | 1.63 |
| IS | 3.82 | 0.2 | 69.29 | 569.56 | 18.99 | 3.38 |
| semiOS | 7.83 | 0.41 | 66.89 | 542.45 | 5.89 | 3.4 |
| Total | 4.39 | 0.23 | 68.52 | 560.53 | 18.99 | 3.39 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- net share measured on hot wallets only (where selling happens), wallet or exchange scope -->
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="wallet" exchange="offshore" class="hot" out="N"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="G"/>
      <Node type="rolling_sum" in="N" window="2" out="rn"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="div" in="rn,rg" out="r"/>
      <Node type="rolling_decay" in="r" window="12|16" out="d"/>
      <Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
      <Node type="csrank" in="du" out="Nk"/>
      <Node type="add" in="Nk,Nk" out="N2"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="72" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <!-- holding leg from idea 164 (rank z(exchange holding, 720)); the sum is flipped: rising inventory is shorted -->
        <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
        <Node type="rolling_zscore" in="Hh" window="480|720" out="ZHh"/>
        <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
        <Node type="csrank" in="UHh" out="RHh"/>
        <Node type="add" in="N2,Phk" out="s2"/>
        <Node type="add" in="s2,RHh" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 971 · bitmeta · af-eth-flow-holding-2 select2 · set 1
- Title: eth hot-wallet fast net share x2 + hot breadth 6h + exchange inventory z, short
- Sentence: Coins that hot exchange wallets on ethereum take in on balance over a few hours, received by more hot wallets, while exchange inventory builds up against its month, are about to be sold; short them, long the rest.
- Params: `{"d.window": "12", "ZHh.window": "720"}`
- Pool corr: 0.4504006668116483  ·  mine: 0.9258609299919618

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.82 | 0.2 | 66.88 | 567.07 | 19.65 | 3.29 | 25.0 | 25.0 |
| semiOS | 7.83 | 0.41 | 66.96 | 539.88 | 5.27 | 3.42 | 52.0 | 50.0 |
| Total | 4.59 | 0.24 | 66.93 | 558.01 | 19.65 | 3.33 | 34.0 | 33.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.34 | 0.07 | 37.96 | 609.67 | 19.65 | 1.71 |
| 2022 | 4.78 | 0.25 | 67.94 | 580.43 | 7.14 | 3.21 |
| 2023 | 7.26 | 0.38 | 79.76 | 560.17 | 4.88 | 3.9 |
| 2024 | 4.59 | 0.24 | 82.05 | 517.98 | 7.32 | 4.34 |
| 2025 | 10.32 | 0.54 | 100.61 | 532.12 | 1.68 | 5.18 |
| 2026 | 2.87 | 0.15 | 33.24 | 547.68 | 5.27 | 1.66 |
| IS | 3.82 | 0.2 | 66.88 | 567.07 | 19.65 | 3.29 |
| semiOS | 7.83 | 0.41 | 66.96 | 539.88 | 5.27 | 3.42 |
| Total | 4.59 | 0.24 | 66.93 | 558.01 | 19.65 | 3.33 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- net share measured on hot wallets only (where selling happens), wallet or exchange scope -->
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="wallet" exchange="offshore" class="hot" out="N"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="G"/>
      <Node type="rolling_sum" in="N" window="2" out="rn"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="div" in="rn,rg" out="r"/>
      <Node type="rolling_decay" in="r" window="12|16" out="d"/>
      <Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
      <Node type="csrank" in="du" out="Nk"/>
      <Node type="add" in="Nk,Nk" out="N2"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="72" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <!-- holding leg from idea 164 (rank z(exchange holding, 720)); the sum is flipped: rising inventory is shorted -->
        <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
        <Node type="rolling_zscore" in="Hh" window="480|720" out="ZHh"/>
        <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
        <Node type="csrank" in="UHh" out="RHh"/>
        <Node type="add" in="N2,Phk" out="s2"/>
        <Node type="add" in="s2,RHh" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 972 · bitmeta · af-eth-flow-holding-2 select2 · set 2
- Title: eth hot-wallet fast net share x2 + hot breadth 6h + exchange inventory z, short
- Sentence: Coins that hot exchange wallets on ethereum take in on balance over a few hours, received by more hot wallets, while exchange inventory builds up against its month, are about to be sold; short them, long the rest.
- Params: `{"d.window": "16", "ZHh.window": "480"}`
- Pool corr: 0.47373921208988684  ·  mine: 0.9505185206438402

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.63 | 0.19 | 69.06 | 493.18 | 12.26 | 3.89 | 25.0 | 24.0 |
| semiOS | 7.26 | 0.38 | 58.78 | 469.38 | 6.8 | 3.47 | 51.0 | 50.0 |
| Total | 4.01 | 0.21 | 65.69 | 485.25 | 12.26 | 3.76 | 33.0 | 33.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.72 | 0.09 | 56.39 | 539.34 | 12.26 | 2.86 |
| 2022 | 4.39 | 0.23 | 64.02 | 504.19 | 6.84 | 3.48 |
| 2023 | 6.88 | 0.36 | 75.31 | 485.19 | 4.4 | 4.25 |
| 2024 | 4.2 | 0.22 | 80.86 | 444.02 | 8.44 | 4.99 |
| 2025 | 9.93 | 0.52 | 93.96 | 459.84 | 2.03 | 5.6 |
| 2026 | 2.1 | 0.11 | 23.58 | 478.95 | 6.8 | 1.35 |
| IS | 3.63 | 0.19 | 69.06 | 493.18 | 12.26 | 3.89 |
| semiOS | 7.26 | 0.38 | 58.78 | 469.38 | 6.8 | 3.47 |
| Total | 4.01 | 0.21 | 65.69 | 485.25 | 12.26 | 3.76 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- net share measured on hot wallets only (where selling happens), wallet or exchange scope -->
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="wallet" exchange="offshore" class="hot" out="N"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="G"/>
      <Node type="rolling_sum" in="N" window="2" out="rn"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="div" in="rn,rg" out="r"/>
      <Node type="rolling_decay" in="r" window="12|16" out="d"/>
      <Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
      <Node type="csrank" in="du" out="Nk"/>
      <Node type="add" in="Nk,Nk" out="N2"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="72" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <!-- holding leg from idea 164 (rank z(exchange holding, 720)); the sum is flipped: rising inventory is shorted -->
        <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
        <Node type="rolling_zscore" in="Hh" window="480|720" out="ZHh"/>
        <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
        <Node type="csrank" in="UHh" out="RHh"/>
        <Node type="add" in="N2,Phk" out="s2"/>
        <Node type="add" in="s2,RHh" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 973 · bitmeta · af-eth-flow-holding-2 select2 · set 3
- Title: eth hot-wallet fast net share x2 + hot breadth 6h + exchange inventory z, short
- Sentence: Coins that hot exchange wallets on ethereum take in on balance over a few hours, received by more hot wallets, while exchange inventory builds up against its month, are about to be sold; short them, long the rest.
- Params: `{"d.window": "16", "ZHh.window": "720"}`
- Pool corr: 0.46305224624770885  ·  mine: 0.947413633876528

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.82 | 0.2 | 68.82 | 490.32 | 11.6 | 3.9 | 25.0 | 25.0 |
| semiOS | 7.26 | 0.38 | 58.86 | 466.52 | 6.02 | 3.5 | 51.0 | 50.0 |
| Total | 4.2 | 0.22 | 65.55 | 482.39 | 11.6 | 3.77 | 33.0 | 33.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.72 | 0.09 | 54.4 | 533.74 | 11.6 | 2.79 |
| 2022 | 4.39 | 0.23 | 63.56 | 502.51 | 6.73 | 3.47 |
| 2023 | 6.69 | 0.35 | 74.74 | 483.15 | 4.39 | 4.24 |
| 2024 | 4.39 | 0.23 | 82.93 | 441.84 | 7.38 | 5.14 |
| 2025 | 9.74 | 0.51 | 93.57 | 457.54 | 1.92 | 5.6 |
| 2026 | 2.1 | 0.11 | 24.12 | 475.54 | 6.02 | 1.39 |
| IS | 3.82 | 0.2 | 68.82 | 490.32 | 11.6 | 3.9 |
| semiOS | 7.26 | 0.38 | 58.86 | 466.52 | 6.02 | 3.5 |
| Total | 4.2 | 0.22 | 65.55 | 482.39 | 11.6 | 3.77 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- net share measured on hot wallets only (where selling happens), wallet or exchange scope -->
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="wallet" exchange="offshore" class="hot" out="N"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="G"/>
      <Node type="rolling_sum" in="N" window="2" out="rn"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="div" in="rn,rg" out="r"/>
      <Node type="rolling_decay" in="r" window="12|16" out="d"/>
      <Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
      <Node type="csrank" in="du" out="Nk"/>
      <Node type="add" in="Nk,Nk" out="N2"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="72" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <!-- holding leg from idea 164 (rank z(exchange holding, 720)); the sum is flipped: rising inventory is shorted -->
        <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
        <Node type="rolling_zscore" in="Hh" window="480|720" out="ZHh"/>
        <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
        <Node type="csrank" in="UHh" out="RHh"/>
        <Node type="add" in="N2,Phk" out="s2"/>
        <Node type="add" in="s2,RHh" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1020 · bitmeta · af-eth-flow-holding-3 select2 · set 1
- Title: eth largest-deposit share x2 + hot breadth 6h + exchange inventory z, short (no net-share leg)
- Sentence: A coin whose largest moves into ethereum exchanges outweigh its largest withdrawals, received by more hot wallets while exchange inventory builds, is being lined up for sale; short it, long the rest.
- Params: `{"Ly.window": "8", "ZHh.window": "720"}`
- Pool corr: 0.4968674488740166  ·  mine: 0.893364174059731

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.63 | 0.19 | 75.44 | 680.4 | 14.21 | 3.07 | 26.0 | 26.0 |
| semiOS | 6.11 | 0.32 | 53.12 | 646.26 | 9.51 | 2.26 | 53.0 | 53.0 |
| Total | 4.01 | 0.21 | 67.98 | 669.01 | 14.21 | 2.8 | 35.0 | 35.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.1 | 0.11 | 84.05 | 677.77 | 14.21 | 3.4 |
| 2022 | 3.44 | 0.18 | 50.4 | 706.36 | 5.64 | 1.95 |
| 2023 | 6.11 | 0.32 | 68.18 | 697.02 | 4.59 | 2.68 |
| 2024 | 6.11 | 0.32 | 99.06 | 640.33 | 4.08 | 4.24 |
| 2025 | 8.6 | 0.45 | 74.64 | 645.16 | 3.15 | 3.17 |
| 2026 | 2.29 | 0.12 | 31.58 | 647.42 | 9.51 | 1.34 |
| IS | 3.63 | 0.19 | 75.44 | 680.4 | 14.21 | 3.07 |
| semiOS | 6.11 | 0.32 | 53.12 | 646.26 | 9.51 | 2.26 |
| Total | 4.01 | 0.21 | 67.98 | 669.01 | 14.21 | 2.8 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- built without the net-share leg that 918 rests on, to find an alpha with low corr to it -->
      <Node type="load_template_data" name="eth.cex.largest" side="in" unit="shares" class="all" out="Li"/>
      <Node type="load_template_data" name="eth.cex.largest" side="out" unit="shares" class="hot" out="Lo"/>
      <Node type="flip" in="Lo" out="Ln"/>
      <Node type="add" in="Li,Ln" out="Ld"/>
      <Node type="add" in="Li,Lo" out="Lt"/>
      <Node type="rolling_sum" in="Ld" window="4" out="Lsd"/>
      <Node type="rolling_sum" in="Lt" window="4" out="Lst"/>
      <Node type="div" in="Lsd,Lst" out="Lr"/>
      <Node type="rolling_decay" in="Lr" window="8|12" out="Ly"/>
      <Node type="universe" in="Ly" universeId="MinCap20MVol2M_NF10" out="Lu"/>
      <Node type="csrank" in="Lu" out="Lk"/>
      <Node type="add" in="Lk,Lk" out="L2"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="24" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <!-- holding leg (as in idea 167): rank z(exchange holding); the sum is flipped -->
        <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
        <Node type="rolling_zscore" in="Hh" window="480|720" out="ZHh"/>
        <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
        <Node type="csrank" in="UHh" out="RHh"/>
        <Node type="add" in="L2,Phk" out="s2"/>
        <Node type="add" in="s2,RHh" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1023 · bitmeta · af-eth-flow-holding-4 select2 · set 0
- Title: eth deposits share and withdrawals share ranked apart + hot breadth + exchange inventory, short
- Sentence: Coins sent to ethereum exchanges in the last hours, coins not being withdrawn, received by more hot wallets while exchange inventory builds, are about to be sold; short them, long the rest.
- Params: `{"di.window": "12", "s.in": "s2,RHh"}`
- Pool corr: 0.44708486557445754  ·  mine: 0.8225330841516889

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 4.01 | 0.21 | 81.74 | 510.09 | 11.86 | 4.41 | 26.0 | 26.0 |
| semiOS | 7.07 | 0.37 | 58.39 | 470.88 | 11.99 | 3.42 | 55.0 | 54.0 |
| Total | 4.39 | 0.23 | 74.05 | 497.03 | 11.99 | 4.08 | 36.0 | 35.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.48 | 0.13 | 90.81 | 554.33 | 11.86 | 4.49 |
| 2022 | 4.78 | 0.25 | 69.99 | 522.49 | 6.38 | 3.67 |
| 2023 | 7.45 | 0.39 | 79.98 | 507.03 | 3.66 | 4.32 |
| 2024 | 4.78 | 0.25 | 86.77 | 456.52 | 7.83 | 5.21 |
| 2025 | 10.89 | 0.57 | 96.1 | 467.3 | 1.49 | 5.63 |
| 2026 | 1.53 | 0.08 | 20.65 | 474.49 | 11.99 | 1.19 |
| IS | 4.01 | 0.21 | 81.74 | 510.09 | 11.86 | 4.41 |
| semiOS | 7.07 | 0.37 | 58.39 | 470.88 | 11.99 | 3.42 |
| Total | 4.39 | 0.23 | 74.05 | 497.03 | 11.99 | 4.08 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- deposits share and withdrawals share ranked separately (each alone has pnl corr 0.23-0.26 with 918; their net form has 0.93) -->
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="G"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="offshore" class="all" out="Fi"/>
      <Node type="rolling_sum" in="Fi" window="2" out="rfi"/>
      <Node type="div" in="rfi,rg" out="ri"/>
      <Node type="rolling_decay" in="ri" window="12|24" out="di"/>
      <Node type="universe" in="di" universeId="MinCap20MVol2M_NF10" out="ui"/>
      <Node type="csrank" in="ui" out="Ik"/>
      <Node type="load_template_data" name="eth.cex.flow" side="out" unit="shares" scope="exchange" exchange="offshore" class="all" out="Fo"/>
      <Node type="rolling_sum" in="Fo" window="2" out="rfo"/>
      <Node type="div" in="rfo,rg" out="ro"/>
      <Node type="rolling_decay" in="ro" window="12" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="uo"/>
      <Node type="csrank" in="uo" out="Ok"/>
      <Node type="flip" in="Ok" out="Of"/>
      <!-- hot breadth 6h -->
      <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="24" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <!-- exchange inventory z -->
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="Ik,Of" out="f"/>
      <Node type="add" in="f,Phk" out="s2"/>
      <Node type="add" in="s2,RHh|s2,Phk" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1082 · bitmeta · af-eth-flow-holding-5 select10 · set 1
- Title: eth third family (set 1076) with Binance deposits weighted x2 or + hot deposits, for 2026
- Sentence: Coins pulled out of ethereum exchanges by many venues, deposited to Korean exchanges where retail buys them, while total exchange inventory falls, are in demand; long them, short the rest.
- Params: `{"db.window": "8", "A.in": "A1,IbIh"}`
- Pool corr: 0.4922605851868318  ·  mine: 0.9648180216359039

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 4.2 | 0.22 | 79.0 | 529.06 | 14.2 | 4.13 | 26.0 | 26.0 |
| semiOS | 7.07 | 0.37 | 54.08 | 496.87 | 10.63 | 2.99 | 56.0 | 54.0 |
| Total | 4.59 | 0.24 | 70.74 | 518.35 | 14.2 | 3.75 | 36.0 | 35.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.29 | 0.12 | 74.8 | 568.03 | 14.2 | 3.61 |
| 2022 | 4.78 | 0.25 | 66.94 | 544.18 | 6.74 | 3.37 |
| 2023 | 7.45 | 0.39 | 82.88 | 522.92 | 3.07 | 4.34 |
| 2024 | 4.59 | 0.24 | 91.67 | 481.19 | 7.46 | 5.22 |
| 2025 | 10.13 | 0.53 | 87.74 | 495.03 | 1.66 | 4.86 |
| 2026 | 1.72 | 0.09 | 20.41 | 498.76 | 10.63 | 1.12 |
| IS | 4.2 | 0.22 | 79.0 | 529.06 | 14.2 | 4.13 |
| semiOS | 7.07 | 0.37 | 54.08 | 496.87 | 10.63 | 2.99 |
| Total | 4.59 | 0.24 | 70.74 | 518.35 | 14.2 | 3.75 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- withdrawals legs (idea 179 set 0, pnl corr ~0.26 with 918) -->
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="G"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="rolling_sum" in="G" window="168" out="rg168"/>
      <Node type="load_template_data" name="eth.cex.flow" side="out" unit="shares" scope="exchange" exchange="offshore" class="all" out="Fo"/>
      <Node type="rolling_sum" in="Fo" window="2" out="rfo"/>
      <Node type="div" in="rfo,rg" out="ro"/>
      <Node type="rolling_decay" in="ro" window="12" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="uo"/>
      <Node type="csrank" in="uo" out="O1"/>
      <Node type="rolling_sum" in="Fo" window="24" out="rfo24"/>
      <Node type="div" in="rfo24,rg168" out="ro24"/>
      <Node type="rolling_decay" in="ro24" window="48" out="do24"/>
      <Node type="universe" in="do24" universeId="MinCap20MVol2M_NF10" out="uo24"/>
      <Node type="csrank" in="uo24" out="O2"/>
      <Node type="load_template_data" name="eth.cex.exchanges" side="out" out="Eo"/>
      <Node type="load_template_data" name="eth.cex.exchanges" side="in" out="Ei"/>
      <Node type="add" in="Eo,Ei" out="Et"/>
      <Node type="rolling_sum" in="Eo" window="24" out="Eso"/>
      <Node type="rolling_sum" in="Et" window="24" out="Est"/>
      <Node type="div" in="Eso,Est" out="Er"/>
      <Node type="rolling_decay" in="Er" window="48" out="Ey"/>
      <Node type="universe" in="Ey" universeId="MinCap20MVol2M_NF10" out="Eu"/>
      <Node type="csrank" in="Eu" out="Ek"/>
      <!-- Korean venues: net deposits there go with rising prices (idea 178 korea, flipped, was sharpe -1.5) -->
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" out="Kn"/>
      <Node type="rolling_sum" in="Kn" window="2" out="rkn"/>
      <Node type="div" in="rkn,rg" out="kr"/>
      <Node type="rolling_decay" in="kr" window="12" out="kd"/>
      <Node type="universe" in="kd" universeId="MinCap20MVol2M_NF10" out="ku"/>
      <Node type="csrank" in="ku" out="Kk"/>
      <!-- exchange inventory z, falling is good -->
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="flip" in="RHh" out="FHh"/>
      <Node type="add" in="O1,O2" out="a1"/>
      <Node type="add" in="a1,Ek" out="a2"/>
      <Node type="add" in="a2,Kk" out="a3"/>
      <Node type="add" in="a3,FHh" out="A0"/>
        <!-- extra legs, both shorted: deposits share 2h (pnl corr 0.23 with 918) and hot breadth 6h -->
        <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="offshore" class="all" out="Fi"/>
        <Node type="rolling_sum" in="Fi" window="2" out="rfi"/>
        <Node type="div" in="rfi,rg" out="ri"/>
        <Node type="rolling_decay" in="ri" window="12" out="di"/>
        <Node type="universe" in="di" universeId="MinCap20MVol2M_NF10" out="ui"/>
        <Node type="csrank" in="ui" out="Ik"/>
        <Node type="flip" in="Ik" out="If"/>
        <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
        <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
        <Node type="flip" in="Ho" out="Hn"/>
        <Node type="add" in="Hi,Hn" out="Hd"/>
        <Node type="add" in="Hi,Ho" out="Ht"/>
        <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
        <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
        <Node type="div" in="Phsd,Phst" out="Phr"/>
        <Node type="rolling_decay" in="Phr" window="24" out="Phy"/>
        <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
        <Node type="csrank" in="Phu" out="Phk"/>
        <Node type="flip" in="Phk" out="Pf"/>
        <Node type="add" in="If,Pf" out="IP"/>
        <Node type="add" in="A0,Pf" out="A1"/>
        <!-- deposits share on hot offshore wallets or on Binance only: the all-wallet offshore version kills 2026 (IR 0.0) -->
        <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="offshore" class="hot" out="Fh"/>
        <Node type="rolling_sum" in="Fh" window="2" out="rfh"/>
        <Node type="div" in="rfh,rg" out="rh"/>
        <Node type="rolling_decay" in="rh" window="12" out="dh"/>
        <Node type="universe" in="dh" universeId="MinCap20MVol2M_NF10" out="uh"/>
        <Node type="csrank" in="uh" out="Ih"/>
        <Node type="flip" in="Ih" out="Ihf"/>
        <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
        <Node type="rolling_sum" in="Fb" window="2" out="rfb"/>
        <Node type="div" in="rfb,rg" out="rb"/>
        <Node type="rolling_decay" in="rb" window="8|12" out="db"/>
        <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
        <Node type="csrank" in="ub" out="Ib"/>
        <Node type="flip" in="Ib" out="Ibf"/>
        <Node type="add" in="Ibf,Ibf" out="Ib2"/>
        <Node type="add" in="Ibf,Ihf" out="IbIh"/>
        <!-- Binance deposits carry 2026 (they lifted 2026 IR from -0.01 to 0.05): weight them up -->
        <Node type="add" in="A1,Ib2|A1,IbIh" out="A"/>
      <Node type="rolling_decay" in="A" window="1" out="Ad"/>
      <Node type="universe" in="Ad" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1084 · bitmeta · af-eth-flow-holding-5 select10 · set 3
- Title: eth third family (set 1076) with Binance deposits weighted x2 or + hot deposits, for 2026
- Sentence: Coins pulled out of ethereum exchanges by many venues, deposited to Korean exchanges where retail buys them, while total exchange inventory falls, are in demand; long them, short the rest.
- Params: `{"db.window": "12", "A.in": "A1,IbIh"}`
- Pool corr: 0.49411354870658786  ·  mine: 0.9639142665249602

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 4.2 | 0.22 | 78.28 | 500.83 | 16.42 | 4.33 | 26.0 | 26.0 |
| semiOS | 6.69 | 0.35 | 51.64 | 470.4 | 11.01 | 3.02 | 55.0 | 54.0 |
| Total | 4.39 | 0.23 | 69.45 | 490.71 | 16.42 | 3.89 | 36.0 | 35.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.29 | 0.12 | 74.37 | 540.91 | 16.42 | 3.77 |
| 2022 | 4.78 | 0.25 | 67.57 | 514.98 | 6.46 | 3.59 |
| 2023 | 7.26 | 0.38 | 80.77 | 494.15 | 3.05 | 4.48 |
| 2024 | 4.78 | 0.25 | 90.72 | 453.36 | 7.46 | 5.48 |
| 2025 | 9.74 | 0.51 | 84.62 | 467.62 | 1.75 | 4.96 |
| 2026 | 1.72 | 0.09 | 18.66 | 473.23 | 11.01 | 1.08 |
| IS | 4.2 | 0.22 | 78.28 | 500.83 | 16.42 | 4.33 |
| semiOS | 6.69 | 0.35 | 51.64 | 470.4 | 11.01 | 3.02 |
| Total | 4.39 | 0.23 | 69.45 | 490.71 | 16.42 | 3.89 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- withdrawals legs (idea 179 set 0, pnl corr ~0.26 with 918) -->
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="G"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="rolling_sum" in="G" window="168" out="rg168"/>
      <Node type="load_template_data" name="eth.cex.flow" side="out" unit="shares" scope="exchange" exchange="offshore" class="all" out="Fo"/>
      <Node type="rolling_sum" in="Fo" window="2" out="rfo"/>
      <Node type="div" in="rfo,rg" out="ro"/>
      <Node type="rolling_decay" in="ro" window="12" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="uo"/>
      <Node type="csrank" in="uo" out="O1"/>
      <Node type="rolling_sum" in="Fo" window="24" out="rfo24"/>
      <Node type="div" in="rfo24,rg168" out="ro24"/>
      <Node type="rolling_decay" in="ro24" window="48" out="do24"/>
      <Node type="universe" in="do24" universeId="MinCap20MVol2M_NF10" out="uo24"/>
      <Node type="csrank" in="uo24" out="O2"/>
      <Node type="load_template_data" name="eth.cex.exchanges" side="out" out="Eo"/>
      <Node type="load_template_data" name="eth.cex.exchanges" side="in" out="Ei"/>
      <Node type="add" in="Eo,Ei" out="Et"/>
      <Node type="rolling_sum" in="Eo" window="24" out="Eso"/>
      <Node type="rolling_sum" in="Et" window="24" out="Est"/>
      <Node type="div" in="Eso,Est" out="Er"/>
      <Node type="rolling_decay" in="Er" window="48" out="Ey"/>
      <Node type="universe" in="Ey" universeId="MinCap20MVol2M_NF10" out="Eu"/>
      <Node type="csrank" in="Eu" out="Ek"/>
      <!-- Korean venues: net deposits there go with rising prices (idea 178 korea, flipped, was sharpe -1.5) -->
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" out="Kn"/>
      <Node type="rolling_sum" in="Kn" window="2" out="rkn"/>
      <Node type="div" in="rkn,rg" out="kr"/>
      <Node type="rolling_decay" in="kr" window="12" out="kd"/>
      <Node type="universe" in="kd" universeId="MinCap20MVol2M_NF10" out="ku"/>
      <Node type="csrank" in="ku" out="Kk"/>
      <!-- exchange inventory z, falling is good -->
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="flip" in="RHh" out="FHh"/>
      <Node type="add" in="O1,O2" out="a1"/>
      <Node type="add" in="a1,Ek" out="a2"/>
      <Node type="add" in="a2,Kk" out="a3"/>
      <Node type="add" in="a3,FHh" out="A0"/>
        <!-- extra legs, both shorted: deposits share 2h (pnl corr 0.23 with 918) and hot breadth 6h -->
        <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="offshore" class="all" out="Fi"/>
        <Node type="rolling_sum" in="Fi" window="2" out="rfi"/>
        <Node type="div" in="rfi,rg" out="ri"/>
        <Node type="rolling_decay" in="ri" window="12" out="di"/>
        <Node type="universe" in="di" universeId="MinCap20MVol2M_NF10" out="ui"/>
        <Node type="csrank" in="ui" out="Ik"/>
        <Node type="flip" in="Ik" out="If"/>
        <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
        <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
        <Node type="flip" in="Ho" out="Hn"/>
        <Node type="add" in="Hi,Hn" out="Hd"/>
        <Node type="add" in="Hi,Ho" out="Ht"/>
        <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
        <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
        <Node type="div" in="Phsd,Phst" out="Phr"/>
        <Node type="rolling_decay" in="Phr" window="24" out="Phy"/>
        <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
        <Node type="csrank" in="Phu" out="Phk"/>
        <Node type="flip" in="Phk" out="Pf"/>
        <Node type="add" in="If,Pf" out="IP"/>
        <Node type="add" in="A0,Pf" out="A1"/>
        <!-- deposits share on hot offshore wallets or on Binance only: the all-wallet offshore version kills 2026 (IR 0.0) -->
        <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="offshore" class="hot" out="Fh"/>
        <Node type="rolling_sum" in="Fh" window="2" out="rfh"/>
        <Node type="div" in="rfh,rg" out="rh"/>
        <Node type="rolling_decay" in="rh" window="12" out="dh"/>
        <Node type="universe" in="dh" universeId="MinCap20MVol2M_NF10" out="uh"/>
        <Node type="csrank" in="uh" out="Ih"/>
        <Node type="flip" in="Ih" out="Ihf"/>
        <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
        <Node type="rolling_sum" in="Fb" window="2" out="rfb"/>
        <Node type="div" in="rfb,rg" out="rb"/>
        <Node type="rolling_decay" in="rb" window="8|12" out="db"/>
        <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
        <Node type="csrank" in="ub" out="Ib"/>
        <Node type="flip" in="Ib" out="Ibf"/>
        <Node type="add" in="Ibf,Ibf" out="Ib2"/>
        <Node type="add" in="Ibf,Ihf" out="IbIh"/>
        <!-- Binance deposits carry 2026 (they lifted 2026 IR from -0.01 to 0.05): weight them up -->
        <Node type="add" in="A1,Ib2|A1,IbIh" out="A"/>
      <Node type="rolling_decay" in="A" window="1" out="Ad"/>
      <Node type="universe" in="Ad" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1085 · bitmeta · af-eth-flow-holding-5 select11 · set 0
- Title: eth third family (set 1076, pnl corr 0.68 with 918) with a faster Binance deposits leg, for 2026 IR
- Sentence: Coins pulled out of ethereum exchanges by many venues, deposited to Korean exchanges where retail buys them, while total exchange inventory falls, are in demand; long them, short the rest.
- Params: `{"rfb.window": "1", "db.window": "6"}`
- Pool corr: 0.4896887070189505  ·  mine: 0.9774265286087759

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 4.39 | 0.23 | 86.78 | 544.19 | 9.0 | 4.38 | 26.0 | 26.0 |
| semiOS | 6.5 | 0.34 | 49.06 | 506.79 | 9.99 | 2.66 | 55.0 | 54.0 |
| Total | 4.59 | 0.24 | 74.27 | 531.74 | 9.99 | 3.8 | 36.0 | 36.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.63 | 0.19 | 115.32 | 587.92 | 9.0 | 5.37 |
| 2022 | 4.2 | 0.22 | 61.74 | 563.15 | 7.04 | 3.0 |
| 2023 | 7.07 | 0.37 | 76.94 | 531.91 | 3.24 | 3.96 |
| 2024 | 4.78 | 0.25 | 93.52 | 493.84 | 7.29 | 5.19 |
| 2025 | 8.98 | 0.47 | 79.18 | 506.04 | 1.4 | 4.29 |
| 2026 | 1.72 | 0.09 | 18.94 | 507.59 | 9.99 | 1.02 |
| IS | 4.39 | 0.23 | 86.78 | 544.19 | 9.0 | 4.38 |
| semiOS | 6.5 | 0.34 | 49.06 | 506.79 | 9.99 | 2.66 |
| Total | 4.59 | 0.24 | 74.27 | 531.74 | 9.99 | 3.8 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- withdrawals legs (idea 179 set 0, pnl corr ~0.26 with 918) -->
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="G"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="rolling_sum" in="G" window="168" out="rg168"/>
      <Node type="load_template_data" name="eth.cex.flow" side="out" unit="shares" scope="exchange" exchange="offshore" class="all" out="Fo"/>
      <Node type="rolling_sum" in="Fo" window="2" out="rfo"/>
      <Node type="div" in="rfo,rg" out="ro"/>
      <Node type="rolling_decay" in="ro" window="12" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="uo"/>
      <Node type="csrank" in="uo" out="O1"/>
      <Node type="rolling_sum" in="Fo" window="24" out="rfo24"/>
      <Node type="div" in="rfo24,rg168" out="ro24"/>
      <Node type="rolling_decay" in="ro24" window="48" out="do24"/>
      <Node type="universe" in="do24" universeId="MinCap20MVol2M_NF10" out="uo24"/>
      <Node type="csrank" in="uo24" out="O2"/>
      <Node type="load_template_data" name="eth.cex.exchanges" side="out" out="Eo"/>
      <Node type="load_template_data" name="eth.cex.exchanges" side="in" out="Ei"/>
      <Node type="add" in="Eo,Ei" out="Et"/>
      <Node type="rolling_sum" in="Eo" window="24" out="Eso"/>
      <Node type="rolling_sum" in="Et" window="24" out="Est"/>
      <Node type="div" in="Eso,Est" out="Er"/>
      <Node type="rolling_decay" in="Er" window="48" out="Ey"/>
      <Node type="universe" in="Ey" universeId="MinCap20MVol2M_NF10" out="Eu"/>
      <Node type="csrank" in="Eu" out="Ek"/>
      <!-- Korean venues: net deposits there go with rising prices (idea 178 korea, flipped, was sharpe -1.5) -->
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" out="Kn"/>
      <Node type="rolling_sum" in="Kn" window="2" out="rkn"/>
      <Node type="div" in="rkn,rg" out="kr"/>
      <Node type="rolling_decay" in="kr" window="12" out="kd"/>
      <Node type="universe" in="kd" universeId="MinCap20MVol2M_NF10" out="ku"/>
      <Node type="csrank" in="ku" out="Kk"/>
      <!-- exchange inventory z, falling is good -->
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="flip" in="RHh" out="FHh"/>
      <Node type="add" in="O1,O2" out="a1"/>
      <Node type="add" in="a1,Ek" out="a2"/>
      <Node type="add" in="a2,Kk" out="a3"/>
      <Node type="add" in="a3,FHh" out="A0"/>
        <!-- extra legs, both shorted: deposits share 2h (pnl corr 0.23 with 918) and hot breadth 6h -->
        <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="offshore" class="all" out="Fi"/>
        <Node type="rolling_sum" in="Fi" window="2" out="rfi"/>
        <Node type="div" in="rfi,rg" out="ri"/>
        <Node type="rolling_decay" in="ri" window="12" out="di"/>
        <Node type="universe" in="di" universeId="MinCap20MVol2M_NF10" out="ui"/>
        <Node type="csrank" in="ui" out="Ik"/>
        <Node type="flip" in="Ik" out="If"/>
        <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
        <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
        <Node type="flip" in="Ho" out="Hn"/>
        <Node type="add" in="Hi,Hn" out="Hd"/>
        <Node type="add" in="Hi,Ho" out="Ht"/>
        <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
        <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
        <Node type="div" in="Phsd,Phst" out="Phr"/>
        <Node type="rolling_decay" in="Phr" window="24" out="Phy"/>
        <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
        <Node type="csrank" in="Phu" out="Phk"/>
        <Node type="flip" in="Phk" out="Pf"/>
        <Node type="add" in="If,Pf" out="IP"/>
        <Node type="add" in="A0,Pf" out="A1"/>
        <!-- deposits share on hot offshore wallets or on Binance only: the all-wallet offshore version kills 2026 (IR 0.0) -->
        <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="offshore" class="hot" out="Fh"/>
        <Node type="rolling_sum" in="Fh" window="2" out="rfh"/>
        <Node type="div" in="rfh,rg" out="rh"/>
        <Node type="rolling_decay" in="rh" window="12" out="dh"/>
        <Node type="universe" in="dh" universeId="MinCap20MVol2M_NF10" out="uh"/>
        <Node type="csrank" in="uh" out="Ih"/>
        <Node type="flip" in="Ih" out="Ihf"/>
        <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
        <Node type="rolling_sum" in="Fb" window="1|2" out="rfb"/>
        <Node type="div" in="rfb,rg" out="rb"/>
        <Node type="rolling_decay" in="rb" window="6|8" out="db"/>
        <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
        <Node type="csrank" in="ub" out="Ib"/>
        <Node type="flip" in="Ib" out="Ibf"/>
        <Node type="add" in="A1,Ibf" out="A"/>
      <Node type="rolling_decay" in="A" window="1" out="Ad"/>
      <Node type="universe" in="Ad" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1086 · bitmeta · af-eth-flow-holding-5 select11 · set 1
- Title: eth third family (set 1076, pnl corr 0.68 with 918) with a faster Binance deposits leg, for 2026 IR
- Sentence: Coins pulled out of ethereum exchanges by many venues, deposited to Korean exchanges where retail buys them, while total exchange inventory falls, are in demand; long them, short the rest.
- Params: `{"rfb.window": "1", "db.window": "8"}`
- Pool corr: 0.49722154026522686  ·  mine: 0.9832154322288039

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 4.39 | 0.23 | 86.21 | 507.22 | 8.49 | 4.67 | 26.0 | 26.0 |
| semiOS | 6.3 | 0.33 | 46.83 | 470.88 | 10.46 | 2.73 | 55.0 | 54.0 |
| Total | 4.59 | 0.24 | 73.15 | 495.12 | 10.46 | 4.02 | 36.0 | 36.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 113.47 | 551.07 | 8.49 | 5.64 |
| 2022 | 4.39 | 0.23 | 61.84 | 525.49 | 7.16 | 3.22 |
| 2023 | 7.07 | 0.37 | 77.06 | 494.89 | 3.34 | 4.27 |
| 2024 | 4.78 | 0.25 | 92.85 | 457.47 | 7.29 | 5.56 |
| 2025 | 8.79 | 0.46 | 77.85 | 469.3 | 1.43 | 4.54 |
| 2026 | 1.53 | 0.08 | 15.82 | 472.5 | 10.46 | 0.92 |
| IS | 4.39 | 0.23 | 86.21 | 507.22 | 8.49 | 4.67 |
| semiOS | 6.3 | 0.33 | 46.83 | 470.88 | 10.46 | 2.73 |
| Total | 4.59 | 0.24 | 73.15 | 495.12 | 10.46 | 4.02 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- withdrawals legs (idea 179 set 0, pnl corr ~0.26 with 918) -->
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="G"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="rolling_sum" in="G" window="168" out="rg168"/>
      <Node type="load_template_data" name="eth.cex.flow" side="out" unit="shares" scope="exchange" exchange="offshore" class="all" out="Fo"/>
      <Node type="rolling_sum" in="Fo" window="2" out="rfo"/>
      <Node type="div" in="rfo,rg" out="ro"/>
      <Node type="rolling_decay" in="ro" window="12" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="uo"/>
      <Node type="csrank" in="uo" out="O1"/>
      <Node type="rolling_sum" in="Fo" window="24" out="rfo24"/>
      <Node type="div" in="rfo24,rg168" out="ro24"/>
      <Node type="rolling_decay" in="ro24" window="48" out="do24"/>
      <Node type="universe" in="do24" universeId="MinCap20MVol2M_NF10" out="uo24"/>
      <Node type="csrank" in="uo24" out="O2"/>
      <Node type="load_template_data" name="eth.cex.exchanges" side="out" out="Eo"/>
      <Node type="load_template_data" name="eth.cex.exchanges" side="in" out="Ei"/>
      <Node type="add" in="Eo,Ei" out="Et"/>
      <Node type="rolling_sum" in="Eo" window="24" out="Eso"/>
      <Node type="rolling_sum" in="Et" window="24" out="Est"/>
      <Node type="div" in="Eso,Est" out="Er"/>
      <Node type="rolling_decay" in="Er" window="48" out="Ey"/>
      <Node type="universe" in="Ey" universeId="MinCap20MVol2M_NF10" out="Eu"/>
      <Node type="csrank" in="Eu" out="Ek"/>
      <!-- Korean venues: net deposits there go with rising prices (idea 178 korea, flipped, was sharpe -1.5) -->
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" out="Kn"/>
      <Node type="rolling_sum" in="Kn" window="2" out="rkn"/>
      <Node type="div" in="rkn,rg" out="kr"/>
      <Node type="rolling_decay" in="kr" window="12" out="kd"/>
      <Node type="universe" in="kd" universeId="MinCap20MVol2M_NF10" out="ku"/>
      <Node type="csrank" in="ku" out="Kk"/>
      <!-- exchange inventory z, falling is good -->
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="flip" in="RHh" out="FHh"/>
      <Node type="add" in="O1,O2" out="a1"/>
      <Node type="add" in="a1,Ek" out="a2"/>
      <Node type="add" in="a2,Kk" out="a3"/>
      <Node type="add" in="a3,FHh" out="A0"/>
        <!-- extra legs, both shorted: deposits share 2h (pnl corr 0.23 with 918) and hot breadth 6h -->
        <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="offshore" class="all" out="Fi"/>
        <Node type="rolling_sum" in="Fi" window="2" out="rfi"/>
        <Node type="div" in="rfi,rg" out="ri"/>
        <Node type="rolling_decay" in="ri" window="12" out="di"/>
        <Node type="universe" in="di" universeId="MinCap20MVol2M_NF10" out="ui"/>
        <Node type="csrank" in="ui" out="Ik"/>
        <Node type="flip" in="Ik" out="If"/>
        <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
        <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
        <Node type="flip" in="Ho" out="Hn"/>
        <Node type="add" in="Hi,Hn" out="Hd"/>
        <Node type="add" in="Hi,Ho" out="Ht"/>
        <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
        <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
        <Node type="div" in="Phsd,Phst" out="Phr"/>
        <Node type="rolling_decay" in="Phr" window="24" out="Phy"/>
        <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
        <Node type="csrank" in="Phu" out="Phk"/>
        <Node type="flip" in="Phk" out="Pf"/>
        <Node type="add" in="If,Pf" out="IP"/>
        <Node type="add" in="A0,Pf" out="A1"/>
        <!-- deposits share on hot offshore wallets or on Binance only: the all-wallet offshore version kills 2026 (IR 0.0) -->
        <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="offshore" class="hot" out="Fh"/>
        <Node type="rolling_sum" in="Fh" window="2" out="rfh"/>
        <Node type="div" in="rfh,rg" out="rh"/>
        <Node type="rolling_decay" in="rh" window="12" out="dh"/>
        <Node type="universe" in="dh" universeId="MinCap20MVol2M_NF10" out="uh"/>
        <Node type="csrank" in="uh" out="Ih"/>
        <Node type="flip" in="Ih" out="Ihf"/>
        <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
        <Node type="rolling_sum" in="Fb" window="1|2" out="rfb"/>
        <Node type="div" in="rfb,rg" out="rb"/>
        <Node type="rolling_decay" in="rb" window="6|8" out="db"/>
        <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
        <Node type="csrank" in="ub" out="Ib"/>
        <Node type="flip" in="Ib" out="Ibf"/>
        <Node type="add" in="A1,Ibf" out="A"/>
      <Node type="rolling_decay" in="A" window="1" out="Ad"/>
      <Node type="universe" in="Ad" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1087 · bitmeta · af-eth-flow-holding-5 select11 · set 2
- Title: eth third family (set 1076, pnl corr 0.68 with 918) with a faster Binance deposits leg, for 2026 IR
- Sentence: Coins pulled out of ethereum exchanges by many venues, deposited to Korean exchanges where retail buys them, while total exchange inventory falls, are in demand; long them, short the rest.
- Params: `{"rfb.window": "2", "db.window": "6"}`
- Pool corr: 0.49323532258212843  ·  mine: 0.98081091746471

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 4.39 | 0.23 | 85.48 | 510.69 | 8.82 | 4.6 | 26.0 | 26.0 |
| semiOS | 6.11 | 0.32 | 46.63 | 474.94 | 10.29 | 2.7 | 55.0 | 54.0 |
| Total | 4.59 | 0.24 | 72.6 | 498.79 | 10.29 | 3.97 | 36.0 | 36.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.63 | 0.19 | 113.83 | 554.42 | 8.82 | 5.63 |
| 2022 | 4.2 | 0.22 | 60.34 | 529.26 | 7.44 | 3.12 |
| 2023 | 7.07 | 0.37 | 77.05 | 498.33 | 3.21 | 4.24 |
| 2024 | 4.59 | 0.24 | 91.09 | 460.84 | 7.29 | 5.42 |
| 2025 | 8.6 | 0.45 | 76.85 | 473.99 | 1.44 | 4.44 |
| 2026 | 1.53 | 0.08 | 16.42 | 475.92 | 10.29 | 0.95 |
| IS | 4.39 | 0.23 | 85.48 | 510.69 | 8.82 | 4.6 |
| semiOS | 6.11 | 0.32 | 46.63 | 474.94 | 10.29 | 2.7 |
| Total | 4.59 | 0.24 | 72.6 | 498.79 | 10.29 | 3.97 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- withdrawals legs (idea 179 set 0, pnl corr ~0.26 with 918) -->
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="G"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="rolling_sum" in="G" window="168" out="rg168"/>
      <Node type="load_template_data" name="eth.cex.flow" side="out" unit="shares" scope="exchange" exchange="offshore" class="all" out="Fo"/>
      <Node type="rolling_sum" in="Fo" window="2" out="rfo"/>
      <Node type="div" in="rfo,rg" out="ro"/>
      <Node type="rolling_decay" in="ro" window="12" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="uo"/>
      <Node type="csrank" in="uo" out="O1"/>
      <Node type="rolling_sum" in="Fo" window="24" out="rfo24"/>
      <Node type="div" in="rfo24,rg168" out="ro24"/>
      <Node type="rolling_decay" in="ro24" window="48" out="do24"/>
      <Node type="universe" in="do24" universeId="MinCap20MVol2M_NF10" out="uo24"/>
      <Node type="csrank" in="uo24" out="O2"/>
      <Node type="load_template_data" name="eth.cex.exchanges" side="out" out="Eo"/>
      <Node type="load_template_data" name="eth.cex.exchanges" side="in" out="Ei"/>
      <Node type="add" in="Eo,Ei" out="Et"/>
      <Node type="rolling_sum" in="Eo" window="24" out="Eso"/>
      <Node type="rolling_sum" in="Et" window="24" out="Est"/>
      <Node type="div" in="Eso,Est" out="Er"/>
      <Node type="rolling_decay" in="Er" window="48" out="Ey"/>
      <Node type="universe" in="Ey" universeId="MinCap20MVol2M_NF10" out="Eu"/>
      <Node type="csrank" in="Eu" out="Ek"/>
      <!-- Korean venues: net deposits there go with rising prices (idea 178 korea, flipped, was sharpe -1.5) -->
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" out="Kn"/>
      <Node type="rolling_sum" in="Kn" window="2" out="rkn"/>
      <Node type="div" in="rkn,rg" out="kr"/>
      <Node type="rolling_decay" in="kr" window="12" out="kd"/>
      <Node type="universe" in="kd" universeId="MinCap20MVol2M_NF10" out="ku"/>
      <Node type="csrank" in="ku" out="Kk"/>
      <!-- exchange inventory z, falling is good -->
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="flip" in="RHh" out="FHh"/>
      <Node type="add" in="O1,O2" out="a1"/>
      <Node type="add" in="a1,Ek" out="a2"/>
      <Node type="add" in="a2,Kk" out="a3"/>
      <Node type="add" in="a3,FHh" out="A0"/>
        <!-- extra legs, both shorted: deposits share 2h (pnl corr 0.23 with 918) and hot breadth 6h -->
        <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="offshore" class="all" out="Fi"/>
        <Node type="rolling_sum" in="Fi" window="2" out="rfi"/>
        <Node type="div" in="rfi,rg" out="ri"/>
        <Node type="rolling_decay" in="ri" window="12" out="di"/>
        <Node type="universe" in="di" universeId="MinCap20MVol2M_NF10" out="ui"/>
        <Node type="csrank" in="ui" out="Ik"/>
        <Node type="flip" in="Ik" out="If"/>
        <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
        <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
        <Node type="flip" in="Ho" out="Hn"/>
        <Node type="add" in="Hi,Hn" out="Hd"/>
        <Node type="add" in="Hi,Ho" out="Ht"/>
        <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
        <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
        <Node type="div" in="Phsd,Phst" out="Phr"/>
        <Node type="rolling_decay" in="Phr" window="24" out="Phy"/>
        <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
        <Node type="csrank" in="Phu" out="Phk"/>
        <Node type="flip" in="Phk" out="Pf"/>
        <Node type="add" in="If,Pf" out="IP"/>
        <Node type="add" in="A0,Pf" out="A1"/>
        <!-- deposits share on hot offshore wallets or on Binance only: the all-wallet offshore version kills 2026 (IR 0.0) -->
        <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="offshore" class="hot" out="Fh"/>
        <Node type="rolling_sum" in="Fh" window="2" out="rfh"/>
        <Node type="div" in="rfh,rg" out="rh"/>
        <Node type="rolling_decay" in="rh" window="12" out="dh"/>
        <Node type="universe" in="dh" universeId="MinCap20MVol2M_NF10" out="uh"/>
        <Node type="csrank" in="uh" out="Ih"/>
        <Node type="flip" in="Ih" out="Ihf"/>
        <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
        <Node type="rolling_sum" in="Fb" window="1|2" out="rfb"/>
        <Node type="div" in="rfb,rg" out="rb"/>
        <Node type="rolling_decay" in="rb" window="6|8" out="db"/>
        <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
        <Node type="csrank" in="ub" out="Ib"/>
        <Node type="flip" in="Ib" out="Ibf"/>
        <Node type="add" in="A1,Ibf" out="A"/>
      <Node type="rolling_decay" in="A" window="1" out="Ad"/>
      <Node type="universe" in="Ad" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1088 · bitmeta · af-eth-flow-holding-5 select11 · set 3
- Title: eth third family (set 1076, pnl corr 0.68 with 918) with a faster Binance deposits leg, for 2026 IR
- Sentence: Coins pulled out of ethereum exchanges by many venues, deposited to Korean exchanges where retail buys them, while total exchange inventory falls, are in demand; long them, short the rest.
- Params: `{"rfb.window": "2", "db.window": "8"}`
- Pool corr: 0.49824233908613574  ·  mine: 0.9861961018450481

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 4.2 | 0.22 | 84.04 | 481.96 | 8.42 | 4.79 | 26.0 | 26.0 |
| semiOS | 5.92 | 0.31 | 44.36 | 446.72 | 10.66 | 2.73 | 55.0 | 54.0 |
| Total | 4.39 | 0.23 | 70.88 | 470.23 | 10.66 | 4.11 | 36.0 | 35.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 109.68 | 526.42 | 8.42 | 5.71 |
| 2022 | 4.2 | 0.22 | 60.73 | 499.19 | 7.35 | 3.33 |
| 2023 | 6.88 | 0.36 | 76.08 | 468.48 | 3.41 | 4.45 |
| 2024 | 4.59 | 0.24 | 90.08 | 433.82 | 7.29 | 5.69 |
| 2025 | 8.6 | 0.45 | 75.67 | 445.15 | 1.46 | 4.66 |
| 2026 | 1.15 | 0.06 | 13.06 | 448.33 | 10.66 | 0.8 |
| IS | 4.2 | 0.22 | 84.04 | 481.96 | 8.42 | 4.79 |
| semiOS | 5.92 | 0.31 | 44.36 | 446.72 | 10.66 | 2.73 |
| Total | 4.39 | 0.23 | 70.88 | 470.23 | 10.66 | 4.11 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- withdrawals legs (idea 179 set 0, pnl corr ~0.26 with 918) -->
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="G"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="rolling_sum" in="G" window="168" out="rg168"/>
      <Node type="load_template_data" name="eth.cex.flow" side="out" unit="shares" scope="exchange" exchange="offshore" class="all" out="Fo"/>
      <Node type="rolling_sum" in="Fo" window="2" out="rfo"/>
      <Node type="div" in="rfo,rg" out="ro"/>
      <Node type="rolling_decay" in="ro" window="12" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="uo"/>
      <Node type="csrank" in="uo" out="O1"/>
      <Node type="rolling_sum" in="Fo" window="24" out="rfo24"/>
      <Node type="div" in="rfo24,rg168" out="ro24"/>
      <Node type="rolling_decay" in="ro24" window="48" out="do24"/>
      <Node type="universe" in="do24" universeId="MinCap20MVol2M_NF10" out="uo24"/>
      <Node type="csrank" in="uo24" out="O2"/>
      <Node type="load_template_data" name="eth.cex.exchanges" side="out" out="Eo"/>
      <Node type="load_template_data" name="eth.cex.exchanges" side="in" out="Ei"/>
      <Node type="add" in="Eo,Ei" out="Et"/>
      <Node type="rolling_sum" in="Eo" window="24" out="Eso"/>
      <Node type="rolling_sum" in="Et" window="24" out="Est"/>
      <Node type="div" in="Eso,Est" out="Er"/>
      <Node type="rolling_decay" in="Er" window="48" out="Ey"/>
      <Node type="universe" in="Ey" universeId="MinCap20MVol2M_NF10" out="Eu"/>
      <Node type="csrank" in="Eu" out="Ek"/>
      <!-- Korean venues: net deposits there go with rising prices (idea 178 korea, flipped, was sharpe -1.5) -->
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" out="Kn"/>
      <Node type="rolling_sum" in="Kn" window="2" out="rkn"/>
      <Node type="div" in="rkn,rg" out="kr"/>
      <Node type="rolling_decay" in="kr" window="12" out="kd"/>
      <Node type="universe" in="kd" universeId="MinCap20MVol2M_NF10" out="ku"/>
      <Node type="csrank" in="ku" out="Kk"/>
      <!-- exchange inventory z, falling is good -->
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="flip" in="RHh" out="FHh"/>
      <Node type="add" in="O1,O2" out="a1"/>
      <Node type="add" in="a1,Ek" out="a2"/>
      <Node type="add" in="a2,Kk" out="a3"/>
      <Node type="add" in="a3,FHh" out="A0"/>
        <!-- extra legs, both shorted: deposits share 2h (pnl corr 0.23 with 918) and hot breadth 6h -->
        <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="offshore" class="all" out="Fi"/>
        <Node type="rolling_sum" in="Fi" window="2" out="rfi"/>
        <Node type="div" in="rfi,rg" out="ri"/>
        <Node type="rolling_decay" in="ri" window="12" out="di"/>
        <Node type="universe" in="di" universeId="MinCap20MVol2M_NF10" out="ui"/>
        <Node type="csrank" in="ui" out="Ik"/>
        <Node type="flip" in="Ik" out="If"/>
        <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
        <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
        <Node type="flip" in="Ho" out="Hn"/>
        <Node type="add" in="Hi,Hn" out="Hd"/>
        <Node type="add" in="Hi,Ho" out="Ht"/>
        <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
        <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
        <Node type="div" in="Phsd,Phst" out="Phr"/>
        <Node type="rolling_decay" in="Phr" window="24" out="Phy"/>
        <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
        <Node type="csrank" in="Phu" out="Phk"/>
        <Node type="flip" in="Phk" out="Pf"/>
        <Node type="add" in="If,Pf" out="IP"/>
        <Node type="add" in="A0,Pf" out="A1"/>
        <!-- deposits share on hot offshore wallets or on Binance only: the all-wallet offshore version kills 2026 (IR 0.0) -->
        <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="offshore" class="hot" out="Fh"/>
        <Node type="rolling_sum" in="Fh" window="2" out="rfh"/>
        <Node type="div" in="rfh,rg" out="rh"/>
        <Node type="rolling_decay" in="rh" window="12" out="dh"/>
        <Node type="universe" in="dh" universeId="MinCap20MVol2M_NF10" out="uh"/>
        <Node type="csrank" in="uh" out="Ih"/>
        <Node type="flip" in="Ih" out="Ihf"/>
        <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
        <Node type="rolling_sum" in="Fb" window="1|2" out="rfb"/>
        <Node type="div" in="rfb,rg" out="rb"/>
        <Node type="rolling_decay" in="rb" window="6|8" out="db"/>
        <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
        <Node type="csrank" in="ub" out="Ib"/>
        <Node type="flip" in="Ib" out="Ibf"/>
        <Node type="add" in="A1,Ibf" out="A"/>
      <Node type="rolling_decay" in="A" window="1" out="Ad"/>
      <Node type="universe" in="Ad" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1122 · bitmeta · af-eth-flow-holding-6 select2 · set 1
- Title: eth Binance-only deposits mix (set 1098) + slow exchange-inventory leg to clear sharpe x margin
- Sentence: Coins sent to Binance in the last hour, in its largest single moves, while exchange inventory builds against its month, are about to be sold; short them, long the coins leaving exchanges.
- Params: `{"Ly.window": "8", "s.in": "s3,RH2"}`
- Pool corr: 0.4818299672452882  ·  mine: 0.7903348412295478

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.82 | 0.2 | 75.21 | 833.03 | 17.37 | 2.5 | 23.0 | 23.0 |
| semiOS | 10.32 | 0.54 | 90.5 | 785.86 | 3.51 | 3.14 | 44.0 | 45.0 |
| Total | 4.78 | 0.25 | 80.34 | 817.33 | 17.37 | 2.72 | 30.0 | 30.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.53 | 0.08 | 56.78 | 849.18 | 17.37 | 1.83 |
| 2022 | 4.2 | 0.22 | 63.24 | 871.72 | 5.97 | 1.99 |
| 2023 | 6.5 | 0.34 | 70.02 | 826.68 | 4.67 | 2.32 |
| 2024 | 5.73 | 0.3 | 110.97 | 784.57 | 6.74 | 3.88 |
| 2025 | 12.42 | 0.65 | 120.49 | 796.17 | 2.25 | 4.15 |
| 2026 | 5.92 | 0.31 | 60.56 | 775.65 | 3.51 | 2.14 |
| IS | 3.82 | 0.2 | 75.21 | 833.03 | 17.37 | 2.5 |
| semiOS | 10.32 | 0.54 | 90.5 | 785.86 | 3.51 | 3.14 |
| Total | 4.78 | 0.25 | 80.34 | 817.33 | 17.37 | 2.72 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- no hot-breadth leg (918, 1020 and 1085 all carry it) -->
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="G"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="1" out="rfb"/>
      <Node type="div" in="rfb,rg" out="rb"/>
      <Node type="rolling_decay" in="rb" window="6" out="db"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
      <Node type="csrank" in="ub" out="Ib"/>
      <Node type="load_template_data" name="eth.cex.largest" side="in" unit="shares" exchange="binance" class="all" out="Li"/>
      <Node type="load_template_data" name="eth.cex.largest" side="out" unit="shares" exchange="binance" class="all" out="Lo"/>
      <Node type="flip" in="Lo" out="Ln"/>
      <Node type="add" in="Li,Ln" out="Ld"/>
      <Node type="add" in="Li,Lo" out="Lt"/>
      <Node type="rolling_sum" in="Ld" window="4" out="Lsd"/>
      <Node type="rolling_sum" in="Lt" window="4" out="Lst"/>
      <Node type="div" in="Lsd,Lst" out="Lr"/>
      <Node type="rolling_decay" in="Lr" window="8|16" out="Ly"/>
      <Node type="universe" in="Ly" universeId="MinCap20MVol2M_NF10" out="Lu"/>
      <Node type="csrank" in="Lu" out="Lk"/>
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" out="Kn"/>
      <Node type="rolling_sum" in="Kn" window="2" out="rkn"/>
      <Node type="div" in="rkn,rg" out="kr"/>
      <Node type="rolling_decay" in="kr" window="12" out="kd"/>
      <Node type="universe" in="kd" universeId="MinCap20MVol2M_NF10" out="ku"/>
      <Node type="csrank" in="ku" out="Kk"/>
      <Node type="flip" in="Kk" out="Kf"/>
      <!-- short side sum: Binance deposits, largest Binance deposits, minus korea deposits; flipped at the end -->
      <Node type="add" in="Ib,Lk" out="s1"/>
      <Node type="add" in="s1,Ib" out="s3"/>
        <!-- slow exchange-inventory leg to lift the margin of this fast signal (pnl corr with 1020 was only 0.21) -->
        <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
        <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
        <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
        <Node type="csrank" in="UHh" out="RHh"/>
        <Node type="add" in="RHh,RHh" out="RH2"/>
        <Node type="add" in="s3,RHh|s3,RH2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1166 · bitmeta · af-eth-cex-holding-2 select4 · set 1
- Title: eth Binance share of inventory rising (fast) x2 + exchange inventory z (x1|x2), short
- Sentence: A coin whose exchange inventory is moving onto Binance within hours while total exchange inventory builds against its month is being put up for sale; short it, long the coins leaving exchanges.
- Params: `{"dl.window": "2", "s.in": "R2,RH2"}`
- Pool corr: 0.49971431351622436  ·  mine: 0.5498854955481423
- IR estimated from pnl curve: 0.2713

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.06 | 0.16 | 58.44 | 570.2 | 30.71 | 2.84 | 32.0 | 32.0 |
| semiOS | 8.41 | 0.44 | 56.43 | 553.46 | 3.63 | 2.86 | 67.0 | 68.0 |
| Total | 3.63 | 0.19 | 57.84 | 564.63 | 30.71 | 2.85 | 44.0 | 44.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.34 | 0.07 | 50.59 | 633.72 | 30.71 | 2.19 |
| 2022 | 4.78 | 0.25 | 61.85 | 572.49 | 4.12 | 2.96 |
| 2023 | 5.73 | 0.3 | 58.73 | 562.31 | 3.06 | 2.86 |
| 2024 | 3.44 | 0.18 | 63.0 | 512.29 | 8.91 | 3.37 |
| 2025 | 11.27 | 0.59 | 88.92 | 532.01 | 1.25 | 4.58 |
| 2026 | 2.67 | 0.14 | 23.98 | 574.95 | 3.63 | 1.14 |
| IS | 3.06 | 0.16 | 58.44 | 570.2 | 30.71 | 2.84 |
| semiOS | 8.41 | 0.44 | 56.43 | 553.46 | 3.63 | 2.86 |
| Total | 3.63 | 0.19 | 57.84 | 564.63 | 30.71 | 2.85 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.share" exchange="binance" class="all" out="Sb"/>
      <Node type="rolling_delta" in="Sb" window="2|4" out="dl"/>
      <Node type="rolling_decay" in="dl" window="12" out="d"/>
      <Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
      <Node type="csrank" in="du" out="R"/>
      <Node type="add" in="R,R" out="R2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="R2,RHh|R2,RH2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```
