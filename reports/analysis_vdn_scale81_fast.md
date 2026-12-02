# vdn_scale81_fast — VDN ×81 + cường độ cao (valid)

Config: `VALUE_ALGO=vdn`, `REWARD_SCALE=81`, `VDN_LR=5e-4`, `VDN_BATCH=32`, `VDN_TRAIN_EVERY=1`, `VDN_WARMUP=256`, `VDN_REPLAY=2000`, `BASE_MIX_PROB=0`. S_B = **0.232** (hard 0.232 / easy 0.221).

## Tốt ở đâu
- **Cân bằng nhất trong họ VDN:** hard 0.232 / easy 0.221 — lần đầu easy không sụp (so với `vdn_fast` easy 0.008, `vdn_scale81` easy 0.003).
- Easy vs random 100% (kill 16.8%); transfer vs random 98% (kill 11.8%).
- Hard vs base: win 2%, draw 36%, death 28% — có win lẻ, không còn thua trắng.

## Chưa tốt ở đâu
- S_B 0.232 vẫn thấp hơn `vdn_fast` (0.289, hard) và xa `qmix_scale81` (0.433).
- **Hard vs random kém bất thường:** chỉ win 50%, thua 38% (các cấu hình tốt đều 100%) → scale + fast đẩy policy lệch khỏi phân phối random.
- Kill vs base vẫn ~0.1–1%, draw 36–30%.

## Nguyên nhân khả dĩ
- Scale ×81 và fast cùng tăng tốc học nhưng theo hai hướng: scale làm gradient TD lớn, fast làm mỗi mẫu được học nhiều lần → policy hội tụ nhanh vào thế trận thận trọng, cân bằng hai setting nhưng đánh đổi khả năng áp đảo random.
- VDN vẫn là trần ~0.29 (hard) / 0.23 (cân bằng); QMIX ×81 vượt trội nhờ mixer.

## Đề xuất
- Không thêm biến thể VDN nữa.
- Chờ `qmix_scale81_fast` (đang chạy) — ứng viên cuối cùng có thể vượt 0.433.
