"""Compare heuristic versions against fixed MAPPO checkpoints, swapping sides per seed."""
import argparse
import hashlib
import json
from pathlib import Path
import runpy

import numpy as np
import torch

import battle_zones as bz

SOURCE = Path(__file__).resolve().parents[1] / "notebooks" / "src" / "common_env_eval.py"
VERSIONS = {
    "v2": "TacticalHeuristicPolicy",
    "v3": "TacticalHeuristicV3Policy",
    "v4": "TacticalHeuristicV4Policy",
    "v5": "TacticalHeuristicV5Policy",
    "v6": "TacticalHeuristicV6Policy",
    "v7": "TacticalHeuristicV7Policy",
    "v8-advance": "TacticalHeuristicV8Policy",
    "v8-cover": "TacticalHeuristicV8Policy",
    "v9-recovery": "TacticalHeuristicV9Policy",
    "v10-opening": "TacticalHeuristicV10Policy",
    "ensemble-vote": "HeuristicEnsemblePolicy",
    "ensemble-context": "HeuristicEnsemblePolicy",
    "original": "TorchPolicy",
    "v5-recover": "TacticalHeuristicV5Policy",
    "v5-focus": "TacticalHeuristicV5Policy",
    "v5-both": "TacticalHeuristicV5Policy",
    "v5-cover": "TacticalHeuristicV5Policy",
    "v5-formation": "TacticalHeuristicV5Policy",
    "v5-safe": "TacticalHeuristicV5Policy",
    "v5-stand": "TacticalHeuristicV5Policy",
    "v5-withdraw": "TacticalHeuristicV5Policy",
    "v5-rest": "TacticalHeuristicV5Policy",
}
OPTIONS = {
    "ensemble-context": {"contextual": True},
    "v8-cover": {"cover_retreat": True},
    "v5-recover": {"heal_distance": 3},
    "v5-focus": {"coordinate_attacks": True},
    "v5-both": {"heal_distance": 3, "coordinate_attacks": True},
    "v5-cover": {"cover_retreat": True},
    "v5-formation": {"formation_advance": True},
    "v5-safe": {"cover_retreat": True, "formation_advance": True},
    "v5-stand": {"retreat_hp": .2},
    "v5-withdraw": {"retreat_hp": .55},
    "v5-rest": {"heal_hp": .9},
}


def file_hash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def summarize(matches):
    result = {
        "episodes": len(matches),
        "wins": sum(m["outcome"] == "win" for m in matches),
        "draws": sum(m["outcome"] == "draw" for m in matches),
        "losses": sum(m["outcome"] == "loss" for m in matches),
        "kill_pct": 100 * sum(m["kills"] for m in matches) / sum(m["opponents"] for m in matches),
        "death_pct": 100 * sum(m["deaths"] for m in matches) / sum(m["team_size"] for m in matches),
        "mean_steps": sum(m["steps"] for m in matches) / len(matches),
    }
    for step in matches[0].get("alive_at", {}):
        result[f"mean_alive_at_{step}"] = sum(m["alive_at"][step] for m in matches) / len(matches)
    return result


def evaluate(args):
    torch.set_num_threads(2)
    cells = runpy.run_path(str(SOURCE), init_globals={
        "np": np, "torch": torch, "bz": bz, "DEVICE": torch.device("cpu"),
    })
    weights = ({s: args.opponent for s in args.settings} if args.opponent else
               {s: args.mappo_dir / f"mappo_{s}.pt" for s in args.settings})
    seed_start = cells["EVAL_SEED"] if args.seed is None else args.seed
    options = {v: cells["HEURISTIC5_OPTIONS"] if v == "v5" else OPTIONS.get(v, {})
               for v in args.versions}
    needs_original = any(v == "original" or v.startswith("ensemble-") for v in args.versions)
    if needs_original and args.original_heuristic is None:
        raise ValueError("The selected versions require --original-heuristic.")
    report = {
        ("opponent_sha256" if args.opponent else "mappo_sha256"):
            {p.name: file_hash(p) for p in weights.values()},
        "heuristic_and_evaluation_source_sha256": file_hash(SOURCE),
        "runner_sha256": file_hash(Path(__file__)),
        "environment_sha256": file_hash(Path(bz.__file__).with_name("env.py")),
        "engine_source_sha1_prefix": bz.engine._source_hash(),
        "battle_zones_version": bz.__version__,
        "torch_version": str(torch.__version__),
        ("opponent_action_selection" if args.opponent else "mappo_action_selection"):
            ("argmax from exported logits" if args.opponent_greedy else "categorical from exported logits"),
        "seed_start": seed_start,
        "max_cycles": 500,
        "bot_options": options,
        "pair_counts": {s: getattr(args, f"{s}_pairs") for s in args.settings},
        "results": {},
        "complete": False,
    }
    if args.opening_metrics:
        report["alive_milestones"] = [25, 50]
    if needs_original:
        report["original_heuristic_sha256"] = file_hash(args.original_heuristic)
        report["original_heuristic_action_selection"] = "argmax from exported logits"
        original = cells["load_policy"](str(args.original_heuristic), deterministic=True)
    if any(v.startswith("ensemble-") for v in args.versions):
        report["ensemble_members"] = list(cells["HeuristicEnsemblePolicy"].member_names)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    if args.resume and args.output.exists():
        previous = json.loads(args.output.read_text(encoding="utf-8"))
        if any(previous.get(k) != value for k, value in report.items() if k not in ("results", "complete")):
            raise ValueError(f"Cannot resume {args.output}: run provenance differs")
        if previous["complete"]:
            print(f"Already complete: {args.output}", flush=True)
            return
        report["results"] = previous["results"]

    def save():
        temporary = args.output.with_suffix(".tmp")
        temporary.write_text(json.dumps(report, indent=2, allow_nan=False), encoding="utf-8")
        temporary.replace(args.output)

    for setting, pair_count in (("easy", args.easy_pairs), ("hard", args.hard_pairs)):
        if setting not in args.settings:
            continue
        opponent = cells["load_policy"](str(weights[setting]), deterministic=args.opponent_greedy)
        previous = report["results"].get(setting, {})
        matches = {version: previous.get(version, {}).get("matches", []) for version in args.versions}
        completed_pairs = len(next(iter(matches.values()))) // 2
        expected = [(seed, side) for seed in range(seed_start, seed_start + completed_pairs)
                    for side in ("red", "blue")]
        if completed_pairs > pair_count or any(
            [(m["seed"], m["heuristic_side"]) for m in games] != expected
            for games in matches.values()
        ):
            raise ValueError(f"Invalid saved seed pairs for {setting}")
        env = bz.parallel_env(setting, max_cycles=report["max_cycles"])
        try:
            for index in range(completed_pairs + 1, pair_count + 1):
                seed = seed_start + index - 1
                for version in matches:
                    cls = VERSIONS[version]
                    for side in ("red", "blue"):
                        torch.manual_seed(seed)
                        if version == "original":
                            bot = original
                        elif version.startswith("ensemble-"):
                            bot = cells[cls](original, seed=seed, **options[version])
                        else:
                            bot = cells[cls](seed=seed, **options[version])
                        red, blue = (bot, opponent) if side == "red" else (opponent, bot)
                        alive_at = {}

                        def observe_step(episode_env):
                            if episode_env.frames in report["alive_milestones"]:
                                alive = episode_env.alive_counts()
                                alive_at[str(episode_env.frames)] = alive[0 if side == "red" else 1]

                        observer = observe_step if args.opening_metrics else None
                        stats, _ = cells["run_episode"](env, red, blue, seed, on_step=observer)
                        other = "blue" if side == "red" else "red"
                        winner = stats["winner"]
                        outcome = "draw" if winner == "draw" else ("win" if winner == side else "loss")
                        match = {
                            "seed": seed, "heuristic_side": side, "outcome": outcome,
                            "kills": int(stats[f"{side}_kills"]), "deaths": int(stats[f"{side}_deaths"]),
                            "team_size": int(stats[f"n_{side}"]), "opponents": int(stats[f"n_{other}"]),
                            "steps": int(stats["frames"]),
                        }
                        if args.opening_metrics:
                            for step in report["alive_milestones"]:
                                alive_at.setdefault(str(step), match["team_size"] - match["deaths"])
                            match["alive_at"] = alive_at
                        matches[version].append(match)
                totals = {version: summarize(games) for version, games in matches.items()}
                report["results"][setting] = {
                    version: {"total": totals[version], "matches": games}
                    for version, games in matches.items()
                }
                save()
                if index == 1 or index % 5 == 0 or index == pair_count:
                    print(f"{setting} {index}/{pair_count} seeds", totals, flush=True)
        finally:
            env.close()
    report["complete"] = True
    save()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    model = parser.add_mutually_exclusive_group(required=True)
    model.add_argument("--mappo-dir", type=Path)
    model.add_argument("--opponent", type=Path, help="Use this TorchScript checkpoint for every setting.")
    parser.add_argument("--opponent-greedy", action="store_true")
    parser.add_argument("--opening-metrics", action="store_true")
    parser.add_argument("--original-heuristic", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--easy-pairs", type=int, default=10)
    parser.add_argument("--hard-pairs", type=int, default=25)
    parser.add_argument("--seed", type=int)
    parser.add_argument("--settings", nargs="+", choices=("easy", "hard"), default=("easy", "hard"))
    parser.add_argument("--versions", nargs="+", choices=VERSIONS, default=("v2", "v3"))
    parser.add_argument("--resume", action="store_true", help="Continue a partial run with matching hashes")
    args = parser.parse_args()
    if min(args.easy_pairs, args.hard_pairs) < 1:
        parser.error("both pair counts must be positive")
    evaluate(args)
