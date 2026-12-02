# vdn_combat — VDN + combat preset (mask, atk 0.4, dead −0.2, step −0.002, approach 0.4) (valid)

Config: `VALUE_ALGO=vdn`, đầy đủ combat preset như MAPPO `rand_combat`, đối thủ random, budget 25/30. S_B = **0.434** (hard 0.000 / easy 0.434).

## Kết quả
- Hard vs base: **thua 100%**, kill 0%, death 100%, chỉ 63 bước.
- Easy (transfer) vs base: **draw 84%**, kill 0%, death 1.6% → 0.434 — toàn bộ điểm đến từ draw.
- **Hard vs random: thua 76%**, draw 24%, kill 0; easy vs random thua 30%, draw 70%; transfer vs random draw 50%.

## Đánh giá: thất bại thật, không phải "gần đạt"
- Kill 0% ở **cả 6 dòng** nghĩa là policy **chưa từng học tấn công**; thua cả random (dù random không phối hợp).
- S_B 0.434 chỉ là hiệu ứng draw (0.8×0.5×0.84 ≈ 0.34) cộng chênh lệch chết nhỏ — **không phản ánh năng lực**.
- Cùng preset MAPPO đạt 0.940 với kill 100% trong 40 bước → khác biệt nằm ở **thuật toán**, không phải reward.

## Nguyên nhân khả dĩ
- Q-learning + action mask: Q của 8 action đánh bị đặt −1e9 khi không có địch kề; với ε-greedy 5% và replay 512, tín hiệu học tấn công quá thưa → Q không bao giờ vượt "stay".
- VDN cộng tuyến tính Q_i, không có mixer để lan truyền tín hiệu kill toàn đội; combo shift-step nhỏ (−0.002) không đủ thúc kết thúc trận.
- Chưa thấy khác biệt với `qmix_scale81_combat` (0.00007): preset combat hiện **không dùng được cho value-based** ở budget 55 phút.

## Đề xuất
- Chờ `qmix_combat` và `qplex_combat` (đang chạy/chờ) để xác nhận mixer không cứu được.
- Nếu cả hai đều kill ~0: kết luận chắc chắn value-based dừng ở `qmix_scale81` 0.433; mọi cải thiện phải đến từ actor-critic.
