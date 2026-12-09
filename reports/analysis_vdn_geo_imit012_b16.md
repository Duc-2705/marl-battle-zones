# vdn_geo_imit012_b16 — VDN imitation 0.12 + batch 16 (valid)

Config: v13-only, floors, imitation **0.12**, batch 16. S_B = **0.932** (hard 0.808 / transfer 0.932).

## Kết quả
- Hard vs base: win 86%, draw 2%, thua 12%, kill 98.9%, death 87.0%, 96 bước → 0.808.
- Easy vs base: **win 100%**, kill 97.0%, death 59.9% → 0.937.
- Transfer vs base: **win 100%**, kill 98.5%, death 66.5% → **0.932**.
- Vs random: 100% thắng.

## Đánh giá: 0.10–0.12 là một cao nguyên
| imitation + batch 16 | hard | transfer |
|---|---:|---:|
| 0.10 (`vdn_geo_imit01_b16`) | **0.932** | 0.907 |
| **0.12 (`vdn_geo_imit012_b16`)** | 0.808 | **0.932** |
| 0.15 (batch 8) | 0.781 | 0.875 |

- Transfer tăng lên 0.932 (thắng 100%) nhưng hard rơi còn 0.808 do death 87% ở hard.
- Không có cải thiện tổng thể so với 0.10; 0.10 vẫn cân bằng hơn.
- Batch 16 giữ được transfer cao ngay cả khi hard kém — policy tổng quát hoá tốt.

## Kết luận
- Giữ **imitation 0.10 + batch 16** làm cấu hình VDN cân bằng; 0.12 chỉ nên dùng nếu ưu tiên transfer thuần.
- Vòng 34 kết thúc; kỷ lục mới của value-based là **`vdn_qtran_geo_floor_b16` 0.976/0.944**.
