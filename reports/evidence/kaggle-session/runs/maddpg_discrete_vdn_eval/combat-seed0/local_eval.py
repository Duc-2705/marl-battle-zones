import json, random
import numpy as np
import torch
import battle_zones as bz
DEVICE = torch.device("cpu")
def seed_everything(seed):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)

class Policy:
    def act(self, obs: np.ndarray) -> np.ndarray:
        raise NotImplementedError

class RandomPolicy(Policy):
    def __init__(self, n_actions=bz.N_ACTIONS, seed=None):
        self.n, self.rng = n_actions, np.random.default_rng(seed)
    def act(self, obs):
        return self.rng.integers(0, self.n, size=len(obs))

class TorchPolicy(Policy):
    # wraps any module obs (N,13,13,7) -> logits (N,21)
    def __init__(self, module, device=DEVICE, deterministic=False):
        self.m, self.device, self.det = module.to(device).eval(), device, deterministic
    @torch.no_grad()
    def act(self, obs):
        if len(obs) == 0:
            return np.zeros(0, dtype=np.int64)
        logits = self.m(torch.as_tensor(obs, dtype=torch.float32, device=self.device))
        if isinstance(logits, (tuple, list)):
            logits = logits[0]
        a = logits.argmax(-1) if self.det else torch.distributions.Categorical(logits=logits).sample()
        return a.cpu().numpy()

def load_policy(path, **kw) -> TorchPolicy:
    return TorchPolicy(torch.jit.load(path, map_location=DEVICE), **kw)

def team_names(env, team):
    return [a for a in env.possible_agents if a.startswith(team)]

def stack_obs(obs_dict, names, live, shape=(13, 13, 7)):
    # dict -> (N, 13, 13, 7) array + alive mask over a fixed list of agent slots
    x = np.zeros((len(names),) + shape, dtype=np.float32)
    m = np.zeros(len(names), dtype=np.float32)
    for i, n in enumerate(names):
        if n in live:
            x[i] = obs_dict[n]; m[i] = 1.0
    return x, m
EVAL_SEED = 2026_12_16

def run_episode(env, red_policy, blue_policy, seed, record=False):
    obs, _ = env.reset(seed=seed)
    R, B = team_names(env, "red"), team_names(env, "blue")
    frames = [bz.render_state(env.state(), cell=6)] if record else None
    while env.agents:
        live = set(env.agents)
        xr, mr = stack_obs(obs, R, live); xb, mb = stack_obs(obs, B, live)
        ar, ab = red_policy.act(xr), blue_policy.act(xb)
        actions = {n: int(a) for n, a, m in zip(R, ar, mr) if m}
        actions.update({n: int(a) for n, a, m in zip(B, ab, mb) if m})
        obs, *_ = env.step(actions)
        if record:
            frames.append(bz.render_state(env.state(), cell=6))
    return env.get_stats(), frames

def evaluate(red_policy, blue_policy, setting, n_episodes=20, seed=EVAL_SEED, max_cycles=500):
    env = bz.parallel_env(setting, max_cycles=max_cycles)
    eps = [run_episode(env, red_policy, blue_policy, seed + k)[0] for k in range(n_episodes)]
    n_red, n_blue = eps[0]["n_red"], eps[0]["n_blue"]
    kills = sum(e["red_kills"] for e in eps); deaths = sum(e["red_deaths"] for e in eps)
    return dict(
        setting=setting, episodes=n_episodes,
        win=np.mean([e["winner"] == "red" for e in eps]),
        draw=np.mean([e["winner"] == "draw" for e in eps]),
        loss=np.mean([e["winner"] == "blue" for e in eps]),
        kill_pct=100 * kills / (n_blue * n_episodes),
        death_pct=100 * deaths / (n_red * n_episodes),
        kd_ratio=kills / max(1, deaths),
        mean_len=np.mean([e["frames"] for e in eps]),
    )

def fmt(r):
    return (f"[{r['setting']}] win {100*r['win']:5.1f}% | draw {100*r['draw']:5.1f}% | "
            f"loss {100*r['loss']:5.1f}% | kill {r['kill_pct']:5.1f}% | death {r['death_pct']:5.1f}% | "
            f"K/D {r['kd_ratio']:.2f} | len {r['mean_len']:.0f}")


TRAIN_KERNEL = 'truonghoangeee/bz-maddpg-discrete-combat-seed-0'
MODEL_HASHES = {'maddpg_discrete_easy.pt': 'e5c397cc439bae982ac35487aa646f371fe65c39d9b76f3a9fd3cf54f91a4107', 'vdn_h8_s_easy.pt': '6f1b4d3ceb7043ebebb9e0a66e30c9b7bc9bd0364e96197ea913238117196142', 'maddpg_discrete_hard.pt': 'f53f134366c9640e10912c075ea26df175b37a913872d08512f285db4f66fd5f', 'vdn_h8_s_hard.pt': 'fddb3e835f668d0e6c6c7afaf6038505e155164f50cc6a52d7ce6d61b097293e'}
import argparse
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
