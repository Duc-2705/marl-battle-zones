# vdn_qtran_geo_floor — QTRAN + guidance floors (valid)

Config: `VALUE_ALGO=qtran`, v13 curriculum, imitation 0.2→**0.02**, ranking 0.8→**0.08**. S_B = **0.934** (hard 0.927 / transfer 0.934).

## Kết quả — thắng 100% ở cả ba setting
- Hard vs base: **win 100%**, kill 99.8%, death 72.7%, 126 bước → 0.927.
- Easy vs base: win 100%, kill 97.9%, death 63.8%, 354 bước → 0.934.
- Transfer vs base: **win 100%**, kill 99.3%, death 65.2%, 172 bước → **0.934**.
- Vs random: 100% thắng, kill 97–99%.

## Đánh giá: sàn guidance lại thắng
| QTRAN | S_B hard | S_B transfer |
|---|---:|---:|
| vdn_qtran_geo (decay về 0) | 0.930 | 0.673 |
| **vdn_qtran_geo_floor (sàn)** | **0.927** | **0.934** |
| vdn_qtran_geo_full (replay+shaping) | 0.484 | 0.189 |

- Hard giữ nguyên (0.927 vs 0.930) nhưng **transfer tăng 0.673 → 0.934** — mức transfer cao nhất toàn dự án (vượt cả `mappo_geo` 0.964? không, 0.934 < 0.964, nhưng là cao nhất của value-based).
- **Thắng 100% ở cả easy, hard và transfer** — lần đầu một model value-based của ta làm được điều này.
- Death 64–73%: vẫn đánh đổi quân nhưng thắng tuyệt đối.

## Kết luận
- **Sàn guidance là cải tiến cấu trúc quan trọng nhất của vòng 30**, tác dụng với cả VDN và QTRAN, chủ yếu ở transfer.
- Ứng viên value-based tốt nhất hiện tại: **`vdn_qtran_geo_floor`** (0.927 hard / 0.934 transfer, 100% win).
- Chờ `vdn_qtran_geo_b16`, `vdn_qtran_featq` để hoàn tất bức tranh.
