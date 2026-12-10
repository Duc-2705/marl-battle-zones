# vdn_qtran_v19cfg — QTRAN với công thức v19 (valid)

Config: QTRAN + floors 0.03/0.08, batch 24, replay 4096, NSTEP 3, survivor 2.0, outcome 0.6, HP-swing 0.8, LR decay. S_B = **0.938** (hard 0.938 / transfer 0.336).

## Kết quả
- Hard vs base: **win 100%**, kill 98.8%, death 60.9%, 214 bước → 0.938.
- Easy vs base: win 35%, kill 89.3%, death 95.8% → 0.372.
- Transfer vs base: **thua 68%**, kill 81.8%, death 93.7% → 0.336.
- Vs random: 100% thắng.

## Đánh giá
| QTRAN | hard | transfer |
|---|---:|---:|
| **`qtran_floor_b16`** (kỷ lục) | **0.976** | **0.944** |
| `qtran_rankcond_b16` | 0.925 | 0.918 |
| **`qtran_v19cfg`** | 0.938 | **0.336** |

- Hard gần bằng baseline (0.938 vs 0.976) nhưng **transfer sụp** (0.336 vs 0.944) — cùng mô-típ VDN.
- Kết hợp n-step 3 + replay 4096 không mang lại lợi ích; giống hệt kết luận cũ: **n-step của họ cần aux head per-action để ổn định**, thiếu phần đó thì phá transfer.

## Kết luận sơ bộ vòng 36
- Hai run v19cfg (VDN 0.889, QTRAN 0.938) đều **dưới kỷ lục** và phá transfer.
- Giả thuyết chính xác hoá: công thức v19 = (feature+CNN hybrid) + (aux return head) + (n-step) + (replay lớn) + (PFSP/symplay); port thiếu aux head thì n-step phản tác dụng.
- Chờ `bigreplay` (không shaping) để xác nhận n-step là thủ phạm, và `mappo_survival` cho policy-based.
