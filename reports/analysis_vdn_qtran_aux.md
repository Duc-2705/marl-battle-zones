# vdn_qtran_aux — QTRAN + aux return head per-action (valid)

Config: QTRAN + floors 0.02/0.08, batch 16, aux loss 0.2 (aux target 1-bước). S_B = **0.934** (hard 0.934 / transfer 0.928).

## Kết quả
- Hard vs base: **win 100%**, kill 98.8%, death 64.7%, 236 bước → 0.934.
- Easy vs base: win 100%, kill 98.0%, death 52.4% → 0.948.
- Transfer vs base: **win 98%**, kill 97.0%, death 52.6% → 0.928.
- Vs random: 100% thắng.

## Đánh giá
| QTRAN | hard | transfer |
|---|---:|---:|
| **qtran_floor_b16** (kỷ lục) | **0.976** | **0.944** |
| **qtran_aux** | 0.934 | 0.928 |
| qtran_rankcond_b16 | 0.925 | 0.918 |

- Aux head sát kỷ lục (0.934/0.928 vs 0.976/0.944) và **thắng 100% ở hard**, nhưng không vượt.
- Chênh lệch chủ yếu ở death hard (64.7% vs 13.5% của bản kỷ lục) — bản kỷ lục giữ quân tốt hơn hẳn.
- Như với VDN: aux target 1-bước không tạo tín hiệu mới đủ mạnh; v19 dùng aux n-step.

## Kết luận tạm
- Aux head **an toàn** (không phá như n-step) nhưng **không cải thiện**.
- Hai run còn lại của vòng: `vdn_aux_b24`, `vdn_qtran_aux_b24` (scale replay lớn), `vdn_qtran_aux_shaping` (aux + shaping) — nếu vẫn dưới 0.976 thì chốt: v19 không port được.
