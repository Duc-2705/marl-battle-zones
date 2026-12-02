# mappo_ippo_selfplay_step01_combat — IPPO self-play + step −0.01 + mask + attack reward 0.4 (valid)

Config: `CRITIC_MODE=local`, `OPPONENT_MODE=selfplay`, `STEP_REWARD=-0.01`, `ACTION_MASK=True`, `ATK_REWARD=0.4`. S_B = **0.923** (hard 0.923 / easy 0.401).

## Kết quả
- Hard vs base: **thắng 100%**, kill 85.2%, death 62.2%, 484 bước → S_B **0.923**.
- Easy (transfer) vs base: thắng 36%, thua 60%, kill 80.9%, death 83.6% → 0.401.
- Vs random: 100% win, kill 94–96%, death 0%.

## So sánh 3 biến thể IPPO self-play
| biến thể | mask | atk reward | S_B hard | draw vs base |
|---|---|---|---|---|
| step01 (gốc) | ✗ | 0.2 | 0.909 | – |
| step01_mask | ✓ | 0.2 | 0.556 | **86%** |
| step01_combat | ✓ | 0.4 | **0.923** | 0% |

- **Xác nhận giả thuyết:** mask chỉ có lợi khi đi kèm thưởng công kích. Mask một mình tạo cân bằng hoà; thêm +0.4/đòn trúng thì kill tăng vọt (từ 0.5% lên 85.2%) và draw biến mất.
- So với baseline 0.909: hard +0.014 và giữ được 100% win; đây là cấu hình policy-based **tốt nhất của code mình** (không cần notebook ngoài).
- Episode dài hơn (484 vs ~450) và death vs base 62.2% — vẫn là lối đánh đổi quân.

## Đối chiếu với MADDPG combat
- Self-play MADDPG của thành viên: 0.967 (seed0) / 0.859 (seed1) — hard cao hơn nhưng phụ thuộc notebook ngoài và seed.
- `ippo_selfplay_step01_combat` đạt 0.923 trong code của mình, tái lập được bằng spec, nên là ứng viên mạnh cho **policy-based notebook chính thức**.

## Đề xuất
- Chạy thêm 1 seed cho cấu hình này để xác nhận độ ổn định (đã có 1 run).
- Kết quả `mappo_rand_combat` (đang chạy) sẽ cho biết combat preset có lợi cả khi đối thủ random không.
