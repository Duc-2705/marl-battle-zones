# %% [markdown]
# # Subtask A — Policy-based: MAPPO with self-play
#
# **Multi-Agent PPO** (Yu et al. 2022) with parameter sharing and a **centralised critic**
# on the global state `env.state()` `(45, 45, 7)`:
#
# * every red agent acts from its own `13 x 13 x 7` observation (decentralised execution);
# * the critic sees the global state during training only;
# * a pool of frozen actor snapshots provides **self-play** opponents for the blue team
#   (the environment mirrors blue observations/actions, so one policy can play both sides).
#
# The notebook is self-contained and runs top-to-bottom on Kaggle (GPU + Internet).
# Training budget: at most **60 minutes** for both settings together
# (`CFG["total_train_minutes"]`, 54 min by default to leave room for evaluation).
