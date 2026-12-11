# Geometry VDN experiments

These are the Geometry development runs from Subtask A. Each completed run used separate Easy and Hard policies and evaluation seed 20261216. The Easy and Hard training budgets were 25 and 30 minutes through v14, 18 and 37 minutes from v15 to v18, and 18.5 and 36.5 minutes for v19. Versions v1–v17 use VDN, while v18–v19 upgrade the training mixer to monotonic CTDE QMIX. The course baseline was used for evaluation only.

## Results against the course baseline

Each matchup column gives wins/episodes. The Hard score applies the Subtask B formula to this single Subtask A opponent as a proxy.

| Version | Kaggle run | Easy to Easy | Hard to Hard | Easy to Hard | Hard score |
|---|---|---:|---:|---:|---:|
| v1 | [Notebook](https://www.kaggle.com/code/quocbaotrann/vdn-geometry-guidance) | 14/20 | 39/50 | 38/50 | 0.7323 |
| v1 rerun | [Notebook](https://www.kaggle.com/code/quocbaotrann/vdn-geometry-guidance-rerun) | 16/20 | 37/50 | 37/50 | 0.7000 |
| v2 | [Notebook](https://www.kaggle.com/code/quocbaotrann/vdn-geometry-safe-retreat) | 6/20 | 21/50 | 26/50 | 0.4346 |
| v3 | [Notebook](https://www.kaggle.com/code/quocbaotrann/vdn-geometry-outcome-training) | 18/20 | 44/50 | 46/50 | 0.8274 |
| v4 | [Notebook](https://www.kaggle.com/code/quocbaotrann/vdn-geometry-engagement-replay) | 20/20 | 50/50 | 49/50 | 0.9428 |
| v5 | [Notebook](https://www.kaggle.com/code/quocbaotrann/vdn-geometry-adaptive-self-play) | Cancelled | — | — | — |
| v5.5 | [Notebook](https://www.kaggle.com/code/quocbaotrann/vdn-geometry-movement-feasibility) | 19/20 | 48/50 | 36/50 | 0.8935 |
| v6 | [Notebook](https://www.kaggle.com/code/quocbaotrann/vdn-geometry-opponent-curriculum) | 16/20 | 28/50 | 33/50 | 0.5589 |
| v7 rerun | [Notebook](https://www.kaggle.com/code/quocbaotrann/vdn-geometry-local-trade-rerun) | 14/20 | 41/50 | 35/50 | 0.7701 |
| v8 | [Notebook](https://www.kaggle.com/code/quocbaotrann/vdn-geometry-exploration-decay) | 20/20 | 50/50 | 41/50 | 0.9610 |
| v9 | [Notebook](https://www.kaggle.com/code/quocbaotrann/vdn-geometry-q-guided-exploration) | 19/20 | 30/50 | 45/50 | 0.5906 |
| v9 rerun | [Notebook](https://www.kaggle.com/code/quocbaotrann/vdn-geometry-q-guided-exploration-rerun) | 19/20 | 29/50 | 42/50 | 0.5686 |
| v10 | [Notebook](https://www.kaggle.com/code/quocbaotrann/vdn-geometry-spatial-q) | 20/20 | 37/50 | 29/50 | 0.7065 |
| v11 | [Notebook](https://www.kaggle.com/code/quocbaotrann/vdn-geometry-tactical-dueling) | 20/20 | 50/50 | 49/50 | 0.9300 |
| v12 rerun | [Notebook](https://www.kaggle.com/code/quocbaotrann/vdn-geometry-flank-flow-rerun) | 20/20 | 50/50 | 50/50 | 0.9371 |
| v13 rerun | [Notebook](https://www.kaggle.com/code/quocbaotrann/vdn-geometry-cannae-dueling-rerun) | 19/20 | 50/50 | 47/50 | 0.9578 |
| v14 | [Notebook](https://www.kaggle.com/code/quocbaotrann/vdn-geometry-vanguard-dueling) | 20/20 | 50/50 | 50/50 | 0.9412 |
| v15 | [Notebook](https://www.kaggle.com/code/quocbaotrann/vdn-geometry-ranked-vanguard) | 20/20 | 50/50 | 50/50 | 0.9371 |
| v16 | [Notebook](https://www.kaggle.com/code/quocbaotrann/vdn-geometry-symplay-vanguard) | 20/20 | 50/50 | 50/50 | 0.9522 |
| v17 | [Notebook](https://www.kaggle.com/code/quocbaotrann/vdn-geometry-apex-vanguard) | 20/20 | 50/50 | 50/50 | 0.9528 |
| v18 | [Notebook](https://www.kaggle.com/code/quocbaotrann/qmix-geometry-spatial-vanguard) | 20/20 | 50/50 | 50/50 | 0.9500 |
| v19 rerun 2 | [Notebook](https://www.kaggle.com/code/quocbaotrann/qmix-geometry-apex-spatial-vanguard-rerun-2) | 20/20 | 50/50 | 50/50 | 0.9506 |

## Changes by version

- [v1](../experiments/vdn_geometry_guidance/A_value_based.ipynb). Geometry teacher supplies action labels and a scripted training opponent.
- [v2](../experiments/vdn_geometry_safe_retreat/A_value_based.ipynb). Uses a separate teacher score for the learner to prioritize a legal escape when low on HP.
- [v3](../experiments/vdn_geometry_outcome_training/A_value_based.ipynb). Adds survivor and match-outcome rewards, decays teacher guidance, and trains with self-play.
- [v4](../experiments/vdn_geometry_engagement_replay/A_value_based.ipynb). Samples up to two transitions per batch from a four-step casualty window.
- [v5](../experiments/vdn_geometry_adaptive_self_play/A_value_based.ipynb). Weights self-play checkpoints by recent match outcomes to favor balanced opponents.
- [v5.5](../experiments/vdn_geometry_movement_feasibility/A_value_based.ipynb). Adds auxiliary supervision for whether the selected move reached its intended tile.
- [v6](../experiments/vdn_geometry_opponent_curriculum/A_value_based.ipynb). Adds a scheduled practice opponent alongside the existing training opponents.
- [v7](../experiments/vdn_geometry_local_trade/A_value_based.ipynb). Adds an auxiliary target for local trades over four steps within a three-cell radius.
- [v8](../experiments/vdn_geometry_exploration_decay/A_value_based.ipynb). Reduces exploratory actions against competitive training opponents from 10% to 2%.
- [v9](../experiments/vdn_geometry_q_guided_exploration/A_value_based.ipynb). Adds exploration among the three highest-ranked legal actions by the Q-network. The repeat run has its own results.
- [v10](../experiments/vdn_geometry_spatial_q/A_value_based.ipynb). Adds local spatial patches around action locations to the Q-network.
- [v11](../experiments/vdn_geometry_tactical_dueling/A_value_based.ipynb). Uses a dueling network, three-step returns and a league with self-play checkpoints and scripted opponents.
- [v12](../experiments/vdn_geometry_flank_flow/A_value_based.ipynb). Adds local crowding and movement-distance features, a cautious opponent and larger penalties for own-team losses.
- [v13](../experiments/vdn_geometry_cannae_dueling/A_value_based.ipynb). Adds lateral spacing and overkill features, with auxiliary rewards for wounded agents using regeneration zones.
- [v14](../experiments/vdn_geometry_vanguard_dueling/A_value_based.ipynb). Adds features for enemy and obstacle positions and keeps different ranking-loss floors depending on enemy visibility.
- [v15](../experiments/vdn_geometry_ranked_vanguard/A_value_based.ipynb). Adds an attack-priority feature to estimate redundant hits and shifts seven training minutes from Easy to Hard.
- [v16](../experiments/vdn_geometry_symplay_vanguard/A_value_based.ipynb). Alternates the learner side during training and evaluates both sides during internal validation.
- [v17](../experiments/vdn_geometry_apex_vanguard/A_value_based.ipynb). Uses the aggressive scripted ranking targets, adjusts movement penalties and checks internal validation more frequently.
- [v18](../experiments/qmix_geometry_spatial_vanguard/A_value_based.ipynb). Upgrades the linear VDN sum to a monotonic CTDE QMIX mixer conditioned on global state, adds a shared four-quadrant spatial CNN to AgentQ, introduces a kiter training opponent and increases replay batch size to 24.
- [v19](../experiments/qmix_geometry_apex_spatial_vanguard/A_value_based.ipynb). Replaces moving-snapshot validation with a stationary 12-episode bot suite plus a 4-episode head-to-head champion gate, scales Easy curriculum steps by 0.55x, tunes death/HP asymmetry to 1.22/1.15 and trains 60/40 Red/Blue.

## Findings

V8 had the highest measured Hard score against this baseline (0.9610), winning 50/50 while losing 38.69% of its army. V13 was close on Hard (0.9578) and won 47/50 on transfer from Easy. The archived runs for v12 and v14–v19 won every matchup against the course baseline. V5 was cancelled without output. Several later versions changed multiple training settings, so the results do not isolate the effect of any one change. V19 achieved a 100.0% kill rate across all six Subtask A evaluations with mean episode lengths under 40 steps (38.85 Easy-to-Easy, 38.30 Hard-to-Hard, 39.86 Easy-to-Hard). In internal paired Hard head-to-head evaluations among our own archived policies, v18 beat v17 32-2-14 (score 0.6548 over 48 games), and v19 beat v18 27-0-21 (0.5526 over 48 games), beat v17 35-0-13 (0.6904 over 48 games), and beat v15 14-3-7 (0.6178 over 24 games).

The sources and metrics above are experiment archives. AI assistance was used for design discussion, implementation, debugging and analysis.
