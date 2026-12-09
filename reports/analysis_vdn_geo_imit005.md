# vdn_geo_imit005 — VDN imitation 0.05 (valid)

Config: v13-only opponent + floors, imitation **0.05**, ranking 0.8. S_B = **0.771** (hard 0.771 / transfer 0.630).

## Kết quả
- Hard vs base: win 82%, draw 2%, thua 16%, kill 98.5%, **death 91.2%**, 123 bước → 0.771.
- Easy vs base: win 35%, thua 65%, kill 94.3%, death 96.9%, 58 bước → 0.391.
- Transfer vs base: win 50%, thua 50%, kill 94.4%, death 96.1% → 0.630.
- Vs random: 100% thắng, kill 94–99%.

## Đánh giá: 0.1 là điểm ngọt, không phải càng thấp càng tốt
| imitation | S_B hard | transfer | death hard |
|---|---:|---:|---:|
| 0.05 | 0.771 | 0.630 | **91.2%** |
| **0.10** | **0.939** | **0.767** | **59.5%** |
| 0.20 | 0.814 | 0.716 | 89.1% |

- Quan hệ **hình chữ U**: quá thấp (0.05) → thiếu guidance, policy all-in (death 91%); quá cao (0.2) → bám teacher cứng, cũng all-in (death 89%); **0.1 cân bằng cả hai** (death 59.5%).
- Easy/transfer sụp ở 0.05 (death ~96%) — policy không học được cách giữ quân khi không có đủ guidance.

## Kết luận
- `GEO_IMIT_WEIGHT=0.1` là cấu hình tối ưu cho VDN (0.939 / 0.767).
- Chờ `vdn_geo_imit015` (0.15) để xác nhận đỉnh nằm trong khoảng 0.1–0.15.
