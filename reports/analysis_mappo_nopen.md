# mappo_nopen — bỏ attack penalty (-0.02 → 0)

Config: `BASE_MIX_PROB=0.7`, `ATTACK_PENALTY=0`. S_B = **0.973** (hard 0.973 / easy 0.916).

## Tốt ở đâu
- Hard vs base: thắng **100%**, kill 100%, episode trung bình chỉ **42.5 bước** — dứt điểm cực nhanh.
- Hard vs random: 100% thắng, kill 100%, 0 chết.
- Easy policy: easy→hard vs base thắng 96%, kill 98.8% → S_B 0.916, tốt hơn easy của mappo_mix70 (0.890).
- S_B 0.973 nằm trong nhóm dẫn đầu, chỉ kém 0.992 do death cao hơn.

## Chưa tốt ở đâu
- Hard vs base death **26.7%** (mappo_mix70: 7.8%) — đổi quân nhiều.
- Easy→hard vs base death 50.9%.
- Điểm S_B bị trừ vì death, dù win/kill hoàn hảo.

## Nguyên nhân khả dĩ
- `attack_penalty=-0.02` vốn phạt mỗi đòn đánh, khuyến khích thận trọng; bỏ nó làm policy lao vào tấn công liên tục → thắng nhanh nhưng chết nhiều.
- Episode 42.5 bước cho thấy policy tìm và diệt địch rất hiệu quả, không còn do dự.
- Đây là trade-off kill-speed vs survival, không phải lỗi học.

## Đề xuất
1. `mappo_nopen_bi` — `ATTACK_PENALTY=0` + `INIT_FROM_BASE=True`: base-init giúp giữ đội hình, kỳ vọng giảm death 26.7% trong khi vẫn kill nhanh.
2. `mappo_nopen_dead12` — `ATTACK_PENALTY=0` + `DEAD_PENALTY=-1.2`: tăng nhẹ phạt chết để bù aggression, kiểm tra liệu có về gần 0.99.
