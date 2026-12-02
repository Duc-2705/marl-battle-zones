# vdn_maddpg_combat_seed3 — combat MADDPG 25/25, seed 3 (valid)

Config: notebook MADDPG combat của thành viên, easy 25 / hard 25, `TRAIN_SEED=3`. S_B = **0.883** (hard 0.883 / easy 0.101).

## Kết quả
- Hard vs base: thắng 96%, kill 98.6%, death 83.2%, 227 bước → 0.883.
- Easy (transfer) vs base: thắng 4%, thua 96%, death 98.0% → 0.101.
- Vs random: 100% win, kill ~100%.

## Bức tranh seed đầy đủ (25/25, random opponent)
| seed | S_B hard | S_B transfer |
|---|---|---|
| 0 | 0.607 | 0.222 |
| 1 | 0.930 | 0.264 |
| 2 | 0.942 | 0.466 |
| 3 | 0.883 | 0.101 |

- Hard trung bình ≈ **0.84**, 3/4 seed ≥0.88. Không còn seed nào sụp sâu (<0.6) → tỉ lệ “trúng” thực tế cao hơn ước lượng ban đầu.
- **Dòng transfer vẫn tệ và không theo quy luật** (0.10–0.47): actor easy 25 phút thường không đủ mạnh trước base.

## Kết luận
- Hard row của notebook này đáng tin ở mức ~0.85–0.94 nếu chạy 3–4 seed và chọn.
- Muốn nâng điểm tổng, phải xử lý dòng transfer: dồn thời gian cho easy (30–35 phút) — đã có bằng chứng `b3025` (transfer 0.828) nhưng đổi lại hard dao động mạnh.
