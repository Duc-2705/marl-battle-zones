# vdn_qtran_floor_b16_league — QTRAN + floors + batch 16 vs league (valid)

Config: như kỷ lục `qtran_floor_b16` nhưng `OPPONENT_MODE=league` (pool snapshot của chính run + 20% random). S_B = **0.851** (hard 0.851 / transfer 0.375).

## Kết quả
- Hard vs base: win 92%, thua 8%, kill 99.0%, death 84.4%, 134 bước → 0.851.
- Easy vs base: win 85%, kill 98.8%, death 88.4% → 0.813.
- Transfer vs base: **thua 64%**, kill 82.5%, death 95.6% → **0.375**.
- Vs random: 100% thắng.

## Đánh giá: league yếu hơn curriculum rõ rệt
| QTRAN floor + b16 | đối thủ | hard | transfer |
|---|---|---:|---:|
| **kỷ lục** | curriculum (v13+random) | **0.976** | **0.944** |
| league | snapshot của chính run + random | 0.851 | 0.375 |

- Hard giảm 0.976 → 0.851; transfer sụp 0.944 → 0.375 (thua 64%).
- Lý do: pool self-play của chính run khởi đầu yếu, chỉ có ~50 phút nên snapshot chưa đủ mạnh; 20% random còn làm loãng. Curriculum dùng teacher v13 mạnh từ đầu nên ổn định hơn hẳn.

## Kết luận
- Kỹ thuật league của teammate (v11) **không chuyển hoá** sang pipeline của ta trong 55 phút — cần run dài hơn hoặc pool khởi tạo từ teacher mạnh.
- Giữ curriculum làm đối thủ chuẩn.
- Còn 5 run vòng 35: eps02, dueling ×2, rankcond ×2.
