# vdn_dueling_b16 — VDN dueling CNN Q + floors + batch 16 (valid)

Config: như `vdn_qtran_floor_b16` nhưng VDN mixer + dueling Q. S_B = **0.932** (hard 0.932 / transfer 0.849).

## Kết quả
- Hard vs base: **win 100%**, kill 89.6%, death 57.5%, 415 bước → 0.932.
- Easy vs base: win 100%, kill 99.8%, death 76.6% → 0.862.
- Transfer vs base: win 90%, kill 97.6%, death 69.1% → 0.849.
- Vs random: 100% thắng.

## Đánh giá: dueling trung tính với VDN, có hại với QTRAN
| Model | hard | transfer |
|---|---:|---:|
| VDN imit01_b16 (không dueling) | **0.932** | **0.907** |
| **VDN dueling_b16** | 0.932 | 0.849 |
| QTRAN floor_b16 (không dueling) | **0.976** | **0.944** |
| QTRAN dueling_b16 | 0.747 | 0.877 |

- Với VDN, dueling **không đổi hard** (0.932) nhưng giảm transfer 0.907 → 0.849.
- Với QTRAN, dueling phá nặng (0.976 → 0.747).
- Kết luận: dueling không mang lại lợi ích trong pipeline 55 phút của ta; lợi ích của teammate (nếu có) đến từ tổ hợp nhiều thay đổi + reward khác.

## Kết luận
- Giữ `AgentQ` CNN chuẩn, `DUELING_Q=False`.
- Còn `rankcond_b16` và `qtran_rankcond_b16` — kỹ thuật cuối của vòng 35.
