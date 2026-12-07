# mappo_heur13_combat — MAPPO combat preset vs heuristic v13 (valid)

Config: combat preset (`ACTION_MASK`, `ATK_REWARD=0.4`, `DEAD_PENALTY=-0.2`, `STEP_REWARD=-0.002`, `APPROACH_COEF=0.4`, `ATTACK_PENALTY=0`) + `OPPONENT_MODE=heuristic13`. S_B = **0.701** (hard 0.701 / easy 0.680).

## Kết quả
- Hard vs base: **win 54%**, draw 42%, thua 4%, kill 7.5%, death 6.0%, 500 bước → 0.701.
- Easy vs base: win 65%, draw 15%, thua 20%, kill 9.3%, death 9.6% → 0.680.
- Transfer vs base: win 44%, draw 38%, thua 18%, kill 6.5%, death 7.5% → 0.603.
- Vs random: 100% thắng cả 3 setting, kill 25–32%, death ~0, 500 bước.

## So sánh với các đối thủ khác (đều có combat preset)
| Đối thủ train | S_B hard | win vs base | draw | kill | death |
|---|---:|---:|---:|---:|---:|
| random (`mappo_rand_combat`) | **0.940** | 100% | 0% | 100% | 60.2% |
| heuristic v2 (`mappo_heur2_combat`) | **0.873** | 94% | 0% | 9.3% | 3.9% |
| **heuristic v13** | **0.701** | 54% | 42% | 7.5% | 6.0% |
| heuristic v2 + 20% random | 0.191 | 10% | — | 81.4% | 94.6% |

## Đánh giá
- Preset giúp hard tăng từ 0.262 → **0.701** (win 6% → 54%) so với bản không preset.
- Nhưng càng tập với đối thủ mạnh, policy càng nghiêng về **hoà** (42% draw trước base) — đánh đổi lấy tỉ lệ thua thấp (4%) nhưng mất khả năng kết liễu.
- Trước random vẫn thắng 100% nhưng chỉ kill 25–32% sau 500 bước, cho thấy policy "cầm cự" chứ không "quét sân" như `mappo_rand_combat`.
- V13 mạnh hơn v2 nhưng **không** sinh ra policy tốt hơn: 0.701 < 0.873 < 0.940.

## Kết luận
- Với MAPPO + preset, đối thủ tốt nhất để train vẫn là **random** (0.940) hoặc **v2** (0.873); v13 quá mạnh khiến policy chuyển sang lối hoà.
- Nếu muốn thử tiếp: curriculum trộn v13 + random (15/35/65% theo giai đoạn) như teammate dùng, thay vì v13 thuần.
