# vdn_qtran_geo_floor_b16 — QTRAN floors + curriculum + batch 16 (**kỷ lục value-based**)

Config: `VALUE_ALGO=qtran`, `OPPONENT_MODE=heuristic13_curriculum`, imitation 0.2→0.02, ranking 0.8→0.08, **batch 16**. S_B = **0.976** (hard 0.976 / easy 0.944 / transfer 0.944).

## Kết quả — thắng 100% ở cả ba setting
- Hard vs base: **win 100%**, kill 89.7%, **death 13.5%**, 483 bước → **0.976**.
- Easy vs base: win 100%, kill 96.5%, death 52.5%, 373 bước → 0.944.
- Transfer vs base: **win 100%**, kill 98.9%, death 54.5%, 238 bước → **0.944**.
- Vs random: 100% thắng, kill 93–99%.

## Đánh giá: kỷ lục mới của value-based và của cả dự án tính tới giờ với QTRAN
| Model | hard | transfer | death hard |
|---|---:|---:|---:|
| **qtran_geo_floor_b16** | **0.976** | **0.944** | **13.5%** |
| vdn_geo_shaping (kỷ lục cũ) | 0.966 | 0.033 | 22.5% |
| qtran_geo_floor (không b16) | 0.927 | 0.934 | 72.7% |
| vdn_geo_imit01_b16 | 0.932 | 0.907 | 63.6% |
| mappo_geo (policy-based) | 0.981 | 0.964 | 17.8% |

- **Batch 16 là mảnh ghép còn thiếu cho QTRAN**: từ 0.927/0.934 lên **0.976/0.944**, death 72.7% → **13.5%**.
- Lần đầu một model value-based đạt **100% thắng ở cả 3 setting** với death rất thấp — gần ngang MAPPO `mappo_geo` (0.981/0.964, death 17.8%).
- Khác với VDN (batch 16 làm hard giảm nhẹ), QTRAN hưởng lợi toàn diện: mixer phức tạp hơn cần batch lớn để ổn định gradient của aux loss.

## Kết luận
- **`vdn_qtran_geo_floor_b16` là cấu hình value-based tốt nhất từ trước tới giờ**: 0.976/0.944, 100% win, death 13.5%.
- Công thức: QTRAN + curriculum + guidance floors (0.2→0.02, 0.8→0.08) + batch 16.
- Đây là ứng viên nộp chính cho Subtask A nhánh value-based và rất cạnh tranh cho Subtask B.
- Hướng tiếp: quét batch 24/32 cho QTRAN và imitation 0.25 quanh điểm này.
