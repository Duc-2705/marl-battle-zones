# mappo_ippo_selfplay_step005 — IPPO self-play + step reward -0.005 (valid)

Config: `CRITIC_MODE=local`, `OPPONENT_MODE=selfplay`, `STEP_REWARD=-0.005`, `BASE_MIX_PROB=0`. S_B = **0.586** (hard 0.144 / easy 0.586).

## Tốt ở đâu
- Easy vs base: **thắng 75%, kill 98.1%**, 234 bước (so với self-play không phạt step: draw 70%, kill 0.8%).
- Easy→hard vs base: **thắng 60%, kill 86.8%**, 331 bước → S_B easy **0.586** (trước đó 0.466 toàn draw).
- Hard/easy vs random: 100% thắng, kill ~99%.

## Chưa tốt ở đâu
- Hard vs base: chỉ thắng 4%, death **89.1%**, kill 77.4%, 500 bước → S_B hard 0.144.
- Easy→hard death 80.8%; easy vs base death 88.5% — vẫn đổi quân nhiều.
- S_B tổng 0.586, thấp hơn MAPPO ehp02 (0.880) và focus05 (0.705).

## Nguyên nhân khả dĩ
- Step penalty -0.005 **phá được draw equilibrium**: policy chuyển từ “đứng nhìn” sang tấn công thật, kill tăng vọt.
- Tuy nhiên aggression tăng kéo theo death 80–89%; hard vẫn không đủ sức trước base.
- Đây là minh chứng rõ: vấn đề của self-play IPPO là **thiếu động lực kết thúc trận**, không phải thiếu kỹ năng.

## Đề xuất
- `mappo_ippo_selfplay_step01` (step -0.01) đã có trong pipeline — kiểm tra liệu phạt mạnh hơn có giảm draw thêm mà không tăng death quá mức.
- `mappo_selfplay_steppen` (MAPPO, step -0.005) cũng đang chạy — so sánh central vs local critic dưới cùng cơ chế.
