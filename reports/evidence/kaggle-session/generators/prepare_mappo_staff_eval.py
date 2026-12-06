"""Prepare a private CPU evaluation of completed policy checkpoints."""
import argparse
import ast
import hashlib
import json
from pathlib import Path

from build_experiments import cell

ROOT = Path(__file__).resolve().parent
TITLES = {'mappo': 'MAPPO', 'maddpg_discrete': 'MADDPG Discrete'}

RUN = '''import hashlib
from pathlib import Path

torch.set_num_threads(2)
assert not torch.cuda.is_available(), 'This evaluation runs on CPU'
inputs = Path('/kaggle/input')
paths = {}
for name, expected in EXPECTED_HASHES.items():
    matches = [p for p in inputs.rglob(name)
               if hashlib.sha256(p.read_bytes()).hexdigest() == expected]
    if not matches:
        raise FileNotFoundError(f'No input {name} with hash {expected}')
    paths[name] = matches[0]
    print(name, paths[name], flush=True)

policies = {s: load_policy(str(paths[f'{ALGORITHM}_{s}.pt'])) for s in ('easy', 'hard')}
report = dict(training_kernel=TRAIN_KERNEL, training_version=TRAIN_VERSION, training_seed=0,
              device='cpu', eval_seed=EVAL_SEED, evaluation_sha256=EVALUATION_HASH,
              input_sha256=EXPECTED_HASHES, max_cycles=500, results={}, complete=False)
out = Path('/kaggle/working') / f'{ALGORITHM}_staff_eval.json'
for trained, tested, count in [('easy', 'easy', 20), ('hard', 'hard', 50), ('easy', 'hard', 50)]:
    seed_everything(EVAL_SEED)
    staff = load_policy(str(paths['base_policy_hard.pt']))
    print(f'Evaluating {trained} to {tested}: {count} episodes', flush=True)
    result = evaluate(policies[trained], staff, tested, n_episodes=count, seed=EVAL_SEED)
    report['results'][f'{trained}_to_{tested}/staff'] = {
        k: v.item() if isinstance(v, np.generic) else v for k, v in result.items()
    }
    out.write_text(json.dumps(report, indent=2, allow_nan=False))
    print(fmt(result), flush=True)
report['complete'] = True
out.write_text(json.dumps(report, indent=2, allow_nan=False))
'''


def prepare(algorithm='mappo'):
    train_job = ROOT / 'jobs' / f'{algorithm}_final' / 'combat-seed0'
    checkpoints = ROOT / 'outputs' / f'{algorithm}_final' / 'combat-seed0' / f'{algorithm}_combat_seed0'
    source = json.loads((train_job / 'experiment.ipynb').read_text(encoding='utf-8'))
    submitted = json.loads((train_job / 'submission.json').read_text(encoding='utf-8'))
    manifest = json.loads((checkpoints / 'manifest.json').read_text(encoding='utf-8'))
    assert manifest['complete'] and manifest['seed'] == 0 and manifest['algorithm'] == algorithm
    evaluation = ''.join(source['cells'][4]['source'])
    digest = hashlib.sha256(evaluation.encode()).hexdigest()
    assert digest == manifest['evaluation_sha256'], 'Evaluation differs from the completed run'
    checkpoint_paths = [checkpoints / f'{algorithm}_{setting}.pt' for setting in ('easy', 'hard')]
    checkpoint_paths.append(ROOT / 'staff_baseline' / 'base_policy_hard.pt')
    expected_hashes = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in checkpoint_paths}
    training_kernel = submitted['kernel']
    owner = training_kernel.split('/', 1)[0]
    slug = algorithm.replace('_', '-')
    title = TITLES[algorithm]
    run = (
        f'ALGORITHM = {algorithm!r}\n'
        f'EXPECTED_HASHES = {expected_hashes!r}\n'
        f'TRAIN_KERNEL = {training_kernel!r}\n'
        f'TRAIN_VERSION = {submitted["version"]!r}\n'
        f'EVALUATION_HASH = {digest!r}\n'
        + RUN
    )
    source['cells'] = [
        cell(f'# {title} versus staff\nPrivate evaluation of the completed {title} run on CPU.\n',
             'markdown'),
        *source['cells'][1:5], cell(run),
    ]
    for index, entry in enumerate(source['cells']):
        entry['id'] = f'eval-{index}'
        if entry['cell_type'] == 'code':
            ast.parse(''.join(entry['source']))
    directory = ROOT / 'jobs' / f'{algorithm}_staff_eval' / 'combat-seed0'
    directory.mkdir(parents=True, exist_ok=True)
    (directory / 'experiment.ipynb').write_text(json.dumps(source, indent=1), encoding='utf-8')
    metadata = dict(id=f'{owner}/bz-{slug}-combat-staff-eval-seed-0',
                    title=f'BZ {title} combat staff eval seed 0', code_file='experiment.ipynb',
                    language='python', kernel_type='notebook', is_private=True,
                    enable_gpu=False, enable_internet=True,
                    dataset_sources=['kimanh2002/battle-zones'], kernel_sources=[training_kernel],
                    model_sources=['kimanh2002/base-policy/PyTorch/state3/1'], competition_sources=[])
    (directory / 'kernel-metadata.json').write_text(json.dumps(metadata, indent=2), encoding='utf-8')
    print(directory)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--algorithm', choices=TITLES, default='mappo')
    prepare(parser.parse_args().algorithm)
