import argparse
import json
from pathlib import Path
import runpy

import battle_zones as bz
import numpy as np
import torch

SOURCE = Path("/repo/notebooks/src/common_env_eval.py")
torch.set_num_threads(1)
cells = runpy.run_path(str(SOURCE), init_globals={
    "np": np, "torch": torch, "bz": bz, "DEVICE": torch.device("cpu"),
})
Base = cells["TacticalHeuristicV5Policy"]
cases = {
    "easy": [(20261317, "red"), (20261318, "red"), (20261319, "red"),
             (20261320, "red"), (20261322, "red"), (20261316, "red"),
             (20261321, "red"), (20261319, "blue")],
    "hard": [(20261326, "red"), (20261319, "red"), (20261321, "red"),
             (20261326, "blue")],
}


class Candidate(Base):
    def __init__(self, mode, seed):
        super().__init__(seed, retreat_hp={"hold": 0., "retreat30": .3, "sweep-hold": 0.,
                                          "sweep-quarter": .25, "sweep-retreat30": .3}.get(mode, .2))
        self.mode = mode

    def act(self, obs):
        actions = super().act(obs)
        if (self.mode not in {"hunt", "hunt-up", "wander", "late-wander", "late-hunt",
                              "sweep", "sweep-distance", "rally"}
                and not self.mode.startswith("sweep-")) or not len(obs):
            return actions
        self.step = getattr(self, "step", 0) + 1
        if self.mode.startswith("late-") and self.step < 100:
            return actions
        visible = (obs[..., 3] > 0).any(axis=(1, 2))
        hurt_with_green = (obs[:, 6, 6, 2] <= self.heal_hp) & (obs[..., 6] > 0).any(axis=(1, 2))
        search = ~visible & ~hurt_with_green & (obs[:, 6, 6, 2] > 0)
        subset = obs[search]
        if not len(subset):
            return actions
        blocked = self._blocked_moves(subset)
        dx, dy = self.moves.T
        direction = (self.step // 18) % 2 * 2 - 1
        score = dx[None, :] + .15 * direction * dy[None, :]
        if self.mode.startswith("sweep") or self.mode == "rally":
            if self.step < 45:
                return actions
            horizontal = ((self.step - 45) // 24) % 2 * 2 - 1
            vertical = ((self.step - 45) // 48) % 2 * 2 - 1
            score = horizontal * dx[None, :] + .23 * vertical * dy[None, :]
            if self.mode in {"sweep-fast", "sweep-wide", "sweep-shift", "sweep-fan"}:
                after = self.step - 45
                interval = {"sweep-fast": 18, "sweep-wide": 32}.get(self.mode, 24)
                horizontal = (after // interval) % 2 * 2 - 1
                vertical = (after // (interval * 2)) % 2 * 2 - 1
                if self.mode == "sweep-shift":
                    vertical *= -1
                if self.mode == "sweep-fan":
                    offsets = (np.flatnonzero(search) % 3) - 1
                    score = horizontal * dx[None, :] + (.23 * vertical + .64 * offsets[:, None]) * dy
                else:
                    score = horizontal * dx[None, :] + .23 * vertical * dy[None, :]
            if self.mode == "sweep-late-spread" and self.step >= 250:
                offsets = (np.flatnonzero(search) % 3) - 1
                score = horizontal * dx[None, :] + (.23 * vertical + .8 * offsets[:, None]) * dy
            if self.mode == "sweep-late-long" and self.step >= 250:
                horizontal = ((self.step - 250) // 35) % 2 * 2 - 1
                score = horizontal * dx[None, :] + .48 * vertical * dy[None, :]
            if self.mode in {"sweep-box", "sweep-box-late", "sweep-box-early", "sweep-box-reverse",
                             "sweep-box-long", "sweep-patrol"}:
                start = {"sweep-box-late": 100, "sweep-box-early": 55}.get(self.mode, 75)
                if self.step >= start:
                    phase = ((self.step - start) // (32 if self.mode == "sweep-box-long" else 20)) % 4
                    along = (-dx, -dy, dx, dy)
                    if self.mode == "sweep-box-reverse":
                        along = (-dx, dy, dx, -dy)
                    score = along[phase][None, :] + .2 * along[(phase+1)%4][None, :]
                    if self.mode == "sweep-patrol":
                        offset = (np.flatnonzero(search) % 2)
                        score = np.where(offset[:, None], score, -score)
            if self.mode == "rally":
                eligible = obs[search, ..., 5] > 0
                distance = np.where(eligible, self.dy ** 2 + self.dx ** 2, np.inf).reshape(len(subset), -1)
                nearest = distance.argmin(axis=1)
                goal_x = (nearest % 13 - 6).astype(np.float32)
                goal_y = (nearest // 13 - 6).astype(np.float32)
                toward_goal = self._aim(goal_x, goal_y)
                score = np.where(np.isfinite(distance.min(axis=1))[:, None], toward_goal, score)
        if self.mode == "hunt-up":
            score = dx[None, :] - .6 * dy[None, :]
        if self.mode.endswith("wander"):
            score = score + self.rng.uniform(-.1, .1, (len(subset), len(dx)))
        score = np.where(blocked, -np.inf, score)
        actions[search] = np.where(np.isfinite(score).any(axis=1), score.argmax(axis=1), 6)
        return actions

    def _movement_scores(self, obs, blocked, aim, danger_move, enemy_distance_sq):
        retreat, advance = super()._movement_scores(obs, blocked, aim, danger_move, enemy_distance_sq)
        if self.mode in {"distance", "distance-danger", "distance-light", "distance-late", "sweep-distance"}:
            self.turn = getattr(self, "turn", 0) + 1
            if self.mode == "distance-late" and self.turn < 100:
                return retreat, advance
            progress = (2. * aim * np.hypot(*self.moves.T) - (self.moves ** 2).sum(axis=1))
            progress /= 2. * np.sqrt(enemy_distance_sq[:, None])
            penalty = {"distance-danger": .5, "distance-light": .05}.get(self.mode, .15)
            advance = np.where(blocked, -1e9, progress - penalty * danger_move)
        if self.mode in {"rush", "caution"}:
            penalty = {"rush": 0., "caution": .3}[self.mode]
            advance = np.where(blocked, -1e9, aim - penalty * danger_move)
        if self.mode in {"green", "redless", "move-random"}:
            green = obs[:, self.move_row, self.move_col, 6] > 0
            red = obs[:, self.move_row, self.move_col, 5] > 0
            if self.mode == "green":
                advance += .35 * green
            elif self.mode == "redless":
                advance -= .25 * red
            else:
                advance += self.rng.uniform(-.1, .1, advance.shape)
        return retreat, advance

    def _can_heal(self, hurt, green_visible, enemy_distance_sq):
        healing = super()._can_heal(hurt, green_visible, enemy_distance_sq)
        if self.mode == "sweep-late-heal" and getattr(self, "step", 0) >= 250:
            return hurt & green_visible & (enemy_distance_sq >= 9)
        return healing


def trace_step(env, side, history):
    original = env.step
    def step(actions):
        value = original(actions)
        if len(history) == 0:
            history.append({"step": 0})
        history[0]["step"] += 1
        tick = history[0]["step"]
        if tick % 25 == 0 or not env.agents:
            state = env.state(team=side)
            own, foe = (np.argwhere(state[..., ch] > 0) for ch in (1, 3))
            distances = ((own[:, None, :] - foe[None, :, :]) ** 2).sum(axis=-1)
            history.append(dict(step=tick, alive=len(own), enemies=len(foe),
                                own_hp=round(float(state[..., 2].sum()), 2),
                                foe_hp=round(float(state[..., 4].sum()), 2),
                                own_near=int((distances <= 36).any(axis=1).sum()),
                                nearest=float(np.sqrt(distances.min())) if distances.size else None))
        return value
    return step


def run(mode, cases_by_setting, output, trace):
    out = []
    for setting, games in cases_by_setting.items():
        model = cells["load_policy"](f"/mappo/mappo_{setting}.pt")
        env = bz.parallel_env(setting, max_cycles=500)
        original = env.step
        try:
            for seed, side in games:
                torch.manual_seed(seed)
                if mode in {"original", "original-sample"}:
                    bot = cells["load_policy"]("/original.pt",
                                               deterministic=mode == "original")
                else:
                    bot = Candidate(mode, seed)
                history = []
                if trace:
                    env.step = trace_step(env, side, history)
                red, blue = (bot, model) if side == "red" else (model, bot)
                stats, _ = cells["run_episode"](env, red, blue, seed)
                env.step = original
                record = dict(setting=setting, seed=seed, side=side, winner=stats["winner"],
                              margin=int(stats[side+"_kills"] - stats[side+"_deaths"]))
                if trace:
                    record["trajectory"] = history[1:]
                out.append(record)
                output.write_text(json.dumps(out, indent=2))
                print(mode, setting, seed, side, record["margin"], flush=True)
        finally:
            env.close()


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("mode")
    p.add_argument("--trace", action="store_true")
    p.add_argument("--setting", choices=("easy", "hard"))
    p.add_argument("--seed", type=int)
    p.add_argument("--pairs", type=int)
    p.add_argument("--output", type=Path, required=True)
    args = p.parse_args()
    selected = cases if args.setting is None else {args.setting: cases[args.setting]}
    if args.seed is not None:
        selected = {s: [(seed, side) for seed in range(args.seed, args.seed + args.pairs)
                        for side in ("red", "blue")] for s in selected}
    run(args.mode, selected, args.output, args.trace)
