# mappo_rand_nopen_dead15 — no attack penalty + death -1.5 (valid)

Config: `BASE_MIX_PROB=0`, `ATTACK_PENALTY=0`, `DEAD_PENALTY=-1.5`. S_B = **0.122** (hard 0.122 / easy 0.045).

## Tốt ở đâu
- Hard/easy vs random: thắng 100%, kill 100%, 41–46 bước.
- Transfer random: 100% thắng, kill 100%.

## Chưa tốt ở đâu
- Hard vs base: chỉ thắng 6%, kill 73.7%, death **99.3%**, 129 bước.
- Easy policy vs base: thua 100%, kill 44.8%, death 99.9%, chỉ 66 bước.
- S_B 0.122 — tệ hơn rất nhiều so với `nopen` (death -1.0, S_B 0.695).

## Nguyên nhân khả dĩ
- Phạt chết -1.5 quá nặng khi không có base-init: policy học cách né giao chiến, nhưng khi gặp base thì vẫn bị quét sạch (death ~99%).
- Reward signal lệch: phạt chết lớn lấn át kill reward, policy mất khả năng chiến đấu chủ động.
- Xác nhận lại: death penalty **-1.0 là điểm tối ưu**; tăng lên -1.2/-1.5 đều phản tác dụng trong protocol random-only.

## Đề xuất
- Không queue thêm biến thể death penalty. Giữ `DEAD_PENALTY=-1.0`.
