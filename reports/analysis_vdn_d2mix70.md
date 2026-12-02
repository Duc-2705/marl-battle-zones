# vdn_d2mix70 — death -2 + HP/green shaping (value-based)

Config: `DEAD_PENALTY=-2.0`, `HP_SHAPING=0.02`, `GREEN_SHAPING=0.01`, mix 0.7. S_B = **0.449** (hard 0.449 / easy 0.188).

## Tốt ở đâu
- Hard vs random: thắng 100% (kill 30%, không chết) — policy vẫn đánh được đối thủ yếu.
- Hard vs base thắng 24%, kill 9.1% — có chút combat, hơn VDN mix70 không shaping (0%).
- Nhỉnh hơn VDN mix70 (0.316) nhờ mix70 + shaping, nhưng vẫn rất thấp.

## Chưa tốt ở đâu
- Hard vs base: draw 40%, kill 9.1%, 492 bước — thụ động.
- Easy policy transfer tệ: easy→hard vs base thắng 0%, kill 0.3%, draw 28%.
- Easy vs random chỉ thắng 55%, kill 1.7%, draw 30% — ngay cả đối thủ yếu cũng không dứt điểm.
- S_B 0.449, kém xa VDN base-init (0.968).

## Nguyên nhân khả dĩ
- Cùng cơ chế đã thấy ở mappo_d2: phạt chết -2 + thưởng HP/green tạo tín hiệu né tránh; policy học giữ máu/zone thay vì tiêu diệt.
- Với value-based, epsilon-greedy + TD trên team reward khuyếch đại thêm: Q học rằng "không giao chiến" có lợi.
- Xác nhận shaping này phá cả hai family; không phải lỗi riêng MAPPO.

## Đề xuất
- Không đề xuất thêm biến thể d2. Hướng đúng là **bỏ shaping** (đã có `vdn_baseinit_mix70` 0.968) và tập trung vào base-init + mix, KL/curriculum.
