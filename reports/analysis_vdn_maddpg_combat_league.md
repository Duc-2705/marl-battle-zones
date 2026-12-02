# vdn_maddpg_combat_league — MADDPG combat + league (valid)

Config: notebook MADDPG combat của thành viên, easy 30 / hard 25, đối thủ **league**: 20% random + 80% lấy đều từ pool 5 snapshot của chính run (chụp mỗi 5 phút sau phút thứ 2). S_B = **0.924** (hard 0.924 / easy 0.138). Training 3301 s.

## Tốt ở đâu
- **Hard vs base: thắng 100%**, kill 99.8%, death 76.2%, 74 bước → **S_B 0.924**.
- Vs random tuyệt đối: 100% win, kill ~100%, death 0%.

## Chưa tốt ở đâu
- **Easy (transfer) sụp:** thắng 12%, thua 86%, kill 28.9%, death 94.5% → S_B 0.138 (tệ nhất trong các bản combat).
- Death vs base cao (76.2%) — chiến thuật đổi quân, kém hơn self-play (32.8%).

## So sánh 6 run cùng họ combat (tất cả hợp lệ)

| run | đối thủ | budget | S_B hard | S_B transfer | death (base) |
|---|---|---|---|---|---|
| 25/25 seed0 | random | 25/25 | 0.607 | 0.222 | 91.5% |
| 25/25 seed1 | random | 25/25 | 0.930 | 0.264 | 69.4% |
| 30/25 seed0 | random | 30/25 | 0.933 | 0.828 | 66.8% |
| 30/25 seed1 | random | 30/25 | 0.194 | 0.601 | 97.3% |
| 30/25 seed0 | **selfplay** | 30/25 | **0.967** | 0.477 | **32.8%** |
| 30/25 seed0 | **league** | 30/25 | 0.924 | 0.138 | 76.2% |

- **Self-play là biến thể tốt nhất**: hard 0.967 và death thấp nhất (32.8%) — vừa thắng nhanh vừa giữ quân.
- **League** vẫn đạt hard 0.92 nhưng đánh đổi quân nhiều và làm easy-transfer tệ đi.
- Cả hai đều chưa vượt qua được vấn đề gốc: **dòng easy-transfer rất bấp bênh** (0.14–0.83) và phương sai theo seed lớn.

## Nguyên nhân khả dĩ
- League trộn 20% random khiến phân phối đối thủ phân tán; actor hard ổn nhưng actor easy (map cố định, ít đa dạng) học lệch.
- Self-play tạo đối thủ mạnh dần đúng mức, giúp cả hai setting hội tụ chiến thuật giữ quân.

## Đề xuất (đã queue)
- `maddpg_combat_selfplay_seed1` (đang chạy) — kiểm định độ ổn định.
- `maddpg_combat_selfplay_b3520` — self-play + easy 35 / hard 20: nhắm trực tiếp dòng easy-transfer đang yếu.
- Loại league khỏi ứng viên submission trừ khi cần đối thủ đa dạng cho Subtask B.
