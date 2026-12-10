# mappo_survival_v13 — MAPPO survival shaping vs v13-only opponent (valid)

Config: như `mappo_survival` nhưng `OPPONENT_MODE=heuristic13` (v13 thuần). S_B = **0.933** (hard 0.933 / transfer 0.860).

## Kết quả
- Hard vs base: **win 100%**, kill 99.6%, death 66.4%, 152 bước → 0.933.
- Easy vs base: win 100%, kill 99.1%, death 71.5% → 0.926.
- Transfer vs base: win 92%, kill 97.4%, death 73.4% → 0.860.

## Đánh giá
| MAPPO | đối thủ | hard | transfer |
|---|---|---:|---:|
| **mappo_geo** | curriculum | **0.981** | **0.964** |
| mappo_survival | curriculum | 0.938 | 0.936 |
| **mappo_survival_v13** | v13 thuần | 0.933 | 0.860 |

- Đổi sang v13 thuần **không cải thiện** khi đã có shaping (khác trường hợp imitation thuần: `vdn_geo_opp13` tăng transfer 0.353 → 0.777).
- Cả hai bản survival đều kém `mappo_geo` ở cả hai cột → shaping v19 không hợp MAPPO của ta.

## Kết luận
- Kỷ lục MAPPO vẫn là `mappo_geo` (0.981/0.964).
- Vòng 36–37 xác nhận: chỉ còn **aux return head** (đang chạy) là giả thuyết chưa bị bác bỏ.
