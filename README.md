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
│   ├── A_value_based.ipynb  # VDN (+ self-play)
│   ├── A_policy_based.ipynb # MAPPO (+ self-play)
│   └── src/                 # jupytext sources used to build the notebooks
└── scripts/
    ├── build_notebooks.py   # src/*.py -> notebooks/A_*.ipynb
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

| Notebook | Algorithm | Self-play |
|---|---|---|
| `notebooks/A_value_based.ipynb` | **VDN** (value decomposition, replay + target net) | frozen Q snapshots |
| `notebooks/A_policy_based.ipynb` | **MAPPO** (centralised critic, CTDE) | frozen actor snapshots |

Both are self-contained, run top-to-bottom, train on `easy` and `hard`, export
`<algo>_easy.pt` / `<algo>_hard.pt` (TorchScript `obs -> logits`) and write
`results_A.json` with the official evaluation table.

### Run on Kaggle

1. Upload the notebook to Kaggle; set **Accelerator = GPU** and **Internet = On**.
2. Add data: attach the course `battle-zones` dataset, or upload the `battle_zones/`
   folder from this repo as a dataset. The install cell accepts any of these layouts:
   `<root>/<ds>/setup.py`, `<root>/<ds>/battle_zones/setup.py`, or a package-only folder
   (`battle_zones/{__init__.py,env.py,csrc}`). Override the search with
   `BZ_SRC=<folder containing setup.py>` (or `BZ_GIT=<url>`).
3. Run all. Outputs land in `/kaggle/working`.

Training uses a fixed schedule (`BZ_MAX_ITERS` / `BZ_MAX_ENV_STEPS`) plus a wall-clock
guard (`CFG["total_train_minutes"]`, 54 min by default). If the guard cuts a run short,
lower the schedule so that runs stay reproducible.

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
