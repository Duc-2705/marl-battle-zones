# mappo_rand_coma — COMA, random opponent (valid)

Config: `CRITIC_MODE=coma`, `BASE_MIX_PROB=0`. S_B = **0.206** (hard 0.017 / easy 0.206).

## Tốt ở đâu
- Hard vs random: thắng 100%, kill 95.7%, death 1.4%.
- Easy vs random: thắng 100%, kill 94.9%.
- Transfer random: thắng 100%, kill 93.3%.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 17.5%, death **99.98%**, chỉ 59 bước — chết gần như ngay.
- Easy→hard vs base: thắng 14%, kill 63.7%, death 77.9% → S_B 0.206.
- Easy vs base trên easy: thua 100%, kill 73.0%, death 86.5%.
- Episode vs random kéo dài ~497–500 bước dù kill 93–96% — dứt điểm rất chậm.

## Nguyên nhân khả dĩ
- COMA không có base-init: counterfactual critic Q(s,a) cần nhiều dữ liệu; với random opponent tín hiệu yếu, advantage lệch → policy lao vào chết khi gặp base.
- Trước đây COMA + base-init đạt 0.97–0.98, nhưng base-init giờ bị cấm; bản thân COMA không tự hội tụ trong 55 phút.
- Episode 500 bước vs random cho thấy policy cũng không học được cách kết thúc trận.

## Đề xuất
- **Không queue thêm COMA** trong protocol baseline-free. Kết luận: COMA chỉ khả thi khi có base-init (không còn được phép), nên loại khỏi hướng chính.
