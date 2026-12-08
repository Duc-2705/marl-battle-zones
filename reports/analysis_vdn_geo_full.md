# vdn_geo_full — VDN + guidance + replay + shaping (valid)

Config: `VALUE_ALGO=vdn`, `OPPONENT_MODE=heuristic13_curriculum`, `GEO_IMIT_WEIGHT=0.2`, `GEO_RANK_WEIGHT=0.8`, `ENGAGEMENT_REPLAY=True`, `SURVIVOR_TRADE_WEIGHT=2.0`, `OUTCOME_BONUS=0.6`. S_B = **0.357** (hard 0.262 / transfer 0.357).

## Kết quả
- Hard vs base: win 4%, **draw 34%**, thua 62%, kill 3.7%, death 9.8%, 500 bước → 0.262.
- Easy vs base: win 45%, draw 35%, thua 20%, kill 9.3%, death 14.6% → 0.557.
- Transfer vs base: win 22%, draw 22%, thua 56%, kill 8.3%, death 14.9% → 0.357.
- Vs random: 100% thắng cả 3 setting, kill 14–37%, 500 bước.

## Đánh giá: thêm kỹ thuật lại làm hỏng kết quả
| VDN | S_B hard | W/D/L vs base | kill | death | len |
|---|---:|---|---:|---:|---:|
| **vdn_geo** (imitation + ranking) | **0.939** | 100/0/0 | 93.0% | 54.1% | 471 |
| **vdn_geo_full** (+ replay + shaping) | **0.262** | 4/34/62 | 3.7% | 9.8% | 500 |
| vdn_heur13c (không teacher) | 0.250 | 4/34/62 | 2.4% | 20.6% | 500 |

- Chỉ thêm **engagement replay + survivor/outcome shaping** đã kéo VDN từ 0.939 xuống **0.262** — quay lại đúng lối "hoà, không giết ai" như bản không teacher.
- Kill tụt từ 93% → 3.7%; death thấp (9.8%) nhưng vô nghĩa vì không dứt điểm được.
- Nghi vấn: (1) survivor/outcome shaping áp lên team reward làm lệch TD target so với imitation; (2) engagement replay lấy mẫu quanh cửa sổ thương vong nhưng batch chỉ 8 → làm loãng mẫu TD; (3) hệ số 2.0/0.6 lấy từ notebook của nhóm bạn nhưng khung reward của ta khác (có approach shaping, reward = mean per-agent).

## Kết luận
- **Công thức tối ưu là bản tối giản**: imitation + ranking, không replay, không shaping.
- Muốn thử lại phần shaping nên tách riêng từng yếu tố (replay-only, shaping-only) với hệ số nhỏ hơn, thay vì bật cả ba cùng lúc.
