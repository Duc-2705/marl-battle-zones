# vdn_qtran_geo_b16 — QTRAN + guidance with batch 16 (valid)

Config: `VALUE_ALGO=qtran`, v13 curriculum, imitation 0.2 + ranking 0.8, **batch 16**. S_B = **0.598** (hard 0.298 / transfer 0.598).

## Kết quả
- Hard vs base: win 26%, thua 74%, kill 78.1%, death 88.4%, 388 bước → 0.298.
- Easy vs base: win 60%, kill 78.6%, death 75.7% → 0.500.
- Transfer vs base: win 58%, draw 8%, kill 62.0%, death 59.9% → **0.598**.
- Vs random: 100% thắng, kill 86–99%.

## Đánh giá
| QTRAN | S_B hard | transfer |
|---|---:|---:|
| vdn_qtran_geo (batch 8) | **0.930** | 0.673 |
| vdn_qtran_geo_floor (batch 8 + sàn) | 0.927 | **0.934** |
| **vdn_qtran_geo_b16** (batch 16) | 0.298 | 0.598 |

- Batch 16 **làm hỏng hard** của QTRAN mạnh hơn cả VDN (0.930 → 0.298): số update ít hơn + mixer phức tạp hơn → hội tụ chậm.
- Transfer cũng chỉ 0.598 (thấp hơn bản batch 8 + sàn 0.934).

## Kết luận
- Với QTRAN, **batch 8 là bắt buộc**; nếu muốn nhiều dữ liệu hơn mỗi update thì phải tăng thời gian train chứ không tăng batch.
- `vdn_qtran_geo_floor` (0.927 / 0.934) vẫn là cấu hình QTRAN tốt nhất.
