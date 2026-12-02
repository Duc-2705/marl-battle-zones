# vdn_maddpg_combat_selfplay_b3520 — self-play, easy 35 / hard 20 (valid)

Config: MADDPG combat self-play (snapshot mới nhất của chính run), `easy 35 / hard 20`, seed 0. S_B = **0.612** (hard 0.612 / easy 0.056).

## Kết quả
- Hard vs base: thắng 38%, **draw 52%**, thua 10%, **kill 1.4%, death 1.3%**, đủ 500 bước → 0.612.
- Easy (transfer) vs base: **thua 98%**, kill 44.1%, death 96.6% → 0.056.
- Vs random: thắng 100% nhưng episode dài (500 bước, kill 18.8% hard).

## So với self-play 30/25 (0.967)
- Giảm hard xuống 20 phút khiến policy rơi vào **cân bằng phòng thủ**: gần như không giao chiến (kill 1.4%, death 1.3%), hòa 52% — S_B chỉ còn 0.612.
- Dòng transfer cũng sụp (0.056) dù easy được 35 phút: kéo dài easy không bù được việc hard thiếu thời gian, và self-play làm policy thận trọng hơn.
- Kết luận: với MADDPG combat + self-play, **hard cần ít nhất 25 phút**; 20 phút là dưới ngưỡng hội tụ.

## So sánh đầy đủ self-play (30/25)
| seed | S_B hard | S_B transfer |
|---|---|---|
| 0 | **0.967** | 0.477 |
| 1 | 0.859 | 0.043 |
| (35/20, seed 0) | 0.612 | 0.056 |

- 30/25 self-play: 0.967 / 0.859 — vẫn là cấu hình ổn định nhất.
- 35/20: 0.612 — loại.
