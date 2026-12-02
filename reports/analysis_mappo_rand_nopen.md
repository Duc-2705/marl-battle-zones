# mappo_rand_nopen — random opponent + no attack penalty (valid protocol)

Config: `BASE_MIX_PROB=0`, `ATTACK_PENALTY=0`. S_B = **0.695** (hard 0.695 / easy 0.291).

## Tốt ở đâu
- Hard vs base: thắng **72%** (so với 32% của `mappo_rand`), kill 96.0% — bỏ attack penalty cải thiện mạnh khả năng chiến đấu.
- Hard vs random: 100% thắng, kill 100%, 37 bước.
- Transfer random: 100% thắng.
- S_B hard 0.695 — cao nhất trong batch valid hiện tại.

## Chưa tốt ở đâu
- Death trước base vẫn **85.5%**; easy policy transfer rất kém: thắng 24%, death 95% → S_B easy 0.291.
- Easy vs base trên easy chỉ thắng 10%, death 96% — easy policy collapse khi gặp base.
- S_B 0.695 < 0.95; death quá cao.

## Nguyên nhân khả dĩ
- Bỏ attack penalty → policy tấn công không do dự, kill cao; nhưng không có cơ chế học giữ quân vì random opponent không trừng phạt đủ.
- Easy policy collapse: ở easy setting, policy học hành vi aggressive nhưng base phản công hiệu quả → thua nặng.
- Death 85–95% là điểm nghẽn cần xử lý: tăng phạt chết hoặc shaping tụ quân.

## Đề xuất
1. `mappo_rand_nopen_dead15` — `ATTACK_PENALTY=0`, `DEAD_PENALTY=-1.5`: giảm death 85% trong khi giữ kill 96%.
2. `mappo_rand_nopen_adv005` — `ATTACK_PENALTY=0`, `ADV_SHAPING=0.05`: thưởng cục bộ đông hơn địch để học đánh hội đồng, kỳ vọng giảm death.
