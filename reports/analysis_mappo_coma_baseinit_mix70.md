# mappo_coma_baseinit_mix70 — COMA cũ + base-init

Config: `CRITIC_MODE=coma`, `INIT_FROM_BASE=True`, mix 0.7 (bản COMA **trước khi sửa** Polyak/lr). S_B = **0.970** (hard 0.950 / easy 0.970).

## Tốt ở đâu
- So với COMA không init (`mappo_coma_mix70`, 0.399): tăng **+0.571** — base-init là yếu tố quyết định.
- Hard vs base: thắng 98%, kill 92%, death 25.9%; hard vs random 100% kill 98.6%.
- Easy→hard vs base: thắng 100%, kill 91.1%, death 21.2% → S_B 0.970.
- Gần bằng MAPPO base-init (0.977) và VDN/QMIX base-init (0.968/0.975).

## Chưa tốt ở đâu
- Episode hard dài 500 bước dù thắng 98% — thắng nhờ điểm/timeout, không dứt điểm.
- Death 21–26% còn cao so với mappo_mix70 (7.8%).
- S_B 0.970 < 0.992; chưa vượt MAPPO thuần.

## Nguyên nhân khả dĩ
- Actor khởi tạo từ base policy cho hành vi hợp lý ngay từ đầu; critic COMA (Q theo action) học được counterfactual baseline thay vì nhiễu.
- Việc episode dài 500 cho thấy policy vẫn thiên về giữ vị trí/điểm hơn là truy đuổi dứt điểm — có thể do critic Q chưa đủ sắc hoặc entropy.
- Bản COMA này dùng target copy cứng + critic lr = actor lr; bản `coma_fix_*` (Polyak, critic lr 1e-3, entropy 0.02) đang pending có thể cải thiện thêm.

## Đề xuất
1. `mappo_coma_fix_bi_m100` — COMA fixed + `INIT_FROM_BASE=True` + mix 1.0: kiểm tra COMA fixed ở phân phối base-only, nơi MAPPO base-init đạt 0.975.
