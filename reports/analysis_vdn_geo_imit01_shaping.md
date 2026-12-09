# vdn_geo_imit01_shaping — VDN imitation 0.1 + floors + v13-only + shaping (valid)

Config: v13-only, floors (imit 0.1→0.01, rank 0.8→0.08), `SURVIVOR_TRADE_WEIGHT=2.0`, `OUTCOME_BONUS=0.6`. S_B = **0.928** (hard 0.893 / transfer **0.928**).

## Kết quả
- Hard vs base: win 96%, draw 2%, thua 2%, kill 99.3%, death 82.1%, 178 bước → 0.893.
- Easy vs base: **win 100%**, kill 99.5%, death 65.5% → 0.936.
- Transfer vs base: **win 100%**, kill 99.9%, death 72.2%, 111 bước → **0.928**.
- Vs random: 100% thắng, kill 96–99%.

## Đánh giá: shaping đổi hard lấy transfer
| VDN (imit 0.1 + floors + v13-only) | hard | transfer | death hard |
|---|---:|---:|---:|
| batch 8 | **0.939** | 0.767 | 59.5% |
| **batch 16** | 0.932 | 0.907 | 63.6% |
| **shaping** | 0.893 | **0.928** | 82.1% |

- Shaping ở cấu hình cân bằng **không** phá transfer như trước (0.928, thắng 100% transfer) — nhờ imitation chỉ 0.1 thay vì 0.2.
- Hard giảm nhẹ còn 0.893 do death tăng (82.1%).
- Đây là **transfer cao thứ hai** của toàn dự án value-based, sau `vdn_qtran_geo_floor` (0.934).

## Kết luận
- Ba biến thể của cùng công thức, mỗi cái tối ưu một hướng:
  - Hard: `vdn_geo_imit01` 0.939
  - Cân bằng: **`vdn_geo_imit01_b16` 0.932/0.907**
  - Transfer: `vdn_geo_imit01_shaping` 0.928 (hard 0.893)
- Tổ hợp b16 + shaping (chưa chạy) là ứng viên tự nhiên để đạt ≥0.93 ở cả hai cột.
