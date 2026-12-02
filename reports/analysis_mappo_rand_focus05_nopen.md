# mappo_rand_focus05_nopen — focus-fire 0.5 + no attack penalty (valid)

Config: `BASE_MIX_PROB=0`, `FOCUS_SHAPING=0.5`, `ATTACK_PENALTY=0`. S_B = **0.251** (hard 0.251 / easy 0.073).

## Tốt ở đâu
- Hard/easy vs random: thắng 100%, kill 100%, 38–50 bước.
- Transfer random: 100% thắng, kill 100%.

## Chưa tốt ở đâu
- Hard vs base: chỉ thắng 20%, death **97.4%**, kill 80.4%, 107 bước.
- Easy policy sụp: easy vs base thua 100%, death 100%, chỉ 35 bước; easy→hard vs base thắng 2%, death 99.6%.
- S_B 0.251 — tệ hơn hẳn từng thành phần riêng:
  - `mappo_rand_focus05`: 0.705
  - `mappo_rand_nopen`: 0.695

## Nguyên nhân khả dĩ
- Tương tác tiêu cực: focus shaping thưởng lao vào mục tiêu yếu, còn bỏ attack penalty thưởng tấn công không do dự → cộng lại thành hành vi tự sát, death ~100%.
- Không còn cơ chế nào khuyến khích giữ quân; base trừng phạt ngay.
- Kết quả xác nhận không nên stack các shaping “aggressive” với nhau.

## Đề xuất
- Không queue thêm tổ hợp focus + nopen. Nếu muốn thử focus, giữ `ATTACK_PENALTY=-0.02` và giảm hệ số (`mappo_rand_focus02` đang pending).
