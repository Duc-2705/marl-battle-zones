"""Evaluate exported TorchScript policies (from a Kaggle run) on the official protocol.

Usage:
  python scripts/eval_policies.py --policy P.pt --setting hard --episodes 50 --both
"""
import argparse

import numpy as np
import torch

import battle_zones as bz

DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")
EVAL_SEED = 2026_12_16
N_ACTIONS = bz.N_ACTIONS


class RandomPolicy:
    def __init__(self, seed=7):
        self.rng = np.random.default_rng(seed)

    def act(self, obs):
        return self.rng.integers(0, N_ACTIONS, size=len(obs))


def team_names(env, team):
    return [a for a in env.possible_agents if a.startswith(team)]


def stack_obs(obs_dict, names, live):
    x = np.zeros((len(names), 13, 13, 7), np.float32)
    m = np.zeros(len(names), np.float32)
    for i, n in enumerate(names):
        if n in live:
            x[i] = obs_dict[n]
            m[i] = 1.0
    return x, m


class TorchPolicy:
    def __init__(self, path, deterministic):
        self.m = torch.jit.load(path, map_location=DEVICE).eval()
        self.det = deterministic

    @torch.no_grad()
    def act(self, obs):
        if len(obs) == 0:
            return np.zeros(0, np.int64)
        logits = self.m(torch.as_tensor(obs, dtype=torch.float32, device=DEVICE))
        if isinstance(logits, (tuple, list)):
            logits = logits[0]
        a = logits.argmax(-1) if self.det else torch.distributions.Categorical(logits=logits).sample()
        return a.cpu().numpy()


def run_episode(env, red_policy, blue_policy, seed):
    obs, _ = env.reset(seed=seed)
    R, B = team_names(env, "red"), team_names(env, "blue")
    while env.agents:
        live = set(env.agents)
        xr, mr = stack_obs(obs, R, live)
        xb, mb = stack_obs(obs, B, live)
        ar, ab = red_policy.act(xr), blue_policy.act(xb)
        actions = {n: int(a) for n, a, m in zip(R, ar, mr) if m}
        actions.update({n: int(a) for n, a, m in zip(B, ab, mb) if m})
        obs, *_ = env.step(actions)
    return env.get_stats()


def evaluate(red_policy, blue_policy, setting, n_episodes, seed=EVAL_SEED):
    env = bz.parallel_env(setting, max_cycles=500)
    eps = [run_episode(env, red_policy, blue_policy, seed + k) for k in range(n_episodes)]
    n_red, n_blue = eps[0]["n_red"], eps[0]["n_blue"]
    kills = sum(e["red_kills"] for e in eps)
    deaths = sum(e["red_deaths"] for e in eps)
    return dict(
        win=np.mean([e["winner"] == "red" for e in eps]),
        draw=np.mean([e["winner"] == "draw" for e in eps]),
        loss=np.mean([e["winner"] == "blue" for e in eps]),
        kill_pct=100 * kills / (n_blue * n_episodes),
        death_pct=100 * deaths / (n_red * n_episodes),
        kd=kills / max(1, deaths),
        mean_len=np.mean([e["frames"] for e in eps]),
    )


def fmt(r):
    return (f"win {100*r['win']:5.1f}% | draw {100*r['draw']:5.1f}% | loss {100*r['loss']:5.1f}% | "
            f"kill {r['kill_pct']:6.2f}% | death {r['death_pct']:6.2f}% | K/D {r['kd']:7.2f} | "
            f"len {r['mean_len']:.0f}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--policy", required=True)
    ap.add_argument("--setting", default="hard", choices=["easy", "hard"])
    ap.add_argument("--episodes", type=int, default=20)
    ap.add_argument("--seed", type=int, default=EVAL_SEED)
    ap.add_argument("--both", action="store_true", help="evaluate stochastic and deterministic")
    ap.add_argument("--vs", default=None, help="blue policy .pt (default: random)")
    ap.add_argument("--vs-det", action="store_true")
    args = ap.parse_args()

    if args.vs:
        blue = TorchPolicy(args.vs, deterministic=args.vs_det)
        blue_name = f"vs {args.vs.split('/')[-1]}"
    else:
        blue = RandomPolicy(seed=7)
        blue_name = "vs random"

    modes = [False, True] if args.both else [False]
    for det in modes:
        pol = TorchPolicy(args.policy, deterministic=det)
        r = evaluate(pol, blue, args.setting, args.episodes, seed=args.seed)
        print(f"det={det!s:5s} [{args.setting}] {args.policy.split('/')[-1]:18s} "
              f"{blue_name:24s} {fmt(r)}")
