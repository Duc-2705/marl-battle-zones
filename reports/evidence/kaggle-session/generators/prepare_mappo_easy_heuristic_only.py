"""Prepare the Easy MAPPO opponent ablation using recorded Kaggle notebooks."""
import ast
from hashlib import sha256
import json

from prepare_mappo_easy_selfplay import JOB as SELFPLAY
from prepare_mappo_heuristic_mix import DEST, replace_once


JOB = DEST.parent / "easy-heuristic-only-seed0"


def verified_notebook(directory):
    raw = (directory / "experiment.ipynb").read_bytes()
    submission = json.loads((directory / "submission.json").read_bytes())
    assert sha256(raw).hexdigest() == submission["source_hash"]
    return json.loads(raw)


def digest(source):
    return sha256(source.encode()).hexdigest()


def prepare():
    notebook = verified_notebook(SELFPLAY)
    cells = notebook["cells"]
    opponent = "".join(verified_notebook(DEST)["cells"][6]["source"])
    training, old_opponent, run = ("".join(cells[i]["source"]) for i in (5, 6, 7))
    old_training_hash = digest(training)
    training = replace_once(training, ", cfg['snapshot_minutes']", "")
    training = replace_once(training, "            opponent.capture_snapshot(actor)\n", "")
    training = training.replace("'heuristic7_random'", "'heuristic7_only'")
    run = replace_once(run, old_training_hash, digest(training))
    run = replace_once(run, digest(old_opponent), digest(opponent))
    run = replace_once(run, "training_opponent='heuristic7_random'", "training_opponent='heuristic7_only'")
    run = replace_once(run, "[[0.2, 0.15, 0.0], [0.6, 0.35, 0.0], [1.0, 0.45, 0.20]]", "[[1.0, 1.0]]")
    run = replace_once(run, "snapshot_minutes=[10, 15, 20], ", "")
    run = replace_once(run, "heuristic7_random_selfplay_easy_v1", "heuristic7_only_easy_v1")
    run = replace_once(run, "mappo_easy_selfplay_seed0", "mappo_easy_heuristic_only_seed0")
    run = run.replace("selfplay25", "heuristic_only25").replace("selfplay20", "heuristic_only20")
    run = replace_once(run, "    manifest['training'][setting] = timing",
                       "    assert timing['opponents']['random']['steps'] == 0\n"
                       "    assert timing['opponents']['heuristic7']['episodes'] == timing['episodes'] > 0\n"
                       "    manifest['training'][setting] = timing")
    cells[0]["source"] = ["# MAPPO Easy against heuristic v7 only\n",
                          "Train from scratch for 25 minutes. Evaluate both exports against staff after training."]
    for index, body in ((5, training), (6, opponent), (7, run)):
        cells[index]["source"] = body.splitlines(keepends=True)
    for cell in cells:
        if cell["cell_type"] == "code":
            ast.parse("".join(cell["source"]))
    metadata = json.loads((SELFPLAY / "kernel-metadata.json").read_bytes())
    metadata.update(id="truonghoangeee/bz-mappo-easy-heuristic-only-seed-0",
                    title="BZ MAPPO Easy heuristic only seed 0")
    JOB.mkdir(parents=True, exist_ok=True)
    (JOB / "experiment.ipynb").write_text(json.dumps(notebook, ensure_ascii=False, indent=1), encoding="utf-8")
    (JOB / "kernel-metadata.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")


if __name__ == "__main__":
    prepare()
