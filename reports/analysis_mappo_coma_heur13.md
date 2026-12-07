# mappo_coma_heur13 — COMA vs heuristic v13 (valid)

Config: `CRITIC_MODE=coma`, `OPPONENT_MODE=heuristic13`, shaping mặc định. S_B = **0.379** (hard 0.307 / easy 0.319 / transfer 0.379).

## Kết quả
- Hard vs base: win 0%, draw 54%, thua 46%, kill 1.2%, death 10.3%, 487 bước → 0.307.
- Easy vs base: win 10%, draw 35%, thua 55%, kill 5.0%, death 6.5% → 0.319.
- Transfer vs base: win 6%, draw 58%, thua 36%, kill 2.8%, death 4.2% → 0.379.
- Vs random: 100% thắng cả 3 setting, kill 12–19%, 500 bước.

## Đánh giá
- COMA **không thắng được trận nào trước base ở setting hard**; điểm đến từ draw (54–58%) và death thấp.
- Thấp nhất trong 3 thuật toán actor-critic thuần khi gặp cùng đối thủ v13: MAPPO 0.564 · IPPO 0.571 · **COMA 0.379**.
- Trước random vẫn 100% thắng nhưng kill < 20%/500 bước — cùng lối "cầm cự".

## Kết luận
- COMA là lựa chọn yếu nhất cho Battle-Zones ở cấu hình này; giữ lại làm đối chứng trong báo cáo.
