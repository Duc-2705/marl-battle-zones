# vdn_v19cfg — VDN với công thức v19 (replay 4096, batch 24, n-step 3, shaping đầy đủ) (valid)

Config: VDN + floors 0.03/0.08, batch 24, replay 4096, **NSTEP=3**, survivor 2.0, outcome 0.6, **HP-swing 0.8**, **LR 2e-4→5e-5**. S_B = **0.889** (hard 0.889 / transfer 0.158).

## Kết quả
- Hard vs base: win 96%, thua 4%, kill 99.2%, **death 78.3%**, 166 bước → 0.889.
- Easy vs base: win 45%, kill 90.9%, death 96.4% → 0.483.
- Transfer vs base: **thua 90%**, kill 72.5%, death 94.3% → **0.158**.
- Vs random: 100% thắng.

## Đánh giá: công thức v19 không chuyển hoá nguyên khối
| VDN | hard | transfer |
|---|---:|---:|
| `vdn_geo` (imitation+ranking, batch 8) | **0.939** | 0.353 |
| `vdn_geo_imit01` (floors + v13-only) | **0.939** | **0.767** |
| `vdn_rankcond_b16` | 0.952 | 0.564 |
| **vdn_v19cfg** | 0.889 | **0.158** |

- Hard khá (0.889, death 78%) nhưng **transfer sụp còn 0.158** — thua 90% khi chuyển easy→hard.
- Nghi phạm chính vẫn là **n-step 3**: trước đó `vdn_nstep3` (0.071) và `nstep3_te1` (0.349) đều hỏng; lần này có big replay + shaping nên đỡ hơn nhưng vẫn phá transfer.
- Big replay (4096) + batch 24 một mình chưa đủ bù; HP-swing/LR decay không cứu được.

## Kết luận
- **Công thức v19 phụ thuộc vào kiến trúc của họ** (feature+CNN hybrid, aux head dự đoán return per-action) — thiếu các phần đó, n-step + replay lớn không hoạt động.
- Giữ `vdn_geo`/`vdn_imit01` cho VDN; chờ `qtran_v19cfg` và `bigreplay` (không n-step? vẫn có n-step) để xác nhận.
