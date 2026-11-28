"""Experiment matrix for the parallel Kaggle runs."""

DEFAULT_EXP = {
    "EASY_MINUTES": 25.0,
    "HARD_MINUTES": 30.0,
    "BASE_MIX_PROB": 0.5,
    "DEAD_PENALTY": -1.0,
    "HP_SHAPING": 0.0,
    "GREEN_SHAPING": 0.0,
    "INIT_HARD_FROM_EASY": False,
    "DETERMINISTIC_EVAL": False,
}

SHAPING = {"DEAD_PENALTY": -2.0, "HP_SHAPING": 0.02, "GREEN_SHAPING": 0.01}
MIX70 = {"BASE_MIX_PROB": 0.7}

EXPERIMENTS = [
    # --- MAPPO (main candidate) -------------------------------------------------
    {"algo": "mappo", "tag": "d2", "desc": "death -2 + HP/green shaping",
     "overrides": dict(SHAPING)},
    {"algo": "mappo", "tag": "mix70", "desc": "70% base / 30% random",
     "overrides": dict(MIX70)},
    {"algo": "mappo", "tag": "d2mix70", "desc": "death -2 + shaping + 70% base",
     "overrides": {**SHAPING, **MIX70}},
    {"algo": "mappo", "tag": "init", "desc": "hard initialised from easy actor",
     "overrides": {"INIT_HARD_FROM_EASY": True}},
    {"algo": "mappo", "tag": "initd2mix70", "desc": "init + death -2 + shaping + 70% base",
     "overrides": {"INIT_HARD_FROM_EASY": True, **SHAPING, **MIX70}},
    {"algo": "mappo", "tag": "budget2035", "desc": "20/35 min + death -2 + shaping + 70% base",
     "overrides": {"EASY_MINUTES": 20.0, "HARD_MINUTES": 35.0, **SHAPING, **MIX70}},
    # --- round 2: best directions (no shaping; shaping collapsed the policy) -----
    {"algo": "mappo", "tag": "mix70init", "desc": "70% base + hard init from easy",
     "overrides": {"BASE_MIX_PROB": 0.7, "INIT_HARD_FROM_EASY": True}},
    {"algo": "mappo", "tag": "mix100", "desc": "base-policy-only opponent",
     "overrides": {"BASE_MIX_PROB": 1.0}},
    {"algo": "mappo", "tag": "mix70b2035", "desc": "20/35 min + 70% base",
     "overrides": {"EASY_MINUTES": 20.0, "HARD_MINUTES": 35.0, "BASE_MIX_PROB": 0.7}},
    # --- VDN (completeness / report) --------------------------------------------
    {"algo": "vdn", "tag": "d2", "desc": "death -2 + HP/green shaping",
     "overrides": dict(SHAPING)},
    {"algo": "vdn", "tag": "mix70", "desc": "70% base / 30% random",
     "overrides": dict(MIX70)},
    {"algo": "vdn", "tag": "init", "desc": "hard initialised from easy Q-network",
     "overrides": {"INIT_HARD_FROM_EASY": True}},
    {"algo": "vdn", "tag": "d2mix70", "desc": "death -2 + shaping + 70% base",
     "overrides": {**SHAPING, **MIX70}},
]

CONTROLS = [
    ("mappo_ctl", "mappo", "_kaggle_outputs/run2/policy_based/results_A.json",
     "mixed 0.5, no shaping (run 2)"),
    ("vdn_ctl", "vdn", "_kaggle_outputs/run2/value_based/results_A.json",
     "mixed 0.5, no shaping (run 2)"),
]
