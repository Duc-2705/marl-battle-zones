# mappo_dead12 — death penalty -1.2 (không base-init)

Config: `DEAD_PENALTY=-1.2`, mix 0.7. S_B = **0.491** (hard 0.043 / easy 0.491).

## Tốt ở đâu
- Easy vs random: thắng 100%, kill 99.8%.
- Hard vs random: thắng 100%, kill 99.8%, gần như không chết.
- Transfer random: thắng 100%, kill 98.7%.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 41.1%, death **97.9%**, 299 bước.
- Easy vs base: chỉ thắng 48%, death 78.6%.
- Easy→hard vs base: thắng 48%, death 78.6% → S_B 0.491.
- S_B 0.491, sụp so với death -1.0 (0.992) và -0.5 (0.926).

## Nguyên nhân khả dĩ
- Phạt chết -1.2 phá cân bằng reward: policy học cách né chết bằng mọi giá nhưng lại thua base (death vẫn 97.9% khi gặp base) — tín hiệu mâu thuẫn.
- Đây là bằng chứng rõ: quan hệ death penalty ↔ hiệu năng **không đơn điệu**; -1.0 là điểm tối ưu cho MAPPO mix70.
- Khi không có base-init, tăng phạt chết không giúp giữ quân mà làm policy mất khả năng chiến đấu.

## Đề xuất
- Không queue thêm biến thể death penalty không base-init. Chỉ còn `dead12_bi` / `nopen_dead15_bi` (có base-init) đáng thử; nếu vẫn kém, chốt death -1.0.
