# mappo_ippo_league_default — IPPO vs league of snapshots (valid)

Config: `CRITIC_MODE=local`, `OPPONENT_MODE=league`, `RANDOM_MIX=0.2`, `BASE_MIX_PROB=0`. S_B = **0.089** (hard 0.082 / easy 0.089).

## Tốt ở đâu
- Hard/easy vs random: thắng 100%, kill ~100%.
- Transfer random: 100% thắng.

## Chưa tốt ở đâu
- Hard vs base: thắng 2%, draw 2%, **thua 96%**, kill 57.3%, death **99.4%**, 117 bước.
- Easy vs base: thua 100%, death 100%, kill 74.3%.
- Easy→hard vs base: thắng 2%, thua 98%, death 98.7%.
- S_B 0.089 — sụp hoàn toàn, khác hẳn self-play IPPO (0.484 nhờ draw).

## Nguyên nhân khả dĩ
- League sample cả snapshot cũ + 20% random → đối thủ không nhất quán; policy không hình thành chiến thuật ổn định, lao vào chết trước base (death ~99%).
- Khác self-play: self-play rơi vào né tránh (draw), league lại rơi vào aggressive/thua nhanh.
- Local critic + đối thủ đa dạng là tổ hợp xấu trong 55 phút.

## Đề xuất
- Không queue thêm IPPO league. Kết luận: IPPO không phù hợp với self-play/league trong protocol baseline-free; chỉ giữ IPPO mặc định làm baseline so sánh.
