"""Generate self-contained Kaggle notebooks and private job metadata."""
import argparse
import ast
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ALGORITHMS = ('ippo', 'mappo', 'maa2c', 'coma', 'maddpg_discrete', 'happo_distilled')

INSTALL = '''import os, sys, shutil, subprocess
from pathlib import Path
subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', 'magent2==0.3.4'], check=True)
sources = list(Path('/kaggle/input').rglob('setup.py'))
sources = [p.parent for p in sources
           if (p.parent / 'battle_zones' / 'env.py').is_file()]
assert len(sources) == 1, f'Expected one Battle-Zones package, found {sources}'
source = sources[0]
target = Path('/tmp/policy_benchmark_battle_zones')
if target.exists():
    shutil.rmtree(target)
shutil.copytree(source, target)
subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', str(target)], check=True)
'''

RUN = '''import hashlib, platform
from pathlib import Path
OUT_DIR = str(Path('/kaggle/working') / f'{ALGORITHM}_seed{TRAIN_SEED}')
Path(OUT_DIR).mkdir(parents=True, exist_ok=True)
assert MODE == 'smoke' or torch.cuda.is_available(), 'A GPU is required for a comparable timed experiment'
assert 0 < MINUTES_PER_SETTING and 2 * MINUTES_PER_SETTING <= 55
assert MODE in ('smoke', 'screening', 'final')
CFG = dict(train_minutes=MINUTES_PER_SETTING, max_cycles=500, rollout_len=8 if MODE == 'smoke' else 32,
           gamma=.99, gae_lambda=.95, lr=3e-4, epochs=4, batch_steps=4,
           clip=.2, ent_coef=.01, approach_coef=.05, tau=.01, replay_steps=512,
           reward_args=dict(step_reward=0., dead_penalty=-1., attack_penalty=-.02))
CFG['training_opponent'] = 'random'
manifest = dict(algorithm=ALGORITHM, seed=TRAIN_SEED, mode=MODE, config=CFG,
                protocol='evaluation_only_baseline_v1', initialization='random_from_scratch',
                source_sha256=ALGORITHM_SHA256, evaluation_sha256=EVALUATION_SHA256,
                python=platform.python_version(), torch=str(torch.__version__),
                cuda=torch.version.cuda, gpu=torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CPU',
                staff_model='kimanh2002/base-policy/pyTorch/state3/1',
                baseline_sha256=None, training={}, results={})
write_json = lambda name, value: Path(OUT_DIR, name).write_text(json.dumps(value, indent=2, allow_nan=False))
write_json('manifest.json', manifest)
for setting in ('easy', 'hard'):
    t0 = time.monotonic()
    actor, history, timing = train(ALGORITHM, setting, CFG, TRAIN_SEED, DEVICE,
        bz, seed_everything, RandomPolicy, team_names, stack_obs)
    export_policy(actor, Path(OUT_DIR, f'{ALGORITHM}_{setting}.pt'), DEVICE,
                  deterministic=ALGORITHM == 'maddpg_discrete')
    write_json(f'{setting}_history.json', history)
    timing['train_and_export_seconds'] = time.monotonic() - t0
    manifest['training'][setting] = timing
    write_json('manifest.json', manifest)
total = sum(t['train_and_export_seconds'] for t in manifest['training'].values())
manifest['total_training_seconds'] = total
assert total <= 3600, f'Training limit exceeded: {total}'
print('Total training including exports:', total, 'seconds')
# Staff weights are accessed only after both training phases have completed.
baseline_candidates = list(Path('/kaggle/input').rglob('base_policy_hard.pt'))
if MODE != 'smoke':
    assert len(baseline_candidates) == 1, f'Attach staff model state3/1. Found {baseline_candidates}'
baseline_path = baseline_candidates[0] if baseline_candidates else None
manifest['baseline_sha256'] = hashlib.sha256(baseline_path.read_bytes()).hexdigest() if baseline_path else None
write_json('manifest.json', manifest)
policies = {s: load_policy(str(Path(OUT_DIR, f'{ALGORITHM}_{s}.pt'))) for s in ('easy', 'hard')}
for trained, tested, count in (('easy', 'easy', 20), ('hard', 'hard', 50), ('easy', 'hard', 50)):
    opponents = ['random'] + (['staff'] if baseline_path else [])
    for opponent in opponents:
        seed_everything(EVAL_SEED)
        blue = RandomPolicy(seed=7) if opponent == 'random' else load_policy(str(baseline_path))
        episodes = 2 if MODE == 'smoke' else count
        result = evaluate(policies[trained], blue, tested, n_episodes=episodes, seed=EVAL_SEED)
        result = {k: float(v) if isinstance(v, (np.floating, np.integer)) else v for k, v in result.items()}
        result['score'] = .8*(result['win']+.5*result['draw']) + .2*(result['kill_pct']-result['death_pct']+100)/200
        key = f'{trained}_to_{tested}/{opponent}'
        manifest['results'][key] = result
        write_json('manifest.json', manifest)
        print(key, fmt(result), 'score=', result['score'])
manifest['complete'] = True
write_json('manifest.json', manifest)
write_json('results_A.json' if MODE != 'smoke' else 'smoke_results.json', manifest['results'])
import matplotlib.pyplot as plt
fig, axes = plt.subplots(1, 3, figsize=(15, 4))
for setting in ('easy', 'hard'):
    history = json.loads(Path(OUT_DIR, f'{setting}_history.json').read_text())
    history = [h for h in history if 'entropy' in h]
    for ax, metric in zip(axes, ('actor_loss', 'value_loss', 'entropy')):
        ax.plot([h['minutes'] for h in history], [h[metric] for h in history], label=setting)
        ax.set(xlabel='Training minutes', ylabel=metric)
        ax.grid(alpha=.3)
        ax.legend()
fig.tight_layout()
fig.savefig(Path(OUT_DIR, 'training_curves.png'), dpi=140)
plt.show()
'''


def cell(source, kind='code'):
    result = dict(cell_type=kind, metadata={}, source=source.splitlines(keepends=True))
    if kind == 'code':
        result.update(execution_count=None, outputs=[])
    return result


def build(args):
    reference = json.loads((ROOT / 'staff_reference.ipynb').read_text(encoding='utf-8'))
    code = [''.join(c['source']) for c in reference['cells'] if c['cell_type'] == 'code']
    imports = next(s for s in code if 'import torch' in s and 'DEVICE =' in s)
    interface = next(s for s in code if 'class RandomPolicy' in s)
    evaluation_source = next(s for s in code if 'def evaluate(' in s)
    # Preserve official functions, including their original text, byte for byte.
    tree = ast.parse(evaluation_source)
    loop = next(n for n in tree.body if isinstance(n, ast.For))
    evaluation = ''.join(evaluation_source.splitlines(keepends=True)[:loop.lineno-1])
    algorithm_source = (ROOT / 'algorithms.py').read_text(encoding='utf-8')
    for algorithm in args.algorithms:
        for seed in args.seeds:
            phase = 'cpu_smoke' if args.cpu else args.mode
            job = ROOT / 'jobs' / phase / f'{algorithm}-seed{seed}'
            job.mkdir(parents=True, exist_ok=True)
            config = f'ALGORITHM = {algorithm!r}\nTRAIN_SEED = {seed}\nMODE = {args.mode!r}\nMINUTES_PER_SETTING = {args.minutes}\n'
            config += f'ALGORITHM_SHA256 = {hashlib.sha256(algorithm_source.encode()).hexdigest()!r}\n'
            config += f'EVALUATION_SHA256 = {hashlib.sha256(evaluation.encode()).hexdigest()!r}\n'
            notebook = dict(nbformat=4, nbformat_minor=5,
                metadata=dict(kernelspec=dict(display_name='Python 3', language='python', name='python3')),
                cells=[cell(f'# {algorithm.upper()} — seed {seed}\n'
                            'Battle-Zones experiment. See configuration and manifest for budgets.\n'
                            'Staff baseline is evaluation-only. Training starts from random weights against random.\n'
                            'HAPPO_DISTILLED includes timed distillation to a shared local actor.\n'
                            'MADDPG_DISCRETE uses straight-through Gumbel actions.\n', 'markdown'),
                       cell(INSTALL), cell(imports), cell(interface), cell(evaluation),
                       cell(config), cell(algorithm_source), cell(RUN)])
            for index, c in enumerate(notebook['cells']):
                c['id'] = f'cell-{index}'
            (job / 'experiment.ipynb').write_text(json.dumps(notebook, ensure_ascii=False, indent=1), encoding='utf-8')
            metadata = dict(id=f'{args.owner}/bz-{algorithm.replace("_", "-")}-{phase.replace("_", "-")}-seed-{seed}',
                title=f'BZ {algorithm} {phase.replace("_", " ")} seed {seed}', code_file='experiment.ipynb',
                language='python', kernel_type='notebook', is_private=True, enable_gpu=not args.cpu,
                enable_internet=True, dataset_sources=['kimanh2002/battle-zones'],
                model_sources=['kimanh2002/base-policy/pyTorch/state3/1'],
                kernel_sources=[], competition_sources=[])
            (job / 'kernel-metadata.json').write_text(json.dumps(metadata, indent=2), encoding='utf-8')
            (job / 'protocol.json').write_text(json.dumps(dict(
                protocol='evaluation_only_baseline_v1', training_opponent='random',
                initialization='random_from_scratch'), indent=2), encoding='utf-8')
    print(f'Generated {len(args.algorithms)*len(args.seeds)} jobs in {ROOT / "jobs" / phase}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--owner', default='truonghoangeee')
    parser.add_argument('--seeds', type=int, nargs='+', default=[0, 1, 2])
    parser.add_argument('--algorithms', choices=ALGORITHMS, nargs='+', default=list(ALGORITHMS))
    parser.add_argument('--mode', choices=['smoke', 'screening', 'final'], default='screening')
    parser.add_argument('--minutes', type=float, default=5.)
    parser.add_argument('--cpu', action='store_true', help='Kaggle CPU installation checks, smoke mode only')
    args = parser.parse_args()
    if not 0 < args.minutes <= 27.5:
        parser.error('Use 0 < minutes <= 27.5 per setting, preserving time for exports')
    if args.cpu and args.mode != 'smoke':
        parser.error('CPU jobs are only for smoke checks')
    build(args)
