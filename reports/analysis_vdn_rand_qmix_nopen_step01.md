# vdn_rand_qmix_nopen_step01 — QMIX, random, bỏ phạt đánh + step −0.01 (valid)

Config: `VALUE_ALGO=qmix`, `ATTACK_PENALTY=0`, `STEP_REWARD=-0.01`, đối thủ random. S_B = **0.255** (hard ≈0.0 / easy 0.255).

## Kết quả
- Hard vs base: **thua 100%**, kill 0.17%, death 100%, chỉ **42 bước** — policy lao vào chết ngay.
- Easy (transfer) vs base: thắng 10%, draw 28%, kill 7.7%, death 44.8% → 0.255.
- Vs random: 100% win (hard kill 98.4%; chain dài 378–499 bước).

## Nguyên nhân
- Bỏ attack penalty + phạt step mạnh trên QMIX tạo policy “xông lên” trước đối thủ mạnh, nhưng không có phối hợp giữ quân: chết 100% trong 42 bước khi gặp base.
- Trước random (không phối hợp) thì vẫn thắng tuyệt đối — đúng dấu hiệu overfit vào đối thủ yếu.
- Cùng họ với `vdn_fast`/`qmix_fast`/`vdn_qmix_double_scale81`: các thay đổi quanh QMIX/VDN đều hoặc thoái hoá, hoặc aggressive-suicidal.

## Kết luận
- Nhánh value-based khép lại: `qmix_scale81` 0.433 là tốt nhất; không còn biến thể nào vượt.
- Toàn bộ cải thiện mạnh trong ngày đến từ actor-critic + combat preset (MAPPO rand_combat 0.940) và MADDPG-combat của thành viên (0.93–0.97).
