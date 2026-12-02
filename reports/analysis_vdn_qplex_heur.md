# vdn_qplex_heur — QPLEX vs heuristic bot v1 (valid)

Config: `VALUE_ALGO=qplex`, `OPPONENT_MODE=heuristic`, shaping mặc định. S_B = **0.290** (hard 0.290 / easy 0.290).

## Kết quả
- Hard vs base: thắng 4%, **draw 44%**, thua 52%, kill 1.1%, death 18.6%, 447 bước.
- Easy/transfer vs base: draw 40% / 30%, kill 0%.
- Vs random: hard thắng 100% (kill 26.9%, death 0.35%, 500 bước); **easy vs random thua 60%**; transfer vs random thua 70%.

## Đánh giá
- Lại là policy "đứng yên": kill ~0% trước base, S_B 0.290 chủ yếu từ draw.
- Thắng random nhờ sống sót (kill 27% sau 500 bước), nhưng actor easy còn thua random 60% — chất lượng hướng dẫn của bot v1 kém.
- Trong nhóm v1 heuristic: VDN 0.108 (v2), QMIX 0.007 (v2), QPLEX 0.290, VDN v1 (đang chờ) — đều thấp.

## Kết luận
- Value-based không cải thiện với bất kỳ đối thủ nào; trần 0.433 (`qmix_scale81`) vẫn giữ.
- Các run value heur còn lại (`vdn_heur`, `vdn_qmix_heur`, `vdn_qtran_heur`, `vdn_maddpg_heur`, `vdn_qplex_combat`) đã được giữ đến 05/12 do hết quota — dự kiến cùng mức thấp.
