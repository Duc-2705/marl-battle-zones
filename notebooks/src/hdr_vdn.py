# %% [markdown]
# # Subtask A — Value-based: VDN with self-play
#
# **Value Decomposition Networks** (Sunehag et al. 2018) with parameter sharing:
#
# * one shared Q-network per agent on the local `13 x 13 x 7` observation;
# * `Q_tot(o, a) = sum_i Q_i(o_i, a_i)` (dead agents masked), trained off-policy with a
#   replay buffer and a target network;
# * a pool of frozen Q-network snapshots provides **self-play** opponents for the blue team
#   (the environment mirrors blue observations/actions, so one policy can play both sides).
#
# The notebook is self-contained and runs top-to-bottom on Kaggle (GPU + Internet).
# Training budget: at most **60 minutes** for both settings together
# (`CFG["total_train_minutes"]`, 54 min by default to leave room for evaluation).
