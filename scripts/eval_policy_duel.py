"""Evaluate an exported MAPPO policy against an exported greedy VDN policy."""
import argparse
from hashlib import sha256
import json
from pathlib import Path

import battle_zones as bz
import torch

from eval_policies import TorchPolicy, run_episode


def evaluate(mappo_path, vdn_path, seed_start, pairs):
    torch.set_num_threads(2)
    paths = {"mappo": mappo_path, "vdn": vdn_path}
    report = {
        "setting": "hard",
        "seed_start": seed_start,
        "seed_pairs": pairs,
        "max_cycles": 500,
        "checkpoints": {
            name: {"file": path.name, "sha256": sha256(path.read_bytes()).hexdigest()}
            for name, path in paths.items()
        },
        "action_selection": {"mappo": "categorical", "vdn": "argmax"},
        "environment_sha256": sha256(Path(bz.__file__).with_name("env.py").read_bytes()).hexdigest(),
        "battle_zones_version": bz.__version__,
        "torch_version": str(torch.__version__),
        "matches": [],
    }
    mappo = TorchPolicy(str(mappo_path), deterministic=False)
    vdn = TorchPolicy(str(vdn_path), deterministic=True)
    env = bz.parallel_env("hard", max_cycles=report["max_cycles"])
    try:
        for index in range(pairs):
            seed = seed_start + index
            for side, red, blue in (("red", mappo, vdn), ("blue", vdn, mappo)):
                torch.manual_seed(seed)
                stats = run_episode(env, red, blue, seed)
                other = "blue" if side == "red" else "red"
                winner = stats["winner"]
                report["matches"].append({
                    "seed": seed,
                    "mappo_side": side,
                    "winner": "draw" if winner == "draw" else "mappo" if winner == side else "vdn",
                    "mappo_kills": int(stats[f"{side}_kills"]),
                    "mappo_deaths": int(stats[f"{side}_deaths"]),
                    "mappo_start": int(stats[f"n_{side}"]),
                    "vdn_start": int(stats[f"n_{other}"]),
                    "steps": int(stats["frames"]),
                })
            if (index + 1) % 5 == 0 or index + 1 == pairs:
                print(f"Hard {index + 1}/{pairs} paired seeds", flush=True)
    finally:
        env.close()
    games = report["matches"]
    killed = sum(game["mappo_kills"] for game in games)
    lost = sum(game["mappo_deaths"] for game in games)
    report["summary"] = {
        "episodes": len(games),
        "mappo_wins": sum(game["winner"] == "mappo" for game in games),
        "vdn_wins": sum(game["winner"] == "vdn" for game in games),
        "draws": sum(game["winner"] == "draw" for game in games),
        "mappo_kill_pct": 100 * killed / sum(game["vdn_start"] for game in games),
        "mappo_death_pct": 100 * lost / sum(game["mappo_start"] for game in games),
        "mappo_kd": killed / lost if lost else None,
        "vdn_kd": lost / killed if killed else None,
        "mean_steps": sum(game["steps"] for game in games) / len(games),
    }
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mappo", type=Path, required=True)
    parser.add_argument("--vdn", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--seed", type=int, default=20262116)
    parser.add_argument("--pairs", type=int, default=25)
    args = parser.parse_args()
    if args.pairs < 1:
        parser.error("--pairs must be positive")
    result = evaluate(args.mappo, args.vdn, args.seed, args.pairs)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps(result["summary"]), flush=True)
