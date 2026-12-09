# vdn_geo_combo_b16 — VDN combo + batch 16 (valid)

Config: floors + v13-only opponent + `VDN_BATCH=16`. S_B = **0.914** (hard 0.914 / transfer 0.815).

## Kết quả
- Hard vs base: **win 100%**, kill 99.7%, **death 85.3%**, 164 bước → 0.914.
- Easy vs base: win 85%, kill 98.8%, death 86.9% → 0.828.
- Transfer vs base: win 88%, kill 97.6%, death 87.1% → **0.815**.
- Vs random: 100% thắng, kill 96–98%.

## Đánh giá: batch 16 làm dịu combo nhưng không cứu
| VDN | hard | transfer | death hard |
|---|---:|---:|---:|
| vdn_geo_floor (sàn) | 0.930 | 0.748 | 70.2% |
| vdn_geo_opp13 (v13 thuần) | 0.927 | 0.777 | 72.6% |
| vdn_geo_combo | 0.814 | 0.716 | 89.1% |
| **vdn_geo_combo_b16** | **0.914** | **0.815** | 85.3% |
| vdn_geo_b16_floor | 0.705 | **0.865** | — |

- Batch 16 **giảm thiệt hại** của combo (0.814 → 0.914 hard, 0.716 → 0.815 transfer): ít update hơn → policy bớt hung hăng.
- Nhưng death vẫn 85.3% và không vượt được các cấu hình đơn lẻ: `vdn_geo_floor` 0.930 hard, `vdn_geo_b16_floor` 0.865 transfer.

## Kết luận
- Combo + batch 16 là **bản combo tốt nhất** nhưng vẫn thua đòn bẩy đơn lẻ.
- Khẳng định cuối: các cơ chế tương tác tiêu cực; nên chọn cấu hình đơn mục tiêu.
- Chờ `imit01` (imitation 0.1) — phép thử cuối cho việc dung hoà; nếu vẫn thấp thì đóng vòng 32.
