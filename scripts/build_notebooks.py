"""Assemble the jupytext sources in notebooks/src into the two Kaggle notebooks.

Usage:  python scripts/build_notebooks.py
Requires jupytext (pip install jupytext).
"""
from pathlib import Path
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "notebooks" / "src"
BUILD = ROOT / "notebooks" / "build"
BUILD.mkdir(parents=True, exist_ok=True)

NOTEBOOKS = {
    "A_policy_based": [
        "hdr_mappo.py",
        "common_setup.py",
        "common_env_eval.py",
        "common_config.py",
        "geometry_teacher.py",
        "mappo_models.py",
        "mappo_train.py",
        "mappo_run.py",
    ],
    "A_value_based": [
        "hdr_vdn.py",
        "common_setup.py",
        "common_env_eval.py",
        "common_config.py",
        "geometry_teacher.py",
        "vdn_models.py",
        "vdn_train.py",
        "vdn_run.py",
    ],
}

for name, parts in NOTEBOOKS.items():
    text = "\n\n".join((SRC / p).read_text(encoding="utf-8").rstrip() for p in parts) + "\n"
    py = BUILD / f"{name}.py"
    py.write_text(text, encoding="utf-8")
    out = ROOT / "notebooks" / f"{name}.ipynb"
    subprocess.run([sys.executable, "-m", "jupytext", "--to", "ipynb", str(py), "--output", str(out)],
                   check=True)
    nb = json.loads(out.read_text(encoding="utf-8"))
    nb.setdefault("metadata", {}).update({
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python"},
    })
    out.write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding="utf-8")
    print("built", out)
