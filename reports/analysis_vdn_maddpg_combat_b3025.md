# vdn_maddpg_combat_b3025 — MADDPG combat, easy 30 / hard 25 (valid)

Config: notebook của thành viên (`maddpg_discrete`, CombatActor + mask + reward chiến đấu), chỉ đổi budget `easy 30 min / hard 25 min`. S_B = **0.933** (hard 0.933 / easy 0.828). Training 3300 s.

## Tốt ở đâu
- **Hard vs base: thắng 100%**, kill 99.9%, death 66.8%, chỉ 69 bước → S_B 0.933.
- **Easy (transfer) vs base: thắng 88%**, kill 96.8%, death 73.3%, 161 bước → S_B 0.828 (trước đó chỉ 0.222).
- Vs random tuyệt đối: hard/easy/transfer đều 100% win, kill ~100%, death ~0.07%.
- **Đây là kết quả hợp lệ cao nhất từ trước tới nay**, vượt IPPO self-play step −0.01 (0.909) và bản 25/25 của chính notebook này (0.607).

## Chưa tốt ở đâu
- Death vs base vẫn cao (66.8% hard, 73.3% easy) — thắng bằng cách đánh đổi quân, đánh nhanh (69–161 bước).
- Nếu đối thủ giỏi hơn base hiện tại, chiến thuật “lao vào” có thể bị trừng phạt.

## Nguyên nhân: +5 phút cho easy đổi toàn bộ cục diện
- Easy là map cố định → policy học combat nhanh; 30 phút đủ để hội tụ kỹ năng tấn công/phối hợp.
- Hard map ngẫu nhiên nhưng chỉ cần 25 phút: policy khởi đầu từ hành vi tốt hơn (không cần học lại từ đầu), kết quả hard vẫn 100% win.
- Ở bản 25/25, actor easy yếu (0.222) kéo S_B xuống 0.607; +5 phút cho easy nâng cả hai dòng.
- Xác nhận: **phân bổ thời gian là đòn bẩy mạnh nhất** đối với notebook combat này, mạnh hơn mọi thay đổi hyperparameter đã thử.

## Đề xuất (đã queue)
- `maddpg_combat_b3520` — easy 35 / hard 20 (tổng 55 phút): kiểm tra xu hướng “tăng thời gian easy còn cải thiện”.
- `maddpg_combat_b3025_seed1` — cùng cấu hình, seed 1: kiểm định độ ổn định của 0.933.
