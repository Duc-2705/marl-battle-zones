# vdn_qmix_scale81_step005 — QMIX ×81 + step −0.005 (valid)

Config: `VALUE_ALGO=qmix`, `REWARD_SCALE=81`, `STEP_REWARD=-0.005`, `BASE_MIX_PROB=0`. S_B = **0.395** (hard 0.395 / easy 0.278).

## Tốt ở đâu
- Ít chết nhất trong toàn bộ nhóm value-based: death hard vs base 8.8%, vs random 0.05%; không thua nặng trận nào vs random (draw 96%).
- S_B 0.395 vẫn khá cao so với mặt bằng value-based — nhưng **hoàn toàn đến từ draw**, không có trận thắng nào.

## Chưa tốt ở đâu
- **Kill 0.00% ở cả 6 dòng, win 0% ở cả 6 dòng** → policy thoái hoá “không đánh”.
- Hard vs base: 0% win, **draw 76%**, thua 24%, 483 bước; transfer vs base thua 70%.
- So với `qmix_scale81` (0.433): step penalty làm mất toàn bộ 8% win, biến thành draw.

## Nguyên nhân khả dĩ
- Step reward −0.005 bị nhân bởi `REWARD_SCALE=81` → −0.405/agent/bước; cộng dồn 500 bước ≈ −200. Q-value âm rất lớn, TD error lớn với lr 2e-4 → Q bão hoà/biến dạng, argmax gần như vô nghĩa.
- Hệ quả: policy chọn “không hành động” ở mọi tình huống (kill đúng bằng 0), chỉ hưởng draw — trùng với hiện tượng mất ổn định chứ không phải tối ưu kéo dài trận như kỳ vọng.
- Kết hợp với kết quả `qmix_scale81_nopen` (0.282): mọi thay đổi nhỏ quanh `qmix_scale81` đều làm hỏng hội tụ → cấu hình mặc định có thể nằm rất gần biên ổn định.

## Đề xuất (đã queue)
- `qmix_scale81_selfplay` — giữ nguyên cấu hình đã hội tụ tốt nhất, chỉ đổi đối thủ sang self-play (đòn bẩy lớn nhất từng đưa policy-based lên 0.909), thay vì tinh chỉnh penalty.
- Không dùng step reward > 0.0005 khi đã có reward scale lớn.
