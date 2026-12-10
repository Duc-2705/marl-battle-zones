# mappo_ippo_v19tech — IPPO + bộ kỹ thuật v19 (valid)

Config: `CRITIC_MODE=local` + features 33-dim + quadrant head + hard mask + warm start (imit 0.15→0.02). S_B = **0.947** (hard 0.947 / transfer 0.941).

## Kết quả — thắng 100% cả 3 setting
- Hard vs base: **win 100%**, kill 98.4%, death 50.9%, 280 bước → 0.947.
- Easy vs base: win 100%, kill 99.3%, death 52.3% → 0.949.
- Transfer vs base: **win 100%**, kill 98.5%, death 58.0% → 0.941.

## Đánh giá
| Policy (cùng bộ kỹ thuật v19) | hard | transfer |
|---|---:|---:|
| MAPPO `mappo_v19tech` | **0.953** | **0.944** |
| **IPPO `mappo_ippo_v19tech`** | 0.947 | 0.941 |
| mappo_geo (kỷ lục, không kỹ thuật v19) | **0.981** | **0.964** |
| mappo_ippo_geo | 0.961 | 0.964 |

- IPPO gần bằng MAPPO với cùng kỹ thuật (0.947 vs 0.953), thắng 100% mọi setting.
- Vẫn dưới các bản không dùng kỹ thuật v19 (`mappo_geo` 0.981, `mappo_ippo_geo` 0.961).

## Kết luận
- Bộ kỹ thuật v19 **hoạt động ổn định cho cả MAPPO lẫn IPPO** (đều ~0.95, 100% win) nhưng **không vượt** cấu hình teacher thuần.
- Còn `v19tech_sym` — run cuối, quyết định symplay có phải đòn bẩy mới.
