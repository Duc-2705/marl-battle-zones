# vdn_geo_shaping — VDN + guidance + survivor/outcome rewards only (valid)

Config: `VALUE_ALGO=vdn`, v13 curriculum, imitation 0.2 + ranking 0.8 + **chỉ survivor 2.0 / outcome 0.6** (không replay). S_B = **0.966** (hard 0.966 / easy 0.036).

## Kết quả
- Hard vs base: **win 100%**, kill 88.2%, **death 22.5%**, 500 bước → **0.966**.
- Easy vs base: **thua 100%**, kill 38.9%, death 100%, 111 bước → 0.036.
- Transfer vs base: **thua 100%**, kill 35.7%, death 97.2%, 178 bước → 0.033.
- Vs random: 100% thắng, kill 25–97%.

## Đánh giá: shaping giúp hard nhưng phá transfer
| VDN | S_B hard | S_B transfer | death hard |
|---|---:|---:|---:|
| **vdn_geo** (imitation + ranking) | 0.939 | **0.353** | 54.1% |
| **vdn_geo_shaping** (+ survivor/outcome) | **0.966** | **0.033** | **22.5%** |
| vdn_geo_replay (+ engagement replay) | 0.400 | 0.419 | 60.2% |
| vdn_geo_full (+ cả hai) | 0.262 | 0.107 | 9.8% |

- Shaping **giúp hard rõ rệt**: thắng 100%, death chỉ 22.5% (tốt nhất nhánh VDN), điểm 0.966.
- Nhưng **transfer sụp hoàn toàn** (thua 100%, death ~100%): policy hard chuyên biệt hoá theo phần thưởng sống sót, không chuyển được sang easy→hard.
- Điều này khác với mục tiêu Subtask B (cần policy làm việc ở cả hai setting).

## Kết luận
- **Shaping có lợi cho hard, replay có hại**: hai thành phần của bản "full" tác động ngược chiều.
- Nếu chỉ nộp **một policy hard**, `vdn_geo_shaping` 0.966 là lựa chọn value-based tốt nhất.
- Nếu cần **transfer**, `vdn_geo` (0.939/0.353) cân bằng hơn — dù transfer vẫn thấp; MAPPO `mappo_geo` (0.981/0.964) vẫn vượt trội ở cả hai.
