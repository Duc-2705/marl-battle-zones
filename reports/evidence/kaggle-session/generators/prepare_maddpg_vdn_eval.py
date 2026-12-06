"""Reassemble the supplied VDN TorchScript archives and prepare a local duel."""
import argparse
import ast
import hashlib
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

import torch

ROOT = Path(__file__).resolve().parent
SETTINGS = ('easy', 'hard')
MATCHEVAL = '''import argparse
import hashlib
from pathlib import Path

assert DEVICE.type == 'cpu'
torch.set_num_threads(2)

parser = argparse.ArgumentParser()
parser.add_argument('--maddpg', type=Path, required=True)
parser.add_argument('--vdn', type=Path, required=True)
parser.add_argument('--output', type=Path, required=True)
args = parser.parse_args()


def verified_policy(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != MODEL_HASHES[path.name]:
        raise ValueError(f'Hash mismatch for {path}')
    return load_policy(str(path))


def summarize(games):
    return dict(
        episodes=len(games),
        wins=sum(game['result'] == 'win' for game in games),
        draws=sum(game['result'] == 'draw' for game in games),
        losses=sum(game['result'] == 'loss' for game in games),
        kill_pct=100 * sum(game['kills'] for game in games) / sum(game['opponents'] for game in games),
        death_pct=100 * sum(game['deaths'] for game in games) / sum(game['team_size'] for game in games),
        mean_steps=sum(game['steps'] for game in games) / len(games),
    )


output = args.output
report = dict(training_kernel=TRAIN_KERNEL, opponent='vdn_h8_s',
              evaluation_seed=EVAL_SEED, model_sha256=MODEL_HASHES, max_cycles=500,
              device='cpu', torch_version=str(torch.__version__),
              environment_version=bz.__version__, results={}, complete=False)
for setting, pairs in [('easy', 10), ('hard', 25)]:
    maddpg = verified_policy(args.maddpg / f'maddpg_discrete_{setting}.pt')
    vdn = verified_policy(args.vdn / f'vdn_h8_s_{setting}.pt')
    games = []
    env = bz.parallel_env(setting, max_cycles=report['max_cycles'])
    try:
        for i, seed in enumerate(range(EVAL_SEED, EVAL_SEED + pairs), start=1):
            for side, red, blue in [('red', maddpg, vdn), ('blue', vdn, maddpg)]:
                seed_everything(seed)
                stats, _ = run_episode(env, red, blue, seed)
                other = 'blue' if side == 'red' else 'red'
                winner = stats['winner']
                games.append(dict(seed=seed, maddpg_side=side,
                                  result='draw' if winner == 'draw' else
                                  ('win' if winner == side else 'loss'),
                                  kills=int(stats[f'{side}_kills']),
                                  deaths=int(stats[f'{side}_deaths']),
                                  team_size=int(stats[f'n_{side}']),
                                  opponents=int(stats[f'n_{other}']), steps=int(stats['frames'])))
            if i == 1 or i % 5 == 0:
                print(f'{setting} {i}/{pairs} paired seeds', summarize(games), flush=True)
    finally:
        env.close()
    report['results'][setting] = dict(
        total=summarize(games),
        by_side={side: summarize([game for game in games if game['maddpg_side'] == side])
                 for side in ('red', 'blue')},
        matches=games,
    )
    output.write_text(json.dumps(report, indent=2, allow_nan=False))
report['complete'] = True
output.write_text(json.dumps(report, indent=2, allow_nan=False))
'''


def reassemble(folder, filename):
    expected = filename.stem
    archive_root = folder / expected if (folder / expected).is_dir() else folder
    required = ('data.pkl', 'version', 'constants.pkl', 'code', 'data')
    if not all((archive_root / entry).exists() for entry in required):
        raise ValueError(f'Incomplete TorchScript archive at {archive_root}')
    with ZipFile(filename, 'w', compression=ZIP_DEFLATED) as archive:
        for path in sorted(archive_root.rglob('*')):
            relative = path.relative_to(archive_root)
            if path.is_file() and relative.parts[0] in (
                *required, '.data', 'constants', 'traced_inputs', 'traced_inputs.pkl', 'byteorder'
            ):
                archive.write(path, f'{expected}/{relative.as_posix()}')
    model = torch.jit.load(str(filename), map_location='cpu').eval()
    for batch in (1, 81):
        obs = torch.zeros(batch, 13, 13, 7)
        obs[:, 6, 6, 1:3] = 1.0
        obs[:, 6, 7, 3:5] = 1.0
        with torch.inference_mode():
            logits = model(obs)
        if logits.shape != (batch, 21) or not logits.isfinite().all():
            raise ValueError(f'Invalid TorchScript output for {filename.name}')
    print(f'{filename.name}: valid TorchScript, {filename.stat().st_size:,} bytes')


def prepare(folders):
    torch.set_num_threads(2)
    train_job = ROOT / 'jobs' / 'maddpg_discrete_final' / 'combat-seed0'
    submitted = json.loads((train_job / 'submission.json').read_text(encoding='utf-8'))
    train_kernel = submitted['kernel']
    checkpoints = ROOT.parent / submitted['output_directory'] / 'maddpg_discrete_combat_seed0'
    source = json.loads((train_job / 'experiment.ipynb').read_text(encoding='utf-8'))
    directory = ROOT / 'jobs' / 'maddpg_discrete_vdn_eval' / 'combat-seed0'
    directory.mkdir(parents=True, exist_ok=True)
    model_hashes = {}
    for setting, folder in zip(SETTINGS, folders):
        maddpg = checkpoints / f'maddpg_discrete_{setting}.pt'
        model_hashes[maddpg.name] = hashlib.sha256(maddpg.read_bytes()).hexdigest()
        vdn = directory / f'vdn_h8_s_{setting}.pt'
        reassemble(folder, vdn)
        model_hashes[vdn.name] = hashlib.sha256(vdn.read_bytes()).hexdigest()
    setup = (
        'import json, random\nimport numpy as np\nimport torch\nimport battle_zones as bz\n'
        'DEVICE = torch.device("cpu")\n'
        'def seed_everything(seed):\n'
        '    random.seed(seed)\n    np.random.seed(seed)\n    torch.manual_seed(seed)\n'
    )
    helpers = '\n'.join(''.join(entry['source']) for entry in source['cells'][3:5])
    runner = '\n'.join((setup, helpers, f'TRAIN_KERNEL = {train_kernel!r}',
                        f'MODEL_HASHES = {model_hashes!r}', MATCHEVAL))
    ast.parse(runner)
    (directory / 'local_eval.py').write_text(runner, encoding='utf-8')
    print(directory)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('easy', type=Path)
    parser.add_argument('hard', type=Path)
    arguments = parser.parse_args()
    prepare((arguments.easy, arguments.hard))
