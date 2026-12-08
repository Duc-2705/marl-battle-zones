# vdn_geo — VDN + geometry teacher (imitation + ranking) (valid)

Config: `VALUE_ALGO=vdn`, `OPPONENT_MODE=heuristic13_curriculum`, `GEO_IMIT_WEIGHT=0.2`, `GEO_RANK_WEIGHT=0.8`, **không** engagement replay / survivor-outcome shaping. S_B = **0.939** (hard 0.939 / easy 0.763).

## Kết quả
- Hard vs base: **win 100%**, kill 93.0%, death 54.1%, 471 bước → 0.939.
- Easy vs base: win 75%, draw 15%, thua 10%, kill 4.9%, death 2.4% → 0.763.
- Transfer vs base: win 18%, draw 28%, thua 54%, kill 7.1%, death 10.2% → 0.353.
- Vs random: 100% thắng cả 3 setting, kill 15–34%.

## Đánh giá: bước nhảy lớn nhất của nhánh value-based
| Run (VDN) | S_B hard | win | kill | death |
|---|---:|---:|---:|---:|
| **vdn_geo** (imitation + ranking) | **0.939** | 100% | 93.0% | 54.1% |
| `vdn_heur13c` (v13 curriculum) | 0.250 | 4% | 2.4% | 20.6% |
| `vdn_combat` (combat + random) | 0.434 | 0% | 0% | ~0% |
| `vdn_maddpg_heur` (MADDPG, draw) | 0.459 | 0% | 0% | 1.2% |
| `vdn_heur13` / `vdn_heur2` | 0.071 / 0.108 | 0–6% | — | — |

- Chỉ thêm **aux loss imitation + ranking từ teacher** (không đổi đối thủ, không thêm shaping) đã đưa VDN từ 0.25 lên **0.939** — vượt trần cũ 0.459 gấp đôi, và tiệm cận bản gốc của nhóm bạn (v4 0.943).
- Lần đầu nhánh VDN **thắng 100% trước staff** với kill 93% (không phải nhờ hoà).
- Death 54.1% ở hard: vẫn đánh đổi quân, nhưng giờ đổi được thắng lợi.

## Kết luận
- Xác nhận chẩn đoán trước đó: value-based **không thiếu đối thủ, thiếu tín hiệu học**; teacher guidance chính là tín hiệu đó.
- `vdn_geo` là ứng viên value-based số 1 của nhóm (0.939), chỉ kém `maddpg_combat_selfplay` 0.967 và `mappo_heur13c_combat` 0.956.
- Các run `*_geo_full` (thêm engagement replay + survivor/outcome) đang chạy để xem có vượt 0.94 không.
