# %% [markdown]
# ## 4. Experiment configuration (staff-template layout)
#
# * `SMOKE_TEST` — quick run with 15 s per setting (local debug).
# * `EASY_MINUTES + HARD_MINUTES <= 55` — leaves a buffer under the official 60-minute
#   training limit (evaluation time is not counted).
# * `EXP["OPPONENT_MODE"]` selects the training opponent, including the team's
#   rule-based heuristic and its Random curriculum. In the default curriculum, v13 is
#   sampled for 15%, 35%, and 65% of episodes across the 0–20%, 20–60%, and 60–100%
#   portions of each setting's training budget. Staff is used for evaluation.

# %%
SMOKE_TEST = os.environ.get("BZ_SMOKE", "0") == "1"

# Experiment knobs (kept on one line so scripts/experiment_runner.py can replace it).
EXP = {"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": False, "VDN_LR": 2e-4, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": False, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": False, "INIT_FROM_BASE": False, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": False, "GEO_IMIT_WEIGHT": 0.0, "GEO_RANK_WEIGHT": 0.0, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": False, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.0, "GEO_RANK_MIN": 0.0, "FEATURE_Q": False, "NSTEP": 1, "DUELING_Q": False, "GEO_RANK_MIN_VISIBLE": 0.0, "GEO_RANK_MIN_HIDDEN": 0.0, "HP_SWING_WEIGHT": 0.0, "LR_END": 0.0, "AUX_LOSS_WEIGHT": 0.0, "ACTOR_FEATURES": False, "ACTOR_QUADS": False, "HARD_LEGAL": False, "GEO_WARM_FRAC": 0.0, "SYMPLAY": 0.0}

EASY_MINUTES = float(os.environ.get("BZ_EASY_MINUTES", EXP["EASY_MINUTES"]))
HARD_MINUTES = float(os.environ.get("BZ_HARD_MINUTES", EXP["HARD_MINUTES"]))
assert EASY_MINUTES + HARD_MINUTES <= 55.0, "Leave a buffer under the 60-minute training limit"
TRAINING_LIMIT_SECONDS = 60 * 60

TRAIN_SEEDS = {"easy": 123, "hard": 456}
N_EASY = int(os.environ.get("BZ_N_EASY", 20))
N_HARD = int(os.environ.get("BZ_N_HARD", 50))
MAX_CYCLES = int(os.environ.get("BZ_MAX_CYCLES", 500))

# --- staff baseline for evaluation ------------------------------------------
BASE_POLICY_PATH = os.environ.get("BASE_POLICY_PATH", "")
if not BASE_POLICY_PATH:
    for pat in (f"{INPUT_ROOT}/models/kimanh2002/base-policy/*/*/*/**/base_policy_hard.pt",
                f"{INPUT_ROOT}/**/base_policy_hard.pt"):
        found = glob.glob(pat, recursive=True)
        if found:
            BASE_POLICY_PATH = found[0]
            break
base_policy = (load_policy(BASE_POLICY_PATH)
               if BASE_POLICY_PATH and os.path.isfile(BASE_POLICY_PATH) else None)
print("Staff base policy:", BASE_POLICY_PATH if base_policy is not None
      else "not attached (base-policy rows will be marked pending)")

# Use the same value for the sampler, training log, and exported results.
TRAIN_OPPONENT_MODE = str(EXP.get("OPPONENT_MODE", "heuristic13_curriculum")).lower()


def make_opponent_sampler(seed, budget_seconds=None):
    """Select Random, a built-in heuristic, or this run's self-play snapshots."""
    mode = TRAIN_OPPONENT_MODE
    if mode not in ("random", "selfplay", "league", "heuristic", "heuristic_mix",
                    "heuristic2", "heuristic2_mix", "heuristic3", "heuristic4", "heuristic5",
                    "heuristic6", "heuristic7", "heuristic13", "heuristic13_curriculum",
                    "league4", "league4_mix"):
        raise ValueError("OPPONENT_MODE must be random, selfplay, league, heuristic, "
                         "heuristic_mix, heuristic2, heuristic2_mix, heuristic3, heuristic4, heuristic5 "
                         "heuristic6, heuristic7, heuristic13, heuristic13_curriculum, league4 or league4_mix")
    return OpponentSampler(seed, mode=mode,
                           pool_size=int(EXP.get("POOL_SIZE", 5)),
                           random_mix=float(EXP.get("RANDOM_MIX", 0.2)),
                           budget_seconds=budget_seconds)


# WALL-CLOCK BUDGET: only the train functions count, NOT the evaluation cells.
train_seconds_used = 0.0


def allowed_training_seconds(requested_minutes):
    left = TRAINING_LIMIT_SECONDS - train_seconds_used
    if left <= 0:
        raise RuntimeError("60-minute combined training budget exhausted")
    return min(requested_minutes * 60, left)


print(dict(SMOKE_TEST=SMOKE_TEST, EASY_MINUTES=EASY_MINUTES, HARD_MINUTES=HARD_MINUTES,
           TRAIN_SEEDS=TRAIN_SEEDS, TRAIN_OPPONENT_MODE=TRAIN_OPPONENT_MODE,
           base_policy=bool(base_policy), eval_episodes=dict(easy=N_EASY, hard=N_HARD),
           EXP=EXP))
