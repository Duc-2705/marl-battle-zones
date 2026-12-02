# vdn_qmix_double_scale81 — QMIX ×81 + Double-Q (valid)

Config: `VALUE_ALGO=qmix`, `REWARD_SCALE=81`, `DOUBLE_Q=True`, `BASE_MIX_PROB=0`. S_B = **0.240** (hard 0.000 / easy 0.240).

## Kết quả
- **Hard policy sụp:** vs base thua 100%, death 99.95%, kill 0%, chỉ 82 bước; **vs random thua 82%**, kill 0.1% — policy thoái hoá “không đánh”.
- Easy policy cũng yếu: vs random **thua 60%**, kill 0; transfer vs base draw 40%, thua 60%, kill 0.
- S_B 0.240 chỉ còn nhờ draw ở dòng easy; S_B hard ≈ 0.00005.

## Nguyên nhân khả dĩ
- `qmix_scale81` (0.433) vốn là cực trị nhọn; thêm Double-Q đẩy Q-target vượt ngưỡng ổn định → Q bão hoà, argmax sụp về action cố định (không đánh).
- Cùng dấu hiệu với `qmix_scale81_step005` và `qmix_scale81_fast` (kill 0, draw cao): mọi thay đổi quanh cấu hình QMIX ×81 đều dẫn tới policy “đứng yên”.
- Ngược lại, VDN ×81 + Double-Q (`vdn_double_scale81`) lại rất hung hãn vs random (kill 82%) nhưng chết 100% vs base — hai họ phản ứng trái ngược với cùng một thay đổi.

## Kết luận
- Nhánh value-based hoàn tất: **QMIX ×81 = 0.433** vẫn là tốt nhất; Double-Q không giúp.
- Bất ngờ lớn nhất: notebook MADDPG-combat của thành viên đạt **0.607** — vượt toàn bộ nhánh value-based nhờ CombatActor + reward chiến đấu dày; nên ưu tiên khai thác hướng đó khi có quota.
