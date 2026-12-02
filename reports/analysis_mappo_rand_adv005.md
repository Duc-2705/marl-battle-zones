# mappo_rand_adv005 — numerical-advantage shaping 0.05 (valid)

Config: `ADV_SHAPING=0.05`, `BASE_MIX_PROB=0`. S_B = **0.365** (hard 0.365 / easy 0.014).

## Tốt ở đâu
- Easy vs random: thắng 100%, kill 99.1% (nhưng mất 368 bước).
- Transfer random: thắng 100%, kill 98.2%.

## Chưa tốt ở đâu
- Hard vs base: **draw 70%**, kill **0%**, chỉ chết 14.7%, 480 bước — policy camping, không giao chiến.
- Hard vs random: draw 80%, kill 0%, 500 bước.
- Easy vs base: thua 100%, kill 8.9%, death 99.8%.
- Easy→hard vs base: thua 100%, kill 13.7% → S_B easy 0.014.

## Nguyên nhân khả dĩ
- Potential `ally_count − enemy_count` thưởng cho việc đứng gần đồng đội và tránh nơi đông địch → policy học **tụ quân/camping** thay vì tấn công.
- Hệ số 0.05 đủ mạnh để lấn át kill reward; kết quả kill 0% ở hard là dấu hiệu reward hacking điển hình.
- Ở easy, policy vẫn thắng random nhưng khi gặp base thì bị quét sạch.

## Đề xuất
- Không queue thêm numerical-advantage shaping. Kết luận: shaping này gây thụ động, không phù hợp.

