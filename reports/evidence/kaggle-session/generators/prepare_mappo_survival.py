"""Build the Kaggle MAPPO survival-reward ablation from the mixed control."""
import ast
from hashlib import sha256
import json
from pathlib import Path

from prepare_mappo_heuristic_mix import DEST, replace_once

ROOT = Path(__file__).resolve().parent
JOB = ROOT / "jobs/mappo_survival/combat-seed0"
REF = ROOT / "outputs/mappo_heuristic7_random/combat-seed0/mappo_heuristic7_random_seed0"
SURVIVAL_REWARD = '''def survivor_margin(state):
    """Return the survival margin from the red training team's perspective."""
    return int(np.count_nonzero(state[..., 1])) - int(np.count_nonzero(state[..., 3]))


'''

CHECKPOINT_HOOK = '''            checkpoint_minutes = cfg.get('checkpoint_minutes')
            if (checkpoint_minutes is not None and not checkpoint_saved
                    and time.monotonic() >= start + checkpoint_minutes * 60
                    and time.monotonic() < deadline):
                with torch.random.fork_rng(devices=[]):
                    export_policy(actor, OUT / f'mappo_{setting}_{checkpoint_minutes}m.pt', device)
                checkpoints[str(checkpoint_minutes)] = steps
                checkpoint_saved = True
                print('checkpoint', setting, checkpoint_minutes, 'minutes', steps, 'steps', flush=True)
'''

PAIRED_EVAL = '''
# Confirm on fresh seeds with both sides represented. The historical weights
# are inputs for this cell only.
def reference_policy(setting):
    filename = f'mappo_{setting}.pt'
    expected = CONTROL_WEIGHTS[filename]
    candidates = [p for p in Path('/kaggle/input').rglob(filename)
                  if hashlib.sha256(p.read_bytes()).hexdigest() == expected]
    assert len(candidates) == 1, (filename, candidates)
    return load_policy(str(candidates[0]), device=DEVICE)


def summarize_paired(games):
    kills = sum(game['kills'] for game in games)
    deaths = sum(game['deaths'] for game in games)
    return dict(episodes=len(games),
                **{key: sum(game['outcome'] == outcome for game in games)
                   for key, outcome in [('wins','win'), ('draws','draw'), ('losses','loss')]},
                kill_pct=100*kills/sum(game['opponents'] for game in games),
                death_pct=100*deaths/sum(game['team_size'] for game in games),
                kd_ratio=kills/deaths if deaths else None,
                mean_steps=sum(game['steps'] for game in games)/len(games))


manifest['paired_seed'] = 20261816
manifest['paired_eval'] = {}
experiment_plan = [('easy_to_easy', 'easy', 'easy', 10),
                   ('hard_to_hard', 'hard', 'hard', 25),
                   ('easy_to_hard', 'easy', 'hard', 25)]
for experiment, trained, tested, pairs in experiment_plan:
    env = bz.parallel_env(tested, max_cycles=CFG['max_cycles'])
    models = {'control': reference_policy(trained), 'survival25': policies[trained]}
    intermediate = OUT / f'mappo_{trained}_{CFG["checkpoint_minutes"]}m.pt'
    if intermediate.is_file():
        models['survival20'] = load_policy(str(intermediate), device=DEVICE)
    rows = []
    try:
        for index in range(pairs):
            seed = manifest['paired_seed'] + index
            for side in ('red', 'blue'):
                for label, policy in models.items():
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
            if index == 0 or (index + 1) % 5 == 0:
                print('paired progress', experiment, index + 1, '/', pairs, flush=True)
    finally:
        env.close()
    summary = {label: summarize_paired([g for g in rows if g['policy'] == label])
               for label in models}
    print('paired result', experiment, summary, flush=True)
    manifest['paired_eval'][experiment] = dict(matches=rows, summary=summary)
    write_json('manifest.json', manifest)

manifest['complete'] = True
write_json('manifest.json', manifest)
'''


def prepare():
    control_nb = DEST / "experiment.ipynb"
    reference = json.loads((REF / "manifest.json").read_text(encoding="utf-8"))
    submission = json.loads((DEST / "submission.json").read_text(encoding="utf-8"))
    assert reference["complete"] and submission["source_hash"] == sha256(control_nb.read_bytes()).hexdigest()
    nb = json.loads(control_nb.read_text(encoding="utf-8"))
    cells = nb["cells"]
    training = "".join(cells[5]["source"])
    assert sha256(training.encode()).hexdigest() == reference["source_sha256"]
    training = replace_once(training, "def collect(", SURVIVAL_REWARD + "def collect(")
    training = replace_once(training, "        if q_mode:\n",
                            "        # Share the per-step change in survivor margin across the team.\n"
                            "        margin_change = survivor_margin(ns) - survivor_margin(state)\n"
                            "        r += cfg['survival_coef'] * margin_change / len(names)\n"
                            "        if q_mode:\n")
    training = replace_once(training, "        replay = deque(maxlen=cfg['replay_steps'])",
                            "        replay = deque(maxlen=cfg['replay_steps'])\n"
                            "        checkpoints = {}\n"
                            "        checkpoint_saved = False")
    training = replace_once(training, "        if updates == 0:", CHECKPOINT_HOOK + "        if updates == 0:")
    training = replace_once(training, "opponents=getattr(opponent, 'stats', None))",
                            "opponents=getattr(opponent, 'stats', None), checkpoints=checkpoints)")

    run = "".join(cells[-1]["source"])
    run = replace_once(run, f"SOURCE_HASH = {reference['source_sha256']!r}",
                       f"SOURCE_HASH = {sha256(training.encode()).hexdigest()!r}\n"
                       f"MIX_CONTROL_SOURCE_HASH = {reference['source_sha256']!r}\n"
                       f"CONTROL_WEIGHTS = {reference['checkpoint_sha256']!r}")
    run = replace_once(run, "combat_mappo=True,",
                       "combat_mappo=True,\n           survival_coef=2.0, checkpoint_minutes=20,")
    run = replace_once(run, "mappo_heuristic7_random_seed0", "mappo_survival_seed0")
    run = replace_once(run, "heuristic7_random_combat_v1", "heuristic7_random_survival_v1")
    run = replace_once(run, "source_sha256=SOURCE_HASH,",
                       "source_sha256=SOURCE_HASH,\n                mixed_control_source_sha256=MIX_CONTROL_SOURCE_HASH,\n"
                       "                paired_control_checkpoint_sha256=CONTROL_WEIGHTS,")
    run = replace_once(run, "try:\n    for handle in probe.handles:",
                       "try:\n    probe.reset(seed=TRAIN_SEED)\n"
                       "    state = probe.state()\n"
                       "    assert state.shape[-1] == 7\n"
                       "    for channel, count in zip((1, 3), probe.alive_counts()):\n"
                       "        assert int(np.count_nonzero(state[..., channel])) == count\n"
                       "    for handle in probe.handles:")
    run = replace_once(run, "manifest['complete'] = True\nwrite_json('manifest.json', manifest)", PAIRED_EVAL.rstrip())
    cells[0]["source"] = [
        "# MAPPO with a shared survivor reward\n",
        "Keep the MAPPO combat configuration and Random + heuristic v7 curriculum.\n",
        "Share the per-step change in survivor margin, scaled by 2 / team size.\n",
        "Train 25 minutes per setting with a 20-minute export for comparison.\n",
    ]
    cells[5]["source"] = training.splitlines(keepends=True)
    cells[-1]["source"] = run.splitlines(keepends=True)
    for entry in cells:
        if entry["cell_type"] == "code":
            ast.parse("".join(entry["source"]))
    JOB.mkdir(parents=True, exist_ok=True)
    (JOB / "experiment.ipynb").write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding="utf-8")
    metadata = json.loads((DEST / "kernel-metadata.json").read_text(encoding="utf-8"))
    metadata.update(id="truonghoangeee/bz-mappo-survival-reward-seed-0",
                    title="BZ MAPPO survival reward seed 0", kernel_sources=[submission["kernel"]])
    (JOB / "kernel-metadata.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    print(JOB)


if __name__ == "__main__":
    prepare()
