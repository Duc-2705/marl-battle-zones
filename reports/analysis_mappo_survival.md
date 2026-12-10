# mappo_survival — MAPPO + survivor/outcome/HP-swing + LR decay (valid)

Config: MAPPO v13 curriculum, imitation 0.2 (floor 0.02), `SURVIVOR_TRADE_WEIGHT=2.0`, `OUTCOME_BONUS=0.6`, `HP_SWING_WEIGHT=0.8`, `LR 3e-4→5e-5`. S_B = **0.938** (hard 0.938 / transfer 0.936).

## Kết quả — thắng 100% ở cả 3 setting
- Hard vs base: **win 100%**, kill 98.6%, death 61.1%, 307 bước → 0.938.
- Easy vs base: win 100%, kill 98.7%, death 64.4% → 0.937.
- Transfer vs base: **win 100%**, kill 99.2%, death 63.4% → **0.936**.
- Vs random: 100% thắng, kill ~100%.

## Đánh giá
| MAPPO | hard | transfer | death hard |
|---|---:|---:|---:|
| **mappo_geo** (imitation thuần) | **0.981** | **0.964** | 17.8% |
| mappo_survival (shaping + LR decay) | 0.938 | 0.936 | 61.1% |
| mappo_heur13c_combat | 0.956 | 0.721 | 43.7% |

- Shaping kiểu v19 **giảm cả hai cột** so với `mappo_geo`: hard 0.981 → 0.938, transfer 0.964 → 0.936.
- Death hard tăng mạnh (17.8% → 61.1%): survivor-margin khuyến khích trao đổi quân, trong khi teacher thuần của ta vốn giữ quân tốt hơn.
- Điểm cộng: **100% thắng cả 3 setting**, ổn định cao; nhưng không vượt kỷ lục.

## Kết luận
- Reward shaping kiểu v19 **không cải thiện MAPPO** của ta — hợp với nhận xét trước đó: teacher imitation đã cung cấp tín hiệu tốt hơn shaping thủ công.
- Chờ `mappo_survival_v13` và các run aux/value để hoàn tất vòng 36–37.
- Vòng 37 (aux return head) là hướng port đúng còn lại; n-step/replay/shaping đều đã bị loại.
