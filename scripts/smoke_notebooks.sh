#!/usr/bin/env bash
# Fast smoke test of both notebooks: tiny budget, short episodes, 1 eval episode.
set -euo pipefail

cd "$(dirname "$0")/.."
# shellcheck disable=SC1091
source "$HOME/venvs/bz/bin/activate"

python scripts/build_notebooks.py

echo "=== A_policy_based (MAPPO) ==="
BZ_MAX_CYCLES=30 BZ_TOTAL_MINUTES=0.6 BZ_MAX_ITERS=4 \
BZ_SNAPSHOT_AFTER=1 BZ_SNAPSHOT_EVERY=1 BZ_EVAL_EASY=1 BZ_EVAL_HARD=1 \
  python notebooks/build/A_policy_based.py

echo "=== A_value_based (VDN) ==="
BZ_MAX_CYCLES=30 BZ_TOTAL_MINUTES=0.6 BZ_MAX_ENV_STEPS=400 \
BZ_WARMUP=20 BZ_BUFFER=100 BZ_SNAPSHOT_AFTER=100 BZ_SNAPSHOT_EVERY=50 \
BZ_EVAL_EASY=1 BZ_EVAL_HARD=1 \
  python notebooks/build/A_value_based.py
