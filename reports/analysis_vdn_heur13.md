# vdn_heur13 — VDN vs heuristic v13 (valid)

Config: `VALUE_ALGO=vdn`, `OPPONENT_MODE=heuristic13`, shaping mặc định. S_B = **0.071** (hard 0.020 / transfer 0.071).

## Kết quả
- Hard vs base: **thua 100%**, kill 19.7%, death 100%, chỉ sống 85 bước → 0.020.
- Easy vs base: thua 100%, kill 56.2%, death 89.8%, 458 bước → 0.066.
- Transfer vs base: thua 98%, kill 50.1%, death 87.1%, 324 bước → 0.071.
- Vs random: thắng 96–100%, kill 7–42%, death thấp.

## Đánh giá
- Vẫn là mô-típ quen thuộc: **đánh đổi quân** (kill 20–56%) nhưng bị quét sạch (death 87–100%) trước base.
- Hard chỉ 85 bước — giao tranh sớm rồi tan rã, không có khả năng giữ đội hình.
- So với VDN + heuristic v1 (`vdn_heur` 0.245) còn tệ hơn: đối thủ mạnh hơn không giúp value-based, chỉ làm policy liều hơn.

## Kết luận
- Value-based vẫn không vượt được dải 0.1–0.45; trần `qmix_scale81` 0.433 giữ nguyên.
