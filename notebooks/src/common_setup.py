# %% [markdown]
# ## 1. Install MAgent2 and the Battle-Zones environment
#
# On Kaggle: attach the course dataset `battle-zones` and turn *Internet* on.

# %%
import os, sys, shutil, subprocess, glob

subprocess.run([sys.executable, "-m", "pip", "install", "-q", "magent2==0.3.4"], check=True)

BZ_GIT = os.environ.get("BZ_GIT", "")   # e.g. "git+https://github.com/<course>/battle_zones.git"
candidates = ([os.path.join(os.environ.get("BZ_SRC", "/nonexistent"), "setup.py")]
              + glob.glob("/kaggle/input/*/battle_zones/setup.py")
              + glob.glob("/kaggle/input/*/*/battle_zones/setup.py")
              + ["../battle_zones/setup.py", "./battle_zones/setup.py"])
src = next((os.path.dirname(p) for p in candidates if os.path.exists(p)), None)
if src is not None:
    tmp = "/tmp/battle_zones_src"            # /kaggle/input is read-only -> build from a copy
    shutil.rmtree(tmp, ignore_errors=True)
    shutil.copytree(src, tmp)
    target = tmp
elif BZ_GIT:
    target = BZ_GIT
else:
    raise FileNotFoundError("battle_zones not found: attach the dataset or set BZ_GIT")
print("installing battle_zones from", src or BZ_GIT)
subprocess.run([sys.executable, "-m", "pip", "install", "-q", target], check=True)

# %% [markdown]
# ## 2. Imports, device and configuration

# %%
import json, time, math, random, copy, warnings
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F
import matplotlib.pyplot as plt

warnings.filterwarnings("ignore", message=r".*torch\.jit.*", category=FutureWarning)

import battle_zones as bz

DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")
OUT_DIR = "/kaggle/working" if os.path.isdir("/kaggle/working") else "./outputs"
os.makedirs(OUT_DIR, exist_ok=True)


def seed_everything(seed):
    random.seed(seed); np.random.seed(seed); torch.manual_seed(seed)
    torch.cuda.manual_seed_all(seed)
    torch.backends.cudnn.deterministic = True
    torch.backends.cudnn.benchmark = False


seed_everything(0)
print("battle_zones", bz.__version__, "| torch", torch.__version__, "| device", DEVICE,
      torch.cuda.get_device_name(0) if torch.cuda.is_available() else "")

# %%
# All training knobs live here.  `BZ_*` environment variables only override the budget
# so that the same notebook can be smoke-tested on a small run.
CFG = dict(
    seed=0,
    total_train_minutes=float(os.environ.get("BZ_TOTAL_MINUTES", 54.0)),
    max_cycles=int(os.environ.get("BZ_MAX_CYCLES", 500)),
    obs_shape=(13, 13, 7),
    gamma=0.99, gae_lambda=0.95, max_grad_norm=0.5,
    # training-only reward shaping (evaluation never uses rewards)
    reward_args=dict(step_reward=0.0, dead_penalty=-1.0, attack_penalty=-0.02),
    approach_coef=0.05,
    # official evaluation protocol (same seeds and episode counts as the starting kit)
    eval_seed=2026_12_16,
    eval_easy_eps=int(os.environ.get("BZ_EVAL_EASY", 20)),
    eval_hard_eps=int(os.environ.get("BZ_EVAL_HARD", 50)),
    # Subtask B baseline (released 09/12); leave empty during Subtask A
    base_policy_path=os.environ.get("BZ_BASE_POLICY", ""),
)
CFG["minutes_per_setting"] = CFG["total_train_minutes"] / 2.0
print(json.dumps({k: v for k, v in CFG.items() if k != "reward_args"}, indent=2))
