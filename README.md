# MAgent Battle-Zones — MARL course project

Cooperative multi-agent reinforcement learning on **MAgent Battle-Zones**: two armies of
81 agents fight on a 45x45 grid with red squares (no HP regeneration) and green squares
(2x HP regeneration), in an `easy` (fixed layout) and a `hard` (random layout per episode)
setting.

Course assignment: `description.pdf` (AAAI-20 style, 8-page IEEE report, teams of 3).

## Repository layout

```
.
├── description.pdf          # assignment statement
├── starter_kit.ipynb        # official starting kit (IPPO vs random, 10 min/setting)
├── battle_zones/            # pip-installable environment (patched MAgent2 engine)
│   ├── setup.py
│   └── battle_zones/
│       ├── env.py           # PettingZoo ParallelEnv, mirrored blue team
│       ├── zones.py         # easy layout + hard random zone distribution
│       ├── engine.py        # builds csrc with g++ on install / first import
│       └── csrc/            # MAgent2 0.3.4 engine + [battle_zones] recover_map patch
├── notebooks/
│   ├── A_value_based.ipynb  # VDN (staff-template layout)
│   ├── A_policy_based.ipynb # MAPPO (staff-template layout)
│   └── src/                 # jupytext sources used to build the notebooks
└── scripts/
    ├── build_notebooks.py   # src/*.py -> notebooks/A_*.ipynb
    ├── merge_results.py     # merge both per-notebook results_A.json
    ├── eval_policies.py     # evaluate exported policies vs random or another policy
    ├── smoke_kit.py         # environment smoke test
    ├── smoke_notebooks.sh   # tiny-budget run of both notebooks
    └── wsl_setup.sh         # venv + install + smoke test (WSL/Linux)
```

## Setup

```bash
pip install magent2==0.3.4
pip install ./battle_zones        # compiles the patched engine with g++ (~10 s)
```

Requires Python >= 3.9 and a C++ toolchain (`g++`, `make`).

## Environment API (short)

```python
import battle_zones as bz
env = bz.parallel_env("hard", max_cycles=500)   # or "easy"
obs, info = env.reset(seed=0)                   # obs[agent]: (13, 13, 7)
while env.agents:
    actions = {a: 6 for a in env.agents}        # action 6 = stay
    obs, rew, term, trunc, info = env.step(actions)
print(env.get_stats())                          # alive, kills, deaths, winner
```

* Observation channels: `[obstacle, my_team, my_hp, enemy, enemy_hp, red_zone, green_zone]`,
  layout `[y, x, c]`, circular view radius 6.
* Global state `env.state()`: `(45, 45, 7)`, for centralised critics / mixers.
* Blue observations and actions are mirrored, so one policy can play both sides (self-play).

## Notebooks

Both notebooks follow the **staff template** layout (`value-based-baseline` /
`policy-based-baseline`, updated 22/11):

| Notebook | Algorithm | Training opponents |
|---|---|---|
| `notebooks/A_value_based.ipynb` | **VDN** (shared Q, masked additive mix) | Random and the team's heuristic v13 |
| `notebooks/A_policy_based.ipynb` | **MAPPO** (centralised critic `V(o_i, s)`, CTDE) | Random and the team's heuristic v13 |

* Config cell: `SMOKE_TEST`, `EASY_MINUTES=25`, `HARD_MINUTES=30`, `TRAIN_SEEDS`,
  `TRAIN_OPPONENT_MODE`, base-policy auto-detection. Training time is accumulated and
  asserted `<= 60 min` (evaluation excluded).
* The default `heuristic13_curriculum` samples v13 for 15%, 35%, and 65% of episodes
  in the first 20%, next 40%, and last 40% of each setting's training budget.
  Choose `heuristic13` for a v13-only run or `random` for a Random control.
* Algorithm options include `VALUE_ALGO` set to `vdn` or `qmix` and `CRITIC_MODE` set
  to `global` for MAPPO or `local` for IPPO. The default run starts from scratch and
  uses the staff model for evaluation.
* Evaluation: Easy→Easy (20), Hard→Hard (50), Easy→Hard transfer (50) × {random, base};
  missing base rows are written as `status: "pending_base_policy"`.
* Exports: `<algo>_easy.pt`, `<algo>_hard.pt` (+ `*_state.pt`) and `results_A.json`.

### Run on Kaggle

1. Upload the notebook; set **Accelerator = GPU** and **Internet = On**.
2. Add data:
   * dataset `kimanh2002/battle-zones` (environment; any layout with `setup.py` +
     `battle_zones/__init__.py`, or a package-only folder), and
   * model `kimanh2002/base-policy` (variant `PyTorch/state3/1`) for the base-policy evaluation rows.
3. Run all. Outputs land in `/kaggle/working`.

### Merge both results

Each notebook writes its own `results_A.json`; the submission needs one file with both
algorithms:

```bash
python scripts/merge_results.py value_results_A.json policy_results_A.json -o results_A.json
```

### Parallel experiment batch

`scripts/experiment_runner.py` runs the config matrix from `scripts/experiment_specs.py`
across the Kaggle accounts stored in `~/.kaggle/accounts.txt` (API tokens are read
locally and never printed). Each experiment is a private kernel with the course dataset
and the staff base policy attached.

```bash
python scripts/experiment_runner.py --plan        # variant notebooks + state
python scripts/experiment_runner.py --push-one    # pilot one run
python scripts/experiment_runner.py --run         # push/poll/download until done
python scripts/experiment_runner.py --status
python scripts/kaggle_sessions.py --hours 48      # recent kernels + session status per account
```

Results are ranked by `S_B` (against the staff base policy) in
`reports/experiments.md`; raw outputs land in `experiments/<tag>/output/`.

### Trace results to notebooks before writing the report

Use [the policy evidence notebook](notebooks/verify_policy_runs.ipynb) to inspect the
later Random-trained MAPPO and MADDPG runs. With the local `test_algorithm` workspace
next to this repository, the notebook verifies the saved sources, configs, results,
and checkpoint hashes where recorded. For another layout, set `TEST_ALGORITHM_DIR`
before opening Jupyter. The same check is available from the command line.

```bash
python scripts/verify_policy_runs.py --source ../test_algorithm
```

The [archived policy evidence](reports/evidence/policy-runs/verified_results.json)
records the verified run settings and results. The matching training notebooks
and raw results are in the same evidence directory.

The [heuristic history](reports/heuristic_versions_vi.md) records the internal v13
selection. The [Kaggle session archive](reports/evidence/kaggle-session/README.md)
preserves the recorded notebooks, results, and logs from the follow-up MAPPO,
MADDPG, and VDN experiments.

Treat the existing `submission/results_A.json` as a record of its own run. Before
merging a new submission, match the results to the chosen training notebook and
exported Easy and Hard policies. Record the run ID, notebook version or commit,
training opponent, initialization, seed, GPU, budget, and evaluation protocol for
each figure or table. Describe what motivated a change and cite a controlled
comparison when attributing an improvement to that change alone.

See the [tactical heuristic experiment history](reports/heuristic_versions.md)
for the version comparisons, per-side results, and staff evaluation target.

### Build from source

The notebooks are assembled from `notebooks/src/` (jupytext percent format):

```bash
pip install jupytext
python scripts/build_notebooks.py          # -> notebooks/A_*.ipynb
```

### Local smoke test (WSL / Linux)

```bash
bash scripts/wsl_setup.sh                  # venv + env + environment smoke test
bash scripts/smoke_notebooks.sh            # both notebooks with a tiny budget
```


## Deadlines

| Date | Milestone |
|---|---|
| Tue 08/12/2026 | Subtask A: two notebooks + policies + `results_A.json` (code freeze) |
| Sat 12/12/2026 | Subtask B: evaluation notebook + `results_B.json` |
| Wed 16/12/2026 | Report (8 pages, IEEE) |
