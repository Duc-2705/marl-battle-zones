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
# * **Opponents:** the default curriculum uses Random and the team's heuristic v13.
#   The default run uses the staff policy only for evaluation.
# * **Evaluation:** Easy→Easy (20), Hard→Hard (50), Easy→Hard transfer (50), each against
#   random and the staff base policy when attached.
