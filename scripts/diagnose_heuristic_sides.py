"""Probe mirror symmetry, simultaneous moves, and early Hard v3–MAPPO decisions."""
import argparse
import json
from pathlib import Path
import runpy

import numpy as np
import torch

import battle_zones as bz

SOURCE = Path(__file__).resolve().parents[1] / "notebooks" / "src" / "common_env_eval.py"


def mirror_probe(cells, seed):
    env = bz.parallel_env("hard", max_cycles=2)
    try:
        obs, _ = env.reset(seed=seed)
        red, blue = (cells["team_names"](env, side) for side in ("red", "blue"))
        initial_equal = all(np.array_equal(obs[r], obs[b]) for r, b in zip(red, blue))
        positions = [env.env.get_pos(handle) for handle in env.handles]
        red_slot = int(np.argmax(positions[0][:, 0]))
        red_pos = positions[0][red_slot].copy()
        blue_slot = next(i for i, (x, y) in enumerate(positions[1])
                         if x == env.map_size - 1 - red_pos[0] and y == red_pos[1])
        actions = dict.fromkeys(env.agents, 6)
        actions[red[red_slot]] = actions[blue[blue_slot]] = 8
        fronts = []
        for _ in range(2):
            env.step(actions)
            fronts.append([env.env.get_pos(h)[idx].tolist()
                           for h, idx in zip(env.handles, (red_slot, blue_slot))])
        return dict(initial_observations_equal=initial_equal, front_positions_after_moves=fronts)
    finally:
        env.close()


class TrackV3:
    def __init__(self, policy):
        self.policy = policy
        self.in_range = self.flee = self.passed_finish = 0

    def act(self, obs):
        moves = self.policy.act(obs)
        present = obs[:, self.policy.atk_row, self.policy.atk_col, 3] > 0
        hp = obs[:, self.policy.atk_row, self.policy.atk_col, 4]
        live = obs[:, 6, 6, 2] > 0
        adjacent = present.any(1) & live
        flee = adjacent & (moves < 13)
        self.in_range += int(adjacent.sum())
        self.flee += int(flee.sum())
        self.passed_finish += int((flee & (present & (hp <= .200001)).any(1)).sum())
        return moves


def diagnose(path, seeds):
    torch.set_num_threads(2)
    cells = runpy.run_path(str(SOURCE), init_globals={
        "np": np, "torch": torch, "bz": bz, "DEVICE": torch.device("cpu"),
    })
    start = cells["EVAL_SEED"]
    mirror = mirror_probe(cells, start)
    mappo = cells["load_policy"](str(path))
    games = []
    env = bz.parallel_env("hard", max_cycles=120)
    try:
        for seed in range(start, start + seeds):
            for side in ("red", "blue"):
                torch.manual_seed(seed)
                bot = TrackV3(cells["TacticalHeuristicV3Policy"](seed=seed))
                red, blue = (bot, mappo) if side == "red" else (mappo, bot)
                stats, _ = cells["run_episode"](env, red, blue, seed)
                games.append(dict(seed=seed, side=side, in_range=bot.in_range, flee=bot.flee,
                                  passed_finish=bot.passed_finish, kills=int(stats[f"{side}_kills"]),
                                  deaths=int(stats[f"{side}_deaths"])))
    finally:
        env.close()
    keys = ("in_range", "flee", "passed_finish", "kills", "deaths")
    totals = {side: {k: sum(r[k] for r in games if r["side"] == side) for k in keys}
              for side in ("red", "blue")}
    return dict(mirror=mirror, max_cycles=120, games=games, totals=totals)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mappo-hard", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--seeds", type=int, default=8)
    args = parser.parse_args()
    results = diagnose(args.mappo_hard, args.seeds)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(results["mirror"], results["totals"], flush=True)
