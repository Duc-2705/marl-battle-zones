# vdn_featq_floor — FeatureQ + guidance floors (valid)

Config: `FEATURE_Q=True`, imitation 0.2→0.02, ranking 0.8→0.08, v13 curriculum. S_B = **0.077** (hard 0.033 / easy 0.041).

## Kết quả
- Hard vs base: **thua 100%**, kill 43.7%, death 82.0% → 0.033.
- Easy vs base: thua 100%, kill 52.2%, death 72.1% → 0.041.
- Transfer vs base: thua 100%, kill 49.4%, death 72.7% → 0.046.
- Vs random: 100% thắng, kill 52–61%.

## Đánh giá
- Sàn guidance cũng không cứu FeatureQ (0.031 → 0.077, vẫn thua base 100%).

## Tổng kết 5 biến thể FeatureQ
| Biến thể | S_B hard |
|---|---:|
| featq (VDN) | 0.031 |
| featq_shaping | 0.029 |
| featq_nstep3 | 0.028 |
| featq_floor | 0.033 |
| qtran_featq | 0.175 |

- Dải 0.03–0.18, tất cả thua base 100% (trừ QTRAN hoà nhiều nhưng vẫn thấp).
- **Kết luận cuối: kiến trúc per-action feature Q không dùng được trong codebase này.** Lý do: quá ít tham số/thông tin, masking cứng, không có state toàn cục.

## Hướng tiếp
- `vdn_nstep3` (CNN + 3-step) là run cuối đáng đánh giá.
- Nếu n-step không vượt 0.939, cấu hình value-based tốt nhất nên chốt ở tổ hợp: CNN + guidance sàn + đối thủ v13 thuần (+ shaping nếu chỉ cần hard).
