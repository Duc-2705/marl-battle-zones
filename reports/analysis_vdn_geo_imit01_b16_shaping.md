# vdn_geo_imit01_b16_shaping — VDN balanced + batch 16 + shaping (valid)

Config: v13-only, floors, imitation 0.1, batch 16, survivor/outcome. S_B = **0.839** (hard 0.682 / transfer 0.839).

## Kết quả
- Hard vs base: win 72%, thua 28%, kill 97.5%, **death 91.8%**, 113 bước → 0.682.
- Easy vs base: win 90%, kill 99.3%, death 78.7% → 0.856.
- Transfer vs base: win 90%, kill 98.7%, death 79.6% → 0.839.
- Vs random: 100% thắng.

## Đánh giá: gộp 3 núm lại hỏng
| VDN | hard | transfer | death hard |
|---|---:|---:|---:|
| b16 (không shaping) | **0.932** | 0.907 | 63.6% |
| shaping (không b16) | 0.893 | **0.928** | 82.1% |
| **b16 + shaping** | 0.682 | 0.839 | **91.8%** |

- Gộp batch 16 + shaping đẩy death lên **91.8%**, trận 113 bước — all-in trở lại.
- Quy luật lặp lại: **tối đa 2 núm tín hiệu cùng lúc**; núm thứ ba luôn phá cân bằng.

## Kết luận
- Cấu hình value-based tốt nhất vẫn là hai biến thể cân bằng:
  - `vdn_geo_imit01_b16` — 0.932/0.907 (cân bằng)
  - `vdn_geo_imit01_shaping` — 0.893/0.928 (transfer)
  - `vdn_geo_imit01` — 0.939/0.767 (hard)
- Chờ `qtran_geo_floor_b16` và `imit012_b16` để đóng vòng 34.
