# mappo_geo_sym_floor — MAPPO symplay + guidance floor 0.02 (valid)

Config: như `mappo_geo_sym` (imitation 0.2, curriculum, `SYMPLAY=0.5`) nhưng thêm **floor cứng cho geometry guidance**: `GEO_IMIT_MIN=0.02` — trọng số imitation không bao giờ tụt dưới 0.02 trong suốt 55 phút. S_B = **0.968** (hard 0.968 / transfer 0.953).

## Kết quả
| setting | opp | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| hard | base_policy | 50 | 50 | 0 | 0 | 98.96 | 31.06 | 3.19 | 200 |
| easy | base_policy | 20 | 20 | 0 | 0 | 95.56 | 39.94 | 2.39 | 328 |
| transfer | base_policy | 50 | 50 | 0 | 0 | 95.53 | 42.49 | 2.25 | 326 |
| cả 3 | random | — | 100% | 0 | 0 | 99.9–100 | 0.00 | — | 68–103 |

- Hard: thắng 100%, kill 98.96%, death 31.06%, K/D 3.19 — **chỉ số chiến đấu tốt nhất trong nhóm symplay**.
- Transfer tụt còn 0.953 vì death tăng lên 42.5% (so với 36.1% ở `mappo_geo_sym`).

## So sánh trong họ symplay
| MAPPO | hard | transfer |
|---|---:|---:|
| **mappo_geo_sym_floor** | **0.968** | 0.953 |
| mappo_geo_sym | 0.965 | **0.963** |
| mappo_v19tech_sym | 0.954 | 0.948 |
| ippo_geo_sym (IPPO) | 0.964 | 0.954 |

## Kết luận
- Floor 0.02 giúp hard **+0.003** so với symplay trần nhưng mất 0.010 transfer → gần như hoà, không phải bước tiến.
- Điểm đáng giá: death hard 31.06% là mức thấp nhất trong các bản symplay, cho thấy floor giữ được "kỷ luật" của teacher về giữ quân.
- Vẫn **dưới kỷ lục `mappo_geo` 0.981/0.964** (không symplay). Nếu chọn bài nộp theo S_B thuần thì giữ `mappo_geo`; nếu chọn theo sức đối kháng trực tiếp thì `mappo_geo_sym`/`geo_sym_floor` (xem `reports/tournament_round_robin.md`: `mappo_geo_sym` vô địch 11×11).
