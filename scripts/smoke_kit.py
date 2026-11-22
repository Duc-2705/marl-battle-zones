"""Smoke test for the Battle-Zones environment (run inside WSL)."""
import time

import numpy as np

import battle_zones as bz

print("battle_zones", bz.__version__)

# --- action mirroring must be an involution ---------------------------------
assert np.array_equal(bz.MIRROR_ACTION[bz.MIRROR_ACTION], np.arange(bz.N_ACTIONS))
print("MIRROR_ACTION ok")

# --- easy / hard layouts ----------------------------------------------------
for setting in ["easy", "hard"]:
    env = bz.parallel_env(setting, max_cycles=500)
    obs, _ = env.reset(seed=1)
    assert set(obs) == set(env.agents)
    assert obs["red_0"].shape == (13, 13, 7) and obs["red_0"].dtype == np.float32
    s = env.state()
    assert s.shape == (45, 45, 7)
    sb = env.state(team="blue")
    assert sb.shape == (45, 45, 7)
    # blue-centric state is the mirrored red-centric one with channels swapped
    assert np.allclose(sb[:, ::-1, [0, 3, 4, 1, 2, 5, 6]], s)
    print(f"{setting:5s} zones: red={int(s[..., 5].sum()):4d} green={int(s[..., 6].sum()):4d}")

# --- rollout speed and stats ------------------------------------------------
env = bz.parallel_env("hard", max_cycles=500)
obs, _ = env.reset(seed=0)
t0, steps = time.time(), 0
while env.agents and steps < 100:
    actions = {a: env.action_space(a).sample() for a in env.agents}
    obs, rew, term, trunc, info = env.step(actions)
    steps += 1
rate = steps / (time.time() - t0)
print(f"random rollout: {steps} steps in {1/rate:.3f}s -> {rate:.0f} steps/s")
print(env.get_stats())

# --- full random episode ----------------------------------------------------
env = bz.parallel_env("easy", max_cycles=500)
env.reset(seed=1)
while env.agents:
    env.step({a: env.action_space(a).sample() for a in env.agents})
st = env.get_stats()
assert st["frames"] <= 500 and st["winner"] in ("red", "blue", "draw")
print("episode ok:", st)

# --- rendering / gif --------------------------------------------------------
env = bz.parallel_env("hard", max_cycles=500)
env.reset(seed=0)
frames = [bz.render_state(env.state(), cell=6)]
for _ in range(4):
    env.step({a: env.action_space(a).sample() for a in env.agents})
    frames.append(bz.render_state(env.state(), cell=6))
path = bz.save_gif(frames, "/tmp/smoke.gif", fps=5)
print("gif ok:", path)
print("SMOKE TEST PASSED")
