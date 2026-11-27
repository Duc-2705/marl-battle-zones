# %% [markdown]
# ## 1. Install MAgent2 and the Battle-Zones environment
#
# On Kaggle: attach the course dataset `kimanh2002/battle-zones` (and, if available,
# the `kimanh2002/base-policy` model) and keep **Internet** on.

# %%
import os, sys, shutil, subprocess, glob
from pathlib import Path

subprocess.run([sys.executable, "-m", "pip", "install", "-q", "magent2==0.3.4"], check=True)


def _is_project(d):
    """`pip install`-able root: setup.py next to battle_zones/__init__.py."""
    d = Path(d)
    return (d / "setup.py").is_file() and (d / "battle_zones" / "__init__.py").is_file()


def _is_package(d):
    """The battle_zones package folder itself (dataset uploaded without setup.py)."""
    d = Path(d)
    return (d / "__init__.py").is_file() and (d / "env.py").is_file() and (d / "csrc").is_dir()


INPUT_ROOT = os.environ.get("BZ_INPUT_ROOT", "/kaggle/input")
proj_dirs = []
if os.environ.get("BZ_SRC"):
    proj_dirs.append(os.environ["BZ_SRC"])
for pat in (f"{INPUT_ROOT}/*/setup.py", f"{INPUT_ROOT}/*/*/setup.py",
            f"{INPUT_ROOT}/*/battle_zones/setup.py", f"{INPUT_ROOT}/*/*/battle_zones/setup.py",
            f"{INPUT_ROOT}/datasets/*/*/setup.py", f"{INPUT_ROOT}/datasets/*/*/battle_zones/setup.py"):
    proj_dirs += [str(Path(p).parent) for p in glob.glob(pat)]
proj_dirs += ["../battle_zones", "./battle_zones"]

src = next((d for d in proj_dirs if os.path.isdir(d) and _is_project(d)), None)
if src is None:  # any depth under the input root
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
        raise FileNotFoundError("battle_zones not found: attach the course dataset or set BZ_SRC/BZ_GIT")

print("Installing battle_zones from:", target)
subprocess.run([sys.executable, "-m", "pip", "install", "-q", target], check=True)

# %% [markdown]
# ## 2. Imports, device and seeding

# %%
import json, time, math, random, warnings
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


seed_everything(0)
print("battle_zones", bz.__version__, "| torch", torch.__version__, "| device", DEVICE,
      torch.cuda.get_device_name(0) if torch.cuda.is_available() else "")
