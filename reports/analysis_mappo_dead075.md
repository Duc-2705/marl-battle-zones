# mappo_dead075 — death penalty -0.75

Config: `DEAD_PENALTY=-0.75`, mix 0.7. S_B = **0.9694** (hard 0.9694 / easy 0.4509).

## Tốt ở đâu
- Hard vs base: thắng **100%**, kill **100%**, chỉ 46 bước — dứt điểm cực nhanh.
- Hard vs random: 100% thắng, kill 99.95%, không chết.

## Chưa tốt ở đâu
- Easy policy transfer sụp: easy→hard vs base chỉ thắng 44%, kill 65.8%, death 66.9% → S_B 0.451.
- Easy vs base trên easy thắng 100% nhưng death 31% — vẫn ổn; vấn đề nằm ở transfer sang hard.
- S_B 0.9694 < mappo_mix70 (0.992) và thấp hơn cả `dead05_bi` (0.9721).

## Nguyên nhân khả dĩ
- -0.75 là điểm giữa: hard đủ aggressive để kill 100% nhưng easy policy học hành vi khác, không chuyển giao được sang hard.
- So sánh: -1.0 → transfer 0.890; -0.75 → 0.451; -0.5 → 0.926 (nhưng hard 0.576). Quan hệ không đơn điệu, phụ thuộc tương tác với base-init/hard-init.
- Thiếu base-init nên easy policy không đủ ổn định để transfer.

## Đề xuất
- Không queue riêng cho dead075. Hướng đúng là kết hợp death penalty nhẹ với base-init: `dead05_bi` (0.9721) và đề xuất `dead12_bi` từ phân tích `dead05_bi`.
