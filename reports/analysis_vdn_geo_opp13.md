# vdn_geo_opp13 — VDN + guidance vs v13-only opponent (valid)

Config: `VALUE_ALGO=vdn`, `OPPONENT_MODE=heuristic13` (**không trộn random**), imitation 0.2 + ranking 0.8. S_B = **0.927** (hard 0.927 / transfer 0.777).

## Kết quả
- Hard vs base: **win 100%**, kill 99.3%, death 72.6%, 230 bước → 0.927.
- Easy vs base: win 95%, kill 98.3%, death 81.4% → 0.733.
- Transfer vs base: **win 82%**, draw 2%, kill 97.2%, death 84.2% → **0.777**.
- Vs random: 100% thắng, kill 96–98%.

## Đánh giá: bỏ mix random cũng là một đòn bẩy
| VDN | S_B hard | transfer | opponent |
|---|---:|---:|---|
| vdn_geo | 0.939 | 0.353 | curriculum (v13+random) |
| **vdn_geo_opp13** | 0.927 | **0.777** | **v13 thuần** |
| vdn_geo_floor | 0.930 | 0.748 | curriculum + sàn |
| vdn_geo_b16_floor | 0.705 | 0.865 | curriculum + sàn + batch 16 |

- Đổi sang đối thủ v13 thuần cho **hard gần như giữ nguyên** nhưng **transfer tăng 0.353 → 0.777** — tương đương bản có sàn guidance (0.748).
- Nghĩa là phần "random trộn vào" huấn luyện làm policy chuyên biệt hoá hard, giảm khả năng chuyển setting; với teacher đã đủ mạnh, mix random không cần thiết.

## Kết luận
- Hai cách độc lập đều cải thiện transfer: **sàn guidance** hoặc **bỏ mix random**. Có thể kết hợp cả hai ở vòng sau (`heuristic13` + floor).
- Hard tốt nhất vẫn là 0.939 (`vdn_geo`) và 0.966 (`vdn_geo_shaping`); transfer tốt nhất là 0.865 (`b16_floor`) trong nhánh VDN.
