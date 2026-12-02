# mappo_ippo_selfplay_step01_mask — IPPO self-play + step −0.01 + action mask (valid)

Config: `CRITIC_MODE=local`, `OPPONENT_MODE=selfplay`, `STEP_REWARD=-0.01`, `ACTION_MASK=True`, các knob khác mặc định (atk reward 0.2). S_B = **0.682** (hard 0.556 / easy 0.682).

## Kết quả
- Hard vs base: thắng 14%, **draw 86%**, kill 0.5%, death 0.2%, đủ 500 bước → S_B 0.556.
- Easy (transfer) vs base: thắng 68%, thua 24%, kill 54.4%, death 48.3% → 0.682.
- Vs random: thắng 100% nhưng episode dài (500 bước, kill 10.8% ở hard).

## So với baseline không mask (`mappo_ippo_selfplay_step01` = 0.909)
- **Mask một mình làm giảm mạnh dòng hard** (0.909 → 0.556) bằng cách đẩy policy vào **cân bằng hoà**: khi không đánh được ô trống, policy chọn phòng thủ/giữ vị trí và để trận kéo tới timeout (86% draw).
- Chỉ số kill tụt từ ~94% xuống 0.5% — policy gần như không giao chiến.
- Dòng transfer tăng (0.682) nhưng không bù được.

## Nguyên nhân khả dĩ
- Trong self-play, mask loại bỏ “action đánh” khỏi không gian hành vi ở phần lớn thời điểm (địch chưa vào ô kề) → tín hiệu học tấn công thưa hơn; step −0.01 lại phạt kéo dài nhưng không đủ để thúc giao chiến.
- Mask hữu ích cho mô hình combat có thêm reward đánh dày (xem `rand_combat`/`ippo_selfplay_step01_combat` đang chạy), nhưng **tách riêng mask thì có hại**.

## Kết luận
- Không dùng mask đơn lẻ cho IPPO self-play; chờ kết quả `ippo_selfplay_step01_combat` (mask + atk 0.4) để xác nhận mask chỉ hiệu quả khi đi kèm thưởng công kích.
