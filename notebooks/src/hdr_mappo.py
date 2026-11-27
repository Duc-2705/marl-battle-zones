# %% [markdown]
# # Subtask A — Policy-based: MAPPO
#
# This notebook follows the **staff template** layout (`policy-based-baseline`):
# environment setup, official evaluation utilities, a student-editable configuration
# cell, MAPPO networks and learner, training on Easy + Hard with a shared 60-minute
# wall-clock budget, official evaluations, and `results_A.json`.
#
# * **Algorithm:** MAPPO with parameter sharing and a centralised critic conditioned on
#   the agent's local observation and a downsampled global state (training only).
# * **Deployment:** the exported actor uses local `13 x 13 x 7` observations only.
# * **Opponents:** `TRAIN_OPPONENT_MODE = 'random'` or `'mixed'` (50 % staff base policy /
#   50 % random). The updated rules allow the staff base policy as an opponent or for
#   initialisation; state its use in the report.
# * **Evaluation:** Easy→Easy (20), Hard→Hard (50), Easy→Hard transfer (50), each against
#   random and the staff base policy when attached.
