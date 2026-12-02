# vdn_maddpg_combat_selfplay — MADDPG combat + self-play (valid)

Config: notebook MADDPG combat của thành viên (CombatActor + mask + reward chiến đấu), easy 30 / hard 25, đối thủ **self-play** (snapshot mới nhất của chính run, chụp mỗi 5 phút sau phút thứ 2, pool 5). S_B = **0.967** (hard 0.967 / easy 0.477). Training 3301 s.

## Tốt ở đâu
- **Hard vs base: thắng 100%, kill 100%, death chỉ 32.8%**, 65 bước → **S_B 0.967 — cao nhất trong toàn bộ các run hợp lệ** (vượt IPPO self-play 0.909 và b3025 0.933).
- **Không còn “đánh đổi quân”:** death 32.8% so với 66.8–73.3% ở các bản random-opponent; kill vẫn tuyệt đối → policy vừa thắng nhanh vừa giữ quân tốt hơn.
- Easy (transfer) vs base cũng cải thiện: thắng 50%, kill 43.8%, death 67.0% → S_B 0.477 (các bản random chỉ 0.22–0.26).
- Vs random hoàn hảo, episode ngắn (52–134 bước).

## Chưa tốt ở đâu
- Dòng easy vẫn là điểm yếu (0.477): actor easy thua 50% trước base.
- Mới có 1 seed; họ notebook này đã cho thấy phương sai rất lớn (0.19–0.93 giữa các seed), nên chưa thể khẳng định self-play ổn định.

## Nguyên nhân khả dĩ
- Self-play buộc policy đối phó với chính chiến thuật combat của mình → học giữ quân và phối hợp tốt hơn (death giảm một nửa), thay vì lao vào đổi quân trước random yếu.
- Đây là lần đầu self-play **có lợi** trong repo: các nhánh value-based/off-policy trước đây sụp vì replay buffer lỗi thời; ở đây MADDPG + combat reward + snapshot từ chính run (đúng luật) lại ổn định.

## Đề xuất (đã queue)
- `maddpg_combat_selfplay_seed1` — lặp seed 1 để kiểm định độ ổn định (ưu tiên cao).
- So sánh tiếp với `maddpg_combat_league` (đang chạy) để chọn giữa self-play và league cho submission.
