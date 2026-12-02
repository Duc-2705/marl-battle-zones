# vdn_qmix_combat — QMIX + combat preset (no reward scale) (valid)

Config: `VALUE_ALGO=qmix`, `ACTION_MASK=True`, `ATK_REWARD=0.4`, `DEAD_PENALTY=-0.2`, `STEP_REWARD=-0.002`, `APPROACH_COEF=0.4`, `ATTACK_PENALTY=0.0`, đối thủ random. S_B = **0.00005** — sụp hoàn toàn.

## Kết quả
- **Thua 100% ở cả 6 dòng, kill 0% mọi dòng.**
- Hard vs base: death 99.95%, 58 bước; easy/transfer vs base: chết 99.95%, 58 bước.
- **Thua cả random:** hard/easy/transfer vs random đều thua 100% (draw 0), death 55–58%.

## So sánh 3 thuật toán với cùng combat preset
| thuật toán | S_B | kill (base) | kết luận |
|---|---|---|---|
| MAPPO | **0.940** | 100% (40 bước) | preset phát huy tối đa |
| VDN | 0.434 | 0% (toàn draw) | policy không tấn công |
| QMIX | **0.00005** | 0% | sụp cả trước random |

- Cùng một reward/mask, khoảng cách 4 bậc độ lớn → **giới hạn nằm ở thuật toán value-based**, không phải ở thiết kế reward.
- QMIX tệ hơn VDN: mixer bão hoà khi Q của action đánh bị mask −1e9 và thưởng đánh 0.4 xuất hiện thưa → Q_tot lệch, argmax chọn hành vi chết.

## Kết luận (gần chung cuộc)
- Combat preset **không dùng được cho value-based** ở bất kỳ biến thể nào đã thử: VDN, QMIX (có/không scale81), kể cả khi bỏ scale.
- Value-based dừng ở `qmix_scale81` 0.433; đang chờ `qplex_combat` để đóng lại hoàn toàn (dự kiến cũng thấp).
- Hướng cải thiện duy nhất còn lại cho value-based: đổi cơ chế học (ví dụ distributional/dueling, hoặc bỏ mask) — ngoài phạm vi thời gian hiện tại.
