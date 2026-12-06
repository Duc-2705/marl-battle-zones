# %% [markdown]
# # Subtask A — Value-based: VDN
#
# This notebook follows the **staff template** layout (`value-based-baseline`):
# environment setup, official evaluation utilities, a student-editable configuration
# cell, VDN networks and learner, training on Easy + Hard with a shared 60-minute
# wall-clock budget, official evaluations, and `results_A.json`.
#
# * **Algorithm:** VDN — one shared local Q-network, `Q_tot = mean_i Q_i` over alive
#   agents (masked additive factorisation, the template's normalisation).
# * **Deployment:** the exported module maps local observations to **greedy** action
#   logits (one-hot × 25), because the official loader samples from a Categorical
#   distribution and raw Q-values are not logits.
# * **Opponents:** the default curriculum uses Random and the team's heuristic v13.
#   The default run uses the staff policy only for evaluation.
# * **Evaluation:** Easy→Easy (20), Hard→Hard (50), Easy→Hard transfer (50), each against
#   random and the staff base policy when attached.
