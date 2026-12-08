# vdn_maddpg_geo_full — MADDPG (discrete) + guidance + replay + shaping (valid)

Config: `VALUE_ALGO=maddpg`, v13 curriculum, imitation 0.2 + ranking 0.8 + engagement replay + survivor 2.0 / outcome 0.6. S_B = **0.321** (hard 0.315 / transfer 0.321).

## Kết quả
- Hard vs base: win 14%, draw 34%, thua 52%, kill 0.8%, death 33.4%, 399 bước → 0.315.
- Easy vs base: win 10%, draw 30%, thua 60%, kill 1.0%, death 12.7% → 0.330.
- Transfer vs base: draw 40%, thua 50%, kill 1.3%, death 20.4% → 0.321.
- Vs random: 100% thắng, kill 30–42%.

## Đánh giá
- Tốt hơn MADDPG + v13 thuần (`vdn_maddpg_heur13` 0.376? tương đương) và hơn bản `maddpg_heur` 0.459? — không: 0.321 < 0.459.
- Kill trước base gần 0 (0.8–1.3%) → vẫn là "hoà nuôi điểm" (draw 30–40%), death vừa.
- Trong nhóm full: QTRAN 0.484 > VDN 0.357 > **MADDPG 0.321** > QPLEX 0.265 > QMIX 0.036.

## Kết luận
- Bản full không giúp MADDPG vượt trần cũ (0.459) chứ chưa nói tới `maddpg_combat_selfplay` 0.967.
- Kết thúc vòng 28: **cấu hình tối giản imitation+ranking là đòn bẩy thật** (VDN 0.939, MAPPO 0.981); bản full chỉ nên bỏ hoặc thử tách riêng từng thành phần với hệ số nhỏ.
