"""Verify the recorded policy experiments against their exact Kaggle notebooks."""
import argparse
import ast
import hashlib
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SETTINGS = ("easy", "hard")


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def digest(data):
    return hashlib.sha256(data).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def source_cell(cells, marker):
    matches = [cell for cell in cells if marker in cell]
    require(len(matches) == 1, f"Expected one notebook cell containing {marker!r}")
    return matches[0]


def notebook_values(cells):
    """Read the known literal config and the legacy screening condition without running code."""
    values = {}

    def scalar(node):
        if isinstance(node, ast.Name):
            return values[node.id]
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                and node.func.id == "dict" and not node.args
                and all(kw.arg is not None for kw in node.keywords)):
            return {kw.arg: scalar(kw.value) for kw in node.keywords}
        if isinstance(node, ast.IfExp):
            condition = node.test
            if (isinstance(condition, ast.Compare) and len(condition.ops) == 1
                    and isinstance(condition.ops[0], ast.Eq)):
                matched = scalar(condition.left) == scalar(condition.comparators[0])
                return scalar(node.body if matched else node.orelse)
        return ast.literal_eval(node)

    for source in cells:
        for statement in ast.parse(source).body:
            if not isinstance(statement, ast.Assign) or len(statement.targets) != 1:
                continue
            target = statement.targets[0]
            if isinstance(target, ast.Name):
                if target.id in {"MODE", "MINUTES_PER_SETTING", "TRAIN_SEED", "EVAL_SEED"}:
                    values[target.id] = scalar(statement.value)
                elif target.id == "CFG":
                    values["CFG"] = scalar(statement.value)
            elif (isinstance(target, ast.Subscript) and isinstance(target.value, ast.Name)
                  and target.value.id == "CFG"):
                values["CFG"][scalar(target.slice)] = scalar(statement.value)
    return values


def read_run(root, name, job, output, algorithm, seed):
    notebook_path = root / "jobs" / job / "experiment.ipynb"
    output_path = root / "outputs" / output
    manifest_path = output_path / "manifest.json"
    manifest = read_json(manifest_path)
    require(manifest["complete"] and (manifest["algorithm"], manifest["seed"]) == (algorithm, seed),
            f"Incomplete or wrong manifest: {manifest_path}")
    cells = ["".join(c["source"]) for c in read_json(notebook_path)["cells"]
             if c["cell_type"] == "code"]
    algorithm_hash = digest(source_cell(cells, "def update_on_policy(").encode())
    evaluation_hash = digest(source_cell(cells, "def run_episode(").encode())
    notebook_hash = digest(notebook_path.read_bytes())
    values = notebook_values(cells)
    require(algorithm_hash == manifest["source_sha256"], f"Training source mismatch: {name}")
    require(values["CFG"] == manifest["config"], f"Training config mismatch: {name}")
    if "TRAIN_SEED" in values:
        require(values["TRAIN_SEED"] == seed, f"Training seed mismatch: {name}")
    if "evaluation_sha256" in manifest:
        require(evaluation_hash == manifest["evaluation_sha256"], f"Evaluation source mismatch: {name}")
    if "evaluation_seed" in manifest:
        require(values["EVAL_SEED"] == manifest["evaluation_seed"], f"Evaluation seed mismatch: {name}")
    completion = output_path.parent / "download_complete.json" if manifest["mode"] == "screening" else None
    submission_path = completion or (notebook_path.parent / "submission.json")
    submitted = read_json(submission_path)
    if submitted.get("source_hash"):
        require(notebook_hash == submitted["source_hash"], f"Submitted notebook mismatch: {name}")
    result_path = output_path / ("diagnostic_results.json" if manifest["mode"] == "diagnostic"
                                 else "results_A.json")
    require(read_json(result_path) == manifest["results"], f"Results mismatch: {name}")

    checkpoints = {f"{algorithm}_{setting}.pt":
                   digest((output_path / f"{algorithm}_{setting}.pt").read_bytes()) for setting in SETTINGS}
    history = {}
    for setting in SETTINGS:
        rows = read_json(output_path / f"{setting}_history.json")
        keys = ("minutes", "attack_fraction", "attack_when_in_range", "recent_train_kills")
        history[setting] = {point: {k: row[k] for k in keys if k in row}
                            for point, row in (("first", rows[0]), ("last", rows[-1]))}
    return dict(name=name, notebook=notebook_path.relative_to(root).as_posix(),
                results_path=result_path.relative_to(root).as_posix(),
                kernel=submitted["kernel"], kernel_version=submitted.get("version"),
                notebook_sha256=notebook_hash, source_sha256=algorithm_hash,
                evaluation_sha256=evaluation_hash, eval_seed=values["EVAL_SEED"],
                eval_hash_in_manifest="evaluation_sha256" in manifest,
                submission_hash_verified="source_hash" in submitted,
                checkpoint_sha256=checkpoints, protocol=manifest["protocol"], gpu=manifest["gpu"],
                training_seed=seed, training_seconds=manifest["total_training_seconds"],
                config=manifest["config"], results=manifest["results"], diagnostics=history)


def collect(root):
    runs = {}
    for algorithm in ("mappo", "maddpg_discrete"):
        for seed in range(3):
            tag = f"{algorithm}-seed{seed}"
            name = f"{algorithm}_screening_seed{seed}"
            runs[name] = read_run(root, name, f"screening/{tag}", f"screening/{tag}/{algorithm}_seed{seed}",
                                  algorithm, seed)
    name = "mappo_no_approach"
    runs[name] = read_run(root, name, "mappo_diagnostic/no-approach-seed0",
                          "mappo_diagnostic/no-approach-seed0/mappo_no_approach_seed0", "mappo", 0)
    staff = {}
    staff_hash = digest((root / "staff_baseline/base_policy_hard.pt").read_bytes())
    for algorithm in ("mappo", "maddpg_discrete"):
        name = f"{algorithm}_combat"
        run = read_run(root, name, f"{algorithm}_final/combat-seed0",
                       f"{algorithm}_final/combat-seed0/{name}_seed0", algorithm, 0)
        runs[name] = run
        staff_path = root / f"outputs/{algorithm}_staff_eval/combat-seed0/{algorithm}_staff_eval.json"
        result = read_json(staff_path)
        require(result["complete"] and result["training_kernel"] == run["kernel"]
                and result["training_version"] == run["kernel_version"]
                and result["training_seed"] == run["training_seed"]
                and result["evaluation_sha256"] == run["evaluation_sha256"]
                and result["eval_seed"] == run["eval_seed"], f"Staff evaluation does not match {name}")
        require(result["input_sha256"] == {**run["checkpoint_sha256"], "base_policy_hard.pt": staff_hash},
                f"Staff evaluation checkpoint mismatch: {name}")
        staff[algorithm] = dict(path=staff_path.relative_to(root).as_posix(), **result)
    duel_path = root / "outputs/maddpg_discrete_vdn_eval/combat-seed0/maddpg_vs_vdn.json"
    duel = read_json(duel_path)
    maddpg = runs["maddpg_discrete_combat"]
    require(duel["complete"] and duel["training_kernel"] == maddpg["kernel"]
            and duel["evaluation_seed"] == maddpg["eval_seed"], "Wrong VDN duel")
    opponent_files = {f"vdn_h8_s_{part}.pt": digest(
        (root / "jobs/maddpg_discrete_vdn_eval/combat-seed0" / f"vdn_h8_s_{part}.pt").read_bytes())
        for part in SETTINGS}
    require(duel["model_sha256"] == {**maddpg["checkpoint_sha256"], **opponent_files},
            "VDN duel checkpoint mismatch")
    submission = read_json(REPO / "submission/results_A.json")
    return dict(runs=runs, staff=staff, duel=dict(path=duel_path.relative_to(root).as_posix(), **duel),
                team_submission=[{k: row.get(k) for k in
                                  ("algorithm", "training_opponent_mode", "train_seeds", "training_seconds")}
                                 for row in submission["algorithms"]])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, default=REPO.parent / "test_algorithm")
    args = parser.parse_args()
    print(json.dumps(collect(args.source), indent=2))
