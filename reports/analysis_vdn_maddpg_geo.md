# vdn_maddpg_geo — MADDPG (discrete) + geometry imitation/ranking (minimal) (valid)

Config: `VALUE_ALGO=maddpg`, v13 curriculum, `GEO_IMIT_WEIGHT=0.2`, `GEO_RANK_WEIGHT=0.8`, không replay/shaping. S_B = **0.216** (hard 0.216 / easy 0.062).

## Kết quả
- Hard vs base: win 0%, draw 34%, thua 66%, **kill 0.0%**, death 20.3%, 453 bước → 0.216.
- Easy vs base: **thua 100%**, death 100%, chỉ 36 bước → 0.062.
- Transfer vs base: thua 100%, kill 12.4%, death 99.3%, 141 bước → 0.048.
- Vs random: hard chỉ thắng 36% (!), easy/transfer 100%.

## Đánh giá
| MADDPG | S_B | ghi chú |
|---|---:|---|
| heuristic v13 thuần | 0.376 | hoà nuôi điểm |
| geo_full (replay + shaping) | 0.321 | hoà |
| **geo minimal** | **0.216** | hỏng, thua cả random ở hard |
| maddpg_heur (v1) | 0.459 | trần cũ |
| maddpg_combat_selfplay | 0.967 | self-play + preset |

- Minimal là bản **tệ nhất**: thua 100% trước base ở easy/transfer, và ở hard chỉ thắng random 36%.
- Aux loss imitation/ranking áp lên actor logits xung đột với critic joint-action của MADDPG — policy vừa không học được teacher vừa mất khả năng cũ.
- MADDPG chỉ mạnh khi dùng **combat preset + self-play** (0.967), không phải teacher.

## Kết luận
- Teacher không chuyển được sang MADDPG; giữ nguyên cấu hình `maddpg_combat_selfplay` làm đại diện MADDPG.
- Tổng kết value-based + teacher tối giản: **VDN 0.939 > QTRAN 0.930 ≫ QMIX 0.517 > QPLEX 0.398 > MADDPG 0.216**.
