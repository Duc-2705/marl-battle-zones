# mappo_rand — random opponent, default shaping (valid protocol)

Config: `BASE_MIX_PROB=0`, shaping mặc định. S_B = **0.472** (hard 0.353 / easy 0.472).

## Tốt ở đâu
- Hard/easy vs random: thắng **100%**, kill 100%, gần như không chết; episode 38–41 bước.
- Transfer random: 100% thắng, kill 100%.
- Easy vs base trên easy: thắng 75% — policy vẫn có kỹ năng cơ bản.

## Chưa tốt ở đâu
- Hard vs base: chỉ thắng 32%, **death 93.1%**, kill 82.2%, 289 bước.
- Easy→hard vs base: thắng 46%, death 89.8% → S_B easy 0.472.
- S_B 0.472 — thấp hơn rất nhiều so với các run cũ dùng baseline làm đối thủ (0.99), nhưng đây là baseline hợp lệ đầu tiên.

## Nguyên nhân khả dĩ
- Training chỉ với random → policy học cách áp đảo đối thủ yếu, không học được chiến thuật trước đối thủ mạnh như base.
- Death 93% trước base cho thấy policy lao vào giao chiến mà không giữ quân.
- Đây là giới hạn cố hữu của random-only; cần cơ chế tạo đối thủ mạnh hơn **mà không dùng baseline** (self-play/league) hoặc shaping dạy combat.

## Đề xuất
- Chưa queue thêm cho config gốc; `mappo_rand_nopen` (đã xong) cho thấy bỏ attack penalty cải thiện mạnh. Hướng tiếp theo nên là **self-play** (dùng checkpoint của chính mình làm đối thủ) — cần code, sẽ đề xuất riêng.
