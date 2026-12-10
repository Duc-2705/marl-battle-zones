# mappo_v19tech_league — MAPPO v19-techniques + league4 PFSP (valid)

Config: như `mappo_v19tech` nhưng đối thủ = `league4` (h1, h2, v13, random) với trọng số PFSP ∝ (1−winrate+0.15)². S_B = **0.851** (hard 0.851 / transfer 0.783).

## Kết quả
- Hard vs base: win 92%, thua 8%, kill 98.4%, **death 83.0%**, 219 bước → 0.851.
- Easy vs base: win 100%, kill 99.4%, death 77.0% → 0.890.
- Transfer vs base: win 82%, kill 98.4%, death 79.3% → 0.783.

## Đánh giá
| MAPPO (cùng bộ kỹ thuật) | đối thủ | hard | transfer |
|---|---|---:|---:|
| **v19tech** | curriculum (v13+random) | **0.953** | **0.944** |
| **v19tech_league** | league4 PFSP | 0.851 | 0.783 |

- League 4 bot + PFSP **giảm cả hai cột** (−0.10 hard, −0.16 transfer) và tăng death hard 43% → 83%.
- Cùng kết luận với bản league của value-based (`vdn_qtran_floor_b16_league` 0.851): pool 4 bot (trong đó 2 bot yếu h1/h2) làm loãng tín hiệu, policy học cách đánh bot yếu thay vì teacher mạnh.

## Kết luận
- **PFSP/league không chuyển hoá** sang pipeline của ta; curriculum v13+random vẫn tốt hơn.
- Còn `ippo_v19tech`, `v19tech_sym`, `v19tech_full` (full = league4 + symplay → dự kiến chịu ảnh hưởng xấu từ league4).
