# vdn_geo_replay — VDN + guidance + engagement replay only (valid)

Config: `VALUE_ALGO=vdn`, v13 curriculum, imitation 0.2 + ranking 0.8 + **chỉ engagement replay** (không shaping). S_B = **0.419** (hard 0.400 / transfer 0.419).

## Kết quả
- Hard vs base: win 36%, draw 4%, thua 60%, kill 56.2%, death 60.2%, 479 bước → 0.400.
- Easy vs base: draw 80%, thua 20%, kill 0.1%, death 1.1% → 0.099.
- Transfer vs base: draw 72%, thua 24%, kill 0.6%, death 1.9% → 0.419.
- Vs random: 98–100% thắng, kill 8–82%.

## Đánh giá: replay là thủ phạm
| VDN | S_B hard | kill | death |
|---|---:|---:|---:|
| **vdn_geo** (imitation + ranking) | **0.939** | 93.0% | 54.1% |
| **vdn_geo_replay** (+ engagement replay) | **0.400** | 56.2% | 60.2% |
| vdn_geo_full (+ replay + shaping) | 0.262 | 3.7% | 9.8% |

- Chỉ thêm engagement replay đã kéo 0.939 → 0.400. Đây là yếu tố phá chính.
- Kill vẫn còn (56% ở hard) nhưng easy/transfer sụp về lối hoà (kill <1%).
- Với batch 8, việc thay tới 2/8 mẫu bằng transition "quanh cửa sổ thương vong" làm lệch phân phối TD và phá cân bằng với imitation.

## Kết luận
- **Engagement replay là thành phần có hại** trong codebase của ta (khác notebook gốc của nhóm bạn — họ dùng replay 4096 + batch lớn hơn).
- Chờ `vdn_geo_shaping` để xác nhận shaping có hại hay không; nếu shaping trung tính thì công thức cuối chỉ nên là imitation + ranking.
