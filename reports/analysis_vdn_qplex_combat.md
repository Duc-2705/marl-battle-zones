# vdn_qplex_combat — QPLEX + combat preset vs random (valid)

Config: `VALUE_ALGO=qplex`, combat preset (`ACTION_MASK`, `ATK_REWARD=0.4`, `DEAD_PENALTY=-0.2`, `STEP_REWARD=-0.002`, `APPROACH_COEF=0.4`, `ATTACK_PENALTY=0`), `OPPONENT_MODE=random`. S_B = **0.443** (hard 0.245 / transfer 0.443).

## Kết quả
- Hard vs base: win 0%, draw 40%, thua 60%, **kill 0.0%**, death 15.1%, 467 bước → 0.245.
- Easy vs base: win 0%, draw 80%, thua 20%, kill 0%, death 2.2% → 0.418.
- Transfer vs base: win 0%, draw 86%, thua 14%, kill 0%, death 1.1% → 0.443.
- Vs random: **thua hoặc hoà** (hard draw 30% / thua 70%), kill 0%, 500 bước.

## Đánh giá
- Combat preset không giúp QPLEX: policy học "không giao chiến" — **0 kill trên cả 6 row**, kể cả trước random.
- Điểm đến thuần từ draw (80–86% ở easy/transfer).
- Khác với MADDPG + preset (`maddpg_combat` 0.93) và MAPPO + preset (0.94): QPLEX không tận dụng được preset.

## Kết luận
- Trần value-based vẫn do `qmix_scale81` (0.433), `vdn_maddpg_heur` (0.459) và `vdn_heur` (0.245) đại diện; QPLEX + preset đạt 0.443 nhưng bằng draw, không có kill.
