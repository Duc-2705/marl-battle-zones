# vdn_qtran_bigreplay — QTRAN + replay 4096 + batch 24 + n-step 3 (valid)

Config: QTRAN, floors 0.03/0.08, `VDN_BATCH=24`, `VDN_REPLAY=4096`, `NSTEP=3`, không shaping. S_B = **0.926** (hard 0.926 / transfer 0.330).

## Kết quả
- Hard vs base: **win 100%**, kill 98.0%, death 71.7%, 243 bước → 0.926.
- Easy vs base: win 10%, kill 65.5%, death 95.6% → 0.112.
- Transfer vs base: win 30%, kill 68.1%, death 86.6% → 0.330.
- Vs random: 100% thắng.

## Đánh giá
| QTRAN | hard | transfer |
|---|---:|---:|
| **qtran_floor_b16** (kỷ lục) | **0.976** | **0.944** |
| qtran_v19cfg (n-step + shaping) | 0.938 | 0.336 |
| **qtran_bigreplay** (n-step, không shaping) | 0.926 | 0.330 |
| vdn_bigreplay (cùng cấu hình, VDN) | 0.194 | 0.044 |

- Với QTRAN, n-step + replay lớn **không sụp hard** như VDN (0.926) nhưng **transfer vẫn hỏng** (0.330).
- Xác nhận: n-step 3 là thành phần không tương thích — QTRAN chịu được ở hard nhưng mất khả năng chuyển setting.

## Kết luận
- Giữ n-step = 1; replay 512/batch 16 là cấu hình tốt nhất.
