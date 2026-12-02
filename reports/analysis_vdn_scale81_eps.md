# vdn_scale81_eps — VDN ×81 + exploration chậm hơn (EPS_END 0.1, decay 100k) (valid)

Config: `VALUE_ALGO=vdn`, `REWARD_SCALE=81`, `EPS_END=0.1`, `EPS_DECAY_STEPS=100000`, đối thủ random. S_B = **0.317** (hard 0.317 / easy ≈0.00).

## Kết quả
- Hard vs base: **0% win, draw 56%**, loss 44%, kill 0%, death 7.1% → 0.317.
- Easy (transfer) vs base: thua 100%, kill 6.5%, death 91.9% → ~0.
- **Hard vs random: draw 92%, win 0%, kill 0%** — gần như chỉ hòa.
- Easy vs random 100% win; transfer vs random 80%.

## Đánh giá
- S_B 0.317 cao hơn `vdn_scale81` (0.210) **chỉ vì draw được tính 0.5 trận thắng**, nhưng chất lượng thực tế tệ hơn: policy **không thắng trận nào trước base**, thậm chí không thắng nổi random (92% draw).
- Đây là biến thể “đứng yên” thứ 6 của nhánh VDN/QMIX ×81: exploration chậm khiến policy bám vào hành vi an toàn, không dám giao chiến.
- Xác nhận: mọi thay đổi quanh `scale81` (nopen, step, fast, dq, combat, eps) đều dẫn tới policy thụ động hoặc phân kỳ; chỉ `qmix_scale81` giữ được hành vi thật (0.433).

## Kết luận
- Không dùng S_B một mình để xếp hạng các run “toàn draw” — cần đọc thêm win% và kill%.
- Nhánh value-based chốt: `qmix_scale81` 0.433 là tốt nhất; các run còn lại chỉ để hoàn thiện bảng.
