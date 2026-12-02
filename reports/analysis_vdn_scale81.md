# vdn_scale81 — VDN reward ×81 (valid, random opponent)

Config: `VALUE_ALGO=vdn`, `REWARD_SCALE=81`, `BASE_MIX_PROB=0`, các knob khác mặc định. S_B = **0.210** (hard 0.210 / easy 0.003).

## Tốt ở đâu
- **Scale 81 có tác dụng rõ rệt:** S_B 0.210 so với `vdn_rand` 0.029 và `vdn_rand_nopen` 0.010 — tăng gần 7 lần. TD target lớn hơn giúp Q-value thoát khỏi vùng gần 0.
- Hard vs random: thắng 100%, kill 24.5%, death 3.85%.
- Hard vs base: **không chết nhiều** (death 42.4%), cầm cự được 399 bước.

## Chưa tốt ở đâu
- Hard vs base: **kill chỉ 0.12%**, draw **38%**, thua 62% → S_B 0.210.
- Easy policy sụp hoàn toàn: easy vs base thua 100%, kill 3.3%, death **100%**, chỉ 36 bước; easy→hard vs base death 99.75%, 60 bước → S_B easy 0.003.
- Vẫn kém xa mức tốt nhất hợp lệ của value-based: QMIX nopen 0.439.

## Nguyên nhân khả dĩ
- Scale chỉ sửa *độ lớn* tín hiệu, không sửa *hình dạng* reward: `ATTACK_PENALTY=-0.02` vẫn phạt mỗi lần đánh → policy hội tụ về chế độ **sống sót/kéo dài** (kill ~0, draw 38%) thay vì tiêu diệt.
- Easy policy (25 phút, map dễ) học được ít hơn hẳn và chuyển giao sang hard kém; bất đối xứng easy/hard thể hiện rõ ở đây.
- VDN giả định Q_tot = ΣQ_i; với 81 agent và reward thưa, phép cộng không tuyến tính hoá được tín hiệu → cần mixer (QMIX) chứ scale đơn thuần không đủ.

## Đề xuất (đã queue)
- `qmix_scale81_nopen` — ghép 2 đòn bẩy đã từng có tác dụng riêng: scale 81 (cho VDN) + bỏ attack penalty (cho QMIX 0.439).
- `vdn_scale81_step005` — thêm step reward −0.005 để phá chế độ draw 38%.
