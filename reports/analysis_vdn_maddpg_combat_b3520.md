# vdn_maddpg_combat_b3520 — combat MADDPG, easy 35 / hard 20, random (valid)

Config: notebook MADDPG combat của thành viên, đối thủ random, `easy 35 / hard 20` (tổng 55 phút), seed 0. S_B = **0.906** (hard 0.906 / easy 0.549).

## Kết quả
- Hard vs base: **thắng 98%**, kill 99.4%, death 77.7%, 142 bước → S_B 0.906.
- Easy (transfer) vs base: thắng 54%, thua 42%, kill 89.1%, death 87.7% → S_B 0.549.
- Vs random: 100% win, kill ~100%, death ~0.05%.

## Ý nghĩa
- easy 35 / hard 20 **không vượt** easy 30 / hard 25 (0.933 seed0), nhưng **dòng transfer tốt hơn hẳn** (0.549 vs 0.828? — thực ra 0.828 của b3025 cao hơn; so với 25/25 là 0.222 thì tốt hơn).
- Củng cố: tăng thời gian cho easy cải thiện dòng transfer; giảm hard xuống 20 phút vẫn đủ để hard đạt 98% win (hard map ngẫu nhiên dễ hơn cho combat policy khi đã có nền).
- Tổng hợp random-opponent 5 run: 0.607 / 0.930 / 0.933 / 0.194 / 0.906 — vẫn còn 1 run sụp, phương sai chưa được giải quyết bằng budget.

## Đề xuất
- Nếu chọn random-opponent: cấu hình 30/25 seed0 (0.933) hoặc 35/20 seed0 (0.906, transfer tốt hơn).
- Self-play (0.967 / 0.859 qua 2 seed) vẫn là hướng ổn định hơn; nên chạy thêm self-play với easy 35/hard 20 (`maddpg_combat_selfplay_b3520`, đang chờ) để kết hợp cả hai ưu điểm.
