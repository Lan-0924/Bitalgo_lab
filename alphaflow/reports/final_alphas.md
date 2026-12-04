# Alpha thành phẩm — tổng hợp (2026-12-04 15:21)

Campaign #10 đã dừng: stopped by user. Alpha mới trong campaign này: 2441.

36 alpha khác biệt, đạt đủ tiêu chí hiện hành trong `config.yaml` (BitMeta). Đã nộp: 29.

Tiêu chí: IS và semiOS sharpe ≥ 0 · Total IR ≥ 0.10 (IR làm tròn đúng 0.10 thì kiểm tra lại bằng đường cong PnL) · sharpe×mrgn ≥ 8 · corr pool < 0.5 · IR năm 2025 và 2026 ≥ 0.06 · ≥ 3 long và 3 short · các bộ lân cận đạt IR ≥ 80% ngưỡng (độ bền) · universe MinCap20MVol2M_NF10 · template bản mới nhất. Hai alpha được coi là khác biệt khi corr PnL theo ngày (từ 2025) < 0.7.

## Tổng quan

| # | set_id | Alpha | Meta · idea · set | Sharpe | IR | IS / semiOS | IR 2025 / 2026 | maxDD | tvr | coin mỗi phía | corr pool | đã nộp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2 | Short coins whose Base exchange inventory is high versus recent weeks, long coins whose in… | `coinbase-cex-holding-claude-1` · idea10 · set 0 | 2.1 | 0.11 | 2.1 / 2.29 | 0.1 / 0.17 | 18.72 | 57.28 | 9/9 | 0.17 | có |
| 2 | 34 | robust_probe of idea 5 set 0 | `af-bsc-cex-flow-claude-1` · idea2 · set 0 | 1.91 | 0.1 | 1.53 / 2.48 | 0.16 / 0.06 | 16.18 | 221.59 | 23/24 | 0.82 | chưa |
| 3 | 137 | bsc flow alpha (hot breadth day + 2x 6h breadth + crossvenue) + bsc holding mix, holding w… | `af-bsc-flow-holding-1` · idea2 · set 1 | 1.91 | 0.1 | 1.34 / 3.44 | 0.22 / 0.12 | 15.72 | 168.07 | 22/22 | 0.28 | chưa |
| 4 | 140 | solana flow size+breadth alpha + solana holding mix, holding weight x1|x2, holding decay 7… | `af-solana-flow-holding-1` · idea2 · set 0 | 1.91 | 0.1 | 1.91 / 1.72 | 0.08 / 0.13 | 22.61 | 70.44 | 8/8 | 0.47 | có |
| 5 | 360 | sweep of idea 65 set 7 | `af-bsc-cex-holding-1` · idea5 · set 6 | 2.29 | 0.12 | 1.91 / 2.48 | 0.13 / 0.12 | 6.56 | 39.18 | 36/36 | 0.21 | có |
| 6 | 394 | robust_probe of idea 74 set 1 | `af-bsc-cex-holding-1` · idea8 · set 3 | 2.48 | 0.13 | 2.1 / 2.67 | 0.07 / 0.28 | 8.94 | 45.34 | 28/28 | 0.19 | có |
| 7 | 405 | bsc holding mix from 2024 with inventory z on EU venues: sweep z 1080|1620|2400 x decay 72… | `af-bsc-cex-holding-1` · idea11 · set 2 | 2.1 | 0.11 | 1.72 / 2.29 | 0.14 / 0.09 | 12.53 | 34.65 | 12/12 | 0.24 | có |
| 8 | 423 | bsc flow legs (137) + long-z holding mix (360, ZH 1620) from 2024, holding weight x1|x2, h… | `af-bsc-flow-holding-3` · idea2 · set 0 | 2.87 | 0.15 | 1.53 / 3.63 | 0.24 / 0.09 | 9.64 | 199.92 | 29/30 | 0.28 | có |
| 9 | 456 | robust_probe of idea 84 set 2: bsc flow + long-z holding on eu venues (eu-x1), ZH 1080|162… | `af-bsc-flow-holding-3` · idea7 · set 4 | 2.29 | 0.12 | 1.53 / 2.67 | 0.17 / 0.1 | 17.19 | 201.12 | 12/14 | 0.24 | có |
| 10 | 461 | robust_probe of idea 84 set 1: bsc flow + long-z holding on us venues (us-x2), ZH 1080|162… | `af-bsc-flow-holding-3` · idea8 · set 0 | 2.48 | 0.13 | 0.96 / 3.25 | 0.17 / 0.19 | 8.26 | 162.74 | 23/23 | 0.21 | có |
| 11 | 483 | robust_probe of idea 88 set 2: bsc size+breadth flow legs + long-z holding on us venues, Z… | `af-bsc-flow-holding-3` · idea11 · set 1 | 2.1 | 0.11 | 1.53 / 2.67 | 0.13 / 0.16 | 8.21 | 62.51 | 25/25 | 0.27 | chưa |
| 12 | 543 | robust_probe of idea 98 set 3: bsc flow legs + z(share of inventory on eu venues) unflippe… | `af-bsc-flow-holding-3` · idea14 · set 6 | 2.1 | 0.11 | 2.1 / 2.1 | 0.09 / 0.16 | 8.84 | 203.85 | 16/17 | 0.23 | chưa |
| 13 | 618 | robust_probe of idea 109 set 2 | `af-bsc-cex-holding-2` · idea6 · set 1 | 2.1 | 0.11 | 2.67 / 1.91 | 0.1 / 0.11 | 7.64 | 34.73 | 24/24 | 0.24 | có |
| 14 | 644 | bsc flow legs (137) + hot-holders mix (618), holders weight 1.5x flow, holders decay 168|2… | `af-bsc-flow-holding-4` · idea6 · set 0 | 2.67 | 0.14 | 1.15 / 3.25 | 0.22 / 0.07 | 9.45 | 179.5 | 22/22 | 0.34 | chưa |
| 15 | 648 | sweep of idea 114 set 2: holders on "other" wallets (618 recipe), ZHo 720|1080|1620 x D 11… | `af-bsc-cex-holding-2` · idea10 · set 2 | 2.29 | 0.12 | 0.57 / 3.06 | 0.17 / 0.15 | 7.62 | 33.69 | 17/17 | 0.35 | có |
| 16 | 662 | robust_probe of idea 120 set 1: ZHo 480|720|1080 x holders decay 168|252|336, weight FS,M2 | `af-bsc-flow-holding-4` · idea10 · set 1 | 2.67 | 0.14 | 0.38 / 3.44 | 0.22 / 0.13 | 13.85 | 167.6 | 12/12 | 0.20 | có |
| 17 | 671 | robust_probe of idea 121 set 0: ZHo 480|720|1080 x holders decay 168|252|336, weight FS,M | `af-bsc-flow-holding-4` · idea11 · set 1 | 2.67 | 0.14 | 0.57 / 3.44 | 0.2 / 0.14 | 9.2 | 74.57 | 12/13 | 0.29 | có |
| 18 | 918 | eth fast net deposit share on hot exchange wallets only + hot breadth 6h, short | `af-eth-cex-flow-5` · idea2 · set 0 | 3.63 | 0.19 | 3.25 / 6.88 | 0.49 / 0.09 | 14.61 | 514.39 | 33/33 | 0.47 | có |
| 19 | 1020 | eth largest-deposit share x2 + hot breadth 6h + exchange inventory z, short (no net-share … | `af-eth-flow-holding-3` · idea2 · set 1 | 4.01 | 0.21 | 3.63 / 6.11 | 0.45 / 0.12 | 14.21 | 669.01 | 35/35 | 0.50 | có |
| 20 | 1085 | eth third family (set 1076, pnl corr 0.68 with 918) with a faster Binance deposits leg, fo… | `af-eth-flow-holding-5` · idea11 · set 0 | 4.59 | 0.24 | 4.39 / 6.5 | 0.47 / 0.09 | 9.99 | 531.74 | 36/36 | 0.49 | có |
| 21 | 1122 | eth Binance-only deposits mix (set 1098) + slow exchange-inventory leg to clear sharpe x m… | `af-eth-flow-holding-6` · idea2 · set 1 | 4.78 | 0.25 | 3.82 / 10.32 | 0.65 / 0.31 | 17.37 | 817.33 | 30/30 | 0.48 | có |
| 22 | 1166 | eth Binance share of inventory rising (fast) x2 + exchange inventory z (x1|x2), short | `af-eth-cex-holding-2` · idea4 · set 1 | 3.63 | 0.19 | 3.06 / 8.41 | 0.59 / 0.14 | 30.71 | 564.63 | 44/44 | 0.50 | có |
| 23 | 1230 | sweep of idea 213 set 1 | `af-eth-cex-holding-3` · idea10 · set 0 | 3.63 | 0.19 | 3.06 / 7.26 | 0.51 / 0.17 | 22.1 | 591.17 | 44/43 | 0.43 | có |
| 24 | 1240 | near pass 1221 (pool corr 0.52) with a heavier or slower inventory leg (z 720|1080, x1|x2)… | `af-eth-flow-holding-8` · idea3 · set 1 | 3.82 | 0.2 | 3.06 / 9.17 | 0.62 / 0.2 | 31.65 | 439.37 | 33/33 | 0.47 | có |
| 25 | 1406 | near pass 1392 (hot-wallet inventory, pool corr 0.504) with the Binance top-share leg at x… | `af-eth-cex-holding-3` · idea26 · set 3 | 3.82 | 0.2 | 3.06 / 9.36 | 0.6 / 0.28 | 21.3 | 494.55 | 37/37 | 0.48 | có |
| 26 | 1421 | robustness probe of idea 240 set 1 (offshore top share x2 + cold + other-wallet inventory … | `af-eth-cex-holding-3` · idea30 · set 0 | 3.63 | 0.19 | 3.25 / 7.26 | 0.49 / 0.2 | 17.83 | 667.97 | 36/36 | 0.41 | có |
| 27 | 1491 | set 1479 fine-tuned to loosen its ties with 1421/1230 (0.72/0.70), top share offshore|bina… | `af-eth-flow-holding-8` · idea18 · set 5 | 4.01 | 0.21 | 3.44 / 8.22 | 0.58 / 0.14 | 22.86 | 449.7 | 35/35 | 0.45 | có |
| 28 | 1577 | robust_probe of idea 261 set 2 | `af-eth-flow-holding-c7` · idea3 · set 0 | 4.01 | 0.21 | 3.25 / 9.55 | 0.49 / 0.53 | 11.69 | 813.8 | 40/41 | 0.38 | có |
| 29 | 1605 | sweep of idea 261 set 3 | `af-eth-flow-holding-c7` · idea5 · set 2 | 3.63 | 0.19 | 3.06 / 7.64 | 0.44 / 0.31 | 8.49 | 656.03 | 31/35 | 0.28 | chưa |
| 30 | 1620 | eth custody deposits x2 + inventory z720 (from 1577) with a different fast leg in place of… | `af-eth-flow-holding-c7` · idea6 · set 0 | 4.01 | 0.21 | 3.44 / 10.13 | 0.61 / 0.35 | 19.85 | 620.45 | 41/39 | 0.48 | có |
| 31 | 1627 | set 1559 (bsc 137 flow legs + fast Binance deposits x2 + holding mix, 0.70-0.71 with 137) … | `af-bsc-flow-holding-c7` · idea6 · set 1 | 2.48 | 0.13 | 1.53 / 4.78 | 0.24 / 0.29 | 16.4 | 388.16 | 21/23 | 0.25 | có |
| 32 | 1662 | set 1651 (eth custody deposits x2 + 6h hot-wallet breadth x2 + all-venue inventory z720, I… | `af-eth-flow-holding-c7` · idea10 · set 1 | 3.82 | 0.2 | 3.44 / 7.64 | 0.53 / 0.18 | 18.39 | 528.55 | 36/38 | 0.40 | có |
| 33 | 1956 | set 1940 (concentration + block-out + breadth + Binance x1 + funds movers x2 filled, IR 0.… | `af-eth-mix-c8` · idea6 · set 3 | 3.63 | 0.19 | 3.06 / 9.17 | 0.54 / 0.34 | 32.5 | 687.83 | 41/39 | 0.47 | có |
| 34 | 2116 | sets 2109/2113 (IR 0.19, pool 0.46, robust, pnl corr 0.70 with 1956) moved off 1956: the s… | `af-eth-mix-c8` · idea25 · set 2 | 3.63 | 0.19 | 3.06 / 8.41 | 0.56 / 0.21 | 26.29 | 760.78 | 38/36 | 0.48 | có |
| 35 | 2147 | set 2136 (VC x4 + Binance share + Binance hot deposits + half hot breadth + block-out, IR … | `af-eth-mix-c8` · idea28 · set 6 | 3.82 | 0.2 | 3.06 / 8.6 | 0.51 / 0.31 | 15.84 | 721.42 | 37/36 | 0.50 | có |
| 36 | 2441 | 378 set 3 (pool 0.286, s x m 7.56) with a final decay 3|6|12 on the whole score to cut tur… | `af-sol-base-mix-c10` · idea5 · set 3 | 2.48 | 0.13 | 2.29 / 3.25 | 0.16 / 0.22 | 25.77 | 424.28 | 128/31 | 0.29 | chưa |

## Corr PnL theo ngày giữa các alpha (từ 2025-01-01)

| set_id | 2 | 34 | 137 | 140 | 360 | 394 | 405 | 423 | 456 | 461 | 483 | 543 | 618 | 644 | 648 | 662 | 671 | 918 | 1020 | 1085 | 1122 | 1166 | 1230 | 1240 | 1406 | 1421 | 1491 | 1577 | 1605 | 1620 | 1627 | 1662 | 1956 | 2116 | 2147 | 2441 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **2** | 1.00 | -0.05 | 0.02 | -0.06 | 0.09 | 0.06 | 0.03 | 0.07 | 0.09 | 0.02 | 0.02 | 0.13 | 0.07 | 0.07 | 0.05 | 0.01 | 0.06 | 0.06 | 0.02 | -0.03 | -0.03 | -0.03 | 0.06 | 0.04 | 0.08 | 0.01 | 0.06 | 0.08 | 0.09 | 0.12 | 0.01 | 0.07 | 0.07 | -0.03 | 0.01 | -0.08 |
| **34** | -0.05 | 1.00 | 0.59 | 0.02 | -0.03 | 0.03 | 0.01 | 0.19 | 0.11 | 0.19 | 0.05 | 0.07 | 0.07 | 0.11 | -0.08 | 0.02 | -0.06 | 0.15 | 0.14 | 0.14 | 0.04 | 0.05 | 0.07 | 0.16 | 0.13 | 0.05 | 0.10 | -0.23 | -0.09 | -0.17 | 0.46 | 0.08 | -0.00 | 0.18 | -0.03 | -0.01 |
| **137** | 0.02 | 0.59 | 1.00 | 0.08 | 0.15 | 0.13 | -0.00 | 0.23 | 0.12 | 0.21 | 0.07 | 0.13 | 0.16 | 0.13 | -0.15 | -0.06 | 0.00 | 0.11 | 0.18 | 0.15 | 0.04 | -0.00 | -0.00 | 0.11 | 0.05 | 0.02 | 0.05 | -0.17 | 0.02 | -0.13 | 0.59 | 0.07 | 0.08 | 0.09 | -0.06 | 0.08 |
| **140** | -0.06 | 0.02 | 0.08 | 1.00 | 0.17 | 0.02 | 0.08 | 0.13 | 0.06 | 0.04 | 0.08 | 0.03 | 0.16 | 0.11 | -0.02 | -0.00 | 0.15 | -0.09 | -0.18 | -0.22 | -0.20 | -0.21 | -0.20 | -0.15 | -0.14 | -0.13 | -0.17 | -0.08 | -0.01 | -0.11 | -0.03 | -0.02 | -0.10 | -0.08 | -0.11 | 0.08 |
| **360** | 0.09 | -0.03 | 0.15 | 0.17 | 1.00 | 0.59 | 0.43 | 0.49 | 0.32 | 0.40 | 0.50 | 0.27 | 0.52 | 0.34 | 0.27 | 0.16 | 0.24 | 0.05 | 0.03 | 0.04 | -0.04 | -0.01 | 0.01 | 0.01 | -0.04 | -0.01 | -0.00 | 0.03 | 0.01 | -0.06 | -0.08 | -0.04 | 0.03 | -0.03 | -0.04 | 0.09 |
| **394** | 0.06 | 0.03 | 0.13 | 0.02 | 0.59 | 1.00 | 0.28 | 0.16 | 0.18 | 0.60 | 0.58 | 0.16 | 0.35 | 0.12 | 0.23 | 0.05 | 0.11 | -0.03 | 0.04 | -0.05 | -0.04 | -0.12 | 0.00 | -0.07 | -0.02 | 0.06 | -0.04 | -0.03 | 0.00 | -0.10 | -0.05 | -0.09 | -0.06 | -0.05 | -0.12 | 0.03 |
| **405** | 0.03 | 0.01 | -0.00 | 0.08 | 0.43 | 0.28 | 1.00 | 0.26 | 0.56 | 0.24 | 0.30 | 0.22 | 0.39 | 0.24 | 0.26 | 0.15 | 0.15 | 0.10 | -0.01 | -0.00 | 0.07 | 0.14 | 0.07 | 0.13 | 0.04 | 0.04 | 0.12 | 0.04 | 0.05 | 0.00 | -0.03 | -0.05 | 0.10 | 0.11 | 0.04 | -0.01 |
| **423** | 0.07 | 0.19 | 0.23 | 0.13 | 0.49 | 0.16 | 0.26 | 1.00 | 0.55 | 0.61 | 0.45 | 0.55 | 0.36 | 0.68 | 0.06 | 0.36 | 0.26 | 0.19 | 0.18 | 0.19 | 0.10 | 0.19 | 0.15 | 0.21 | 0.10 | 0.13 | 0.19 | 0.03 | 0.06 | 0.05 | 0.15 | 0.17 | 0.20 | 0.18 | 0.07 | 0.14 |
| **456** | 0.09 | 0.11 | 0.12 | 0.06 | 0.32 | 0.18 | 0.56 | 0.55 | 1.00 | 0.43 | 0.30 | 0.68 | 0.28 | 0.48 | 0.14 | 0.31 | 0.23 | 0.19 | 0.08 | 0.12 | 0.14 | 0.19 | 0.14 | 0.18 | 0.04 | 0.14 | 0.20 | 0.09 | 0.09 | 0.05 | 0.16 | 0.05 | 0.20 | 0.19 | 0.10 | 0.06 |
| **461** | 0.02 | 0.19 | 0.21 | 0.04 | 0.40 | 0.60 | 0.24 | 0.61 | 0.43 | 1.00 | 0.68 | 0.45 | 0.31 | 0.47 | 0.14 | 0.29 | 0.19 | 0.09 | 0.15 | 0.08 | 0.05 | 0.05 | 0.15 | 0.08 | 0.15 | 0.17 | 0.11 | -0.01 | 0.02 | 0.01 | 0.04 | 0.06 | 0.06 | 0.04 | -0.06 | 0.08 |
| **483** | 0.02 | 0.05 | 0.07 | 0.08 | 0.50 | 0.58 | 0.30 | 0.45 | 0.30 | 0.68 | 1.00 | 0.30 | 0.34 | 0.36 | 0.21 | 0.23 | 0.33 | 0.01 | 0.02 | 0.04 | -0.05 | 0.07 | 0.12 | -0.03 | 0.08 | 0.06 | 0.02 | 0.07 | -0.02 | 0.02 | -0.06 | -0.00 | 0.01 | 0.02 | 0.01 | 0.10 |
| **543** | 0.13 | 0.07 | 0.13 | 0.03 | 0.27 | 0.16 | 0.22 | 0.55 | 0.68 | 0.45 | 0.30 | 1.00 | 0.19 | 0.38 | 0.12 | 0.31 | 0.18 | 0.21 | 0.15 | 0.13 | 0.09 | 0.13 | 0.12 | 0.17 | 0.01 | 0.08 | 0.13 | 0.06 | 0.01 | 0.03 | 0.12 | 0.07 | 0.17 | 0.14 | 0.08 | 0.05 |
| **618** | 0.07 | 0.07 | 0.16 | 0.16 | 0.52 | 0.35 | 0.39 | 0.36 | 0.28 | 0.31 | 0.34 | 0.19 | 1.00 | 0.64 | 0.35 | 0.24 | 0.28 | 0.07 | 0.11 | 0.04 | -0.03 | -0.00 | 0.03 | 0.04 | -0.06 | -0.05 | 0.03 | -0.08 | 0.02 | -0.10 | -0.00 | 0.01 | 0.10 | 0.06 | -0.06 | 0.07 |
| **644** | 0.07 | 0.11 | 0.13 | 0.11 | 0.34 | 0.12 | 0.24 | 0.68 | 0.48 | 0.47 | 0.36 | 0.38 | 0.64 | 1.00 | 0.21 | 0.44 | 0.33 | 0.13 | 0.17 | 0.12 | 0.06 | 0.17 | 0.16 | 0.15 | 0.05 | 0.08 | 0.16 | -0.04 | 0.03 | 0.03 | 0.10 | 0.12 | 0.16 | 0.14 | 0.04 | 0.14 |
| **648** | 0.05 | -0.08 | -0.15 | -0.02 | 0.27 | 0.23 | 0.26 | 0.06 | 0.14 | 0.14 | 0.21 | 0.12 | 0.35 | 0.21 | 1.00 | 0.55 | 0.44 | -0.10 | -0.03 | -0.09 | -0.09 | -0.08 | 0.05 | -0.09 | -0.00 | -0.01 | -0.08 | -0.06 | -0.12 | -0.03 | -0.15 | -0.14 | -0.12 | -0.12 | -0.10 | 0.04 |
| **662** | 0.01 | 0.02 | -0.06 | -0.00 | 0.16 | 0.05 | 0.15 | 0.36 | 0.31 | 0.29 | 0.23 | 0.31 | 0.24 | 0.44 | 0.55 | 1.00 | 0.70 | 0.00 | -0.02 | -0.02 | -0.01 | 0.06 | 0.09 | -0.01 | 0.05 | 0.00 | 0.09 | 0.01 | -0.05 | 0.10 | -0.01 | -0.00 | -0.02 | -0.05 | -0.01 | 0.01 |
| **671** | 0.06 | -0.06 | 0.00 | 0.15 | 0.24 | 0.11 | 0.15 | 0.26 | 0.23 | 0.19 | 0.33 | 0.18 | 0.28 | 0.33 | 0.44 | 0.70 | 1.00 | -0.09 | -0.04 | 0.03 | -0.01 | 0.09 | 0.08 | -0.07 | 0.03 | -0.08 | 0.08 | 0.07 | 0.00 | 0.13 | -0.03 | 0.05 | -0.01 | -0.06 | 0.02 | 0.03 |
| **918** | 0.06 | 0.15 | 0.11 | -0.09 | 0.05 | -0.03 | 0.10 | 0.19 | 0.19 | 0.09 | 0.01 | 0.21 | 0.07 | 0.13 | -0.10 | 0.00 | -0.09 | 1.00 | 0.60 | 0.67 | 0.44 | 0.42 | 0.40 | 0.67 | 0.36 | 0.28 | 0.41 | 0.03 | 0.09 | 0.14 | 0.03 | 0.51 | 0.36 | 0.49 | 0.31 | 0.10 |
| **1020** | 0.02 | 0.14 | 0.18 | -0.18 | 0.03 | 0.04 | -0.01 | 0.18 | 0.08 | 0.15 | 0.02 | 0.15 | 0.11 | 0.17 | -0.03 | -0.02 | -0.04 | 0.60 | 1.00 | 0.66 | 0.45 | 0.42 | 0.48 | 0.63 | 0.40 | 0.31 | 0.39 | -0.02 | -0.13 | 0.16 | 0.12 | 0.59 | 0.22 | 0.27 | 0.03 | 0.09 |
| **1085** | -0.03 | 0.14 | 0.15 | -0.22 | 0.04 | -0.05 | -0.00 | 0.19 | 0.12 | 0.08 | 0.04 | 0.13 | 0.04 | 0.12 | -0.09 | -0.02 | 0.03 | 0.67 | 0.66 | 1.00 | 0.51 | 0.48 | 0.45 | 0.65 | 0.33 | 0.26 | 0.46 | 0.16 | 0.11 | 0.18 | 0.09 | 0.65 | 0.37 | 0.45 | 0.32 | 0.11 |
| **1122** | -0.03 | 0.04 | 0.04 | -0.20 | -0.04 | -0.04 | 0.07 | 0.10 | 0.14 | 0.05 | -0.05 | 0.09 | -0.03 | 0.06 | -0.09 | -0.01 | -0.01 | 0.44 | 0.45 | 0.51 | 1.00 | 0.60 | 0.50 | 0.70 | 0.48 | 0.52 | 0.63 | 0.35 | 0.32 | 0.33 | 0.09 | 0.39 | 0.51 | 0.47 | 0.36 | 0.01 |
| **1166** | -0.03 | 0.05 | -0.00 | -0.21 | -0.01 | -0.12 | 0.14 | 0.19 | 0.19 | 0.05 | 0.07 | 0.13 | -0.00 | 0.17 | -0.08 | 0.06 | 0.09 | 0.42 | 0.42 | 0.48 | 0.60 | 1.00 | 0.67 | 0.59 | 0.55 | 0.41 | 0.67 | 0.25 | 0.08 | 0.47 | 0.06 | 0.54 | 0.38 | 0.42 | 0.44 | 0.05 |
| **1230** | 0.06 | 0.07 | -0.00 | -0.20 | 0.01 | 0.00 | 0.07 | 0.15 | 0.14 | 0.15 | 0.12 | 0.12 | 0.03 | 0.16 | 0.05 | 0.09 | 0.08 | 0.40 | 0.48 | 0.45 | 0.50 | 0.67 | 1.00 | 0.61 | 0.64 | 0.58 | 0.68 | 0.27 | 0.00 | 0.56 | 0.09 | 0.44 | 0.13 | 0.15 | 0.14 | 0.05 |
| **1240** | 0.04 | 0.16 | 0.11 | -0.15 | 0.01 | -0.07 | 0.13 | 0.21 | 0.18 | 0.08 | -0.03 | 0.17 | 0.04 | 0.15 | -0.09 | -0.01 | -0.07 | 0.67 | 0.63 | 0.65 | 0.70 | 0.59 | 0.61 | 1.00 | 0.60 | 0.51 | 0.68 | 0.18 | 0.12 | 0.39 | 0.09 | 0.54 | 0.35 | 0.42 | 0.26 | 0.11 |
| **1406** | 0.08 | 0.13 | 0.05 | -0.14 | -0.04 | -0.02 | 0.04 | 0.10 | 0.04 | 0.15 | 0.08 | 0.01 | -0.06 | 0.05 | -0.00 | 0.05 | 0.03 | 0.36 | 0.40 | 0.33 | 0.48 | 0.55 | 0.64 | 0.60 | 1.00 | 0.48 | 0.66 | 0.26 | 0.17 | 0.62 | 0.11 | 0.43 | 0.24 | 0.18 | 0.21 | 0.07 |
| **1421** | 0.01 | 0.05 | 0.02 | -0.13 | -0.01 | 0.06 | 0.04 | 0.13 | 0.14 | 0.17 | 0.06 | 0.08 | -0.05 | 0.08 | -0.01 | 0.00 | -0.08 | 0.28 | 0.31 | 0.26 | 0.52 | 0.41 | 0.58 | 0.51 | 0.48 | 1.00 | 0.67 | 0.34 | 0.17 | 0.43 | 0.03 | 0.25 | 0.32 | 0.24 | 0.23 | 0.00 |
| **1491** | 0.06 | 0.10 | 0.05 | -0.17 | -0.00 | -0.04 | 0.12 | 0.19 | 0.20 | 0.11 | 0.02 | 0.13 | 0.03 | 0.16 | -0.08 | 0.09 | 0.08 | 0.41 | 0.39 | 0.46 | 0.63 | 0.67 | 0.68 | 0.68 | 0.66 | 0.67 | 1.00 | 0.32 | 0.21 | 0.55 | 0.10 | 0.50 | 0.30 | 0.32 | 0.34 | 0.15 |
| **1577** | 0.08 | -0.23 | -0.17 | -0.08 | 0.03 | -0.03 | 0.04 | 0.03 | 0.09 | -0.01 | 0.07 | 0.06 | -0.08 | -0.04 | -0.06 | 0.01 | 0.07 | 0.03 | -0.02 | 0.16 | 0.35 | 0.25 | 0.27 | 0.18 | 0.26 | 0.34 | 0.32 | 1.00 | 0.69 | 0.61 | -0.00 | 0.34 | 0.47 | 0.18 | 0.56 | -0.04 |
| **1605** | 0.09 | -0.09 | 0.02 | -0.01 | 0.01 | 0.00 | 0.05 | 0.06 | 0.09 | 0.02 | -0.02 | 0.01 | 0.02 | 0.03 | -0.12 | -0.05 | 0.00 | 0.09 | -0.13 | 0.11 | 0.32 | 0.08 | 0.00 | 0.12 | 0.17 | 0.17 | 0.21 | 0.69 | 1.00 | 0.39 | 0.12 | 0.22 | 0.55 | 0.34 | 0.56 | 0.02 |
| **1620** | 0.12 | -0.17 | -0.13 | -0.11 | -0.06 | -0.10 | 0.00 | 0.05 | 0.05 | 0.01 | 0.02 | 0.03 | -0.10 | 0.03 | -0.03 | 0.10 | 0.13 | 0.14 | 0.16 | 0.18 | 0.33 | 0.47 | 0.56 | 0.39 | 0.62 | 0.43 | 0.55 | 0.61 | 0.39 | 1.00 | 0.02 | 0.47 | 0.29 | 0.04 | 0.37 | -0.01 |
| **1627** | 0.01 | 0.46 | 0.59 | -0.03 | -0.08 | -0.05 | -0.03 | 0.15 | 0.16 | 0.04 | -0.06 | 0.12 | -0.00 | 0.10 | -0.15 | -0.01 | -0.03 | 0.03 | 0.12 | 0.09 | 0.09 | 0.06 | 0.09 | 0.09 | 0.11 | 0.03 | 0.10 | -0.00 | 0.12 | 0.02 | 1.00 | 0.07 | 0.09 | 0.08 | -0.01 | 0.04 |
| **1662** | 0.07 | 0.08 | 0.07 | -0.02 | -0.04 | -0.09 | -0.05 | 0.17 | 0.05 | 0.06 | -0.00 | 0.07 | 0.01 | 0.12 | -0.14 | -0.00 | 0.05 | 0.51 | 0.59 | 0.65 | 0.39 | 0.54 | 0.44 | 0.54 | 0.43 | 0.25 | 0.50 | 0.34 | 0.22 | 0.47 | 0.07 | 1.00 | 0.36 | 0.44 | 0.46 | 0.12 |
| **1956** | 0.07 | -0.00 | 0.08 | -0.10 | 0.03 | -0.06 | 0.10 | 0.20 | 0.20 | 0.06 | 0.01 | 0.17 | 0.10 | 0.16 | -0.12 | -0.02 | -0.01 | 0.36 | 0.22 | 0.37 | 0.51 | 0.38 | 0.13 | 0.35 | 0.24 | 0.32 | 0.30 | 0.47 | 0.55 | 0.29 | 0.09 | 0.36 | 1.00 | 0.69 | 0.66 | 0.01 |
| **2116** | -0.03 | 0.18 | 0.09 | -0.08 | -0.03 | -0.05 | 0.11 | 0.18 | 0.19 | 0.04 | 0.02 | 0.14 | 0.06 | 0.14 | -0.12 | -0.05 | -0.06 | 0.49 | 0.27 | 0.45 | 0.47 | 0.42 | 0.15 | 0.42 | 0.18 | 0.24 | 0.32 | 0.18 | 0.34 | 0.04 | 0.08 | 0.44 | 0.69 | 1.00 | 0.69 | 0.12 |
| **2147** | 0.01 | -0.03 | -0.06 | -0.11 | -0.04 | -0.12 | 0.04 | 0.07 | 0.10 | -0.06 | 0.01 | 0.08 | -0.06 | 0.04 | -0.10 | -0.01 | 0.02 | 0.31 | 0.03 | 0.32 | 0.36 | 0.44 | 0.14 | 0.26 | 0.21 | 0.23 | 0.34 | 0.56 | 0.56 | 0.37 | -0.01 | 0.46 | 0.66 | 0.69 | 1.00 | 0.03 |
| **2441** | -0.08 | -0.01 | 0.08 | 0.08 | 0.09 | 0.03 | -0.01 | 0.14 | 0.06 | 0.08 | 0.10 | 0.05 | 0.07 | 0.14 | 0.04 | 0.01 | 0.03 | 0.10 | 0.09 | 0.11 | 0.01 | 0.05 | 0.05 | 0.11 | 0.07 | 0.00 | 0.15 | -0.04 | 0.02 | -0.01 | 0.04 | 0.12 | 0.01 | 0.12 | 0.03 | 1.00 |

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
- **Corr pool:** 0.82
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
- **Corr pool:** 0.47
- **Đã nộp:** có · IR ước lượng từ đường cong PnL: 0.113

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
- **Đã nộp:** có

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
- **Đã nộp:** có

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
- **Đã nộp:** có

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

## 8. set_id 423 — bsc flow legs (137) + long-z holding mix (360, ZH 1620) from 2024, holding weight x1|x2, h…

- **Nơi chạy:** BitMeta meta `af-bsc-flow-holding-3`, idea2 (select2), set 0
- **Template:** `bsc-cex-flow-0008` v1.0.2, `bsc-cex-holding-0007` v1.0.2
- **Ngày bắt đầu:** 20240101 · bar 1h
- **Tham số của set:** `{"M.window": "112", "A.in": "FS,M"}`
- **Câu mô tả (idea sentence):** From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, and short coins whose exchange inventory is high versus two months, long inventory piling onto one exchange
- **Corr pool:** 0.28
- **Đã nộp:** có

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.53 | 0.08 | 21.08 | 188.65 | 5.84 | 3.06 | 25 | 26 |
| semiOS | 3.63 | 0.19 | 46.46 | 205.6 | 9.64 | 6.14 | 32 | 32 |
| Total | 2.87 | 0.15 | 37.86 | 199.92 | 9.64 | 5.09 | 29 | 30 |

| năm | 2024 | 2025 | 2026 |
|---|---|---|---|
| sharpe | 1.53 | 4.59 | 1.72 |
| ir | 0.08 | 0.24 | 0.09 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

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
      <Node type="rolling_decay" in="M0" window="112" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <!-- holding weight x1 or x2 against the flow score -->
      <Node type="add" in="FS,M" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## 9. set_id 456 — robust_probe of idea 84 set 2: bsc flow + long-z holding on eu venues (eu-x1), ZH 1080|162…

- **Nơi chạy:** BitMeta meta `af-bsc-flow-holding-3`, idea7 (select7), set 4
- **Template:** `bsc-cex-flow-0008` v1.0.2, `bsc-cex-holding-0007` v1.0.2
- **Ngày bắt đầu:** 20240101 · bar 1h
- **Tham số của set:** `{"ZH.window": "1620", "M.window": "112"}`
- **Câu mô tả (idea sentence):** From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, and short coins whose US or EU exchange inventory is high versus two months
- **Corr pool:** 0.24
- **Đã nộp:** có

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.53 | 0.08 | 27.55 | 193.64 | 11.2 | 3.9 | 11 | 12 |
| semiOS | 2.67 | 0.14 | 56.54 | 204.86 | 17.19 | 7.56 | 13 | 15 |
| Total | 2.29 | 0.12 | 46.86 | 201.12 | 17.19 | 6.34 | 12 | 14 |

| năm | 2024 | 2025 | 2026 |
|---|---|---|---|
| sharpe | 1.53 | 3.25 | 1.91 |
| ir | 0.08 | 0.17 | 0.1 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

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
      <Node type="rolling_decay" in="M0" window="112" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <!-- holding weight x1 or x2 against the flow score -->
      <Node type="add" in="FS,M" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## 10. set_id 461 — robust_probe of idea 84 set 1: bsc flow + long-z holding on us venues (us-x2), ZH 1080|162…

- **Nơi chạy:** BitMeta meta `af-bsc-flow-holding-3`, idea8 (select8), set 0
- **Template:** `bsc-cex-flow-0008` v1.0.2, `bsc-cex-holding-0007` v1.0.2
- **Ngày bắt đầu:** 20240101 · bar 1h
- **Tham số của set:** `{"ZH.window": "1080", "M.window": "75"}`
- **Câu mô tả (idea sentence):** From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, and short coins whose US or EU exchange inventory is high versus two months
- **Corr pool:** 0.21
- **Đã nộp:** có

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 0.96 | 0.05 | 15.47 | 162.39 | 8.26 | 2.61 | 23 | 23 |
| semiOS | 3.25 | 0.17 | 52.26 | 162.94 | 7.73 | 8.85 | 23 | 23 |
| Total | 2.48 | 0.13 | 39.86 | 162.74 | 8.26 | 6.75 | 23 | 23 |

| năm | 2024 | 2025 | 2026 |
|---|---|---|---|
| sharpe | 0.96 | 3.25 | 3.63 |
| ir | 0.05 | 0.17 | 0.19 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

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
      <Node type="add" in="FH,RC" out="M1"/>
      <Node type="add" in="M1,RT" out="M0"/>
      <Node type="rolling_decay" in="M0" window="75" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <!-- holding weight x1 or x2 against the flow score -->
      <Node type="add" in="FS,M2" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## 11. set_id 483 — robust_probe of idea 88 set 2: bsc size+breadth flow legs + long-z holding on us venues, Z…

- **Nơi chạy:** BitMeta meta `af-bsc-flow-holding-3`, idea11 (select11), set 1
- **Template:** `bsc-cex-flow-0008` v1.0.2, `bsc-cex-holding-0007` v1.0.2
- **Ngày bắt đầu:** 20240101 · bar 1h
- **Tham số của set:** `{"ZH.window": "1080", "M.window": "112"}`
- **Câu mô tả (idea sentence):** From 2024, short bsc coins whose daily exchange flow is net deposits with broad depositing wallets, and coins whose exchange inventory is high versus two months
- **Corr pool:** 0.27
- **Đã nộp:** chưa

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.53 | 0.08 | 19.51 | 66.49 | 8.21 | 8.04 | 25 | 24 |
| semiOS | 2.67 | 0.14 | 42.06 | 60.54 | 6.07 | 19.26 | 25 | 26 |
| Total | 2.1 | 0.11 | 34.22 | 62.51 | 8.21 | 15.38 | 25 | 25 |

| năm | 2024 | 2025 | 2026 |
|---|---|---|---|
| sharpe | 1.34 | 2.48 | 3.06 |
| ir | 0.07 | 0.13 | 0.16 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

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
    <Node type="add" in="FH,RC" out="M1"/>
    <Node type="add" in="M1,RT" out="M0"/>
    <Node type="rolling_decay" in="M0" window="112" out="M"/>
    <Node type="add" in="M,M" out="M2"/>
    <Node type="add" in="FS,M" out="A"/>
    <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
    <Node type="csznormalize" in="Au" out="alpha"/>
  </Nodes>
</Mnp>
</Combo>
```

## 12. set_id 543 — robust_probe of idea 98 set 3: bsc flow legs + z(share of inventory on eu venues) unflippe…

- **Nơi chạy:** BitMeta meta `af-bsc-flow-holding-3`, idea14 (select14), set 6
- **Template:** `bsc-cex-flow-0008` v1.0.2, `bsc-cex-holding-0007` v1.0.2
- **Ngày bắt đầu:** 20240101 · bar 1h
- **Tham số của set:** `{"ZH.window": "2400", "M.window": "75"}`
- **Câu mô tả (idea sentence):** From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, and long coins whose inventory share on EU exchanges rose over two months
- **Corr pool:** 0.23
- **Đã nộp:** chưa

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.1 | 0.11 | 33.25 | 197.94 | 6.81 | 4.6 | 14 | 14 |
| semiOS | 2.1 | 0.11 | 46.95 | 206.88 | 8.84 | 6.27 | 18 | 19 |
| Total | 2.1 | 0.11 | 42.43 | 203.85 | 8.84 | 5.72 | 16 | 17 |

| năm | 2024 | 2025 | 2026 |
|---|---|---|---|
| sharpe | 2.1 | 1.72 | 3.06 |
| ir | 0.11 | 0.09 | 0.16 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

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
      <Node type="rolling_zscore" in="H" window="2400" out="ZH"/>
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
      <Node type="rolling_decay" in="M0" window="75" out="M"/>
      <Node type="add" in="M,M" out="M2"/>
      <!-- holding weight x1 or x2 against the flow score -->
      <Node type="add" in="FS,M" out="A"/>
      <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
      <Node type="csznormalize" in="Au" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## 13. set_id 618 — robust_probe of idea 109 set 2

- **Nơi chạy:** BitMeta meta `af-bsc-cex-holding-2`, idea6 (select6), set 1
- **Template:** `bsc-cex-holding-0007` v1.0.2
- **Ngày bắt đầu:** 20240101 · bar 1h
- **Tham số của set:** `{"ZHo.window": "720", "D.window": "168"}`
- **Câu mô tả (idea sentence):** From 2024, long bsc coins held by more exchange wallets on fewer exchanges over two months, with inventory piling onto one wallet and one exchange
- **Corr pool:** 0.24
- **Đã nộp:** có

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.67 | 0.14 | 31.39 | 34.03 | 4.67 | 25.27 | 25 | 26 |
| semiOS | 1.91 | 0.1 | 29.6 | 35.09 | 7.64 | 23.08 | 24 | 23 |
| Total | 2.1 | 0.11 | 30.17 | 34.73 | 7.64 | 23.8 | 24 | 24 |

| năm | 2024 | 2025 | 2026 |
|---|---|---|---|
| sharpe | 2.67 | 1.91 | 2.1 |
| ir | 0.14 | 0.1 | 0.11 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
        <!-- exchange wallets holding the coin, number of exchanges listing it, largest wallet share: long windows -->
        <Node type="load_template_data" name="bsc.cex.holders" exchange="all" class="hot" out="Ho"/>
        <Node type="load_template_data" name="bsc.cex.venues" exchange="all" class="all" out="Ve"/>
        <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
        <Node type="rolling_zscore" in="Ho" window="720" out="ZHo"/>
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
        <Node type="rolling_decay" in="A4" window="168" out="D"/>
        <Node type="universe" in="D" universeId="MinCap20MVol2M_NF10" out="Du"/>
        <Node type="csznormalize" in="Du" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## 14. set_id 644 — bsc flow legs (137) + hot-holders mix (618), holders weight 1.5x flow, holders decay 168|2…

- **Nơi chạy:** BitMeta meta `af-bsc-flow-holding-4`, idea6 (select6), set 0
- **Template:** `bsc-cex-flow-0008` v1.0.2, `bsc-cex-holding-0007` v1.0.2
- **Ngày bắt đầu:** 20240101 · bar 1h
- **Tham số của set:** `{"M.window": "168"}`
- **Câu mô tả (idea sentence):** From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, long coins held by more hot exchange wallets on fewer exchanges
- **Corr pool:** 0.34
- **Đã nộp:** chưa

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.15 | 0.06 | 14.28 | 180.79 | 8.94 | 2.16 | 23 | 23 |
| semiOS | 3.25 | 0.17 | 47.15 | 178.9 | 9.45 | 7.13 | 22 | 22 |
| Total | 2.67 | 0.14 | 36.18 | 179.5 | 9.45 | 5.47 | 22 | 22 |

| năm | 2024 | 2025 | 2026 |
|---|---|---|---|
| sharpe | 1.15 | 4.2 | 1.34 |
| ir | 0.06 | 0.22 | 0.07 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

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
        <Node type="rolling_decay" in="Ah4" window="168" out="M"/>
        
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

## 15. set_id 648 — sweep of idea 114 set 2: holders on "other" wallets (618 recipe), ZHo 720|1080|1620 x D 11…

- **Nơi chạy:** BitMeta meta `af-bsc-cex-holding-2`, idea10 (select10), set 2
- **Template:** `bsc-cex-holding-0007` v1.0.2
- **Ngày bắt đầu:** 20240101 · bar 1h
- **Tham số của set:** `{"ZHo.window": "720", "D.window": "252"}`
- **Câu mô tả (idea sentence):** From 2024, long bsc coins held by more non-hot exchange wallets on fewer exchanges over one to two months, with inventory piling onto one wallet and exchange
- **Corr pool:** 0.35
- **Đã nộp:** có

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 0.57 | 0.03 | 6.84 | 33.33 | 7.62 | 5.62 | 19 | 20 |
| semiOS | 3.06 | 0.16 | 70.09 | 33.89 | 5.63 | 56.12 | 16 | 16 |
| Total | 2.29 | 0.12 | 48.94 | 33.69 | 7.62 | 39.23 | 17 | 17 |

| năm | 2024 | 2025 | 2026 |
|---|---|---|---|
| sharpe | 0.57 | 3.25 | 2.87 |
| ir | 0.03 | 0.17 | 0.15 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
        <!-- exchange wallets holding the coin, number of exchanges listing it, largest wallet share: long windows -->
        <Node type="load_template_data" name="bsc.cex.holders" exchange="all" class="other" out="Ho"/>
        <Node type="load_template_data" name="bsc.cex.venues" exchange="all" class="all" out="Ve"/>
        <Node type="load_template_data" name="bsc.cex.top_share" exchange="all" class="all" out="T"/>
        <Node type="rolling_zscore" in="Ho" window="720" out="ZHo"/>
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
        <Node type="rolling_decay" in="A4" window="252" out="D"/>
        <Node type="universe" in="D" universeId="MinCap20MVol2M_NF10" out="Du"/>
        <Node type="csznormalize" in="Du" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## 16. set_id 662 — robust_probe of idea 120 set 1: ZHo 480|720|1080 x holders decay 168|252|336, weight FS,M2

- **Nơi chạy:** BitMeta meta `af-bsc-flow-holding-4`, idea10 (select10), set 1
- **Template:** `bsc-cex-flow-0008` v1.0.2, `bsc-cex-holding-0007` v1.0.2
- **Ngày bắt đầu:** 20240101 · bar 1h
- **Tham số của set:** `{"ZHo.window": "480", "M.window": "252"}`
- **Câu mô tả (idea sentence):** From 2024, short bsc coins with broad hot-wallet deposits and venue shuffling, long coins held by more non-hot exchange wallets on fewer exchanges
- **Corr pool:** 0.20
- **Đã nộp:** có

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 0.38 | 0.02 | 6.41 | 171.26 | 13.06 | 1.03 | 14 | 14 |
| semiOS | 3.44 | 0.18 | 69.21 | 165.82 | 13.85 | 11.4 | 11 | 11 |
| Total | 2.67 | 0.14 | 48.33 | 167.6 | 13.85 | 7.95 | 12 | 12 |

| năm | 2024 | 2025 | 2026 |
|---|---|---|---|
| sharpe | 0.38 | 4.2 | 2.48 |
| ir | 0.02 | 0.22 | 0.13 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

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
        <Node type="rolling_zscore" in="Hh" window="480" out="ZHo"/>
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
        <Node type="rolling_decay" in="Ah4" window="252" out="M"/>
        
            <Node type="add" in="M,M" out="M2"/>
        <Node type="add" in="FS,M2" out="A"/>
        <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
        <Node type="csznormalize" in="Au" out="alpha"/>
      </Nodes>
    </Mnp>
  </Combo>
```

## 17. set_id 671 — robust_probe of idea 121 set 0: ZHo 480|720|1080 x holders decay 168|252|336, weight FS,M

- **Nơi chạy:** BitMeta meta `af-bsc-flow-holding-4`, idea11 (select11), set 1
- **Template:** `bsc-cex-flow-0008` v1.0.2, `bsc-cex-holding-0007` v1.0.2
- **Ngày bắt đầu:** 20240101 · bar 1h
- **Tham số của set:** `{"ZHo.window": "480", "M.window": "252"}`
- **Câu mô tả (idea sentence):** From 2024, short bsc coins whose daily exchange flow is net deposits with broad depositing wallets, long coins held by more non-hot exchange wallets on fewer exchanges
- **Corr pool:** 0.29
- **Đã nộp:** có

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 0.57 | 0.03 | 8.91 | 72.69 | 9.2 | 3.36 | 15 | 15 |
| semiOS | 3.44 | 0.18 | 68.5 | 75.56 | 8.67 | 24.8 | 11 | 12 |
| Total | 2.67 | 0.14 | 48.49 | 74.57 | 9.2 | 17.6 | 12 | 13 |

| năm | 2024 | 2025 | 2026 |
|---|---|---|---|
| sharpe | 0.57 | 3.82 | 2.67 |
| ir | 0.03 | 0.2 | 0.14 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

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
        <Node type="rolling_zscore" in="Hh" window="480" out="ZHo"/>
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
        <Node type="rolling_decay" in="Ah4" window="252" out="M"/>
        
            <Node type="add" in="M,M" out="M2"/>
        <Node type="add" in="FS,M" out="A"/>
        <Node type="universe" in="A" universeId="MinCap20MVol2M_NF10" out="Au"/>
        <Node type="csznormalize" in="Au" out="alpha"/>
      </Nodes>
    </Mnp>
  </Combo>
```

## 18. set_id 918 — eth fast net deposit share on hot exchange wallets only + hot breadth 6h, short

- **Nơi chạy:** BitMeta meta `af-eth-cex-flow-5`, idea2 (select2), set 0
- **Template:** `ethereum-cex-flow-0003` v1.0.5
- **Ngày bắt đầu:** mặc định của template · bar 1h
- **Tham số của set:** `{"N.scope": "wallet", "rn.window": "2", "d.window": "16"}`
- **Câu mô tả (idea sentence):** Coins that hot exchange wallets on ethereum take in on balance over a few hours, received by more hot wallets than send them, are about to be sold; short them, long the coins being withdrawn.
- **Corr pool:** 0.47
- **Đã nộp:** có · IR ước lượng từ đường cong PnL: 0.264

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.25 | 0.17 | 67.09 | 524.25 | 14.61 | 3.56 | 24 | 24 |
| semiOS | 6.88 | 0.36 | 51.96 | 494.64 | 6.68 | 2.92 | 52 | 49 |
| Total | 3.63 | 0.19 | 62.04 | 514.39 | 14.61 | 3.34 | 33 | 33 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 1.72 | 3.44 | 6.5 | 4.2 | 9.36 | 1.72 |
| ir | 0.09 | 0.18 | 0.34 | 0.22 | 0.49 | 0.09 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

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
      <Node type="rolling_decay" in="r" window="16" out="d"/>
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

## 19. set_id 1020 — eth largest-deposit share x2 + hot breadth 6h + exchange inventory z, short (no net-share …

- **Nơi chạy:** BitMeta meta `af-eth-flow-holding-3`, idea2 (select2), set 1
- **Template:** `ethereum-cex-flow-0003` v1.0.5, `ethereum-cex-holding-0002` v1.0.5
- **Ngày bắt đầu:** mặc định của template · bar 1h
- **Tham số của set:** `{"Ly.window": "8", "ZHh.window": "720"}`
- **Câu mô tả (idea sentence):** A coin whose largest moves into ethereum exchanges outweigh its largest withdrawals, received by more hot wallets while exchange inventory builds, is being lined up for sale; short it, long the rest.
- **Corr pool:** 0.50
- **Đã nộp:** có

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.63 | 0.19 | 75.44 | 680.4 | 14.21 | 3.07 | 26 | 26 |
| semiOS | 6.11 | 0.32 | 53.12 | 646.26 | 9.51 | 2.26 | 53 | 53 |
| Total | 4.01 | 0.21 | 67.98 | 669.01 | 14.21 | 2.8 | 35 | 35 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 2.1 | 3.44 | 6.11 | 6.11 | 8.6 | 2.29 |
| ir | 0.11 | 0.18 | 0.32 | 0.32 | 0.45 | 0.12 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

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
      <Node type="rolling_decay" in="Lr" window="8" out="Ly"/>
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
        <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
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

## 20. set_id 1085 — eth third family (set 1076, pnl corr 0.68 with 918) with a faster Binance deposits leg, fo…

- **Nơi chạy:** BitMeta meta `af-eth-flow-holding-5`, idea11 (select11), set 0
- **Template:** `ethereum-cex-flow-0003` v1.0.5, `ethereum-cex-holding-0002` v1.0.5
- **Ngày bắt đầu:** mặc định của template · bar 1h
- **Tham số của set:** `{"rfb.window": "1", "db.window": "6"}`
- **Câu mô tả (idea sentence):** Coins pulled out of ethereum exchanges by many venues, deposited to Korean exchanges where retail buys them, while total exchange inventory falls, are in demand; long them, short the rest.
- **Corr pool:** 0.49
- **Đã nộp:** có

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 4.39 | 0.23 | 86.78 | 544.19 | 9.0 | 4.38 | 26 | 26 |
| semiOS | 6.5 | 0.34 | 49.06 | 506.79 | 9.99 | 2.66 | 55 | 54 |
| Total | 4.59 | 0.24 | 74.27 | 531.74 | 9.99 | 3.8 | 36 | 36 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 3.63 | 4.2 | 7.07 | 4.78 | 8.98 | 1.72 |
| ir | 0.19 | 0.22 | 0.37 | 0.25 | 0.47 | 0.09 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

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
        <Node type="rolling_sum" in="Fb" window="1" out="rfb"/>
        <Node type="div" in="rfb,rg" out="rb"/>
        <Node type="rolling_decay" in="rb" window="6" out="db"/>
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

## 21. set_id 1122 — eth Binance-only deposits mix (set 1098) + slow exchange-inventory leg to clear sharpe x m…

- **Nơi chạy:** BitMeta meta `af-eth-flow-holding-6`, idea2 (select2), set 1
- **Template:** `ethereum-cex-flow-0003` v1.0.5, `ethereum-cex-holding-0002` v1.0.5
- **Ngày bắt đầu:** mặc định của template · bar 1h
- **Tham số của set:** `{"Ly.window": "8", "s.in": "s3,RH2"}`
- **Câu mô tả (idea sentence):** Coins sent to Binance in the last hour, in its largest single moves, while exchange inventory builds against its month, are about to be sold; short them, long the coins leaving exchanges.
- **Corr pool:** 0.48
- **Đã nộp:** có

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.82 | 0.2 | 75.21 | 833.03 | 17.37 | 2.5 | 23 | 23 |
| semiOS | 10.32 | 0.54 | 90.5 | 785.86 | 3.51 | 3.14 | 44 | 45 |
| Total | 4.78 | 0.25 | 80.34 | 817.33 | 17.37 | 2.72 | 30 | 30 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 1.53 | 4.2 | 6.5 | 5.73 | 12.42 | 5.92 |
| ir | 0.08 | 0.22 | 0.34 | 0.3 | 0.65 | 0.31 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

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
      <Node type="rolling_decay" in="Lr" window="8" out="Ly"/>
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
        <Node type="add" in="s3,RH2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## 22. set_id 1166 — eth Binance share of inventory rising (fast) x2 + exchange inventory z (x1|x2), short

- **Nơi chạy:** BitMeta meta `af-eth-cex-holding-2`, idea4 (select4), set 1
- **Template:** `ethereum-cex-holding-0002` v1.0.5
- **Ngày bắt đầu:** mặc định của template · bar 1h
- **Tham số của set:** `{"dl.window": "2", "s.in": "R2,RH2"}`
- **Câu mô tả (idea sentence):** A coin whose exchange inventory is moving onto Binance within hours while total exchange inventory builds against its month is being put up for sale; short it, long the coins leaving exchanges.
- **Corr pool:** 0.50
- **Đã nộp:** có · IR ước lượng từ đường cong PnL: 0.271

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.06 | 0.16 | 58.44 | 570.2 | 30.71 | 2.84 | 32 | 32 |
| semiOS | 8.41 | 0.44 | 56.43 | 553.46 | 3.63 | 2.86 | 67 | 68 |
| Total | 3.63 | 0.19 | 57.84 | 564.63 | 30.71 | 2.85 | 44 | 44 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 1.34 | 4.78 | 5.73 | 3.44 | 11.27 | 2.67 |
| ir | 0.07 | 0.25 | 0.3 | 0.18 | 0.59 | 0.14 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.share" exchange="binance" class="all" out="Sb"/>
      <Node type="rolling_delta" in="Sb" window="2" out="dl"/>
      <Node type="rolling_decay" in="dl" window="12" out="d"/>
      <Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
      <Node type="csrank" in="du" out="R"/>
      <Node type="add" in="R,R" out="R2"/>
      <Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="all" class="all" out="Hh"/>
      <Node type="rolling_zscore" in="Hh" window="720" out="ZHh"/>
      <Node type="universe" in="ZHh" universeId="MinCap20MVol2M_NF10" out="UHh"/>
      <Node type="csrank" in="UHh" out="RHh"/>
      <Node type="add" in="RHh,RHh" out="RH2"/>
      <Node type="add" in="R2,RH2" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## 23. set_id 1230 — sweep of idea 213 set 1

- **Nơi chạy:** BitMeta meta `af-eth-cex-holding-3`, idea10 (select10), set 0
- **Template:** `ethereum-cex-holding-0002` v1.0.5
- **Ngày bắt đầu:** mặc định của template · bar 1h
- **Tham số của set:** `{"dT.window": "3", "d.window": "8"}`
- **Câu mô tả (idea sentence):** When an exchange's largest wallet quickly hands part of a coin's inventory to its other wallets, the coin is being spread out for sale; short it while exchange inventory builds, long the coins being consolidated.
- **Corr pool:** 0.43
- **Đã nộp:** có · IR ước lượng từ đường cong PnL: 0.249

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.06 | 0.16 | 61.62 | 602.46 | 22.1 | 2.82 | 32 | 31 |
| semiOS | 7.26 | 0.38 | 56.82 | 568.58 | 2.73 | 2.76 | 68 | 67 |
| Total | 3.63 | 0.19 | 60.1 | 591.17 | 22.1 | 2.81 | 44 | 43 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 1.53 | 4.01 | 5.54 | 4.59 | 9.74 | 3.25 |
| ir | 0.08 | 0.21 | 0.29 | 0.24 | 0.51 | 0.17 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="offshore" class="all" out="T"/>
      <Node type="rolling_delta" in="T" window="3" out="dT"/>
      <Node type="rolling_decay" in="dT" window="8" out="d"/>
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

## 24. set_id 1240 — near pass 1221 (pool corr 0.52) with a heavier or slower inventory leg (z 720|1080, x1|x2)…

- **Nơi chạy:** BitMeta meta `af-eth-flow-holding-8`, idea3 (select3), set 1
- **Template:** `ethereum-cex-holding-0002` v1.0.5, `ethereum-cex-flow-0003` v1.0.5
- **Ngày bắt đầu:** mặc định của template · bar 1h
- **Tham số của set:** `{"Phy.window": "72", "ZHh.window": "720", "s.in": "RN2,PBH2"}`
- **Câu mô tả (idea sentence):** When Binance's largest wallet quickly hands part of a coin's exchange inventory to other wallets while more hot wallets take the coin in than send it, it is being readied for sale; short it, long the opposite.
- **Corr pool:** 0.47
- **Đã nộp:** có

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.06 | 0.16 | 69.84 | 453.61 | 31.65 | 4.19 | 25 | 24 |
| semiOS | 9.17 | 0.48 | 70.24 | 410.89 | 3.64 | 4.7 | 50 | 49 |
| Total | 3.82 | 0.2 | 69.99 | 439.37 | 31.65 | 4.36 | 33 | 33 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 2.29 | 5.16 | 6.5 | 1.91 | 11.85 | 3.82 |
| ir | 0.12 | 0.27 | 0.34 | 0.1 | 0.62 | 0.2 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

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
      <Node type="rolling_decay" in="Phr" window="72" out="Phy"/>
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

## 25. set_id 1406 — near pass 1392 (hot-wallet inventory, pool corr 0.504) with the Binance top-share leg at x…

- **Nơi chạy:** BitMeta meta `af-eth-cex-holding-3`, idea26 (select26), set 3
- **Template:** `ethereum-cex-holding-0002` v1.0.5
- **Ngày bắt đầu:** mặc định của template · bar 1h
- **Tham số của set:** `{"dTo.window": "4", "s.in": "Ro2,CGH"}`
- **Câu mô tả (idea sentence):** When Binance's largest wallets hand part of a coin's inventory to trading wallets while the coin's inventory on its hot exchange wallets builds against its month, it is being readied for sale; short it, long the coins leaving.
- **Corr pool:** 0.48
- **Đã nộp:** có

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.06 | 0.16 | 53.81 | 501.04 | 21.3 | 3.0 | 29 | 28 |
| semiOS | 9.36 | 0.49 | 73.58 | 481.6 | 2.38 | 4.21 | 54 | 55 |
| Total | 3.82 | 0.2 | 60.39 | 494.55 | 21.3 | 3.4 | 37 | 37 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 0.76 | 4.01 | 5.73 | 3.63 | 11.46 | 5.35 |
| ir | 0.04 | 0.21 | 0.3 | 0.19 | 0.6 | 0.28 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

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
      <Node type="add" in="Ro2,CGH" out="s"/>
      <Node type="flip" in="s" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## 26. set_id 1421 — robustness probe of idea 240 set 1 (offshore top share x2 + cold + other-wallet inventory …

- **Nơi chạy:** BitMeta meta `af-eth-cex-holding-3`, idea30 (select30), set 0
- **Template:** `ethereum-cex-holding-0002` v1.0.5
- **Ngày bắt đầu:** mặc định của template · bar 1h
- **Tham số của set:** `{"dTo.window": "2", "ZHoth.window": "720"}`
- **Câu mô tả (idea sentence):** When the largest offshore exchange wallets hand part of a coin's inventory to trading wallets while the coin's inventory on exchanges' other wallets builds against its recent months, it is being readied for sale; short it, long the coins leaving.
- **Corr pool:** 0.41
- **Đã nộp:** có · IR ước lượng từ đường cong PnL: 0.249

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.25 | 0.17 | 64.54 | 682.29 | 17.83 | 2.6 | 28 | 28 |
| semiOS | 7.26 | 0.38 | 58.64 | 639.38 | 5.19 | 2.52 | 53 | 53 |
| Total | 3.63 | 0.19 | 62.65 | 667.97 | 17.83 | 2.57 | 36 | 36 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 1.91 | 4.39 | 6.3 | 3.25 | 9.36 | 3.82 |
| ir | 0.1 | 0.23 | 0.33 | 0.17 | 0.49 | 0.2 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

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

## 27. set_id 1491 — set 1479 fine-tuned to loosen its ties with 1421/1230 (0.72/0.70), top share offshore|bina…

- **Nơi chạy:** BitMeta meta `af-eth-flow-holding-8`, idea18 (select18), set 5
- **Template:** `ethereum-cex-holding-0002` v1.0.5, `ethereum-cex-flow-0003` v1.0.5
- **Ngày bắt đầu:** mặc định của template · bar 1h
- **Tham số của set:** `{"To.exchange": "binance", "ZHoth.window": "720", "dk.window": "48"}`
- **Câu mô tả (idea sentence):** When the largest offshore exchange wallets hand part of a coin's inventory to trading wallets while its exchange inventory builds and fresh coins reach selling venues, it is being readied for sale; short it, long the coins Korean buyers deposit.
- **Corr pool:** 0.45
- **Đã nộp:** có

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.44 | 0.18 | 70.83 | 451.21 | 22.86 | 4.24 | 27 | 27 |
| semiOS | 8.22 | 0.43 | 55.14 | 446.7 | 4.23 | 3.44 | 51 | 51 |
| Total | 4.01 | 0.21 | 65.66 | 449.7 | 22.86 | 3.98 | 35 | 35 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 3.25 | 4.78 | 6.3 | 2.1 | 11.08 | 2.67 |
| ir | 0.17 | 0.25 | 0.33 | 0.11 | 0.58 | 0.14 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.top_share" exchange="binance" class="all" out="To"/>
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
      <Node type="rolling_decay" in="rk" window="48" out="dk"/>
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

## 28. set_id 1577 — robust_probe of idea 261 set 2

- **Nơi chạy:** BitMeta meta `af-eth-flow-holding-c7`, idea3 (select3), set 0
- **Template:** `ethereum-cex-flow-0003` v1.0.5
- **Ngày bắt đầu:** mặc định của template · bar 1h
- **Tham số của set:** `{"rg.window": "16", "db.window": "4"}`
- **Câu mô tả (idea sentence):** Ethereum tokens flowing into custodians and onto Binance within hours, while custodian stock of the token sits high against its month, are being staged for block sales; short them and long the tokens custodians are drawing down.
- **Corr pool:** 0.38
- **Đã nộp:** có

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.25 | 0.17 | 68.95 | 861.77 | 11.69 | 2.16 | 30 | 30 |
| semiOS | 9.55 | 0.5 | 78.78 | 717.97 | 1.65 | 3.0 | 62 | 63 |
| Total | 4.01 | 0.21 | 72.26 | 813.8 | 11.69 | 2.44 | 40 | 41 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 2.87 | 4.01 | 4.39 | 4.2 | 9.36 | 10.13 |
| ir | 0.15 | 0.21 | 0.23 | 0.22 | 0.49 | 0.53 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="16" out="rg"/>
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
      <Node type="rolling_decay" in="rb" window="4" out="db"/>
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

## 29. set_id 1605 — sweep of idea 261 set 3

- **Nơi chạy:** BitMeta meta `af-eth-flow-holding-c7`, idea5 (select5), set 2
- **Template:** `ethereum-cex-flow-0003` v1.0.5
- **Ngày bắt đầu:** mặc định của template · bar 1h
- **Tham số của set:** `{"rg.window": "16", "db.window": "9"}`
- **Câu mô tả (idea sentence):** Ethereum tokens flowing into custodians and onto Binance within hours, while custodian stock of the token sits high against its month, are being staged for block sales; short them and long the tokens custodians are drawing down.
- **Corr pool:** 0.28
- **Đã nộp:** chưa · IR ước lượng từ đường cong PnL: 0.260

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.06 | 0.16 | 63.13 | 695.76 | 8.49 | 2.48 | 22 | 24 |
| semiOS | 7.64 | 0.4 | 66.28 | 576.6 | 2.2 | 3.16 | 50 | 56 |
| Total | 3.63 | 0.19 | 64.18 | 656.03 | 8.49 | 2.7 | 31 | 35 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 2.67 | 3.06 | 4.2 | 3.63 | 8.41 | 5.92 |
| ir | 0.14 | 0.16 | 0.22 | 0.19 | 0.44 | 0.31 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="16" out="rg"/>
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
      <Node type="rolling_decay" in="rb" window="9" out="db"/>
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

## 30. set_id 1620 — eth custody deposits x2 + inventory z720 (from 1577) with a different fast leg in place of…

- **Nơi chạy:** BitMeta meta `af-eth-flow-holding-c7`, idea6 (select6), set 0
- **Template:** `ethereum-cex-flow-0003` v1.0.5, `ethereum-cex-holding-0002` v1.0.5
- **Ngày bắt đầu:** mặc định của template · bar 1h
- **Tham số của set:** `{"rfc.window": "24", "s1.in": "Ic2,X1"}`
- **Câu mô tả (idea sentence):** Ethereum tokens flowing into custodians while the largest Binance wallet hands coins to trading wallets or Binance gathers more of the exchange stock are being staged for sale; short them, long the tokens custodians release.
- **Corr pool:** 0.48
- **Đã nộp:** có

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.44 | 0.18 | 76.61 | 638.32 | 19.85 | 3.24 | 30 | 29 |
| semiOS | 10.13 | 0.53 | 79.64 | 584.77 | 2.11 | 3.75 | 63 | 59 |
| Total | 4.01 | 0.21 | 77.59 | 620.45 | 19.85 | 3.41 | 41 | 39 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 3.06 | 4.2 | 5.92 | 3.06 | 11.65 | 6.69 |
| ir | 0.16 | 0.22 | 0.31 | 0.16 | 0.61 | 0.35 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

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

## 31. set_id 1627 — set 1559 (bsc 137 flow legs + fast Binance deposits x2 + holding mix, 0.70-0.71 with 137) …

- **Nơi chạy:** BitMeta meta `af-bsc-flow-holding-c7`, idea6 (select6), set 1
- **Template:** `bsc-cex-flow-0008` v1.0.2, `bsc-cex-holding-0007` v1.0.2
- **Ngày bắt đầu:** mặc định của template · bar 1h
- **Tham số của set:** `{"sf.in": "s2,Phk", "db.window": "8", "s.in": "s0,Ic2"}`
- **Câu mô tả (idea sentence):** Bsc coins whose deposits spread over many hot wallets and venues while a burst of fresh coins lands on Binance within hours are being prepared for sale; short them and long the coins that leave exchanges quietly.
- **Corr pool:** 0.25
- **Đã nộp:** có

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 1.53 | 0.08 | 32.11 | 387.67 | 16.4 | 2.28 | 17 | 17 |
| semiOS | 4.78 | 0.25 | 72.94 | 389.17 | 6.53 | 5.2 | 30 | 33 |
| Total | 2.48 | 0.13 | 45.63 | 388.16 | 16.4 | 3.25 | 21 | 23 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 3.63 | 0.96 | 1.91 | -0.19 | 4.59 | 5.54 |
| ir | 0.19 | 0.05 | 0.1 | -0.01 | 0.24 | 0.29 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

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
      <Node type="rolling_decay" in="rb" window="8" out="db"/>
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
      <Node type="add" in="s0,Ic2" out="s"/>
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

## 32. set_id 1662 — set 1651 (eth custody deposits x2 + 6h hot-wallet breadth x2 + all-venue inventory z720, I…

- **Nơi chạy:** BitMeta meta `af-eth-flow-holding-c7`, idea10 (select10), set 1
- **Template:** `ethereum-cex-flow-0003` v1.0.5, `ethereum-cex-holding-0002` v1.0.5
- **Ngày bắt đầu:** mặc định của template · bar 1h
- **Tham số của set:** `{"Phy.window": "12", "s1.in": "s0,RS"}`
- **Câu mô tả (idea sentence):** Ethereum tokens flowing into custodians while many exchange hot wallets receive them within hours and Binance gathers more of the exchange stock are being staged for sale; short them, long the tokens Korean buyers deposit and custodians release.
- **Corr pool:** 0.40
- **Đã nộp:** có

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.44 | 0.18 | 82.16 | 523.22 | 18.39 | 4.29 | 26 | 28 |
| semiOS | 7.64 | 0.4 | 57.66 | 539.27 | 5.49 | 2.95 | 54 | 59 |
| Total | 3.82 | 0.2 | 74.02 | 528.55 | 18.39 | 3.85 | 36 | 38 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 4.59 | 3.44 | 5.73 | 2.48 | 10.13 | 3.44 |
| ir | 0.24 | 0.18 | 0.3 | 0.13 | 0.53 | 0.18 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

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
      <Node type="rolling_decay" in="Phr" window="12" out="Phy"/>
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
      <Node type="add" in="s0,RS" out="s1"/>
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

## 33. set_id 1956 — set 1940 (concentration + block-out + breadth + Binance x1 + funds movers x2 filled, IR 0.…

- **Nơi chạy:** BitMeta meta `af-eth-mix-c8`, idea6 (select6), set 3
- **Template:** `ethereum-cex-flow-0003` v1.0.5, `ethereum-cex-holding-0002` v1.0.5, `ethereum-funds-0017` v1.0.0
- **Ngày bắt đầu:** mặc định của template · bar 1h
- **Tham số của set:** `{"md.window": "24", "mt.window": "24", "s.in": "s4c0,RF3"}`
- **Câu mô tả (idea sentence):** When an ethereum token's exchange stock gathers onto a single offshore venue within hours, custodians release it in large blocks, fresh deposits hit Binance and funds on balance stop sending it out, it is being lined up for sale; short those tokens and long the ones funds are releasing.
- **Corr pool:** 0.47
- **Đã nộp:** có · IR ước lượng từ đường cong PnL: 0.241

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.06 | 0.16 | 66.64 | 698.12 | 32.5 | 2.63 | 30 | 28 |
| semiOS | 9.17 | 0.48 | 69.14 | 667.21 | 2.51 | 2.85 | 63 | 60 |
| Total | 3.63 | 0.19 | 67.46 | 687.83 | 32.5 | 2.7 | 41 | 39 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 1.53 | 5.35 | 5.54 | 3.25 | 10.32 | 6.5 |
| ir | 0.08 | 0.28 | 0.29 | 0.17 | 0.54 | 0.34 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.concentration" exchange="offshore" class="all" out="C"/>
      <Node type="rolling_delta" in="C" window="2" out="dC"/>
      <Node type="rolling_decay" in="dC" window="12" out="d"/>
      <Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
      <Node type="csrank" in="du" out="R"/>
      <Node type="add" in="R,R" out="R2"/>
      <Node type="add" in="R2,R" out="R3"/>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="rolling_sum" in="G" window="16" out="rg16"/>
      <Node type="load_template_data" name="eth.cex.largest" side="out" unit="shares" exchange="custody" class="all" out="Lc"/>
      <Node type="rolling_sum" in="Lc" window="24" out="rlc"/>
      <Node type="div" in="rlc,rg" out="lcr"/>
      <Node type="rolling_decay" in="lcr" window="48" out="lcd"/>
      <Node type="universe" in="lcd" universeId="MinCap20MVol2M_NF10" out="lcu"/>
      <Node type="csrank" in="lcu" out="RL"/>
      <Node type="add" in="RL,RL" out="RL2"/>
<Node type="add" in="R2,RL" out="s2"/>
      <Node type="load_template_data" name="eth.cex.exchanges" side="in" class="all" out="Ei"/>
      <Node type="load_template_data" name="eth.cex.exchanges" side="out" class="all" out="Eo"/>
      <Node type="flip" in="Eo" out="En"/>
      <Node type="add" in="Ei,En" out="Ed"/>
      <Node type="add" in="Ei,Eo" out="Et"/>
      <Node type="rolling_sum" in="Ed" window="6" out="sd"/>
      <Node type="rolling_sum" in="Et" window="24" out="st"/>
      <Node type="div" in="sd,st" out="er"/>
      <Node type="rolling_decay" in="er" window="12" out="ed"/>
      <Node type="universe" in="ed" universeId="MinCap20MVol2M_NF10" out="eu"/>
      <Node type="csrank" in="eu" out="RE"/>
      <Node type="add" in="s2,RE" out="s3"/>
      <Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
      <Node type="rolling_sum" in="Fb" window="1" out="rfb"/>
      <Node type="div" in="rfb,rg16" out="rb"/>
      <Node type="rolling_decay" in="rb" window="6" out="db"/>
      <Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
      <Node type="csrank" in="ub" out="Ib"/>
<Node type="add" in="Ib,Ib" out="Ib2"/>
      <Node type="load_template_data" name="eth.cex.share" exchange="binance" class="all" out="Sb"/>
      <Node type="rolling_delta" in="Sb" window="2" out="dSb"/>
      <Node type="rolling_decay" in="dSb" window="12" out="dSd"/>
      <Node type="universe" in="dSd" universeId="MinCap20MVol2M_NF10" out="dSu"/>
      <Node type="csrank" in="dSu" out="RS"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" exchange="all" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" exchange="all" class="hot" out="Hw"/>
      <Node type="flip" in="Hw" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Hw" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="12" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="eth.cex.flow" side="net" unit="shares" scope="exchange" exchange="korea" class="all" out="Kn"/>
      <Node type="rolling_sum" in="Kn" window="2" out="rkn"/>
      <Node type="div" in="rkn,rg" out="kr"/>
      <Node type="rolling_decay" in="kr" window="48" out="kd"/>
      <Node type="universe" in="kd" universeId="MinCap20MVol2M_NF10" out="ku"/>
      <Node type="csrank" in="ku" out="Kk"/>
      <Node type="flip" in="Kk" out="Kf"/>
      <Node type="add" in="s3,Ib" out="s4a"/>
<Node type="add" in="s3,Ib2" out="s4c0"/>
<Node type="load_template_data" name="eth.cex.holding" unit="shares" exchange="offshore" class="all" out="Ho"/>
<Node type="rolling_zscore" in="Ho" window="720" out="ZHo"/>
<Node type="universe" in="ZHo" universeId="MinCap20MVol2M_NF10" out="UHo"/>
<Node type="csrank" in="UHo" out="RHo"/>
<Node type="add" in="s4a,RHo" out="s4b"/>
<Node type="add" in="s4c0,RHo" out="s4c"/>
<Node type="load_template_data" name="eth.funds.movers" side="in" fund="all" role="all" out="Mi"/>
<Node type="load_template_data" name="eth.funds.movers" side="out" fund="all" role="all" out="Mo"/>
<Node type="flip" in="Mi" out="Mn"/>
<Node type="add" in="Mo,Mn" out="Md"/>
<Node type="add" in="Mi,Mo" out="Mt"/>
<Node type="rolling_sum" in="Md" window="24" out="md"/>
<Node type="rolling_sum" in="Mt" window="24" out="mt"/>
<Node type="div" in="md,mt" out="mb"/>
<Node type="rolling_decay" in="mb" window="12" out="mbd"/>
<Node type="universe" in="mbd" universeId="MinCap20MVol2M_NF10" out="mbu"/>
<Node type="csrank" in="mbu" out="RM0"/>
<Node type="fillna" in="RM0" value="0.5" out="RM"/>
<Node type="flip" in="RM" out="RF"/>
<Node type="add" in="RF,RF" out="RF2"/>
<Node type="add" in="RF2,RF" out="RF3"/>
<Node type="add" in="RF2,RF2" out="RF4"/>
<Node type="add" in="s4c0,RF3" out="s"/>
      <Node type="rolling_decay" in="s" window="2" out="sm"/>
<Node type="flip" in="sm" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## 34. set_id 2116 — sets 2109/2113 (IR 0.19, pool 0.46, robust, pnl corr 0.70 with 1956) moved off 1956: the s…

- **Nơi chạy:** BitMeta meta `af-eth-mix-c8`, idea25 (select25), set 2
- **Template:** `ethereum-cex-flow-0003` v1.0.5, `ethereum-cex-holding-0002` v1.0.5, `ethereum-funds-0017` v1.0.0
- **Ngày bắt đầu:** mặc định của template · bar 1h
- **Tham số của set:** `{"f.in": "RK2,RV5", "half.value": "0.9"}`
- **Câu mô tả (idea sentence):** Ethereum tokens that venture funds are sending out on balance while Binance gathers more of the exchange stock and many hot wallets take them in are being sold by insiders; short them and long the tokens market makers and other funds are releasing into steady demand.
- **Corr pool:** 0.48
- **Đã nộp:** có · IR ước lượng từ đường cong PnL: 0.232

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.06 | 0.16 | 65.19 | 769.92 | 26.29 | 2.33 | 28 | 27 |
| semiOS | 8.41 | 0.44 | 66.57 | 742.42 | 4.45 | 2.46 | 59 | 56 |
| Total | 3.63 | 0.19 | 65.65 | 760.78 | 26.29 | 2.37 | 38 | 36 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 1.91 | 4.2 | 5.92 | 3.44 | 10.7 | 4.01 |
| ir | 0.1 | 0.22 | 0.31 | 0.18 | 0.56 | 0.21 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="load_template_data" name="eth.cex.largest" side="out" unit="shares" exchange="custody" class="all" out="Lc"/>
      <Node type="rolling_sum" in="Lc" window="24" out="rlc"/>
      <Node type="div" in="rlc,rg" out="lcr"/>
      <Node type="rolling_decay" in="lcr" window="48" out="lcd"/>
      <Node type="universe" in="lcd" universeId="MinCap20MVol2M_NF10" out="lcu"/>
      <Node type="csrank" in="lcu" out="RL"/>
      <Node type="load_template_data" name="eth.cex.exchanges" side="in" class="all" out="Ei"/>
      <Node type="load_template_data" name="eth.cex.exchanges" side="out" class="all" out="Eo"/>
      <Node type="flip" in="Eo" out="En"/>
      <Node type="add" in="Ei,En" out="Ed"/>
      <Node type="add" in="Ei,Eo" out="Et"/>
      <Node type="rolling_sum" in="Ed" window="6" out="sd"/>
      <Node type="rolling_sum" in="Et" window="24" out="st"/>
      <Node type="div" in="sd,st" out="er"/>
      <Node type="rolling_decay" in="er" window="12" out="ed"/>
      <Node type="universe" in="ed" universeId="MinCap20MVol2M_NF10" out="eu"/>
      <Node type="csrank" in="eu" out="RE"/>
      <Node type="load_template_data" name="eth.cex.share" exchange="binance" class="all" out="Sb"/>
      <Node type="rolling_delta" in="Sb" window="2" out="dSb"/>
      <Node type="rolling_decay" in="dSb" window="12" out="dSd"/>
      <Node type="universe" in="dSd" universeId="MinCap20MVol2M_NF10" out="dSu"/>
      <Node type="csrank" in="dSu" out="RS"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" exchange="all" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" exchange="all" class="hot" out="Hw"/>
      <Node type="flip" in="Hw" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Hw" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="12" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="eth.funds.movers" side="in" fund="all" role="all" out="Mi"/>
      <Node type="load_template_data" name="eth.funds.movers" side="out" fund="all" role="all" out="Mo"/>
      <Node type="flip" in="Mi" out="Mn"/>
      <Node type="add" in="Mo,Mn" out="Md"/>
      <Node type="add" in="Mi,Mo" out="Mt"/>
      <Node type="rolling_sum" in="Md" window="24" out="md"/>
      <Node type="rolling_sum" in="Mt" window="24" out="mt"/>
      <Node type="div" in="md,mt" out="mb"/>
      <Node type="rolling_decay" in="mb" window="12" out="mbd"/>
      <Node type="universe" in="mbd" universeId="MinCap20MVol2M_NF10" out="mbu"/>
      <Node type="csrank" in="mbu" out="RM0"/>
      <Node type="fillna" in="RM0" value="0.5" out="RM"/>
      <Node type="flip" in="RM" out="RF"/>
      <Node type="add" in="RS,RS" out="RS2"/>
      <Node type="add" in="Phk,Phk" out="Ph2"/>
      <Node type="load_template_data" name="eth.funds.movers" side="in" fund="vc" role="all" out="Vi"/>
      <Node type="load_template_data" name="eth.funds.movers" side="out" fund="vc" role="all" out="Vo"/>
      <Node type="flip" in="Vi" out="Vn"/>
      <Node type="add" in="Vo,Vn" out="Vd"/>
      <Node type="add" in="Vi,Vo" out="Vt"/>
      <Node type="rolling_sum" in="Vd" window="24" out="vd"/>
      <Node type="rolling_sum" in="Vt" window="24" out="vt"/>
      <Node type="div" in="vd,vt" out="vb"/>
      <Node type="rolling_decay" in="vb" window="12" out="vbd"/>
      <Node type="universe" in="vbd" universeId="MinCap20MVol2M_NF10" out="vbu"/>
      <Node type="csrank" in="vbu" out="RV0"/>
      <Node type="fillna" in="RV0" value="0.5" out="RV"/>
      <Node type="add" in="RV,RV" out="RV2"/>
      <Node type="add" in="RF,RF" out="RF2"/>
      <Node type="add" in="RF2,RF" out="RF3"/>
      <Node type="load_template_data" name="eth.funds.movers" side="in" fund="marketmaker" role="all" out="Ki"/>
<Node type="load_template_data" name="eth.funds.movers" side="out" fund="marketmaker" role="all" out="Ko"/>
<Node type="flip" in="Ki" out="Kn2"/>
<Node type="add" in="Ko,Kn2" out="Kd"/>
<Node type="add" in="Ki,Ko" out="Kt"/>
<Node type="rolling_sum" in="Kd" window="24" out="kd2"/>
<Node type="rolling_sum" in="Kt" window="24" out="kt2"/>
<Node type="div" in="kd2,kt2" out="kb"/>
<Node type="rolling_decay" in="kb" window="12" out="kbd"/>
<Node type="universe" in="kbd" universeId="MinCap20MVol2M_NF10" out="kbu"/>
<Node type="csrank" in="kbu" out="RK0"/>
<Node type="fillna" in="RK0" value="0.5" out="RK"/>
<Node type="flip" in="RK" out="RKf"/>
<Node type="add" in="RKf,RKf" out="RK2"/>
<Node type="add" in="RV2,RV" out="RV3"/>
<Node type="add" in="RV2,RV2" out="RV4"/>
<Node type="add" in="RV4,RV" out="RV5"/>
<Node type="add" in="RKf,RF" out="KF"/>
<Node type="add" in="RK2,RV5" out="f"/>
<Node type="load_template_data" name="eth.cex.concentration" exchange="offshore" class="all" out="C"/>
<Node type="rolling_delta" in="C" window="2" out="dC"/>
<Node type="rolling_decay" in="dC" window="12" out="d"/>
<Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
<Node type="csrank" in="du" out="R"/>
<Node type="add" in="R,R" out="R2"/>
<Node type="load_template_data" name="eth.cex.concentration" exchange="eu" class="all" out="Ceu"/>
<Node type="rolling_delta" in="Ceu" window="2" out="dCeu"/>
<Node type="rolling_decay" in="dCeu" window="12" out="deu"/>
<Node type="universe" in="deu" universeId="MinCap20MVol2M_NF10" out="deuu"/>
<Node type="csrank" in="deuu" out="Reu"/>
<Node type="add" in="RS,Phk" out="o1"/>
<Node type="add" in="o1,R" out="o2"/>
<Node type="add" in="RS,R" out="o3a"/>
<Node type="add" in="o3a,RL" out="o3"/>
<Node type="add" in="Phk,R" out="o4a"/>
<Node type="add" in="o4a,RL" out="o4b"/>
<Node type="add" in="o4b,RE" out="o4"/>
<Node type="add" in="RS2,Phk" out="o5a"/>
<Node type="add" in="o5a,RV" out="o5"/>
<Node type="add" in="o1,RE" out="o6a"/>
<Node type="add" in="o6a,RL" out="o6"/>
<Node type="add" in="RS,R2" out="o7"/>
<Node type="add" in="o4a,Reu" out="o8"/>
<Node type="rolling_sum" in="G" window="16" out="rg16"/>
<Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
<Node type="rolling_sum" in="Fb" window="1" out="rfb"/>
<Node type="div" in="rfb,rg16" out="rb"/>
<Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="wallet" exchange="binance" class="hot" out="Fbh"/>
<Node type="rolling_sum" in="Fbh" window="1" out="rfbh"/>
<Node type="div" in="rfbh,rg16" out="rbh"/>
<Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="offshore" class="all" out="Fo"/>
<Node type="rolling_sum" in="Fo" window="1" out="rfo"/>
<Node type="div" in="rfo,rg16" out="rbo"/>
<Node type="rolling_sum" in="Fb" window="2" out="rfb2"/>
<Node type="div" in="rfb2,rg16" out="rb2"/>
<Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="okx" class="all" out="Fk"/>
<Node type="rolling_sum" in="Fk" window="1" out="rfk"/>
<Node type="div" in="rfk,rg16" out="rbk"/>
<Node type="rolling_decay" in="rbh" window="6" out="db"/>
<Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
<Node type="csrank" in="ub" out="Ib"/>
<Node type="rolling_decay" in="Phr" window="24" out="Phy24"/>
<Node type="universe" in="Phy24" universeId="MinCap20MVol2M_NF10" out="Phu24"/>
<Node type="csrank" in="Phu24" out="Phk24"/>
<Node type="constant" value="0.9" out="half"/>
<Node type="mul" in="Phk,half" out="PhkH"/>
<Node type="add" in="RS,Ib" out="w0"/>
<Node type="add" in="w0,Phk24" out="w1"/>
<Node type="add" in="w0,PhkH" out="w2"/>
<Node type="add" in="w0,Reu" out="w3"/>
<Node type="add" in="f,w2" out="s"/>
<Node type="add" in="o2,RL" out="p4"/>

<Node type="rolling_decay" in="s" window="1" out="sm"/>
      <Node type="flip" in="sm" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## 35. set_id 2147 — set 2136 (VC x4 + Binance share + Binance hot deposits + half hot breadth + block-out, IR …

- **Nơi chạy:** BitMeta meta `af-eth-mix-c8`, idea28 (select28), set 6
- **Template:** `ethereum-cex-flow-0003` v1.0.5, `ethereum-cex-holding-0002` v1.0.5, `ethereum-funds-0017` v1.0.0
- **Ngày bắt đầu:** mặc định của template · bar 1h
- **Tham số của set:** `{"half.value": "0.4", "lw.value": "0.75", "z1.in": "w0,RV4"}`
- **Câu mô tả (idea sentence):** Ethereum tokens that venture funds send out on balance while Binance gathers more of the exchange stock, its hot wallets take them in and custodians release blocks are being distributed by insiders; short them and long the tokens VCs keep.
- **Corr pool:** 0.50
- **Đã nộp:** có

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 3.06 | 0.16 | 58.84 | 735.74 | 15.84 | 2.18 | 27 | 27 |
| semiOS | 8.6 | 0.45 | 69.76 | 692.76 | 2.7 | 2.76 | 58 | 55 |
| Total | 3.82 | 0.2 | 62.49 | 721.42 | 15.84 | 2.38 | 37 | 36 |

| năm | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| sharpe | 2.1 | 3.63 | 5.73 | 2.67 | 9.74 | 5.92 |
| ir | 0.11 | 0.19 | 0.3 | 0.14 | 0.51 | 0.31 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <Node type="load_template_data" name="eth.cex.flow" side="gross" unit="shares" scope="exchange" exchange="all" class="all" out="G"/>
      <Node type="rolling_sum" in="G" window="24" out="rg"/>
      <Node type="load_template_data" name="eth.cex.largest" side="out" unit="shares" exchange="custody" class="all" out="Lc"/>
      <Node type="rolling_sum" in="Lc" window="24" out="rlc"/>
      <Node type="div" in="rlc,rg" out="lcr"/>
      <Node type="rolling_decay" in="lcr" window="48" out="lcd"/>
      <Node type="universe" in="lcd" universeId="MinCap20MVol2M_NF10" out="lcu"/>
      <Node type="csrank" in="lcu" out="RL"/>
      <Node type="load_template_data" name="eth.cex.exchanges" side="in" class="all" out="Ei"/>
      <Node type="load_template_data" name="eth.cex.exchanges" side="out" class="all" out="Eo"/>
      <Node type="flip" in="Eo" out="En"/>
      <Node type="add" in="Ei,En" out="Ed"/>
      <Node type="add" in="Ei,Eo" out="Et"/>
      <Node type="rolling_sum" in="Ed" window="6" out="sd"/>
      <Node type="rolling_sum" in="Et" window="24" out="st"/>
      <Node type="div" in="sd,st" out="er"/>
      <Node type="rolling_decay" in="er" window="12" out="ed"/>
      <Node type="universe" in="ed" universeId="MinCap20MVol2M_NF10" out="eu"/>
      <Node type="csrank" in="eu" out="RE"/>
      <Node type="load_template_data" name="eth.cex.share" exchange="binance" class="all" out="Sb"/>
      <Node type="rolling_delta" in="Sb" window="2" out="dSb"/>
      <Node type="rolling_decay" in="dSb" window="12" out="dSd"/>
      <Node type="universe" in="dSd" universeId="MinCap20MVol2M_NF10" out="dSu"/>
      <Node type="csrank" in="dSu" out="RS"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="in" exchange="all" class="hot" out="Hi"/>
      <Node type="load_template_data" name="eth.cex.wallets" side="out" exchange="all" class="hot" out="Hw"/>
      <Node type="flip" in="Hw" out="Hn"/>
      <Node type="add" in="Hi,Hn" out="Hd"/>
      <Node type="add" in="Hi,Hw" out="Ht"/>
      <Node type="rolling_sum" in="Hd" window="6" out="Phsd"/>
      <Node type="rolling_sum" in="Ht" window="6" out="Phst"/>
      <Node type="div" in="Phsd,Phst" out="Phr"/>
      <Node type="rolling_decay" in="Phr" window="12" out="Phy"/>
      <Node type="universe" in="Phy" universeId="MinCap20MVol2M_NF10" out="Phu"/>
      <Node type="csrank" in="Phu" out="Phk"/>
      <Node type="load_template_data" name="eth.funds.movers" side="in" fund="all" role="all" out="Mi"/>
      <Node type="load_template_data" name="eth.funds.movers" side="out" fund="all" role="all" out="Mo"/>
      <Node type="flip" in="Mi" out="Mn"/>
      <Node type="add" in="Mo,Mn" out="Md"/>
      <Node type="add" in="Mi,Mo" out="Mt"/>
      <Node type="rolling_sum" in="Md" window="24" out="md"/>
      <Node type="rolling_sum" in="Mt" window="24" out="mt"/>
      <Node type="div" in="md,mt" out="mb"/>
      <Node type="rolling_decay" in="mb" window="12" out="mbd"/>
      <Node type="universe" in="mbd" universeId="MinCap20MVol2M_NF10" out="mbu"/>
      <Node type="csrank" in="mbu" out="RM0"/>
      <Node type="fillna" in="RM0" value="0.5" out="RM"/>
      <Node type="flip" in="RM" out="RF"/>
      <Node type="add" in="RS,RS" out="RS2"/>
      <Node type="add" in="Phk,Phk" out="Ph2"/>
      <Node type="load_template_data" name="eth.funds.movers" side="in" fund="vc" role="all" out="Vi"/>
      <Node type="load_template_data" name="eth.funds.movers" side="out" fund="vc" role="all" out="Vo"/>
      <Node type="flip" in="Vi" out="Vn"/>
      <Node type="add" in="Vo,Vn" out="Vd"/>
      <Node type="add" in="Vi,Vo" out="Vt"/>
      <Node type="rolling_sum" in="Vd" window="24" out="vd"/>
      <Node type="rolling_sum" in="Vt" window="24" out="vt"/>
      <Node type="div" in="vd,vt" out="vb"/>
      <Node type="rolling_decay" in="vb" window="12" out="vbd"/>
      <Node type="universe" in="vbd" universeId="MinCap20MVol2M_NF10" out="vbu"/>
      <Node type="csrank" in="vbu" out="RV0"/>
      <Node type="fillna" in="RV0" value="0.5" out="RV"/>
      <Node type="add" in="RV,RV" out="RV2"/>
      <Node type="add" in="RF,RF" out="RF2"/>
      <Node type="add" in="RF2,RF" out="RF3"/>
      <Node type="load_template_data" name="eth.funds.movers" side="in" fund="marketmaker" role="all" out="Ki"/>
<Node type="load_template_data" name="eth.funds.movers" side="out" fund="marketmaker" role="all" out="Ko"/>
<Node type="flip" in="Ki" out="Kn2"/>
<Node type="add" in="Ko,Kn2" out="Kd"/>
<Node type="add" in="Ki,Ko" out="Kt"/>
<Node type="rolling_sum" in="Kd" window="24" out="kd2"/>
<Node type="rolling_sum" in="Kt" window="24" out="kt2"/>
<Node type="div" in="kd2,kt2" out="kb"/>
<Node type="rolling_decay" in="kb" window="12" out="kbd"/>
<Node type="universe" in="kbd" universeId="MinCap20MVol2M_NF10" out="kbu"/>
<Node type="csrank" in="kbu" out="RK0"/>
<Node type="fillna" in="RK0" value="0.5" out="RK"/>
<Node type="flip" in="RK" out="RKf"/>
<Node type="add" in="RKf,RKf" out="RK2"/>
<Node type="add" in="RV2,RV" out="RV3"/>
<Node type="add" in="RV2,RV2" out="RV4"/>
<Node type="add" in="RV4,RV" out="RV5"/>
<Node type="add" in="RKf,RF" out="KF"/>
<Node type="add" in="RK2,RV5" out="f"/>
<Node type="load_template_data" name="eth.cex.concentration" exchange="offshore" class="all" out="C"/>
<Node type="rolling_delta" in="C" window="2" out="dC"/>
<Node type="rolling_decay" in="dC" window="12" out="d"/>
<Node type="universe" in="d" universeId="MinCap20MVol2M_NF10" out="du"/>
<Node type="csrank" in="du" out="R"/>
<Node type="add" in="R,R" out="R2"/>
<Node type="load_template_data" name="eth.cex.concentration" exchange="eu" class="all" out="Ceu"/>
<Node type="rolling_delta" in="Ceu" window="2" out="dCeu"/>
<Node type="rolling_decay" in="dCeu" window="12" out="deu"/>
<Node type="universe" in="deu" universeId="MinCap20MVol2M_NF10" out="deuu"/>
<Node type="csrank" in="deuu" out="Reu"/>
<Node type="add" in="RS,Phk" out="o1"/>
<Node type="add" in="o1,R" out="o2"/>
<Node type="add" in="RS,R" out="o3a"/>
<Node type="add" in="o3a,RL" out="o3"/>
<Node type="add" in="Phk,R" out="o4a"/>
<Node type="add" in="o4a,RL" out="o4b"/>
<Node type="add" in="o4b,RE" out="o4"/>
<Node type="add" in="RS2,Phk" out="o5a"/>
<Node type="add" in="o5a,RV" out="o5"/>
<Node type="add" in="o1,RE" out="o6a"/>
<Node type="add" in="o6a,RL" out="o6"/>
<Node type="add" in="RS,R2" out="o7"/>
<Node type="add" in="o4a,Reu" out="o8"/>
<Node type="rolling_sum" in="G" window="16" out="rg16"/>
<Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="binance" class="all" out="Fb"/>
<Node type="rolling_sum" in="Fb" window="1" out="rfb"/>
<Node type="div" in="rfb,rg16" out="rb"/>
<Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="wallet" exchange="binance" class="hot" out="Fbh"/>
<Node type="rolling_sum" in="Fbh" window="1" out="rfbh"/>
<Node type="div" in="rfbh,rg16" out="rbh"/>
<Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="offshore" class="all" out="Fo"/>
<Node type="rolling_sum" in="Fo" window="1" out="rfo"/>
<Node type="div" in="rfo,rg16" out="rbo"/>
<Node type="rolling_sum" in="Fb" window="2" out="rfb2"/>
<Node type="div" in="rfb2,rg16" out="rb2"/>
<Node type="load_template_data" name="eth.cex.flow" side="in" unit="shares" scope="exchange" exchange="okx" class="all" out="Fk"/>
<Node type="rolling_sum" in="Fk" window="1" out="rfk"/>
<Node type="div" in="rfk,rg16" out="rbk"/>
<Node type="rolling_decay" in="rbh" window="6" out="db"/>
<Node type="universe" in="db" universeId="MinCap20MVol2M_NF10" out="ub"/>
<Node type="csrank" in="ub" out="Ib"/>
<Node type="rolling_decay" in="Phr" window="24" out="Phy24"/>
<Node type="universe" in="Phy24" universeId="MinCap20MVol2M_NF10" out="Phu24"/>
<Node type="csrank" in="Phu24" out="Phk24"/>
<Node type="constant" value="0.4" out="half"/>
<Node type="mul" in="Phk,half" out="PhkH"/>
<Node type="add" in="RS,Ib" out="w0"/>
<Node type="add" in="w0,Phk24" out="w1"/>
<Node type="add" in="w0,PhkH" out="w2"/>
<Node type="add" in="w0,Reu" out="w3"/>
<Node type="constant" value="0.75" out="lw"/>
<Node type="mul" in="RL,lw" out="RLw"/>
<Node type="add" in="RS,Ib" out="z0"/>
<Node type="add" in="w0,RV4" out="z1"/>
<Node type="add" in="z1,PhkH" out="z2"/>
<Node type="add" in="z2,RLw" out="s"/>
<Node type="add" in="o2,RL" out="p4"/>

<Node type="rolling_decay" in="s" window="2" out="sm"/>
      <Node type="flip" in="sm" out="S"/>
      <Node type="universe" in="S" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```

## 36. set_id 2441 — 378 set 3 (pool 0.286, s x m 7.56) with a final decay 3|6|12 on the whole score to cut tur…

- **Nơi chạy:** BitMeta meta `af-sol-base-mix-c10`, idea5 (select5), set 3
- **Template:** `solana-cex-holding-0015` v1.0.5, `coinbase-cex-holding-0012` v1.0.1
- **Ngày bắt đầu:** mặc định của template · bar 1h
- **Tham số của set:** `{"By.window": "360", "KHs.window": "3"}`
- **Câu mô tả (idea sentence):** Solana tokens moving onto Kraken are collected by US buyers and tokens spread over more exchange wallets are readied for sale, while Base tokens moving onto Korean exchanges are readied for retail selling; long the first, short the others.
- **Corr pool:** 0.29
- **Đã nộp:** chưa

| | sharpe | ir | ret | tvr | maxDD | mrgn | nlong | nshort |
|---|---|---|---|---|---|---|---|---|
| IS | 2.29 | 0.12 | 65.63 | 427.14 | 25.77 | 4.14 | 70 | 16 |
| semiOS | 3.25 | 0.17 | 60.56 | 419.93 | 11.82 | 3.96 | 215 | 55 |
| Total | 2.48 | 0.13 | 63.71 | 424.28 | 25.77 | 4.07 | 128 | 31 |

| năm | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|
| sharpe | 1.53 | 4.59 | 1.15 | 3.06 | 4.2 |
| ir | 0.08 | 0.24 | 0.06 | 0.16 | 0.22 |

XML của đúng set này (tham số đã cố định, chạy ra một set):

```xml
<Combo>
  <Mnp moduleId="mnpStar" booksize="20e6">
    <Nodes>
      <!-- 2378 (solana Kraken fast long + holders slow short, pool 0.316) + a Base-chain leg (Korea share rising, short) to spread the book over other coins -->
      <Node type="load_template_data" name="solana.cex.share" exchange="kraken" class="all" out="Ks"/>
      <Node type="rolling_delta" in="Ks" window="2" out="Kd"/>
      <Node type="rolling_decay" in="Kd" window="12" out="Ky"/>
      <Node type="universe" in="Ky" universeId="MinCap20MVol2M_NF10" out="Ku"/>
      <Node type="csrank" in="Ku" out="Kk0"/>
      <Node type="fillna" in="Kk0" value="0.5" out="Kk"/>
      <Node type="load_template_data" name="solana.cex.holders" exchange="all" class="all" out="H"/>
      <Node type="rolling_zscore" in="H" window="720" out="Hz"/>
      <Node type="rolling_decay" in="Hz" window="48" out="Hy"/>
      <Node type="universe" in="Hy" universeId="MinCap20MVol2M_NF10" out="Hu"/>
      <Node type="csrank" in="Hu" out="Hk0"/>
      <Node type="fillna" in="Hk0" value="0.5" out="Hk"/>
      <Node type="flip" in="Hk" out="Hn"/>
      <Node type="constant" value="1.0" out="w"/>
      <Node type="mul" in="Hn,w" out="Hw"/>
      <Node type="load_template_data" name="coinbase.cex.share" exchange="korea" class="all" out="Bs"/>
      <Node type="rolling_delta" in="Bs" window="2" out="Bd"/>
      <Node type="rolling_decay" in="Bd" window="360" out="By"/>
      <Node type="universe" in="By" universeId="MinCap20MVol2M_NF10" out="Bu"/>
      <Node type="csrank" in="Bu" out="Bk0"/>
      <Node type="fillna" in="Bk0" value="0.5" out="Bk"/>
      <Node type="flip" in="Bk" out="Bn"/>
      <Node type="constant" value="1.0" out="v"/>
      <Node type="mul" in="Bn,v" out="Bw"/>
      <Node type="add" in="Kk,Hw" out="KH"/>
      <Node type="add" in="KH,Bw" out="KHB"/>
      <Node type="rolling_decay" in="KHB" window="3" out="KHs"/>
      <Node type="universe" in="KHs" universeId="MinCap20MVol2M_NF10" out="Su"/>
      <Node type="csznormalize" in="Su" out="alpha"/>
    </Nodes>
  </Mnp>
</Combo>
```
