# mappo_heur_combat — MAPPO combat preset, đối thủ heuristic bot (valid)

Config: combat preset (`ACTION_MASK`, `ATK_REWARD=0.4`, `DEAD_PENALTY=-0.2`, `STEP_REWARD=-0.002`, `APPROACH_COEF=0.4`, `ATTACK_PENALTY=0`), `OPPONENT_MODE=heuristic`, budget 25/30. S_B = **0.790** (hard 0.790 / easy 0.765).

## Kết quả
- Hard vs base: thắng 84%, thua 16%, kill 96.3%, death 77.9%, **290 bước** → 0.790.
- Easy (transfer) vs base: thắng 80%, kill 96.2%, death 71.3%, 219 bước → 0.765.
- Vs random: 100% win, kill ~99.6%, episode 208–224 bước.

## So với train bằng random (`mappo_rand_combat` = 0.940)
| đối thủ train | S_B hard | S_B transfer | win (base) | len | death (base) |
|---|---|---|---|---|---|
| random | **0.940** | 0.658 | 100% | **40** | 60.2% |
| heuristic bot | 0.790 | **0.765** | 84% | 290 | 77.9% |

- Đối thủ mạnh hơn làm policy **đánh chậm và dè dặt hơn**: episode dài gấp ~7 lần, death vs base tăng, win hard giảm 16 điểm.
- Bù lại **dòng transfer tăng** (0.658 → 0.765): policy tổng quát hơn trước đối thủ khác phân phối.
- Trung bình 2 dòng: rand_combat 0.799 vs heur_combat 0.778 — random vẫn nhỉnh hơn một chút.

## Nguyên nhân khả dĩ
- Bot heuristic luôn tiến tới và đánh, nên policy học "đấu lâu, đổi đòn" thay vì "lao vào kill nhanh"; khi gặp base (đánh theo đội hình), lối đánh chậm này kém hiệu quả hơn.
- Combat reward vẫn giữ được kill cao (96%) nên không rơi vào thoái hoá; khác hẳn value-based.

## Đề xuất
- `mappo_heur` (không combat preset, đang chạy) sẽ cho biết đối thủ bot tự nó có giúp gì không.
- Nếu chỉ transfer được lợi: thử `heuristic_mix` (20% random) hoặc curriculum random → heuristic (đổi đối thủ giữa chừng) để giữ tốc độ kill của random và độ tổng quát của bot.
