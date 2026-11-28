# %% [markdown]
# ## 4. Experiment configuration (staff-template layout)
#
# * `SMOKE_TEST` — quick run with 15 s per setting (local debug).
# * `EASY_MINUTES + HARD_MINUTES <= 55` — leaves a buffer under the official 60-minute
#   training limit (evaluation time is not counted).
# * `TRAIN_OPPONENT_MODE` — `'random'` (template default) or `'mixed'` (50 % staff base
#   policy / 50 % random). The updated rules allow the staff base policy as a training
#   opponent; mixed is selected automatically when the model is attached.

# %%
SMOKE_TEST = os.environ.get("BZ_SMOKE", "0") == "1"

# Experiment knobs (kept on one line so scripts/experiment_runner.py can replace it).
EXP = {"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.5, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "INIT_HARD_FROM_EASY": False, "INIT_FROM_BASE": False, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": False}

EASY_MINUTES = float(os.environ.get("BZ_EASY_MINUTES", EXP["EASY_MINUTES"]))
HARD_MINUTES = float(os.environ.get("BZ_HARD_MINUTES", EXP["HARD_MINUTES"]))
assert EASY_MINUTES + HARD_MINUTES <= 55.0, "Leave a buffer under the 60-minute training limit"
TRAINING_LIMIT_SECONDS = 60 * 60

TRAIN_SEEDS = {"easy": 123, "hard": 456}
N_EASY = int(os.environ.get("BZ_N_EASY", 20))
N_HARD = int(os.environ.get("BZ_N_HARD", 50))
MAX_CYCLES = int(os.environ.get("BZ_MAX_CYCLES", 500))

# --- staff base policy (allowed as opponent or for initialisation) ----------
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

TRAIN_OPPONENT_MODE = os.environ.get(
    "TRAIN_OPPONENT_MODE", "mixed" if base_policy is not None else "random")
if SMOKE_TEST:
    TRAIN_OPPONENT_MODE = "random"


def make_opponent_sampler(seed):
    """Return a per-episode opponent sampler: base policy and/or random."""
    rng = np.random.default_rng(seed + 900)
    random_policy = RandomPolicy(seed=seed + 901)
    if TRAIN_OPPONENT_MODE == "mixed":
        if base_policy is None:
            raise RuntimeError("mixed opponent training requires base_policy_hard.pt")
        p = float(EXP["BASE_MIX_PROB"])
        return lambda: base_policy if rng.random() < p else random_policy
    if TRAIN_OPPONENT_MODE != "random":
        raise ValueError("TRAIN_OPPONENT_MODE must be 'random' or 'mixed'")
    return lambda: random_policy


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
