"""Extend the MAPPO Easy budget while retaining the trained Hard checkpoint."""
import ast
from hashlib import sha256
import json
from pathlib import Path

from prepare_mappo_heuristic_mix import DEST, replace_once

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "jobs/mappo_heuristic7_random/easy30-seed0"
REF_ARTIFACTS = ROOT / "outputs/mappo_heuristic7_random/combat-seed0/mappo_heuristic7_random_seed0"

EVALUATE = '''# Access the staff and reference weights only after MAPPO has finished training.
DEVICE = torch.device('cpu')
torch.set_num_threads(2)

def find_checkpoint(filename, expected):
    candidates = [p for p in Path('/kaggle/input').rglob(filename)
                  if hashlib.sha256(p.read_bytes()).hexdigest() == expected]
    assert len(candidates) == 1, (filename, candidates)
    return candidates[0]

easy25 = load_policy(str(find_checkpoint('mappo_easy.pt', EASY25_HASH)), device=DEVICE)
staff = load_policy(str(find_checkpoint('base_policy_hard.pt', STAFF_HASH)), device=DEVICE)
easy30 = load_policy(str(OUT / 'mappo_easy.pt'), device=DEVICE)
manifest['staff_sha256'] = STAFF_HASH
manifest['easy25_sha256'] = EASY25_HASH
manifest['hard25_sha256'] = HARD25_HASH
manifest['total_with_retained_hard_seconds'] = manifest['total_training_seconds'] + HARD25_SECONDS
assert manifest['total_with_retained_hard_seconds'] <= 3600
write_json('manifest.json', manifest)

# Match the original evaluation: MAPPO plays red, same seed range and staff.
for label, policy in [('easy25', easy25), ('easy30', easy30)]:
    for setting, count in [('easy', 20), ('hard', 50)]:
        seed_everything(EVAL_SEED)
        metrics = evaluate(policy, staff, setting, n_episodes=count, seed=EVAL_SEED)
        result = {k: v.item() if isinstance(v, np.generic) else v for k, v in metrics.items()}
        manifest['results'][f'{label}_to_{setting}/staff'] = result
        print(label, setting, fmt(result), flush=True)
        write_json('results_A.json', manifest['results'])
        write_json('manifest.json', manifest)

NEW_SEED = 20261716
manifest['paired_eval_seed'] = NEW_SEED
manifest['paired_eval'] = {}
for setting, pairs in [('easy', 10), ('hard', 25)]:
    env = bz.parallel_env(setting, max_cycles=CFG['max_cycles'])
    rows = manifest['paired_eval'][setting] = []
    try:
        for index in range(pairs):
            seed = NEW_SEED + index
            for side in ('red', 'blue'):
                for label, policy in [('easy25', easy25), ('easy30', easy30)]:
                    seed_everything(seed)
                    red, blue = (policy, staff) if side == 'red' else (staff, policy)
                    stats, _ = run_episode(env, red, blue, seed)
                    other = 'blue' if side == 'red' else 'red'
                    outcome = ('draw' if stats['winner'] == 'draw' else
                               'win' if stats['winner'] == side else 'loss')
                    rows.append(dict(policy=label, seed=seed, side=side, outcome=outcome,
                                     kills=int(stats[side+'_kills']), deaths=int(stats[side+'_deaths']),
                                     team_size=int(stats['n_'+side]), opponents=int(stats['n_'+other]),
                                     steps=int(stats['frames'])))
            write_json('manifest.json', manifest)
        for label in ('easy25', 'easy30'):
            games = [g for g in rows if g['policy'] == label]
            print('paired', label, setting,
                  {outcome: sum(g['outcome'] == outcome for g in games)
                   for outcome in ('win', 'draw', 'loss')}, flush=True)
    finally:
        env.close()
manifest['complete'] = True
write_json('manifest.json', manifest)
'''


def prepare():
    notebook = json.loads((DEST / "experiment.ipynb").read_text(encoding="utf-8"))
    reference = json.loads((REF_ARTIFACTS / "manifest.json").read_text(encoding="utf-8"))
    previous = json.loads((DEST / "submission.json").read_text(encoding="utf-8"))
    assert reference["complete"] and previous["version"] == 1
    assert previous["source_hash"] == sha256((DEST / "experiment.ipynb").read_bytes()).hexdigest()
    hashes = reference["checkpoint_sha256"]
    run = "".join(notebook["cells"][-1]["source"]).split("# Evaluate exported policies", 1)[0]
    run = replace_once(run, "train_minutes=25.", "train_minutes=30.")
    run = replace_once(run, "[[0.2, 0.15], [0.6, 0.35], [1.0, 0.65]]",
                       "[[5/30, 0.15], [15/30, 0.35], [1.0, 0.65]]")
    run = replace_once(run, "for setting in ('easy', 'hard'):", "for setting in ('easy',):")
    run = replace_once(run, "mappo_heuristic7_random_seed0", "mappo_heuristic7_random_easy30_seed0")
    run = replace_once(run, "heuristic7_random_combat_v1", "heuristic7_random_easy30_v1")
    constants = (f"EASY25_HASH = {hashes['mappo_easy.pt']!r}\n"
                 f"HARD25_HASH = {hashes['mappo_hard.pt']!r}\n"
                 f"HARD25_SECONDS = {reference['training']['hard']['train_and_export_seconds']!r}\n"
                 f"STAFF_HASH = {reference['staff_sha256']!r}\n")
    notebook["cells"][0]["source"] = [
        "# MAPPO Easy 30-minute follow-up\n",
        "Train Easy from scratch on the same curriculum with five additional minutes at the final mix.\n",
        "Evaluate against staff and retain the Hard checkpoint from the preceding run.\n",
    ]
    notebook["cells"][-1]["source"] = (constants + run + EVALUATE).splitlines(keepends=True)
    for entry in notebook["cells"]:
        if entry["cell_type"] == "code":
            ast.parse("".join(entry["source"]))
    metadata = json.loads((DEST / "kernel-metadata.json").read_text(encoding="utf-8"))
    metadata.update(id="truonghoangeee/bz-mappo-heuristic7-easy30-seed-0",
                    title="BZ MAPPO heuristic7 Easy30 seed 0",
                    kernel_sources=[previous["kernel"]])
    OUTPUT.mkdir(parents=True, exist_ok=True)
    (OUTPUT / "experiment.ipynb").write_text(json.dumps(notebook, ensure_ascii=False, indent=1), encoding="utf-8")
    (OUTPUT / "kernel-metadata.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    print(OUTPUT)


if __name__ == "__main__":
    prepare()
