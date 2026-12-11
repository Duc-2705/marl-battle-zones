# Training figures

All figures are generated from the Kaggle logs of the two submitted runs:

- `experiments/mappo_geo_sym/output/policy-mappo-geo-sym.log`
- `experiments/v19_rerun/output/qmix-geometry-apex-spatial-vanguard-rerun.log`

Regenerate with `python scripts/plot_training_metrics.py`.

## One image per metric

| MAPPO | QMIX |
|---|---|
| `mappo_win_rate_easy.png`, `mappo_win_rate_hard.png` | `qmix_win_rate_easy.png`, `qmix_win_rate_hard.png` |
| `mappo_death_easy.png`, `mappo_death_hard.png` | `qmix_death_easy.png`, `qmix_death_hard.png` |
| `mappo_critic_loss_easy.png`, `mappo_critic_loss_hard.png` | `qmix_total_loss_easy.png`, `qmix_total_loss_hard.png` |
| `mappo_entropy_easy.png`, `mappo_entropy_hard.png` | `qmix_td_loss_easy.png`, `qmix_td_loss_hard.png` |
| | `qmix_aux_losses_easy.png`, `qmix_aux_losses_hard.png` |

Cross-model comparisons: `compare_win_rate.png`, `compare_death.png`, `compare_loss.png`.
Multi-panel versions used in the paper: `train_mappo_geo_sym.png`, `train_qmix_v19.png`,
`training_stability.png`.

## Why the MAPPO curves look denser

The two notebooks log at different cadences, and they run a different number of environment steps:

| | logging cadence | points (easy / hard) | env steps (easy / hard) |
|---|---|---|---|
| MAPPO | every 10 PPO iterations = **1{,}280 env steps** | 163 / 197 | 208{,}640 / 252{,}160 |
| QMIX | every **2{,}000 env steps** | 20 / 40 | 40{,}000 / 80{,}000 |

So the MAPPO trace has 8--10 times more samples and covers 3--6 times more environment steps.
The extra steps are expected: PPO is on-policy and needs a long rollout stream, while QMIX reuses a
12k replay buffer and therefore reaches the same wall-clock budget with fewer fresh steps.

## Why the MAPPO critic loss does not fall

Median critic loss by quarter of the run (from `stability.json`):

| setting | Q1 | Q2 | Q3 | Q4 |
|---|---:|---:|---:|---:|
| hard | 0.43 | 4.05 | 4.10 | 3.91 |
| easy | 1.97 | 4.43 | 3.81 | 4.23 |

The loss rises once the curriculum introduces the v13 bot and then plateaus at 3.5--4.2; it does not
decrease, but it also does not diverge. This is expected for three reasons:

1. **The target is non-stationary.** The critic regresses the returns of a policy that is still
   changing and of an opponent distribution that hardens over the run. A critic chasing a moving
   target cannot drive its MSE to zero.
2. **The loss is not normalised.** It is an MSE on returns whose scale grows with episode length and
   engagement intensity (deaths rise from ~0 to 60--85%, so more reward accumulates per episode).
3. **The logged value is a single minibatch.** About 13--14% of the logged values are below 0.01 and
   ~70--78% above 1: the raw trace is dominated by which minibatch was drawn, which is why the
   individual figures overlay a rolling mean.

Convergence is visible elsewhere: policy entropy collapses from 2.9 to ~0.5 in the first 10k steps
and stays in 0.1--0.7, and the evaluation rows reach S_B 0.965 (hard) / 0.963 (transfer). The
critic is good enough for advantage estimation, which is its job; a small critic loss is not the
objective.

By contrast QMIX's TD loss does fall (median 0.034 -> 0.012 on hard, total loss 0.18 -> 0.04) because
its target is bootstrapped from the next-state value and its reward scale is small; its total loss
also contains the imitation term, which goes to exactly zero on a fixed schedule.
