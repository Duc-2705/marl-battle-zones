# vdn_qtran_geo_combo — QTRAN + floors + v13-only opponent (valid)

Config: `VALUE_ALGO=qtran`, `OPPONENT_MODE=heuristic13`, imitation 0.2→0.02, ranking 0.8→0.08. S_B = **0.882** (hard 0.882 / transfer 0.799).

## Kết quả
- Hard vs base: win 96%, thua 4%, kill 99.5%, **death 85.1%**, 135 bước → 0.882.
- Easy vs base: win 75%, kill 97.9%, death 87.2%, 150 bước → 0.728.
- Transfer vs base: win 86%, kill 98.2%, death 87.1%, 115 bước → 0.799.
- Vs random: 100% thắng, kill 95–98%.

## Đánh giá: cùng mô-típ "all-in"
| QTRAN | hard | transfer | death hard |
|---|---:|---:|---:|
| geo_floor (chỉ sàn) | **0.927** | **0.934** | 72.7% |
| **geo_combo (sàn + v13 thuần)** | 0.882 | 0.799 | **85.1%** |
| geo (baseline) | 0.930 | 0.673 | 44.9% |

- Giống hệt VDN combo: kết hợp hai đòn bẩy làm **death tăng vọt (72.7% → 85.1%)**, điểm giảm ở cả hard và transfer.
- Trận ngắn (115–150 bước) — policy all-in, thắng bằng quét sạch.

## Kết luận
- Quy luật đã xác nhận trên cả VDN và QTRAN: **sàn guidance và đối thủ v13 thuần không cộng dồn**; cùng lúc sẽ đẩy policy sang cực đoan tấn công.
- Cấu hình value-based tốt nhất vẫn là đơn lẻ: `vdn_qtran_geo_floor` (0.927/0.934), `vdn_geo` (0.939), `vdn_geo_shaping` (0.966).
- Chờ `vdn_geo_imit01` (imitation 0.1) để xem có "dung hoà" được hai đòn bẩy không; `combo_b16` / `combo_shaping` dự kiến cùng mô-típ.
