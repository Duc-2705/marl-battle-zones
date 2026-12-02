# vdn_maddpg_combat_seed1 — bản gốc 25/25, seed 1 (valid)

Config: MADDPG combat của thành viên, easy 25 / hard 25, `TRAIN_SEED=1`. S_B = **0.930** (hard 0.930 / easy 0.264). Training 3001 s.

## Kết quả
- **Hard vs base: thắng 100%**, kill 99.85%, death 69.4%, chỉ 85 bước → S_B 0.930.
- Easy (transfer) vs base: thắng 22%, thua 76%, kill 76.1%, death 95.9% → S_B easy 0.264.
- Vs random: 100% win, kill ~100%, death 0.05%.

## Bức tranh đầy đủ sau 4 run cùng họ notebook

| run | seed | budget | hard vs base | S_B hard | S_B transfer |
|---|---|---|---|---|---|
| combat_seed0 | 0 | 25/25 | 60% win | 0.607 | 0.222 |
| combat_seed1 | 1 | 25/25 | **100% win** | **0.930** | 0.264 |
| b3025 | 0 | 30/25 | **100% win** | **0.933** | 0.828 |
| b3025_seed1 | 1 | 30/25 | 14% win | 0.194 | 0.601 |

- **Phân bố lưỡng cực:** hard actor hoặc hội tụ thành “thắng 100%” (2/4 run, S_B ~0.93) hoặc sụp (0.19–0.61). Không có run nào ở khoảng giữa.
- Trung bình S_B hard ≈ 0.67; trung bình best_sb ≈ 0.77; độ lệch chuẩn rất lớn (~0.36).
- Budget không quyết định: 25/25 seed1 đạt 0.93 ngang 30/25 seed0; 30/25 seed1 lại sụp. **Seed/đường hội tụ mới là yếu tố quyết định.**
- Dòng easy (actor easy → map hard) dao động 0.22–0.83, kém ổn định hơn cả hard.

## Ý nghĩa
- Notebook này có tiềm năng rất cao (0.93 xuất hiện 2 lần) nhưng **không đáng tin nếu chỉ chạy 1 seed**.
- Muốn dùng cho submission phải: chạy nhiều seed, chọn theo tiêu chí không dùng base (ví dụ val trên random/self-play), hoặc giảm phương sai bằng self-play/league.
- Đang kiểm chứng đúng hướng đó: `maddpg_combat_league` vừa chạy, `maddpg_combat_selfplay` chờ slot.

## Đề xuất
- Thêm 2 seed nữa (2, 3) cho cấu hình 25/25 để ước lượng tỉ lệ “trúng” (~50%?) trước khi chọn seed nộp bài.
- Nếu league/selfplay cho kết quả ổn định quanh 0.8+, đó là cấu hình nên nộp thay vì bản random-opponent may rủi.
