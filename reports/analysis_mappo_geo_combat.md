# mappo_geo_combat — MAPPO + imitation + combat preset (valid)

Config: v13 curriculum, `GEO_IMIT_WEIGHT=0.2` + combat preset (mask, atk 0.4, dead -0.2, step -0.002, appr 0.4, attack 0). S_B = **0.973** (hard 0.973 / easy 0.964 / transfer 0.955).

## Kết quả
- Hard vs base: **win 100%**, kill 99.2%, death 25.9%, 210 bước → 0.973.
- Easy vs base: win 100%, kill 99.9%, death 36.2%, 68 bước → 0.964.
- Transfer vs base: win 100%, kill 98.2%, death 43.5%, 234 bước → 0.955.
- Vs random: 100% thắng, kill ~100%, 44–89 bước.

## Đánh giá
| Run | S_B hard | death | transfer |
|---|---:|---:|---:|
| **mappo_geo** (imitation thuần) | **0.981** | **17.8%** | 0.964 |
| **mappo_geo_combat** | 0.973 | 25.9% | 0.955 |
| mappo_ippo_geo_combat | 0.965 | 32.0% | 0.963 |
| mappo_heur13c_combat (không teacher) | 0.956 | 43.7% | 0.721 |

- Thêm combat preset vào bản imitation tốt nhất lại **giảm nhẹ** (0.981 → 0.973) vì death tăng 17.8% → 25.9%.
- Transfer cũng giảm nhẹ (0.964 → 0.955).
- Nghĩa là teacher đã cung cấp đủ hành vi chiến đấu; preset chỉ thêm phần thưởng tấn công khiến policy liều hơn.

## Kết luận
- Ứng viên số 1 vẫn là **`mappo_geo`** (0.981, death 17.8%, transfer 0.964).
- Combat preset chỉ nên bật khi **không có teacher** (0.956) hoặc cho IPPO (0.965).
