# vdn_geo_b16_floor — VDN + guidance floors + batch 16 (valid)

Config: `VALUE_ALGO=vdn`, v13 curriculum, imitation 0.2→0.02, ranking 0.8→0.08, **batch 16**. S_B = **0.865** (hard 0.705 / transfer **0.865**).

## Kết quả
- Hard vs base: win 74%, draw 2%, thua 24%, kill 88.1%, death 83.6%, 441 bước → 0.705.
- Easy vs base: **win 100%**, kill 99.0%, death 58.2%, 223 bước → 0.941.
- Transfer vs base: **win 92%**, kill 95.0%, death 65.6%, 365 bước → **0.865**.
- Vs random: 100% thắng, kill 91–96%.

## Đánh giá: transfer tốt nhất từ trước tới giờ
| VDN | S_B hard | S_B transfer |
|---|---:|---:|
| vdn_geo | **0.939** | 0.353 |
| vdn_geo_floor | 0.930 | 0.748 |
| **vdn_geo_b16_floor** | 0.705 | **0.865** |
| vdn_geo_b16 | 0.860 | 0.508 |
| vdn_geo_shaping | 0.966 | 0.033 |

- **Transfer 0.865** — cao nhất toàn bộ nhánh value-based và vượt cả MAPPO `mappo_geo` (0.964? không — MAPPO 0.964 vẫn cao hơn), nhưng đây là mức tốt nhất của VDN.
- Hard giảm còn 0.705 (thua 24%) — batch 16 làm ít update hơn nên hard kém "khéo" hơn.
- Easy đạt 0.941 (thắng 100%) — bất ngờ vì chỉ train 25 phút.

## Kết luận
- **Sàn guidance + batch lớn** tạo ra policy tổng quát nhất (transfer 0.865) nhưng hy sinh hard.
- Bộ ba lựa chọn value-based theo mục tiêu:
  - Hard tối đa: `vdn_geo_shaping` 0.966
  - Cân bằng: `vdn_geo` 0.939 / `vdn_geo_floor` 0.930 (transfer 0.748)
  - Transfer tối đa: **`vdn_geo_b16_floor` 0.865**
- Đây là bằng chứng rõ ràng rằng **lịch guidance + batch** là hai đòn bẩy thật, không phải nhiễu tuning.
