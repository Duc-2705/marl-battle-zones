# vdn_qmix_scale81_combat — QMIX ×81 + combat preset (valid)

Config: `VALUE_ALGO=qmix`, `REWARD_SCALE=81`, `ACTION_MASK=True`, `ATK_REWARD=0.4`, đối thủ random. S_B = **0.00007** — sụp hoàn toàn.

## Kết quả
- **Thua 100% ở cả 6 dòng, kill 0% ở mọi dòng.**
- Hard vs base: death 99.9%, 81 bước; easy/transfer vs base: chết 99.9%, 67 bước.
- **Thua cả random:** hard vs random thua 76% (draw 24%, kill 0); easy vs random thua 100%; transfer vs random thua 100%.

## Nguyên nhân
- `qmix_scale81` (0.433) là cực trị nhọn: thêm bất kỳ thay đổi nào (nopen, step, fast, Double-Q, và nay là mask + atk 0.4) đều làm Q_mix bão hoà → argmax sụp về một hành vi cố định, kill = 0.
- Mask tấn công làm hành vi “không đánh” càng dễ rơi vào: Q của các action đánh bị đẩy về −1e9 khi không có địch kề, và policy không bao giờ học cách tiến vào tầm.
- Đây là lần sụp thứ 5 của nhánh QMIX ×81 — xác nhận không thể chuyển preset combat sang value-based theo cách tương tự policy-based.

## Kết luận
- **Combat preset (mask + atk 0.4 + reward chiến đấu) chỉ hiệu quả với actor-critic**: MAPPO `rand_combat` 0.940, IPPO self-play combat 0.923, MADDPG combat 0.86–0.97.
- Value-based dừng ở `qmix_scale81` (0.433); không đầu tư thêm GPU cho các biến thể combat của VDN/QMIX.
- Vẫn chạy nốt `vdn_scale81_eps` và `vdn_rand_qmix_nopen_step01` để hoàn thiện bảng so sánh.
