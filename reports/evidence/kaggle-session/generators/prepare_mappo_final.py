"""Build a private, Random-only train-and-evaluate notebook."""
import argparse
import ast
import hashlib
import json
from pathlib import Path

from build_experiments import INSTALL, cell

ROOT = Path(__file__).resolve().parent
COMMON_CONFIG = dict(
    train_minutes=25., max_cycles=500, rollout_len=64, gamma=.99,
    lr=2.5e-4, approach_coef=.4, replay_steps=512, training_opponent='random',
    reward_args=dict(step_reward=-.002, dead_penalty=-.2, attack_penalty=0.,
                     attack_opponent_reward=.4),
)
CONFIGS = {
    'mappo': dict(batch_steps=16, gae_lambda=.95, epochs=4, clip=.2,
                  target_kl=.025, ent_coef=.015, combat_mappo=True),
    'maddpg_discrete': dict(batch_steps=8, tau=.01, combat_maddpg=True),
}

RUN = '''from pathlib import Path

TRAIN_SEED = 0
assert torch.cuda.is_available(), 'Select a GPU before running this notebook'
DEVICE = torch.device('cuda')

# Check the actual installed engine before allocating the training budget.
probe = bz.parallel_env('easy', max_cycles=1, seed=TRAIN_SEED)
try:
    for handle in probe.handles:
        start, mapping = probe.env.get_view2attack(handle)
        expected = np.full((13, 13), -1, dtype=np.int32)
        expected.ravel()[list(ATTACK_CELLS)] = np.arange(8)
        assert start == 13 and np.array_equal(mapping, expected), 'Attack indices differ from the mask'
finally:
    probe.close()
print('Battle-Zones attack indices verified', flush=True)

OUT = Path('/kaggle/working') / f'{ALGORITHM}_combat_seed0'
OUT.mkdir(exist_ok=True)
manifest = dict(algorithm=ALGORITHM, seed=TRAIN_SEED, mode='final',
                protocol='random_only_combat_v1', initialization='random_from_scratch',
                config=CFG, gpu=torch.cuda.get_device_name(0), torch=str(torch.__version__),
                source_sha256=SOURCE_HASH, evaluation_sha256=EVALUATION_HASH,
                evaluation_seed=EVAL_SEED, training={}, results={}, complete=False)

def write_json(filename, value):
    (OUT / filename).write_text(json.dumps(value, indent=2, allow_nan=False))

write_json('manifest.json', manifest)
for setting in ('easy', 'hard'):
    started = time.monotonic()
    actor, history, timing = train(ALGORITHM, setting, CFG, TRAIN_SEED, DEVICE, bz,
        seed_everything, RandomPolicy, team_names, stack_obs)
    export_policy(actor, OUT / f'{ALGORITHM}_{setting}.pt', DEVICE,
                  deterministic=ALGORITHM == 'maddpg_discrete')
    timing['train_and_export_seconds'] = time.monotonic() - started
    manifest['training'][setting] = timing
    write_json(f'{setting}_history.json', history)
    write_json('manifest.json', manifest)
    print(setting, timing, flush=True)
manifest['total_training_seconds'] = sum(
    row['train_and_export_seconds'] for row in manifest['training'].values())
assert manifest['total_training_seconds'] <= 3600
write_json('manifest.json', manifest)

policies = {setting: load_policy(str(OUT / f'{ALGORITHM}_{setting}.pt'))
            for setting in ('easy', 'hard')}
for trained, tested, count in [('easy','easy',20), ('hard','hard',50), ('easy','hard',50)]:
    seed_everything(EVAL_SEED)
    result = evaluate(policies[trained], RandomPolicy(seed=7), tested,
                      n_episodes=count, seed=EVAL_SEED)
    result = {k: v.item() if isinstance(v, np.generic) else v for k, v in result.items()}
    manifest['results'][f'{trained}_to_{tested}/random'] = result
    write_json('results_A.json', manifest['results'])
    write_json('manifest.json', manifest)
    print(trained, 'to', tested, fmt(result), flush=True)
manifest['complete'] = True
write_json('manifest.json', manifest)
'''


def prepare(owner, algorithm='mappo'):
    reference = json.loads((ROOT / 'staff_reference.ipynb').read_text(encoding='utf-8'))
    code = [''.join(c['source']) for c in reference['cells'] if c['cell_type'] == 'code']
    imports = next(s for s in code if 'import torch' in s and 'DEVICE =' in s)
    interface = next(s for s in code if 'class RandomPolicy' in s)
    evaluation_source = next(s for s in code if 'def evaluate(' in s)
    demo = next(n for n in ast.parse(evaluation_source).body if isinstance(n, ast.For))
    evaluation = ''.join(evaluation_source.splitlines(keepends=True)[:demo.lineno-1])
    algorithms = (ROOT / 'algorithms.py').read_text(encoding='utf-8')
    config = COMMON_CONFIG | CONFIGS[algorithm]
    title = 'MAPPO' if algorithm == 'mappo' else 'MADDPG Discrete'
    hashes = (
        f'ALGORITHM = {algorithm!r}\n'
        f'CFG = {config!r}\n'
        f'SOURCE_HASH = {hashlib.sha256(algorithms.encode()).hexdigest()!r}\n'
        f'EVALUATION_HASH = {hashlib.sha256(evaluation.encode()).hexdigest()!r}\n'
    )
    cells = [
        cell(f'# {title} with action masking and combat rewards\n'
             'Single seed. 25 minutes each for Easy and Hard. All opponents are Random.\n'
             'The actor uses local observations, and the critic uses the global state during training.\n',
             'markdown'),
        cell(INSTALL), cell(imports), cell(interface), cell(evaluation),
        cell(algorithms), cell(hashes + RUN),
    ]
    for index, entry in enumerate(cells):
        entry['id'] = f'cell-{index}'
        if entry['cell_type'] == 'code':
            ast.parse(''.join(entry['source']))
    directory = ROOT / 'jobs' / f'{algorithm}_final' / 'combat-seed0'
    directory.mkdir(parents=True, exist_ok=True)
    notebook = dict(nbformat=4, nbformat_minor=5,
                    metadata=dict(kernelspec=dict(display_name='Python 3', name='python3', language='python')),
                    cells=cells)
    (directory / 'experiment.ipynb').write_text(json.dumps(notebook, ensure_ascii=False, indent=1),
                                               encoding='utf-8')
    slug = algorithm.replace('_', '-')
    metadata = dict(id=f'{owner}/bz-{slug}-combat-seed-0', title=f'BZ {title} combat seed 0',
                    code_file='experiment.ipynb', language='python', kernel_type='notebook',
                    is_private=True, enable_gpu=True, enable_internet=True,
                    dataset_sources=['kimanh2002/battle-zones'], model_sources=[],
                    kernel_sources=[], competition_sources=[])
    (directory / 'kernel-metadata.json').write_text(json.dumps(metadata, indent=2), encoding='utf-8')
    print(directory)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--owner', default='truonghoangeee')
    parser.add_argument('--algorithm', choices=CONFIGS, default='mappo')
    arguments = parser.parse_args()
    prepare(arguments.owner, arguments.algorithm)
