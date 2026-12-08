# vdn_qmix_geo_full — QMIX + geometry guidance + replay + shaping (valid)

Config: `VALUE_ALGO=qmix`, `OPPONENT_MODE=heuristic13_curriculum`, `GEO_IMIT_WEIGHT=0.2`, `GEO_RANK_WEIGHT=0.8`, `ENGAGEMENT_REPLAY=True`, `SURVIVOR_TRADE_WEIGHT=2.0`, `OUTCOME_BONUS=0.6`. S_B = **0.288** (hard 0.036 / transfer 0.288).

## Kết quả
- Hard vs base: **thua 100%**, kill 36.1%, **death 100%**, 89 bước → 0.036.
- Easy vs base: thua 85%, draw 15%, kill 1.4%, death 4.5% → 0.077.
- Transfer vs base: draw 48%, thua 52%, kill 1.8%, death 5.9% → 0.288.
- Vs random: hard 100% (kill 95.7%), transfer 94%, easy 100% (kill 4.4% — 500 bước).

## Đánh giá
| Run | S_B hard | ghi chú |
|---|---:|---|
| **vdn_geo** (VDN, chỉ imitation+ranking) | **0.939** | thắng 100%, kill 93% |
| vdn_heur13c (QMIX, không teacher) | 0.246 | draw 40% |
| **vdn_qmix_geo_full** | **0.036** | thua 100%, chết sạch trong 89 bước |

- Cùng teacher nhưng QMIX **sụp hoàn toàn** ở hard: kill được 36% nhưng mất sạch quân trong 89 bước — lối chơi lao vào giao tranh không có hậu thuẫn.
- Trước random lại thắng đậm (kill 96%) nhưng easy chỉ kill 4.4% sau 500 bước — hành vi không ổn định giữa các setting.
- Nghi vấn kỹ thuật: aux loss được áp trên `q_all` từng agent trong khi TD loss chạy trên `Q_tot` qua mixer; với QMIX hai gradient này tranh chấp mạnh hơn VDN (mixer phi tuyến) → policy bị kéo lệch.

## Kết luận
- Teacher guidance **không chuyển tự động sang mọi mixer**: VDN hưởng lợi lớn (0.939), QMIX thì hỏng.
- Cần thử QMIX với **chỉ imitation** (không ranking/replay/shaping) — giống cấu hình đã thắng ở VDN — trước khi kết luận QMIX không hợp.
