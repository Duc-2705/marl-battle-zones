"""Build the Easy MAPPO run with survival shaping in the final phase."""
import ast
from hashlib import sha256
import json

from prepare_mappo_easy_heuristic_only import verified_notebook
from prepare_mappo_heuristic_mix import DEST, replace_once
from prepare_mappo_survival import JOB as SURVIVAL_JOB


JOB = DEST.parent / "easy-late-survival-seed0"
KERNEL = "truonghoangeee/bz-mappo-easy-late-survival-seed-0"


def prepare():
    notebook = verified_notebook(SURVIVAL_JOB)
    cells = notebook["cells"]
    training, run = ("".join(cells[i]["source"]) for i in (5, 7))
    old_hash = sha256(training.encode()).hexdigest()
    training = replace_once(training, "deadline, stack_obs, q_mode=False):",
                            "deadline, stack_obs, q_mode=False, survival_coef=0.):")
    training = replace_once(training, """        # Share the per-step change in survivor margin across the team.
        margin_change = survivor_margin(ns) - survivor_margin(state)
        r += cfg['survival_coef'] * margin_change / len(names)
""", """        if survival_coef:
            margin_change = survivor_margin(ns) - survivor_margin(state)
            r += survival_coef * margin_change / len(names)
""")
    training = replace_once(training, "        while time.monotonic() < teacher_deadline:\n",
                            "        while time.monotonic() < teacher_deadline:\n"
                            "            elapsed_minutes = (time.monotonic() - start) / 60\n"
                            "            survival_coef = (cfg['survival_coef']\n"
                            "                             if elapsed_minutes >= cfg['survival_start_minute']\n"
                            "                             else 0.)\n")
    training = replace_once(training, "q_mode=algorithm in ('coma', 'happo_distilled'))",
                            "q_mode=algorithm in ('coma', 'happo_distilled'),\n"
                            "                                     survival_coef=survival_coef)")
    training = replace_once(training, "episodes=len(episodes), updates=updates, **metrics)",
                            "episodes=len(episodes), updates=updates,\n"
                            "                           survival_coef=survival_coef, **metrics)")
    run = replace_once(run, old_hash, sha256(training.encode()).hexdigest())
    run = replace_once(run, "survival_coef=2.0, checkpoint_minutes=20,",
                       "survival_coef=1.0, survival_start_minute=15, checkpoint_minutes=20,")
    run = replace_once(run, "for setting in ('easy', 'hard'):", "for setting in ('easy',):")
    run = replace_once(run, "for setting in ('easy', 'hard')}", "for setting in ('easy',)}")
    run = replace_once(run, "('hard','hard',50), ", "")
    run = replace_once(run, "                   ('hard_to_hard', 'hard', 'hard', 25),\n", "")
    run = replace_once(run, "mappo_survival_seed0", "mappo_easy_late_survival_seed0")
    run = replace_once(run, "heuristic7_random_survival_v1", "heuristic7_random_easy_late_survival_v1")
    run = replace_once(run, "manifest['paired_seed'] = 20261816", "manifest['paired_seed'] = 20261916")
    run = replace_once(run, """    if intermediate.is_file():
        models['survival20'] = load_policy(str(intermediate), device=DEVICE)
""", """    assert intermediate.is_file(), intermediate
    models['survival20'] = load_policy(str(intermediate), device=DEVICE)
""")
    cells[0]["source"] = [
        "# MAPPO Easy with late survival shaping\n",
        "Train from scratch on Easy for 25 minutes with the original Random and v7 curriculum.\n",
        "From minute 15, share the per-step change in survivor margin divided by team size.\n",
        "Evaluate the 20-minute and 25-minute checkpoints with staff after training.\n",
        "Use the same paired seeds and sides as the Easy self-play and v7-only comparisons.\n",
    ]
    for index, body in ((5, training), (7, run)):
        cells[index]["source"] = body.splitlines(keepends=True)
    for cell in cells:
        if cell["cell_type"] == "code":
            ast.parse("".join(cell["source"]))
    metadata = json.loads((SURVIVAL_JOB / "kernel-metadata.json").read_bytes())
    metadata.update(id=KERNEL, title="BZ MAPPO Easy late survival seed 0")
    JOB.mkdir(parents=True, exist_ok=True)
    (JOB / "experiment.ipynb").write_text(json.dumps(notebook, ensure_ascii=False, indent=1), encoding="utf-8")
    (JOB / "kernel-metadata.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")


if __name__ == "__main__":
    prepare()
