#!/usr/bin/env bash
# Fast smoke test of both notebooks: 15 s/setting, 1 eval episode, short episodes.
set -euo pipefail

cd "$(dirname "$0")/.."
# shellcheck disable=SC1091
source "$HOME/venvs/bz/bin/activate"

python scripts/build_notebooks.py

echo "=== A_policy_based (MAPPO) ==="
BZ_SMOKE=1 BZ_MAX_CYCLES=20 BZ_N_EASY=1 BZ_N_HARD=1 BASE_POLICY_PATH= \
  python notebooks/build/A_policy_based.py

echo "=== A_value_based (VDN) ==="
BZ_SMOKE=1 BZ_MAX_CYCLES=20 BZ_N_EASY=1 BZ_N_HARD=1 BASE_POLICY_PATH= \
  python notebooks/build/A_value_based.py
