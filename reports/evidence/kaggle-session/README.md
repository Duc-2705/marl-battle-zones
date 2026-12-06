# Kaggle experiment archive

Each directory under `runs/` contains the recorded notebook or evaluation script and its available Kaggle metadata. Each matching directory under `results/` contains the downloaded metrics, rollout histories, and logs. These notebooks preserve the configurations actually run. The current training notebooks select v13 through the default Random curriculum.

| Evidence | What the run measured |
| --- | --- |
| [MAPPO combat control](runs/mappo_final/) | Random-trained MAPPO starting point |
| [Random + v7](runs/mappo_heuristic7_random/combat-seed0/) | Original mixed curriculum |
| [Easy 30 minutes](runs/mappo_heuristic7_random/easy30-seed0/) | A longer run from scratch |
| [Shared survival reward](runs/mappo_survival/) | Separate Easy and Hard checkpoints at 20 and 25 minutes |
| [Easy self-play](runs/mappo_heuristic7_random/easy-selfplay-seed0/) | In-house actor snapshots introduced late |
| [Only v7](runs/mappo_heuristic7_random/easy-heuristic-only-seed0/) | The fixed-heuristic opponent ablation |
| [Late survival shaping](runs/mappo_heuristic7_random/easy-late-survival-seed0/) | Survival reward introduced at minute 15 |
| [Balanced-side Easy continuation](runs/mappo_heuristic7_random/easy-finetune-seed0/) | Fine-tuning the group's own Easy actor and evaluating 3-, 6- and 9-minute checkpoints |
| [MAPPO action context](runs/mappo_heuristic7_random/action-context-seed0/) | The 59-minute run submitted to Kaggle, with a separate receipt |
| [VDN contact exploration](runs/vdn_contact_exploration/) | Exploration biased toward legal attacks when targets are present |
| [MADDPG comparison](results/maddpg_discrete_staff_eval/) | Staff evaluation of the recorded MADDPG export |

The [checksum index](sha256.json) records the original file bytes. For each log, decompress the corresponding `.log.gz` file before comparing its checksum. The historical generator sources are under `generators/`. Their original workspace paths are preserved in the source, and the recorded notebooks are the entry points for reproducing the runs.

Model weights referenced in the manifests remain in their Kaggle outputs or local workspace. The [head-to-head logs](results/mappo_heuristic7_random/easy-finetune-seed0/duel/) record evaluation against the separately supplied VDN export.
