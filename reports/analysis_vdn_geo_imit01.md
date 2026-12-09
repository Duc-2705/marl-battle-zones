# vdn_geo_imit01 — VDN combo with imitation 0.1 (valid)

Config: v13-only opponent + floors (imitation 0.1→0.01, ranking 0.8→0.08). S_B = **0.939** (hard 0.939 / transfer 0.767).

## Kết quả
- Hard vs base: **win 100%**, kill 98.5%, **death 59.5%**, 298 bước → **0.939**.
- Easy vs base: win 80%, kill 98.6%, death 91.1%, 105 bước → 0.748.
- Transfer vs base: **win 82%**, kill 97.7%, death 87.2% → **0.767**.
- Vs random: 100% thắng, kill 97–99%.

## Đánh giá: dung hoà được hai đòn bẩy bằng cách hạ imitation
| VDN | hard | transfer | death hard |
|---|---:|---:|---:|
| vdn_geo (baseline) | 0.939 | 0.353 | 54.1% |
| vdn_geo_combo (imit 0.2, sàn + v13) | 0.814 | 0.716 | 89.1% |
| **vdn_geo_imit01 (imit 0.1, sàn + v13)** | **0.939** | **0.767** | 59.5% |

- **Cùng cấu hình combo** nhưng imitation 0.2 → 0.1: hard từ 0.814 lên **0.939**, transfer 0.716 → 0.767, death 89.1% → **59.5%**.
- Đây là cấu hình **cân bằng tốt nhất của VDN**: giữ được đỉnh hard (0.939) đồng thời transfer gấp đôi baseline (0.767).
- Xác nhận nguyên nhân combo thất bại trước đó: **imitation quá mạnh** + đối thủ quá mạnh + sàn → policy all-in. Hạ imitation là chìa khoá.

## Kết luận
- `vdn_geo_imit01` là **ứng viên VDN tốt nhất**: 0.939 hard / 0.767 transfer.
- So với `vdn_qtran_geo_floor` (0.927/0.934): QTRAN vẫn tốt hơn về transfer, VDN tốt hơn về hard.
- Bài học tổng: không phải "không thể kết hợp" mà là **phải cân bằng cường độ** — imitation weight là núm điều chỉnh chính.
