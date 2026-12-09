# vdn_geo_imit01_b16 — VDN imitation 0.1 + floors + v13-only + batch 16 (valid)

Config: v13-only opponent, floors (imitation 0.1→0.01, ranking 0.8→0.08), `VDN_BATCH=16`. S_B = **0.932** (hard 0.932 / transfer **0.907**).

## Kết quả
- Hard vs base: **win 100%**, kill 96.1%, **death 63.6%**, 399 bước → **0.932**.
- Easy vs base: **win 100%**, kill 99.9%, death 74.4%, 88 bước → 0.926.
- Transfer vs base: **win 98%**, kill 98.8%, death 75.9% → **0.907**.
- Vs random: 100% thắng, kill 98–99%.

## Đánh giá: cấu hình VDN cân bằng tốt nhất
| VDN | hard | transfer | death hard |
|---|---:|---:|---:|
| vdn_geo_imit01 (batch 8) | **0.939** | 0.767 | 59.5% |
| **vdn_geo_imit01_b16 (batch 16)** | 0.932 | **0.907** | 63.6% |
| vdn_geo_imit015 | 0.781 | 0.875 | 89.2% |
| vdn_geo_b16_floor | 0.705 | 0.865 | — |
| vdn_qtran_geo_floor | 0.927 | **0.934** | 72.7% |

- Batch 16 cộng với lại giúp transfer **0.767 → 0.907** mà hard gần như không đổi (0.939 → 0.932) — đây là lần đầu một cấu hình VDN giữ được cả hai cột ~0.93.
- **Thắng 100% ở hard và easy, 98% ở transfer** — mức ổn định tốt nhất của toàn nhánh value-based.
- Death 63.6%: vẫn đánh đổi quân nhưng kiểm soát hơn các bản combo trước.

## Kết luận
- **`vdn_geo_imit01_b16` là ứng viên value-based số 1 hiện tại** (0.932 hard / 0.907 transfer), chỉ kém `vdn_qtran_geo_floor` ở transfer 0.027 nhưng hơn ở hard.
- Công thức: VDN + v13-only + floors + imitation 0.1 + batch 16.
- Còn `vdn_geo_imit01_shaping` để xem shaping có đẩy hard vượt 0.94 không.
