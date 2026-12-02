# vdn_qmix_scale81_nopen — QMIX ×81, bỏ attack penalty (valid)

Config: `VALUE_ALGO=qmix`, `REWARD_SCALE=81`, `ATTACK_PENALTY=0`, `BASE_MIX_PROB=0`. S_B = **0.282** (hard 0.282 / easy 0.282).

## Tốt ở đâu
- Easy/transfer vs random tuyệt đối: 100% win, kill 42.6% / 31.8%, death <1.2%.
- Easy vs base cải thiện rõ: kill 23.0% (so với 0.27% của `qmix_scale81`), win 14% — chứng tỏ bỏ phạt đánh giúp policy easy dám giao chiến.
- Transfer random 100% win.

## Chưa tốt ở đâu
- Hard vs base: **0% win**, draw 50%, thua 50%, kill 2.2%, death 25.0% → S_B 0.282 (thấp hơn 0.433 của `qmix_scale81`).
- **Hard vs random tệ đi hẳn:** chỉ 46% win, **draw 50%**, kill 1.0% (bản có phạt đánh: 100% win). Policy học đứng yên cả trận.
- So với `qmix_scale81`: bỏ phạt đánh đổi 8% win lấy 50% draw, death hard tăng 4.8% → 25%.

## Nguyên nhân khả dĩ
- Với QMIX + reward ×81, `ATTACK_PENALTY=-0.02` **có lợi**: nó tạo gradient âm khi đánh vô ích, đẩy policy kết thúc trận nhanh hơn; bỏ nó khiến policy trôi về trạng thái “không làm gì” (draw 50% cả với random).
- Kill vẫn ~1–2%: thiếu tín hiệu thưởng cho sát thương, trong khi QMIX monotonic khó hình thành focus-fire ở 81 agent.
- Bản thân draw không bị phạt: hòa sau 500 bước không khác gì thắng trong TD target ngắn hạn nếu không có step cost.

## Đề xuất (đã queue)
- `qmix_scale81_step005` (đang chạy) — phạt bước để phá draw.
- `qmix_scale81_ehp02` — thêm enemy-HP shaping 0.2 để có thưởng dày cho sát thương (đòn bẩy từng giúp VDN: 0.029 → 0.293).
