# vdn_maddpg_scale81 — MADDPG + reward ×81 (valid)

Config: `VALUE_ALGO=maddpg`, `REWARD_SCALE=81`, `BASE_MIX_PROB=0`. S_B = **0.0002** (hard 0.0002 / easy 0.0001).

## Kết quả
- **Thua 100% ở cả 6 dòng**, kể cả trước random; kill 0% ở mọi dòng.
- Hard vs base: death 99.8%, 113 bước; easy (transfer) vs base: death 99.9%, 72 bước.
- Hard vs random: thua 100%, death 57.9%, đủ 500 bước; easy vs random thua 100%.

## Nguyên nhân khả dĩ
- Khi reward scale ×81, critic output lớn → actor loss `−Q(s, soft-hist)` có gradient rất lớn, actor bị đẩy ra khỏi vùng hành vi hợp lệ ngay từ đầu; khác với TD learning (chỉ scale target), actor-critic khuếch đại cả gradient policy.
- So sánh trực tiếp: với VDN/QMIX, scale ×81 **cứu** hội tụ (0.029→0.210, 0.252→0.433); với MADDPG nó **phá** hoàn toàn. Đây là khác biệt bản chất giữa TD và deterministic policy gradient.
- Bản không scale (`vdn_maddpg_rand` 0.006) dù sao vẫn có easy policy mạnh; bản scale mất luôn cả easy.

## Kết luận
- MADDPG rời rạc (histogram critic) **không cạnh tranh** trong bài này: hard training phân kỳ ở cả 2 cấu hình.
- Không đốt thêm GPU cho MADDPG. Giữ trong report như một thuật toán đã thử với phân tích: kiến trúc chạy đúng (export hợp lệ, eval 6 dòng) nhưng không hội tụ ở setting hard.
