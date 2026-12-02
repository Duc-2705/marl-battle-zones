# mappo_nopen_dead12 — no attack penalty + death -1.2

Config: `ATTACK_PENALTY=0`, `DEAD_PENALTY=-1.2`, mix 0.7, không base-init. S_B = **0.9652** (hard 0.9652 / easy 0.9450).

## Tốt ở đâu
- Hard vs base: thắng 100%, kill 100%, 43.8 bước.
- Easy policy transfer: thắng 100%, kill 98.4% → S_B 0.945.
- Random hoàn hảo ở cả hai setting.

## Chưa tốt ở đâu
- Hard vs base death **34.8%** — cao hơn cả `nopen` death -1.0 (26.7%).
- Easy→hard death **53.4%**, episode 193 bước.
- S_B 0.9652 < `nopen` (0.973) và `nopen_bi` (0.970).

## Nguyên nhân khả dĩ
- Tăng phạt chết từ -1.0 lên -1.2 **không giảm death** khi không có base-init; policy vẫn lao vào đánh đổi quân.
- Phạt chết mạnh hơn có thể làm tín hiệu reward lệch, policy học “đánh nhanh rồi chết” thay vì giữ quân.
- So sánh: death penalty chỉ hiệu quả khi đi kèm base-init (dead05_bi 27.9%) hoặc ở mức -1.0.

## Đề xuất
- Không queue thêm biến thể không base-init. `nopen_dead12_bi` và `nopen_dead15_bi` đã có trong pipeline để kiểm tra tương tác với base-init.
