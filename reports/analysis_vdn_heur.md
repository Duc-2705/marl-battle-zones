# vdn_heur — VDN vs heuristic v1 (valid)

Config: `VALUE_ALGO=vdn`, `OPPONENT_MODE=heuristic`, shaping mặc định. S_B = **0.245** (hard 0.245 / easy 0.122).

## Kết quả
- Hard vs base: win 0%, draw 40%, thua 60%, kill 1.1%, death 15.6%, 490 bước → 0.245.
- Easy vs base: win 0%, draw 10%, thua 90%, kill 3.1%, death 21.1% → 0.122.
- Transfer vs base: win 0%, draw 26%, thua 74%, kill 2.1%, death 14.8% → 0.191.
- Vs random: 98–100% thắng, kill 6–10%, 500 bước.

## Đánh giá
- Không thắng được trận nào trước base; điểm chủ yếu từ draw 40% ở hard và death vừa phải.
- Trước random thắng nhưng kill rất thấp (~6–10%/500 bước) → đứng yên, không dứt điểm.
- VDN + heuristic v1 (0.245) nằm giữa VDN + v2 (0.108) và VDN + random combat (0.434).

## Kết luận
- Xác nhận lại: value-based không hưởng lợi từ đối thủ heuristic; trần nhóm vẫn là `qmix_scale81` 0.433 và `vdn_maddpg_heur` 0.459 (draw-based).
