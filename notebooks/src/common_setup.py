# %% [markdown]
# ## 1. Install MAgent2 and the Battle-Zones environment
#
# On Kaggle: attach the course dataset `battle-zones` and turn *Internet* on.

# %%
import os, sys, shutil, subprocess, glob
from pathlib import Path

subprocess.run([sys.executable, "-m", "pip", "install", "-q", "magent2==0.3.4"], check=True)


def _is_project(d):
    """A directory `pip install` can build: setup.py + battle_zones/__init__.py."""
    d = Path(d)
    return (d / "setup.py").is_file() and (d / "battle_zones" / "__init__.py").is_file()


def _is_package(d):
    """The battle_zones package folder itself (dataset uploaded without setup.py)."""
    d = Path(d)
    return (d / "__init__.py").is_file() and (d / "env.py").is_file() and (d / "csrc").is_dir()


# Common Kaggle dataset layouts, then an exhaustive recursive fallback.
# BZ_INPUT_ROOT lets you point the search at another mount (default: /kaggle/input).
INPUT_ROOT = os.environ.get("BZ_INPUT_ROOT", "/kaggle/input")
proj_dirs = []
if os.environ.get("BZ_SRC"):
    proj_dirs.append(os.environ["BZ_SRC"])
for pat in (f"{INPUT_ROOT}/*/setup.py", f"{INPUT_ROOT}/*/*/setup.py",
            f"{INPUT_ROOT}/*/battle_zones/setup.py", f"{INPUT_ROOT}/*/*/battle_zones/setup.py"):
    proj_dirs += [str(Path(p).parent) for p in glob.glob(pat)]
proj_dirs += ["../battle_zones", "./battle_zones"]

src = next((d for d in proj_dirs if os.path.isdir(d) and _is_project(d)), None)
if src is None:  # e.g. <root>/<dataset>/<sub>/<sub>/battle_zones/setup.py
    for sp in glob.glob(f"{INPUT_ROOT}/**/setup.py", recursive=True):
        if _is_project(Path(sp).parent):
            src = str(Path(sp).parent)
            break

BUILD_DIR = "/tmp/battle_zones_src"
if src is not None:
    shutil.rmtree(BUILD_DIR, ignore_errors=True)      # /kaggle/input is read-only
    shutil.copytree(src, BUILD_DIR)
    target = BUILD_DIR
else:
    # Last resort: the dataset contains only the package folder (no setup.py).
    pkg = next((Path(p).parent for p in glob.glob(f"{INPUT_ROOT}/**/__init__.py", recursive=True)
                if _is_package(Path(p).parent)), None)
    if pkg is not None:
        shutil.rmtree(BUILD_DIR, ignore_errors=True)
        os.makedirs(BUILD_DIR)
        shutil.copytree(pkg, Path(BUILD_DIR) / "battle_zones")
        Path(BUILD_DIR, "setup.py").write_text(
            "from setuptools import setup\n"
            "setup(name='battle_zones', version='1.0.0', packages=['battle_zones'],\n"
            "      package_data={'battle_zones': ['csrc/*', 'csrc/*/*']}, include_package_data=True)\n")
        target = BUILD_DIR
        print("built a minimal setup.py around", pkg)
    elif os.environ.get("BZ_GIT"):
        target = os.environ["BZ_GIT"]
    else:
        tree = []
        for root, dirs, _ in os.walk(INPUT_ROOT):
            depth = Path(root).relative_to(INPUT_ROOT).parts
            if len(depth) <= 3:
                tree.append("  " * len(depth) + (depth[-1] if depth else "/") + "/")
            if len(depth) >= 3:
                dirs[:] = []
        raise FileNotFoundError(
            "battle_zones not found (no setup.py next to battle_zones/__init__.py).\n"
            "Attach the course dataset or set BZ_GIT / BZ_SRC.\n"
            "/kaggle/input tree:\n" + "\n".join(tree[:80]))

print("installing battle_zones from", target)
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
