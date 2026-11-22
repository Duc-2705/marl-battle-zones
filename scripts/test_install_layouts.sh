#!/usr/bin/env bash
# Checks that the notebook install cell finds battle_zones in the common Kaggle layouts.
set -euo pipefail

PROJ=/mnt/f/Tac_tu_thong_minh_Robot/Project
source "$HOME/venvs/bz/bin/activate"
cd "$PROJ"

python - <<'PY'
src = open("notebooks/src/common_setup.py").read().split("# %%")
open("/tmp/install_cell.py", "w").write(src[2])
PY

run_case() {
  local name="$1" setup="$2"
  rm -rf /tmp/fake_input
  mkdir -p /tmp/fake_input
  ( cd "$PROJ" && eval "$setup" )
  echo "=== $name ==="
  ( cd /tmp && BZ_INPUT_ROOT=/tmp/fake_input BZ_SRC= python /tmp/install_cell.py 2>&1 \
      | grep -E "installing battle_zones|minimal setup|not found" | tail -2 )
}

run_case "A: <root>/<dataset>/setup.py" \
  "mkdir -p /tmp/fake_input/dsA && cp -r battle_zones /tmp/fake_input/dsA/"
run_case "B: <root>/<dataset>/battle_zones/setup.py" \
  "mkdir -p /tmp/fake_input/dsB && cp -r battle_zones /tmp/fake_input/dsB/battle_zones"
run_case "C: package only, no setup.py" \
  "mkdir -p /tmp/fake_input/dsC && cp -r battle_zones/battle_zones /tmp/fake_input/dsC/battle_zones"
