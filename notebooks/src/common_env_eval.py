# %% [markdown]
# ## 3. Environment helpers, policy interface and evaluation
#
# `evaluate()` is the official evaluation function of the starting kit and is **not**
# modified: fixed seeds, win/draw/loss with "more survivors wins", kill/death percentages.

# %%
def team_names(env, team):
    return [a for a in env.possible_agents if a.startswith(team)]


def stack_obs(obs_dict, names, live, shape=(13, 13, 7)):
    """dict -> (N, 13, 13, 7) array + alive mask over a fixed list of agent slots."""
    x = np.zeros((len(names),) + shape, dtype=np.float32)
    m = np.zeros(len(names), dtype=np.float32)
    for i, n in enumerate(names):
        if n in live:
            x[i] = obs_dict[n]; m[i] = 1.0
    return x, m


def make_train_env(setting, seed):
    """Training env with the shaping-friendly reward configuration."""
    return bz.parallel_env(setting, max_cycles=CFG["max_cycles"], seed=seed, **CFG["reward_args"])


def shaped_rewards(rew_dict, prev_obs, next_obs, names, alive, term):
    """Per-agent reward + potential-based shaping phi = #visible enemies (Ng et al. 1999)."""
    r = np.array([rew_dict.get(n, 0.0) for n in names], dtype=np.float32)
    if CFG["approach_coef"]:
        phi = prev_obs[..., 3].sum((1, 2))
        phi_next = np.array([
            next_obs[n][..., 3].sum() if (n in next_obs and not term.get(n, False)) else 0.0
            for n in names], dtype=np.float32)
        r = r + CFG["approach_coef"] * (CFG["gamma"] * phi_next - phi)
    return r * alive


class Policy:
    def act(self, obs: np.ndarray) -> np.ndarray:
        raise NotImplementedError


class RandomPolicy(Policy):
    def __init__(self, n_actions=bz.N_ACTIONS, seed=None):
        self.n, self.rng = n_actions, np.random.default_rng(seed)

    def act(self, obs):
        return self.rng.integers(0, self.n, size=len(obs))


class TorchPolicy(Policy):
    """Wraps any module obs (N,13,13,7) -> logits (N,21)."""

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


def export_actor(module, path):
    """Export obs (N,13,13,7) -> logits (N,21) as a TorchScript module."""
    m = copy.deepcopy(module).to("cpu").eval()
    with torch.no_grad():
        traced = torch.jit.trace(m, torch.zeros(1, 13, 13, 7))
    traced.save(path)
    return path


# %% [markdown]
# ### Official evaluation protocol (unchanged from the starting kit)

# %%
EVAL_SEED = CFG["eval_seed"]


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


def to_jsonable(x):
    if isinstance(x, dict):
        return {k: to_jsonable(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [to_jsonable(v) for v in x]
    if isinstance(x, (np.floating, float)):
        return float(x)
    if isinstance(x, (np.integer,)):
        return int(x)
    if isinstance(x, (np.bool_, bool)):
        return bool(x)
    return x
