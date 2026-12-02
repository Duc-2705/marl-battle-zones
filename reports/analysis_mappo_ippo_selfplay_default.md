# mappo_ippo_selfplay_default — IPPO vs self-play snapshot (valid)

Config: `CRITIC_MODE=local`, `OPPONENT_MODE=selfplay`, `BASE_MIX_PROB=0`. S_B = **0.484** (hard 0.484 / easy 0.466).

## Tốt ở đâu
- Hard vs base: **draw 88%**, chỉ thua 8%, death 0.2% — gần như không bị tiêu diệt.
- Easy vs base: thắng 60%, draw 35%, death 1.2%.
- Random rows: thắng 100%.

## Chưa tốt ở đâu
- Hard vs base kill chỉ **0.1%**, 500 bước — hai bên đứng nhìn nhau.
- Easy vs base kill 3.2%; random kills chỉ 10–17%, episode 500 bước.
- S_B 0.484 chủ yếu nhờ **draw** (công thức cho draw 0.5 ≈ 0.4 điểm) và death thấp, không phải nhờ thắng.

## Nguyên nhân khả dĩ
- Self-play với local critic tạo **cân bằng né tránh**: cả hai bên học cách không giao chiến để không chết → draw hàng loạt.
- Không có tín hiệu nào phạt việc kéo dài trận; `step_reward=0`, kill reward thưa.
- Đây là hiện tượng reward/metric gaming: S_B cao giả tạo, kill gần 0.

## Đề xuất
1. `mappo_ippo_selfplay_step005` — thêm `STEP_REWARD=-0.005` để phạt kéo dài trận.
2. `mappo_ippo_selfplay_step01` — `STEP_REWARD=-0.01`, kiểm tra liệu phạt mạnh hơn có buộc phải dứt điểm.
3. `mappo_selfplay_steppen` — cùng phạt step cho MAPPO self-play (đề phòng MAPPO cũng rơi vào draw equilibrium).
