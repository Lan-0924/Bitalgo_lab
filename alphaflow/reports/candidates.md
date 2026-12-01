# Alpha candidates (2026-12-01 01:31)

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

## set_id 1180 · bitmeta · af-eth-cex-holding-3 select3 · set 7
- Title: eth fast change of the largest exchange wallet's share of inventory (all|binance, 2|4h, both signs) x2 + exchange inventory z x2
- Sentence: When one exchange wallet suddenly gathers a bigger part of a coin's exchange inventory, coins are being swept into a hot wallet to be sold; rank that move with the inventory build-up and trade against it.
- Params: `{"T.exchange": "binance", "dT.window": "4", "s.in": "RN2,RH2"}`
- Pool corr: 0.4935682787435649  ·  mine: 0.6947516667291217

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.06 | 0.16 | 62.12 | 448.53 | 21.78 | 3.81 | 31.0 | 30.0 |
| semiOS | 9.36 | 0.49 | 64.18 | 403.02 | 2.23 | 4.39 | 65.0 | 64.0 |
| Total | 3.82 | 0.2 | 62.83 | 433.36 | 21.78 | 4.01 | 42.0 | 42.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.53 | 0.08 | 61.35 | 494.56 | 21.78 | 3.4 |
| 2022 | 4.78 | 0.25 | 67.56 | 459.33 | 8.59 | 4.03 |
| 2023 | 5.73 | 0.3 | 61.67 | 440.52 | 3.65 | 3.84 |
| 2024 | 3.82 | 0.2 | 58.02 | 399.69 | 8.02 | 3.98 |
| 2025 | 11.85 | 0.62 | 89.77 | 396.05 | 1.5 | 6.21 |
| 2026 | 4.59 | 0.24 | 38.59 | 410.01 | 2.23 | 2.58 |
| IS | 3.06 | 0.16 | 62.12 | 448.53 | 21.78 | 3.81 |
| semiOS | 9.36 | 0.49 | 64.18 | 403.02 | 2.23 | 4.39 |
| Total | 3.82 | 0.2 | 62.83 | 433.36 | 21.78 | 4.01 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="all|binance" class="all" out="T"/>
      <Node type="rolling_delta" in="T" window="2|4" out="dT"/>
      <Node type="rolling_decay" in="dT" window="12" out="d"/>
      <Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
      <Node type="csrank" in="du" out="R"/>
      <Node type="flip" in="R" out="RN"/>
      <Node type="add" in="R,R" out="R2"/>
      <Node type="add" in="RN,RN" out="RN2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="R2,RH2|RN2,RH2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1230 · bitmeta · af-eth-cex-holding-3 select10 · set 0
- Title: sweep of idea 213 set 1
- Sentence: When an exchange's largest wallet quickly hands part of a coin's inventory to its other wallets, the coin is being spread out for sale; short it while exchange inventory builds, long the coins being consolidated.
- Params: `{"dT.window": "3", "d.window": "8"}`
- Pool corr: 0.4317899354872554  ·  mine: 0.8802239510475425
- IR estimated from pnl curve: 0.2491

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.06 | 0.16 | 61.62 | 602.46 | 22.1 | 2.82 | 32.0 | 31.0 |
| semiOS | 7.26 | 0.38 | 56.82 | 568.58 | 2.73 | 2.76 | 68.0 | 67.0 |
| Total | 3.63 | 0.19 | 60.1 | 591.17 | 22.1 | 2.81 | 44.0 | 43.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.53 | 0.08 | 60.85 | 653.98 | 22.1 | 2.55 |
| 2022 | 4.01 | 0.21 | 56.49 | 609.7 | 8.05 | 2.54 |
| 2023 | 5.54 | 0.29 | 60.11 | 601.32 | 4.5 | 2.74 |
| 2024 | 4.59 | 0.24 | 69.49 | 544.8 | 6.25 | 3.49 |
| 2025 | 9.74 | 0.51 | 78.51 | 557.2 | 1.75 | 3.86 |
| 2026 | 3.25 | 0.17 | 35.12 | 580.0 | 2.73 | 1.66 |
| IS | 3.06 | 0.16 | 61.62 | 602.46 | 22.1 | 2.82 |
| semiOS | 7.26 | 0.38 | 56.82 | 568.58 | 2.73 | 2.76 |
| Total | 3.63 | 0.19 | 60.1 | 591.17 | 22.1 | 2.81 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="T"/>
      <Node type="rolling_delta" in="T" window="3|4|6" out="dT"/>
      <Node type="rolling_decay" in="dT" window="8|12|18" out="d"/>
      <Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
      <Node type="csrank" in="du" out="R"/>
      <Node type="flip" in="R" out="RN"/>
      <Node type="add" in="RN,RN" out="RN2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="RN2,RH2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1240 · bitmeta · af-eth-flow-holding-8 select3 · set 1
- Title: near pass 1221 (pool corr 0.52) with a heavier or slower inventory leg (z 720|1080, x1|x2), hot breadth decay 72|168
- Sentence: When Binance's largest wallet quickly hands part of a coin's exchange inventory to other wallets while more hot wallets take the coin in than send it, it is being readied for sale; short it, long the opposite.
- Params: `{"Phy.window": "72", "ZHh.window": "720", "s.in": "RN2,PBH2"}`
- Pool corr: 0.4690618852327653  ·  mine: 0.772379617436466

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.06 | 0.16 | 69.84 | 453.61 | 31.65 | 4.19 | 25.0 | 24.0 |
| semiOS | 9.17 | 0.48 | 70.24 | 410.89 | 3.64 | 4.7 | 50.0 | 49.0 |
| Total | 3.82 | 0.2 | 69.99 | 439.37 | 31.65 | 4.36 | 33.0 | 33.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.29 | 0.12 | 81.77 | 482.49 | 19.64 | 4.64 |
| 2022 | 5.16 | 0.27 | 78.19 | 470.74 | 9.17 | 4.55 |
| 2023 | 6.5 | 0.34 | 74.86 | 442.49 | 3.15 | 4.64 |
| 2024 | 1.91 | 0.1 | 44.72 | 418.67 | 31.65 | 2.93 |
| 2025 | 11.85 | 0.62 | 102.38 | 407.07 | 1.63 | 6.89 |
| 2026 | 3.82 | 0.2 | 38.05 | 414.74 | 3.64 | 2.51 |
| IS | 3.06 | 0.16 | 69.84 | 453.61 | 31.65 | 4.19 |
| semiOS | 9.17 | 0.48 | 70.24 | 410.89 | 3.64 | 4.7 |
| Total | 3.82 | 0.2 | 69.99 | 439.37 | 31.65 | 4.36 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="all" out="T"/>
      <Node type="rolling_delta" in="T" window="4" out="dT"/>
      <Node type="rolling_decay" in="dT" window="12" out="d"/>
      <Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
      <Node type="csrank" in="du" out="R"/>
      <Node type="flip" in="R" out="RN"/>
      <Node type="add" in="RN,RN" out="RN2"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="72|168" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720|1080" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="Phk,RHh" out="PBH"/>
      <Node type="add" in="Phk,RH2" out="PBH2"/>
      <Node type="add" in="RN2,PBH|RN2,PBH2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1242 · bitmeta · af-eth-flow-holding-8 select3 · set 3
- Title: near pass 1221 (pool corr 0.52) with a heavier or slower inventory leg (z 720|1080, x1|x2), hot breadth decay 72|168
- Sentence: When Binance's largest wallet quickly hands part of a coin's exchange inventory to other wallets while more hot wallets take the coin in than send it, it is being readied for sale; short it, long the opposite.
- Params: `{"Phy.window": "72", "ZHh.window": "1080", "s.in": "RN2,PBH2"}`
- Pool corr: 0.46756759845997553  ·  mine: 0.7630714496818618
- IR estimated from pnl curve: 0.2598

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.87 | 0.15 | 64.22 | 448.76 | 32.1 | 3.9 | 25.0 | 24.0 |
| semiOS | 8.79 | 0.46 | 68.56 | 404.22 | 4.34 | 4.66 | 50.0 | 49.0 |
| Total | 3.63 | 0.19 | 65.7 | 433.91 | 32.1 | 4.16 | 33.0 | 32.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.91 | 0.1 | 68.74 | 479.46 | 20.1 | 3.93 |
| 2022 | 4.59 | 0.24 | 72.67 | 464.61 | 8.86 | 4.29 |
| 2023 | 6.5 | 0.34 | 74.33 | 435.0 | 3.56 | 4.68 |
| 2024 | 1.72 | 0.09 | 41.38 | 415.93 | 32.1 | 2.73 |
| 2025 | 11.65 | 0.61 | 100.19 | 400.59 | 1.69 | 6.85 |
| 2026 | 3.63 | 0.19 | 36.89 | 407.87 | 4.34 | 2.48 |
| IS | 2.87 | 0.15 | 64.22 | 448.76 | 32.1 | 3.9 |
| semiOS | 8.79 | 0.46 | 68.56 | 404.22 | 4.34 | 4.66 |
| Total | 3.63 | 0.19 | 65.7 | 433.91 | 32.1 | 4.16 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="all" out="T"/>
      <Node type="rolling_delta" in="T" window="4" out="dT"/>
      <Node type="rolling_decay" in="dT" window="12" out="d"/>
      <Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
      <Node type="csrank" in="du" out="R"/>
      <Node type="flip" in="R" out="RN"/>
      <Node type="add" in="RN,RN" out="RN2"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="72|168" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720|1080" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="Phk,RHh" out="PBH"/>
      <Node type="add" in="Phk,RH2" out="PBH2"/>
      <Node type="add" in="RN2,PBH|RN2,PBH2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1244 · bitmeta · af-eth-flow-holding-8 select3 · set 5
- Title: near pass 1221 (pool corr 0.52) with a heavier or slower inventory leg (z 720|1080, x1|x2), hot breadth decay 72|168
- Sentence: When Binance's largest wallet quickly hands part of a coin's exchange inventory to other wallets while more hot wallets take the coin in than send it, it is being readied for sale; short it, long the opposite.
- Params: `{"Phy.window": "168", "ZHh.window": "720", "s.in": "RN2,PBH2"}`
- Pool corr: 0.4555327990852505  ·  mine: 0.7266407661239561
- IR estimated from pnl curve: 0.2786

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.06 | 0.16 | 66.9 | 451.16 | 20.39 | 4.05 | 23.0 | 23.0 |
| semiOS | 8.79 | 0.46 | 69.32 | 407.58 | 3.41 | 4.68 | 46.0 | 46.0 |
| Total | 3.63 | 0.19 | 67.72 | 436.62 | 20.39 | 4.26 | 31.0 | 30.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.91 | 0.1 | 69.96 | 479.26 | 19.16 | 4.0 |
| 2022 | 4.39 | 0.23 | 72.81 | 469.59 | 10.75 | 4.25 |
| 2023 | 6.11 | 0.32 | 72.07 | 439.89 | 3.48 | 4.49 |
| 2024 | 2.48 | 0.13 | 52.88 | 415.81 | 20.39 | 3.48 |
| 2025 | 11.46 | 0.6 | 101.2 | 403.78 | 1.67 | 6.87 |
| 2026 | 3.63 | 0.19 | 37.39 | 411.4 | 3.41 | 2.49 |
| IS | 3.06 | 0.16 | 66.9 | 451.16 | 20.39 | 4.05 |
| semiOS | 8.79 | 0.46 | 69.32 | 407.58 | 3.41 | 4.68 |
| Total | 3.63 | 0.19 | 67.72 | 436.62 | 20.39 | 4.26 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="all" out="T"/>
      <Node type="rolling_delta" in="T" window="4" out="dT"/>
      <Node type="rolling_decay" in="dT" window="12" out="d"/>
      <Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
      <Node type="csrank" in="du" out="R"/>
      <Node type="flip" in="R" out="RN"/>
      <Node type="add" in="RN,RN" out="RN2"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="72|168" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720|1080" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="Phk,RHh" out="PBH"/>
      <Node type="add" in="Phk,RH2" out="PBH2"/>
      <Node type="add" in="RN2,PBH|RN2,PBH2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1263 · bitmeta · af-eth-flow-holding-8 select7 · set 0
- Title: robust_probe of idea 219 set 0
- Sentence: When the largest offshore exchange wallet quickly hands part of a coin's inventory to other wallets while more hot wallets take the coin in than send it, the coin is being readied for sale; short it, long the opposite.
- Params: `{"dT.window": "2", "Phy.window": "48"}`
- Pool corr: 0.441367876184987  ·  mine: 0.9740355164694966

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.63 | 0.19 | 70.26 | 818.17 | 19.38 | 2.38 | 26.0 | 25.0 |
| semiOS | 8.41 | 0.44 | 72.0 | 773.31 | 2.9 | 2.56 | 53.0 | 51.0 |
| Total | 4.39 | 0.23 | 70.88 | 803.21 | 19.38 | 2.44 | 35.0 | 34.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.53 | 0.08 | 49.13 | 867.85 | 19.38 | 1.55 |
| 2022 | 4.97 | 0.26 | 69.28 | 836.96 | 8.53 | 2.27 |
| 2023 | 7.26 | 0.38 | 82.05 | 805.51 | 3.93 | 2.79 |
| 2024 | 4.2 | 0.22 | 80.82 | 762.27 | 8.24 | 2.9 |
| 2025 | 11.27 | 0.59 | 103.44 | 768.43 | 2.56 | 3.69 |
| 2026 | 3.44 | 0.18 | 40.55 | 778.24 | 2.9 | 1.43 |
| IS | 3.63 | 0.19 | 70.26 | 818.17 | 19.38 | 2.38 |
| semiOS | 8.41 | 0.44 | 72.0 | 773.31 | 2.9 | 2.56 |
| Total | 4.39 | 0.23 | 70.88 | 803.21 | 19.38 | 2.44 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="T"/>
      <Node type="rolling_delta" in="T" window="2|3|4" out="dT"/>
      <Node type="rolling_decay" in="dT" window="8" out="d"/>
      <Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
      <Node type="csrank" in="du" out="R"/>
      <Node type="flip" in="R" out="RN"/>
      <Node type="add" in="RN,RN" out="RN2"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="48|72|108" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="Phk,RHh" out="PBH"/>
      <Node type="add" in="Phk,RH2" out="PBH2"/>
      <Node type="add" in="RN2,PBH" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1264 · bitmeta · af-eth-flow-holding-8 select7 · set 1
- Title: robust_probe of idea 219 set 0
- Sentence: When the largest offshore exchange wallet quickly hands part of a coin's inventory to other wallets while more hot wallets take the coin in than send it, the coin is being readied for sale; short it, long the opposite.
- Params: `{"dT.window": "2", "Phy.window": "72"}`
- Pool corr: 0.4382726799179003  ·  mine: 0.9740746408665083

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.82 | 0.2 | 70.85 | 817.93 | 17.21 | 2.39 | 25.0 | 25.0 |
| semiOS | 8.22 | 0.43 | 69.14 | 772.78 | 3.37 | 2.46 | 52.0 | 49.0 |
| Total | 4.39 | 0.23 | 70.32 | 802.87 | 17.21 | 2.42 | 34.0 | 33.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.53 | 0.08 | 54.43 | 864.72 | 17.21 | 1.72 |
| 2022 | 4.97 | 0.26 | 69.61 | 837.63 | 8.19 | 2.28 |
| 2023 | 7.07 | 0.37 | 81.49 | 806.44 | 4.36 | 2.77 |
| 2024 | 4.01 | 0.21 | 78.1 | 762.82 | 8.93 | 2.81 |
| 2025 | 11.08 | 0.58 | 103.38 | 767.73 | 2.57 | 3.69 |
| 2026 | 3.06 | 0.16 | 34.88 | 777.86 | 3.37 | 1.23 |
| IS | 3.82 | 0.2 | 70.85 | 817.93 | 17.21 | 2.39 |
| semiOS | 8.22 | 0.43 | 69.14 | 772.78 | 3.37 | 2.46 |
| Total | 4.39 | 0.23 | 70.32 | 802.87 | 17.21 | 2.42 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="T"/>
      <Node type="rolling_delta" in="T" window="2|3|4" out="dT"/>
      <Node type="rolling_decay" in="dT" window="8" out="d"/>
      <Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
      <Node type="csrank" in="du" out="R"/>
      <Node type="flip" in="R" out="RN"/>
      <Node type="add" in="RN,RN" out="RN2"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="48|72|108" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="Phk,RHh" out="PBH"/>
      <Node type="add" in="Phk,RH2" out="PBH2"/>
      <Node type="add" in="RN2,PBH" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1265 · bitmeta · af-eth-flow-holding-8 select7 · set 2
- Title: robust_probe of idea 219 set 0
- Sentence: When the largest offshore exchange wallet quickly hands part of a coin's inventory to other wallets while more hot wallets take the coin in than send it, the coin is being readied for sale; short it, long the opposite.
- Params: `{"dT.window": "2", "Phy.window": "108"}`
- Pool corr: 0.4521693630914189  ·  mine: 0.9315434350222526

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.63 | 0.19 | 68.86 | 819.17 | 15.96 | 2.33 | 24.0 | 24.0 |
| semiOS | 8.02 | 0.42 | 68.94 | 774.04 | 2.85 | 2.45 | 50.0 | 48.0 |
| Total | 4.39 | 0.23 | 68.93 | 804.11 | 15.96 | 2.37 | 33.0 | 32.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.53 | 0.08 | 49.76 | 863.65 | 15.96 | 1.58 |
| 2022 | 4.59 | 0.24 | 67.12 | 840.31 | 8.42 | 2.19 |
| 2023 | 7.07 | 0.37 | 80.04 | 809.35 | 4.54 | 2.71 |
| 2024 | 4.2 | 0.22 | 78.79 | 763.24 | 8.45 | 2.83 |
| 2025 | 10.51 | 0.55 | 100.18 | 769.42 | 2.04 | 3.57 |
| 2026 | 3.44 | 0.18 | 37.67 | 778.71 | 2.85 | 1.33 |
| IS | 3.63 | 0.19 | 68.86 | 819.17 | 15.96 | 2.33 |
| semiOS | 8.02 | 0.42 | 68.94 | 774.04 | 2.85 | 2.45 |
| Total | 4.39 | 0.23 | 68.93 | 804.11 | 15.96 | 2.37 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="T"/>
      <Node type="rolling_delta" in="T" window="2|3|4" out="dT"/>
      <Node type="rolling_decay" in="dT" window="8" out="d"/>
      <Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
      <Node type="csrank" in="du" out="R"/>
      <Node type="flip" in="R" out="RN"/>
      <Node type="add" in="RN,RN" out="RN2"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="48|72|108" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="Phk,RHh" out="PBH"/>
      <Node type="add" in="Phk,RH2" out="PBH2"/>
      <Node type="add" in="RN2,PBH" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1266 · bitmeta · af-eth-flow-holding-8 select7 · set 3
- Title: robust_probe of idea 219 set 0
- Sentence: When the largest offshore exchange wallet quickly hands part of a coin's inventory to other wallets while more hot wallets take the coin in than send it, the coin is being readied for sale; short it, long the opposite.
- Params: `{"dT.window": "3", "Phy.window": "48"}`
- Pool corr: 0.4417471608192359  ·  mine: 0.980243307597376

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.63 | 0.19 | 67.32 | 689.9 | 18.77 | 2.7 | 26.0 | 25.0 |
| semiOS | 8.22 | 0.43 | 68.3 | 647.6 | 3.48 | 2.9 | 53.0 | 51.0 |
| Total | 4.2 | 0.22 | 67.68 | 675.81 | 18.77 | 2.77 | 35.0 | 34.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.53 | 0.08 | 48.36 | 737.01 | 18.77 | 1.8 |
| 2022 | 4.59 | 0.24 | 66.52 | 709.31 | 10.86 | 2.57 |
| 2023 | 6.88 | 0.36 | 79.1 | 677.47 | 4.25 | 3.2 |
| 2024 | 4.01 | 0.21 | 75.54 | 635.82 | 12.13 | 3.25 |
| 2025 | 10.89 | 0.57 | 98.33 | 642.23 | 2.22 | 4.19 |
| 2026 | 3.25 | 0.17 | 38.25 | 653.01 | 3.48 | 1.6 |
| IS | 3.63 | 0.19 | 67.32 | 689.9 | 18.77 | 2.7 |
| semiOS | 8.22 | 0.43 | 68.3 | 647.6 | 3.48 | 2.9 |
| Total | 4.2 | 0.22 | 67.68 | 675.81 | 18.77 | 2.77 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="T"/>
      <Node type="rolling_delta" in="T" window="2|3|4" out="dT"/>
      <Node type="rolling_decay" in="dT" window="8" out="d"/>
      <Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
      <Node type="csrank" in="du" out="R"/>
      <Node type="flip" in="R" out="RN"/>
      <Node type="add" in="RN,RN" out="RN2"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="48|72|108" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="Phk,RHh" out="PBH"/>
      <Node type="add" in="Phk,RH2" out="PBH2"/>
      <Node type="add" in="RN2,PBH" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1267 · bitmeta · af-eth-flow-holding-8 select7 · set 4
- Title: robust_probe of idea 219 set 0
- Sentence: When the largest offshore exchange wallet quickly hands part of a coin's inventory to other wallets while more hot wallets take the coin in than send it, the coin is being readied for sale; short it, long the opposite.
- Params: `{"dT.window": "3", "Phy.window": "72"}`
- Pool corr: 0.4381856375804932  ·  mine: 1.0000000000000002

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.63 | 0.19 | 67.99 | 687.94 | 17.44 | 2.73 | 25.0 | 25.0 |
| semiOS | 7.83 | 0.41 | 65.31 | 645.04 | 4.3 | 2.78 | 52.0 | 49.0 |
| Total | 4.2 | 0.22 | 67.13 | 673.64 | 17.44 | 2.75 | 34.0 | 33.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.53 | 0.08 | 53.42 | 732.3 | 17.44 | 2.0 |
| 2022 | 4.59 | 0.24 | 66.8 | 708.26 | 10.51 | 2.58 |
| 2023 | 6.88 | 0.36 | 78.77 | 676.15 | 4.52 | 3.19 |
| 2024 | 3.82 | 0.2 | 73.18 | 634.99 | 13.17 | 3.16 |
| 2025 | 10.7 | 0.56 | 98.66 | 639.64 | 2.32 | 4.23 |
| 2026 | 2.67 | 0.14 | 31.92 | 650.49 | 4.3 | 1.34 |
| IS | 3.63 | 0.19 | 67.99 | 687.94 | 17.44 | 2.73 |
| semiOS | 7.83 | 0.41 | 65.31 | 645.04 | 4.3 | 2.78 |
| Total | 4.2 | 0.22 | 67.13 | 673.64 | 17.44 | 2.75 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="T"/>
      <Node type="rolling_delta" in="T" window="2|3|4" out="dT"/>
      <Node type="rolling_decay" in="dT" window="8" out="d"/>
      <Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
      <Node type="csrank" in="du" out="R"/>
      <Node type="flip" in="R" out="RN"/>
      <Node type="add" in="RN,RN" out="RN2"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="48|72|108" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="Phk,RHh" out="PBH"/>
      <Node type="add" in="Phk,RH2" out="PBH2"/>
      <Node type="add" in="RN2,PBH" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1268 · bitmeta · af-eth-flow-holding-8 select7 · set 5
- Title: robust_probe of idea 219 set 0
- Sentence: When the largest offshore exchange wallet quickly hands part of a coin's inventory to other wallets while more hot wallets take the coin in than send it, the coin is being readied for sale; short it, long the opposite.
- Params: `{"dT.window": "3", "Phy.window": "108"}`
- Pool corr: 0.4525683721418334  ·  mine: 0.9580617742176794

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.44 | 0.18 | 65.93 | 687.88 | 15.99 | 2.65 | 24.0 | 24.0 |
| semiOS | 7.83 | 0.41 | 65.4 | 644.28 | 2.99 | 2.8 | 50.0 | 48.0 |
| Total | 4.2 | 0.22 | 65.79 | 673.34 | 15.99 | 2.7 | 33.0 | 32.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.53 | 0.08 | 48.03 | 731.58 | 15.99 | 1.8 |
| 2022 | 4.2 | 0.22 | 64.4 | 708.74 | 10.94 | 2.49 |
| 2023 | 6.69 | 0.35 | 77.66 | 677.25 | 4.72 | 3.14 |
| 2024 | 3.82 | 0.2 | 73.89 | 633.89 | 12.13 | 3.19 |
| 2025 | 10.13 | 0.53 | 95.32 | 639.16 | 1.96 | 4.09 |
| 2026 | 3.25 | 0.17 | 35.44 | 649.44 | 2.99 | 1.5 |
| IS | 3.44 | 0.18 | 65.93 | 687.88 | 15.99 | 2.65 |
| semiOS | 7.83 | 0.41 | 65.4 | 644.28 | 2.99 | 2.8 |
| Total | 4.2 | 0.22 | 65.79 | 673.34 | 15.99 | 2.7 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="T"/>
      <Node type="rolling_delta" in="T" window="2|3|4" out="dT"/>
      <Node type="rolling_decay" in="dT" window="8" out="d"/>
      <Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
      <Node type="csrank" in="du" out="R"/>
      <Node type="flip" in="R" out="RN"/>
      <Node type="add" in="RN,RN" out="RN2"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="48|72|108" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="Phk,RHh" out="PBH"/>
      <Node type="add" in="Phk,RH2" out="PBH2"/>
      <Node type="add" in="RN2,PBH" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1269 · bitmeta · af-eth-flow-holding-8 select7 · set 6
- Title: robust_probe of idea 219 set 0
- Sentence: When the largest offshore exchange wallet quickly hands part of a coin's inventory to other wallets while more hot wallets take the coin in than send it, the coin is being readied for sale; short it, long the opposite.
- Params: `{"dT.window": "4", "Phy.window": "48"}`
- Pool corr: 0.45761219973728406  ·  mine: 0.9603619351369284

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.25 | 0.17 | 56.83 | 618.99 | 24.45 | 2.56 | 26.0 | 25.0 |
| semiOS | 7.83 | 0.41 | 63.94 | 578.14 | 3.57 | 3.04 | 53.0 | 51.0 |
| Total | 4.01 | 0.21 | 59.22 | 605.39 | 24.45 | 2.73 | 35.0 | 34.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 0.76 | 0.04 | 22.1 | 664.53 | 24.45 | 0.91 |
| 2022 | 4.01 | 0.21 | 59.73 | 639.07 | 11.57 | 2.56 |
| 2023 | 6.88 | 0.36 | 79.49 | 605.51 | 5.13 | 3.6 |
| 2024 | 3.44 | 0.18 | 66.16 | 566.89 | 15.35 | 3.2 |
| 2025 | 10.7 | 0.56 | 95.72 | 572.55 | 2.17 | 4.58 |
| 2026 | 2.87 | 0.15 | 32.14 | 583.77 | 3.57 | 1.51 |
| IS | 3.25 | 0.17 | 56.83 | 618.99 | 24.45 | 2.56 |
| semiOS | 7.83 | 0.41 | 63.94 | 578.14 | 3.57 | 3.04 |
| Total | 4.01 | 0.21 | 59.22 | 605.39 | 24.45 | 2.73 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="T"/>
      <Node type="rolling_delta" in="T" window="2|3|4" out="dT"/>
      <Node type="rolling_decay" in="dT" window="8" out="d"/>
      <Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
      <Node type="csrank" in="du" out="R"/>
      <Node type="flip" in="R" out="RN"/>
      <Node type="add" in="RN,RN" out="RN2"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="48|72|108" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="Phk,RHh" out="PBH"/>
      <Node type="add" in="Phk,RH2" out="PBH2"/>
      <Node type="add" in="RN2,PBH" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1270 · bitmeta · af-eth-flow-holding-8 select7 · set 7
- Title: robust_probe of idea 219 set 0
- Sentence: When the largest offshore exchange wallet quickly hands part of a coin's inventory to other wallets while more hot wallets take the coin in than send it, the coin is being readied for sale; short it, long the opposite.
- Params: `{"dT.window": "4", "Phy.window": "72"}`
- Pool corr: 0.4556750121789214  ·  mine: 0.9810584539205462

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.25 | 0.17 | 56.62 | 616.47 | 24.19 | 2.56 | 25.0 | 25.0 |
| semiOS | 7.45 | 0.39 | 60.64 | 574.53 | 4.55 | 2.9 | 52.0 | 49.0 |
| Total | 3.82 | 0.2 | 57.98 | 602.5 | 24.19 | 2.68 | 34.0 | 33.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 0.76 | 0.04 | 24.91 | 659.93 | 24.19 | 1.03 |
| 2022 | 4.01 | 0.21 | 59.12 | 637.43 | 11.08 | 2.54 |
| 2023 | 6.69 | 0.35 | 78.84 | 603.4 | 5.34 | 3.58 |
| 2024 | 3.44 | 0.18 | 63.77 | 565.14 | 16.38 | 3.09 |
| 2025 | 10.51 | 0.55 | 95.74 | 568.79 | 2.24 | 4.61 |
| 2026 | 2.29 | 0.12 | 25.51 | 580.31 | 4.55 | 1.2 |
| IS | 3.25 | 0.17 | 56.62 | 616.47 | 24.19 | 2.56 |
| semiOS | 7.45 | 0.39 | 60.64 | 574.53 | 4.55 | 2.9 |
| Total | 3.82 | 0.2 | 57.98 | 602.5 | 24.19 | 2.68 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="T"/>
      <Node type="rolling_delta" in="T" window="2|3|4" out="dT"/>
      <Node type="rolling_decay" in="dT" window="8" out="d"/>
      <Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
      <Node type="csrank" in="du" out="R"/>
      <Node type="flip" in="R" out="RN"/>
      <Node type="add" in="RN,RN" out="RN2"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="48|72|108" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="Phk,RHh" out="PBH"/>
      <Node type="add" in="Phk,RH2" out="PBH2"/>
      <Node type="add" in="RN2,PBH" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1271 · bitmeta · af-eth-flow-holding-8 select7 · set 8
- Title: robust_probe of idea 219 set 0
- Sentence: When the largest offshore exchange wallet quickly hands part of a coin's inventory to other wallets while more hot wallets take the coin in than send it, the coin is being readied for sale; short it, long the opposite.
- Params: `{"dT.window": "4", "Phy.window": "108"}`
- Pool corr: 0.4703113575467238  ·  mine: 0.9363848575697586

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.25 | 0.17 | 55.45 | 615.56 | 21.61 | 2.51 | 24.0 | 24.0 |
| semiOS | 7.45 | 0.39 | 60.42 | 572.92 | 3.72 | 2.9 | 50.0 | 48.0 |
| Total | 3.82 | 0.2 | 57.13 | 601.36 | 21.61 | 2.64 | 33.0 | 32.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 0.76 | 0.04 | 23.27 | 658.17 | 21.61 | 0.97 |
| 2022 | 3.82 | 0.2 | 56.85 | 637.64 | 12.04 | 2.44 |
| 2023 | 6.69 | 0.35 | 77.97 | 603.41 | 5.52 | 3.54 |
| 2024 | 3.44 | 0.18 | 63.9 | 563.07 | 16.25 | 3.11 |
| 2025 | 9.93 | 0.52 | 91.77 | 567.56 | 2.08 | 4.43 |
| 2026 | 2.67 | 0.14 | 29.03 | 578.33 | 3.72 | 1.38 |
| IS | 3.25 | 0.17 | 55.45 | 615.56 | 21.61 | 2.51 |
| semiOS | 7.45 | 0.39 | 60.42 | 572.92 | 3.72 | 2.9 |
| Total | 3.82 | 0.2 | 57.13 | 601.36 | 21.61 | 2.64 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="T"/>
      <Node type="rolling_delta" in="T" window="2|3|4" out="dT"/>
      <Node type="rolling_decay" in="dT" window="8" out="d"/>
      <Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
      <Node type="csrank" in="du" out="R"/>
      <Node type="flip" in="R" out="RN"/>
      <Node type="add" in="RN,RN" out="RN2"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="48|72|108" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="Phk,RHh" out="PBH"/>
      <Node type="add" in="Phk,RH2" out="PBH2"/>
      <Node type="add" in="RN2,PBH" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1272 · bitmeta · af-eth-flow-holding-8 select8 · set 0
- Title: robust_probe of idea 219 set 1
- Sentence: When the largest offshore exchange wallet quickly hands part of a coin's inventory to other wallets while more hot wallets take the coin in than send it, the coin is being readied for sale; short it, long the opposite.
- Params: `{"dT.window": "2", "Phy.window": "48"}`
- Pool corr: 0.4394791390940045  ·  mine: 0.9740355164694966

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.63 | 0.19 | 72.72 | 718.11 | 26.44 | 2.78 | 25.0 | 26.0 |
| semiOS | 8.22 | 0.43 | 70.89 | 684.1 | 3.08 | 2.85 | 53.0 | 52.0 |
| Total | 4.2 | 0.22 | 72.19 | 706.76 | 26.44 | 2.81 | 34.0 | 34.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.72 | 0.09 | 61.87 | 745.09 | 26.44 | 2.27 |
| 2022 | 5.16 | 0.27 | 74.25 | 738.01 | 8.49 | 2.76 |
| 2023 | 6.88 | 0.36 | 79.1 | 714.4 | 4.16 | 3.03 |
| 2024 | 3.63 | 0.19 | 76.12 | 674.83 | 11.05 | 3.09 |
| 2025 | 10.89 | 0.57 | 101.35 | 679.09 | 2.37 | 4.09 |
| 2026 | 3.44 | 0.18 | 40.42 | 689.14 | 3.08 | 1.61 |
| IS | 3.63 | 0.19 | 72.72 | 718.11 | 26.44 | 2.78 |
| semiOS | 8.22 | 0.43 | 70.89 | 684.1 | 3.08 | 2.85 |
| Total | 4.2 | 0.22 | 72.19 | 706.76 | 26.44 | 2.81 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="T"/>
      <Node type="rolling_delta" in="T" window="2|3|4" out="dT"/>
      <Node type="rolling_decay" in="dT" window="8" out="d"/>
      <Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
      <Node type="csrank" in="du" out="R"/>
      <Node type="flip" in="R" out="RN"/>
      <Node type="add" in="RN,RN" out="RN2"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="48|72|108" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="Phk,RHh" out="PBH"/>
      <Node type="add" in="Phk,RH2" out="PBH2"/>
      <Node type="add" in="RN2,PBH2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1273 · bitmeta · af-eth-flow-holding-8 select8 · set 1
- Title: robust_probe of idea 219 set 1
- Sentence: When the largest offshore exchange wallet quickly hands part of a coin's inventory to other wallets while more hot wallets take the coin in than send it, the coin is being readied for sale; short it, long the opposite.
- Params: `{"dT.window": "2", "Phy.window": "72"}`
- Pool corr: 0.4368145415552732  ·  mine: 0.9558172256162213

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.63 | 0.19 | 71.24 | 717.14 | 27.6 | 2.73 | 25.0 | 25.0 |
| semiOS | 8.02 | 0.42 | 68.09 | 681.92 | 3.61 | 2.74 | 51.0 | 50.0 |
| Total | 4.2 | 0.22 | 70.26 | 705.39 | 27.6 | 2.74 | 33.0 | 33.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.72 | 0.09 | 59.09 | 740.71 | 27.6 | 2.19 |
| 2022 | 4.97 | 0.26 | 74.18 | 737.93 | 8.21 | 2.75 |
| 2023 | 6.88 | 0.36 | 78.61 | 714.3 | 4.44 | 3.02 |
| 2024 | 3.44 | 0.18 | 73.53 | 675.49 | 12.52 | 2.98 |
| 2025 | 10.51 | 0.55 | 100.59 | 676.78 | 2.32 | 4.07 |
| 2026 | 3.06 | 0.16 | 35.56 | 687.11 | 3.61 | 1.42 |
| IS | 3.63 | 0.19 | 71.24 | 717.14 | 27.6 | 2.73 |
| semiOS | 8.02 | 0.42 | 68.09 | 681.92 | 3.61 | 2.74 |
| Total | 4.2 | 0.22 | 70.26 | 705.39 | 27.6 | 2.74 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="T"/>
      <Node type="rolling_delta" in="T" window="2|3|4" out="dT"/>
      <Node type="rolling_decay" in="dT" window="8" out="d"/>
      <Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
      <Node type="csrank" in="du" out="R"/>
      <Node type="flip" in="R" out="RN"/>
      <Node type="add" in="RN,RN" out="RN2"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="48|72|108" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="Phk,RHh" out="PBH"/>
      <Node type="add" in="Phk,RH2" out="PBH2"/>
      <Node type="add" in="RN2,PBH2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1274 · bitmeta · af-eth-flow-holding-8 select8 · set 2
- Title: robust_probe of idea 219 set 1
- Sentence: When the largest offshore exchange wallet quickly hands part of a coin's inventory to other wallets while more hot wallets take the coin in than send it, the coin is being readied for sale; short it, long the opposite.
- Params: `{"dT.window": "2", "Phy.window": "108"}`
- Pool corr: 0.45578637620101214  ·  mine: 0.909857673787771

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.63 | 0.19 | 69.79 | 717.98 | 26.76 | 2.67 | 24.0 | 24.0 |
| semiOS | 7.83 | 0.41 | 67.5 | 681.53 | 2.9 | 2.72 | 49.0 | 49.0 |
| Total | 4.2 | 0.22 | 69.1 | 705.82 | 26.76 | 2.69 | 32.0 | 32.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.72 | 0.09 | 57.24 | 741.57 | 26.76 | 2.11 |
| 2022 | 4.78 | 0.25 | 72.35 | 739.14 | 8.4 | 2.68 |
| 2023 | 6.5 | 0.34 | 76.31 | 716.0 | 4.63 | 2.92 |
| 2024 | 3.63 | 0.19 | 73.75 | 675.08 | 11.18 | 2.99 |
| 2025 | 9.93 | 0.52 | 96.19 | 676.91 | 1.86 | 3.89 |
| 2026 | 3.44 | 0.18 | 38.79 | 686.19 | 2.9 | 1.55 |
| IS | 3.63 | 0.19 | 69.79 | 717.98 | 26.76 | 2.67 |
| semiOS | 7.83 | 0.41 | 67.5 | 681.53 | 2.9 | 2.72 |
| Total | 4.2 | 0.22 | 69.1 | 705.82 | 26.76 | 2.69 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="T"/>
      <Node type="rolling_delta" in="T" window="2|3|4" out="dT"/>
      <Node type="rolling_decay" in="dT" window="8" out="d"/>
      <Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
      <Node type="csrank" in="du" out="R"/>
      <Node type="flip" in="R" out="RN"/>
      <Node type="add" in="RN,RN" out="RN2"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="48|72|108" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="Phk,RHh" out="PBH"/>
      <Node type="add" in="Phk,RH2" out="PBH2"/>
      <Node type="add" in="RN2,PBH2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1275 · bitmeta · af-eth-flow-holding-8 select8 · set 3
- Title: robust_probe of idea 219 set 1
- Sentence: When the largest offshore exchange wallet quickly hands part of a coin's inventory to other wallets while more hot wallets take the coin in than send it, the coin is being readied for sale; short it, long the opposite.
- Params: `{"dT.window": "3", "Phy.window": "48"}`
- Pool corr: 0.4374635928653733  ·  mine: 0.9544161039545915

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.44 | 0.18 | 70.33 | 608.28 | 25.45 | 3.18 | 25.0 | 26.0 |
| semiOS | 7.83 | 0.41 | 67.89 | 575.08 | 3.54 | 3.25 | 53.0 | 52.0 |
| Total | 4.01 | 0.21 | 69.59 | 597.21 | 25.45 | 3.21 | 34.0 | 34.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.72 | 0.09 | 63.35 | 636.77 | 25.45 | 2.73 |
| 2022 | 4.78 | 0.25 | 71.97 | 627.75 | 10.37 | 3.14 |
| 2023 | 6.5 | 0.34 | 76.33 | 603.25 | 4.33 | 3.47 |
| 2024 | 3.25 | 0.17 | 70.13 | 565.32 | 14.56 | 3.4 |
| 2025 | 10.51 | 0.55 | 97.08 | 569.5 | 2.42 | 4.67 |
| 2026 | 3.25 | 0.17 | 38.69 | 580.69 | 3.54 | 1.83 |
| IS | 3.44 | 0.18 | 70.33 | 608.28 | 25.45 | 3.18 |
| semiOS | 7.83 | 0.41 | 67.89 | 575.08 | 3.54 | 3.25 |
| Total | 4.01 | 0.21 | 69.59 | 597.21 | 25.45 | 3.21 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="T"/>
      <Node type="rolling_delta" in="T" window="2|3|4" out="dT"/>
      <Node type="rolling_decay" in="dT" window="8" out="d"/>
      <Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
      <Node type="csrank" in="du" out="R"/>
      <Node type="flip" in="R" out="RN"/>
      <Node type="add" in="RN,RN" out="RN2"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="48|72|108" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="Phk,RHh" out="PBH"/>
      <Node type="add" in="Phk,RH2" out="PBH2"/>
      <Node type="add" in="RN2,PBH2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1276 · bitmeta · af-eth-flow-holding-8 select8 · set 4
- Title: robust_probe of idea 219 set 1
- Sentence: When the largest offshore exchange wallet quickly hands part of a coin's inventory to other wallets while more hot wallets take the coin in than send it, the coin is being readied for sale; short it, long the opposite.
- Params: `{"dT.window": "3", "Phy.window": "72"}`
- Pool corr: 0.43488445959449945  ·  mine: 0.9735138889970727

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.44 | 0.18 | 69.26 | 605.98 | 25.69 | 3.14 | 25.0 | 25.0 |
| semiOS | 7.64 | 0.4 | 64.96 | 571.53 | 4.37 | 3.13 | 51.0 | 50.0 |
| Total | 3.82 | 0.2 | 67.9 | 594.49 | 25.69 | 3.14 | 33.0 | 33.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.72 | 0.09 | 62.05 | 631.53 | 25.69 | 2.69 |
| 2022 | 4.78 | 0.25 | 71.68 | 626.14 | 10.11 | 3.14 |
| 2023 | 6.5 | 0.34 | 76.07 | 601.31 | 4.6 | 3.47 |
| 2024 | 3.06 | 0.16 | 67.68 | 564.88 | 15.79 | 3.28 |
| 2025 | 10.32 | 0.54 | 96.68 | 565.89 | 2.11 | 4.68 |
| 2026 | 2.87 | 0.15 | 33.22 | 577.21 | 4.37 | 1.58 |
| IS | 3.44 | 0.18 | 69.26 | 605.98 | 25.69 | 3.14 |
| semiOS | 7.64 | 0.4 | 64.96 | 571.53 | 4.37 | 3.13 |
| Total | 3.82 | 0.2 | 67.9 | 594.49 | 25.69 | 3.14 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="T"/>
      <Node type="rolling_delta" in="T" window="2|3|4" out="dT"/>
      <Node type="rolling_decay" in="dT" window="8" out="d"/>
      <Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
      <Node type="csrank" in="du" out="R"/>
      <Node type="flip" in="R" out="RN"/>
      <Node type="add" in="RN,RN" out="RN2"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="48|72|108" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="Phk,RHh" out="PBH"/>
      <Node type="add" in="Phk,RH2" out="PBH2"/>
      <Node type="add" in="RN2,PBH2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1277 · bitmeta · af-eth-flow-holding-8 select8 · set 5
- Title: robust_probe of idea 219 set 1
- Sentence: When the largest offshore exchange wallet quickly hands part of a coin's inventory to other wallets while more hot wallets take the coin in than send it, the coin is being readied for sale; short it, long the opposite.
- Params: `{"dT.window": "3", "Phy.window": "108"}`
- Pool corr: 0.45455303191625435  ·  mine: 0.9290383241126685

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.25 | 0.17 | 67.42 | 605.66 | 24.68 | 3.06 | 24.0 | 24.0 |
| semiOS | 7.45 | 0.39 | 64.64 | 569.6 | 3.18 | 3.12 | 49.0 | 48.0 |
| Total | 3.82 | 0.2 | 66.57 | 593.64 | 24.68 | 3.08 | 32.0 | 32.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.72 | 0.09 | 59.8 | 632.39 | 24.68 | 2.59 |
| 2022 | 4.39 | 0.23 | 69.77 | 625.79 | 10.47 | 3.05 |
| 2023 | 6.3 | 0.33 | 74.09 | 601.47 | 4.81 | 3.37 |
| 2024 | 3.06 | 0.16 | 66.51 | 562.92 | 16.18 | 3.24 |
| 2025 | 9.74 | 0.51 | 92.19 | 564.34 | 2.0 | 4.48 |
| 2026 | 3.25 | 0.17 | 37.06 | 574.9 | 3.18 | 1.77 |
| IS | 3.25 | 0.17 | 67.42 | 605.66 | 24.68 | 3.06 |
| semiOS | 7.45 | 0.39 | 64.64 | 569.6 | 3.18 | 3.12 |
| Total | 3.82 | 0.2 | 66.57 | 593.64 | 24.68 | 3.08 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="T"/>
      <Node type="rolling_delta" in="T" window="2|3|4" out="dT"/>
      <Node type="rolling_decay" in="dT" window="8" out="d"/>
      <Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
      <Node type="csrank" in="du" out="R"/>
      <Node type="flip" in="R" out="RN"/>
      <Node type="add" in="RN,RN" out="RN2"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="48|72|108" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="Phk,RHh" out="PBH"/>
      <Node type="add" in="Phk,RH2" out="PBH2"/>
      <Node type="add" in="RN2,PBH2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1278 · bitmeta · af-eth-flow-holding-8 select8 · set 6
- Title: robust_probe of idea 219 set 1
- Sentence: When the largest offshore exchange wallet quickly hands part of a coin's inventory to other wallets while more hot wallets take the coin in than send it, the coin is being readied for sale; short it, long the opposite.
- Params: `{"dT.window": "4", "Phy.window": "48"}`
- Pool corr: 0.45166376839703243  ·  mine: 0.9366189431288597

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.06 | 0.16 | 61.76 | 548.36 | 28.56 | 3.1 | 25.0 | 26.0 |
| semiOS | 7.64 | 0.4 | 64.41 | 515.57 | 3.61 | 3.44 | 53.0 | 52.0 |
| Total | 3.82 | 0.2 | 62.71 | 537.44 | 28.56 | 3.22 | 34.0 | 34.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.34 | 0.07 | 44.04 | 577.61 | 28.56 | 2.09 |
| 2022 | 4.39 | 0.23 | 66.21 | 567.37 | 10.5 | 3.2 |
| 2023 | 6.5 | 0.34 | 76.56 | 541.66 | 5.06 | 3.87 |
| 2024 | 2.87 | 0.15 | 60.63 | 506.8 | 20.51 | 3.28 |
| 2025 | 10.32 | 0.54 | 94.99 | 509.67 | 2.59 | 5.11 |
| 2026 | 2.87 | 0.15 | 33.81 | 521.51 | 3.61 | 1.78 |
| IS | 3.06 | 0.16 | 61.76 | 548.36 | 28.56 | 3.1 |
| semiOS | 7.64 | 0.4 | 64.41 | 515.57 | 3.61 | 3.44 |
| Total | 3.82 | 0.2 | 62.71 | 537.44 | 28.56 | 3.22 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="T"/>
      <Node type="rolling_delta" in="T" window="2|3|4" out="dT"/>
      <Node type="rolling_decay" in="dT" window="8" out="d"/>
      <Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
      <Node type="csrank" in="du" out="R"/>
      <Node type="flip" in="R" out="RN"/>
      <Node type="add" in="RN,RN" out="RN2"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="48|72|108" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="Phk,RHh" out="PBH"/>
      <Node type="add" in="Phk,RH2" out="PBH2"/>
      <Node type="add" in="RN2,PBH2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1279 · bitmeta · af-eth-flow-holding-8 select8 · set 7
- Title: robust_probe of idea 219 set 1
- Sentence: When the largest offshore exchange wallet quickly hands part of a coin's inventory to other wallets while more hot wallets take the coin in than send it, the coin is being readied for sale; short it, long the opposite.
- Params: `{"dT.window": "4", "Phy.window": "72"}`
- Pool corr: 0.4496791290182993  ·  mine: 0.9559551117328632
- IR estimated from pnl curve: 0.2529

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.06 | 0.16 | 60.37 | 545.41 | 29.68 | 3.04 | 25.0 | 25.0 |
| semiOS | 7.26 | 0.38 | 61.23 | 511.17 | 4.56 | 3.3 | 51.0 | 50.0 |
| Total | 3.63 | 0.19 | 60.72 | 534.0 | 29.68 | 3.14 | 33.0 | 33.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.34 | 0.07 | 42.89 | 571.83 | 29.68 | 2.05 |
| 2022 | 4.2 | 0.22 | 65.28 | 565.23 | 10.28 | 3.16 |
| 2023 | 6.5 | 0.34 | 76.05 | 538.97 | 5.2 | 3.87 |
| 2024 | 2.67 | 0.14 | 57.66 | 505.59 | 22.38 | 3.12 |
| 2025 | 10.13 | 0.53 | 94.32 | 505.12 | 2.24 | 5.12 |
| 2026 | 2.48 | 0.13 | 28.11 | 517.27 | 4.56 | 1.49 |
| IS | 3.06 | 0.16 | 60.37 | 545.41 | 29.68 | 3.04 |
| semiOS | 7.26 | 0.38 | 61.23 | 511.17 | 4.56 | 3.3 |
| Total | 3.63 | 0.19 | 60.72 | 534.0 | 29.68 | 3.14 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="T"/>
      <Node type="rolling_delta" in="T" window="2|3|4" out="dT"/>
      <Node type="rolling_decay" in="dT" window="8" out="d"/>
      <Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
      <Node type="csrank" in="du" out="R"/>
      <Node type="flip" in="R" out="RN"/>
      <Node type="add" in="RN,RN" out="RN2"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="48|72|108" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="Phk,RHh" out="PBH"/>
      <Node type="add" in="Phk,RH2" out="PBH2"/>
      <Node type="add" in="RN2,PBH2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1280 · bitmeta · af-eth-flow-holding-8 select8 · set 8
- Title: robust_probe of idea 219 set 1
- Sentence: When the largest offshore exchange wallet quickly hands part of a coin's inventory to other wallets while more hot wallets take the coin in than send it, the coin is being readied for sale; short it, long the opposite.
- Params: `{"dT.window": "4", "Phy.window": "108"}`
- Pool corr: 0.46883624652226324  ·  mine: 0.9088754483979377
- IR estimated from pnl curve: 0.2475

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.06 | 0.16 | 59.56 | 544.68 | 29.44 | 3.01 | 24.0 | 24.0 |
| semiOS | 7.07 | 0.37 | 60.59 | 508.62 | 3.78 | 3.28 | 49.0 | 48.0 |
| Total | 3.63 | 0.19 | 59.97 | 532.66 | 29.44 | 3.1 | 32.0 | 32.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.34 | 0.07 | 43.47 | 572.36 | 29.44 | 2.08 |
| 2022 | 4.01 | 0.21 | 63.61 | 564.67 | 10.77 | 3.09 |
| 2023 | 6.11 | 0.32 | 74.16 | 538.1 | 5.38 | 3.78 |
| 2024 | 2.67 | 0.14 | 57.43 | 503.55 | 21.73 | 3.12 |
| 2025 | 9.36 | 0.49 | 89.27 | 502.94 | 2.03 | 4.86 |
| 2026 | 2.87 | 0.15 | 31.87 | 514.32 | 3.78 | 1.7 |
| IS | 3.06 | 0.16 | 59.56 | 544.68 | 29.44 | 3.01 |
| semiOS | 7.07 | 0.37 | 60.59 | 508.62 | 3.78 | 3.28 |
| Total | 3.63 | 0.19 | 59.97 | 532.66 | 29.44 | 3.1 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="T"/>
      <Node type="rolling_delta" in="T" window="2|3|4" out="dT"/>
      <Node type="rolling_decay" in="dT" window="8" out="d"/>
      <Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
      <Node type="csrank" in="du" out="R"/>
      <Node type="flip" in="R" out="RN"/>
      <Node type="add" in="RN,RN" out="RN2"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="48|72|108" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="Phk,RHh" out="PBH"/>
      <Node type="add" in="Phk,RH2" out="PBH2"/>
      <Node type="add" in="RN2,PBH2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1292 · bitmeta · af-eth-cex-holding-3 select13 · set 0
- Title: robust_probe of idea 222 set 1
- Sentence: When Binance's largest cold wallet and the largest offshore exchange wallet both release part of a coin's inventory toward trading wallets, the coin is being readied for sale; short it while exchange inventory builds.
- Params: `{"dTc.window": "3", "do.window": "5"}`
- Pool corr: 0.4476572999613042  ·  mine: 0.9324005825453989

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.87 | 0.15 | 58.81 | 783.3 | 22.37 | 2.07 | 29.0 | 29.0 |
| semiOS | 8.98 | 0.47 | 75.97 | 750.36 | 3.73 | 2.78 | 55.0 | 55.0 |
| Total | 3.82 | 0.2 | 64.64 | 772.32 | 22.37 | 2.31 | 37.0 | 38.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.15 | 0.06 | 43.32 | 826.98 | 22.37 | 1.44 |
| 2022 | 4.2 | 0.22 | 60.15 | 794.0 | 7.43 | 2.08 |
| 2023 | 6.3 | 0.33 | 68.72 | 779.65 | 4.48 | 2.41 |
| 2024 | 3.82 | 0.2 | 63.7 | 732.48 | 8.27 | 2.38 |
| 2025 | 11.08 | 0.58 | 97.03 | 737.94 | 2.0 | 3.6 |
| 2026 | 5.16 | 0.27 | 54.91 | 762.85 | 3.73 | 1.97 |
| IS | 2.87 | 0.15 | 58.81 | 783.3 | 22.37 | 2.07 |
| semiOS | 8.98 | 0.47 | 75.97 | 750.36 | 3.73 | 2.78 |
| Total | 3.82 | 0.2 | 64.64 | 772.32 | 22.37 | 2.31 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="3|4|6" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="3" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="5|8|12" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="Rc2,RH2" out="CH"/>
      <Node type="add" in="CH,Ro2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1293 · bitmeta · af-eth-cex-holding-3 select13 · set 1
- Title: robust_probe of idea 222 set 1
- Sentence: When Binance's largest cold wallet and the largest offshore exchange wallet both release part of a coin's inventory toward trading wallets, the coin is being readied for sale; short it while exchange inventory builds.
- Params: `{"dTc.window": "3", "do.window": "8"}`
- Pool corr: 0.45993813047049137  ·  mine: 0.9647725743855042

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.44 | 0.18 | 65.85 | 620.21 | 23.48 | 2.93 | 29.0 | 29.0 |
| semiOS | 8.6 | 0.45 | 73.94 | 585.28 | 3.44 | 3.48 | 54.0 | 55.0 |
| Total | 4.2 | 0.22 | 68.62 | 608.56 | 23.48 | 3.12 | 37.0 | 37.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.72 | 0.09 | 61.79 | 666.85 | 23.48 | 2.54 |
| 2022 | 4.01 | 0.21 | 62.02 | 626.79 | 9.37 | 2.71 |
| 2023 | 6.11 | 0.32 | 67.24 | 614.18 | 4.49 | 3.0 |
| 2024 | 4.78 | 0.25 | 72.81 | 572.96 | 7.0 | 3.48 |
| 2025 | 10.89 | 0.57 | 94.37 | 574.34 | 2.72 | 4.5 |
| 2026 | 4.78 | 0.25 | 53.47 | 596.26 | 3.44 | 2.46 |
| IS | 3.44 | 0.18 | 65.85 | 620.21 | 23.48 | 2.93 |
| semiOS | 8.6 | 0.45 | 73.94 | 585.28 | 3.44 | 3.48 |
| Total | 4.2 | 0.22 | 68.62 | 608.56 | 23.48 | 3.12 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="3|4|6" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="3" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="5|8|12" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="Rc2,RH2" out="CH"/>
      <Node type="add" in="CH,Ro2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1294 · bitmeta · af-eth-cex-holding-3 select13 · set 2
- Title: robust_probe of idea 222 set 1
- Sentence: When Binance's largest cold wallet and the largest offshore exchange wallet both release part of a coin's inventory toward trading wallets, the coin is being readied for sale; short it while exchange inventory builds.
- Params: `{"dTc.window": "3", "do.window": "12"}`
- Pool corr: 0.48080798804531344  ·  mine: 0.944883126124492

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.25 | 0.17 | 60.34 | 507.79 | 30.71 | 3.29 | 29.0 | 28.0 |
| semiOS | 8.41 | 0.44 | 71.62 | 471.5 | 2.87 | 4.18 | 54.0 | 54.0 |
| Total | 4.01 | 0.21 | 64.19 | 495.7 | 30.71 | 3.59 | 37.0 | 37.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.34 | 0.07 | 47.19 | 554.61 | 30.71 | 2.33 |
| 2022 | 4.01 | 0.21 | 65.3 | 511.23 | 9.53 | 3.5 |
| 2023 | 5.92 | 0.31 | 65.52 | 501.03 | 3.83 | 3.58 |
| 2024 | 4.59 | 0.24 | 63.95 | 464.25 | 8.06 | 3.77 |
| 2025 | 10.32 | 0.54 | 91.59 | 462.21 | 2.87 | 5.43 |
| 2026 | 4.78 | 0.25 | 51.62 | 480.84 | 2.61 | 2.94 |
| IS | 3.25 | 0.17 | 60.34 | 507.79 | 30.71 | 3.29 |
| semiOS | 8.41 | 0.44 | 71.62 | 471.5 | 2.87 | 4.18 |
| Total | 4.01 | 0.21 | 64.19 | 495.7 | 30.71 | 3.59 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="3|4|6" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="3" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="5|8|12" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="Rc2,RH2" out="CH"/>
      <Node type="add" in="CH,Ro2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1295 · bitmeta · af-eth-cex-holding-3 select13 · set 3
- Title: robust_probe of idea 222 set 1
- Sentence: When Binance's largest cold wallet and the largest offshore exchange wallet both release part of a coin's inventory toward trading wallets, the coin is being readied for sale; short it while exchange inventory builds.
- Params: `{"dTc.window": "4", "do.window": "5"}`
- Pool corr: 0.44488411838619724  ·  mine: 0.9334555992930657
- IR estimated from pnl curve: 0.2863

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.87 | 0.15 | 58.26 | 782.33 | 22.07 | 2.05 | 29.0 | 29.0 |
| semiOS | 8.98 | 0.47 | 76.28 | 749.7 | 3.75 | 2.8 | 55.0 | 55.0 |
| Total | 3.63 | 0.19 | 64.37 | 771.45 | 22.07 | 2.31 | 37.0 | 38.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.15 | 0.06 | 43.31 | 824.95 | 22.07 | 1.44 |
| 2022 | 4.2 | 0.22 | 59.7 | 793.38 | 7.56 | 2.06 |
| 2023 | 6.3 | 0.33 | 67.39 | 778.7 | 4.62 | 2.37 |
| 2024 | 3.82 | 0.2 | 63.29 | 732.23 | 8.49 | 2.37 |
| 2025 | 11.08 | 0.58 | 97.28 | 737.23 | 2.01 | 3.62 |
| 2026 | 5.16 | 0.27 | 55.26 | 762.22 | 3.75 | 1.99 |
| IS | 2.87 | 0.15 | 58.26 | 782.33 | 22.07 | 2.05 |
| semiOS | 8.98 | 0.47 | 76.28 | 749.7 | 3.75 | 2.8 |
| Total | 3.63 | 0.19 | 64.37 | 771.45 | 22.07 | 2.31 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="3|4|6" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="3" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="5|8|12" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="Rc2,RH2" out="CH"/>
      <Node type="add" in="CH,Ro2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1296 · bitmeta · af-eth-cex-holding-3 select13 · set 4
- Title: robust_probe of idea 222 set 1
- Sentence: When Binance's largest cold wallet and the largest offshore exchange wallet both release part of a coin's inventory toward trading wallets, the coin is being readied for sale; short it while exchange inventory builds.
- Params: `{"dTc.window": "4", "do.window": "8"}`
- Pool corr: 0.45730410464534943  ·  mine: 0.9658428960267001

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.44 | 0.18 | 65.24 | 619.17 | 23.17 | 2.9 | 29.0 | 29.0 |
| semiOS | 8.6 | 0.45 | 74.26 | 584.71 | 3.47 | 3.5 | 54.0 | 55.0 |
| Total | 4.2 | 0.22 | 68.32 | 607.68 | 23.17 | 3.1 | 37.0 | 37.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.72 | 0.09 | 61.52 | 664.91 | 23.17 | 2.53 |
| 2022 | 4.01 | 0.21 | 61.57 | 626.11 | 9.51 | 2.69 |
| 2023 | 5.92 | 0.31 | 65.91 | 613.19 | 4.54 | 2.94 |
| 2024 | 4.78 | 0.25 | 72.42 | 572.4 | 7.22 | 3.47 |
| 2025 | 10.89 | 0.57 | 94.62 | 573.78 | 2.72 | 4.52 |
| 2026 | 4.78 | 0.25 | 53.86 | 595.69 | 3.47 | 2.48 |
| IS | 3.44 | 0.18 | 65.24 | 619.17 | 23.17 | 2.9 |
| semiOS | 8.6 | 0.45 | 74.26 | 584.71 | 3.47 | 3.5 |
| Total | 4.2 | 0.22 | 68.32 | 607.68 | 23.17 | 3.1 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="3|4|6" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="3" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="5|8|12" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="Rc2,RH2" out="CH"/>
      <Node type="add" in="CH,Ro2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1297 · bitmeta · af-eth-cex-holding-3 select13 · set 5
- Title: robust_probe of idea 222 set 1
- Sentence: When Binance's largest cold wallet and the largest offshore exchange wallet both release part of a coin's inventory toward trading wallets, the coin is being readied for sale; short it while exchange inventory builds.
- Params: `{"dTc.window": "4", "do.window": "12"}`
- Pool corr: 0.47628565736851397  ·  mine: 0.9462668320525164

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.25 | 0.17 | 59.75 | 506.3 | 30.43 | 3.27 | 29.0 | 28.0 |
| semiOS | 8.41 | 0.44 | 71.94 | 470.6 | 2.86 | 4.22 | 54.0 | 54.0 |
| Total | 3.82 | 0.2 | 63.91 | 494.4 | 30.43 | 3.59 | 37.0 | 37.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.34 | 0.07 | 46.94 | 553.07 | 30.43 | 2.33 |
| 2022 | 4.01 | 0.21 | 64.91 | 509.59 | 9.62 | 3.49 |
| 2023 | 5.73 | 0.3 | 64.18 | 499.39 | 3.99 | 3.52 |
| 2024 | 4.39 | 0.23 | 63.57 | 463.11 | 8.33 | 3.76 |
| 2025 | 10.51 | 0.55 | 91.85 | 461.25 | 2.86 | 5.46 |
| 2026 | 4.78 | 0.25 | 52.0 | 479.99 | 2.6 | 2.97 |
| IS | 3.25 | 0.17 | 59.75 | 506.3 | 30.43 | 3.27 |
| semiOS | 8.41 | 0.44 | 71.94 | 470.6 | 2.86 | 4.22 |
| Total | 3.82 | 0.2 | 63.91 | 494.4 | 30.43 | 3.59 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="3|4|6" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="3" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="5|8|12" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="Rc2,RH2" out="CH"/>
      <Node type="add" in="CH,Ro2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1298 · bitmeta · af-eth-cex-holding-3 select13 · set 6
- Title: robust_probe of idea 222 set 1
- Sentence: When Binance's largest cold wallet and the largest offshore exchange wallet both release part of a coin's inventory toward trading wallets, the coin is being readied for sale; short it while exchange inventory builds.
- Params: `{"dTc.window": "6", "do.window": "5"}`
- Pool corr: 0.4399993363394215  ·  mine: 0.9315412670229584
- IR estimated from pnl curve: 0.2840

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.87 | 0.15 | 57.2 | 781.37 | 22.64 | 2.02 | 29.0 | 29.0 |
| semiOS | 8.98 | 0.47 | 77.0 | 748.38 | 3.71 | 2.84 | 55.0 | 55.0 |
| Total | 3.63 | 0.19 | 63.9 | 770.37 | 22.64 | 2.3 | 37.0 | 38.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 0.96 | 0.05 | 38.36 | 824.8 | 22.64 | 1.27 |
| 2022 | 4.01 | 0.21 | 57.99 | 792.45 | 7.68 | 2.0 |
| 2023 | 6.11 | 0.32 | 66.62 | 776.75 | 4.93 | 2.35 |
| 2024 | 4.2 | 0.22 | 66.46 | 731.38 | 8.55 | 2.49 |
| 2025 | 11.08 | 0.58 | 98.43 | 735.69 | 1.97 | 3.67 |
| 2026 | 5.16 | 0.27 | 55.56 | 761.12 | 3.71 | 2.0 |
| IS | 2.87 | 0.15 | 57.2 | 781.37 | 22.64 | 2.02 |
| semiOS | 8.98 | 0.47 | 77.0 | 748.38 | 3.71 | 2.84 |
| Total | 3.63 | 0.19 | 63.9 | 770.37 | 22.64 | 2.3 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="3|4|6" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="3" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="5|8|12" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="Rc2,RH2" out="CH"/>
      <Node type="add" in="CH,Ro2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1299 · bitmeta · af-eth-cex-holding-3 select13 · set 7
- Title: robust_probe of idea 222 set 1
- Sentence: When Binance's largest cold wallet and the largest offshore exchange wallet both release part of a coin's inventory toward trading wallets, the coin is being readied for sale; short it while exchange inventory builds.
- Params: `{"dTc.window": "6", "do.window": "8"}`
- Pool corr: 0.45162862990577024  ·  mine: 0.963751913359286

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.44 | 0.18 | 63.19 | 618.48 | 23.78 | 2.82 | 29.0 | 29.0 |
| semiOS | 8.79 | 0.46 | 74.88 | 583.63 | 3.42 | 3.54 | 54.0 | 55.0 |
| Total | 4.2 | 0.22 | 67.16 | 606.86 | 23.78 | 3.06 | 37.0 | 37.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.53 | 0.08 | 56.45 | 665.59 | 23.78 | 2.32 |
| 2022 | 4.01 | 0.21 | 59.79 | 625.35 | 9.69 | 2.62 |
| 2023 | 5.73 | 0.3 | 65.04 | 611.71 | 4.78 | 2.91 |
| 2024 | 4.78 | 0.25 | 71.93 | 571.22 | 7.27 | 3.45 |
| 2025 | 11.08 | 0.58 | 95.76 | 572.52 | 2.69 | 4.58 |
| 2026 | 4.78 | 0.25 | 53.97 | 594.79 | 3.42 | 2.49 |
| IS | 3.44 | 0.18 | 63.19 | 618.48 | 23.78 | 2.82 |
| semiOS | 8.79 | 0.46 | 74.88 | 583.63 | 3.42 | 3.54 |
| Total | 4.2 | 0.22 | 67.16 | 606.86 | 23.78 | 3.06 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="3|4|6" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="3" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="5|8|12" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="Rc2,RH2" out="CH"/>
      <Node type="add" in="CH,Ro2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1300 · bitmeta · af-eth-cex-holding-3 select13 · set 8
- Title: robust_probe of idea 222 set 1
- Sentence: When Binance's largest cold wallet and the largest offshore exchange wallet both release part of a coin's inventory toward trading wallets, the coin is being readied for sale; short it while exchange inventory builds.
- Params: `{"dTc.window": "6", "do.window": "12"}`
- Pool corr: 0.4692225420364056  ·  mine: 0.9456023607138944

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.06 | 0.16 | 57.62 | 505.76 | 31.06 | 3.16 | 29.0 | 28.0 |
| semiOS | 8.41 | 0.44 | 72.52 | 469.58 | 2.81 | 4.26 | 54.0 | 54.0 |
| Total | 3.82 | 0.2 | 62.68 | 493.7 | 31.06 | 3.53 | 37.0 | 37.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.15 | 0.06 | 41.76 | 553.75 | 31.06 | 2.07 |
| 2022 | 4.01 | 0.21 | 63.02 | 509.11 | 10.02 | 3.39 |
| 2023 | 5.73 | 0.3 | 63.24 | 497.97 | 4.24 | 3.48 |
| 2024 | 4.39 | 0.23 | 63.06 | 462.19 | 8.41 | 3.74 |
| 2025 | 10.51 | 0.55 | 92.95 | 460.14 | 2.81 | 5.53 |
| 2026 | 4.78 | 0.25 | 52.06 | 479.05 | 2.66 | 2.98 |
| IS | 3.06 | 0.16 | 57.62 | 505.76 | 31.06 | 3.16 |
| semiOS | 8.41 | 0.44 | 72.52 | 469.58 | 2.81 | 4.26 |
| Total | 3.82 | 0.2 | 62.68 | 493.7 | 31.06 | 3.53 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="3|4|6" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="3" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="5|8|12" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="Rc2,RH2" out="CH"/>
      <Node type="add" in="CH,Ro2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1406 · bitmeta · af-eth-cex-holding-3 select26 · set 3
- Title: near pass 1392 (hot-wallet inventory, pool corr 0.504) with the Binance top-share leg at x1 and or an all-venue inventory leg x1, Δ4|6h
- Sentence: When Binance's largest wallets hand part of a coin's inventory to trading wallets while the coin's inventory on its hot exchange wallets builds against its month, it is being readied for sale; short it, long the coins leaving.
- Params: `{"dTo.window": "4", "s.in": "Ro2,CGH"}`
- Pool corr: 0.4752412824689275  ·  mine: 0.9545320048350342

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.06 | 0.16 | 53.81 | 501.04 | 21.3 | 3.0 | 29.0 | 28.0 |
| semiOS | 9.36 | 0.49 | 73.58 | 481.6 | 2.38 | 4.21 | 54.0 | 55.0 |
| Total | 3.82 | 0.2 | 60.39 | 494.55 | 21.3 | 3.4 | 37.0 | 37.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 0.76 | 0.04 | 26.24 | 544.79 | 21.3 | 1.32 |
| 2022 | 4.01 | 0.21 | 57.41 | 492.01 | 8.19 | 3.2 |
| 2023 | 5.73 | 0.3 | 65.99 | 495.75 | 3.07 | 3.65 |
| 2024 | 3.63 | 0.19 | 65.58 | 471.52 | 12.1 | 3.81 |
| 2025 | 11.46 | 0.6 | 93.57 | 472.49 | 1.97 | 5.43 |
| 2026 | 5.35 | 0.28 | 53.54 | 490.75 | 2.38 | 2.99 |
| IS | 3.06 | 0.16 | 53.81 | 501.04 | 21.3 | 3.0 |
| semiOS | 9.36 | 0.49 | 73.58 | 481.6 | 2.38 | 4.21 |
| Total | 3.82 | 0.2 | 60.39 | 494.55 | 21.3 | 3.4 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="4|6" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="4" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="hot" out="Hg"/>
      <Node type="rolling_zscore" in="Hg" window="720" out="ZHg"/>
      <Node type="universe" in="ZHg" universeId="MinCap20MVol2M_NF10" out="UHg"/>
      <Node type="csrank" in="UHg" out="RHg"/>
      <Node type="add" in="RHg,RHg" out="RG2"/>
      <Node type="add" in="Rc2,RG2" out="CG"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="CG,RHh" out="CGH"/>
      <Node type="add" in="Ro2,CG|RoN,CG|RoN,CGH|Ro2,CGH" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1410 · bitmeta · af-eth-cex-holding-3 select26 · set 7
- Title: near pass 1392 (hot-wallet inventory, pool corr 0.504) with the Binance top-share leg at x1 and or an all-venue inventory leg x1, Δ4|6h
- Sentence: When Binance's largest wallets hand part of a coin's inventory to trading wallets while the coin's inventory on its hot exchange wallets builds against its month, it is being readied for sale; short it, long the coins leaving.
- Params: `{"dTo.window": "6", "s.in": "Ro2,CGH"}`
- Pool corr: 0.4610862805579222  ·  mine: 0.9134459813432052
- IR estimated from pnl curve: 0.2639

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.87 | 0.15 | 49.3 | 441.15 | 20.88 | 3.12 | 29.0 | 28.0 |
| semiOS | 8.41 | 0.44 | 67.47 | 417.76 | 2.49 | 4.45 | 54.0 | 55.0 |
| Total | 3.63 | 0.19 | 55.34 | 433.34 | 20.88 | 3.57 | 37.0 | 37.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 0.76 | 0.04 | 23.75 | 486.9 | 20.88 | 1.34 |
| 2022 | 3.63 | 0.19 | 52.44 | 432.49 | 8.15 | 3.32 |
| 2023 | 5.54 | 0.29 | 62.28 | 433.91 | 3.15 | 3.93 |
| 2024 | 3.25 | 0.17 | 58.7 | 411.2 | 12.84 | 3.91 |
| 2025 | 10.32 | 0.54 | 86.07 | 409.38 | 1.83 | 5.76 |
| 2026 | 4.78 | 0.25 | 48.83 | 426.17 | 2.49 | 3.14 |
| IS | 2.87 | 0.15 | 49.3 | 441.15 | 20.88 | 3.12 |
| semiOS | 8.41 | 0.44 | 67.47 | 417.76 | 2.49 | 4.45 |
| Total | 3.63 | 0.19 | 55.34 | 433.34 | 20.88 | 3.57 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="4|6" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="4" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="hot" out="Hg"/>
      <Node type="rolling_zscore" in="Hg" window="720" out="ZHg"/>
      <Node type="universe" in="ZHg" universeId="MinCap20MVol2M_NF10" out="UHg"/>
      <Node type="csrank" in="UHg" out="RHg"/>
      <Node type="add" in="RHg,RHg" out="RG2"/>
      <Node type="add" in="Rc2,RG2" out="CG"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="CG,RHh" out="CGH"/>
      <Node type="add" in="Ro2,CG|RoN,CG|RoN,CGH|Ro2,CGH" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1413 · bitmeta · af-eth-cex-holding-3 select27 · set 2
- Title: Binance top share falling x1|x2 + cold top share x2 + hot-wallet and other-wallet inventory z720 together, to spread the book away from the Binance-flow pool
- Sentence: When Binance's largest wallets hand part of a coin's inventory to trading wallets while both its hot-wallet and its other exchange-wallet inventory build against their month, the coin is being readied for sale; short it, long the coins leaving.
- Params: `{"ZHoth.window": "1080", "s.in": "RoN,CHO"}`
- Pool corr: 0.4467213549554009  ·  mine: 0.811143136908659

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.25 | 0.17 | 60.79 | 486.4 | 14.26 | 3.44 | 28.0 | 28.0 |
| semiOS | 8.02 | 0.42 | 62.25 | 472.14 | 2.53 | 3.62 | 54.0 | 53.0 |
| Total | 3.82 | 0.2 | 61.27 | 481.66 | 14.26 | 3.5 | 36.0 | 36.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.1 | 0.11 | 61.07 | 528.78 | 14.26 | 3.16 |
| 2022 | 4.01 | 0.21 | 62.09 | 498.28 | 9.34 | 3.41 |
| 2023 | 4.97 | 0.26 | 57.98 | 473.16 | 4.55 | 3.36 |
| 2024 | 3.44 | 0.18 | 62.04 | 445.44 | 13.45 | 3.82 |
| 2025 | 10.13 | 0.53 | 82.17 | 467.74 | 1.44 | 4.81 |
| 2026 | 4.2 | 0.22 | 42.29 | 476.57 | 2.53 | 2.43 |
| IS | 3.25 | 0.17 | 60.79 | 486.4 | 14.26 | 3.44 |
| semiOS | 8.02 | 0.42 | 62.25 | 472.14 | 2.53 | 3.62 |
| Total | 3.82 | 0.2 | 61.27 | 481.66 | 14.26 | 3.5 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="4" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="4" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="hot" out="Hhot"/>
      <Node type="rolling_zscore" in="Hhot" window="720" out="ZHhot"/>
      <Node type="universe" in="ZHhot" universeId="MinCap20MVol2M_NF10" out="UHhot"/>
      <Node type="csrank" in="UHhot" out="RHhot"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="other" out="Hoth"/>
      <Node type="rolling_zscore" in="Hoth" window="720|1080" out="ZHoth"/>
      <Node type="universe" in="ZHoth" universeId="MinCap20MVol2M_NF10" out="UHoth"/>
      <Node type="csrank" in="UHoth" out="RHoth"/>
      <Node type="add" in="RHhot,RHoth" out="HO"/>
      <Node type="add" in="Rc2,HO" out="CHO"/>
      <Node type="add" in="RoN,CHO|Ro2,CHO" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1421 · bitmeta · af-eth-cex-holding-3 select30 · set 0
- Title: robustness probe of idea 240 set 1 (offshore top share x2 + cold + other-wallet inventory x2 + all-venue inventory), Δ2|3|4 x other z 720|1080|1620
- Sentence: When the largest offshore exchange wallets hand part of a coin's inventory to trading wallets while the coin's inventory on exchanges' other wallets builds against its recent months, it is being readied for sale; short it, long the coins leaving.
- Params: `{"dTo.window": "2", "ZHoth.window": "720"}`
- Pool corr: 0.41394087913723815  ·  mine: 0.9303670410413426
- IR estimated from pnl curve: 0.2489

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.25 | 0.17 | 64.54 | 682.29 | 17.83 | 2.6 | 28.0 | 28.0 |
| semiOS | 7.26 | 0.38 | 58.64 | 639.38 | 5.19 | 2.52 | 53.0 | 53.0 |
| Total | 3.63 | 0.19 | 62.65 | 667.97 | 17.83 | 2.57 | 36.0 | 36.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.91 | 0.1 | 65.26 | 706.93 | 17.83 | 2.53 |
| 2022 | 4.39 | 0.23 | 66.08 | 707.77 | 8.66 | 2.56 |
| 2023 | 6.3 | 0.33 | 65.24 | 680.34 | 4.21 | 2.63 |
| 2024 | 3.25 | 0.17 | 62.06 | 633.97 | 9.15 | 2.68 |
| 2025 | 9.36 | 0.49 | 76.91 | 636.39 | 2.12 | 3.31 |
| 2026 | 3.82 | 0.2 | 40.36 | 642.42 | 5.19 | 1.72 |
| IS | 3.25 | 0.17 | 64.54 | 682.29 | 17.83 | 2.6 |
| semiOS | 7.26 | 0.38 | 58.64 | 639.38 | 5.19 | 2.52 |
| Total | 3.63 | 0.19 | 62.65 | 667.97 | 17.83 | 2.57 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="2|3|4" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="4" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="other" out="Hoth"/>
      <Node type="rolling_zscore" in="Hoth" window="720|1080|1620" out="ZHoth"/>
      <Node type="universe" in="ZHoth" universeId="MinCap20MVol2M_NF10" out="UHoth"/>
      <Node type="csrank" in="UHoth" out="RHoth"/>
      <Node type="add" in="RHoth,RHoth" out="RO2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RO2,RHh" out="ROH"/>
      <Node type="add" in="Rc2,RO2" out="CO"/>
      <Node type="add" in="Rc2,ROH" out="COH"/>
      <Node type="add" in="Ro2,COH" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1422 · bitmeta · af-eth-cex-holding-3 select30 · set 1
- Title: robustness probe of idea 240 set 1 (offshore top share x2 + cold + other-wallet inventory x2 + all-venue inventory), Δ2|3|4 x other z 720|1080|1620
- Sentence: When the largest offshore exchange wallets hand part of a coin's inventory to trading wallets while the coin's inventory on exchanges' other wallets builds against its recent months, it is being readied for sale; short it, long the coins leaving.
- Params: `{"dTo.window": "2", "ZHoth.window": "1080"}`
- Pool corr: 0.41536409031820015  ·  mine: 0.9499229633431853

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.25 | 0.17 | 65.72 | 678.4 | 19.4 | 2.66 | 28.0 | 28.0 |
| semiOS | 7.45 | 0.39 | 59.28 | 634.38 | 3.77 | 2.56 | 54.0 | 53.0 |
| Total | 3.82 | 0.2 | 63.65 | 663.71 | 19.4 | 2.63 | 37.0 | 36.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.91 | 0.1 | 67.41 | 709.9 | 19.4 | 2.6 |
| 2022 | 4.59 | 0.24 | 70.58 | 699.7 | 8.42 | 2.76 |
| 2023 | 5.54 | 0.29 | 59.18 | 673.63 | 5.01 | 2.41 |
| 2024 | 3.63 | 0.19 | 66.21 | 630.21 | 8.48 | 2.88 |
| 2025 | 9.55 | 0.5 | 79.27 | 631.64 | 2.17 | 3.44 |
| 2026 | 3.63 | 0.19 | 39.27 | 637.16 | 3.77 | 1.69 |
| IS | 3.25 | 0.17 | 65.72 | 678.4 | 19.4 | 2.66 |
| semiOS | 7.45 | 0.39 | 59.28 | 634.38 | 3.77 | 2.56 |
| Total | 3.82 | 0.2 | 63.65 | 663.71 | 19.4 | 2.63 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="2|3|4" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="4" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="other" out="Hoth"/>
      <Node type="rolling_zscore" in="Hoth" window="720|1080|1620" out="ZHoth"/>
      <Node type="universe" in="ZHoth" universeId="MinCap20MVol2M_NF10" out="UHoth"/>
      <Node type="csrank" in="UHoth" out="RHoth"/>
      <Node type="add" in="RHoth,RHoth" out="RO2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RO2,RHh" out="ROH"/>
      <Node type="add" in="Rc2,RO2" out="CO"/>
      <Node type="add" in="Rc2,ROH" out="COH"/>
      <Node type="add" in="Ro2,COH" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1423 · bitmeta · af-eth-cex-holding-3 select30 · set 2
- Title: robustness probe of idea 240 set 1 (offshore top share x2 + cold + other-wallet inventory x2 + all-venue inventory), Δ2|3|4 x other z 720|1080|1620
- Sentence: When the largest offshore exchange wallets hand part of a coin's inventory to trading wallets while the coin's inventory on exchanges' other wallets builds against its recent months, it is being readied for sale; short it, long the coins leaving.
- Params: `{"dTo.window": "2", "ZHoth.window": "1620"}`
- Pool corr: 0.4054500690773645  ·  mine: 0.9226908403421518
- IR estimated from pnl curve: 0.2477

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.25 | 0.17 | 63.71 | 673.32 | 20.49 | 2.6 | 28.0 | 28.0 |
| semiOS | 7.26 | 0.38 | 59.62 | 634.06 | 3.95 | 2.58 | 54.0 | 54.0 |
| Total | 3.63 | 0.19 | 62.42 | 660.22 | 20.49 | 2.59 | 37.0 | 37.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.72 | 0.09 | 61.51 | 698.72 | 20.49 | 2.41 |
| 2022 | 4.59 | 0.24 | 68.82 | 694.56 | 7.83 | 2.71 |
| 2023 | 5.35 | 0.28 | 57.59 | 670.13 | 4.99 | 2.35 |
| 2024 | 3.63 | 0.19 | 67.4 | 629.72 | 9.59 | 2.93 |
| 2025 | 9.17 | 0.48 | 79.08 | 632.03 | 1.94 | 3.43 |
| 2026 | 3.82 | 0.2 | 40.14 | 636.13 | 3.95 | 1.73 |
| IS | 3.25 | 0.17 | 63.71 | 673.32 | 20.49 | 2.6 |
| semiOS | 7.26 | 0.38 | 59.62 | 634.06 | 3.95 | 2.58 |
| Total | 3.63 | 0.19 | 62.42 | 660.22 | 20.49 | 2.59 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="2|3|4" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="4" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="other" out="Hoth"/>
      <Node type="rolling_zscore" in="Hoth" window="720|1080|1620" out="ZHoth"/>
      <Node type="universe" in="ZHoth" universeId="MinCap20MVol2M_NF10" out="UHoth"/>
      <Node type="csrank" in="UHoth" out="RHoth"/>
      <Node type="add" in="RHoth,RHoth" out="RO2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RO2,RHh" out="ROH"/>
      <Node type="add" in="Rc2,RO2" out="CO"/>
      <Node type="add" in="Rc2,ROH" out="COH"/>
      <Node type="add" in="Ro2,COH" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1425 · bitmeta · af-eth-cex-holding-3 select30 · set 4
- Title: robustness probe of idea 240 set 1 (offshore top share x2 + cold + other-wallet inventory x2 + all-venue inventory), Δ2|3|4 x other z 720|1080|1620
- Sentence: When the largest offshore exchange wallets hand part of a coin's inventory to trading wallets while the coin's inventory on exchanges' other wallets builds against its recent months, it is being readied for sale; short it, long the coins leaving.
- Params: `{"dTo.window": "3", "ZHoth.window": "1080"}`
- Pool corr: 0.4210026142663482  ·  mine: 0.9591113296092146
- IR estimated from pnl curve: 0.2411

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.25 | 0.17 | 66.46 | 577.24 | 20.58 | 3.16 | 28.0 | 28.0 |
| semiOS | 7.07 | 0.37 | 55.6 | 532.69 | 3.77 | 2.86 | 54.0 | 53.0 |
| Total | 3.63 | 0.19 | 62.92 | 562.38 | 20.58 | 3.07 | 37.0 | 36.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.91 | 0.1 | 71.33 | 609.06 | 20.58 | 3.21 |
| 2022 | 4.39 | 0.23 | 68.2 | 597.87 | 10.2 | 3.13 |
| 2023 | 5.35 | 0.28 | 56.31 | 572.12 | 4.76 | 2.7 |
| 2024 | 3.63 | 0.19 | 70.49 | 529.82 | 9.83 | 3.65 |
| 2025 | 9.17 | 0.48 | 74.56 | 530.39 | 2.0 | 3.85 |
| 2026 | 3.44 | 0.18 | 36.61 | 535.03 | 3.77 | 1.87 |
| IS | 3.25 | 0.17 | 66.46 | 577.24 | 20.58 | 3.16 |
| semiOS | 7.07 | 0.37 | 55.6 | 532.69 | 3.77 | 2.86 |
| Total | 3.63 | 0.19 | 62.92 | 562.38 | 20.58 | 3.07 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="2|3|4" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="4" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="other" out="Hoth"/>
      <Node type="rolling_zscore" in="Hoth" window="720|1080|1620" out="ZHoth"/>
      <Node type="universe" in="ZHoth" universeId="MinCap20MVol2M_NF10" out="UHoth"/>
      <Node type="csrank" in="UHoth" out="RHoth"/>
      <Node type="add" in="RHoth,RHoth" out="RO2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RO2,RHh" out="ROH"/>
      <Node type="add" in="Rc2,RO2" out="CO"/>
      <Node type="add" in="Rc2,ROH" out="COH"/>
      <Node type="add" in="Ro2,COH" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1430 · bitmeta · af-eth-cex-holding-3 select31 · set 0
- Title: set 1420 + hot-wallet inventory x1 to lift IR, other z 1080, offshore Δ3|4h
- Sentence: When the largest offshore exchange wallets hand part of a coin's inventory to trading wallets while the coin's inventory on exchanges' other wallets builds against its recent months, it is being readied for sale; short it, long the coins leaving.
- Params: `{"dTo.window": "3"}`
- Pool corr: 0.39395658824325647  ·  mine: 0.9303670410413426

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.44 | 0.18 | 67.72 | 545.23 | 18.46 | 3.41 | 28.0 | 28.0 |
| semiOS | 7.83 | 0.41 | 61.4 | 516.61 | 3.42 | 3.26 | 54.0 | 53.0 |
| Total | 4.01 | 0.21 | 65.68 | 535.7 | 18.46 | 3.36 | 37.0 | 36.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.1 | 0.11 | 73.89 | 576.51 | 18.46 | 3.51 |
| 2022 | 4.39 | 0.23 | 69.86 | 562.2 | 9.95 | 3.4 |
| 2023 | 5.54 | 0.29 | 59.01 | 543.17 | 4.52 | 2.98 |
| 2024 | 3.63 | 0.19 | 68.59 | 499.03 | 12.37 | 3.77 |
| 2025 | 9.93 | 0.52 | 77.86 | 515.04 | 2.04 | 4.14 |
| 2026 | 4.2 | 0.22 | 44.9 | 518.22 | 3.42 | 2.37 |
| IS | 3.44 | 0.18 | 67.72 | 545.23 | 18.46 | 3.41 |
| semiOS | 7.83 | 0.41 | 61.4 | 516.61 | 3.42 | 3.26 |
| Total | 4.01 | 0.21 | 65.68 | 535.7 | 18.46 | 3.36 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="3|4" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="4" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="other" out="Hoth"/>
      <Node type="rolling_zscore" in="Hoth" window="1080" out="ZHoth"/>
      <Node type="universe" in="ZHoth" universeId="MinCap20MVol2M_NF10" out="UHoth"/>
      <Node type="csrank" in="UHoth" out="RHoth"/>
      <Node type="add" in="RHoth,RHoth" out="RO2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="hot" out="Hhot"/>
      <Node type="rolling_zscore" in="Hhot" window="720" out="ZHhot"/>
      <Node type="universe" in="ZHhot" universeId="MinCap20MVol2M_NF10" out="UHhot"/>
      <Node type="csrank" in="UHhot" out="RHhot"/>
      <Node type="add" in="RHh,RHhot" out="HH"/>
      <Node type="add" in="RO2,HH" out="ROH"/>
      <Node type="add" in="Rc2,RO2" out="CO"/>
      <Node type="add" in="Rc2,ROH" out="COH"/>
      <Node type="add" in="Ro2,COH" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1431 · bitmeta · af-eth-cex-holding-3 select31 · set 1
- Title: set 1420 + hot-wallet inventory x1 to lift IR, other z 1080, offshore Δ3|4h
- Sentence: When the largest offshore exchange wallets hand part of a coin's inventory to trading wallets while the coin's inventory on exchanges' other wallets builds against its recent months, it is being readied for sale; short it, long the coins leaving.
- Params: `{"dTo.window": "4"}`
- Pool corr: 0.388399470615418  ·  mine: 0.9052947632862741
- IR estimated from pnl curve: 0.2740

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.25 | 0.17 | 60.13 | 494.64 | 20.78 | 3.35 | 28.0 | 28.0 |
| semiOS | 7.45 | 0.39 | 57.88 | 463.1 | 3.79 | 3.42 | 54.0 | 53.0 |
| Total | 3.63 | 0.19 | 59.45 | 484.14 | 20.78 | 3.38 | 37.0 | 36.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.72 | 0.09 | 54.07 | 529.51 | 20.78 | 2.8 |
| 2022 | 4.01 | 0.21 | 64.02 | 510.42 | 10.1 | 3.44 |
| 2023 | 5.54 | 0.29 | 59.45 | 489.94 | 4.14 | 3.32 |
| 2024 | 3.44 | 0.18 | 63.43 | 448.72 | 13.49 | 3.87 |
| 2025 | 9.55 | 0.5 | 74.62 | 461.43 | 1.95 | 4.43 |
| 2026 | 3.82 | 0.2 | 41.11 | 464.8 | 3.79 | 2.42 |
| IS | 3.25 | 0.17 | 60.13 | 494.64 | 20.78 | 3.35 |
| semiOS | 7.45 | 0.39 | 57.88 | 463.1 | 3.79 | 3.42 |
| Total | 3.63 | 0.19 | 59.45 | 484.14 | 20.78 | 3.38 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="3|4" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="4" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="other" out="Hoth"/>
      <Node type="rolling_zscore" in="Hoth" window="1080" out="ZHoth"/>
      <Node type="universe" in="ZHoth" universeId="MinCap20MVol2M_NF10" out="UHoth"/>
      <Node type="csrank" in="UHoth" out="RHoth"/>
      <Node type="add" in="RHoth,RHoth" out="RO2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="hot" out="Hhot"/>
      <Node type="rolling_zscore" in="Hhot" window="720" out="ZHhot"/>
      <Node type="universe" in="ZHhot" universeId="MinCap20MVol2M_NF10" out="UHhot"/>
      <Node type="csrank" in="UHhot" out="RHhot"/>
      <Node type="add" in="RHh,RHhot" out="HH"/>
      <Node type="add" in="RO2,HH" out="ROH"/>
      <Node type="add" in="Rc2,RO2" out="CO"/>
      <Node type="add" in="Rc2,ROH" out="COH"/>
      <Node type="add" in="Ro2,COH" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1460 · bitmeta · af-eth-flow-holding-8 select14 · set 0
- Title: probe 246 (pool corr 0.53-0.56) with more all-venue inventory (x1|x2) and the Binance share leg at x1|x2, korea decay 24|48, Binance share Δ3h
- Sentence: When the largest offshore exchange wallets hand part of a coin's inventory to trading wallets while its exchange inventory builds and fresh coins reach selling venues, it is being readied for sale; short it, long the coins Korean buyers deposit.
- Params: `{"dk.window": "24", "s.in": "KPS,B1H"}`
- Pool corr: 0.4453634065580163  ·  mine: 0.8700760405640648

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.63 | 0.19 | 77.62 | 536.48 | 26.2 | 3.9 | 24.0 | 24.0 |
| semiOS | 7.83 | 0.41 | 58.06 | 526.59 | 3.67 | 3.04 | 44.0 | 44.0 |
| Total | 4.01 | 0.21 | 71.16 | 533.19 | 26.2 | 3.62 | 31.0 | 30.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 118.04 | 568.17 | 14.56 | 5.69 |
| 2022 | 5.54 | 0.29 | 82.74 | 554.94 | 8.54 | 4.08 |
| 2023 | 6.88 | 0.36 | 75.0 | 526.13 | 3.72 | 3.91 |
| 2024 | 1.72 | 0.09 | 35.05 | 496.66 | 26.2 | 1.93 |
| 2025 | 10.13 | 0.53 | 89.46 | 519.01 | 1.65 | 4.72 |
| 2026 | 2.87 | 0.15 | 26.67 | 534.23 | 3.67 | 1.37 |
| IS | 3.63 | 0.19 | 77.62 | 536.48 | 26.2 | 3.9 |
| semiOS | 7.83 | 0.41 | 58.06 | 526.59 | 3.67 | 3.04 |
| Total | 4.01 | 0.21 | 71.16 | 533.19 | 26.2 | 3.62 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="2" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="4" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="other" out="Hoth"/>
      <Node type="rolling_zscore" in="Hoth" window="720" out="ZHoth"/>
      <Node type="universe" in="ZHoth" universeId="MinCap20MVol2M_NF10" out="UHoth"/>
      <Node type="csrank" in="UHoth" out="RHoth"/>
      <Node type="add" in="RHoth,RHoth" out="RO2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RO2,RHh" out="ROH"/>
      <Node type="add" in="Rc2,ROH" out="COH"/>
      <Node type="add" in="Ro2,COH" out="B"/>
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
      <Node type="add" in="Phk,Phk" out="Phk2"/>
      <Node type="load_template_data" name="eth.cex.share" exchange="binance" class="all" out="Sb"/>
      <Node type="rolling_delta" in="Sb" window="3" out="dSb"/>
      <Node type="rolling_decay" in="dSb" window="12" out="dsb"/>
      <Node type="universe" in="dsb" universeId="MinCap20MVol2M_NF10" out="dsbu"/>
      <Node type="csrank" in="dsbu" out="RSb"/>
      <Node type="add" in="RSb,RSb" out="RSb2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" out="Nk"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="Gk"/>
      <Node type="rolling_sum" in="Nk" window="4" out="rnk"/>
      <Node type="rolling_sum" in="Gk" window="24" out="rgk"/>
      <Node type="div" in="rnk,rgk" out="rk"/>
      <Node type="rolling_decay" in="rk" window="24|48" out="dk"/>
      <Node type="universe" in="dk" universeId="MinCap20MVol2M_NF10" out="dku"/>
      <Node type="csrank" in="dku" out="RK"/>
      <Node type="flip" in="RK" out="RKN"/>
      <Node type="add" in="RKN,RKN" out="RKN2"/>
      <Node type="add" in="RoN,RcN" out="b1"/>
      <Node type="add" in="RHoth,RHh" out="b2"/>
      <Node type="add" in="b1,b2" out="B1"/>
      <Node type="add" in="RSb2,RKN2" out="FA"/>
      <Node type="add" in="Phk,RKN2" out="FB"/>
      <Node type="add" in="RSb2,Phk" out="FC"/>
      <Node type="add" in="FA,Phk" out="FD"/>
      <Node type="add" in="RHh,RHh" out="RHh2"/>
      <Node type="add" in="RKN2,Phk" out="KP"/>
      <Node type="add" in="KP,RSb" out="KPS"/>
      <Node type="add" in="KP,RSb2" out="KPS2"/>
      <Node type="add" in="B1,RHh" out="B1H"/>
      <Node type="add" in="B1,RHh2" out="B1H2"/>
      <Node type="add" in="KP,B1H" out="KPB"/>
      <Node type="add" in="KPS,B1H|KPS2,B1H|KPS2,B1H2|KPS,B1H2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1462 · bitmeta · af-eth-flow-holding-8 select14 · set 2
- Title: probe 246 (pool corr 0.53-0.56) with more all-venue inventory (x1|x2) and the Binance share leg at x1|x2, korea decay 24|48, Binance share Δ3h
- Sentence: When the largest offshore exchange wallets hand part of a coin's inventory to trading wallets while its exchange inventory builds and fresh coins reach selling venues, it is being readied for sale; short it, long the coins Korean buyers deposit.
- Params: `{"dk.window": "24", "s.in": "KPS2,B1H2"}`
- Pool corr: 0.48145577022846126  ·  mine: 0.8783123539080282

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.82 | 0.2 | 80.9 | 539.68 | 22.37 | 4.06 | 24.0 | 24.0 |
| semiOS | 8.41 | 0.44 | 64.81 | 534.38 | 3.61 | 3.35 | 44.0 | 44.0 |
| Total | 4.39 | 0.23 | 75.6 | 537.92 | 22.37 | 3.83 | 30.0 | 30.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 114.29 | 568.76 | 17.02 | 5.51 |
| 2022 | 5.92 | 0.31 | 87.72 | 555.65 | 7.66 | 4.33 |
| 2023 | 6.88 | 0.36 | 76.91 | 528.63 | 3.74 | 3.99 |
| 2024 | 2.29 | 0.12 | 45.05 | 505.67 | 22.37 | 2.44 |
| 2025 | 10.89 | 0.57 | 97.62 | 525.02 | 1.69 | 5.09 |
| 2026 | 3.44 | 0.18 | 32.02 | 543.8 | 3.61 | 1.61 |
| IS | 3.82 | 0.2 | 80.9 | 539.68 | 22.37 | 4.06 |
| semiOS | 8.41 | 0.44 | 64.81 | 534.38 | 3.61 | 3.35 |
| Total | 4.39 | 0.23 | 75.6 | 537.92 | 22.37 | 3.83 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="2" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="4" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="other" out="Hoth"/>
      <Node type="rolling_zscore" in="Hoth" window="720" out="ZHoth"/>
      <Node type="universe" in="ZHoth" universeId="MinCap20MVol2M_NF10" out="UHoth"/>
      <Node type="csrank" in="UHoth" out="RHoth"/>
      <Node type="add" in="RHoth,RHoth" out="RO2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RO2,RHh" out="ROH"/>
      <Node type="add" in="Rc2,ROH" out="COH"/>
      <Node type="add" in="Ro2,COH" out="B"/>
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
      <Node type="add" in="Phk,Phk" out="Phk2"/>
      <Node type="load_template_data" name="eth.cex.share" exchange="binance" class="all" out="Sb"/>
      <Node type="rolling_delta" in="Sb" window="3" out="dSb"/>
      <Node type="rolling_decay" in="dSb" window="12" out="dsb"/>
      <Node type="universe" in="dsb" universeId="MinCap20MVol2M_NF10" out="dsbu"/>
      <Node type="csrank" in="dsbu" out="RSb"/>
      <Node type="add" in="RSb,RSb" out="RSb2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" out="Nk"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="Gk"/>
      <Node type="rolling_sum" in="Nk" window="4" out="rnk"/>
      <Node type="rolling_sum" in="Gk" window="24" out="rgk"/>
      <Node type="div" in="rnk,rgk" out="rk"/>
      <Node type="rolling_decay" in="rk" window="24|48" out="dk"/>
      <Node type="universe" in="dk" universeId="MinCap20MVol2M_NF10" out="dku"/>
      <Node type="csrank" in="dku" out="RK"/>
      <Node type="flip" in="RK" out="RKN"/>
      <Node type="add" in="RKN,RKN" out="RKN2"/>
      <Node type="add" in="RoN,RcN" out="b1"/>
      <Node type="add" in="RHoth,RHh" out="b2"/>
      <Node type="add" in="b1,b2" out="B1"/>
      <Node type="add" in="RSb2,RKN2" out="FA"/>
      <Node type="add" in="Phk,RKN2" out="FB"/>
      <Node type="add" in="RSb2,Phk" out="FC"/>
      <Node type="add" in="FA,Phk" out="FD"/>
      <Node type="add" in="RHh,RHh" out="RHh2"/>
      <Node type="add" in="RKN2,Phk" out="KP"/>
      <Node type="add" in="KP,RSb" out="KPS"/>
      <Node type="add" in="KP,RSb2" out="KPS2"/>
      <Node type="add" in="B1,RHh" out="B1H"/>
      <Node type="add" in="B1,RHh2" out="B1H2"/>
      <Node type="add" in="KP,B1H" out="KPB"/>
      <Node type="add" in="KPS,B1H|KPS2,B1H|KPS2,B1H2|KPS,B1H2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1463 · bitmeta · af-eth-flow-holding-8 select14 · set 3
- Title: probe 246 (pool corr 0.53-0.56) with more all-venue inventory (x1|x2) and the Binance share leg at x1|x2, korea decay 24|48, Binance share Δ3h
- Sentence: When the largest offshore exchange wallets hand part of a coin's inventory to trading wallets while its exchange inventory builds and fresh coins reach selling venues, it is being readied for sale; short it, long the coins Korean buyers deposit.
- Params: `{"dk.window": "24", "s.in": "KPS,B1H2"}`
- Pool corr: 0.4047749505943136  ·  mine: 0.8170724583150872

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.63 | 0.19 | 76.78 | 476.39 | 26.11 | 4.35 | 23.0 | 24.0 |
| semiOS | 7.64 | 0.4 | 58.17 | 464.91 | 3.06 | 3.46 | 44.0 | 44.0 |
| Total | 4.01 | 0.21 | 70.65 | 472.56 | 26.11 | 4.05 | 30.0 | 30.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 118.95 | 501.19 | 17.22 | 6.5 |
| 2022 | 5.54 | 0.29 | 82.72 | 490.8 | 7.87 | 4.62 |
| 2023 | 6.5 | 0.34 | 71.89 | 468.68 | 3.76 | 4.2 |
| 2024 | 1.72 | 0.09 | 33.99 | 444.84 | 26.11 | 2.09 |
| 2025 | 9.74 | 0.51 | 85.93 | 458.37 | 1.68 | 5.14 |
| 2026 | 3.25 | 0.17 | 30.41 | 471.5 | 3.06 | 1.77 |
| IS | 3.63 | 0.19 | 76.78 | 476.39 | 26.11 | 4.35 |
| semiOS | 7.64 | 0.4 | 58.17 | 464.91 | 3.06 | 3.46 |
| Total | 4.01 | 0.21 | 70.65 | 472.56 | 26.11 | 4.05 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="2" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="4" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="other" out="Hoth"/>
      <Node type="rolling_zscore" in="Hoth" window="720" out="ZHoth"/>
      <Node type="universe" in="ZHoth" universeId="MinCap20MVol2M_NF10" out="UHoth"/>
      <Node type="csrank" in="UHoth" out="RHoth"/>
      <Node type="add" in="RHoth,RHoth" out="RO2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RO2,RHh" out="ROH"/>
      <Node type="add" in="Rc2,ROH" out="COH"/>
      <Node type="add" in="Ro2,COH" out="B"/>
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
      <Node type="add" in="Phk,Phk" out="Phk2"/>
      <Node type="load_template_data" name="eth.cex.share" exchange="binance" class="all" out="Sb"/>
      <Node type="rolling_delta" in="Sb" window="3" out="dSb"/>
      <Node type="rolling_decay" in="dSb" window="12" out="dsb"/>
      <Node type="universe" in="dsb" universeId="MinCap20MVol2M_NF10" out="dsbu"/>
      <Node type="csrank" in="dsbu" out="RSb"/>
      <Node type="add" in="RSb,RSb" out="RSb2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" out="Nk"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="Gk"/>
      <Node type="rolling_sum" in="Nk" window="4" out="rnk"/>
      <Node type="rolling_sum" in="Gk" window="24" out="rgk"/>
      <Node type="div" in="rnk,rgk" out="rk"/>
      <Node type="rolling_decay" in="rk" window="24|48" out="dk"/>
      <Node type="universe" in="dk" universeId="MinCap20MVol2M_NF10" out="dku"/>
      <Node type="csrank" in="dku" out="RK"/>
      <Node type="flip" in="RK" out="RKN"/>
      <Node type="add" in="RKN,RKN" out="RKN2"/>
      <Node type="add" in="RoN,RcN" out="b1"/>
      <Node type="add" in="RHoth,RHh" out="b2"/>
      <Node type="add" in="b1,b2" out="B1"/>
      <Node type="add" in="RSb2,RKN2" out="FA"/>
      <Node type="add" in="Phk,RKN2" out="FB"/>
      <Node type="add" in="RSb2,Phk" out="FC"/>
      <Node type="add" in="FA,Phk" out="FD"/>
      <Node type="add" in="RHh,RHh" out="RHh2"/>
      <Node type="add" in="RKN2,Phk" out="KP"/>
      <Node type="add" in="KP,RSb" out="KPS"/>
      <Node type="add" in="KP,RSb2" out="KPS2"/>
      <Node type="add" in="B1,RHh" out="B1H"/>
      <Node type="add" in="B1,RHh2" out="B1H2"/>
      <Node type="add" in="KP,B1H" out="KPB"/>
      <Node type="add" in="KPS,B1H|KPS2,B1H|KPS2,B1H2|KPS,B1H2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1464 · bitmeta · af-eth-flow-holding-8 select14 · set 4
- Title: probe 246 (pool corr 0.53-0.56) with more all-venue inventory (x1|x2) and the Binance share leg at x1|x2, korea decay 24|48, Binance share Δ3h
- Sentence: When the largest offshore exchange wallets hand part of a coin's inventory to trading wallets while its exchange inventory builds and fresh coins reach selling venues, it is being readied for sale; short it, long the coins Korean buyers deposit.
- Params: `{"dk.window": "48", "s.in": "KPS,B1H"}`
- Pool corr: 0.4334119549180069  ·  mine: 0.8050951691252548

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.63 | 0.19 | 77.18 | 511.02 | 21.92 | 4.08 | 24.0 | 24.0 |
| semiOS | 8.22 | 0.43 | 61.78 | 499.32 | 3.47 | 3.42 | 44.0 | 44.0 |
| Total | 4.2 | 0.22 | 72.13 | 507.12 | 21.92 | 3.86 | 31.0 | 30.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 117.78 | 541.3 | 17.77 | 5.96 |
| 2022 | 4.78 | 0.25 | 72.01 | 528.86 | 8.72 | 3.73 |
| 2023 | 6.88 | 0.36 | 78.09 | 503.04 | 4.04 | 4.25 |
| 2024 | 2.1 | 0.11 | 41.35 | 470.82 | 21.92 | 2.41 |
| 2025 | 10.7 | 0.56 | 96.26 | 493.23 | 1.42 | 5.35 |
| 2026 | 2.87 | 0.15 | 27.27 | 505.44 | 3.47 | 1.48 |
| IS | 3.63 | 0.19 | 77.18 | 511.02 | 21.92 | 4.08 |
| semiOS | 8.22 | 0.43 | 61.78 | 499.32 | 3.47 | 3.42 |
| Total | 4.2 | 0.22 | 72.13 | 507.12 | 21.92 | 3.86 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="2" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="4" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="other" out="Hoth"/>
      <Node type="rolling_zscore" in="Hoth" window="720" out="ZHoth"/>
      <Node type="universe" in="ZHoth" universeId="MinCap20MVol2M_NF10" out="UHoth"/>
      <Node type="csrank" in="UHoth" out="RHoth"/>
      <Node type="add" in="RHoth,RHoth" out="RO2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RO2,RHh" out="ROH"/>
      <Node type="add" in="Rc2,ROH" out="COH"/>
      <Node type="add" in="Ro2,COH" out="B"/>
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
      <Node type="add" in="Phk,Phk" out="Phk2"/>
      <Node type="load_template_data" name="eth.cex.share" exchange="binance" class="all" out="Sb"/>
      <Node type="rolling_delta" in="Sb" window="3" out="dSb"/>
      <Node type="rolling_decay" in="dSb" window="12" out="dsb"/>
      <Node type="universe" in="dsb" universeId="MinCap20MVol2M_NF10" out="dsbu"/>
      <Node type="csrank" in="dsbu" out="RSb"/>
      <Node type="add" in="RSb,RSb" out="RSb2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" out="Nk"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="Gk"/>
      <Node type="rolling_sum" in="Nk" window="4" out="rnk"/>
      <Node type="rolling_sum" in="Gk" window="24" out="rgk"/>
      <Node type="div" in="rnk,rgk" out="rk"/>
      <Node type="rolling_decay" in="rk" window="24|48" out="dk"/>
      <Node type="universe" in="dk" universeId="MinCap20MVol2M_NF10" out="dku"/>
      <Node type="csrank" in="dku" out="RK"/>
      <Node type="flip" in="RK" out="RKN"/>
      <Node type="add" in="RKN,RKN" out="RKN2"/>
      <Node type="add" in="RoN,RcN" out="b1"/>
      <Node type="add" in="RHoth,RHh" out="b2"/>
      <Node type="add" in="b1,b2" out="B1"/>
      <Node type="add" in="RSb2,RKN2" out="FA"/>
      <Node type="add" in="Phk,RKN2" out="FB"/>
      <Node type="add" in="RSb2,Phk" out="FC"/>
      <Node type="add" in="FA,Phk" out="FD"/>
      <Node type="add" in="RHh,RHh" out="RHh2"/>
      <Node type="add" in="RKN2,Phk" out="KP"/>
      <Node type="add" in="KP,RSb" out="KPS"/>
      <Node type="add" in="KP,RSb2" out="KPS2"/>
      <Node type="add" in="B1,RHh" out="B1H"/>
      <Node type="add" in="B1,RHh2" out="B1H2"/>
      <Node type="add" in="KP,B1H" out="KPB"/>
      <Node type="add" in="KPS,B1H|KPS2,B1H|KPS2,B1H2|KPS,B1H2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1466 · bitmeta · af-eth-flow-holding-8 select14 · set 6
- Title: probe 246 (pool corr 0.53-0.56) with more all-venue inventory (x1|x2) and the Binance share leg at x1|x2, korea decay 24|48, Binance share Δ3h
- Sentence: When the largest offshore exchange wallets hand part of a coin's inventory to trading wallets while its exchange inventory builds and fresh coins reach selling venues, it is being readied for sale; short it, long the coins Korean buyers deposit.
- Params: `{"dk.window": "48", "s.in": "KPS2,B1H2"}`
- Pool corr: 0.4743453252405988  ·  mine: 0.8334017963599253

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.82 | 0.2 | 79.53 | 523.2 | 24.75 | 4.12 | 24.0 | 24.0 |
| semiOS | 8.79 | 0.46 | 67.89 | 516.42 | 3.34 | 3.63 | 44.0 | 44.0 |
| Total | 4.39 | 0.23 | 75.73 | 520.94 | 24.75 | 3.96 | 30.0 | 30.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 114.64 | 551.23 | 20.72 | 5.7 |
| 2022 | 5.35 | 0.28 | 79.73 | 538.91 | 7.79 | 4.05 |
| 2023 | 6.88 | 0.36 | 79.68 | 513.65 | 3.8 | 4.25 |
| 2024 | 2.1 | 0.11 | 44.53 | 488.95 | 24.75 | 2.5 |
| 2025 | 11.46 | 0.6 | 103.14 | 508.11 | 1.54 | 5.56 |
| 2026 | 3.44 | 0.18 | 32.64 | 524.77 | 3.34 | 1.7 |
| IS | 3.82 | 0.2 | 79.53 | 523.2 | 24.75 | 4.12 |
| semiOS | 8.79 | 0.46 | 67.89 | 516.42 | 3.34 | 3.63 |
| Total | 4.39 | 0.23 | 75.73 | 520.94 | 24.75 | 3.96 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="2" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="4" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="other" out="Hoth"/>
      <Node type="rolling_zscore" in="Hoth" window="720" out="ZHoth"/>
      <Node type="universe" in="ZHoth" universeId="MinCap20MVol2M_NF10" out="UHoth"/>
      <Node type="csrank" in="UHoth" out="RHoth"/>
      <Node type="add" in="RHoth,RHoth" out="RO2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RO2,RHh" out="ROH"/>
      <Node type="add" in="Rc2,ROH" out="COH"/>
      <Node type="add" in="Ro2,COH" out="B"/>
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
      <Node type="add" in="Phk,Phk" out="Phk2"/>
      <Node type="load_template_data" name="eth.cex.share" exchange="binance" class="all" out="Sb"/>
      <Node type="rolling_delta" in="Sb" window="3" out="dSb"/>
      <Node type="rolling_decay" in="dSb" window="12" out="dsb"/>
      <Node type="universe" in="dsb" universeId="MinCap20MVol2M_NF10" out="dsbu"/>
      <Node type="csrank" in="dsbu" out="RSb"/>
      <Node type="add" in="RSb,RSb" out="RSb2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" out="Nk"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="Gk"/>
      <Node type="rolling_sum" in="Nk" window="4" out="rnk"/>
      <Node type="rolling_sum" in="Gk" window="24" out="rgk"/>
      <Node type="div" in="rnk,rgk" out="rk"/>
      <Node type="rolling_decay" in="rk" window="24|48" out="dk"/>
      <Node type="universe" in="dk" universeId="MinCap20MVol2M_NF10" out="dku"/>
      <Node type="csrank" in="dku" out="RK"/>
      <Node type="flip" in="RK" out="RKN"/>
      <Node type="add" in="RKN,RKN" out="RKN2"/>
      <Node type="add" in="RoN,RcN" out="b1"/>
      <Node type="add" in="RHoth,RHh" out="b2"/>
      <Node type="add" in="b1,b2" out="B1"/>
      <Node type="add" in="RSb2,RKN2" out="FA"/>
      <Node type="add" in="Phk,RKN2" out="FB"/>
      <Node type="add" in="RSb2,Phk" out="FC"/>
      <Node type="add" in="FA,Phk" out="FD"/>
      <Node type="add" in="RHh,RHh" out="RHh2"/>
      <Node type="add" in="RKN2,Phk" out="KP"/>
      <Node type="add" in="KP,RSb" out="KPS"/>
      <Node type="add" in="KP,RSb2" out="KPS2"/>
      <Node type="add" in="B1,RHh" out="B1H"/>
      <Node type="add" in="B1,RHh2" out="B1H2"/>
      <Node type="add" in="KP,B1H" out="KPB"/>
      <Node type="add" in="KPS,B1H|KPS2,B1H|KPS2,B1H2|KPS,B1H2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1467 · bitmeta · af-eth-flow-holding-8 select14 · set 7
- Title: probe 246 (pool corr 0.53-0.56) with more all-venue inventory (x1|x2) and the Binance share leg at x1|x2, korea decay 24|48, Binance share Δ3h
- Sentence: When the largest offshore exchange wallets hand part of a coin's inventory to trading wallets while its exchange inventory builds and fresh coins reach selling venues, it is being readied for sale; short it, long the coins Korean buyers deposit.
- Params: `{"dk.window": "48", "s.in": "KPS,B1H2"}`
- Pool corr: 0.39361009890235515  ·  mine: 0.7658451877226017

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.63 | 0.19 | 75.21 | 454.17 | 23.07 | 4.48 | 23.0 | 24.0 |
| semiOS | 8.02 | 0.42 | 61.28 | 441.49 | 3.2 | 3.82 | 44.0 | 44.0 |
| Total | 4.2 | 0.22 | 70.65 | 449.94 | 23.07 | 4.27 | 30.0 | 30.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.44 | 0.18 | 114.29 | 477.09 | 20.98 | 6.56 |
| 2022 | 4.78 | 0.25 | 73.41 | 468.16 | 7.96 | 4.3 |
| 2023 | 6.69 | 0.35 | 74.63 | 448.61 | 4.68 | 4.56 |
| 2024 | 1.91 | 0.1 | 39.06 | 422.77 | 23.07 | 2.53 |
| 2025 | 10.32 | 0.54 | 91.7 | 436.18 | 1.52 | 5.76 |
| 2026 | 3.25 | 0.17 | 30.84 | 446.84 | 3.2 | 1.89 |
| IS | 3.63 | 0.19 | 75.21 | 454.17 | 23.07 | 4.48 |
| semiOS | 8.02 | 0.42 | 61.28 | 441.49 | 3.2 | 3.82 |
| Total | 4.2 | 0.22 | 70.65 | 449.94 | 23.07 | 4.27 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="2" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="4" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="other" out="Hoth"/>
      <Node type="rolling_zscore" in="Hoth" window="720" out="ZHoth"/>
      <Node type="universe" in="ZHoth" universeId="MinCap20MVol2M_NF10" out="UHoth"/>
      <Node type="csrank" in="UHoth" out="RHoth"/>
      <Node type="add" in="RHoth,RHoth" out="RO2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RO2,RHh" out="ROH"/>
      <Node type="add" in="Rc2,ROH" out="COH"/>
      <Node type="add" in="Ro2,COH" out="B"/>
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
      <Node type="add" in="Phk,Phk" out="Phk2"/>
      <Node type="load_template_data" name="eth.cex.share" exchange="binance" class="all" out="Sb"/>
      <Node type="rolling_delta" in="Sb" window="3" out="dSb"/>
      <Node type="rolling_decay" in="dSb" window="12" out="dsb"/>
      <Node type="universe" in="dsb" universeId="MinCap20MVol2M_NF10" out="dsbu"/>
      <Node type="csrank" in="dsbu" out="RSb"/>
      <Node type="add" in="RSb,RSb" out="RSb2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" out="Nk"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="Gk"/>
      <Node type="rolling_sum" in="Nk" window="4" out="rnk"/>
      <Node type="rolling_sum" in="Gk" window="24" out="rgk"/>
      <Node type="div" in="rnk,rgk" out="rk"/>
      <Node type="rolling_decay" in="rk" window="24|48" out="dk"/>
      <Node type="universe" in="dk" universeId="MinCap20MVol2M_NF10" out="dku"/>
      <Node type="csrank" in="dku" out="RK"/>
      <Node type="flip" in="RK" out="RKN"/>
      <Node type="add" in="RKN,RKN" out="RKN2"/>
      <Node type="add" in="RoN,RcN" out="b1"/>
      <Node type="add" in="RHoth,RHh" out="b2"/>
      <Node type="add" in="b1,b2" out="B1"/>
      <Node type="add" in="RSb2,RKN2" out="FA"/>
      <Node type="add" in="Phk,RKN2" out="FB"/>
      <Node type="add" in="RSb2,Phk" out="FC"/>
      <Node type="add" in="FA,Phk" out="FD"/>
      <Node type="add" in="RHh,RHh" out="RHh2"/>
      <Node type="add" in="RKN2,Phk" out="KP"/>
      <Node type="add" in="KP,RSb" out="KPS"/>
      <Node type="add" in="KP,RSb2" out="KPS2"/>
      <Node type="add" in="B1,RHh" out="B1H"/>
      <Node type="add" in="B1,RHh2" out="B1H2"/>
      <Node type="add" in="KP,B1H" out="KPB"/>
      <Node type="add" in="KPS,B1H|KPS2,B1H|KPS2,B1H2|KPS,B1H2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1472 · bitmeta · af-eth-flow-holding-8 select16 · set 0
- Title: idea 247 without the hot-breadth leg (it tied the mix to 1240 at 0.79-0.83), 1421 legs x1 + all-venue inventory x1|x2 + Binance share x1|x2 + korea long x2, korea decay 24|48
- Sentence: When the largest offshore exchange wallets hand part of a coin's inventory to trading wallets while its exchange inventory builds and fresh coins reach selling venues, it is being readied for sale; short it, long the coins Korean buyers deposit.
- Params: `{"dk.window": "24", "s.in": "KPS,B1H"}`
- Pool corr: 0.4711490487478041  ·  mine: 0.9076119446139099

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.44 | 0.18 | 70.24 | 546.25 | 25.86 | 3.46 | 27.0 | 27.0 |
| semiOS | 7.26 | 0.38 | 48.8 | 535.28 | 4.28 | 2.54 | 52.0 | 52.0 |
| Total | 3.82 | 0.2 | 63.14 | 542.59 | 25.86 | 3.16 | 35.0 | 35.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.06 | 0.16 | 102.54 | 593.6 | 15.67 | 4.73 |
| 2022 | 5.35 | 0.28 | 79.76 | 559.76 | 8.13 | 3.9 |
| 2023 | 6.3 | 0.33 | 67.13 | 525.9 | 3.61 | 3.5 |
| 2024 | 1.53 | 0.08 | 31.78 | 505.64 | 25.86 | 1.72 |
| 2025 | 9.93 | 0.52 | 80.49 | 519.53 | 2.23 | 4.24 |
| 2026 | 1.91 | 0.1 | 17.12 | 551.09 | 4.28 | 0.85 |
| IS | 3.44 | 0.18 | 70.24 | 546.25 | 25.86 | 3.46 |
| semiOS | 7.26 | 0.38 | 48.8 | 535.28 | 4.28 | 2.54 |
| Total | 3.82 | 0.2 | 63.14 | 542.59 | 25.86 | 3.16 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="2" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="4" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="other" out="Hoth"/>
      <Node type="rolling_zscore" in="Hoth" window="720" out="ZHoth"/>
      <Node type="universe" in="ZHoth" universeId="MinCap20MVol2M_NF10" out="UHoth"/>
      <Node type="csrank" in="UHoth" out="RHoth"/>
      <Node type="add" in="RHoth,RHoth" out="RO2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RO2,RHh" out="ROH"/>
      <Node type="add" in="Rc2,ROH" out="COH"/>
      <Node type="add" in="Ro2,COH" out="B"/>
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
      <Node type="add" in="Phk,Phk" out="Phk2"/>
      <Node type="load_template_data" name="eth.cex.share" exchange="binance" class="all" out="Sb"/>
      <Node type="rolling_delta" in="Sb" window="3" out="dSb"/>
      <Node type="rolling_decay" in="dSb" window="12" out="dsb"/>
      <Node type="universe" in="dsb" universeId="MinCap20MVol2M_NF10" out="dsbu"/>
      <Node type="csrank" in="dsbu" out="RSb"/>
      <Node type="add" in="RSb,RSb" out="RSb2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" out="Nk"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="Gk"/>
      <Node type="rolling_sum" in="Nk" window="4" out="rnk"/>
      <Node type="rolling_sum" in="Gk" window="24" out="rgk"/>
      <Node type="div" in="rnk,rgk" out="rk"/>
      <Node type="rolling_decay" in="rk" window="24|48" out="dk"/>
      <Node type="universe" in="dk" universeId="MinCap20MVol2M_NF10" out="dku"/>
      <Node type="csrank" in="dku" out="RK"/>
      <Node type="flip" in="RK" out="RKN"/>
      <Node type="add" in="RKN,RKN" out="RKN2"/>
      <Node type="add" in="RoN,RcN" out="b1"/>
      <Node type="add" in="RHoth,RHh" out="b2"/>
      <Node type="add" in="b1,b2" out="B1"/>
      <Node type="add" in="RSb2,RKN2" out="FA"/>
      <Node type="add" in="Phk,RKN2" out="FB"/>
      <Node type="add" in="RSb2,Phk" out="FC"/>
      <Node type="add" in="FA,Phk" out="FD"/>
      <Node type="add" in="RHh,RHh" out="RHh2"/>
      <Node type="add" in="RKN2,Phk" out="KP"/>
      <Node type="add" in="RKN2,RSb" out="KPS"/>
      <Node type="add" in="RKN2,RSb2" out="KPS2"/>
      <Node type="add" in="B1,RHh" out="B1H"/>
      <Node type="add" in="B1,RHh2" out="B1H2"/>
      <Node type="add" in="KP,B1H" out="KPB"/>
      <Node type="add" in="KPS,B1H|KPS2,B1H|KPS2,B1H2|KPS,B1H2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1475 · bitmeta · af-eth-flow-holding-8 select16 · set 3
- Title: idea 247 without the hot-breadth leg (it tied the mix to 1240 at 0.79-0.83), 1421 legs x1 + all-venue inventory x1|x2 + Binance share x1|x2 + korea long x2, korea decay 24|48
- Sentence: When the largest offshore exchange wallets hand part of a coin's inventory to trading wallets while its exchange inventory builds and fresh coins reach selling venues, it is being readied for sale; short it, long the coins Korean buyers deposit.
- Params: `{"dk.window": "24", "s.in": "KPS,B1H2"}`
- Pool corr: 0.4193638490358434  ·  mine: 0.8567738220899973

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.44 | 0.18 | 70.26 | 476.34 | 20.6 | 3.97 | 27.0 | 27.0 |
| semiOS | 7.26 | 0.38 | 49.15 | 465.33 | 4.19 | 2.95 | 52.0 | 52.0 |
| Total | 3.82 | 0.2 | 63.28 | 472.66 | 20.6 | 3.64 | 35.0 | 35.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.06 | 0.16 | 104.53 | 513.2 | 19.21 | 5.58 |
| 2022 | 5.35 | 0.28 | 77.67 | 489.04 | 7.61 | 4.35 |
| 2023 | 6.11 | 0.32 | 63.34 | 460.55 | 3.72 | 3.77 |
| 2024 | 1.91 | 0.1 | 35.82 | 442.49 | 20.6 | 2.22 |
| 2025 | 9.74 | 0.51 | 77.21 | 451.07 | 2.1 | 4.69 |
| 2026 | 2.29 | 0.12 | 21.1 | 479.64 | 4.19 | 1.21 |
| IS | 3.44 | 0.18 | 70.26 | 476.34 | 20.6 | 3.97 |
| semiOS | 7.26 | 0.38 | 49.15 | 465.33 | 4.19 | 2.95 |
| Total | 3.82 | 0.2 | 63.28 | 472.66 | 20.6 | 3.64 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="2" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="4" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="other" out="Hoth"/>
      <Node type="rolling_zscore" in="Hoth" window="720" out="ZHoth"/>
      <Node type="universe" in="ZHoth" universeId="MinCap20MVol2M_NF10" out="UHoth"/>
      <Node type="csrank" in="UHoth" out="RHoth"/>
      <Node type="add" in="RHoth,RHoth" out="RO2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RO2,RHh" out="ROH"/>
      <Node type="add" in="Rc2,ROH" out="COH"/>
      <Node type="add" in="Ro2,COH" out="B"/>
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
      <Node type="add" in="Phk,Phk" out="Phk2"/>
      <Node type="load_template_data" name="eth.cex.share" exchange="binance" class="all" out="Sb"/>
      <Node type="rolling_delta" in="Sb" window="3" out="dSb"/>
      <Node type="rolling_decay" in="dSb" window="12" out="dsb"/>
      <Node type="universe" in="dsb" universeId="MinCap20MVol2M_NF10" out="dsbu"/>
      <Node type="csrank" in="dsbu" out="RSb"/>
      <Node type="add" in="RSb,RSb" out="RSb2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" out="Nk"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="Gk"/>
      <Node type="rolling_sum" in="Nk" window="4" out="rnk"/>
      <Node type="rolling_sum" in="Gk" window="24" out="rgk"/>
      <Node type="div" in="rnk,rgk" out="rk"/>
      <Node type="rolling_decay" in="rk" window="24|48" out="dk"/>
      <Node type="universe" in="dk" universeId="MinCap20MVol2M_NF10" out="dku"/>
      <Node type="csrank" in="dku" out="RK"/>
      <Node type="flip" in="RK" out="RKN"/>
      <Node type="add" in="RKN,RKN" out="RKN2"/>
      <Node type="add" in="RoN,RcN" out="b1"/>
      <Node type="add" in="RHoth,RHh" out="b2"/>
      <Node type="add" in="b1,b2" out="B1"/>
      <Node type="add" in="RSb2,RKN2" out="FA"/>
      <Node type="add" in="Phk,RKN2" out="FB"/>
      <Node type="add" in="RSb2,Phk" out="FC"/>
      <Node type="add" in="FA,Phk" out="FD"/>
      <Node type="add" in="RHh,RHh" out="RHh2"/>
      <Node type="add" in="RKN2,Phk" out="KP"/>
      <Node type="add" in="RKN2,RSb" out="KPS"/>
      <Node type="add" in="RKN2,RSb2" out="KPS2"/>
      <Node type="add" in="B1,RHh" out="B1H"/>
      <Node type="add" in="B1,RHh2" out="B1H2"/>
      <Node type="add" in="KP,B1H" out="KPB"/>
      <Node type="add" in="KPS,B1H|KPS2,B1H|KPS2,B1H2|KPS,B1H2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1476 · bitmeta · af-eth-flow-holding-8 select16 · set 4
- Title: idea 247 without the hot-breadth leg (it tied the mix to 1240 at 0.79-0.83), 1421 legs x1 + all-venue inventory x1|x2 + Binance share x1|x2 + korea long x2, korea decay 24|48
- Sentence: When the largest offshore exchange wallets hand part of a coin's inventory to trading wallets while its exchange inventory builds and fresh coins reach selling venues, it is being readied for sale; short it, long the coins Korean buyers deposit.
- Params: `{"dk.window": "48", "s.in": "KPS,B1H"}`
- Pool corr: 0.45182190945949297  ·  mine: 0.8342726900615606

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.44 | 0.18 | 69.19 | 520.23 | 24.03 | 3.58 | 27.0 | 27.0 |
| semiOS | 7.64 | 0.4 | 52.1 | 508.82 | 5.04 | 2.86 | 52.0 | 51.0 |
| Total | 3.82 | 0.2 | 63.55 | 516.42 | 24.03 | 3.34 | 35.0 | 35.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.25 | 0.17 | 104.2 | 564.39 | 20.57 | 5.06 |
| 2022 | 4.59 | 0.24 | 68.38 | 533.76 | 8.07 | 3.51 |
| 2023 | 6.3 | 0.33 | 69.72 | 504.1 | 3.9 | 3.79 |
| 2024 | 1.72 | 0.09 | 34.82 | 478.58 | 24.03 | 1.99 |
| 2025 | 10.51 | 0.55 | 86.33 | 494.78 | 1.88 | 4.78 |
| 2026 | 1.91 | 0.1 | 17.83 | 522.9 | 5.04 | 0.93 |
| IS | 3.44 | 0.18 | 69.19 | 520.23 | 24.03 | 3.58 |
| semiOS | 7.64 | 0.4 | 52.1 | 508.82 | 5.04 | 2.86 |
| Total | 3.82 | 0.2 | 63.55 | 516.42 | 24.03 | 3.34 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="2" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="4" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="other" out="Hoth"/>
      <Node type="rolling_zscore" in="Hoth" window="720" out="ZHoth"/>
      <Node type="universe" in="ZHoth" universeId="MinCap20MVol2M_NF10" out="UHoth"/>
      <Node type="csrank" in="UHoth" out="RHoth"/>
      <Node type="add" in="RHoth,RHoth" out="RO2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RO2,RHh" out="ROH"/>
      <Node type="add" in="Rc2,ROH" out="COH"/>
      <Node type="add" in="Ro2,COH" out="B"/>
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
      <Node type="add" in="Phk,Phk" out="Phk2"/>
      <Node type="load_template_data" name="eth.cex.share" exchange="binance" class="all" out="Sb"/>
      <Node type="rolling_delta" in="Sb" window="3" out="dSb"/>
      <Node type="rolling_decay" in="dSb" window="12" out="dsb"/>
      <Node type="universe" in="dsb" universeId="MinCap20MVol2M_NF10" out="dsbu"/>
      <Node type="csrank" in="dsbu" out="RSb"/>
      <Node type="add" in="RSb,RSb" out="RSb2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" out="Nk"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="Gk"/>
      <Node type="rolling_sum" in="Nk" window="4" out="rnk"/>
      <Node type="rolling_sum" in="Gk" window="24" out="rgk"/>
      <Node type="div" in="rnk,rgk" out="rk"/>
      <Node type="rolling_decay" in="rk" window="24|48" out="dk"/>
      <Node type="universe" in="dk" universeId="MinCap20MVol2M_NF10" out="dku"/>
      <Node type="csrank" in="dku" out="RK"/>
      <Node type="flip" in="RK" out="RKN"/>
      <Node type="add" in="RKN,RKN" out="RKN2"/>
      <Node type="add" in="RoN,RcN" out="b1"/>
      <Node type="add" in="RHoth,RHh" out="b2"/>
      <Node type="add" in="b1,b2" out="B1"/>
      <Node type="add" in="RSb2,RKN2" out="FA"/>
      <Node type="add" in="Phk,RKN2" out="FB"/>
      <Node type="add" in="RSb2,Phk" out="FC"/>
      <Node type="add" in="FA,Phk" out="FD"/>
      <Node type="add" in="RHh,RHh" out="RHh2"/>
      <Node type="add" in="RKN2,Phk" out="KP"/>
      <Node type="add" in="RKN2,RSb" out="KPS"/>
      <Node type="add" in="RKN2,RSb2" out="KPS2"/>
      <Node type="add" in="B1,RHh" out="B1H"/>
      <Node type="add" in="B1,RHh2" out="B1H2"/>
      <Node type="add" in="KP,B1H" out="KPB"/>
      <Node type="add" in="KPS,B1H|KPS2,B1H|KPS2,B1H2|KPS,B1H2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1478 · bitmeta · af-eth-flow-holding-8 select16 · set 6
- Title: idea 247 without the hot-breadth leg (it tied the mix to 1240 at 0.79-0.83), 1421 legs x1 + all-venue inventory x1|x2 + Binance share x1|x2 + korea long x2, korea decay 24|48
- Sentence: When the largest offshore exchange wallets hand part of a coin's inventory to trading wallets while its exchange inventory builds and fresh coins reach selling venues, it is being readied for sale; short it, long the coins Korean buyers deposit.
- Params: `{"dk.window": "48", "s.in": "KPS2,B1H2"}`
- Pool corr: 0.4974231227999917  ·  mine: 0.8464813902983145

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.44 | 0.18 | 70.9 | 523.77 | 25.92 | 3.66 | 27.0 | 27.0 |
| semiOS | 8.41 | 0.44 | 58.52 | 517.76 | 3.92 | 3.16 | 52.0 | 52.0 |
| Total | 4.01 | 0.21 | 66.84 | 521.76 | 25.92 | 3.49 | 35.0 | 35.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.25 | 0.17 | 101.93 | 564.66 | 22.86 | 4.95 |
| 2022 | 4.97 | 0.26 | 72.9 | 535.37 | 7.42 | 3.73 |
| 2023 | 6.5 | 0.34 | 71.8 | 507.53 | 3.6 | 3.88 |
| 2024 | 1.91 | 0.1 | 37.36 | 487.45 | 25.92 | 2.1 |
| 2025 | 11.46 | 0.6 | 94.25 | 501.95 | 1.64 | 5.14 |
| 2026 | 2.48 | 0.13 | 22.81 | 533.61 | 3.92 | 1.17 |
| IS | 3.44 | 0.18 | 70.9 | 523.77 | 25.92 | 3.66 |
| semiOS | 8.41 | 0.44 | 58.52 | 517.76 | 3.92 | 3.16 |
| Total | 4.01 | 0.21 | 66.84 | 521.76 | 25.92 | 3.49 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="2" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="4" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="other" out="Hoth"/>
      <Node type="rolling_zscore" in="Hoth" window="720" out="ZHoth"/>
      <Node type="universe" in="ZHoth" universeId="MinCap20MVol2M_NF10" out="UHoth"/>
      <Node type="csrank" in="UHoth" out="RHoth"/>
      <Node type="add" in="RHoth,RHoth" out="RO2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RO2,RHh" out="ROH"/>
      <Node type="add" in="Rc2,ROH" out="COH"/>
      <Node type="add" in="Ro2,COH" out="B"/>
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
      <Node type="add" in="Phk,Phk" out="Phk2"/>
      <Node type="load_template_data" name="eth.cex.share" exchange="binance" class="all" out="Sb"/>
      <Node type="rolling_delta" in="Sb" window="3" out="dSb"/>
      <Node type="rolling_decay" in="dSb" window="12" out="dsb"/>
      <Node type="universe" in="dsb" universeId="MinCap20MVol2M_NF10" out="dsbu"/>
      <Node type="csrank" in="dsbu" out="RSb"/>
      <Node type="add" in="RSb,RSb" out="RSb2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" out="Nk"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="Gk"/>
      <Node type="rolling_sum" in="Nk" window="4" out="rnk"/>
      <Node type="rolling_sum" in="Gk" window="24" out="rgk"/>
      <Node type="div" in="rnk,rgk" out="rk"/>
      <Node type="rolling_decay" in="rk" window="24|48" out="dk"/>
      <Node type="universe" in="dk" universeId="MinCap20MVol2M_NF10" out="dku"/>
      <Node type="csrank" in="dku" out="RK"/>
      <Node type="flip" in="RK" out="RKN"/>
      <Node type="add" in="RKN,RKN" out="RKN2"/>
      <Node type="add" in="RoN,RcN" out="b1"/>
      <Node type="add" in="RHoth,RHh" out="b2"/>
      <Node type="add" in="b1,b2" out="B1"/>
      <Node type="add" in="RSb2,RKN2" out="FA"/>
      <Node type="add" in="Phk,RKN2" out="FB"/>
      <Node type="add" in="RSb2,Phk" out="FC"/>
      <Node type="add" in="FA,Phk" out="FD"/>
      <Node type="add" in="RHh,RHh" out="RHh2"/>
      <Node type="add" in="RKN2,Phk" out="KP"/>
      <Node type="add" in="RKN2,RSb" out="KPS"/>
      <Node type="add" in="RKN2,RSb2" out="KPS2"/>
      <Node type="add" in="B1,RHh" out="B1H"/>
      <Node type="add" in="B1,RHh2" out="B1H2"/>
      <Node type="add" in="KP,B1H" out="KPB"/>
      <Node type="add" in="KPS,B1H|KPS2,B1H|KPS2,B1H2|KPS,B1H2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1479 · bitmeta · af-eth-flow-holding-8 select16 · set 7
- Title: idea 247 without the hot-breadth leg (it tied the mix to 1240 at 0.79-0.83), 1421 legs x1 + all-venue inventory x1|x2 + Binance share x1|x2 + korea long x2, korea decay 24|48
- Sentence: When the largest offshore exchange wallets hand part of a coin's inventory to trading wallets while its exchange inventory builds and fresh coins reach selling venues, it is being readied for sale; short it, long the coins Korean buyers deposit.
- Params: `{"dk.window": "48", "s.in": "KPS,B1H2"}`
- Pool corr: 0.40300319528041906  ·  mine: 0.811971304927554

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.44 | 0.18 | 67.41 | 454.6 | 23.88 | 4.01 | 27.0 | 27.0 |
| semiOS | 7.45 | 0.39 | 51.62 | 442.64 | 4.92 | 3.25 | 52.0 | 51.0 |
| Total | 3.82 | 0.2 | 62.22 | 450.61 | 23.88 | 3.76 | 35.0 | 35.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.06 | 0.16 | 97.55 | 488.31 | 23.88 | 5.47 |
| 2022 | 4.59 | 0.24 | 68.03 | 466.48 | 7.6 | 4.0 |
| 2023 | 6.11 | 0.32 | 65.6 | 442.21 | 4.61 | 4.06 |
| 2024 | 2.1 | 0.11 | 38.89 | 421.32 | 18.57 | 2.53 |
| 2025 | 10.13 | 0.53 | 81.92 | 430.02 | 1.79 | 5.22 |
| 2026 | 2.29 | 0.12 | 21.31 | 455.31 | 4.92 | 1.28 |
| IS | 3.44 | 0.18 | 67.41 | 454.6 | 23.88 | 4.01 |
| semiOS | 7.45 | 0.39 | 51.62 | 442.64 | 4.92 | 3.25 |
| Total | 3.82 | 0.2 | 62.22 | 450.61 | 23.88 | 3.76 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="2" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="4" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="other" out="Hoth"/>
      <Node type="rolling_zscore" in="Hoth" window="720" out="ZHoth"/>
      <Node type="universe" in="ZHoth" universeId="MinCap20MVol2M_NF10" out="UHoth"/>
      <Node type="csrank" in="UHoth" out="RHoth"/>
      <Node type="add" in="RHoth,RHoth" out="RO2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RO2,RHh" out="ROH"/>
      <Node type="add" in="Rc2,ROH" out="COH"/>
      <Node type="add" in="Ro2,COH" out="B"/>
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
      <Node type="add" in="Phk,Phk" out="Phk2"/>
      <Node type="load_template_data" name="eth.cex.share" exchange="binance" class="all" out="Sb"/>
      <Node type="rolling_delta" in="Sb" window="3" out="dSb"/>
      <Node type="rolling_decay" in="dSb" window="12" out="dsb"/>
      <Node type="universe" in="dsb" universeId="MinCap20MVol2M_NF10" out="dsbu"/>
      <Node type="csrank" in="dsbu" out="RSb"/>
      <Node type="add" in="RSb,RSb" out="RSb2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" out="Nk"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="Gk"/>
      <Node type="rolling_sum" in="Nk" window="4" out="rnk"/>
      <Node type="rolling_sum" in="Gk" window="24" out="rgk"/>
      <Node type="div" in="rnk,rgk" out="rk"/>
      <Node type="rolling_decay" in="rk" window="24|48" out="dk"/>
      <Node type="universe" in="dk" universeId="MinCap20MVol2M_NF10" out="dku"/>
      <Node type="csrank" in="dku" out="RK"/>
      <Node type="flip" in="RK" out="RKN"/>
      <Node type="add" in="RKN,RKN" out="RKN2"/>
      <Node type="add" in="RoN,RcN" out="b1"/>
      <Node type="add" in="RHoth,RHh" out="b2"/>
      <Node type="add" in="b1,b2" out="B1"/>
      <Node type="add" in="RSb2,RKN2" out="FA"/>
      <Node type="add" in="Phk,RKN2" out="FB"/>
      <Node type="add" in="RSb2,Phk" out="FC"/>
      <Node type="add" in="FA,Phk" out="FD"/>
      <Node type="add" in="RHh,RHh" out="RHh2"/>
      <Node type="add" in="RKN2,Phk" out="KP"/>
      <Node type="add" in="RKN2,RSb" out="KPS"/>
      <Node type="add" in="RKN2,RSb2" out="KPS2"/>
      <Node type="add" in="B1,RHh" out="B1H"/>
      <Node type="add" in="B1,RHh2" out="B1H2"/>
      <Node type="add" in="KP,B1H" out="KPB"/>
      <Node type="add" in="KPS,B1H|KPS2,B1H|KPS2,B1H2|KPS,B1H2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1486 · bitmeta · af-eth-flow-holding-8 select18 · set 0
- Title: set 1479 fine-tuned to loosen its ties with 1421/1230 (0.72/0.70), top share offshore|binance x other-wallet inventory z 720|1620, korea decay 24|48
- Sentence: When the largest offshore exchange wallets hand part of a coin's inventory to trading wallets while its exchange inventory builds and fresh coins reach selling venues, it is being readied for sale; short it, long the coins Korean buyers deposit.
- Params: `{"To.exchange": "offshore", "ZHoth.window": "720", "dk.window": "24"}`
- Pool corr: 0.4193638490358434  ·  mine: 0.9797688792057411

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.44 | 0.18 | 70.26 | 476.34 | 20.6 | 3.97 | 27.0 | 27.0 |
| semiOS | 7.26 | 0.38 | 49.15 | 465.33 | 4.19 | 2.95 | 52.0 | 52.0 |
| Total | 3.82 | 0.2 | 63.28 | 472.66 | 20.6 | 3.64 | 35.0 | 35.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.06 | 0.16 | 104.53 | 513.2 | 19.21 | 5.58 |
| 2022 | 5.35 | 0.28 | 77.67 | 489.04 | 7.61 | 4.35 |
| 2023 | 6.11 | 0.32 | 63.34 | 460.55 | 3.72 | 3.77 |
| 2024 | 1.91 | 0.1 | 35.82 | 442.49 | 20.6 | 2.22 |
| 2025 | 9.74 | 0.51 | 77.21 | 451.07 | 2.1 | 4.69 |
| 2026 | 2.29 | 0.12 | 21.1 | 479.64 | 4.19 | 1.21 |
| IS | 3.44 | 0.18 | 70.26 | 476.34 | 20.6 | 3.97 |
| semiOS | 7.26 | 0.38 | 49.15 | 465.33 | 4.19 | 2.95 |
| Total | 3.82 | 0.2 | 63.28 | 472.66 | 20.6 | 3.64 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore|binance" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="2" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="4" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="other" out="Hoth"/>
      <Node type="rolling_zscore" in="Hoth" window="720|1620" out="ZHoth"/>
      <Node type="universe" in="ZHoth" universeId="MinCap20MVol2M_NF10" out="UHoth"/>
      <Node type="csrank" in="UHoth" out="RHoth"/>
      <Node type="add" in="RHoth,RHoth" out="RO2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RO2,RHh" out="ROH"/>
      <Node type="add" in="Rc2,ROH" out="COH"/>
      <Node type="add" in="Ro2,COH" out="B"/>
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
      <Node type="add" in="Phk,Phk" out="Phk2"/>
      <Node type="load_template_data" name="eth.cex.share" exchange="binance" class="all" out="Sb"/>
      <Node type="rolling_delta" in="Sb" window="3" out="dSb"/>
      <Node type="rolling_decay" in="dSb" window="12" out="dsb"/>
      <Node type="universe" in="dsb" universeId="MinCap20MVol2M_NF10" out="dsbu"/>
      <Node type="csrank" in="dsbu" out="RSb"/>
      <Node type="add" in="RSb,RSb" out="RSb2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" out="Nk"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="Gk"/>
      <Node type="rolling_sum" in="Nk" window="4" out="rnk"/>
      <Node type="rolling_sum" in="Gk" window="24" out="rgk"/>
      <Node type="div" in="rnk,rgk" out="rk"/>
      <Node type="rolling_decay" in="rk" window="24|48" out="dk"/>
      <Node type="universe" in="dk" universeId="MinCap20MVol2M_NF10" out="dku"/>
      <Node type="csrank" in="dku" out="RK"/>
      <Node type="flip" in="RK" out="RKN"/>
      <Node type="add" in="RKN,RKN" out="RKN2"/>
      <Node type="add" in="RoN,RcN" out="b1"/>
      <Node type="add" in="RHoth,RHh" out="b2"/>
      <Node type="add" in="b1,b2" out="B1"/>
      <Node type="add" in="RSb2,RKN2" out="FA"/>
      <Node type="add" in="Phk,RKN2" out="FB"/>
      <Node type="add" in="RSb2,Phk" out="FC"/>
      <Node type="add" in="FA,Phk" out="FD"/>
      <Node type="add" in="RHh,RHh" out="RHh2"/>
      <Node type="add" in="RKN2,Phk" out="KP"/>
      <Node type="add" in="RKN2,RSb" out="KPS"/>
      <Node type="add" in="RKN2,RSb2" out="KPS2"/>
      <Node type="add" in="B1,RHh" out="B1H"/>
      <Node type="add" in="B1,RHh2" out="B1H2"/>
      <Node type="add" in="KP,B1H" out="KPB"/>
      <Node type="add" in="KPS,B1H2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1487 · bitmeta · af-eth-flow-holding-8 select18 · set 1
- Title: set 1479 fine-tuned to loosen its ties with 1421/1230 (0.72/0.70), top share offshore|binance x other-wallet inventory z 720|1620, korea decay 24|48
- Sentence: When the largest offshore exchange wallets hand part of a coin's inventory to trading wallets while its exchange inventory builds and fresh coins reach selling venues, it is being readied for sale; short it, long the coins Korean buyers deposit.
- Params: `{"To.exchange": "offshore", "ZHoth.window": "720", "dk.window": "48"}`
- Pool corr: 0.40300319528041906  ·  mine: 0.9479328062231447

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.44 | 0.18 | 67.41 | 454.6 | 23.88 | 4.01 | 27.0 | 27.0 |
| semiOS | 7.45 | 0.39 | 51.62 | 442.64 | 4.92 | 3.25 | 52.0 | 51.0 |
| Total | 3.82 | 0.2 | 62.22 | 450.61 | 23.88 | 3.76 | 35.0 | 35.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.06 | 0.16 | 97.55 | 488.31 | 23.88 | 5.47 |
| 2022 | 4.59 | 0.24 | 68.03 | 466.48 | 7.6 | 4.0 |
| 2023 | 6.11 | 0.32 | 65.6 | 442.21 | 4.61 | 4.06 |
| 2024 | 2.1 | 0.11 | 38.89 | 421.32 | 18.57 | 2.53 |
| 2025 | 10.13 | 0.53 | 81.92 | 430.02 | 1.79 | 5.22 |
| 2026 | 2.29 | 0.12 | 21.31 | 455.31 | 4.92 | 1.28 |
| IS | 3.44 | 0.18 | 67.41 | 454.6 | 23.88 | 4.01 |
| semiOS | 7.45 | 0.39 | 51.62 | 442.64 | 4.92 | 3.25 |
| Total | 3.82 | 0.2 | 62.22 | 450.61 | 23.88 | 3.76 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore|binance" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="2" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="4" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="other" out="Hoth"/>
      <Node type="rolling_zscore" in="Hoth" window="720|1620" out="ZHoth"/>
      <Node type="universe" in="ZHoth" universeId="MinCap20MVol2M_NF10" out="UHoth"/>
      <Node type="csrank" in="UHoth" out="RHoth"/>
      <Node type="add" in="RHoth,RHoth" out="RO2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RO2,RHh" out="ROH"/>
      <Node type="add" in="Rc2,ROH" out="COH"/>
      <Node type="add" in="Ro2,COH" out="B"/>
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
      <Node type="add" in="Phk,Phk" out="Phk2"/>
      <Node type="load_template_data" name="eth.cex.share" exchange="binance" class="all" out="Sb"/>
      <Node type="rolling_delta" in="Sb" window="3" out="dSb"/>
      <Node type="rolling_decay" in="dSb" window="12" out="dsb"/>
      <Node type="universe" in="dsb" universeId="MinCap20MVol2M_NF10" out="dsbu"/>
      <Node type="csrank" in="dsbu" out="RSb"/>
      <Node type="add" in="RSb,RSb" out="RSb2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" out="Nk"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="Gk"/>
      <Node type="rolling_sum" in="Nk" window="4" out="rnk"/>
      <Node type="rolling_sum" in="Gk" window="24" out="rgk"/>
      <Node type="div" in="rnk,rgk" out="rk"/>
      <Node type="rolling_decay" in="rk" window="24|48" out="dk"/>
      <Node type="universe" in="dk" universeId="MinCap20MVol2M_NF10" out="dku"/>
      <Node type="csrank" in="dku" out="RK"/>
      <Node type="flip" in="RK" out="RKN"/>
      <Node type="add" in="RKN,RKN" out="RKN2"/>
      <Node type="add" in="RoN,RcN" out="b1"/>
      <Node type="add" in="RHoth,RHh" out="b2"/>
      <Node type="add" in="b1,b2" out="B1"/>
      <Node type="add" in="RSb2,RKN2" out="FA"/>
      <Node type="add" in="Phk,RKN2" out="FB"/>
      <Node type="add" in="RSb2,Phk" out="FC"/>
      <Node type="add" in="FA,Phk" out="FD"/>
      <Node type="add" in="RHh,RHh" out="RHh2"/>
      <Node type="add" in="RKN2,Phk" out="KP"/>
      <Node type="add" in="RKN2,RSb" out="KPS"/>
      <Node type="add" in="RKN2,RSb2" out="KPS2"/>
      <Node type="add" in="B1,RHh" out="B1H"/>
      <Node type="add" in="B1,RHh2" out="B1H2"/>
      <Node type="add" in="KP,B1H" out="KPB"/>
      <Node type="add" in="KPS,B1H2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1488 · bitmeta · af-eth-flow-holding-8 select18 · set 2
- Title: set 1479 fine-tuned to loosen its ties with 1421/1230 (0.72/0.70), top share offshore|binance x other-wallet inventory z 720|1620, korea decay 24|48
- Sentence: When the largest offshore exchange wallets hand part of a coin's inventory to trading wallets while its exchange inventory builds and fresh coins reach selling venues, it is being readied for sale; short it, long the coins Korean buyers deposit.
- Params: `{"To.exchange": "offshore", "ZHoth.window": "1620", "dk.window": "24"}`
- Pool corr: 0.42352971956359603  ·  mine: 0.9662398473926382

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.44 | 0.18 | 68.14 | 474.71 | 19.12 | 3.88 | 27.0 | 27.0 |
| semiOS | 7.45 | 0.39 | 50.1 | 463.0 | 3.69 | 3.01 | 52.0 | 52.0 |
| Total | 3.82 | 0.2 | 62.18 | 470.8 | 19.12 | 3.59 | 36.0 | 36.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.87 | 0.15 | 96.22 | 515.09 | 18.4 | 5.12 |
| 2022 | 5.54 | 0.29 | 77.87 | 484.78 | 7.36 | 4.4 |
| 2023 | 5.73 | 0.3 | 60.12 | 456.85 | 3.96 | 3.61 |
| 2024 | 1.91 | 0.1 | 38.67 | 442.04 | 19.12 | 2.4 |
| 2025 | 9.74 | 0.51 | 78.21 | 450.39 | 1.94 | 4.76 |
| 2026 | 2.48 | 0.13 | 21.99 | 475.67 | 3.69 | 1.27 |
| IS | 3.44 | 0.18 | 68.14 | 474.71 | 19.12 | 3.88 |
| semiOS | 7.45 | 0.39 | 50.1 | 463.0 | 3.69 | 3.01 |
| Total | 3.82 | 0.2 | 62.18 | 470.8 | 19.12 | 3.59 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore|binance" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="2" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="4" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="other" out="Hoth"/>
      <Node type="rolling_zscore" in="Hoth" window="720|1620" out="ZHoth"/>
      <Node type="universe" in="ZHoth" universeId="MinCap20MVol2M_NF10" out="UHoth"/>
      <Node type="csrank" in="UHoth" out="RHoth"/>
      <Node type="add" in="RHoth,RHoth" out="RO2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RO2,RHh" out="ROH"/>
      <Node type="add" in="Rc2,ROH" out="COH"/>
      <Node type="add" in="Ro2,COH" out="B"/>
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
      <Node type="add" in="Phk,Phk" out="Phk2"/>
      <Node type="load_template_data" name="eth.cex.share" exchange="binance" class="all" out="Sb"/>
      <Node type="rolling_delta" in="Sb" window="3" out="dSb"/>
      <Node type="rolling_decay" in="dSb" window="12" out="dsb"/>
      <Node type="universe" in="dsb" universeId="MinCap20MVol2M_NF10" out="dsbu"/>
      <Node type="csrank" in="dsbu" out="RSb"/>
      <Node type="add" in="RSb,RSb" out="RSb2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" out="Nk"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="Gk"/>
      <Node type="rolling_sum" in="Nk" window="4" out="rnk"/>
      <Node type="rolling_sum" in="Gk" window="24" out="rgk"/>
      <Node type="div" in="rnk,rgk" out="rk"/>
      <Node type="rolling_decay" in="rk" window="24|48" out="dk"/>
      <Node type="universe" in="dk" universeId="MinCap20MVol2M_NF10" out="dku"/>
      <Node type="csrank" in="dku" out="RK"/>
      <Node type="flip" in="RK" out="RKN"/>
      <Node type="add" in="RKN,RKN" out="RKN2"/>
      <Node type="add" in="RoN,RcN" out="b1"/>
      <Node type="add" in="RHoth,RHh" out="b2"/>
      <Node type="add" in="b1,b2" out="B1"/>
      <Node type="add" in="RSb2,RKN2" out="FA"/>
      <Node type="add" in="Phk,RKN2" out="FB"/>
      <Node type="add" in="RSb2,Phk" out="FC"/>
      <Node type="add" in="FA,Phk" out="FD"/>
      <Node type="add" in="RHh,RHh" out="RHh2"/>
      <Node type="add" in="RKN2,Phk" out="KP"/>
      <Node type="add" in="RKN2,RSb" out="KPS"/>
      <Node type="add" in="RKN2,RSb2" out="KPS2"/>
      <Node type="add" in="B1,RHh" out="B1H"/>
      <Node type="add" in="B1,RHh2" out="B1H2"/>
      <Node type="add" in="KP,B1H" out="KPB"/>
      <Node type="add" in="KPS,B1H2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1489 · bitmeta · af-eth-flow-holding-8 select18 · set 3
- Title: set 1479 fine-tuned to loosen its ties with 1421/1230 (0.72/0.70), top share offshore|binance x other-wallet inventory z 720|1620, korea decay 24|48
- Sentence: When the largest offshore exchange wallets hand part of a coin's inventory to trading wallets while its exchange inventory builds and fresh coins reach selling venues, it is being readied for sale; short it, long the coins Korean buyers deposit.
- Params: `{"To.exchange": "offshore", "ZHoth.window": "1620", "dk.window": "48"}`
- Pool corr: 0.4057660926355557  ·  mine: 0.93363812122881

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.44 | 0.18 | 67.6 | 453.33 | 23.47 | 4.03 | 27.0 | 27.0 |
| semiOS | 7.64 | 0.4 | 52.82 | 440.37 | 4.35 | 3.34 | 52.0 | 52.0 |
| Total | 3.82 | 0.2 | 62.74 | 449.0 | 23.47 | 3.8 | 35.0 | 35.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.06 | 0.16 | 97.65 | 491.75 | 23.47 | 5.44 |
| 2022 | 4.78 | 0.25 | 68.82 | 462.49 | 7.27 | 4.08 |
| 2023 | 5.73 | 0.3 | 62.4 | 438.3 | 5.06 | 3.9 |
| 2024 | 2.29 | 0.12 | 41.93 | 420.69 | 17.42 | 2.73 |
| 2025 | 10.32 | 0.54 | 82.93 | 429.14 | 1.73 | 5.29 |
| 2026 | 2.48 | 0.13 | 22.69 | 451.64 | 4.35 | 1.38 |
| IS | 3.44 | 0.18 | 67.6 | 453.33 | 23.47 | 4.03 |
| semiOS | 7.64 | 0.4 | 52.82 | 440.37 | 4.35 | 3.34 |
| Total | 3.82 | 0.2 | 62.74 | 449.0 | 23.47 | 3.8 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore|binance" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="2" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="4" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="other" out="Hoth"/>
      <Node type="rolling_zscore" in="Hoth" window="720|1620" out="ZHoth"/>
      <Node type="universe" in="ZHoth" universeId="MinCap20MVol2M_NF10" out="UHoth"/>
      <Node type="csrank" in="UHoth" out="RHoth"/>
      <Node type="add" in="RHoth,RHoth" out="RO2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RO2,RHh" out="ROH"/>
      <Node type="add" in="Rc2,ROH" out="COH"/>
      <Node type="add" in="Ro2,COH" out="B"/>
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
      <Node type="add" in="Phk,Phk" out="Phk2"/>
      <Node type="load_template_data" name="eth.cex.share" exchange="binance" class="all" out="Sb"/>
      <Node type="rolling_delta" in="Sb" window="3" out="dSb"/>
      <Node type="rolling_decay" in="dSb" window="12" out="dsb"/>
      <Node type="universe" in="dsb" universeId="MinCap20MVol2M_NF10" out="dsbu"/>
      <Node type="csrank" in="dsbu" out="RSb"/>
      <Node type="add" in="RSb,RSb" out="RSb2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" out="Nk"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="Gk"/>
      <Node type="rolling_sum" in="Nk" window="4" out="rnk"/>
      <Node type="rolling_sum" in="Gk" window="24" out="rgk"/>
      <Node type="div" in="rnk,rgk" out="rk"/>
      <Node type="rolling_decay" in="rk" window="24|48" out="dk"/>
      <Node type="universe" in="dk" universeId="MinCap20MVol2M_NF10" out="dku"/>
      <Node type="csrank" in="dku" out="RK"/>
      <Node type="flip" in="RK" out="RKN"/>
      <Node type="add" in="RKN,RKN" out="RKN2"/>
      <Node type="add" in="RoN,RcN" out="b1"/>
      <Node type="add" in="RHoth,RHh" out="b2"/>
      <Node type="add" in="b1,b2" out="B1"/>
      <Node type="add" in="RSb2,RKN2" out="FA"/>
      <Node type="add" in="Phk,RKN2" out="FB"/>
      <Node type="add" in="RSb2,Phk" out="FC"/>
      <Node type="add" in="FA,Phk" out="FD"/>
      <Node type="add" in="RHh,RHh" out="RHh2"/>
      <Node type="add" in="RKN2,Phk" out="KP"/>
      <Node type="add" in="RKN2,RSb" out="KPS"/>
      <Node type="add" in="RKN2,RSb2" out="KPS2"/>
      <Node type="add" in="B1,RHh" out="B1H"/>
      <Node type="add" in="B1,RHh2" out="B1H2"/>
      <Node type="add" in="KP,B1H" out="KPB"/>
      <Node type="add" in="KPS,B1H2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1490 · bitmeta · af-eth-flow-holding-8 select18 · set 4
- Title: set 1479 fine-tuned to loosen its ties with 1421/1230 (0.72/0.70), top share offshore|binance x other-wallet inventory z 720|1620, korea decay 24|48
- Sentence: When the largest offshore exchange wallets hand part of a coin's inventory to trading wallets while its exchange inventory builds and fresh coins reach selling venues, it is being readied for sale; short it, long the coins Korean buyers deposit.
- Params: `{"To.exchange": "binance", "ZHoth.window": "720", "dk.window": "24"}`
- Pool corr: 0.46688766334987036  ·  mine: 0.9636687775294228

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.63 | 0.19 | 72.64 | 472.74 | 20.23 | 4.14 | 27.0 | 27.0 |
| semiOS | 7.83 | 0.41 | 52.6 | 468.76 | 3.46 | 3.13 | 52.0 | 52.0 |
| Total | 4.01 | 0.21 | 66.01 | 471.41 | 20.23 | 3.8 | 35.0 | 35.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.25 | 0.17 | 107.9 | 512.26 | 18.63 | 5.77 |
| 2022 | 5.54 | 0.29 | 81.21 | 485.73 | 7.22 | 4.58 |
| 2023 | 6.3 | 0.33 | 65.09 | 455.04 | 3.38 | 3.92 |
| 2024 | 1.91 | 0.1 | 36.63 | 437.84 | 20.23 | 2.29 |
| 2025 | 10.51 | 0.55 | 81.83 | 453.99 | 1.54 | 4.94 |
| 2026 | 2.67 | 0.14 | 23.37 | 483.59 | 3.46 | 1.32 |
| IS | 3.63 | 0.19 | 72.64 | 472.74 | 20.23 | 4.14 |
| semiOS | 7.83 | 0.41 | 52.6 | 468.76 | 3.46 | 3.13 |
| Total | 4.01 | 0.21 | 66.01 | 471.41 | 20.23 | 3.8 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore|binance" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="2" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="4" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="other" out="Hoth"/>
      <Node type="rolling_zscore" in="Hoth" window="720|1620" out="ZHoth"/>
      <Node type="universe" in="ZHoth" universeId="MinCap20MVol2M_NF10" out="UHoth"/>
      <Node type="csrank" in="UHoth" out="RHoth"/>
      <Node type="add" in="RHoth,RHoth" out="RO2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RO2,RHh" out="ROH"/>
      <Node type="add" in="Rc2,ROH" out="COH"/>
      <Node type="add" in="Ro2,COH" out="B"/>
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
      <Node type="add" in="Phk,Phk" out="Phk2"/>
      <Node type="load_template_data" name="eth.cex.share" exchange="binance" class="all" out="Sb"/>
      <Node type="rolling_delta" in="Sb" window="3" out="dSb"/>
      <Node type="rolling_decay" in="dSb" window="12" out="dsb"/>
      <Node type="universe" in="dsb" universeId="MinCap20MVol2M_NF10" out="dsbu"/>
      <Node type="csrank" in="dsbu" out="RSb"/>
      <Node type="add" in="RSb,RSb" out="RSb2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" out="Nk"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="Gk"/>
      <Node type="rolling_sum" in="Nk" window="4" out="rnk"/>
      <Node type="rolling_sum" in="Gk" window="24" out="rgk"/>
      <Node type="div" in="rnk,rgk" out="rk"/>
      <Node type="rolling_decay" in="rk" window="24|48" out="dk"/>
      <Node type="universe" in="dk" universeId="MinCap20MVol2M_NF10" out="dku"/>
      <Node type="csrank" in="dku" out="RK"/>
      <Node type="flip" in="RK" out="RKN"/>
      <Node type="add" in="RKN,RKN" out="RKN2"/>
      <Node type="add" in="RoN,RcN" out="b1"/>
      <Node type="add" in="RHoth,RHh" out="b2"/>
      <Node type="add" in="b1,b2" out="B1"/>
      <Node type="add" in="RSb2,RKN2" out="FA"/>
      <Node type="add" in="Phk,RKN2" out="FB"/>
      <Node type="add" in="RSb2,Phk" out="FC"/>
      <Node type="add" in="FA,Phk" out="FD"/>
      <Node type="add" in="RHh,RHh" out="RHh2"/>
      <Node type="add" in="RKN2,Phk" out="KP"/>
      <Node type="add" in="RKN2,RSb" out="KPS"/>
      <Node type="add" in="RKN2,RSb2" out="KPS2"/>
      <Node type="add" in="B1,RHh" out="B1H"/>
      <Node type="add" in="B1,RHh2" out="B1H2"/>
      <Node type="add" in="KP,B1H" out="KPB"/>
      <Node type="add" in="KPS,B1H2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1491 · bitmeta · af-eth-flow-holding-8 select18 · set 5
- Title: set 1479 fine-tuned to loosen its ties with 1421/1230 (0.72/0.70), top share offshore|binance x other-wallet inventory z 720|1620, korea decay 24|48
- Sentence: When the largest offshore exchange wallets hand part of a coin's inventory to trading wallets while its exchange inventory builds and fresh coins reach selling venues, it is being readied for sale; short it, long the coins Korean buyers deposit.
- Params: `{"To.exchange": "binance", "ZHoth.window": "720", "dk.window": "48"}`
- Pool corr: 0.4485659766572132  ·  mine: 0.9309855571528393

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.44 | 0.18 | 70.83 | 451.21 | 22.86 | 4.24 | 27.0 | 27.0 |
| semiOS | 8.22 | 0.43 | 55.14 | 446.7 | 4.23 | 3.44 | 51.0 | 51.0 |
| Total | 4.01 | 0.21 | 65.66 | 449.7 | 22.86 | 3.98 | 35.0 | 35.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.25 | 0.17 | 105.6 | 488.18 | 22.86 | 5.93 |
| 2022 | 4.78 | 0.25 | 71.61 | 463.26 | 7.23 | 4.24 |
| 2023 | 6.3 | 0.33 | 67.29 | 436.72 | 4.47 | 4.22 |
| 2024 | 2.1 | 0.11 | 39.2 | 416.59 | 18.9 | 2.58 |
| 2025 | 11.08 | 0.58 | 86.48 | 433.35 | 1.5 | 5.47 |
| 2026 | 2.67 | 0.14 | 23.77 | 460.08 | 4.23 | 1.42 |
| IS | 3.44 | 0.18 | 70.83 | 451.21 | 22.86 | 4.24 |
| semiOS | 8.22 | 0.43 | 55.14 | 446.7 | 4.23 | 3.44 |
| Total | 4.01 | 0.21 | 65.66 | 449.7 | 22.86 | 3.98 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore|binance" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="2" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="4" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="other" out="Hoth"/>
      <Node type="rolling_zscore" in="Hoth" window="720|1620" out="ZHoth"/>
      <Node type="universe" in="ZHoth" universeId="MinCap20MVol2M_NF10" out="UHoth"/>
      <Node type="csrank" in="UHoth" out="RHoth"/>
      <Node type="add" in="RHoth,RHoth" out="RO2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RO2,RHh" out="ROH"/>
      <Node type="add" in="Rc2,ROH" out="COH"/>
      <Node type="add" in="Ro2,COH" out="B"/>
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
      <Node type="add" in="Phk,Phk" out="Phk2"/>
      <Node type="load_template_data" name="eth.cex.share" exchange="binance" class="all" out="Sb"/>
      <Node type="rolling_delta" in="Sb" window="3" out="dSb"/>
      <Node type="rolling_decay" in="dSb" window="12" out="dsb"/>
      <Node type="universe" in="dsb" universeId="MinCap20MVol2M_NF10" out="dsbu"/>
      <Node type="csrank" in="dsbu" out="RSb"/>
      <Node type="add" in="RSb,RSb" out="RSb2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" out="Nk"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="Gk"/>
      <Node type="rolling_sum" in="Nk" window="4" out="rnk"/>
      <Node type="rolling_sum" in="Gk" window="24" out="rgk"/>
      <Node type="div" in="rnk,rgk" out="rk"/>
      <Node type="rolling_decay" in="rk" window="24|48" out="dk"/>
      <Node type="universe" in="dk" universeId="MinCap20MVol2M_NF10" out="dku"/>
      <Node type="csrank" in="dku" out="RK"/>
      <Node type="flip" in="RK" out="RKN"/>
      <Node type="add" in="RKN,RKN" out="RKN2"/>
      <Node type="add" in="RoN,RcN" out="b1"/>
      <Node type="add" in="RHoth,RHh" out="b2"/>
      <Node type="add" in="b1,b2" out="B1"/>
      <Node type="add" in="RSb2,RKN2" out="FA"/>
      <Node type="add" in="Phk,RKN2" out="FB"/>
      <Node type="add" in="RSb2,Phk" out="FC"/>
      <Node type="add" in="FA,Phk" out="FD"/>
      <Node type="add" in="RHh,RHh" out="RHh2"/>
      <Node type="add" in="RKN2,Phk" out="KP"/>
      <Node type="add" in="RKN2,RSb" out="KPS"/>
      <Node type="add" in="RKN2,RSb2" out="KPS2"/>
      <Node type="add" in="B1,RHh" out="B1H"/>
      <Node type="add" in="B1,RHh2" out="B1H2"/>
      <Node type="add" in="KP,B1H" out="KPB"/>
      <Node type="add" in="KPS,B1H2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1492 · bitmeta · af-eth-flow-holding-8 select18 · set 6
- Title: set 1479 fine-tuned to loosen its ties with 1421/1230 (0.72/0.70), top share offshore|binance x other-wallet inventory z 720|1620, korea decay 24|48
- Sentence: When the largest offshore exchange wallets hand part of a coin's inventory to trading wallets while its exchange inventory builds and fresh coins reach selling venues, it is being readied for sale; short it, long the coins Korean buyers deposit.
- Params: `{"To.exchange": "binance", "ZHoth.window": "1620", "dk.window": "24"}`
- Pool corr: 0.4702560663809152  ·  mine: 0.9508765231267947

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.63 | 0.19 | 71.73 | 470.99 | 18.59 | 4.11 | 27.0 | 27.0 |
| semiOS | 8.02 | 0.42 | 53.44 | 466.24 | 3.36 | 3.2 | 52.0 | 52.0 |
| Total | 4.01 | 0.21 | 65.68 | 469.4 | 18.59 | 3.8 | 35.0 | 36.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.25 | 0.17 | 104.28 | 513.28 | 18.43 | 5.57 |
| 2022 | 5.73 | 0.3 | 81.53 | 481.42 | 6.94 | 4.64 |
| 2023 | 5.92 | 0.31 | 61.71 | 451.57 | 3.61 | 3.74 |
| 2024 | 2.1 | 0.11 | 39.66 | 437.62 | 18.59 | 2.48 |
| 2025 | 10.51 | 0.55 | 82.82 | 453.16 | 1.57 | 5.01 |
| 2026 | 2.67 | 0.14 | 24.06 | 479.36 | 3.36 | 1.38 |
| IS | 3.63 | 0.19 | 71.73 | 470.99 | 18.59 | 4.11 |
| semiOS | 8.02 | 0.42 | 53.44 | 466.24 | 3.36 | 3.2 |
| Total | 4.01 | 0.21 | 65.68 | 469.4 | 18.59 | 3.8 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore|binance" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="2" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="4" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="other" out="Hoth"/>
      <Node type="rolling_zscore" in="Hoth" window="720|1620" out="ZHoth"/>
      <Node type="universe" in="ZHoth" universeId="MinCap20MVol2M_NF10" out="UHoth"/>
      <Node type="csrank" in="UHoth" out="RHoth"/>
      <Node type="add" in="RHoth,RHoth" out="RO2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RO2,RHh" out="ROH"/>
      <Node type="add" in="Rc2,ROH" out="COH"/>
      <Node type="add" in="Ro2,COH" out="B"/>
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
      <Node type="add" in="Phk,Phk" out="Phk2"/>
      <Node type="load_template_data" name="eth.cex.share" exchange="binance" class="all" out="Sb"/>
      <Node type="rolling_delta" in="Sb" window="3" out="dSb"/>
      <Node type="rolling_decay" in="dSb" window="12" out="dsb"/>
      <Node type="universe" in="dsb" universeId="MinCap20MVol2M_NF10" out="dsbu"/>
      <Node type="csrank" in="dsbu" out="RSb"/>
      <Node type="add" in="RSb,RSb" out="RSb2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" out="Nk"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="Gk"/>
      <Node type="rolling_sum" in="Nk" window="4" out="rnk"/>
      <Node type="rolling_sum" in="Gk" window="24" out="rgk"/>
      <Node type="div" in="rnk,rgk" out="rk"/>
      <Node type="rolling_decay" in="rk" window="24|48" out="dk"/>
      <Node type="universe" in="dk" universeId="MinCap20MVol2M_NF10" out="dku"/>
      <Node type="csrank" in="dku" out="RK"/>
      <Node type="flip" in="RK" out="RKN"/>
      <Node type="add" in="RKN,RKN" out="RKN2"/>
      <Node type="add" in="RoN,RcN" out="b1"/>
      <Node type="add" in="RHoth,RHh" out="b2"/>
      <Node type="add" in="b1,b2" out="B1"/>
      <Node type="add" in="RSb2,RKN2" out="FA"/>
      <Node type="add" in="Phk,RKN2" out="FB"/>
      <Node type="add" in="RSb2,Phk" out="FC"/>
      <Node type="add" in="FA,Phk" out="FD"/>
      <Node type="add" in="RHh,RHh" out="RHh2"/>
      <Node type="add" in="RKN2,Phk" out="KP"/>
      <Node type="add" in="RKN2,RSb" out="KPS"/>
      <Node type="add" in="RKN2,RSb2" out="KPS2"/>
      <Node type="add" in="B1,RHh" out="B1H"/>
      <Node type="add" in="B1,RHh2" out="B1H2"/>
      <Node type="add" in="KP,B1H" out="KPB"/>
      <Node type="add" in="KPS,B1H2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1493 · bitmeta · af-eth-flow-holding-8 select18 · set 7
- Title: set 1479 fine-tuned to loosen its ties with 1421/1230 (0.72/0.70), top share offshore|binance x other-wallet inventory z 720|1620, korea decay 24|48
- Sentence: When the largest offshore exchange wallets hand part of a coin's inventory to trading wallets while its exchange inventory builds and fresh coins reach selling venues, it is being readied for sale; short it, long the coins Korean buyers deposit.
- Params: `{"To.exchange": "binance", "ZHoth.window": "1620", "dk.window": "48"}`
- Pool corr: 0.45083599681515807  ·  mine: 0.9172903237875059

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.44 | 0.18 | 68.55 | 448.81 | 23.04 | 4.13 | 27.0 | 27.0 |
| semiOS | 8.22 | 0.43 | 56.2 | 444.2 | 3.72 | 3.52 | 52.0 | 52.0 |
| Total | 4.01 | 0.21 | 64.49 | 447.26 | 23.04 | 3.93 | 35.0 | 35.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.87 | 0.15 | 95.87 | 486.7 | 23.04 | 5.4 |
| 2022 | 4.97 | 0.26 | 72.4 | 459.2 | 6.91 | 4.32 |
| 2023 | 5.92 | 0.31 | 63.91 | 433.09 | 4.93 | 4.04 |
| 2024 | 2.29 | 0.12 | 42.37 | 416.15 | 17.57 | 2.79 |
| 2025 | 11.08 | 0.58 | 87.48 | 432.29 | 1.53 | 5.54 |
| 2026 | 2.87 | 0.15 | 24.9 | 456.14 | 3.72 | 1.5 |
| IS | 3.44 | 0.18 | 68.55 | 448.81 | 23.04 | 4.13 |
| semiOS | 8.22 | 0.43 | 56.2 | 444.2 | 3.72 | 3.52 |
| Total | 4.01 | 0.21 | 64.49 | 447.26 | 23.04 | 3.93 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore|binance" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="2" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="4" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="other" out="Hoth"/>
      <Node type="rolling_zscore" in="Hoth" window="720|1620" out="ZHoth"/>
      <Node type="universe" in="ZHoth" universeId="MinCap20MVol2M_NF10" out="UHoth"/>
      <Node type="csrank" in="UHoth" out="RHoth"/>
      <Node type="add" in="RHoth,RHoth" out="RO2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RO2,RHh" out="ROH"/>
      <Node type="add" in="Rc2,ROH" out="COH"/>
      <Node type="add" in="Ro2,COH" out="B"/>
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
      <Node type="add" in="Phk,Phk" out="Phk2"/>
      <Node type="load_template_data" name="eth.cex.share" exchange="binance" class="all" out="Sb"/>
      <Node type="rolling_delta" in="Sb" window="3" out="dSb"/>
      <Node type="rolling_decay" in="dSb" window="12" out="dsb"/>
      <Node type="universe" in="dsb" universeId="MinCap20MVol2M_NF10" out="dsbu"/>
      <Node type="csrank" in="dsbu" out="RSb"/>
      <Node type="add" in="RSb,RSb" out="RSb2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" out="Nk"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="Gk"/>
      <Node type="rolling_sum" in="Nk" window="4" out="rnk"/>
      <Node type="rolling_sum" in="Gk" window="24" out="rgk"/>
      <Node type="div" in="rnk,rgk" out="rk"/>
      <Node type="rolling_decay" in="rk" window="24|48" out="dk"/>
      <Node type="universe" in="dk" universeId="MinCap20MVol2M_NF10" out="dku"/>
      <Node type="csrank" in="dku" out="RK"/>
      <Node type="flip" in="RK" out="RKN"/>
      <Node type="add" in="RKN,RKN" out="RKN2"/>
      <Node type="add" in="RoN,RcN" out="b1"/>
      <Node type="add" in="RHoth,RHh" out="b2"/>
      <Node type="add" in="b1,b2" out="B1"/>
      <Node type="add" in="RSb2,RKN2" out="FA"/>
      <Node type="add" in="Phk,RKN2" out="FB"/>
      <Node type="add" in="RSb2,Phk" out="FC"/>
      <Node type="add" in="FA,Phk" out="FD"/>
      <Node type="add" in="RHh,RHh" out="RHh2"/>
      <Node type="add" in="RKN2,Phk" out="KP"/>
      <Node type="add" in="RKN2,RSb" out="KPS"/>
      <Node type="add" in="RKN2,RSb2" out="KPS2"/>
      <Node type="add" in="B1,RHh" out="B1H"/>
      <Node type="add" in="B1,RHh2" out="B1H2"/>
      <Node type="add" in="KP,B1H" out="KPB"/>
      <Node type="add" in="KPS,B1H2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1494 · bitmeta · af-eth-flow-holding-8 select19 · set 0
- Title: set 1479 with the Binance deposits share leg (1h, decay 6, from 1122) x1 in place of the Binance share-of-inventory leg, korea decay 24|48, inventory x1|x2
- Sentence: When the largest offshore exchange wallets hand part of a coin's inventory to trading wallets while its exchange inventory builds and fresh coins reach selling venues, it is being readied for sale; short it, long the coins Korean buyers deposit.
- Params: `{"dk.window": "24", "s.in": "KPS,B1H"}`
- Pool corr: 0.4128083748806879  ·  mine: 0.9459932216485818

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.82 | 0.2 | 73.47 | 624.22 | 13.94 | 3.19 | 27.0 | 27.0 |
| semiOS | 7.83 | 0.41 | 55.65 | 597.2 | 4.74 | 2.58 | 52.0 | 52.0 |
| Total | 4.39 | 0.23 | 67.57 | 615.21 | 13.94 | 2.99 | 35.0 | 35.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.06 | 0.16 | 95.76 | 681.35 | 13.94 | 3.85 |
| 2022 | 5.54 | 0.29 | 82.3 | 634.62 | 6.93 | 3.55 |
| 2023 | 6.5 | 0.34 | 65.35 | 606.01 | 3.56 | 2.95 |
| 2024 | 2.67 | 0.14 | 50.72 | 574.82 | 12.85 | 2.42 |
| 2025 | 10.32 | 0.54 | 81.23 | 584.85 | 2.67 | 3.81 |
| 2026 | 3.25 | 0.17 | 30.07 | 609.63 | 4.74 | 1.35 |
| IS | 3.82 | 0.2 | 73.47 | 624.22 | 13.94 | 3.19 |
| semiOS | 7.83 | 0.41 | 55.65 | 597.2 | 4.74 | 2.58 |
| Total | 4.39 | 0.23 | 67.57 | 615.21 | 13.94 | 2.99 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="2" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="4" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="other" out="Hoth"/>
      <Node type="rolling_zscore" in="Hoth" window="720" out="ZHoth"/>
      <Node type="universe" in="ZHoth" universeId="MinCap20MVol2M_NF10" out="UHoth"/>
      <Node type="csrank" in="UHoth" out="RHoth"/>
      <Node type="add" in="RHoth,RHoth" out="RO2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RO2,RHh" out="ROH"/>
      <Node type="add" in="Rc2,ROH" out="COH"/>
      <Node type="add" in="Ro2,COH" out="B"/>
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
      <Node type="add" in="Phk,Phk" out="Phk2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="1" out="rfb"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="Gb"/>
      <Node type="rolling_sum" in="Gb" window="24" out="rgb"/>
      <Node type="div" in="rfb,rgb" out="Sb"/>
      <Node type="rolling_decay" in="Sb" window="6" out="dSb"/>
      <Node type="universe" in="dSb" universeId="MinCap20MVol2M_NF10" out="dsb"/>
      <Node type="universe" in="dsb" universeId="MinCap20MVol2M_NF10" out="dsbu"/>
      <Node type="csrank" in="dsbu" out="RSb"/>
      <Node type="add" in="RSb,RSb" out="RSb2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" out="Nk"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="Gk"/>
      <Node type="rolling_sum" in="Nk" window="4" out="rnk"/>
      <Node type="rolling_sum" in="Gk" window="24" out="rgk"/>
      <Node type="div" in="rnk,rgk" out="rk"/>
      <Node type="rolling_decay" in="rk" window="24|48" out="dk"/>
      <Node type="universe" in="dk" universeId="MinCap20MVol2M_NF10" out="dku"/>
      <Node type="csrank" in="dku" out="RK"/>
      <Node type="flip" in="RK" out="RKN"/>
      <Node type="add" in="RKN,RKN" out="RKN2"/>
      <Node type="add" in="RoN,RcN" out="b1"/>
      <Node type="add" in="RHoth,RHh" out="b2"/>
      <Node type="add" in="b1,b2" out="B1"/>
      <Node type="add" in="RSb2,RKN2" out="FA"/>
      <Node type="add" in="Phk,RKN2" out="FB"/>
      <Node type="add" in="RSb2,Phk" out="FC"/>
      <Node type="add" in="FA,Phk" out="FD"/>
      <Node type="add" in="RHh,RHh" out="RHh2"/>
      <Node type="add" in="RKN2,Phk" out="KP"/>
      <Node type="add" in="RKN2,RSb" out="KPS"/>
      <Node type="add" in="RKN2,RSb2" out="KPS2"/>
      <Node type="add" in="B1,RHh" out="B1H"/>
      <Node type="add" in="B1,RHh2" out="B1H2"/>
      <Node type="add" in="KP,B1H" out="KPB"/>
      <Node type="add" in="KPS,B1H|KPS,B1H2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1495 · bitmeta · af-eth-flow-holding-8 select19 · set 1
- Title: set 1479 with the Binance deposits share leg (1h, decay 6, from 1122) x1 in place of the Binance share-of-inventory leg, korea decay 24|48, inventory x1|x2
- Sentence: When the largest offshore exchange wallets hand part of a coin's inventory to trading wallets while its exchange inventory builds and fresh coins reach selling venues, it is being readied for sale; short it, long the coins Korean buyers deposit.
- Params: `{"dk.window": "24", "s.in": "KPS,B1H2"}`
- Pool corr: 0.3647689749643142  ·  mine: 0.9604801006527285

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.63 | 0.19 | 70.33 | 540.34 | 16.11 | 3.53 | 27.0 | 27.0 |
| semiOS | 7.64 | 0.4 | 54.54 | 513.61 | 4.63 | 2.94 | 52.0 | 52.0 |
| Total | 4.01 | 0.21 | 65.12 | 531.43 | 16.11 | 3.33 | 35.0 | 35.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.06 | 0.16 | 94.67 | 583.45 | 16.11 | 4.45 |
| 2022 | 5.35 | 0.28 | 79.99 | 551.6 | 6.77 | 3.97 |
| 2023 | 6.11 | 0.32 | 61.86 | 527.05 | 3.7 | 3.22 |
| 2024 | 2.29 | 0.12 | 45.15 | 499.18 | 13.49 | 2.48 |
| 2025 | 9.93 | 0.52 | 77.18 | 502.91 | 2.48 | 4.2 |
| 2026 | 3.44 | 0.18 | 31.88 | 524.37 | 4.63 | 1.67 |
| IS | 3.63 | 0.19 | 70.33 | 540.34 | 16.11 | 3.53 |
| semiOS | 7.64 | 0.4 | 54.54 | 513.61 | 4.63 | 2.94 |
| Total | 4.01 | 0.21 | 65.12 | 531.43 | 16.11 | 3.33 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="2" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="4" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="other" out="Hoth"/>
      <Node type="rolling_zscore" in="Hoth" window="720" out="ZHoth"/>
      <Node type="universe" in="ZHoth" universeId="MinCap20MVol2M_NF10" out="UHoth"/>
      <Node type="csrank" in="UHoth" out="RHoth"/>
      <Node type="add" in="RHoth,RHoth" out="RO2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RO2,RHh" out="ROH"/>
      <Node type="add" in="Rc2,ROH" out="COH"/>
      <Node type="add" in="Ro2,COH" out="B"/>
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
      <Node type="add" in="Phk,Phk" out="Phk2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="1" out="rfb"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="Gb"/>
      <Node type="rolling_sum" in="Gb" window="24" out="rgb"/>
      <Node type="div" in="rfb,rgb" out="Sb"/>
      <Node type="rolling_decay" in="Sb" window="6" out="dSb"/>
      <Node type="universe" in="dSb" universeId="MinCap20MVol2M_NF10" out="dsb"/>
      <Node type="universe" in="dsb" universeId="MinCap20MVol2M_NF10" out="dsbu"/>
      <Node type="csrank" in="dsbu" out="RSb"/>
      <Node type="add" in="RSb,RSb" out="RSb2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" out="Nk"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="Gk"/>
      <Node type="rolling_sum" in="Nk" window="4" out="rnk"/>
      <Node type="rolling_sum" in="Gk" window="24" out="rgk"/>
      <Node type="div" in="rnk,rgk" out="rk"/>
      <Node type="rolling_decay" in="rk" window="24|48" out="dk"/>
      <Node type="universe" in="dk" universeId="MinCap20MVol2M_NF10" out="dku"/>
      <Node type="csrank" in="dku" out="RK"/>
      <Node type="flip" in="RK" out="RKN"/>
      <Node type="add" in="RKN,RKN" out="RKN2"/>
      <Node type="add" in="RoN,RcN" out="b1"/>
      <Node type="add" in="RHoth,RHh" out="b2"/>
      <Node type="add" in="b1,b2" out="B1"/>
      <Node type="add" in="RSb2,RKN2" out="FA"/>
      <Node type="add" in="Phk,RKN2" out="FB"/>
      <Node type="add" in="RSb2,Phk" out="FC"/>
      <Node type="add" in="FA,Phk" out="FD"/>
      <Node type="add" in="RHh,RHh" out="RHh2"/>
      <Node type="add" in="RKN2,Phk" out="KP"/>
      <Node type="add" in="RKN2,RSb" out="KPS"/>
      <Node type="add" in="RKN2,RSb2" out="KPS2"/>
      <Node type="add" in="B1,RHh" out="B1H"/>
      <Node type="add" in="B1,RHh2" out="B1H2"/>
      <Node type="add" in="KP,B1H" out="KPB"/>
      <Node type="add" in="KPS,B1H|KPS,B1H2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1496 · bitmeta · af-eth-flow-holding-8 select19 · set 2
- Title: set 1479 with the Binance deposits share leg (1h, decay 6, from 1122) x1 in place of the Binance share-of-inventory leg, korea decay 24|48, inventory x1|x2
- Sentence: When the largest offshore exchange wallets hand part of a coin's inventory to trading wallets while its exchange inventory builds and fresh coins reach selling venues, it is being readied for sale; short it, long the coins Korean buyers deposit.
- Params: `{"dk.window": "48", "s.in": "KPS,B1H"}`
- Pool corr: 0.39056445397979206  ·  mine: 0.9259618024019038

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.44 | 0.18 | 67.45 | 600.6 | 19.63 | 3.05 | 27.0 | 27.0 |
| semiOS | 8.22 | 0.43 | 58.68 | 569.83 | 5.5 | 2.84 | 52.0 | 51.0 |
| Total | 4.01 | 0.21 | 64.58 | 590.33 | 19.63 | 2.98 | 35.0 | 35.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.87 | 0.15 | 85.11 | 652.81 | 19.63 | 3.57 |
| 2022 | 4.59 | 0.24 | 70.31 | 610.77 | 6.82 | 3.15 |
| 2023 | 6.5 | 0.34 | 68.46 | 586.61 | 4.87 | 3.2 |
| 2024 | 2.29 | 0.12 | 46.29 | 552.09 | 12.67 | 2.3 |
| 2025 | 10.7 | 0.56 | 86.62 | 560.14 | 2.28 | 4.24 |
| 2026 | 3.25 | 0.17 | 30.71 | 579.56 | 5.5 | 1.45 |
| IS | 3.44 | 0.18 | 67.45 | 600.6 | 19.63 | 3.05 |
| semiOS | 8.22 | 0.43 | 58.68 | 569.83 | 5.5 | 2.84 |
| Total | 4.01 | 0.21 | 64.58 | 590.33 | 19.63 | 2.98 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="2" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="4" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="other" out="Hoth"/>
      <Node type="rolling_zscore" in="Hoth" window="720" out="ZHoth"/>
      <Node type="universe" in="ZHoth" universeId="MinCap20MVol2M_NF10" out="UHoth"/>
      <Node type="csrank" in="UHoth" out="RHoth"/>
      <Node type="add" in="RHoth,RHoth" out="RO2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RO2,RHh" out="ROH"/>
      <Node type="add" in="Rc2,ROH" out="COH"/>
      <Node type="add" in="Ro2,COH" out="B"/>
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
      <Node type="add" in="Phk,Phk" out="Phk2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="1" out="rfb"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="Gb"/>
      <Node type="rolling_sum" in="Gb" window="24" out="rgb"/>
      <Node type="div" in="rfb,rgb" out="Sb"/>
      <Node type="rolling_decay" in="Sb" window="6" out="dSb"/>
      <Node type="universe" in="dSb" universeId="MinCap20MVol2M_NF10" out="dsb"/>
      <Node type="universe" in="dsb" universeId="MinCap20MVol2M_NF10" out="dsbu"/>
      <Node type="csrank" in="dsbu" out="RSb"/>
      <Node type="add" in="RSb,RSb" out="RSb2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" out="Nk"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="Gk"/>
      <Node type="rolling_sum" in="Nk" window="4" out="rnk"/>
      <Node type="rolling_sum" in="Gk" window="24" out="rgk"/>
      <Node type="div" in="rnk,rgk" out="rk"/>
      <Node type="rolling_decay" in="rk" window="24|48" out="dk"/>
      <Node type="universe" in="dk" universeId="MinCap20MVol2M_NF10" out="dku"/>
      <Node type="csrank" in="dku" out="RK"/>
      <Node type="flip" in="RK" out="RKN"/>
      <Node type="add" in="RKN,RKN" out="RKN2"/>
      <Node type="add" in="RoN,RcN" out="b1"/>
      <Node type="add" in="RHoth,RHh" out="b2"/>
      <Node type="add" in="b1,b2" out="B1"/>
      <Node type="add" in="RSb2,RKN2" out="FA"/>
      <Node type="add" in="Phk,RKN2" out="FB"/>
      <Node type="add" in="RSb2,Phk" out="FC"/>
      <Node type="add" in="FA,Phk" out="FD"/>
      <Node type="add" in="RHh,RHh" out="RHh2"/>
      <Node type="add" in="RKN2,Phk" out="KP"/>
      <Node type="add" in="RKN2,RSb" out="KPS"/>
      <Node type="add" in="RKN2,RSb2" out="KPS2"/>
      <Node type="add" in="B1,RHh" out="B1H"/>
      <Node type="add" in="B1,RHh2" out="B1H2"/>
      <Node type="add" in="KP,B1H" out="KPB"/>
      <Node type="add" in="KPS,B1H|KPS,B1H2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1497 · bitmeta · af-eth-flow-holding-8 select19 · set 3
- Title: set 1479 with the Binance deposits share leg (1h, decay 6, from 1122) x1 in place of the Binance share-of-inventory leg, korea decay 24|48, inventory x1|x2
- Sentence: When the largest offshore exchange wallets hand part of a coin's inventory to trading wallets while its exchange inventory builds and fresh coins reach selling venues, it is being readied for sale; short it, long the coins Korean buyers deposit.
- Params: `{"dk.window": "48", "s.in": "KPS,B1H2"}`
- Pool corr: 0.34751249817908275  ·  mine: 0.9056135144040142

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.44 | 0.18 | 67.05 | 521.12 | 22.22 | 3.49 | 27.0 | 27.0 |
| semiOS | 7.83 | 0.41 | 56.84 | 491.15 | 5.28 | 3.2 | 52.0 | 51.0 |
| Total | 3.82 | 0.2 | 63.72 | 511.12 | 22.22 | 3.4 | 35.0 | 35.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.87 | 0.15 | 89.42 | 562.34 | 22.22 | 4.36 |
| 2022 | 4.78 | 0.25 | 70.32 | 531.11 | 6.86 | 3.63 |
| 2023 | 6.11 | 0.32 | 64.28 | 510.62 | 5.35 | 3.45 |
| 2024 | 2.29 | 0.12 | 44.62 | 480.34 | 13.31 | 2.55 |
| 2025 | 10.32 | 0.54 | 81.55 | 482.47 | 2.14 | 4.63 |
| 2026 | 3.44 | 0.18 | 32.11 | 499.87 | 5.28 | 1.76 |
| IS | 3.44 | 0.18 | 67.05 | 521.12 | 22.22 | 3.49 |
| semiOS | 7.83 | 0.41 | 56.84 | 491.15 | 5.28 | 3.2 |
| Total | 3.82 | 0.2 | 63.72 | 511.12 | 22.22 | 3.4 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="2" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="Ro2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="cold" out="Tc"/>
      <Node type="rolling_delta" in="Tc" window="4" out="dTc"/>
      <Node type="rolling_decay" in="dTc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="dcu"/>
      <Node type="csrank" in="dcu" out="Rc"/>
      <Node type="flip" in="Rc" out="RcN"/>
      <Node type="add" in="RcN,RcN" out="Rc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="other" out="Hoth"/>
      <Node type="rolling_zscore" in="Hoth" window="720" out="ZHoth"/>
      <Node type="universe" in="ZHoth" universeId="MinCap20MVol2M_NF10" out="UHoth"/>
      <Node type="csrank" in="UHoth" out="RHoth"/>
      <Node type="add" in="RHoth,RHoth" out="RO2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RO2,RHh" out="ROH"/>
      <Node type="add" in="Rc2,ROH" out="COH"/>
      <Node type="add" in="Ro2,COH" out="B"/>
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
      <Node type="add" in="Phk,Phk" out="Phk2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="1" out="rfb"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="Gb"/>
      <Node type="rolling_sum" in="Gb" window="24" out="rgb"/>
      <Node type="div" in="rfb,rgb" out="Sb"/>
      <Node type="rolling_decay" in="Sb" window="6" out="dSb"/>
      <Node type="universe" in="dSb" universeId="MinCap20MVol2M_NF10" out="dsb"/>
      <Node type="universe" in="dsb" universeId="MinCap20MVol2M_NF10" out="dsbu"/>
      <Node type="csrank" in="dsbu" out="RSb"/>
      <Node type="add" in="RSb,RSb" out="RSb2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" out="Nk"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" out="Gk"/>
      <Node type="rolling_sum" in="Nk" window="4" out="rnk"/>
      <Node type="rolling_sum" in="Gk" window="24" out="rgk"/>
      <Node type="div" in="rnk,rgk" out="rk"/>
      <Node type="rolling_decay" in="rk" window="24|48" out="dk"/>
      <Node type="universe" in="dk" universeId="MinCap20MVol2M_NF10" out="dku"/>
      <Node type="csrank" in="dku" out="RK"/>
      <Node type="flip" in="RK" out="RKN"/>
      <Node type="add" in="RKN,RKN" out="RKN2"/>
      <Node type="add" in="RoN,RcN" out="b1"/>
      <Node type="add" in="RHoth,RHh" out="b2"/>
      <Node type="add" in="b1,b2" out="B1"/>
      <Node type="add" in="RSb2,RKN2" out="FA"/>
      <Node type="add" in="Phk,RKN2" out="FB"/>
      <Node type="add" in="RSb2,Phk" out="FC"/>
      <Node type="add" in="FA,Phk" out="FD"/>
      <Node type="add" in="RHh,RHh" out="RHh2"/>
      <Node type="add" in="RKN2,Phk" out="KP"/>
      <Node type="add" in="RKN2,RSb" out="KPS"/>
      <Node type="add" in="RKN2,RSb2" out="KPS2"/>
      <Node type="add" in="B1,RHh" out="B1H"/>
      <Node type="add" in="B1,RHh2" out="B1H2"/>
      <Node type="add" in="KP,B1H" out="KPB"/>
      <Node type="add" in="KPS,B1H|KPS,B1H2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1543 · bitmeta · af-bsc-flow-holding-c7 select2 · set 0
- Title: bsc 137 flow legs (hot breadth day and 6h, crossvenue) plus the fast Binance deposits leg of set 1516 (decay 6|12, weight 1|2), with or without the 137 holding mix
- Sentence: Bsc coins whose deposits spread over many hot wallets and venues while a burst of fresh coins lands on Binance within hours are being prepared for sale; short them and long the coins that leave exchanges quietly.
- Params: `{"db.window": "6", "s.in": "sf,Ib", "A.in": "FS,M"}`
- Pool corr: 0.30970587986455445  ·  mine: 0.2884774668811023

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 32.0 | 323.97 | 13.03 | 2.78 | 17.0 | 17.0 |
| semiOS | 4.2 | 0.22 | 57.6 | 317.21 | 8.08 | 4.96 | 31.0 | 32.0 |
| Total | 2.29 | 0.12 | 40.5 | 321.7 | 13.03 | 3.5 | 21.0 | 22.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.06 | 0.16 | 82.27 | 305.93 | 11.97 | 7.37 |
| 2022 | 1.34 | 0.07 | 19.46 | 338.51 | 13.03 | 1.57 |
| 2023 | 2.67 | 0.14 | 25.96 | 334.61 | 8.33 | 2.13 |
| 2024 | 0.0 | 0.0 | 0.14 | 316.7 | 11.23 | 0.01 |
| 2025 | 4.78 | 0.25 | 65.21 | 332.68 | 5.71 | 5.37 |
| 2026 | 3.25 | 0.17 | 49.96 | 301.75 | 8.08 | 4.54 |
| IS | 1.72 | 0.09 | 32.0 | 323.97 | 13.03 | 2.78 |
| semiOS | 4.2 | 0.22 | 57.6 | 317.21 | 8.08 | 4.96 |
| Total | 2.29 | 0.12 | 40.5 | 321.7 | 13.03 | 3.5 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" exchange="all" class="hot" out="Hi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" exchange="all" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="24" out="Hsd"/>
      <Node type="rolling_sum" in="Ht" window="24" out="Hst"/>
      <Node type="div" in="Hsd,Hst" out="Hr"/>
      <Node type="rolling_decay" in="Hr" window="72" out="Hy"/>
      <Node type="universe" in="Hy" universeId="MinCap20MVol2M_NF10" out="Hu"/>
      <Node type="csrank" in="Hu" out="Hk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" exchange="all" class="all" out="Xx"/>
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
      <Node type="add" in="s2,Phk" out="sf"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="2" out="rfb"/>
      <Node type="div" in="rfb,rg" out="rb"/>
      <Node type="rolling_decay" in="rb" window="6|12" out="db"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
      <Node type="csrank" in="ub" out="Ib"/>
      <Node type="add" in="Ib,Ib" out="I2"/>
      <Node type="add" in="sf,Ib|sf,I2" out="s"/>
      <Node type="flip" in="s" out="FS"/>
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
      <Node type="rolling_decay" in="M0" window="168" out="M"/>
      <Node type="add" in="FS,M|FS,FS" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1547 · bitmeta · af-bsc-flow-holding-c7 select2 · set 4
- Title: bsc 137 flow legs (hot breadth day and 6h, crossvenue) plus the fast Binance deposits leg of set 1516 (decay 6|12, weight 1|2), with or without the 137 holding mix
- Sentence: Bsc coins whose deposits spread over many hot wallets and venues while a burst of fresh coins lands on Binance within hours are being prepared for sale; short them and long the coins that leave exchanges quietly.
- Params: `{"db.window": "12", "s.in": "sf,Ib", "A.in": "FS,M"}`
- Pool corr: 0.3145297731889291  ·  mine: 0.26155832995581474

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.53 | 0.08 | 30.16 | 273.56 | 14.32 | 3.11 | 17.0 | 17.0 |
| semiOS | 4.39 | 0.23 | 58.42 | 271.12 | 7.97 | 5.88 | 30.0 | 32.0 |
| Total | 2.29 | 0.12 | 39.54 | 272.72 | 14.32 | 4.03 | 21.0 | 22.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.06 | 0.16 | 80.03 | 257.42 | 12.45 | 8.52 |
| 2022 | 1.15 | 0.06 | 15.49 | 289.55 | 14.32 | 1.47 |
| 2023 | 2.48 | 0.13 | 24.31 | 281.69 | 9.68 | 2.36 |
| 2024 | 0.0 | 0.0 | 0.62 | 265.41 | 11.49 | 0.06 |
| 2025 | 4.97 | 0.26 | 67.38 | 283.63 | 5.47 | 6.51 |
| 2026 | 3.25 | 0.17 | 49.43 | 258.64 | 7.97 | 5.24 |
| IS | 1.53 | 0.08 | 30.16 | 273.56 | 14.32 | 3.11 |
| semiOS | 4.39 | 0.23 | 58.42 | 271.12 | 7.97 | 5.88 |
| Total | 2.29 | 0.12 | 39.54 | 272.72 | 14.32 | 4.03 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" exchange="all" class="hot" out="Hi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" exchange="all" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="24" out="Hsd"/>
      <Node type="rolling_sum" in="Ht" window="24" out="Hst"/>
      <Node type="div" in="Hsd,Hst" out="Hr"/>
      <Node type="rolling_decay" in="Hr" window="72" out="Hy"/>
      <Node type="universe" in="Hy" universeId="MinCap20MVol2M_NF10" out="Hu"/>
      <Node type="csrank" in="Hu" out="Hk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" exchange="all" class="all" out="Xx"/>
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
      <Node type="add" in="s2,Phk" out="sf"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="2" out="rfb"/>
      <Node type="div" in="rfb,rg" out="rb"/>
      <Node type="rolling_decay" in="rb" window="6|12" out="db"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
      <Node type="csrank" in="ub" out="Ib"/>
      <Node type="add" in="Ib,Ib" out="I2"/>
      <Node type="add" in="sf,Ib|sf,I2" out="s"/>
      <Node type="flip" in="s" out="FS"/>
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
      <Node type="rolling_decay" in="M0" window="168" out="M"/>
      <Node type="add" in="FS,M|FS,FS" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1548 · bitmeta · af-bsc-flow-holding-c7 select2 · set 5
- Title: bsc 137 flow legs (hot breadth day and 6h, crossvenue) plus the fast Binance deposits leg of set 1516 (decay 6|12, weight 1|2), with or without the 137 holding mix
- Sentence: Bsc coins whose deposits spread over many hot wallets and venues while a burst of fresh coins lands on Binance within hours are being prepared for sale; short them and long the coins that leave exchanges quietly.
- Params: `{"db.window": "12", "s.in": "sf,Ib", "A.in": "FS,FS"}`
- Pool corr: 0.421369789347834  ·  mine: 0.2811695900850556

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 36.74 | 300.47 | 12.93 | 3.52 | 18.0 | 18.0 |
| semiOS | 3.25 | 0.17 | 46.11 | 299.26 | 8.98 | 4.21 | 33.0 | 36.0 |
| Total | 2.29 | 0.12 | 39.86 | 300.05 | 12.93 | 3.75 | 23.0 | 24.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.82 | 0.2 | 103.26 | 277.73 | 12.24 | 10.19 |
| 2022 | 0.57 | 0.03 | 7.52 | 317.35 | 12.93 | 0.65 |
| 2023 | 2.1 | 0.11 | 21.36 | 308.42 | 6.85 | 1.9 |
| 2024 | 1.15 | 0.06 | 14.87 | 298.27 | 9.25 | 1.37 |
| 2025 | 3.44 | 0.18 | 51.87 | 309.69 | 8.98 | 4.59 |
| 2026 | 2.87 | 0.15 | 40.28 | 288.86 | 5.53 | 3.82 |
| IS | 1.91 | 0.1 | 36.74 | 300.47 | 12.93 | 3.52 |
| semiOS | 3.25 | 0.17 | 46.11 | 299.26 | 8.98 | 4.21 |
| Total | 2.29 | 0.12 | 39.86 | 300.05 | 12.93 | 3.75 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" exchange="all" class="hot" out="Hi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" exchange="all" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="24" out="Hsd"/>
      <Node type="rolling_sum" in="Ht" window="24" out="Hst"/>
      <Node type="div" in="Hsd,Hst" out="Hr"/>
      <Node type="rolling_decay" in="Hr" window="72" out="Hy"/>
      <Node type="universe" in="Hy" universeId="MinCap20MVol2M_NF10" out="Hu"/>
      <Node type="csrank" in="Hu" out="Hk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" exchange="all" class="all" out="Xx"/>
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
      <Node type="add" in="s2,Phk" out="sf"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="2" out="rfb"/>
      <Node type="div" in="rfb,rg" out="rb"/>
      <Node type="rolling_decay" in="rb" window="6|12" out="db"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
      <Node type="csrank" in="ub" out="Ib"/>
      <Node type="add" in="Ib,Ib" out="I2"/>
      <Node type="add" in="sf,Ib|sf,I2" out="s"/>
      <Node type="flip" in="s" out="FS"/>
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
      <Node type="rolling_decay" in="M0" window="168" out="M"/>
      <Node type="add" in="FS,M|FS,FS" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1549 · bitmeta · af-bsc-flow-holding-c7 select2 · set 6
- Title: bsc 137 flow legs (hot breadth day and 6h, crossvenue) plus the fast Binance deposits leg of set 1516 (decay 6|12, weight 1|2), with or without the 137 holding mix
- Sentence: Bsc coins whose deposits spread over many hot wallets and venues while a burst of fresh coins lands on Binance within hours are being prepared for sale; short them and long the coins that leave exchanges quietly.
- Params: `{"db.window": "12", "s.in": "sf,I2", "A.in": "FS,M"}`
- Pool corr: 0.26975115669433475  ·  mine: 0.34123108926230383

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 30.74 | 363.53 | 15.34 | 2.38 | 17.0 | 18.0 |
| semiOS | 4.78 | 0.25 | 67.44 | 348.39 | 6.56 | 5.31 | 31.0 | 32.0 |
| Total | 2.48 | 0.13 | 42.94 | 358.46 | 15.34 | 3.36 | 21.0 | 22.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.06 | 0.16 | 79.2 | 341.86 | 11.92 | 6.35 |
| 2022 | 1.15 | 0.06 | 15.91 | 382.21 | 15.34 | 1.14 |
| 2023 | 2.29 | 0.12 | 24.01 | 375.49 | 9.85 | 1.75 |
| 2024 | 0.38 | 0.02 | 3.68 | 354.39 | 11.29 | 0.28 |
| 2025 | 4.97 | 0.26 | 70.28 | 369.18 | 5.61 | 5.22 |
| 2026 | 4.01 | 0.21 | 64.57 | 327.63 | 6.56 | 5.4 |
| IS | 1.72 | 0.09 | 30.74 | 363.53 | 15.34 | 2.38 |
| semiOS | 4.78 | 0.25 | 67.44 | 348.39 | 6.56 | 5.31 |
| Total | 2.48 | 0.13 | 42.94 | 358.46 | 15.34 | 3.36 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" exchange="all" class="hot" out="Hi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" exchange="all" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="24" out="Hsd"/>
      <Node type="rolling_sum" in="Ht" window="24" out="Hst"/>
      <Node type="div" in="Hsd,Hst" out="Hr"/>
      <Node type="rolling_decay" in="Hr" window="72" out="Hy"/>
      <Node type="universe" in="Hy" universeId="MinCap20MVol2M_NF10" out="Hu"/>
      <Node type="csrank" in="Hu" out="Hk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" exchange="all" class="all" out="Xx"/>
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
      <Node type="add" in="s2,Phk" out="sf"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="2" out="rfb"/>
      <Node type="div" in="rfb,rg" out="rb"/>
      <Node type="rolling_decay" in="rb" window="6|12" out="db"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
      <Node type="csrank" in="ub" out="Ib"/>
      <Node type="add" in="Ib,Ib" out="I2"/>
      <Node type="add" in="sf,Ib|sf,I2" out="s"/>
      <Node type="flip" in="s" out="FS"/>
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
      <Node type="rolling_decay" in="M0" window="168" out="M"/>
      <Node type="add" in="FS,M|FS,FS" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1559 · bitmeta · af-bsc-flow-holding-c7 select3 · set 0
- Title: set 1549 (137 flow legs + fast Binance deposits x2 + holding mix, pnl corr 0.71 with 137) with Binance leg x2|x3, decay 8|12 and the holding-mix inventory on all|binance|offshore venues to move it away from 137
- Sentence: Bsc coins whose deposits spread over many hot wallets and venues while a burst of fresh coins lands on Binance within hours are being prepared for sale; short them and long the coins that leave exchanges quietly.
- Params: `{"db.window": "8", "s.in": "sf,I2", "H.exchange": "all"}`
- Pool corr: 0.2826865645549097  ·  mine: 0.960766207175455

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 35.3 | 419.97 | 12.8 | 2.37 | 17.0 | 18.0 |
| semiOS | 4.59 | 0.24 | 67.53 | 400.98 | 6.68 | 4.62 | 31.0 | 32.0 |
| Total | 2.67 | 0.14 | 46.03 | 413.62 | 12.8 | 3.12 | 21.0 | 23.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.63 | 0.19 | 89.65 | 393.73 | 10.54 | 6.24 |
| 2022 | 1.53 | 0.08 | 21.17 | 438.16 | 12.8 | 1.32 |
| 2023 | 2.67 | 0.14 | 27.89 | 435.53 | 8.95 | 1.75 |
| 2024 | 0.19 | 0.01 | 2.41 | 412.3 | 11.31 | 0.16 |
| 2025 | 4.78 | 0.25 | 68.78 | 425.32 | 6.25 | 4.43 |
| 2026 | 4.2 | 0.22 | 66.26 | 376.66 | 6.68 | 4.82 |
| IS | 1.91 | 0.1 | 35.3 | 419.97 | 12.8 | 2.37 |
| semiOS | 4.59 | 0.24 | 67.53 | 400.98 | 6.68 | 4.62 |
| Total | 2.67 | 0.14 | 46.03 | 413.62 | 12.8 | 3.12 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" exchange="all" class="hot" out="Hi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" exchange="all" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="24" out="Hsd"/>
      <Node type="rolling_sum" in="Ht" window="24" out="Hst"/>
      <Node type="div" in="Hsd,Hst" out="Hr"/>
      <Node type="rolling_decay" in="Hr" window="72" out="Hy"/>
      <Node type="universe" in="Hy" universeId="MinCap20MVol2M_NF10" out="Hu"/>
      <Node type="csrank" in="Hu" out="Hk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" exchange="all" class="all" out="Xx"/>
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
      <Node type="add" in="s2,Phk" out="sf"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="2" out="rfb"/>
      <Node type="div" in="rfb,rg" out="rb"/>
      <Node type="rolling_decay" in="rb" window="8|12" out="db"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
      <Node type="csrank" in="ub" out="Ib"/>
      <Node type="add" in="Ib,Ib" out="I2"/>
      <Node type="add" in="I2,Ib" out="I3"/>
      <Node type="add" in="sf,I2|sf,I3" out="s"/>
      <Node type="flip" in="s" out="FS"/>
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="all|binance|offshore" class="all" out="H"/>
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
      <Node type="rolling_decay" in="M0" window="168" out="M"/>
      <Node type="add" in="FS,M" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1561 · bitmeta · af-bsc-flow-holding-c7 select3 · set 2
- Title: set 1549 (137 flow legs + fast Binance deposits x2 + holding mix, pnl corr 0.71 with 137) with Binance leg x2|x3, decay 8|12 and the holding-mix inventory on all|binance|offshore venues to move it away from 137
- Sentence: Bsc coins whose deposits spread over many hot wallets and venues while a burst of fresh coins lands on Binance within hours are being prepared for sale; short them and long the coins that leave exchanges quietly.
- Params: `{"db.window": "8", "s.in": "sf,I2", "H.exchange": "offshore"}`
- Pool corr: 0.27939684028535205  ·  mine: 0.9570300306347305

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 35.58 | 422.46 | 13.14 | 2.38 | 17.0 | 18.0 |
| semiOS | 4.78 | 0.25 | 68.51 | 405.5 | 6.65 | 4.64 | 31.0 | 32.0 |
| Total | 2.67 | 0.14 | 46.54 | 416.8 | 13.14 | 3.13 | 21.0 | 23.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.63 | 0.19 | 89.74 | 394.05 | 10.56 | 6.24 |
| 2022 | 1.34 | 0.07 | 19.24 | 439.5 | 13.14 | 1.2 |
| 2023 | 2.87 | 0.15 | 28.63 | 440.1 | 8.2 | 1.78 |
| 2024 | 0.38 | 0.02 | 4.66 | 416.09 | 11.2 | 0.31 |
| 2025 | 4.97 | 0.26 | 71.05 | 431.44 | 5.74 | 4.51 |
| 2026 | 4.2 | 0.22 | 65.93 | 379.59 | 6.65 | 4.76 |
| IS | 1.91 | 0.1 | 35.58 | 422.46 | 13.14 | 2.38 |
| semiOS | 4.78 | 0.25 | 68.51 | 405.5 | 6.65 | 4.64 |
| Total | 2.67 | 0.14 | 46.54 | 416.8 | 13.14 | 3.13 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" exchange="all" class="hot" out="Hi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" exchange="all" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="24" out="Hsd"/>
      <Node type="rolling_sum" in="Ht" window="24" out="Hst"/>
      <Node type="div" in="Hsd,Hst" out="Hr"/>
      <Node type="rolling_decay" in="Hr" window="72" out="Hy"/>
      <Node type="universe" in="Hy" universeId="MinCap20MVol2M_NF10" out="Hu"/>
      <Node type="csrank" in="Hu" out="Hk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" exchange="all" class="all" out="Xx"/>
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
      <Node type="add" in="s2,Phk" out="sf"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="2" out="rfb"/>
      <Node type="div" in="rfb,rg" out="rb"/>
      <Node type="rolling_decay" in="rb" window="8|12" out="db"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
      <Node type="csrank" in="ub" out="Ib"/>
      <Node type="add" in="Ib,Ib" out="I2"/>
      <Node type="add" in="I2,Ib" out="I3"/>
      <Node type="add" in="sf,I2|sf,I3" out="s"/>
      <Node type="flip" in="s" out="FS"/>
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="all|binance|offshore" class="all" out="H"/>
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
      <Node type="rolling_decay" in="M0" window="168" out="M"/>
      <Node type="add" in="FS,M" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1565 · bitmeta · af-bsc-flow-holding-c7 select3 · set 6
- Title: set 1549 (137 flow legs + fast Binance deposits x2 + holding mix, pnl corr 0.71 with 137) with Binance leg x2|x3, decay 8|12 and the holding-mix inventory on all|binance|offshore venues to move it away from 137
- Sentence: Bsc coins whose deposits spread over many hot wallets and venues while a burst of fresh coins lands on Binance within hours are being prepared for sale; short them and long the coins that leave exchanges quietly.
- Params: `{"db.window": "12", "s.in": "sf,I2", "H.exchange": "all"}`
- Pool corr: 0.26975115669433475  ·  mine: 0.9513814528743219

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 30.74 | 363.53 | 15.34 | 2.38 | 17.0 | 18.0 |
| semiOS | 4.78 | 0.25 | 67.44 | 348.39 | 6.56 | 5.31 | 31.0 | 32.0 |
| Total | 2.48 | 0.13 | 42.94 | 358.46 | 15.34 | 3.36 | 21.0 | 22.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.06 | 0.16 | 79.2 | 341.86 | 11.92 | 6.35 |
| 2022 | 1.15 | 0.06 | 15.91 | 382.21 | 15.34 | 1.14 |
| 2023 | 2.29 | 0.12 | 24.01 | 375.49 | 9.85 | 1.75 |
| 2024 | 0.38 | 0.02 | 3.68 | 354.39 | 11.29 | 0.28 |
| 2025 | 4.97 | 0.26 | 70.28 | 369.18 | 5.61 | 5.22 |
| 2026 | 4.01 | 0.21 | 64.57 | 327.63 | 6.56 | 5.4 |
| IS | 1.72 | 0.09 | 30.74 | 363.53 | 15.34 | 2.38 |
| semiOS | 4.78 | 0.25 | 67.44 | 348.39 | 6.56 | 5.31 |
| Total | 2.48 | 0.13 | 42.94 | 358.46 | 15.34 | 3.36 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" exchange="all" class="hot" out="Hi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" exchange="all" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="24" out="Hsd"/>
      <Node type="rolling_sum" in="Ht" window="24" out="Hst"/>
      <Node type="div" in="Hsd,Hst" out="Hr"/>
      <Node type="rolling_decay" in="Hr" window="72" out="Hy"/>
      <Node type="universe" in="Hy" universeId="MinCap20MVol2M_NF10" out="Hu"/>
      <Node type="csrank" in="Hu" out="Hk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" exchange="all" class="all" out="Xx"/>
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
      <Node type="add" in="s2,Phk" out="sf"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="2" out="rfb"/>
      <Node type="div" in="rfb,rg" out="rb"/>
      <Node type="rolling_decay" in="rb" window="8|12" out="db"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
      <Node type="csrank" in="ub" out="Ib"/>
      <Node type="add" in="Ib,Ib" out="I2"/>
      <Node type="add" in="I2,Ib" out="I3"/>
      <Node type="add" in="sf,I2|sf,I3" out="s"/>
      <Node type="flip" in="s" out="FS"/>
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="all|binance|offshore" class="all" out="H"/>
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
      <Node type="rolling_decay" in="M0" window="168" out="M"/>
      <Node type="add" in="FS,M" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1567 · bitmeta · af-bsc-flow-holding-c7 select3 · set 8
- Title: set 1549 (137 flow legs + fast Binance deposits x2 + holding mix, pnl corr 0.71 with 137) with Binance leg x2|x3, decay 8|12 and the holding-mix inventory on all|binance|offshore venues to move it away from 137
- Sentence: Bsc coins whose deposits spread over many hot wallets and venues while a burst of fresh coins lands on Binance within hours are being prepared for sale; short them and long the coins that leave exchanges quietly.
- Params: `{"db.window": "12", "s.in": "sf,I2", "H.exchange": "offshore"}`
- Pool corr: 0.27006357498640465  ·  mine: 0.9466277280360486

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 30.98 | 365.6 | 15.63 | 2.4 | 17.0 | 18.0 |
| semiOS | 4.78 | 0.25 | 68.47 | 352.28 | 6.55 | 5.32 | 31.0 | 32.0 |
| Total | 2.48 | 0.13 | 43.44 | 361.14 | 15.63 | 3.37 | 21.0 | 22.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.06 | 0.16 | 79.27 | 342.13 | 11.95 | 6.35 |
| 2022 | 0.96 | 0.05 | 14.0 | 383.24 | 15.63 | 1.0 |
| 2023 | 2.48 | 0.13 | 24.6 | 379.43 | 9.23 | 1.78 |
| 2024 | 0.38 | 0.02 | 5.9 | 357.45 | 11.1 | 0.45 |
| 2025 | 5.16 | 0.27 | 72.56 | 374.43 | 5.07 | 5.31 |
| 2026 | 4.01 | 0.21 | 64.34 | 330.16 | 6.55 | 5.34 |
| IS | 1.72 | 0.09 | 30.98 | 365.6 | 15.63 | 2.4 |
| semiOS | 4.78 | 0.25 | 68.47 | 352.28 | 6.55 | 5.32 |
| Total | 2.48 | 0.13 | 43.44 | 361.14 | 15.63 | 3.37 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" exchange="all" class="hot" out="Hi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" exchange="all" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="24" out="Hsd"/>
      <Node type="rolling_sum" in="Ht" window="24" out="Hst"/>
      <Node type="div" in="Hsd,Hst" out="Hr"/>
      <Node type="rolling_decay" in="Hr" window="72" out="Hy"/>
      <Node type="universe" in="Hy" universeId="MinCap20MVol2M_NF10" out="Hu"/>
      <Node type="csrank" in="Hu" out="Hk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" exchange="all" class="all" out="Xx"/>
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
      <Node type="add" in="s2,Phk" out="sf"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="2" out="rfb"/>
      <Node type="div" in="rfb,rg" out="rb"/>
      <Node type="rolling_decay" in="rb" window="8|12" out="db"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
      <Node type="csrank" in="ub" out="Ib"/>
      <Node type="add" in="Ib,Ib" out="I2"/>
      <Node type="add" in="I2,Ib" out="I3"/>
      <Node type="add" in="sf,I2|sf,I3" out="s"/>
      <Node type="flip" in="s" out="FS"/>
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="all|binance|offshore" class="all" out="H"/>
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
      <Node type="rolling_decay" in="M0" window="168" out="M"/>
      <Node type="add" in="FS,M" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1577 · bitmeta · af-eth-flow-holding-c7 select3 · set 0
- Title: robust_probe of idea 261 set 2
- Sentence: Ethereum tokens flowing into custodians and onto Binance within hours, while custodian stock of the token sits high against its month, are being staged for block sales; short them and long the tokens custodians are drawing down.
- Params: `{"rg.window": "16", "db.window": "4"}`
- Pool corr: 0.38361185527898134  ·  mine: 0.9808824314240345

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.25 | 0.17 | 68.95 | 861.77 | 11.69 | 2.16 | 30.0 | 30.0 |
| semiOS | 9.55 | 0.5 | 78.78 | 717.97 | 1.65 | 3.0 | 62.0 | 63.0 |
| Total | 4.01 | 0.21 | 72.26 | 813.8 | 11.69 | 2.44 | 40.0 | 41.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.87 | 0.15 | 109.09 | 999.75 | 11.69 | 2.99 |
| 2022 | 4.01 | 0.21 | 58.08 | 840.7 | 3.89 | 1.89 |
| 2023 | 4.39 | 0.23 | 42.49 | 839.19 | 6.8 | 1.39 |
| 2024 | 4.2 | 0.22 | 66.34 | 767.17 | 7.18 | 2.37 |
| 2025 | 9.36 | 0.49 | 72.46 | 696.01 | 1.65 | 2.85 |
| 2026 | 10.13 | 0.53 | 85.07 | 739.99 | 1.01 | 3.15 |
| IS | 3.25 | 0.17 | 68.95 | 861.77 | 11.69 | 2.16 |
| semiOS | 9.55 | 0.5 | 78.78 | 717.97 | 1.65 | 3.0 |
| Total | 4.01 | 0.21 | 72.26 | 813.8 | 11.69 | 2.44 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="16|24|36" out="rg"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="custody" class="all" out="Fc"/>
      <Node type="rolling_sum" in="Fc" window="24" out="rfc"/>
      <Node type="div" in="rfc,rg" out="rc"/>
      <Node type="rolling_decay" in="rc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="uc"/>
      <Node type="csrank" in="uc" out="Ic"/>
      <Node type="add" in="Ic,Ic" out="Ic2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="1" out="rfb"/>
      <Node type="div" in="rfb,rg" out="rb"/>
      <Node type="rolling_decay" in="rb" window="4|6|9" out="db"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
      <Node type="csrank" in="ub" out="Ib"/>
      <Node type="add" in="Ib,Ib" out="Ib2"/>
      <Node type="add" in="Ib2,Ib" out="Ib3"/>
      <Node type="add" in="Ic2,Ib2" out="s1"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="custody" class="all" out="Hc"/>
      <Node type="rolling_zscore" in="Hc" window="720" out="ZHc"/>
      <Node type="universe" in="ZHc" universeId="MinCap20MVol2M_NF10" out="UHc"/>
      <Node type="csrank" in="UHc" out="RHc"/>
      <Node type="add" in="RHc,RHc" out="RHc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Ha"/>
      <Node type="rolling_zscore" in="Ha" window="720" out="ZHa"/>
      <Node type="universe" in="ZHa" universeId="MinCap20MVol2M_NF10" out="UHa"/>
      <Node type="csrank" in="UHa" out="RHa"/>
      <Node type="add" in="s1,RHa" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1578 · bitmeta · af-eth-flow-holding-c7 select3 · set 1
- Title: robust_probe of idea 261 set 2
- Sentence: Ethereum tokens flowing into custodians and onto Binance within hours, while custodian stock of the token sits high against its month, are being staged for block sales; short them and long the tokens custodians are drawing down.
- Params: `{"rg.window": "16", "db.window": "6"}`
- Pool corr: 0.37704052046008546  ·  mine: 0.956965447616003

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.25 | 0.17 | 69.03 | 708.2 | 11.92 | 2.66 | 29.0 | 31.0 |
| semiOS | 9.36 | 0.49 | 77.17 | 577.91 | 1.71 | 3.66 | 61.0 | 63.0 |
| Total | 3.82 | 0.2 | 71.78 | 664.75 | 11.92 | 2.99 | 40.0 | 41.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.67 | 0.14 | 100.36 | 828.17 | 11.92 | 3.32 |
| 2022 | 4.01 | 0.21 | 57.15 | 690.39 | 4.22 | 2.27 |
| 2023 | 4.59 | 0.24 | 44.49 | 695.3 | 6.09 | 1.75 |
| 2024 | 4.2 | 0.22 | 74.36 | 618.76 | 6.57 | 3.29 |
| 2025 | 9.17 | 0.48 | 72.84 | 562.96 | 1.71 | 3.54 |
| 2026 | 9.55 | 0.5 | 81.46 | 592.92 | 1.03 | 3.76 |
| IS | 3.25 | 0.17 | 69.03 | 708.2 | 11.92 | 2.66 |
| semiOS | 9.36 | 0.49 | 77.17 | 577.91 | 1.71 | 3.66 |
| Total | 3.82 | 0.2 | 71.78 | 664.75 | 11.92 | 2.99 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="16|24|36" out="rg"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="custody" class="all" out="Fc"/>
      <Node type="rolling_sum" in="Fc" window="24" out="rfc"/>
      <Node type="div" in="rfc,rg" out="rc"/>
      <Node type="rolling_decay" in="rc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="uc"/>
      <Node type="csrank" in="uc" out="Ic"/>
      <Node type="add" in="Ic,Ic" out="Ic2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="1" out="rfb"/>
      <Node type="div" in="rfb,rg" out="rb"/>
      <Node type="rolling_decay" in="rb" window="4|6|9" out="db"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
      <Node type="csrank" in="ub" out="Ib"/>
      <Node type="add" in="Ib,Ib" out="Ib2"/>
      <Node type="add" in="Ib2,Ib" out="Ib3"/>
      <Node type="add" in="Ic2,Ib2" out="s1"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="custody" class="all" out="Hc"/>
      <Node type="rolling_zscore" in="Hc" window="720" out="ZHc"/>
      <Node type="universe" in="ZHc" universeId="MinCap20MVol2M_NF10" out="UHc"/>
      <Node type="csrank" in="UHc" out="RHc"/>
      <Node type="add" in="RHc,RHc" out="RHc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Ha"/>
      <Node type="rolling_zscore" in="Ha" window="720" out="ZHa"/>
      <Node type="universe" in="ZHa" universeId="MinCap20MVol2M_NF10" out="UHa"/>
      <Node type="csrank" in="UHa" out="RHa"/>
      <Node type="add" in="s1,RHa" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1579 · bitmeta · af-eth-flow-holding-c7 select3 · set 2
- Title: robust_probe of idea 261 set 2
- Sentence: Ethereum tokens flowing into custodians and onto Binance within hours, while custodian stock of the token sits high against its month, are being staged for block sales; short them and long the tokens custodians are drawing down.
- Params: `{"rg.window": "16", "db.window": "9"}`
- Pool corr: 0.34552460610695623  ·  mine: 0.9154793201396796

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.44 | 0.18 | 70.74 | 589.17 | 9.25 | 3.28 | 28.0 | 31.0 |
| semiOS | 8.79 | 0.46 | 71.38 | 473.8 | 1.63 | 4.12 | 60.0 | 64.0 |
| Total | 3.82 | 0.2 | 70.97 | 550.69 | 9.25 | 3.56 | 39.0 | 42.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.67 | 0.14 | 102.62 | 686.32 | 9.25 | 4.1 |
| 2022 | 4.01 | 0.21 | 57.43 | 582.64 | 4.0 | 2.7 |
| 2023 | 4.78 | 0.25 | 46.72 | 580.88 | 5.73 | 2.2 |
| 2024 | 4.39 | 0.23 | 76.36 | 506.66 | 5.74 | 4.13 |
| 2025 | 8.98 | 0.47 | 70.09 | 463.89 | 1.63 | 4.14 |
| 2026 | 8.22 | 0.43 | 72.61 | 483.74 | 1.19 | 4.11 |
| IS | 3.44 | 0.18 | 70.74 | 589.17 | 9.25 | 3.28 |
| semiOS | 8.79 | 0.46 | 71.38 | 473.8 | 1.63 | 4.12 |
| Total | 3.82 | 0.2 | 70.97 | 550.69 | 9.25 | 3.56 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="16|24|36" out="rg"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="custody" class="all" out="Fc"/>
      <Node type="rolling_sum" in="Fc" window="24" out="rfc"/>
      <Node type="div" in="rfc,rg" out="rc"/>
      <Node type="rolling_decay" in="rc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="uc"/>
      <Node type="csrank" in="uc" out="Ic"/>
      <Node type="add" in="Ic,Ic" out="Ic2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="1" out="rfb"/>
      <Node type="div" in="rfb,rg" out="rb"/>
      <Node type="rolling_decay" in="rb" window="4|6|9" out="db"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
      <Node type="csrank" in="ub" out="Ib"/>
      <Node type="add" in="Ib,Ib" out="Ib2"/>
      <Node type="add" in="Ib2,Ib" out="Ib3"/>
      <Node type="add" in="Ic2,Ib2" out="s1"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="custody" class="all" out="Hc"/>
      <Node type="rolling_zscore" in="Hc" window="720" out="ZHc"/>
      <Node type="universe" in="ZHc" universeId="MinCap20MVol2M_NF10" out="UHc"/>
      <Node type="csrank" in="UHc" out="RHc"/>
      <Node type="add" in="RHc,RHc" out="RHc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Ha"/>
      <Node type="rolling_zscore" in="Ha" window="720" out="ZHa"/>
      <Node type="universe" in="ZHa" universeId="MinCap20MVol2M_NF10" out="UHa"/>
      <Node type="csrank" in="UHa" out="RHa"/>
      <Node type="add" in="s1,RHa" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1580 · bitmeta · af-eth-flow-holding-c7 select3 · set 3
- Title: robust_probe of idea 261 set 2
- Sentence: Ethereum tokens flowing into custodians and onto Binance within hours, while custodian stock of the token sits high against its month, are being staged for block sales; short them and long the tokens custodians are drawing down.
- Params: `{"rg.window": "24", "db.window": "4"}`
- Pool corr: 0.39523474389830343  ·  mine: 0.9627860950854393

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.44 | 0.18 | 69.38 | 837.34 | 10.7 | 2.24 | 30.0 | 30.0 |
| semiOS | 9.36 | 0.49 | 76.78 | 691.82 | 1.7 | 3.04 | 63.0 | 64.0 |
| Total | 4.01 | 0.21 | 71.88 | 788.79 | 10.7 | 2.51 | 41.0 | 41.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.87 | 0.15 | 107.01 | 981.22 | 10.7 | 2.99 |
| 2022 | 4.01 | 0.21 | 56.72 | 809.73 | 4.87 | 1.92 |
| 2023 | 4.39 | 0.23 | 43.52 | 815.86 | 6.31 | 1.46 |
| 2024 | 4.39 | 0.23 | 70.48 | 742.24 | 7.18 | 2.6 |
| 2025 | 8.98 | 0.47 | 70.41 | 669.44 | 1.7 | 2.88 |
| 2026 | 10.13 | 0.53 | 83.11 | 714.26 | 0.95 | 3.19 |
| IS | 3.44 | 0.18 | 69.38 | 837.34 | 10.7 | 2.24 |
| semiOS | 9.36 | 0.49 | 76.78 | 691.82 | 1.7 | 3.04 |
| Total | 4.01 | 0.21 | 71.88 | 788.79 | 10.7 | 2.51 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="16|24|36" out="rg"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="custody" class="all" out="Fc"/>
      <Node type="rolling_sum" in="Fc" window="24" out="rfc"/>
      <Node type="div" in="rfc,rg" out="rc"/>
      <Node type="rolling_decay" in="rc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="uc"/>
      <Node type="csrank" in="uc" out="Ic"/>
      <Node type="add" in="Ic,Ic" out="Ic2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="1" out="rfb"/>
      <Node type="div" in="rfb,rg" out="rb"/>
      <Node type="rolling_decay" in="rb" window="4|6|9" out="db"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
      <Node type="csrank" in="ub" out="Ib"/>
      <Node type="add" in="Ib,Ib" out="Ib2"/>
      <Node type="add" in="Ib2,Ib" out="Ib3"/>
      <Node type="add" in="Ic2,Ib2" out="s1"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="custody" class="all" out="Hc"/>
      <Node type="rolling_zscore" in="Hc" window="720" out="ZHc"/>
      <Node type="universe" in="ZHc" universeId="MinCap20MVol2M_NF10" out="UHc"/>
      <Node type="csrank" in="UHc" out="RHc"/>
      <Node type="add" in="RHc,RHc" out="RHc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Ha"/>
      <Node type="rolling_zscore" in="Ha" window="720" out="ZHa"/>
      <Node type="universe" in="ZHa" universeId="MinCap20MVol2M_NF10" out="UHa"/>
      <Node type="csrank" in="UHa" out="RHa"/>
      <Node type="add" in="s1,RHa" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1581 · bitmeta · af-eth-flow-holding-c7 select3 · set 4
- Title: robust_probe of idea 261 set 2
- Sentence: Ethereum tokens flowing into custodians and onto Binance within hours, while custodian stock of the token sits high against its month, are being staged for block sales; short them and long the tokens custodians are drawing down.
- Params: `{"rg.window": "24", "db.window": "6"}`
- Pool corr: 0.38902628866387035  ·  mine: 0.9350803458976872

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.25 | 0.17 | 68.29 | 680.96 | 13.35 | 2.73 | 30.0 | 31.0 |
| semiOS | 9.17 | 0.48 | 74.87 | 551.3 | 1.76 | 3.72 | 62.0 | 64.0 |
| Total | 3.82 | 0.2 | 70.52 | 637.71 | 13.35 | 3.06 | 40.0 | 42.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.48 | 0.13 | 98.61 | 803.04 | 13.35 | 3.36 |
| 2022 | 3.82 | 0.2 | 55.09 | 657.25 | 6.05 | 2.3 |
| 2023 | 4.78 | 0.25 | 45.32 | 669.69 | 5.59 | 1.85 |
| 2024 | 4.39 | 0.23 | 74.42 | 593.61 | 6.57 | 3.43 |
| 2025 | 8.98 | 0.47 | 70.23 | 535.87 | 1.76 | 3.59 |
| 2026 | 9.55 | 0.5 | 79.47 | 566.79 | 1.0 | 3.84 |
| IS | 3.25 | 0.17 | 68.29 | 680.96 | 13.35 | 2.73 |
| semiOS | 9.17 | 0.48 | 74.87 | 551.3 | 1.76 | 3.72 |
| Total | 3.82 | 0.2 | 70.52 | 637.71 | 13.35 | 3.06 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="16|24|36" out="rg"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="custody" class="all" out="Fc"/>
      <Node type="rolling_sum" in="Fc" window="24" out="rfc"/>
      <Node type="div" in="rfc,rg" out="rc"/>
      <Node type="rolling_decay" in="rc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="uc"/>
      <Node type="csrank" in="uc" out="Ic"/>
      <Node type="add" in="Ic,Ic" out="Ic2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="1" out="rfb"/>
      <Node type="div" in="rfb,rg" out="rb"/>
      <Node type="rolling_decay" in="rb" window="4|6|9" out="db"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
      <Node type="csrank" in="ub" out="Ib"/>
      <Node type="add" in="Ib,Ib" out="Ib2"/>
      <Node type="add" in="Ib2,Ib" out="Ib3"/>
      <Node type="add" in="Ic2,Ib2" out="s1"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="custody" class="all" out="Hc"/>
      <Node type="rolling_zscore" in="Hc" window="720" out="ZHc"/>
      <Node type="universe" in="ZHc" universeId="MinCap20MVol2M_NF10" out="UHc"/>
      <Node type="csrank" in="UHc" out="RHc"/>
      <Node type="add" in="RHc,RHc" out="RHc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Ha"/>
      <Node type="rolling_zscore" in="Ha" window="720" out="ZHa"/>
      <Node type="universe" in="ZHa" universeId="MinCap20MVol2M_NF10" out="UHa"/>
      <Node type="csrank" in="UHa" out="RHa"/>
      <Node type="add" in="s1,RHa" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1582 · bitmeta · af-eth-flow-holding-c7 select3 · set 5
- Title: robust_probe of idea 261 set 2
- Sentence: Ethereum tokens flowing into custodians and onto Binance within hours, while custodian stock of the token sits high against its month, are being staged for block sales; short them and long the tokens custodians are drawing down.
- Params: `{"rg.window": "24", "db.window": "9"}`
- Pool corr: 0.3623913068203309  ·  mine: 0.8940018784100641
- IR estimated from pnl curve: 0.3105

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.06 | 0.16 | 64.28 | 560.71 | 8.56 | 3.18 | 29.0 | 31.0 |
| semiOS | 8.6 | 0.45 | 69.08 | 445.97 | 1.73 | 4.24 | 62.0 | 65.0 |
| Total | 3.63 | 0.19 | 65.9 | 522.44 | 8.56 | 3.53 | 40.0 | 42.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.91 | 0.1 | 78.3 | 660.99 | 8.56 | 3.25 |
| 2022 | 4.01 | 0.21 | 55.81 | 547.43 | 5.77 | 2.79 |
| 2023 | 4.97 | 0.26 | 47.08 | 553.5 | 4.91 | 2.33 |
| 2024 | 4.59 | 0.24 | 76.12 | 480.71 | 5.93 | 4.34 |
| 2025 | 8.79 | 0.46 | 67.17 | 435.47 | 1.73 | 4.23 |
| 2026 | 8.02 | 0.42 | 70.93 | 456.51 | 1.1 | 4.26 |
| IS | 3.06 | 0.16 | 64.28 | 560.71 | 8.56 | 3.18 |
| semiOS | 8.6 | 0.45 | 69.08 | 445.97 | 1.73 | 4.24 |
| Total | 3.63 | 0.19 | 65.9 | 522.44 | 8.56 | 3.53 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="16|24|36" out="rg"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="custody" class="all" out="Fc"/>
      <Node type="rolling_sum" in="Fc" window="24" out="rfc"/>
      <Node type="div" in="rfc,rg" out="rc"/>
      <Node type="rolling_decay" in="rc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="uc"/>
      <Node type="csrank" in="uc" out="Ic"/>
      <Node type="add" in="Ic,Ic" out="Ic2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="1" out="rfb"/>
      <Node type="div" in="rfb,rg" out="rb"/>
      <Node type="rolling_decay" in="rb" window="4|6|9" out="db"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
      <Node type="csrank" in="ub" out="Ib"/>
      <Node type="add" in="Ib,Ib" out="Ib2"/>
      <Node type="add" in="Ib2,Ib" out="Ib3"/>
      <Node type="add" in="Ic2,Ib2" out="s1"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="custody" class="all" out="Hc"/>
      <Node type="rolling_zscore" in="Hc" window="720" out="ZHc"/>
      <Node type="universe" in="ZHc" universeId="MinCap20MVol2M_NF10" out="UHc"/>
      <Node type="csrank" in="UHc" out="RHc"/>
      <Node type="add" in="RHc,RHc" out="RHc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Ha"/>
      <Node type="rolling_zscore" in="Ha" window="720" out="ZHa"/>
      <Node type="universe" in="ZHa" universeId="MinCap20MVol2M_NF10" out="UHa"/>
      <Node type="csrank" in="UHa" out="RHa"/>
      <Node type="add" in="s1,RHa" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1583 · bitmeta · af-eth-flow-holding-c7 select3 · set 6
- Title: robust_probe of idea 261 set 2
- Sentence: Ethereum tokens flowing into custodians and onto Binance within hours, while custodian stock of the token sits high against its month, are being staged for block sales; short them and long the tokens custodians are drawing down.
- Params: `{"rg.window": "36", "db.window": "4"}`
- Pool corr: 0.4034366364871444  ·  mine: 0.9511488506155389

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.25 | 0.17 | 70.32 | 818.43 | 13.17 | 2.31 | 31.0 | 31.0 |
| semiOS | 9.17 | 0.48 | 74.56 | 674.04 | 1.85 | 3.02 | 64.0 | 64.0 |
| Total | 3.82 | 0.2 | 71.76 | 770.26 | 13.17 | 2.55 | 42.0 | 42.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.87 | 0.15 | 115.46 | 957.39 | 13.17 | 3.3 |
| 2022 | 3.82 | 0.2 | 53.61 | 789.89 | 5.08 | 1.86 |
| 2023 | 4.39 | 0.23 | 42.44 | 799.44 | 6.33 | 1.45 |
| 2024 | 4.39 | 0.23 | 69.99 | 726.72 | 7.18 | 2.64 |
| 2025 | 8.79 | 0.46 | 68.23 | 654.06 | 1.85 | 2.86 |
| 2026 | 9.93 | 0.52 | 80.86 | 694.09 | 0.9 | 3.19 |
| IS | 3.25 | 0.17 | 70.32 | 818.43 | 13.17 | 2.31 |
| semiOS | 9.17 | 0.48 | 74.56 | 674.04 | 1.85 | 3.02 |
| Total | 3.82 | 0.2 | 71.76 | 770.26 | 13.17 | 2.55 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="16|24|36" out="rg"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="custody" class="all" out="Fc"/>
      <Node type="rolling_sum" in="Fc" window="24" out="rfc"/>
      <Node type="div" in="rfc,rg" out="rc"/>
      <Node type="rolling_decay" in="rc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="uc"/>
      <Node type="csrank" in="uc" out="Ic"/>
      <Node type="add" in="Ic,Ic" out="Ic2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="1" out="rfb"/>
      <Node type="div" in="rfb,rg" out="rb"/>
      <Node type="rolling_decay" in="rb" window="4|6|9" out="db"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
      <Node type="csrank" in="ub" out="Ib"/>
      <Node type="add" in="Ib,Ib" out="Ib2"/>
      <Node type="add" in="Ib2,Ib" out="Ib3"/>
      <Node type="add" in="Ic2,Ib2" out="s1"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="custody" class="all" out="Hc"/>
      <Node type="rolling_zscore" in="Hc" window="720" out="ZHc"/>
      <Node type="universe" in="ZHc" universeId="MinCap20MVol2M_NF10" out="UHc"/>
      <Node type="csrank" in="UHc" out="RHc"/>
      <Node type="add" in="RHc,RHc" out="RHc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Ha"/>
      <Node type="rolling_zscore" in="Ha" window="720" out="ZHa"/>
      <Node type="universe" in="ZHa" universeId="MinCap20MVol2M_NF10" out="UHa"/>
      <Node type="csrank" in="UHa" out="RHa"/>
      <Node type="add" in="s1,RHa" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1584 · bitmeta · af-eth-flow-holding-c7 select3 · set 7
- Title: robust_probe of idea 261 set 2
- Sentence: Ethereum tokens flowing into custodians and onto Binance within hours, while custodian stock of the token sits high against its month, are being staged for block sales; short them and long the tokens custodians are drawing down.
- Params: `{"rg.window": "36", "db.window": "6"}`
- Pool corr: 0.4017606581162929  ·  mine: 0.9233716041990215
- IR estimated from pnl curve: 0.3094

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.06 | 0.16 | 64.89 | 661.9 | 15.84 | 2.67 | 30.0 | 31.0 |
| semiOS | 8.79 | 0.46 | 71.94 | 533.78 | 1.92 | 3.69 | 63.0 | 65.0 |
| Total | 3.63 | 0.19 | 67.28 | 619.16 | 15.84 | 3.01 | 41.0 | 42.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.29 | 0.12 | 95.07 | 779.3 | 15.84 | 3.34 |
| 2022 | 3.63 | 0.19 | 51.59 | 636.82 | 7.32 | 2.22 |
| 2023 | 4.59 | 0.24 | 43.77 | 652.58 | 5.27 | 1.84 |
| 2024 | 4.01 | 0.21 | 69.39 | 578.68 | 6.57 | 3.29 |
| 2025 | 8.6 | 0.45 | 67.34 | 520.22 | 1.92 | 3.55 |
| 2026 | 9.17 | 0.48 | 76.52 | 547.39 | 0.97 | 3.83 |
| IS | 3.06 | 0.16 | 64.89 | 661.9 | 15.84 | 2.67 |
| semiOS | 8.79 | 0.46 | 71.94 | 533.78 | 1.92 | 3.69 |
| Total | 3.63 | 0.19 | 67.28 | 619.16 | 15.84 | 3.01 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="16|24|36" out="rg"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="custody" class="all" out="Fc"/>
      <Node type="rolling_sum" in="Fc" window="24" out="rfc"/>
      <Node type="div" in="rfc,rg" out="rc"/>
      <Node type="rolling_decay" in="rc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="uc"/>
      <Node type="csrank" in="uc" out="Ic"/>
      <Node type="add" in="Ic,Ic" out="Ic2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="1" out="rfb"/>
      <Node type="div" in="rfb,rg" out="rb"/>
      <Node type="rolling_decay" in="rb" window="4|6|9" out="db"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
      <Node type="csrank" in="ub" out="Ib"/>
      <Node type="add" in="Ib,Ib" out="Ib2"/>
      <Node type="add" in="Ib2,Ib" out="Ib3"/>
      <Node type="add" in="Ic2,Ib2" out="s1"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="custody" class="all" out="Hc"/>
      <Node type="rolling_zscore" in="Hc" window="720" out="ZHc"/>
      <Node type="universe" in="ZHc" universeId="MinCap20MVol2M_NF10" out="UHc"/>
      <Node type="csrank" in="UHc" out="RHc"/>
      <Node type="add" in="RHc,RHc" out="RHc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Ha"/>
      <Node type="rolling_zscore" in="Ha" window="720" out="ZHa"/>
      <Node type="universe" in="ZHa" universeId="MinCap20MVol2M_NF10" out="UHa"/>
      <Node type="csrank" in="UHa" out="RHa"/>
      <Node type="add" in="s1,RHa" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1586 · bitmeta · af-eth-flow-holding-c7 select4 · set 0
- Title: robust_probe of idea 261 set 5
- Sentence: Ethereum tokens flowing into custodians and onto Binance within hours, while custodian stock of the token sits high against its month, are being staged for block sales; short them and long the tokens custodians are drawing down.
- Params: `{"rg.window": "16", "db.window": "4"}`
- Pool corr: 0.39421765836831074  ·  mine: 0.9808824314240345

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.25 | 0.17 | 64.9 | 971.85 | 10.67 | 1.82 | 29.0 | 30.0 |
| semiOS | 10.32 | 0.54 | 82.57 | 811.16 | 1.73 | 2.78 | 61.0 | 64.0 |
| Total | 4.2 | 0.22 | 70.82 | 918.26 | 10.67 | 2.14 | 40.0 | 41.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.48 | 0.13 | 87.04 | 1129.83 | 10.67 | 2.11 |
| 2022 | 4.39 | 0.23 | 62.01 | 946.38 | 3.36 | 1.8 |
| 2023 | 4.78 | 0.25 | 44.51 | 944.71 | 6.15 | 1.29 |
| 2024 | 4.2 | 0.22 | 66.26 | 866.22 | 7.18 | 2.1 |
| 2025 | 10.13 | 0.53 | 78.35 | 791.09 | 1.73 | 2.71 |
| 2026 | 10.51 | 0.55 | 86.77 | 831.3 | 1.31 | 2.86 |
| IS | 3.25 | 0.17 | 64.9 | 971.85 | 10.67 | 1.82 |
| semiOS | 10.32 | 0.54 | 82.57 | 811.16 | 1.73 | 2.78 |
| Total | 4.2 | 0.22 | 70.82 | 918.26 | 10.67 | 2.14 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="16|24|36" out="rg"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="custody" class="all" out="Fc"/>
      <Node type="rolling_sum" in="Fc" window="24" out="rfc"/>
      <Node type="div" in="rfc,rg" out="rc"/>
      <Node type="rolling_decay" in="rc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="uc"/>
      <Node type="csrank" in="uc" out="Ic"/>
      <Node type="add" in="Ic,Ic" out="Ic2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="1" out="rfb"/>
      <Node type="div" in="rfb,rg" out="rb"/>
      <Node type="rolling_decay" in="rb" window="4|6|9" out="db"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
      <Node type="csrank" in="ub" out="Ib"/>
      <Node type="add" in="Ib,Ib" out="Ib2"/>
      <Node type="add" in="Ib2,Ib" out="Ib3"/>
      <Node type="add" in="Ic2,Ib3" out="s1"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="custody" class="all" out="Hc"/>
      <Node type="rolling_zscore" in="Hc" window="720" out="ZHc"/>
      <Node type="universe" in="ZHc" universeId="MinCap20MVol2M_NF10" out="UHc"/>
      <Node type="csrank" in="UHc" out="RHc"/>
      <Node type="add" in="RHc,RHc" out="RHc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Ha"/>
      <Node type="rolling_zscore" in="Ha" window="720" out="ZHa"/>
      <Node type="universe" in="ZHa" universeId="MinCap20MVol2M_NF10" out="UHa"/>
      <Node type="csrank" in="UHa" out="RHa"/>
      <Node type="add" in="s1,RHa" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1587 · bitmeta · af-eth-flow-holding-c7 select4 · set 1
- Title: robust_probe of idea 261 set 5
- Sentence: Ethereum tokens flowing into custodians and onto Binance within hours, while custodian stock of the token sits high against its month, are being staged for block sales; short them and long the tokens custodians are drawing down.
- Params: `{"rg.window": "16", "db.window": "6"}`
- Pool corr: 0.3746697943215574  ·  mine: 0.9487046994530977

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.44 | 0.18 | 65.21 | 791.89 | 9.27 | 2.27 | 28.0 | 31.0 |
| semiOS | 9.93 | 0.52 | 80.72 | 649.17 | 1.75 | 3.4 | 60.0 | 65.0 |
| Total | 4.2 | 0.22 | 70.42 | 744.3 | 9.27 | 2.65 | 39.0 | 42.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.29 | 0.12 | 78.45 | 923.71 | 9.27 | 2.33 |
| 2022 | 4.39 | 0.23 | 60.79 | 771.57 | 3.46 | 2.16 |
| 2023 | 4.97 | 0.26 | 46.86 | 779.03 | 5.48 | 1.65 |
| 2024 | 4.39 | 0.23 | 75.0 | 693.07 | 6.57 | 2.96 |
| 2025 | 10.13 | 0.53 | 78.7 | 635.8 | 1.75 | 3.39 |
| 2026 | 9.74 | 0.51 | 82.69 | 662.61 | 1.33 | 3.42 |
| IS | 3.44 | 0.18 | 65.21 | 791.89 | 9.27 | 2.27 |
| semiOS | 9.93 | 0.52 | 80.72 | 649.17 | 1.75 | 3.4 |
| Total | 4.2 | 0.22 | 70.42 | 744.3 | 9.27 | 2.65 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="16|24|36" out="rg"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="custody" class="all" out="Fc"/>
      <Node type="rolling_sum" in="Fc" window="24" out="rfc"/>
      <Node type="div" in="rfc,rg" out="rc"/>
      <Node type="rolling_decay" in="rc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="uc"/>
      <Node type="csrank" in="uc" out="Ic"/>
      <Node type="add" in="Ic,Ic" out="Ic2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="1" out="rfb"/>
      <Node type="div" in="rfb,rg" out="rb"/>
      <Node type="rolling_decay" in="rb" window="4|6|9" out="db"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
      <Node type="csrank" in="ub" out="Ib"/>
      <Node type="add" in="Ib,Ib" out="Ib2"/>
      <Node type="add" in="Ib2,Ib" out="Ib3"/>
      <Node type="add" in="Ic2,Ib3" out="s1"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="custody" class="all" out="Hc"/>
      <Node type="rolling_zscore" in="Hc" window="720" out="ZHc"/>
      <Node type="universe" in="ZHc" universeId="MinCap20MVol2M_NF10" out="UHc"/>
      <Node type="csrank" in="UHc" out="RHc"/>
      <Node type="add" in="RHc,RHc" out="RHc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Ha"/>
      <Node type="rolling_zscore" in="Ha" window="720" out="ZHa"/>
      <Node type="universe" in="ZHa" universeId="MinCap20MVol2M_NF10" out="UHa"/>
      <Node type="csrank" in="UHa" out="RHa"/>
      <Node type="add" in="s1,RHa" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1588 · bitmeta · af-eth-flow-holding-c7 select4 · set 2
- Title: robust_probe of idea 261 set 5
- Sentence: Ethereum tokens flowing into custodians and onto Binance within hours, while custodian stock of the token sits high against its month, are being staged for block sales; short them and long the tokens custodians are drawing down.
- Params: `{"rg.window": "16", "db.window": "9"}`
- Pool corr: 0.35191965033469563  ·  mine: 0.9043469982142925

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.25 | 0.17 | 65.44 | 653.01 | 7.99 | 2.77 | 28.0 | 31.0 |
| semiOS | 9.17 | 0.48 | 73.74 | 527.6 | 1.67 | 3.83 | 59.0 | 65.0 |
| Total | 4.01 | 0.21 | 68.22 | 611.18 | 7.99 | 3.13 | 38.0 | 42.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.1 | 0.11 | 76.22 | 755.75 | 7.99 | 2.76 |
| 2022 | 4.39 | 0.23 | 61.23 | 646.51 | 3.36 | 2.59 |
| 2023 | 5.35 | 0.28 | 49.26 | 646.64 | 5.37 | 2.09 |
| 2024 | 4.59 | 0.24 | 75.22 | 562.96 | 6.09 | 3.66 |
| 2025 | 9.74 | 0.51 | 75.26 | 519.25 | 1.67 | 3.97 |
| 2026 | 8.02 | 0.42 | 72.16 | 535.99 | 1.39 | 3.69 |
| IS | 3.25 | 0.17 | 65.44 | 653.01 | 7.99 | 2.77 |
| semiOS | 9.17 | 0.48 | 73.74 | 527.6 | 1.67 | 3.83 |
| Total | 4.01 | 0.21 | 68.22 | 611.18 | 7.99 | 3.13 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="16|24|36" out="rg"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="custody" class="all" out="Fc"/>
      <Node type="rolling_sum" in="Fc" window="24" out="rfc"/>
      <Node type="div" in="rfc,rg" out="rc"/>
      <Node type="rolling_decay" in="rc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="uc"/>
      <Node type="csrank" in="uc" out="Ic"/>
      <Node type="add" in="Ic,Ic" out="Ic2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="1" out="rfb"/>
      <Node type="div" in="rfb,rg" out="rb"/>
      <Node type="rolling_decay" in="rb" window="4|6|9" out="db"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
      <Node type="csrank" in="ub" out="Ib"/>
      <Node type="add" in="Ib,Ib" out="Ib2"/>
      <Node type="add" in="Ib2,Ib" out="Ib3"/>
      <Node type="add" in="Ic2,Ib3" out="s1"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="custody" class="all" out="Hc"/>
      <Node type="rolling_zscore" in="Hc" window="720" out="ZHc"/>
      <Node type="universe" in="ZHc" universeId="MinCap20MVol2M_NF10" out="UHc"/>
      <Node type="csrank" in="UHc" out="RHc"/>
      <Node type="add" in="RHc,RHc" out="RHc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Ha"/>
      <Node type="rolling_zscore" in="Ha" window="720" out="ZHa"/>
      <Node type="universe" in="ZHa" universeId="MinCap20MVol2M_NF10" out="UHa"/>
      <Node type="csrank" in="UHa" out="RHa"/>
      <Node type="add" in="s1,RHa" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1589 · bitmeta · af-eth-flow-holding-c7 select4 · set 3
- Title: robust_probe of idea 261 set 5
- Sentence: Ethereum tokens flowing into custodians and onto Binance within hours, while custodian stock of the token sits high against its month, are being staged for block sales; short them and long the tokens custodians are drawing down.
- Params: `{"rg.window": "24", "db.window": "4"}`
- Pool corr: 0.39594318001385387  ·  mine: 0.9623154846827598

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.44 | 0.18 | 65.24 | 943.78 | 9.88 | 1.89 | 30.0 | 31.0 |
| semiOS | 10.13 | 0.53 | 80.26 | 781.24 | 1.96 | 2.81 | 63.0 | 65.0 |
| Total | 4.2 | 0.22 | 70.28 | 889.56 | 9.88 | 2.2 | 41.0 | 42.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.48 | 0.13 | 85.8 | 1106.18 | 9.88 | 2.13 |
| 2022 | 4.59 | 0.24 | 60.32 | 911.04 | 3.64 | 1.81 |
| 2023 | 4.78 | 0.25 | 45.45 | 917.39 | 5.62 | 1.36 |
| 2024 | 4.39 | 0.23 | 69.63 | 840.2 | 7.18 | 2.27 |
| 2025 | 9.93 | 0.52 | 76.16 | 760.76 | 1.96 | 2.74 |
| 2026 | 10.51 | 0.55 | 84.32 | 801.78 | 1.04 | 2.88 |
| IS | 3.44 | 0.18 | 65.24 | 943.78 | 9.88 | 1.89 |
| semiOS | 10.13 | 0.53 | 80.26 | 781.24 | 1.96 | 2.81 |
| Total | 4.2 | 0.22 | 70.28 | 889.56 | 9.88 | 2.2 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="16|24|36" out="rg"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="custody" class="all" out="Fc"/>
      <Node type="rolling_sum" in="Fc" window="24" out="rfc"/>
      <Node type="div" in="rfc,rg" out="rc"/>
      <Node type="rolling_decay" in="rc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="uc"/>
      <Node type="csrank" in="uc" out="Ic"/>
      <Node type="add" in="Ic,Ic" out="Ic2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="1" out="rfb"/>
      <Node type="div" in="rfb,rg" out="rb"/>
      <Node type="rolling_decay" in="rb" window="4|6|9" out="db"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
      <Node type="csrank" in="ub" out="Ib"/>
      <Node type="add" in="Ib,Ib" out="Ib2"/>
      <Node type="add" in="Ib2,Ib" out="Ib3"/>
      <Node type="add" in="Ic2,Ib3" out="s1"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="custody" class="all" out="Hc"/>
      <Node type="rolling_zscore" in="Hc" window="720" out="ZHc"/>
      <Node type="universe" in="ZHc" universeId="MinCap20MVol2M_NF10" out="UHc"/>
      <Node type="csrank" in="UHc" out="RHc"/>
      <Node type="add" in="RHc,RHc" out="RHc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Ha"/>
      <Node type="rolling_zscore" in="Ha" window="720" out="ZHa"/>
      <Node type="universe" in="ZHa" universeId="MinCap20MVol2M_NF10" out="UHa"/>
      <Node type="csrank" in="UHa" out="RHa"/>
      <Node type="add" in="s1,RHa" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1590 · bitmeta · af-eth-flow-holding-c7 select4 · set 4
- Title: robust_probe of idea 261 set 5
- Sentence: Ethereum tokens flowing into custodians and onto Binance within hours, while custodian stock of the token sits high against its month, are being staged for block sales; short them and long the tokens custodians are drawing down.
- Params: `{"rg.window": "24", "db.window": "6"}`
- Pool corr: 0.37858308136246244  ·  mine: 0.9264652263196805

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.25 | 0.17 | 64.5 | 761.5 | 9.71 | 2.34 | 29.0 | 31.0 |
| semiOS | 9.74 | 0.51 | 78.08 | 618.64 | 1.93 | 3.46 | 61.0 | 66.0 |
| Total | 4.01 | 0.21 | 69.06 | 713.86 | 9.71 | 2.72 | 40.0 | 42.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.1 | 0.11 | 76.74 | 895.93 | 9.71 | 2.35 |
| 2022 | 4.2 | 0.22 | 58.62 | 733.84 | 5.51 | 2.19 |
| 2023 | 5.16 | 0.27 | 47.51 | 749.64 | 5.0 | 1.74 |
| 2024 | 4.39 | 0.23 | 75.4 | 666.39 | 6.57 | 3.1 |
| 2025 | 9.74 | 0.51 | 75.86 | 604.85 | 1.93 | 3.44 |
| 2026 | 9.74 | 0.51 | 80.25 | 632.49 | 1.06 | 3.48 |
| IS | 3.25 | 0.17 | 64.5 | 761.5 | 9.71 | 2.34 |
| semiOS | 9.74 | 0.51 | 78.08 | 618.64 | 1.93 | 3.46 |
| Total | 4.01 | 0.21 | 69.06 | 713.86 | 9.71 | 2.72 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="16|24|36" out="rg"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="custody" class="all" out="Fc"/>
      <Node type="rolling_sum" in="Fc" window="24" out="rfc"/>
      <Node type="div" in="rfc,rg" out="rc"/>
      <Node type="rolling_decay" in="rc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="uc"/>
      <Node type="csrank" in="uc" out="Ic"/>
      <Node type="add" in="Ic,Ic" out="Ic2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="1" out="rfb"/>
      <Node type="div" in="rfb,rg" out="rb"/>
      <Node type="rolling_decay" in="rb" window="4|6|9" out="db"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
      <Node type="csrank" in="ub" out="Ib"/>
      <Node type="add" in="Ib,Ib" out="Ib2"/>
      <Node type="add" in="Ib2,Ib" out="Ib3"/>
      <Node type="add" in="Ic2,Ib3" out="s1"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="custody" class="all" out="Hc"/>
      <Node type="rolling_zscore" in="Hc" window="720" out="ZHc"/>
      <Node type="universe" in="ZHc" universeId="MinCap20MVol2M_NF10" out="UHc"/>
      <Node type="csrank" in="UHc" out="RHc"/>
      <Node type="add" in="RHc,RHc" out="RHc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Ha"/>
      <Node type="rolling_zscore" in="Ha" window="720" out="ZHa"/>
      <Node type="universe" in="ZHa" universeId="MinCap20MVol2M_NF10" out="UHa"/>
      <Node type="csrank" in="UHa" out="RHa"/>
      <Node type="add" in="s1,RHa" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1591 · bitmeta · af-eth-flow-holding-c7 select4 · set 5
- Title: robust_probe of idea 261 set 5
- Sentence: Ethereum tokens flowing into custodians and onto Binance within hours, while custodian stock of the token sits high against its month, are being staged for block sales; short them and long the tokens custodians are drawing down.
- Params: `{"rg.window": "24", "db.window": "9"}`
- Pool corr: 0.3474537884936492  ·  mine: 0.8833241174107441
- IR estimated from pnl curve: 0.3131

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.06 | 0.16 | 58.93 | 621.24 | 9.31 | 2.67 | 28.0 | 31.0 |
| semiOS | 8.98 | 0.47 | 71.12 | 496.1 | 1.78 | 3.93 | 60.0 | 66.0 |
| Total | 3.63 | 0.19 | 63.01 | 579.5 | 9.31 | 3.09 | 39.0 | 43.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.34 | 0.07 | 51.54 | 727.31 | 9.31 | 1.94 |
| 2022 | 4.39 | 0.23 | 59.3 | 606.7 | 5.02 | 2.68 |
| 2023 | 5.35 | 0.28 | 49.48 | 615.43 | 4.51 | 2.2 |
| 2024 | 4.59 | 0.24 | 75.58 | 535.32 | 6.47 | 3.87 |
| 2025 | 9.55 | 0.5 | 72.14 | 487.17 | 1.78 | 4.06 |
| 2026 | 8.02 | 0.42 | 70.03 | 505.07 | 1.12 | 3.8 |
| IS | 3.06 | 0.16 | 58.93 | 621.24 | 9.31 | 2.67 |
| semiOS | 8.98 | 0.47 | 71.12 | 496.1 | 1.78 | 3.93 |
| Total | 3.63 | 0.19 | 63.01 | 579.5 | 9.31 | 3.09 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="16|24|36" out="rg"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="custody" class="all" out="Fc"/>
      <Node type="rolling_sum" in="Fc" window="24" out="rfc"/>
      <Node type="div" in="rfc,rg" out="rc"/>
      <Node type="rolling_decay" in="rc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="uc"/>
      <Node type="csrank" in="uc" out="Ic"/>
      <Node type="add" in="Ic,Ic" out="Ic2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="1" out="rfb"/>
      <Node type="div" in="rfb,rg" out="rb"/>
      <Node type="rolling_decay" in="rb" window="4|6|9" out="db"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
      <Node type="csrank" in="ub" out="Ib"/>
      <Node type="add" in="Ib,Ib" out="Ib2"/>
      <Node type="add" in="Ib2,Ib" out="Ib3"/>
      <Node type="add" in="Ic2,Ib3" out="s1"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="custody" class="all" out="Hc"/>
      <Node type="rolling_zscore" in="Hc" window="720" out="ZHc"/>
      <Node type="universe" in="ZHc" universeId="MinCap20MVol2M_NF10" out="UHc"/>
      <Node type="csrank" in="UHc" out="RHc"/>
      <Node type="add" in="RHc,RHc" out="RHc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Ha"/>
      <Node type="rolling_zscore" in="Ha" window="720" out="ZHa"/>
      <Node type="universe" in="ZHa" universeId="MinCap20MVol2M_NF10" out="UHa"/>
      <Node type="csrank" in="UHa" out="RHa"/>
      <Node type="add" in="s1,RHa" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1592 · bitmeta · af-eth-flow-holding-c7 select4 · set 6
- Title: robust_probe of idea 261 set 5
- Sentence: Ethereum tokens flowing into custodians and onto Binance within hours, while custodian stock of the token sits high against its month, are being staged for block sales; short them and long the tokens custodians are drawing down.
- Params: `{"rg.window": "36", "db.window": "4"}`
- Pool corr: 0.4157453473970677  ·  mine: 0.944724496513694

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.44 | 0.18 | 67.5 | 921.98 | 9.6 | 1.98 | 30.0 | 31.0 |
| semiOS | 9.74 | 0.51 | 77.91 | 760.71 | 2.19 | 2.8 | 64.0 | 65.0 |
| Total | 4.2 | 0.22 | 71.0 | 868.19 | 9.6 | 2.26 | 41.0 | 42.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.87 | 0.15 | 99.61 | 1079.58 | 9.6 | 2.53 |
| 2022 | 4.2 | 0.22 | 57.05 | 888.4 | 4.26 | 1.76 |
| 2023 | 4.78 | 0.25 | 44.33 | 898.2 | 5.67 | 1.35 |
| 2024 | 4.39 | 0.23 | 69.22 | 821.45 | 7.18 | 2.31 |
| 2025 | 9.55 | 0.5 | 73.79 | 743.04 | 2.19 | 2.72 |
| 2026 | 10.32 | 0.54 | 82.02 | 778.45 | 1.29 | 2.89 |
| IS | 3.44 | 0.18 | 67.5 | 921.98 | 9.6 | 1.98 |
| semiOS | 9.74 | 0.51 | 77.91 | 760.71 | 2.19 | 2.8 |
| Total | 4.2 | 0.22 | 71.0 | 868.19 | 9.6 | 2.26 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="16|24|36" out="rg"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="custody" class="all" out="Fc"/>
      <Node type="rolling_sum" in="Fc" window="24" out="rfc"/>
      <Node type="div" in="rfc,rg" out="rc"/>
      <Node type="rolling_decay" in="rc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="uc"/>
      <Node type="csrank" in="uc" out="Ic"/>
      <Node type="add" in="Ic,Ic" out="Ic2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="1" out="rfb"/>
      <Node type="div" in="rfb,rg" out="rb"/>
      <Node type="rolling_decay" in="rb" window="4|6|9" out="db"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
      <Node type="csrank" in="ub" out="Ib"/>
      <Node type="add" in="Ib,Ib" out="Ib2"/>
      <Node type="add" in="Ib2,Ib" out="Ib3"/>
      <Node type="add" in="Ic2,Ib3" out="s1"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="custody" class="all" out="Hc"/>
      <Node type="rolling_zscore" in="Hc" window="720" out="ZHc"/>
      <Node type="universe" in="ZHc" universeId="MinCap20MVol2M_NF10" out="UHc"/>
      <Node type="csrank" in="UHc" out="RHc"/>
      <Node type="add" in="RHc,RHc" out="RHc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Ha"/>
      <Node type="rolling_zscore" in="Ha" window="720" out="ZHa"/>
      <Node type="universe" in="ZHa" universeId="MinCap20MVol2M_NF10" out="UHa"/>
      <Node type="csrank" in="UHa" out="RHa"/>
      <Node type="add" in="s1,RHa" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1593 · bitmeta · af-eth-flow-holding-c7 select4 · set 7
- Title: robust_probe of idea 261 set 5
- Sentence: Ethereum tokens flowing into custodians and onto Binance within hours, while custodian stock of the token sits high against its month, are being staged for block sales; short them and long the tokens custodians are drawing down.
- Params: `{"rg.window": "36", "db.window": "6"}`
- Pool corr: 0.4020644334653986  ·  mine: 0.9082962792067789

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.25 | 0.17 | 63.07 | 739.74 | 10.78 | 2.34 | 29.0 | 31.0 |
| semiOS | 9.36 | 0.49 | 74.94 | 598.53 | 2.26 | 3.42 | 62.0 | 66.0 |
| Total | 3.82 | 0.2 | 67.07 | 692.64 | 10.78 | 2.7 | 40.0 | 43.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.29 | 0.12 | 81.63 | 868.29 | 10.78 | 2.58 |
| 2022 | 3.82 | 0.2 | 54.55 | 710.83 | 6.86 | 2.1 |
| 2023 | 4.97 | 0.26 | 45.89 | 729.52 | 4.89 | 1.72 |
| 2024 | 4.2 | 0.22 | 70.48 | 650.09 | 6.57 | 2.97 |
| 2025 | 9.36 | 0.49 | 72.67 | 586.78 | 2.26 | 3.39 |
| 2026 | 9.36 | 0.49 | 77.18 | 610.34 | 1.36 | 3.46 |
| IS | 3.25 | 0.17 | 63.07 | 739.74 | 10.78 | 2.34 |
| semiOS | 9.36 | 0.49 | 74.94 | 598.53 | 2.26 | 3.42 |
| Total | 3.82 | 0.2 | 67.07 | 692.64 | 10.78 | 2.7 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="16|24|36" out="rg"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="custody" class="all" out="Fc"/>
      <Node type="rolling_sum" in="Fc" window="24" out="rfc"/>
      <Node type="div" in="rfc,rg" out="rc"/>
      <Node type="rolling_decay" in="rc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="uc"/>
      <Node type="csrank" in="uc" out="Ic"/>
      <Node type="add" in="Ic,Ic" out="Ic2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="1" out="rfb"/>
      <Node type="div" in="rfb,rg" out="rb"/>
      <Node type="rolling_decay" in="rb" window="4|6|9" out="db"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
      <Node type="csrank" in="ub" out="Ib"/>
      <Node type="add" in="Ib,Ib" out="Ib2"/>
      <Node type="add" in="Ib2,Ib" out="Ib3"/>
      <Node type="add" in="Ic2,Ib3" out="s1"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="custody" class="all" out="Hc"/>
      <Node type="rolling_zscore" in="Hc" window="720" out="ZHc"/>
      <Node type="universe" in="ZHc" universeId="MinCap20MVol2M_NF10" out="UHc"/>
      <Node type="csrank" in="UHc" out="RHc"/>
      <Node type="add" in="RHc,RHc" out="RHc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Ha"/>
      <Node type="rolling_zscore" in="Ha" window="720" out="ZHa"/>
      <Node type="universe" in="ZHa" universeId="MinCap20MVol2M_NF10" out="UHa"/>
      <Node type="csrank" in="UHa" out="RHa"/>
      <Node type="add" in="s1,RHa" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1594 · bitmeta · af-eth-flow-holding-c7 select4 · set 8
- Title: robust_probe of idea 261 set 5
- Sentence: Ethereum tokens flowing into custodians and onto Binance within hours, while custodian stock of the token sits high against its month, are being staged for block sales; short them and long the tokens custodians are drawing down.
- Params: `{"rg.window": "36", "db.window": "9"}`
- Pool corr: 0.3590130850062832  ·  mine: 0.8685893360289483
- IR estimated from pnl curve: 0.3156

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.06 | 0.16 | 60.94 | 600.21 | 9.15 | 2.82 | 29.0 | 32.0 |
| semiOS | 8.6 | 0.45 | 67.24 | 475.94 | 1.86 | 3.88 | 61.0 | 67.0 |
| Total | 3.63 | 0.19 | 63.06 | 558.76 | 9.15 | 3.17 | 39.0 | 43.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 1.72 | 0.09 | 66.99 | 703.57 | 9.15 | 2.61 |
| 2022 | 4.01 | 0.21 | 57.44 | 581.82 | 6.02 | 2.7 |
| 2023 | 5.16 | 0.27 | 46.82 | 594.22 | 4.76 | 2.16 |
| 2024 | 4.39 | 0.23 | 72.66 | 521.02 | 6.91 | 3.82 |
| 2025 | 8.98 | 0.47 | 68.54 | 468.9 | 1.86 | 4.0 |
| 2026 | 7.64 | 0.4 | 65.9 | 483.02 | 1.41 | 3.74 |
| IS | 3.06 | 0.16 | 60.94 | 600.21 | 9.15 | 2.82 |
| semiOS | 8.6 | 0.45 | 67.24 | 475.94 | 1.86 | 3.88 |
| Total | 3.63 | 0.19 | 63.06 | 558.76 | 9.15 | 3.17 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="16|24|36" out="rg"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="custody" class="all" out="Fc"/>
      <Node type="rolling_sum" in="Fc" window="24" out="rfc"/>
      <Node type="div" in="rfc,rg" out="rc"/>
      <Node type="rolling_decay" in="rc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="uc"/>
      <Node type="csrank" in="uc" out="Ic"/>
      <Node type="add" in="Ic,Ic" out="Ic2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="1" out="rfb"/>
      <Node type="div" in="rfb,rg" out="rb"/>
      <Node type="rolling_decay" in="rb" window="4|6|9" out="db"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
      <Node type="csrank" in="ub" out="Ib"/>
      <Node type="add" in="Ib,Ib" out="Ib2"/>
      <Node type="add" in="Ib2,Ib" out="Ib3"/>
      <Node type="add" in="Ic2,Ib3" out="s1"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="custody" class="all" out="Hc"/>
      <Node type="rolling_zscore" in="Hc" window="720" out="ZHc"/>
      <Node type="universe" in="ZHc" universeId="MinCap20MVol2M_NF10" out="UHc"/>
      <Node type="csrank" in="UHc" out="RHc"/>
      <Node type="add" in="RHc,RHc" out="RHc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Ha"/>
      <Node type="rolling_zscore" in="Ha" window="720" out="ZHa"/>
      <Node type="universe" in="ZHa" universeId="MinCap20MVol2M_NF10" out="UHa"/>
      <Node type="csrank" in="UHa" out="RHa"/>
      <Node type="add" in="s1,RHa" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1595 · bitmeta · af-bsc-flow-holding-c7 select4 · set 0
- Title: set 1559 (pnl corr 0.70-0.71 with 137) with holding z 480|1620, holding-mix decay 168|336 and the 6h breadth leg x2|x1, to loosen the tie to 137
- Sentence: Bsc coins whose deposits spread over many hot wallets and venues while a burst of fresh coins lands on Binance within hours are being prepared for sale; short them and long the coins that leave exchanges quietly.
- Params: `{"sf.in": "s2,Phk", "ZH.window": "480", "M.window": "168"}`
- Pool corr: 0.2826865645549097  ·  mine: 1.0

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 35.3 | 419.97 | 12.8 | 2.37 | 17.0 | 18.0 |
| semiOS | 4.59 | 0.24 | 67.53 | 400.98 | 6.68 | 4.62 | 31.0 | 32.0 |
| Total | 2.67 | 0.14 | 46.03 | 413.62 | 12.8 | 3.12 | 21.0 | 23.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.63 | 0.19 | 89.65 | 393.73 | 10.54 | 6.24 |
| 2022 | 1.53 | 0.08 | 21.17 | 438.16 | 12.8 | 1.32 |
| 2023 | 2.67 | 0.14 | 27.89 | 435.53 | 8.95 | 1.75 |
| 2024 | 0.19 | 0.01 | 2.41 | 412.3 | 11.31 | 0.16 |
| 2025 | 4.78 | 0.25 | 68.78 | 425.32 | 6.25 | 4.43 |
| 2026 | 4.2 | 0.22 | 66.26 | 376.66 | 6.68 | 4.82 |
| IS | 1.91 | 0.1 | 35.3 | 419.97 | 12.8 | 2.37 |
| semiOS | 4.59 | 0.24 | 67.53 | 400.98 | 6.68 | 4.62 |
| Total | 2.67 | 0.14 | 46.03 | 413.62 | 12.8 | 3.12 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" exchange="all" class="hot" out="Hi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" exchange="all" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="24" out="Hsd"/>
      <Node type="rolling_sum" in="Ht" window="24" out="Hst"/>
      <Node type="div" in="Hsd,Hst" out="Hr"/>
      <Node type="rolling_decay" in="Hr" window="72" out="Hy"/>
      <Node type="universe" in="Hy" universeId="MinCap20MVol2M_NF10" out="Hu"/>
      <Node type="csrank" in="Hu" out="Hk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" exchange="all" class="all" out="Xx"/>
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
      <Node type="add" in="s2,Phk|s1,Phk" out="sf"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="2" out="rfb"/>
      <Node type="div" in="rfb,rg" out="rb"/>
      <Node type="rolling_decay" in="rb" window="8" out="db"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
      <Node type="csrank" in="ub" out="Ib"/>
      <Node type="add" in="Ib,Ib" out="I2"/>
      <Node type="add" in="I2,Ib" out="I3"/>
      <Node type="add" in="sf,I2" out="s"/>
      <Node type="flip" in="s" out="FS"/>
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="all" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
      <Node type="rolling_zscore" in="H" window="480|1620" out="ZH"/>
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
      <Node type="rolling_decay" in="M0" window="168|336" out="M"/>
      <Node type="add" in="FS,M" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1605 · bitmeta · af-eth-flow-holding-c7 select5 · set 2
- Title: sweep of idea 261 set 3
- Sentence: Ethereum tokens flowing into custodians and onto Binance within hours, while custodian stock of the token sits high against its month, are being staged for block sales; short them and long the tokens custodians are drawing down.
- Params: `{"rg.window": "16", "db.window": "9"}`
- Pool corr: 0.27799695686867704  ·  mine: 0.9396594837103137
- IR estimated from pnl curve: 0.2600

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.06 | 0.16 | 63.13 | 695.76 | 8.49 | 2.48 | 22.0 | 24.0 |
| semiOS | 7.64 | 0.4 | 66.28 | 576.6 | 2.2 | 3.16 | 50.0 | 56.0 |
| Total | 3.63 | 0.19 | 64.18 | 656.03 | 8.49 | 2.7 | 31.0 | 35.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.67 | 0.14 | 88.37 | 795.56 | 8.49 | 3.04 |
| 2022 | 3.06 | 0.16 | 50.4 | 688.59 | 7.11 | 2.01 |
| 2023 | 4.2 | 0.22 | 47.73 | 683.76 | 5.31 | 1.91 |
| 2024 | 3.63 | 0.19 | 66.12 | 615.0 | 8.22 | 2.95 |
| 2025 | 8.41 | 0.44 | 73.33 | 563.45 | 1.83 | 3.57 |
| 2026 | 5.92 | 0.31 | 59.16 | 589.8 | 2.2 | 2.75 |
| IS | 3.06 | 0.16 | 63.13 | 695.76 | 8.49 | 2.48 |
| semiOS | 7.64 | 0.4 | 66.28 | 576.6 | 2.2 | 3.16 |
| Total | 3.63 | 0.19 | 64.18 | 656.03 | 8.49 | 2.7 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="16|24|36" out="rg"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="custody" class="all" out="Fc"/>
      <Node type="rolling_sum" in="Fc" window="24" out="rfc"/>
      <Node type="div" in="rfc,rg" out="rc"/>
      <Node type="rolling_decay" in="rc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="uc"/>
      <Node type="csrank" in="uc" out="Ic"/>
      <Node type="add" in="Ic,Ic" out="Ic2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="1" out="rfb"/>
      <Node type="div" in="rfb,rg" out="rb"/>
      <Node type="rolling_decay" in="rb" window="4|6|9" out="db"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
      <Node type="csrank" in="ub" out="Ib"/>
      <Node type="add" in="Ib,Ib" out="Ib2"/>
      <Node type="add" in="Ib2,Ib" out="Ib3"/>
      <Node type="add" in="Ic2,Ib3" out="s1"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="custody" class="all" out="Hc"/>
      <Node type="rolling_zscore" in="Hc" window="720" out="ZHc"/>
      <Node type="universe" in="ZHc" universeId="MinCap20MVol2M_NF10" out="UHc"/>
      <Node type="csrank" in="UHc" out="RHc"/>
      <Node type="add" in="RHc,RHc" out="RHc2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Ha"/>
      <Node type="rolling_zscore" in="Ha" window="720" out="ZHa"/>
      <Node type="universe" in="ZHa" universeId="MinCap20MVol2M_NF10" out="UHa"/>
      <Node type="csrank" in="UHa" out="RHa"/>
      <Node type="add" in="s1,RHc" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1620 · bitmeta · af-eth-flow-holding-c7 select6 · set 0
- Title: eth custody deposits x2 + inventory z720 (from 1577) with a different fast leg in place of Binance deposits, Binance top share falling 3h | Binance share-of-inventory rising 2h | korea net deposits long, custody 24|48h
- Sentence: Ethereum tokens flowing into custodians while the largest Binance wallet hands coins to trading wallets or Binance gathers more of the exchange stock are being staged for sale; short them, long the tokens custodians release.
- Params: `{"rfc.window": "24", "s1.in": "Ic2,X1"}`
- Pool corr: 0.4760907039972293  ·  mine: 0.6165105206952715

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.44 | 0.18 | 76.61 | 638.32 | 19.85 | 3.24 | 30.0 | 29.0 |
| semiOS | 10.13 | 0.53 | 79.64 | 584.77 | 2.11 | 3.75 | 63.0 | 59.0 |
| Total | 4.01 | 0.21 | 77.59 | 620.45 | 19.85 | 3.41 | 41.0 | 39.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.06 | 0.16 | 123.48 | 693.62 | 17.99 | 4.88 |
| 2022 | 4.2 | 0.22 | 61.3 | 654.83 | 7.58 | 2.56 |
| 2023 | 5.92 | 0.31 | 66.16 | 619.03 | 4.96 | 2.93 |
| 2024 | 3.06 | 0.16 | 55.33 | 585.63 | 19.85 | 2.59 |
| 2025 | 11.65 | 0.61 | 96.65 | 573.38 | 1.39 | 4.62 |
| 2026 | 6.69 | 0.35 | 62.62 | 596.2 | 2.11 | 2.88 |
| IS | 3.44 | 0.18 | 76.61 | 638.32 | 19.85 | 3.24 |
| semiOS | 10.13 | 0.53 | 79.64 | 584.77 | 2.11 | 3.75 |
| Total | 4.01 | 0.21 | 77.59 | 620.45 | 19.85 | 3.41 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="custody" class="all" out="Fc"/>
      <Node type="rolling_sum" in="Fc" window="24|48" out="rfc"/>
      <Node type="div" in="rfc,rg" out="rc"/>
      <Node type="rolling_decay" in="rc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="uc"/>
      <Node type="csrank" in="uc" out="Ic"/>
      <Node type="add" in="Ic,Ic" out="Ic2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="3" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="X1"/>
      <Node type="load_template_data" name="eth.cex.share" exchange="binance" class="all" out="Sb"/>
      <Node type="rolling_delta" in="Sb" window="2" out="dSb"/>
      <Node type="rolling_decay" in="dSb" window="12" out="dSd"/>
      <Node type="universe" in="dSd" universeId="MinCap20MVol2M_NF10" out="dSu"/>
      <Node type="csrank" in="dSu" out="RS"/>
      <Node type="add" in="RS,RS" out="X2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" class="all" out="Kn"/>
      <Node type="rolling_sum" in="Kn" window="2" out="rkn"/>
      <Node type="div" in="rkn,rg" out="kr"/>
      <Node type="rolling_decay" in="kr" window="48" out="kd"/>
      <Node type="universe" in="kd" universeId="MinCap20MVol2M_NF10" out="ku"/>
      <Node type="csrank" in="ku" out="Kk"/>
      <Node type="flip" in="Kk" out="Kf"/>
      <Node type="add" in="Kf,Kf" out="X3"/>
      <Node type="add" in="Ic2,X1|Ic2,X2|Ic2,X3" out="s1"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Ha"/>
      <Node type="rolling_zscore" in="Ha" window="720" out="ZHa"/>
      <Node type="universe" in="ZHa" universeId="MinCap20MVol2M_NF10" out="UHa"/>
      <Node type="csrank" in="UHa" out="RHa"/>
      <Node type="add" in="s1,RHa" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1621 · bitmeta · af-eth-flow-holding-c7 select6 · set 1
- Title: eth custody deposits x2 + inventory z720 (from 1577) with a different fast leg in place of Binance deposits, Binance top share falling 3h | Binance share-of-inventory rising 2h | korea net deposits long, custody 24|48h
- Sentence: Ethereum tokens flowing into custodians while the largest Binance wallet hands coins to trading wallets or Binance gathers more of the exchange stock are being staged for sale; short them, long the tokens custodians release.
- Params: `{"rfc.window": "24", "s1.in": "Ic2,X2"}`
- Pool corr: 0.4634987454852661  ·  mine: 0.6061694135741282

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.25 | 0.17 | 69.28 | 631.92 | 12.2 | 2.97 | 30.0 | 30.0 |
| semiOS | 8.98 | 0.47 | 67.16 | 609.14 | 2.18 | 3.07 | 64.0 | 63.0 |
| Total | 4.01 | 0.21 | 68.6 | 624.32 | 12.2 | 3.01 | 41.0 | 41.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.67 | 0.14 | 101.35 | 706.64 | 12.2 | 3.93 |
| 2022 | 4.2 | 0.22 | 56.54 | 634.71 | 5.01 | 2.44 |
| 2023 | 5.54 | 0.29 | 57.64 | 606.48 | 6.86 | 2.6 |
| 2024 | 3.44 | 0.18 | 61.72 | 579.76 | 10.41 | 2.92 |
| 2025 | 10.51 | 0.55 | 86.09 | 579.43 | 1.67 | 4.07 |
| 2026 | 5.54 | 0.29 | 48.25 | 638.89 | 2.18 | 2.07 |
| IS | 3.25 | 0.17 | 69.28 | 631.92 | 12.2 | 2.97 |
| semiOS | 8.98 | 0.47 | 67.16 | 609.14 | 2.18 | 3.07 |
| Total | 4.01 | 0.21 | 68.6 | 624.32 | 12.2 | 3.01 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="custody" class="all" out="Fc"/>
      <Node type="rolling_sum" in="Fc" window="24|48" out="rfc"/>
      <Node type="div" in="rfc,rg" out="rc"/>
      <Node type="rolling_decay" in="rc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="uc"/>
      <Node type="csrank" in="uc" out="Ic"/>
      <Node type="add" in="Ic,Ic" out="Ic2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="3" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="X1"/>
      <Node type="load_template_data" name="eth.cex.share" exchange="binance" class="all" out="Sb"/>
      <Node type="rolling_delta" in="Sb" window="2" out="dSb"/>
      <Node type="rolling_decay" in="dSb" window="12" out="dSd"/>
      <Node type="universe" in="dSd" universeId="MinCap20MVol2M_NF10" out="dSu"/>
      <Node type="csrank" in="dSu" out="RS"/>
      <Node type="add" in="RS,RS" out="X2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" class="all" out="Kn"/>
      <Node type="rolling_sum" in="Kn" window="2" out="rkn"/>
      <Node type="div" in="rkn,rg" out="kr"/>
      <Node type="rolling_decay" in="kr" window="48" out="kd"/>
      <Node type="universe" in="kd" universeId="MinCap20MVol2M_NF10" out="ku"/>
      <Node type="csrank" in="ku" out="Kk"/>
      <Node type="flip" in="Kk" out="Kf"/>
      <Node type="add" in="Kf,Kf" out="X3"/>
      <Node type="add" in="Ic2,X1|Ic2,X2|Ic2,X3" out="s1"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Ha"/>
      <Node type="rolling_zscore" in="Ha" window="720" out="ZHa"/>
      <Node type="universe" in="ZHa" universeId="MinCap20MVol2M_NF10" out="UHa"/>
      <Node type="csrank" in="UHa" out="RHa"/>
      <Node type="add" in="s1,RHa" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1623 · bitmeta · af-eth-flow-holding-c7 select6 · set 3
- Title: eth custody deposits x2 + inventory z720 (from 1577) with a different fast leg in place of Binance deposits, Binance top share falling 3h | Binance share-of-inventory rising 2h | korea net deposits long, custody 24|48h
- Sentence: Ethereum tokens flowing into custodians while the largest Binance wallet hands coins to trading wallets or Binance gathers more of the exchange stock are being staged for sale; short them, long the tokens custodians release.
- Params: `{"rfc.window": "48", "s1.in": "Ic2,X1"}`
- Pool corr: 0.450431754948676  ·  mine: 0.603606232584234

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.25 | 0.17 | 74.38 | 620.42 | 21.32 | 3.23 | 30.0 | 29.0 |
| semiOS | 9.55 | 0.5 | 76.71 | 565.08 | 2.46 | 3.74 | 64.0 | 59.0 |
| Total | 4.01 | 0.21 | 75.16 | 601.96 | 21.32 | 3.4 | 41.0 | 39.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.06 | 0.16 | 122.15 | 680.25 | 14.82 | 4.92 |
| 2022 | 4.01 | 0.21 | 58.63 | 637.41 | 7.5 | 2.52 |
| 2023 | 5.73 | 0.3 | 65.56 | 600.32 | 4.64 | 2.99 |
| 2024 | 2.67 | 0.14 | 51.19 | 563.54 | 21.32 | 2.49 |
| 2025 | 11.27 | 0.59 | 93.25 | 551.13 | 1.85 | 4.64 |
| 2026 | 6.3 | 0.33 | 60.16 | 579.08 | 2.46 | 2.85 |
| IS | 3.25 | 0.17 | 74.38 | 620.42 | 21.32 | 3.23 |
| semiOS | 9.55 | 0.5 | 76.71 | 565.08 | 2.46 | 3.74 |
| Total | 4.01 | 0.21 | 75.16 | 601.96 | 21.32 | 3.4 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="custody" class="all" out="Fc"/>
      <Node type="rolling_sum" in="Fc" window="24|48" out="rfc"/>
      <Node type="div" in="rfc,rg" out="rc"/>
      <Node type="rolling_decay" in="rc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="uc"/>
      <Node type="csrank" in="uc" out="Ic"/>
      <Node type="add" in="Ic,Ic" out="Ic2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="3" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="X1"/>
      <Node type="load_template_data" name="eth.cex.share" exchange="binance" class="all" out="Sb"/>
      <Node type="rolling_delta" in="Sb" window="2" out="dSb"/>
      <Node type="rolling_decay" in="dSb" window="12" out="dSd"/>
      <Node type="universe" in="dSd" universeId="MinCap20MVol2M_NF10" out="dSu"/>
      <Node type="csrank" in="dSu" out="RS"/>
      <Node type="add" in="RS,RS" out="X2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" class="all" out="Kn"/>
      <Node type="rolling_sum" in="Kn" window="2" out="rkn"/>
      <Node type="div" in="rkn,rg" out="kr"/>
      <Node type="rolling_decay" in="kr" window="48" out="kd"/>
      <Node type="universe" in="kd" universeId="MinCap20MVol2M_NF10" out="ku"/>
      <Node type="csrank" in="ku" out="Kk"/>
      <Node type="flip" in="Kk" out="Kf"/>
      <Node type="add" in="Kf,Kf" out="X3"/>
      <Node type="add" in="Ic2,X1|Ic2,X2|Ic2,X3" out="s1"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Ha"/>
      <Node type="rolling_zscore" in="Ha" window="720" out="ZHa"/>
      <Node type="universe" in="ZHa" universeId="MinCap20MVol2M_NF10" out="UHa"/>
      <Node type="csrank" in="UHa" out="RHa"/>
      <Node type="add" in="s1,RHa" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1624 · bitmeta · af-eth-flow-holding-c7 select6 · set 4
- Title: eth custody deposits x2 + inventory z720 (from 1577) with a different fast leg in place of Binance deposits, Binance top share falling 3h | Binance share-of-inventory rising 2h | korea net deposits long, custody 24|48h
- Sentence: Ethereum tokens flowing into custodians while the largest Binance wallet hands coins to trading wallets or Binance gathers more of the exchange stock are being staged for sale; short them, long the tokens custodians release.
- Params: `{"rfc.window": "48", "s1.in": "Ic2,X2"}`
- Pool corr: 0.43103902850091347  ·  mine: 0.5934309850229862
- IR estimated from pnl curve: 0.2849

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.06 | 0.16 | 60.25 | 613.38 | 13.79 | 2.68 | 30.0 | 30.0 |
| semiOS | 8.6 | 0.45 | 65.48 | 590.43 | 2.54 | 3.09 | 65.0 | 62.0 |
| Total | 3.63 | 0.19 | 62.05 | 605.72 | 13.79 | 2.82 | 42.0 | 40.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.1 | 0.11 | 73.24 | 686.06 | 13.79 | 2.92 |
| 2022 | 4.01 | 0.21 | 54.41 | 619.08 | 5.05 | 2.41 |
| 2023 | 5.35 | 0.28 | 56.8 | 589.54 | 6.59 | 2.64 |
| 2024 | 3.25 | 0.17 | 56.86 | 558.75 | 10.41 | 2.79 |
| 2025 | 10.13 | 0.53 | 82.54 | 558.61 | 2.01 | 4.05 |
| 2026 | 5.16 | 0.27 | 48.44 | 622.29 | 2.54 | 2.13 |
| IS | 3.06 | 0.16 | 60.25 | 613.38 | 13.79 | 2.68 |
| semiOS | 8.6 | 0.45 | 65.48 | 590.43 | 2.54 | 3.09 |
| Total | 3.63 | 0.19 | 62.05 | 605.72 | 13.79 | 2.82 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="custody" class="all" out="Fc"/>
      <Node type="rolling_sum" in="Fc" window="24|48" out="rfc"/>
      <Node type="div" in="rfc,rg" out="rc"/>
      <Node type="rolling_decay" in="rc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="uc"/>
      <Node type="csrank" in="uc" out="Ic"/>
      <Node type="add" in="Ic,Ic" out="Ic2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="3" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="8" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="X1"/>
      <Node type="load_template_data" name="eth.cex.share" exchange="binance" class="all" out="Sb"/>
      <Node type="rolling_delta" in="Sb" window="2" out="dSb"/>
      <Node type="rolling_decay" in="dSb" window="12" out="dSd"/>
      <Node type="universe" in="dSd" universeId="MinCap20MVol2M_NF10" out="dSu"/>
      <Node type="csrank" in="dSu" out="RS"/>
      <Node type="add" in="RS,RS" out="X2"/>
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" class="all" out="Kn"/>
      <Node type="rolling_sum" in="Kn" window="2" out="rkn"/>
      <Node type="div" in="rkn,rg" out="kr"/>
      <Node type="rolling_decay" in="kr" window="48" out="kd"/>
      <Node type="universe" in="kd" universeId="MinCap20MVol2M_NF10" out="ku"/>
      <Node type="csrank" in="ku" out="Kk"/>
      <Node type="flip" in="Kk" out="Kf"/>
      <Node type="add" in="Kf,Kf" out="X3"/>
      <Node type="add" in="Ic2,X1|Ic2,X2|Ic2,X3" out="s1"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Ha"/>
      <Node type="rolling_zscore" in="Ha" window="720" out="ZHa"/>
      <Node type="universe" in="ZHa" universeId="MinCap20MVol2M_NF10" out="UHa"/>
      <Node type="csrank" in="UHa" out="RHa"/>
      <Node type="add" in="s1,RHa" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1627 · bitmeta · af-bsc-flow-holding-c7 select6 · set 1
- Title: set 1559 (bsc 137 flow legs + fast Binance deposits x2 + holding mix, 0.70-0.71 with 137) plus a bsc custody deposits leg (48h, decay 12) x1|x2 to pull it off 137, breadth leg x2|x1, Binance decay 8|12
- Sentence: Bsc coins whose deposits spread over many hot wallets and venues while a burst of fresh coins lands on Binance within hours are being prepared for sale; short them and long the coins that leave exchanges quietly.
- Params: `{"sf.in": "s2,Phk", "db.window": "8", "s.in": "s0,Ic2"}`
- Pool corr: 0.25350250048731926  ·  mine: 0.8866711627346014

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.53 | 0.08 | 32.11 | 387.67 | 16.4 | 2.28 | 17.0 | 17.0 |
| semiOS | 4.78 | 0.25 | 72.94 | 389.17 | 6.53 | 5.2 | 30.0 | 33.0 |
| Total | 2.48 | 0.13 | 45.63 | 388.16 | 16.4 | 3.25 | 21.0 | 23.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 3.63 | 0.19 | 96.11 | 382.08 | 9.53 | 6.89 |
| 2022 | 0.96 | 0.05 | 14.17 | 400.46 | 12.34 | 0.97 |
| 2023 | 1.91 | 0.1 | 19.36 | 386.86 | 8.07 | 1.37 |
| 2024 | -0.19 | -0.01 | -1.78 | 381.16 | 16.4 | -0.13 |
| 2025 | 4.59 | 0.24 | 60.62 | 410.8 | 6.53 | 4.04 |
| 2026 | 5.54 | 0.29 | 85.28 | 367.57 | 4.92 | 6.36 |
| IS | 1.53 | 0.08 | 32.11 | 387.67 | 16.4 | 2.28 |
| semiOS | 4.78 | 0.25 | 72.94 | 389.17 | 6.53 | 5.2 |
| Total | 2.48 | 0.13 | 45.63 | 388.16 | 16.4 | 3.25 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="in" exchange="all" class="hot" out="Hi"/>
      <Node type="load_template_data" name="bsc.cex.wallets" side="out" exchange="all" class="hot" out="Ho"/>
      <Node type="flip" in="Ho" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Ho" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="24" out="Hsd"/>
      <Node type="rolling_sum" in="Ht" window="24" out="Hst"/>
      <Node type="div" in="Hsd,Hst" out="Hr"/>
      <Node type="rolling_decay" in="Hr" window="72" out="Hy"/>
      <Node type="universe" in="Hy" universeId="MinCap20MVol2M_NF10" out="Hu"/>
      <Node type="csrank" in="Hu" out="Hk"/>
      <Node type="load_template_data" name="bsc.cex.crossvenue" unit="shares" exchange="all" class="all" out="Xx"/>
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
      <Node type="add" in="s2,Phk|s1,Phk" out="sf"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="2" out="rfb"/>
      <Node type="div" in="rfb,rg" out="rb"/>
      <Node type="rolling_decay" in="rb" window="8|12" out="db"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
      <Node type="csrank" in="ub" out="Ib"/>
      <Node type="add" in="Ib,Ib" out="I2"/>
      <Node type="add" in="I2,Ib" out="I3"/>
      <Node type="load_template_data" name="bsc.cex.flow" side="in" unit="shares" scope="exchange" exchange="custody" class="all" out="Fc"/>
      <Node type="rolling_sum" in="Fc" window="48" out="rfc"/>
      <Node type="div" in="rfc,rg" out="rc"/>
      <Node type="rolling_decay" in="rc" window="12" out="dcu"/>
      <Node type="universe" in="dcu" universeId="MinCap20MVol2M_NF10" out="ucu"/>
      <Node type="csrank" in="ucu" out="Ic"/>
      <Node type="add" in="Ic,Ic" out="Ic2"/>
      <Node type="add" in="sf,I2" out="s0"/>
      <Node type="add" in="s0,Ic|s0,Ic2" out="s"/>
      <Node type="flip" in="s" out="FS"/>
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
      <Node type="rolling_decay" in="M0" window="168" out="M"/>
      <Node type="add" in="FS,M" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1653 · bitmeta · af-eth-flow-holding-c7 select9 · set 1
- Title: robust_probe of idea 271 set 1
- Sentence: Ethereum tokens flowing into custodians while the largest offshore exchange wallets hand coins to trading wallets, or while many hot wallets receive them within hours, are being staged for sale; short them, long the tokens custodians release.
- Params: `{"rg.window": "16", "do.window": "8"}`
- Pool corr: 0.3675054018586167  ·  mine: 0.8032535613467643

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.44 | 0.18 | 71.35 | 768.98 | 12.21 | 2.53 | 30.0 | 30.0 |
| semiOS | 8.02 | 0.42 | 71.31 | 727.24 | 2.25 | 2.7 | 63.0 | 63.0 |
| Total | 3.82 | 0.2 | 71.35 | 755.03 | 12.21 | 2.59 | 41.0 | 41.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.48 | 0.13 | 97.67 | 817.79 | 12.21 | 3.27 |
| 2022 | 3.82 | 0.2 | 54.9 | 786.1 | 7.93 | 1.91 |
| 2023 | 5.73 | 0.3 | 62.23 | 756.19 | 3.67 | 2.25 |
| 2024 | 4.39 | 0.23 | 70.72 | 715.6 | 11.71 | 2.71 |
| 2025 | 9.55 | 0.5 | 79.68 | 710.32 | 1.85 | 3.07 |
| 2026 | 5.54 | 0.29 | 62.92 | 744.2 | 2.25 | 2.32 |
| IS | 3.44 | 0.18 | 71.35 | 768.98 | 12.21 | 2.53 |
| semiOS | 8.02 | 0.42 | 71.31 | 727.24 | 2.25 | 2.7 |
| Total | 3.82 | 0.2 | 71.35 | 755.03 | 12.21 | 2.59 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="16|24|36" out="rg"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="custody" class="all" out="Fc"/>
      <Node type="rolling_sum" in="Fc" window="24" out="rfc"/>
      <Node type="div" in="rfc,rg" out="rc"/>
      <Node type="rolling_decay" in="rc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="uc"/>
      <Node type="csrank" in="uc" out="Ic"/>
      <Node type="add" in="Ic,Ic" out="Ic2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="2" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="5|8|12" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="X1"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" exchange="all" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" exchange="all" class="hot" out="Hw"/>
      <Node type="flip" in="Hw" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Hw" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="24" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="add" in="Phk,Phk" out="X2"/>
      <Node type="add" in="Ic2,X1" out="s1"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Ha"/>
      <Node type="rolling_zscore" in="Ha" window="720" out="ZHa"/>
      <Node type="universe" in="ZHa" universeId="MinCap20MVol2M_NF10" out="UHa"/>
      <Node type="csrank" in="UHa" out="RHa"/>
      <Node type="add" in="s1,RHa" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1656 · bitmeta · af-eth-flow-holding-c7 select9 · set 4
- Title: robust_probe of idea 271 set 1
- Sentence: Ethereum tokens flowing into custodians while the largest offshore exchange wallets hand coins to trading wallets, or while many hot wallets receive them within hours, are being staged for sale; short them, long the tokens custodians release.
- Params: `{"rg.window": "24", "do.window": "8"}`
- Pool corr: 0.35751256102390494  ·  mine: 0.8032545629404897

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.25 | 0.17 | 70.64 | 764.73 | 12.54 | 2.52 | 30.0 | 30.0 |
| semiOS | 8.02 | 0.42 | 70.34 | 721.21 | 2.45 | 2.68 | 64.0 | 63.0 |
| Total | 3.82 | 0.2 | 70.56 | 750.19 | 12.54 | 2.58 | 41.0 | 41.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.48 | 0.13 | 96.9 | 815.41 | 11.79 | 3.26 |
| 2022 | 3.82 | 0.2 | 54.0 | 779.57 | 8.02 | 1.9 |
| 2023 | 5.73 | 0.3 | 62.26 | 751.97 | 3.73 | 2.27 |
| 2024 | 4.2 | 0.22 | 69.54 | 711.73 | 12.54 | 2.68 |
| 2025 | 9.55 | 0.5 | 78.7 | 703.55 | 1.72 | 3.06 |
| 2026 | 5.54 | 0.29 | 61.96 | 738.92 | 2.45 | 2.3 |
| IS | 3.25 | 0.17 | 70.64 | 764.73 | 12.54 | 2.52 |
| semiOS | 8.02 | 0.42 | 70.34 | 721.21 | 2.45 | 2.68 |
| Total | 3.82 | 0.2 | 70.56 | 750.19 | 12.54 | 2.58 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="16|24|36" out="rg"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="custody" class="all" out="Fc"/>
      <Node type="rolling_sum" in="Fc" window="24" out="rfc"/>
      <Node type="div" in="rfc,rg" out="rc"/>
      <Node type="rolling_decay" in="rc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="uc"/>
      <Node type="csrank" in="uc" out="Ic"/>
      <Node type="add" in="Ic,Ic" out="Ic2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="2" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="5|8|12" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="X1"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" exchange="all" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" exchange="all" class="hot" out="Hw"/>
      <Node type="flip" in="Hw" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Hw" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="24" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="add" in="Phk,Phk" out="X2"/>
      <Node type="add" in="Ic2,X1" out="s1"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Ha"/>
      <Node type="rolling_zscore" in="Ha" window="720" out="ZHa"/>
      <Node type="universe" in="ZHa" universeId="MinCap20MVol2M_NF10" out="UHa"/>
      <Node type="csrank" in="UHa" out="RHa"/>
      <Node type="add" in="s1,RHa" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1659 · bitmeta · af-eth-flow-holding-c7 select9 · set 7
- Title: robust_probe of idea 271 set 1
- Sentence: Ethereum tokens flowing into custodians while the largest offshore exchange wallets hand coins to trading wallets, or while many hot wallets receive them within hours, are being staged for sale; short them, long the tokens custodians release.
- Params: `{"rg.window": "36", "do.window": "8"}`
- Pool corr: 0.35201047229422033  ·  mine: 0.8021204708345647

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.44 | 0.18 | 71.89 | 761.96 | 11.96 | 2.58 | 30.0 | 30.0 |
| semiOS | 8.02 | 0.42 | 69.42 | 717.48 | 2.38 | 2.66 | 65.0 | 64.0 |
| Total | 3.82 | 0.2 | 71.09 | 747.1 | 11.96 | 2.6 | 42.0 | 41.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 2.67 | 0.14 | 102.78 | 813.91 | 11.5 | 3.46 |
| 2022 | 3.63 | 0.19 | 53.12 | 775.92 | 7.88 | 1.88 |
| 2023 | 5.73 | 0.3 | 62.12 | 749.74 | 3.76 | 2.27 |
| 2024 | 4.39 | 0.23 | 69.66 | 708.03 | 11.96 | 2.7 |
| 2025 | 9.55 | 0.5 | 78.09 | 700.14 | 1.52 | 3.06 |
| 2026 | 5.54 | 0.29 | 60.75 | 734.86 | 2.38 | 2.26 |
| IS | 3.44 | 0.18 | 71.89 | 761.96 | 11.96 | 2.58 |
| semiOS | 8.02 | 0.42 | 69.42 | 717.48 | 2.38 | 2.66 |
| Total | 3.82 | 0.2 | 71.09 | 747.1 | 11.96 | 2.6 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="16|24|36" out="rg"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="custody" class="all" out="Fc"/>
      <Node type="rolling_sum" in="Fc" window="24" out="rfc"/>
      <Node type="div" in="rfc,rg" out="rc"/>
      <Node type="rolling_decay" in="rc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="uc"/>
      <Node type="csrank" in="uc" out="Ic"/>
      <Node type="add" in="Ic,Ic" out="Ic2"/>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="To"/>
      <Node type="rolling_delta" in="To" window="2" out="dTo"/>
      <Node type="rolling_decay" in="dTo" window="5|8|12" out="do"/>
      <Node type="universe" in="do" universeId="MinCap20MVol2M_NF10" out="dou"/>
      <Node type="csrank" in="dou" out="Ro"/>
      <Node type="flip" in="Ro" out="RoN"/>
      <Node type="add" in="RoN,RoN" out="X1"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" exchange="all" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" exchange="all" class="hot" out="Hw"/>
      <Node type="flip" in="Hw" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Hw" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="24" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="add" in="Phk,Phk" out="X2"/>
      <Node type="add" in="Ic2,X1" out="s1"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Ha"/>
      <Node type="rolling_zscore" in="Ha" window="720" out="ZHa"/>
      <Node type="universe" in="ZHa" universeId="MinCap20MVol2M_NF10" out="UHa"/>
      <Node type="csrank" in="UHa" out="RHa"/>
      <Node type="add" in="s1,RHa" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1662 · bitmeta · af-eth-flow-holding-c7 select10 · set 1
- Title: set 1651 (eth custody deposits x2 + 6h hot-wallet breadth x2 + all-venue inventory z720, IR 0.14, max pnl corr 0.65) with a third fast leg (none, Binance share-of-inventory rising 2h, korea net deposits long) and breadth decay 12|24
- Sentence: Ethereum tokens flowing into custodians while many exchange hot wallets receive them within hours and Binance gathers more of the exchange stock are being staged for sale; short them, long the tokens Korean buyers deposit and custodians release.
- Params: `{"Phy.window": "12", "s1.in": "s0,RS"}`
- Pool corr: 0.39630784008675257  ·  mine: 0.515262088130139

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.44 | 0.18 | 82.16 | 523.22 | 18.39 | 4.29 | 26.0 | 28.0 |
| semiOS | 7.64 | 0.4 | 57.66 | 539.27 | 5.49 | 2.95 | 54.0 | 59.0 |
| Total | 3.82 | 0.2 | 74.02 | 528.55 | 18.39 | 3.85 | 36.0 | 38.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.59 | 0.24 | 162.76 | 530.68 | 10.27 | 8.4 |
| 2022 | 3.44 | 0.18 | 49.8 | 560.59 | 5.6 | 2.43 |
| 2023 | 5.73 | 0.3 | 63.97 | 516.7 | 3.76 | 3.39 |
| 2024 | 2.48 | 0.13 | 52.28 | 484.77 | 18.39 | 2.95 |
| 2025 | 10.13 | 0.53 | 79.81 | 530.48 | 2.13 | 4.12 |
| 2026 | 3.44 | 0.18 | 35.52 | 548.11 | 5.49 | 1.78 |
| IS | 3.44 | 0.18 | 82.16 | 523.22 | 18.39 | 4.29 |
| semiOS | 7.64 | 0.4 | 57.66 | 539.27 | 5.49 | 2.95 |
| Total | 3.82 | 0.2 | 74.02 | 528.55 | 18.39 | 3.85 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="custody" class="all" out="Fc"/>
      <Node type="rolling_sum" in="Fc" window="24" out="rfc"/>
      <Node type="div" in="rfc,rg" out="rc"/>
      <Node type="rolling_decay" in="rc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="uc"/>
      <Node type="csrank" in="uc" out="Ic"/>
      <Node type="add" in="Ic,Ic" out="Ic2"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" exchange="all" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" exchange="all" class="hot" out="Hw"/>
      <Node type="flip" in="Hw" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Hw" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="12|24" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="add" in="Phk,Phk" out="X2"/>
      <Node type="add" in="Ic2,X2" out="s0"/>
      <Node type="load_template_data" name="eth.cex.share" exchange="binance" class="all" out="Sb"/>
      <Node type="rolling_delta" in="Sb" window="2" out="dSb"/>
      <Node type="rolling_decay" in="dSb" window="12" out="dSd"/>
      <Node type="universe" in="dSd" universeId="MinCap20MVol2M_NF10" out="dSu"/>
      <Node type="csrank" in="dSu" out="RS"/>
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" class="all" out="Kn"/>
      <Node type="rolling_sum" in="Kn" window="2" out="rkn"/>
      <Node type="div" in="rkn,rg" out="kr"/>
      <Node type="rolling_decay" in="kr" window="48" out="kd"/>
      <Node type="universe" in="kd" universeId="MinCap20MVol2M_NF10" out="ku"/>
      <Node type="csrank" in="ku" out="Kk"/>
      <Node type="flip" in="Kk" out="Kf"/>
      <Node type="add" in="s0,Ic|s0,RS|s0,Kf" out="s1"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Ha"/>
      <Node type="rolling_zscore" in="Ha" window="720" out="ZHa"/>
      <Node type="universe" in="ZHa" universeId="MinCap20MVol2M_NF10" out="UHa"/>
      <Node type="csrank" in="UHa" out="RHa"/>
      <Node type="add" in="s1,RHa" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## set_id 1665 · bitmeta · af-eth-flow-holding-c7 select10 · set 4
- Title: set 1651 (eth custody deposits x2 + 6h hot-wallet breadth x2 + all-venue inventory z720, IR 0.14, max pnl corr 0.65) with a third fast leg (none, Binance share-of-inventory rising 2h, korea net deposits long) and breadth decay 12|24
- Sentence: Ethereum tokens flowing into custodians while many exchange hot wallets receive them within hours and Binance gathers more of the exchange stock are being staged for sale; short them, long the tokens Korean buyers deposit and custodians release.
- Params: `{"Phy.window": "24", "s1.in": "s0,RS"}`
- Pool corr: 0.407840303681252  ·  mine: 0.4324888616873203

| row | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.44 | 0.18 | 81.2 | 441.96 | 24.48 | 5.01 | 25.0 | 27.0 |
| semiOS | 7.07 | 0.37 | 55.97 | 460.4 | 5.45 | 3.36 | 53.0 | 56.0 |
| Total | 3.82 | 0.2 | 72.81 | 448.09 | 24.48 | 4.46 | 35.0 | 37.0 |

| year | sharpe | ir | ret | tvr | maxDD | mrgn |
|---|---|---|---|---|---|---|
| 2021 | 4.39 | 0.23 | 157.73 | 451.54 | 13.05 | 9.57 |
| 2022 | 3.44 | 0.18 | 50.48 | 475.54 | 5.07 | 2.91 |
| 2023 | 5.92 | 0.31 | 66.19 | 435.01 | 3.68 | 4.17 |
| 2024 | 2.1 | 0.11 | 50.47 | 405.64 | 24.48 | 3.41 |
| 2025 | 9.36 | 0.49 | 75.61 | 448.62 | 1.63 | 4.62 |
| 2026 | 3.44 | 0.18 | 36.35 | 472.2 | 5.45 | 2.11 |
| IS | 3.44 | 0.18 | 81.2 | 441.96 | 24.48 | 5.01 |
| semiOS | 7.07 | 0.37 | 55.97 | 460.4 | 5.45 | 3.36 |
| Total | 3.82 | 0.2 | 72.81 | 448.09 | 24.48 | 4.46 |

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="custody" class="all" out="Fc"/>
      <Node type="rolling_sum" in="Fc" window="24" out="rfc"/>
      <Node type="div" in="rfc,rg" out="rc"/>
      <Node type="rolling_decay" in="rc" window="12" out="dc"/>
      <Node type="universe" in="dc" universeId="MinCap20MVol2M_NF10" out="uc"/>
      <Node type="csrank" in="uc" out="Ic"/>
      <Node type="add" in="Ic,Ic" out="Ic2"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" exchange="all" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" exchange="all" class="hot" out="Hw"/>
      <Node type="flip" in="Hw" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Hw" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="12|24" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="add" in="Phk,Phk" out="X2"/>
      <Node type="add" in="Ic2,X2" out="s0"/>
      <Node type="load_template_data" name="eth.cex.share" exchange="binance" class="all" out="Sb"/>
      <Node type="rolling_delta" in="Sb" window="2" out="dSb"/>
      <Node type="rolling_decay" in="dSb" window="12" out="dSd"/>
      <Node type="universe" in="dSd" universeId="MinCap20MVol2M_NF10" out="dSu"/>
      <Node type="csrank" in="dSu" out="RS"/>
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" class="all" out="Kn"/>
      <Node type="rolling_sum" in="Kn" window="2" out="rkn"/>
      <Node type="div" in="rkn,rg" out="kr"/>
      <Node type="rolling_decay" in="kr" window="48" out="kd"/>
      <Node type="universe" in="kd" universeId="MinCap20MVol2M_NF10" out="ku"/>
      <Node type="csrank" in="ku" out="Kk"/>
      <Node type="flip" in="Kk" out="Kf"/>
      <Node type="add" in="s0,Ic|s0,RS|s0,Kf" out="s1"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Ha"/>
      <Node type="rolling_zscore" in="Ha" window="720" out="ZHa"/>
      <Node type="universe" in="ZHa" universeId="MinCap20MVol2M_NF10" out="UHa"/>
      <Node type="csrank" in="UHa" out="RHa"/>
      <Node type="add" in="s1,RHa" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```
