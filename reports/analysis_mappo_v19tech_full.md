# mappo_v19tech_full — MAPPO v19-techniques + league4 + symplay (valid)

Config: features + quad + hard mask + warm start + `league4` PFSP + `SYMPLAY=0.5`. S_B = **0.930** (hard 0.930 / transfer 0.871).

## Kết quả
- Hard vs base: **win 100%**, kill 97.7%, death 68.0%, 263 bước → 0.930.
- Easy vs base: win 100%, kill 98.8%, death 72.6% → 0.891.
- Transfer vs base: win 92%, draw 2%, kill 97.3%, death 69.9% → 0.871.

## Đánh giá
| MAPPO (cùng features/mask/warm) | đối thủ | hard | transfer |
|---|---|---:|---:|
| **v19tech** | curriculum | **0.953** | **0.944** |
| v19tech_league | league4 | 0.851 | 0.783 |
| **v19tech_full** | league4 + symplay | 0.930 | 0.871 |

- Symplay **kéo lại** phần thiệt hại của league4 (0.851 → 0.930 hard; 0.783 → 0.871 transfer) nhưng không bằng bản curriculum thuần.
- Death hard 68% — cao hơn v19tech (43%) và mappo_geo (17.8%).

## Kết luận
- **Symplay có tác dụng dương** (cứu được +0.08 hard so với league), đáng thử ghép với curriculum thay vì league4.
- Kỷ lục MAPPO vẫn là `mappo_geo` 0.981/0.964; bản v19tech thuần (0.953/0.944) là bản lai tốt nhất.
- Còn `ippo_v19tech`, `v19tech_sym` — nếu `sym` (curriculum + symplay) > 0.953 thì symplay là đòn bẩy mới cho vòng sau.
