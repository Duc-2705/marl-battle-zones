# mappo_coma_selfplay_default — COMA vs self-play snapshot (valid)

Config: `CRITIC_MODE=coma`, `OPPONENT_MODE=selfplay`, `BASE_MIX_PROB=0`. S_B = **0.093** (hard 0.005 / easy 0.093).

## Tốt ở đâu
- Hard/easy vs random: thắng 100%, kill 32–96% (episode 500 bước).

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill **4.5%**, death 99.9%, 95 bước.
- Easy vs base: thua 100%, kill 70.9%, death 100%.
- Easy→hard vs base: thắng 2%, kill 54.3%, death 77.7% → S_B 0.093.
- S_B 0.093, tệ hơn COMA random (0.206) và COMA league (0.126).

## Nguyên nhân khả dĩ
- COMA counterfactual critic không hội tụ trong 55 phút khi không có base-init; self-play chỉ làm đối thủ thay đổi, không giải quyết được critic.
- Hard kill 4.5% trước base: policy gần như không tấn công; death 99.9% là bị quét sạch.
- Cả 3 chế độ đối thủ (random/selfplay/league) đều thất bại → vấn đề nằm ở thuật toán, không ở đối thủ.

## Đề xuất
- Loại COMA khỏi hướng chính trong protocol baseline-free. Không queue thêm.
