# vdn_qmix_scale81 — QMIX reward ×81 (valid, random opponent)

Config: `VALUE_ALGO=qmix`, `REWARD_SCALE=81`, `BASE_MIX_PROB=0`, còn lại mặc định. S_B = **0.433** (hard 0.433 / easy 0.319).

## Tốt ở đâu
- **Cao nhất trong các value-based hợp lệ**, ngang `qmix_rand_nopen` 0.439; hơn hẳn VDN scale81 0.210 và `vdn_rand_qmix` 0.252.
- **Easy policy không còn sụp:** S_B easy 0.319 (win 8%, draw 42%, death 13.5%) — khác hẳn VDN scale81 (0.003).
- Rất khó bị giết: death hard 4.8%, easy 13.5%; hard vs random death 0.17%.
- Random rows gần tuyệt đối: hard random 100% win, easy random 100%, transfer random 98%.

## Chưa tốt ở đâu
- Hard vs base: **draw 68%**, thắng 8%, thua 24%, kill 1.7%, episode 492 bước (sát timeout 500) → S_B 0.433.
- Easy vs base: draw 42%, thua 50%, kill 0.27%.
- Kill rate cực thấp ở mọi dòng vs base → không thể vượt 0.5 dù sống tốt.

## Nguyên nhân khả dĩ
- Reward scale ×81 giúp QMIX học nhanh và ổn định hơn hẳn (mixer hội tụ), nhưng policy vẫn hội tụ về **cân bằng kéo dài trận**: `ATTACK_PENALTY=-0.02` phạt mỗi đòn đánh, không có thưởng giết → đứng ngoài giao chiến tới timeout là tối ưu cục bộ.
- QMIX monotonic + 81 agent: mixer khó biểu diễn “focus fire” nên kill tập thể gần như không hình thành.
- Draw 68% nghĩa là 2/3 trận kết thúc hòa sau 492 bước — chi phí cơ hội rất lớn so với win (0.8 điểm mỗi trận).

## Đề xuất (đã queue)
- `qmix_scale81_nopen` (đang chạy) — bỏ attack penalty để phá chế độ không đánh.
- `qmix_scale81_step005` — step −0.005 để phạt kéo dài trận, trực tiếp nhắm 68% draw.
