# mappo_appr0 — bỏ approach shaping (0.05 → 0)

Config: `BASE_MIX_PROB=0.7`, `APPROACH_COEF=0`. S_B = **0.954** (hard 0.409 / easy 0.954).

## Tốt ở đâu
- Easy policy cực mạnh khi transfer sang hard: easy→hard vs base thắng 100%, kill 100%, death 45.6%, chỉ **44 bước** → S_B 0.954.
- Easy vs random 100% thắng, kill 100%, 48 bước.
- Cho thấy policy có thể học combat trực tiếp rất tốt nếu không bị approach shaping dẫn dắt.

## Chưa tốt ở đâu
- Hard policy thụ động: hard vs base draw 80%, kill 0%, 488 bước; hard vs random draw 98%, kill 0%.
- S_B hard chỉ 0.409 — gần như không tham chiến.
- Transfer random 100% nhưng transfer base 0.954 chỉ nhờ easy policy.

## Nguyên nhân khả dĩ
- Approach shaping (`visible enemy` potential) là tín hiệu dày giúp policy tìm địch. Bỏ nó, hard policy (zone ngẫu nhiên) không có tín hiệu khám phá → camping/draw.
- Easy policy vẫn học được vì địch ở gần và layout dễ; hard cần guidance mới tìm được địch.
- Kết quả đối lập với `mappo_nopen`: bỏ attack penalty thì aggressive, bỏ approach shaping thì passive.

## Đề xuất
1. `mappo_appr10` — `APPROACH_COEF=0.1`, mix 0.7: tăng guidance để hard tìm địch nhanh hơn, xem có vượt 0.992 không.
2. (Cần code, chưa queue) approach coef **theo setting**: 0 cho easy (easy policy đã 0.954) và 0.05–0.1 cho hard — kết hợp điểm mạnh của cả hai. Cần knob `APPROACH_COEF_EASY/HARD` trong `EXP` và truyền vào `train_one_setting`.
