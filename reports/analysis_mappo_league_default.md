# mappo_league_default — MAPPO vs league of snapshots (valid)

Config: `OPPONENT_MODE=league`, `RANDOM_MIX=0.2`, `BASE_MIX_PROB=0`. S_B = **0.049** (hard 0.049 / easy 0.047).

## Tốt ở đâu
- Hard/easy vs random: thắng 100%, kill 100%.
- Transfer random: 100% thắng, kill 99.95%.

## Chưa tốt ở đâu
- Hard vs base: **thua 98%**, kill 29.8%, death **96.5%**, 438 bước.
- Easy vs base: thua 100%, kill 53.5%, death 100%.
- Easy→hard vs base: thua 100%, kill 46.6%, death 99.7%.
- S_B 0.049 — sụp hoàn toàn, khác self-play MAPPO (0.490 nhờ draw).

## Nguyên nhân khả dĩ
- League trộn snapshot cũ + 20% random → đối thủ không nhất quán; policy không hình thành chiến thuật ổn định, lao vào chết trước base (death ~97–100%).
- Self-play thuần rơi vào draw; league lại rơi vào thua nhanh — cùng thuật toán, hai kiểu thất bại.
- MAPPO central critic không đủ để xử lý phân phối đối thủ thay đổi liên tục trong 55 phút.

## Đề xuất
- Không queue thêm MAPPO league thuần. Nếu muốn cứu league, cần curriculum/ưu tiên snapshot mạnh (PFSP) hoặc giảm `RANDOM_MIX`; nhưng kết quả hiện tại cho thấy self-play + step penalty là hướng đáng thử hơn.
