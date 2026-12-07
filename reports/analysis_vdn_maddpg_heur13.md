# vdn_maddpg_heur13 — MADDPG (discrete) vs heuristic v13 (valid)

Config: `VALUE_ALGO=maddpg`, `OPPONENT_MODE=heuristic13`, shaping mặc định. S_B = **0.376** (hard 0.000 / transfer 0.376).

## Kết quả
- Hard vs base: **thua 100%**, kill 0.1%, death 99.8%, 126 bước → ≈0.
- Easy vs base: win 20%, draw 30%, thua 50%, kill 2.3%, death 3.8% → 0.379.
- Transfer vs base: win 8%, draw 54%, thua 38%, kill 3.3%, death 6.8% → **0.376**.
- Vs random: easy/transfer thắng 100%; **hard thua 100%** (kill 6.9%, death 59.3%).

## Đánh giá
- Đây là bản MADDPG tệ nhất trong chuỗi đối thủ: `maddpg_heur` (v1) 0.459 → `maddpg_heur13` 0.376.
- Hard thua cả random lẫn base; policy không giữ được đội hình trước đối thủ chủ động.
- Điểm chỉ còn nhờ draw 54% ở setting transfer — cùng dạng "hoà nuôi điểm" nhưng yếu hơn bản v1.

## Kết luận
- Với v13, MADDPG không còn là ứng viên value-based; trần nhánh vẫn là `vdn_maddpg_heur` 0.459 và `qmix_scale81` 0.433.
- Nhánh value-based coi như đã chốt: không cấu hình nào vượt 0.46.
