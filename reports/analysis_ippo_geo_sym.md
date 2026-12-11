# ippo_geo_sym — IPPO teacher imitation + symplay (valid)

Config: như `ippo_geo` (imitation 0.2, curriculum, critic local) + `SYMPLAY=0.5` — mỗi episode hoán đổi phe đỏ/xanh của learner. S_B = **0.964** (hard 0.964 / transfer 0.954).

## Kết quả
| setting | opp | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| hard | base_policy | 50 | 50 | 0 | 0 | 96.12 | 31.75 | 3.03 | 397 |
| easy | base_policy | 20 | 20 | 0 | 0 | 96.05 | 45.56 | 2.11 | 393 |
| transfer | base_policy | 50 | 50 | 0 | 0 | 97.75 | 44.10 | 2.22 | 282 |
| cả 3 | random | — | 100% | 0 | 0 | 99.9–100 | 0.00 | — | 68–97 |

## So sánh
| IPPO | hard | transfer |
|---|---:|---:|
| **ippo_geo** (không symplay) | 0.961 | **0.964** |
| **ippo_geo_sym** | **0.964** | 0.954 |
| ippo_geo_combat | 0.933 | 0.941 |

- Symplay đổi **+0.003 hard / −0.010 transfer** — đúng pattern của MAPPO symplay: hard nhích lên, transfer giảm vì death tăng (31.75% → 44.10% ở nhánh transfer).
- Episode dài hơn (397 bước so với ~300 của các bản không symplay) do policy bị "trung hoà" giữa hai phe, kém quyết liệt hơn ở vai đỏ.

## Kết luận
- Symplay với IPPO **không tạo ra cải thiện thực chất**; cả hai bản IPPO đều dưới MAPPO cùng cấu hình.
- IPPO vẫn hữu ích làm đối thủ đa dạng trong bảng (ippo_geo_combat xếp 4/11 ở tournament), nhưng không phải ứng viên nộp bài.
- Kết hợp với kết quả duel: symplay chỉ có giá trị **đối kháng** (mappo_geo_sym vô địch 11×11), không có giá trị **S_B**.
