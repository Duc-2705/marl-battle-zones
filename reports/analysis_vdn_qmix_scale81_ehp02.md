# vdn_qmix_scale81_ehp02 — QMIX ×81 + enemy-HP shaping 0.2 (valid)

Config: `VALUE_ALGO=qmix`, `REWARD_SCALE=81`, `ENEMY_HP_SHAPING=0.2`, `BASE_MIX_PROB=0`. S_B = **0.283** (hard 0.059 / easy 0.283).

## Tốt ở đâu
- Easy policy tốt hơn hẳn bản gốc: transfer vs base win 10%, kill 0.32%, death 25.5%; easy vs random 100% win; transfer vs random 98% win, kill 19.0%.
- Shaping có tác dụng ở setting easy → S_B easy 0.283 cao hơn 0.059 của hard.

## Chưa tốt ở đâu
- **Hard policy sụp hoàn toàn:** vs base thua 92%, death 73.2%, kill 0%; **vs random thua 96%, kill 0%** — tệ hơn cả `vdn_rand` (thắng 100% vs random).
- S_B hard 0.059, S_B tổng 0.283 — thấp hơn `qmix_scale81` 0.433.

## Nguyên nhân khả dĩ
- Enemy-HP shaping 0.2 kết hợp reward scale 81 tạo tín hiệu phụ rất lớn → hard training phân kỳ (kill 0, chết nhiều, thậm chí thua random).
- Trong 4 biến thể quanh `qmix_scale81`, đây là biến thể tệ nhất: nopen 0.282, step005 0.395 (thoái hoá), ehp02 0.283 (hard sụp), gốc 0.433.
- Kết luận: `qmix_scale81` là **cực trị nhọn**; mọi shaping/penalty thêm vào đều phá cân bằng đã hội tụ.

## Đề xuất
- Không thêm biến thể shaping quanh QMIX ×81 nữa.
- Chờ kết quả nhóm đòn bẩy khác đã queue: `qmix_scale81_selfplay` (đối thủ mạnh hơn), `vdn_scale81_fast`/`vdn_fast` (cường độ cập nhật), `vdn_qmix_double_scale81` (Double-Q), `vdn_scale81_eps` (exploration chậm hơn).
