# vdn_geo_imit015 — VDN imitation 0.15 (valid)

Config: v13-only opponent + floors, imitation **0.15**, ranking 0.8. S_B = **0.875** (hard 0.781 / transfer **0.875**).

## Kết quả
- Hard vs base: win 84%, thua 16%, kill 98.6%, death 89.2%, 87 bước → 0.781.
- Easy vs base: win 90%, kill 98.6%, death 81.0% → 0.859.
- Transfer vs base: **win 94%**, kill 99.0%, death 75.9%, 118 bước → **0.875**.
- Vs random: 100% thắng, kill 97–99%.

## Đánh giá: transfer đạt đỉnh ở 0.15
| imitation | S_B hard | transfer | death hard |
|---|---:|---:|---:|
| 0.05 | 0.771 | 0.630 | 91.2% |
| **0.10** | **0.939** | 0.767 | 59.5% |
| **0.15** | 0.781 | **0.875** | 89.2% |
| 0.20 | 0.814 | 0.716 | 89.1% |

- **Hard đỉnh ở 0.10** (0.939, death 59.5%).
- **Transfer đỉnh ở 0.15** (0.875, thắng 94%) — mức transfer tốt nhất của VDN, vượt cả `vdn_geo_b16_floor` (0.865).
- Hai mục tiêu có điểm tối ưu khác nhau: 0.10 cho hard, 0.15 cho transfer.

## Kết luận
- Đường cong imitation rõ ràng: 0.10 = hard-optimal, 0.15 = transfer-optimal.
- Bộ ba VDN tốt nhất:
  - Hard: `vdn_geo_imit01` **0.939**
  - Cân bằng: `vdn_geo_imit01` (0.939/0.767)
  - Transfer: **`vdn_geo_imit015` 0.875**
- Chờ `vdn_qtran_geo_imit01` để xem QTRAN có đạt cả hai cột cao hơn không.
