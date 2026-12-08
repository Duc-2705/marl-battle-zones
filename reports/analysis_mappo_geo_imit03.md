# mappo_geo_imit03 — MAPPO + imitation 0.3 (valid)

Config: v13 curriculum, `GEO_IMIT_WEIGHT=0.3` (tăng từ 0.2), không ranking/preset. S_B = **0.965** (hard 0.965 / easy 0.952 / transfer 0.952).

## Kết quả
- Hard vs base: **win 100%**, kill 97.5%, death 32.9%, 308 bước → 0.965.
- Easy vs base: win 100%, kill 97.1%, death 40.1%, 433 bước → 0.952.
- Transfer vs base: win 100%, kill 97.5%, death 35.7%, 288 bước → 0.952.
- Vs random: 100% thắng, kill 100%, 64–86 bước.

## Đánh giá: 0.2 là điểm ngọt
| imitation weight | S_B hard | death | transfer |
|---|---:|---:|---:|
| **0.2** (`mappo_geo`) | **0.981** | **17.8%** | **0.964** |
| 0.3 (`mappo_geo_imit03`) | 0.965 | 32.9% | 0.952 |

- Tăng trọng số imitation làm policy bám teacher mạnh hơn nhưng **mất cân bằng với GAE**: death tăng 17.8% → 32.9%, điểm giảm 0.981 → 0.965.
- Cả hai đều thắng 100% ở mọi setting; khác biệt nằm ở hiệu quả giữ quân.

## Kết luận
- Giữ **`GEO_IMIT_WEIGHT=0.2`** cho cấu hình nộp bài (`mappo_geo`, 0.981).
- Sweep 0.1 chưa thử; nếu muốn tối ưu thêm có thể chạy 0.1 nhưng lợi ích kỳ vọng nhỏ.
