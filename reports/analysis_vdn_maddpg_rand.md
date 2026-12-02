# vdn_maddpg_rand — MADDPG rời rạc, đối thủ random (valid)

Config: `VALUE_ALGO=maddpg`, `REWARD_SCALE=1`, `BASE_MIX_PROB=0`. S_B = **0.006** (hard 0.006 / easy 0.001). Training đủ 55 phút (3304 s).

## Tốt ở đâu
- **Easy policy rất mạnh:** easy vs random thắng 100%, kill 67.8%, death 4.8%; transfer easy lên map hard vs random cũng thắng 100%, kill 63.4% — cao nhất trong toàn bộ các experiment value-based về kill.
- Kiến trúc actor-critic chạy đúng: export TorchScript, eval 6 dòng đầy đủ, không lỗi runtime.

## Chưa tốt ở đâu
- **Hard policy thoái hoá:** vs base thua 100%, kill 0%, death 94.2%; **vs random cũng thua 100%**, kill 0%, đánh đủ 500 bước.
- Easy (transfer) vs base thua 100%, death 99.9%, chỉ 113 bước → S_B easy 0.001.
- S_B 0.006 — thấp nhất trong nhóm value/actor-critic, chỉ ngang `vdn_rand_nopen` 0.010.

## Nguyên nhân khả dĩ
- Bất đối xứng rõ: actor train trên **easy (map cố định)** học rất tốt, actor train trên **hard (map random)** phân kỳ. Trong MADDPG, critic hard nhận histogram hành động + state 9×9; với zone ngẫu nhiên, phân phối state đổi mỗi episode, replay buffer cũ nhanh lỗi thời → target Q sai, actor bị đẩy về “không đánh”.
- Actor loss không có baseline/advantage nên phương sai cao hơn PPO; 81 agent chia sẻ policy nhưng histogram chỉ mô tả phân phối tổng, mất thông tin ai đánh ai → khó hình thành phối hợp.
- Giống pattern self-play: off-policy + phân phối đối thủ/map thay đổi nhanh = mất ổn định (VDN/QMIX cũng vậy, chỉ QMIX ×81 trụ được).

## Đề xuất
- Chờ `maddpg_scale81` (đang chạy) xem reward scale có cứu hard như đã cứu VDN (0.029 → 0.210) và QMIX (0.252 → 0.433).
- Nếu `maddpg_scale81` vẫn thoái hoá: không đầu tư thêm GPU cho MADDPG; giữ như một mục “đã thử” trong report với phân tích easy-works/hard-diverges.
