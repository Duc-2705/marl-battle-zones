"""Build a private Kaggle notebook from the recorded MAPPO combat control."""
import ast
from hashlib import sha256
import json
from pathlib import Path

from build_experiments import cell

ROOT = Path(__file__).resolve().parent
ID = "truonghoangeee/bz-mappo-heuristic7-random-seed-0"
DEST = ROOT / "jobs/mappo_heuristic7_random/combat-seed0"
CONTROL = ROOT / "jobs/mappo_final/combat-seed0/experiment.ipynb"
HEURISTIC = ROOT.parent / "marl-battle-zones-workflow/notebooks/src/common_env_eval.py"

OPPONENT = '''class CurriculumOpponent:
    """Sample one training opponent per episode and log the realized mixture."""

    def __init__(self, seed, start, deadline, schedule):
        self.rng = np.random.default_rng(seed + 901)
        self.random = RandomPolicy(seed=seed)
        self.start, self.deadline, self.schedule = start, deadline, schedule
        self.stats = {name: dict(episodes=0, wins=0, draws=0, losses=0, steps=0)
                      for name in ('random', 'heuristic7')}
        self.choose()

    def choose(self):
        fraction = (time.monotonic() - self.start) / (self.deadline - self.start)
        probability = next((probability for end, probability in self.schedule if fraction < end),
                           self.schedule[-1][1])
        if self.rng.random() < probability:
            self.name, self.policy = 'heuristic7', TacticalHeuristicV7Policy()
        else:
            self.name, self.policy = 'random', self.random

    def act(self, obs):
        self.stats[self.name]['steps'] += 1
        return self.policy.act(obs)

    def on_episode_end(self, game):
        result = {'red': 'wins', 'blue': 'losses', 'draw': 'draws'}[game['winner']]
        self.stats[self.name][result] += 1
        self.stats[self.name]['episodes'] += 1
        self.choose()
'''

AFTER_TRAIN = '''# Evaluate exported policies on CPU under the staff evaluation protocol.
DEVICE = torch.device('cpu')
torch.set_num_threads(2)
staff_paths = list(Path('/kaggle/input').rglob('base_policy_hard.pt'))
assert len(staff_paths) == 1, staff_paths
staff_path = staff_paths[0]
manifest['staff_sha256'] = hashlib.sha256(staff_path.read_bytes()).hexdigest()
assert manifest['staff_sha256'] == 'fcf3a1a02b07054f3dde45f1ff21887442bd78f248efb16cdea4a938a5d7c195'
staff = load_policy(str(staff_path), device=DEVICE)
policies = {setting: load_policy(str(OUT / f'mappo_{setting}.pt'), device=DEVICE)
            for setting in ('easy', 'hard')}

def against_heuristic(policy, setting, count):
    env = bz.parallel_env(setting, max_cycles=CFG['max_cycles'])
    games = []
    try:
        for offset in range(count):
            bot = TacticalHeuristicV7Policy()
            stats, _ = run_episode(env, policy, bot, EVAL_SEED + offset)
            games.append(stats)
    finally:
        env.close()
    wins = sum(row['winner'] == 'red' for row in games)
    draws = sum(row['winner'] == 'draw' for row in games)
    return dict(setting=setting, episodes=count, win=wins/count, draw=draws/count,
                loss=(count-wins-draws)/count,
                kill_pct=100*sum(int(row['red_kills']) for row in games)/sum(int(row['n_blue']) for row in games),
                death_pct=100*sum(int(row['red_deaths']) for row in games)/sum(int(row['n_red']) for row in games))

for trained, tested, count in [('easy','easy',20), ('hard','hard',50), ('easy','hard',50)]:
    for label, other in [('random', RandomPolicy(seed=7)), ('staff', staff)]:
        seed_everything(EVAL_SEED)
        result = evaluate(policies[trained], other, tested, n_episodes=count, seed=EVAL_SEED)
        result = {k: v.item() if isinstance(v, np.generic) else v for k, v in result.items()}
        manifest['results'][f'{trained}_to_{tested}/{label}'] = result
        print(trained, 'to', tested, label, fmt(result), flush=True)
    if trained == tested:
        seed_everything(EVAL_SEED)
        result = against_heuristic(policies[trained], tested, count)
        manifest['results'][f'{trained}_to_{tested}/heuristic7'] = result
        print(trained, 'to', tested, 'heuristic7', result, flush=True)
    write_json('results_A.json', manifest['results'])
    write_json('manifest.json', manifest)
manifest['complete'] = True
write_json('manifest.json', manifest)
'''


def replace_once(source, old, new):
    if source.count(old) != 1:
        raise ValueError(f"Expected one occurrence of {old!r}")
    return source.replace(old, new, 1)


def prepare():
    notebook = json.loads(CONTROL.read_text(encoding="utf-8"))
    cells = notebook["cells"]
    training, run = ("".join(cells[i]["source"]) for i in (5, 6))
    control_hash = sha256(training.encode()).hexdigest()
    heuristic_source = HEURISTIC.read_text(encoding="utf-8")
    classes = {"HeuristicPolicy", "TacticalHeuristicPolicy", "TacticalHeuristicV3Policy",
               "TacticalHeuristicV5Policy", "TacticalHeuristicV6Policy", "TacticalHeuristicV7Policy"}
    nodes = [node for node in ast.parse(heuristic_source).body
             if (isinstance(node, ast.ClassDef) and node.name in classes)
             or (isinstance(node, ast.Assign)
                 and ast.unparse(node.targets[0]) == "HEURISTIC5_OPTIONS")]
    heuristic = "\n\n\n".join(ast.get_source_segment(heuristic_source, node) for node in nodes)
    training = replace_once(training, "episodes.append(env.get_stats())",
                            "stats = env.get_stats()\n            episodes.append(stats)\n"
                            "            if hasattr(opponent, 'on_episode_end'):\n"
                            "                opponent.on_episode_end(stats)")
    training = replace_once(training, "!= 'random' or 'staff_path' in cfg:",
                            "not in ('random', 'heuristic7_random') or 'staff_path' in cfg:")
    training = replace_once(training, "Train from scratch against random.",
                            "Use an in-house training opponent and initialize from scratch.")
    training = replace_once(training, "opponent = RandomPolicy(seed=seed+1)",
                            "opponent = (CurriculumOpponent(seed+1, start, deadline, cfg['heuristic_schedule'])\n"
                            "                    if cfg['training_opponent'] == 'heuristic7_random'\n"
                            "                    else RandomPolicy(seed=seed+1))")
    training = replace_once(training, "updates=updates, episodes=len(episodes))",
                            "updates=updates, episodes=len(episodes),\n"
                            "                                   opponents=getattr(opponent, 'stats', None))")
    run = run.split("policies = {setting: load_policy", 1)[0]
    run = replace_once(run, "training_opponent='random',",
                       "training_opponent='heuristic7_random',\n"
                       "           heuristic_schedule=[[0.2, 0.15], [0.6, 0.35], [1.0, 0.65]],")
    run = replace_once(run, f"SOURCE_HASH = {control_hash!r}",
                       f"SOURCE_HASH = {sha256(training.encode()).hexdigest()!r}\n"
                       f"CONTROL_SOURCE_HASH = {control_hash!r}\n"
                       f"HEURISTIC_HASH = {sha256(heuristic.encode()).hexdigest()!r}")
    run = replace_once(run, "random_only_combat_v1", "heuristic7_random_combat_v1")
    run = replace_once(run, "from pathlib import Path", "import hashlib\nfrom pathlib import Path")
    run = replace_once(run, "mappo_combat_seed0", "mappo_heuristic7_random_seed0")
    run = replace_once(run, "source_sha256=SOURCE_HASH,", "source_sha256=SOURCE_HASH,\n"
                       "                control_source_sha256=CONTROL_SOURCE_HASH, heuristic_sha256=HEURISTIC_HASH,")
    run = replace_once(run, "assert manifest['total_training_seconds'] <= 3600",
                       "assert manifest['total_training_seconds'] <= 3600\n"
                       "manifest['checkpoint_sha256'] = {\n"
                       "    path.name: hashlib.sha256(path.read_bytes()).hexdigest() for path in OUT.glob('*.pt')}")
    cells[0]["source"] = ["# MAPPO combat with Random and heuristic v7\n",
                          "Train from scratch for 25 minutes per setting with a fixed opponent per episode.\n",
                          "Keep the recorded MAPPO combat architecture, rewards, and training seed.\n"]
    cells[5]["source"] = training.splitlines(keepends=True)
    cells[6]["source"] = (run + AFTER_TRAIN).splitlines(keepends=True)
    opponent_code = cell(f"{heuristic}\n\n\n{OPPONENT}")
    opponent_code["id"] = "curriculum-opponents"
    cells.insert(6, opponent_code)
    for entry in cells:
        if entry["cell_type"] == "code":
            ast.parse("".join(entry["source"]))
    DEST.mkdir(parents=True, exist_ok=True)
    (DEST / "experiment.ipynb").write_text(json.dumps(notebook, ensure_ascii=False, indent=1), encoding="utf-8")
    metadata = json.loads((CONTROL.parent / "kernel-metadata.json").read_text(encoding="utf-8"))
    metadata.update(id=ID, title="BZ MAPPO heuristic7 random seed 0",
                    model_sources=["kimanh2002/base-policy/PyTorch/state3/1"])
    (DEST / "kernel-metadata.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    print(DEST)


if __name__ == "__main__":
    prepare()
