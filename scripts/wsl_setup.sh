#!/usr/bin/env bash
# Local smoke test in WSL (Ubuntu): installs the env and runs scripts/smoke_kit.py.
set -euo pipefail

PROJ=/mnt/f/Tac_tu_thong_minh_Robot/Project
VENV="$HOME/venvs/bz"

cd "$PROJ"
if [ ! -x "$VENV/bin/python" ]; then
  python3 -m virtualenv -q "$VENV"
fi
# shellcheck disable=SC1091
source "$VENV/bin/activate"

python -m pip install -q --upgrade pip setuptools wheel
python -m pip install -q --index-url https://download.pytorch.org/whl/cpu torch
python -m pip install -q magent2==0.3.4 pillow matplotlib jupytext
python -m pip install -q ./battle_zones
python scripts/smoke_kit.py
