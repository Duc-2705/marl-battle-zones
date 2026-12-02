# vdn_qmix_scale81_selfplay — QMIX ×81 + self-play (valid, nhưng hard sụp)

Config: `VALUE_ALGO=qmix`, `REWARD_SCALE=81`, `OPPONENT_MODE=selfplay`, `BASE_MIX_PROB=0`. S_B = **0.289** (hard 0.000 / easy 0.289).

## Tốt ở đâu
- Easy policy ổn: easy vs random thắng 100%; transfer vs random thắng 100%, kill 24.2%.
- Easy (transfer) vs base: win 6%, draw 40%, thua 54%, death 19.1% → S_B easy 0.289.
- Chỉ số S_B tổng 0.289 **hoàn toàn đến từ dòng easy**, không phải từ hard.

## Chưa tốt ở đâu
- **Hard policy sụp hoàn toàn:** vs base thua 100%, death 99.65%, kill 0%, chỉ 145 bước; **vs random cũng thua 100%**, death 63.6%, kill 0%.
- S_B hard = 0.0003 — tệ nhất trong toàn bộ nhóm value-based.
- So với `qmix_scale81` (0.433): self-play làm mất toàn bộ năng lực của hard actor.

## Nguyên nhân khả dĩ
- Self-play với value-based không có cơ chế ổn định: snapshot đối thủ lấy từ chính actor đang phân kỳ → vòng phản hồi độc hại, hard actor thoái hoá (không đánh, chết nhanh).
- QMIX ×81 dù đã hội tụ với random, khi đối thủ đổi phân phối liên tục thì replay buffer cũ trộn với phân phối mới → Q target lệch, mixer sụp.
- Trùng với bằng chứng trước đó: `qmix_selfplay_default` 0.015, `vdn_selfplay_default` 0.220 — self-play chỉ hiệu quả với policy-based on-policy (IPPO 0.909), không hiệu quả với off-policy value-based.

## Đề xuất
- Không thử thêm self-play/league cho value-based.
- Giữ `qmix_scale81` (0.433) làm đại diện value-based tốt nhất; chờ kết quả `vdn_fast`, `vdn_scale81_fast`, `vdn_double_scale81`, `vdn_qmix_double_scale81`, `vdn_scale81_eps`.
