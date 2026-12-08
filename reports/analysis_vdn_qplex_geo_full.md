# vdn_qplex_geo_full — QPLEX + guidance + replay + shaping (valid)

Config: `VALUE_ALGO=qplex`, `OPPONENT_MODE=heuristic13_curriculum`, `GEO_IMIT_WEIGHT=0.2`, `GEO_RANK_WEIGHT=0.8`, `ENGAGEMENT_REPLAY=True`, `SURVIVOR_TRADE_WEIGHT=2.0`, `OUTCOME_BONUS=0.6`. S_B = **0.265** (hard 0.265 / transfer 0.080).

## Kết quả
- Hard vs base: win 0%, **draw 42%**, thua 58%, **kill 0.0%**, death 3.0%, 500 bước → 0.265.
- Easy vs base: thua 95%, kill 17.1%, death 42.6% → 0.105.
- Transfer vs base: thua 96%, kill 9.4%, death 38.0% → **0.080**.
- Vs random: 100% thắng, kill 8–31%, 500 bước.

## Đánh giá
| QPLEX | S_B hard | kill | death |
|---|---:|---:|---:|
| vdn_qplex_heur13 (không teacher) | 0.144 | 0.2% | 60.7% |
| **vdn_qplex_geo_full** | **0.265** | 0.0% | 3.0% |
| vdn_qplex_combat (preset + random) | 0.443 | 0.0% | ~1% |

- Cải thiện so với bản không teacher nhưng vẫn **hoà là chính** (draw 42%, 0 kill trước base).
- Transfer sụp (0.080): thua 96%, chết 38%.
- Cùng bản "full" với VDN (0.357) và QMIX (0.288) — cả ba đều quanh 0.26–0.36, xác nhận **bản full không hợp với codebase của ta**.

## Kết luận
- QPLEX + geometry full thấp hơn cả QPLEX + combat preset (0.443).
- Nhánh value-based: chỉ **VDN + imitation/ranking thuần** là đột phá (0.939); các mixer còn lại cần cấu hình tối giản riêng, chưa thử.
