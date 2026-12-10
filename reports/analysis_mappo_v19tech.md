# mappo_v19tech — MAPPO + 33-dim action features + quadrant head + hard mask + warm start (valid)

Config: v13 curriculum, imitation 0.15 (warm start 15% budget ở weight 1.0, sàn 0.02), `ACTOR_FEATURES`, `ACTOR_QUADS`, `HARD_LEGAL`. S_B = **0.953** (hard 0.953 / transfer 0.944).

## Kết quả — thắng 100% cả 3 setting
- Hard vs base: **win 100%**, kill 96.0%, death 43.4%, 367 bước → 0.953.
- Easy vs base: win 100%, kill 100%, death 51.3%, **51 bước** → 0.951.
- Transfer vs base: **win 100%**, kill 99.0%, death 54.7% → 0.944.
- Vs random: 100% thắng, kill 100%, 65–76 bước.

## Đánh giá
| MAPPO | hard | transfer | death hard |
|---|---:|---:|---:|
| **mappo_geo** (imitation thuần) | **0.981** | **0.964** | 17.8% |
| **mappo_v19tech** | 0.953 | 0.944 | 43.4% |
| mappo_survival | 0.938 | 0.936 | 61.1% |
| mappo_heur13c_combat | 0.956 | 0.721 | 43.7% |

- Bộ kỹ thuật v19 **hoạt động ở mức khá**: 0.953/0.944, thắng 100% mọi setting, trận hard 367 bước (dài hơn hẳn mappo_geo 261 — đánh chậm mà chắc).
- Vẫn kém `mappo_geo` 0.028 ở hard và 0.020 ở transfer; death cao hơn (43.4% vs 17.8%).
- So với các bản trước, đây là **bản lai v19 tốt nhất cho MAPPO** (hơn survival +0.015 hard).

## Nhận xét
- Features + quad + hard mask + warm start **không phá** policy (khác FeatureQ thuần của value-based) — nhánh CNN vẫn giữ vai trò chính, feature chỉ bổ trợ.
- Warm-start imitation giúp khởi đầu nhanh (easy 51 bước) nhưng không vượt được bản imitation thuần dài hạn.

## Kết luận tạm
- Kỷ lục MAPPO vẫn là `mappo_geo` (0.981/0.964).
- Chờ 4 run còn lại — đặc biệt `v19tech_full` (league4 + symplay) xem phần đối thủ/train 2 phe có tạo khác biệt không.
