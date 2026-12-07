# Geometry VDN experiments

These are the Geometry development runs from Subtask A. Each completed run used separate Easy and Hard policies, up to 25 and 30 minutes of training, and evaluation seed 20261216. The course baseline was used for evaluation only.

## Results against the course baseline

Each matchup column gives wins/episodes. The Hard score applies the Subtask B formula to this single Subtask A opponent as a proxy.

| Version | Kaggle run | Easy to Easy | Hard to Hard | Easy to Hard | Hard score |
|---|---|---:|---:|---:|---:|
| v1 | [Notebook](https://www.kaggle.com/code/quocbaotrann/vdn-geometry-guidance) | 14/20 | 39/50 | 38/50 | 0.7323 |
| v1 rerun | [Notebook](https://www.kaggle.com/code/quocbaotrann/vdn-geometry-guidance-rerun) | 16/20 | 37/50 | 37/50 | 0.7000 |
| v2 | [Notebook](https://www.kaggle.com/code/quocbaotrann/vdn-geometry-safe-retreat) | 6/20 | 21/50 | 26/50 | 0.4346 |
| v3 | [Notebook](https://www.kaggle.com/code/quocbaotrann/vdn-geometry-outcome-training) | 18/20 | 44/50 | 46/50 | 0.8274 |
| v4 | [Notebook](https://www.kaggle.com/code/quocbaotrann/vdn-geometry-engagement-replay) | 20/20 | 50/50 | 49/50 | 0.9428 |
| v5 | [Notebook](https://www.kaggle.com/code/quocbaotrann/vdn-geometry-adaptive-self-play) | Pending | Pending | Pending | — |
| v5.5 | [Notebook](https://www.kaggle.com/code/quocbaotrann/vdn-geometry-movement-feasibility) | 19/20 | 48/50 | 36/50 | 0.8935 |

## Changes by version

- [v1](../experiments/vdn_geometry_guidance/A_value_based.ipynb). Geometry teacher supplies action labels and a scripted training opponent.
- [v2](../experiments/vdn_geometry_safe_retreat/A_value_based.ipynb). Uses a separate teacher score for the learner to prioritize a legal escape when low on HP.
- [v3](../experiments/vdn_geometry_outcome_training/A_value_based.ipynb). Adds survivor and match-outcome rewards, decays teacher guidance, and trains with self-play.
- [v4](../experiments/vdn_geometry_engagement_replay/A_value_based.ipynb). Samples up to two transitions per batch from a four-step casualty window.
- [v5](../experiments/vdn_geometry_adaptive_self_play/A_value_based.ipynb). Weights self-play checkpoints by recent match outcomes to favor balanced opponents.
- [v5.5](../experiments/vdn_geometry_movement_feasibility/A_value_based.ipynb). Adds auxiliary supervision for whether the selected move reached its intended tile.

## Findings

V4 had the highest measured Hard score in these runs. It won 50/50 Hard games while losing 55.65% of its army. V5.5 ended Hard games faster (113 versus 237 mean turns), won 48/50 and lost 73.68% of its army. V5 results were unavailable when this archive was prepared, so the independent effect of adaptive self-play remains unmeasured here.

The sources and metrics above are experiment archives. AI assistance was used for design discussion, implementation, debugging and analysis.
