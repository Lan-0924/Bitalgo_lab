# Alpha thành phẩm — tổng hợp (2026-11-28 20:01)

Campaign #2 đã dừng: target reached: 5 distinct submittable alphas. Alpha mới trong campaign này: 137, 140, 360, 394, 405.

7 alpha khác biệt, đạt đủ tiêu chí hiện hành trong `config.yaml` (BitMeta). Đã nộp: 1.

Tiêu chí: IS và semiOS sharpe ≥ 0 · Total IR ≥ 0.10 (IR làm tròn đúng 0.10 thì kiểm tra lại bằng đường cong PnL) · sharpe×mrgn ≥ 8 · corr pool < 0.5 · IR năm 2025 và 2026 ≥ 0.06 · ≥ 3 long và 3 short · các bộ lân cận đạt IR ≥ 80% ngưỡng (độ bền) · universe MinCap20MVol2M_NF10 · template bản mới nhất. Hai alpha được coi là khác biệt khi corr PnL theo ngày (từ 2025) < 0.7.

## Tổng quan

| # | set_id | Alpha | Meta · idea · set | Sharpe | IR | IS / semiOS | IR 2025 / 2026 | maxDD | tvr | coin mỗi phía | corr pool | đã nộp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2 | Short coins whose Base exchange inventory is high versus recent weeks, long coins whose in… | `coinbase-cex-holding-claude-1` · idea10 · set 0 | 2.1 | 0.11 | 2.1 / 2.29 | 0.1 / 0.17 | 18.72 | 57.28 | 9/9 | 0.17 | có |
| 2 | 34 | robust_probe of idea 5 set 0 | `af-bsc-cex-flow-claude-1` · idea2 · set 0 | 1.91 | 0.1 | 1.53 / 2.48 | 0.16 / 0.06 | 16.18 | 221.59 | 23/24 | 0.44 | chưa |
| 3 | 137 | bsc flow alpha (hot breadth day + 2x 6h breadth + crossvenue) + bsc holding mix, holding w… | `af-bsc-flow-holding-1` · idea2 · set 1 | 1.91 | 0.1 | 1.34 / 3.44 | 0.22 / 0.12 | 15.72 | 168.07 | 22/22 | 0.28 | chưa |
| 4 | 140 | solana flow size+breadth alpha + solana holding mix, holding weight x1|x2, holding decay 7… | `af-solana-flow-holding-1` · idea2 · set 0 | 1.91 | 0.1 | 1.91 / 1.72 | 0.08 / 0.13 | 22.61 | 70.44 | 8/8 | 0.34 | chưa |
| 5 | 360 | sweep of idea 65 set 7 | `af-bsc-cex-holding-1` · idea5 · set 6 | 2.29 | 0.12 | 1.91 / 2.48 | 0.13 / 0.12 | 6.56 | 39.18 | 36/36 | 0.21 | chưa |
| 6 | 394 | robust_probe of idea 74 set 1 | `af-bsc-cex-holding-1` · idea8 · set 3 | 2.48 | 0.13 | 2.1 / 2.67 | 0.07 / 0.28 | 8.94 | 45.34 | 28/28 | 0.19 | chưa |
| 7 | 405 | bsc holding mix from 2024 with inventory z on EU venues: sweep z 1080|1620|2400 x decay 72… | `af-bsc-cex-holding-1` · idea11 · set 2 | 2.1 | 0.11 | 1.72 / 2.29 | 0.14 / 0.09 | 12.53 | 34.65 | 12/12 | 0.24 | chưa |

## Corr PnL theo ngày giữa các alpha (từ 2025-01-01)

| set_id | 2 | 34 | 137 | 140 | 360 | 394 | 405 |
|---|---|---|---|---|---|---|---|
| **2** | 1.00 | -0.05 | 0.02 | -0.06 | 0.09 | 0.06 | 0.03 |
| **34** | -0.05 | 1.00 | 0.59 | 0.02 | -0.03 | 0.03 | 0.01 |
| **137** | 0.02 | 0.59 | 1.00 | 0.08 | 0.15 | 0.13 | -0.00 |
| **140** | -0.06 | 0.02 | 0.08 | 1.00 | 0.17 | 0.02 | 0.08 |
| **360** | 0.09 | -0.03 | 0.15 | 0.17 | 1.00 | 0.59 | 0.43 |
| **394** | 0.06 | 0.03 | 0.13 | 0.02 | 0.59 | 1.00 | 0.28 |
| **405** | 0.03 | 0.01 | -0.00 | 0.08 | 0.43 | 0.28 | 1.00 |

## Lưu ý trước khi nộp

- Book trên BitMeta tự xoá sau 7 ngày kể từ lần chạy: nếu nộp muộn, bấm **Re-run** idea trên web trước, rồi kiểm tra lại corr.
- Alpha có ngày bắt đầu tuỳ chỉnh (ví dụ 2024-01-01) có IS ngắn hơn mặc định.
- Nộp: `alphaflow approve <set_id>` (kiểm tra lại corr và bắt gõ SUBMIT) hoặc bấm Submit trên web ở đúng idea/set ghi dưới đây.

## 1. set_id 2 — Short coins whose Base exchange inventory is high versus recent weeks, long coins whose in…

- **Nơi chạy:** BitMeta meta `coinbase-cex-holding-claude-1`, idea10 (select10), set 0
- **Template:** `coinbase-cex-holding-0012` v1.0.1
- **Ngày bắt đầu:** 20240101 · bar 1h
- **Tham số của set:** `{"ZT.window": "168", "D.window": "72"}`
- **Câu mô tả (idea sentence):** Short coins whose Base exchange inventory is high versus recent weeks, long coins whose inventory piles onto one exchange and one wallet
- **Corr pool:** 0.17
- **Đã nộp:** có · IR ước lượng từ đường cong PnL: 0.103

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 74.15 | 48.64 | 13.71 | 41.77 | 3 | 3 |
| semiOS | 2.29 | 0.12 | 59.04 | 61.62 | 18.72 | 25.98 | 12 | 12 |
| Total | 2.1 | 0.11 | 62.88 | 57.28 | 18.72 | 30.57 | 9 | 9 |

| năm | 2024 | 2025 | 2026 |
|---|---|---|---|
| sharpe | 2.1 | 1.91 | 3.25 |
| ir | 0.11 | 0.1 | 0.17 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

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
      <Node type="rolling_decay" in="A" window="72" out="D"/>
      <Node type="universe" in="D" universeId="MinCap20MVol2M_NF10" out="Du"/>
      <Node type="csznormalize" in="Du" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## 2. set_id 34 — robust_probe of idea 5 set 0

- **Nơi chạy:** BitMeta meta `af-bsc-cex-flow-claude-1`, idea2 (select2), set 0
- **Template:** `bsc-cex-flow-0008` v1.0.2
- **Ngày bắt đầu:** mặc định của template · bar 1h
- **Tham số của set:** `{"rg.window": "16"}`
- **Câu mô tả (idea sentence):** BSC hot exchange wallets receiving a coin over hours and days plus cross venue shuffling signal coming selling, short it
- **Corr pool:** 0.44
- **Đã nộp:** chưa · IR ước lượng từ đường cong PnL: 0.135

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.53 | 0.08 | 32.44 | 216.9 | 16.18 | 4.41 | 18 | 18 |
| semiOS | 2.48 | 0.13 | 32.38 | 230.98 | 8.65 | 3.81 | 34 | 35 |
| Total | 1.91 | 0.1 | 32.4 | 221.59 | 16.18 | 4.21 | 23 | 24 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 3.44 | 0.38 | 2.1 | 0.76 | 3.06 | 1.15 |
| ir | 0.18 | 0.02 | 0.11 | 0.04 | 0.16 | 0.06 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- hot wallet breadth day H and hour Ph, crossvenue X, plus a fourth leg -->
      <Node type="load_template_data" name="bsc.cex.flow" side="gross" unit="shares" out="G"/>
      <Node type="rolling_sum" in="G" window="16" out="rg"/>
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
      <Node type="rolling_decay" in="Dhr" window="48" out="Dhy"/>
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

## 3. set_id 137 — bsc flow alpha (hot breadth day + 2x 6h breadth + crossvenue) + bsc holding mix, holding w…

- **Nơi chạy:** BitMeta meta `af-bsc-flow-holding-1`, idea2 (select2), set 1
- **Template:** `bsc-cex-flow-0008` v1.0.2, `bsc-cex-holding-0007` v1.0.2
- **Ngày bắt đầu:** mặc định của template · bar 1h
- **Tham số của set:** `{"M.window": "72", "A.in": "FS,M2"}`
- **Câu mô tả (idea sentence):** BSC exchange flows signalling coming selling are shorted, combined with exchange inventory high versus recent weeks shorted and inventory piling onto one exchange longed
- **Corr pool:** 0.28
- **Đã nộp:** chưa · IR ước lượng từ đường cong PnL: 0.137

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.34 | 0.07 | 25.96 | 166.83 | 15.72 | 4.3 | 17 | 17 |
| semiOS | 3.44 | 0.18 | 46.07 | 170.6 | 11.09 | 7.38 | 33 | 32 |
| Total | 1.91 | 0.1 | 32.6 | 168.07 | 15.72 | 5.32 | 22 | 22 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 2.87 | 0.76 | 1.72 | 0.19 | 4.2 | 2.29 |
| ir | 0.15 | 0.04 | 0.09 | 0.01 | 0.22 | 0.12 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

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
      <Node type="rolling_decay" in="M0" window="72" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <!-- holding weight x1 or x2 against the flow score -->
      <Node type="add" in="FS,M2" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## 4. set_id 140 — solana flow size+breadth alpha + solana holding mix, holding weight x1|x2, holding decay 7…

- **Nơi chạy:** BitMeta meta `af-solana-flow-holding-1`, idea2 (select2), set 0
- **Template:** `solana-cex-flow-0016` v1.0.5, `solana-cex-holding-0015` v1.0.5
- **Ngày bắt đầu:** mặc định của template · bar 1h
- **Tham số của set:** `{"M.window": "72", "A.in": "FS,M"}`
- **Câu mô tả (idea sentence):** Solana exchange deposits by size and breadth are shorted, combined with exchange inventory high versus recent weeks shorted and inventory piling onto one exchange longed
- **Corr pool:** 0.34
- **Đã nộp:** chưa · IR ước lượng từ đường cong PnL: 0.113

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 67.01 | 68.86 | 22.61 | 30.81 | 2 | 2 |
| semiOS | 1.72 | 0.09 | 35.3 | 72.85 | 14.01 | 13.24 | 17 | 17 |
| Total | 1.91 | 0.1 | 53.97 | 70.44 | 22.61 | 23.65 | 8 | 8 |

| năm | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|
| sharpe | 0.38 | 2.67 | 2.1 | 1.53 | 2.48 |
| ir | 0.02 | 0.14 | 0.11 | 0.08 | 0.13 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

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
      <Node type="rolling_decay" in="M0" window="72" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <Node type="add" in="FS,M" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## 5. set_id 360 — sweep of idea 65 set 7

- **Nơi chạy:** BitMeta meta `af-bsc-cex-holding-1`, idea5 (select5), set 6
- **Template:** `bsc-cex-holding-0007` v1.0.2
- **Ngày bắt đầu:** 20240101 · bar 1h
- **Tham số của set:** `{"ZH.window": "1620", "D.window": "112"}`
- **Câu mô tả (idea sentence):** Short bsc coins whose exchange inventory is high versus recent weeks, long coins whose exchange inventory piles onto one exchange and one wallet
- **Corr pool:** 0.21
- **Đã nộp:** chưa

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.91 | 0.1 | 25.07 | 39.6 | 6.4 | 17.34 | 30 | 30 |
| semiOS | 2.48 | 0.13 | 30.05 | 38.97 | 6.56 | 21.11 | 40 | 39 |
| Total | 2.29 | 0.12 | 28.23 | 39.18 | 6.56 | 19.74 | 36 | 36 |

| năm | 2024 | 2025 | 2026 |
|---|---|---|---|
| sharpe | 1.91 | 2.48 | 2.29 |
| ir | 0.1 | 0.13 | 0.12 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- H: coins held on exchange wallets, C: share on a single exchange, T: share of the largest wallet -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="all" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
      <!-- inventory high against its own recent weeks: coins ready to be sold -->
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
      <Node type="add" in="FH,RC" out="A1"/>
      <Node type="add" in="A1,RT" out="A"/>
      <Node type="rolling_decay" in="A" window="112" out="D"/>
      <Node type="universe" in="D" universeId="MinCap20MVol2M_NF10" out="Du"/>
      <Node type="csznormalize" in="Du" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## 6. set_id 394 — robust_probe of idea 74 set 1

- **Nơi chạy:** BitMeta meta `af-bsc-cex-holding-1`, idea8 (select8), set 3
- **Template:** `bsc-cex-holding-0007` v1.0.2
- **Ngày bắt đầu:** 20240101 · bar 1h
- **Tham số của set:** `{"ZH.window": "1620", "D.window": "75"}`
- **Câu mô tả (idea sentence):** Short bsc coins whose exchange inventory in one segment is high versus the last two months, long coins whose inventory piles onto one exchange and one wallet
- **Corr pool:** 0.19
- **Đã nộp:** chưa

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 25.02 | 47.6 | 7.54 | 14.4 | 28 | 28 |
| semiOS | 2.67 | 0.14 | 45.66 | 44.2 | 8.94 | 28.54 | 29 | 29 |
| Total | 2.48 | 0.13 | 38.58 | 45.34 | 8.94 | 23.7 | 28 | 28 |

| năm | 2024 | 2025 | 2026 |
|---|---|---|---|
| sharpe | 2.1 | 1.34 | 5.35 |
| ir | 0.11 | 0.07 | 0.28 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- H: coins held on exchange wallets, C: share on a single exchange, T: share of the largest wallet -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="us" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
      <!-- inventory high against its own recent weeks: coins ready to be sold -->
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
      <Node type="add" in="FH,RC" out="A1"/>
      <Node type="add" in="A1,RT" out="A"/>
      <Node type="rolling_decay" in="A" window="75" out="D"/>
      <Node type="universe" in="D" universeId="MinCap20MVol2M_NF10" out="Du"/>
      <Node type="csznormalize" in="Du" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## 7. set_id 405 — bsc holding mix from 2024 with inventory z on EU venues: sweep z 1080|1620|2400 x decay 72…

- **Nơi chạy:** BitMeta meta `af-bsc-cex-holding-1`, idea11 (select11), set 2
- **Template:** `bsc-cex-holding-0007` v1.0.2
- **Ngày bắt đầu:** 20240101 · bar 1h
- **Tham số của set:** `{"ZH.window": "1080", "D.window": "168"}`
- **Câu mô tả (idea sentence):** Short bsc coins whose inventory on European exchanges is high versus the last months, long coins whose exchange inventory piles onto one exchange and one wallet
- **Corr pool:** 0.24
- **Đã nộp:** chưa

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.72 | 0.09 | 27.23 | 37.35 | 12.53 | 19.97 | 10 | 10 |
| semiOS | 2.29 | 0.12 | 46.79 | 33.3 | 12.16 | 38.42 | 13 | 13 |
| Total | 2.1 | 0.11 | 40.06 | 34.65 | 12.53 | 32.11 | 12 | 12 |

| năm | 2024 | 2025 | 2026 |
|---|---|---|---|
| sharpe | 1.72 | 2.67 | 1.72 |
| ir | 0.09 | 0.14 | 0.09 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- H: coins held on exchange wallets, C: share on a single exchange, T: share of the largest wallet -->
      <Node type="load_template_data" name="bsc.cex.holding" unit="shares" exchange="eu" class="all" out="H"/>
      <Node type="load_template_data" name="bsc.cex.concentration" exchange="all" class="all" out="C"/>
      <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
      <!-- inventory high against its own recent weeks: coins ready to be sold -->
      <Node type="rolling_zscore" in="H" window="1080" out="ZH"/>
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
      <Node type="rolling_decay" in="A" window="168" out="D"/>
      <Node type="universe" in="D" universeId="MinCap20MVol2M_NF10" out="Du"/>
      <Node type="csznormalize" in="Du" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```
