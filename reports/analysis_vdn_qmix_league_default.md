# vdn_qmix_league_default — QMIX vs league of snapshots (valid)

Config: `VALUE_ALGO=qmix`, `OPPONENT_MODE=league`, `RANDOM_MIX=0.2`, `BASE_MIX_PROB=0`. S_B = **0.302** (hard 0.006 / easy 0.302).

## Tốt ở đâu
- Hard vs random: thắng 100%, kill 96.4%.
- Easy→hard vs base: draw 52%, death 5.5% — sống sót tốt.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 4.96%, death 99.4%, 122 bước.
- Easy vs random: **thắng 15%, thua 55%**, kill 0.9% — thậm chí không đánh được random.
- Easy vs base: thua 70%, draw 30%, kill 0.25%.
- S_B 0.302 chủ yếu nhờ draw; combat gần như bằng 0.

## Nguyên nhân khả dĩ
- QMIX + league không hội tụ: mixer lệch với đối thủ đa dạng, policy chọn né tránh hoặc thua cả random.
- Kill trước base 5%, trước random 0.9%: không có khả năng chiến đấu thực sự.
- Xác nhận QMIX thất bại với self-play/league trong protocol baseline-free.

## Đề xuất
- Loại QMIX khỏi hướng self-play/league. Value-based không cạnh tranh được; tập trung MAPPO/IPPO.
