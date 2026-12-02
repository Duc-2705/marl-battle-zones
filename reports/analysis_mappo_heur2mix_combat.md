# mappo_heur2mix_combat — MAPPO combat preset, bot v2 trộn 20% random (valid)

Config: combat preset + `OPPONENT_MODE=heuristic2_mix`, `RANDOM_MIX=0.2`. S_B = **0.537** (hard 0.191 / easy 0.537).

## Kết quả
- Hard vs base: thắng 10%, **thua 84%**, kill 81.4%, **death 94.6%**, 301 bước → 0.191.
- Easy (transfer) vs base: thắng 54%, kill 79.6%, death 75.1% → 0.537.
- Vs random: 100% win, kill ~99%, 116–327 bước.

## Đánh giá: trộn 20% random phá chiến thuật giữ quân của v2
| đối thủ train | S_B hard | S_B transfer | win hard | kill | death |
|---|---|---|---|---|---|
| bot v2 (thuần) | **0.873** | 0.773 | 94% | 9.3% | **3.9%** |
| bot v2 + 20% random | 0.191 | 0.537 | 10% | 81.4% | 94.6% |
| random (thuần) | 0.940 | 0.658 | 100% | 100% | 60.2% |

- Chỉ 20% random đã kéo policy trở lại lối **đánh đổi quân** (kill 81%, death 95%) — mất hoàn toàn chiến thuật "giữ vị trí, thắng trên điểm" của bản thuần v2.
- Hard thua 84% trước base; transfer cũng thấp hơn bản v2 thuần (0.537 vs 0.773).

## Kết luận
- **Không trộn random** khi train với bot v2; phong cách học rất nhạy với đối thủ.
- Hai ứng viên cuối cho policy-based vẫn là `mappo_rand_combat` (0.940 — quét sạch) và `mappo_heur2_combat` (0.873 — giữ quân), tuỳ ưu tiên rủi ro khi gặp baseline mới.
