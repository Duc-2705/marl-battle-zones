# %% [markdown]
# ### VDN training loop
#
# Online off-policy Q-learning with a replay buffer of timesteps (all 81 agent slots per
# step), a target network and epsilon-greedy exploration. Rewards are the kit's shaped
# rewards scaled by `reward_scale` (kills are worth 1.0 in Q units). Self-play opponents
# come from a pool of frozen snapshots.

# %%
VDN_CFG = dict(
    train_minutes=CFG["minutes_per_setting"],
    max_env_steps=int(os.environ.get("BZ_MAX_ENV_STEPS", 300_000)),
    lr=3e-4,
    eps_start=1.0, eps_end=0.05, eps_decay_frac=0.5,
    buffer_capacity=int(os.environ.get("BZ_BUFFER", 1500)),
    warmup_steps=int(os.environ.get("BZ_WARMUP", 1000)),
    update_every=4, batch_steps=8, target_sync=500,
    reward_scale=0.2,
    selfplay_prob=0.7,
    snapshot_every_steps=int(os.environ.get("BZ_SNAPSHOT_EVERY", 40_000)),
    snapshot_after_steps=int(os.environ.get("BZ_SNAPSHOT_AFTER", 60_000)), pool_size=4,
    log_every=5000,
)


def train_vdn(setting, cfg=VDN_CFG, seed=CFG["seed"], minutes=None, max_env_steps=None):
    seed_everything(seed)
    minutes = cfg["train_minutes"] if minutes is None else minutes
    max_env_steps = cfg["max_env_steps"] if max_env_steps is None else max_env_steps

    env = make_train_env(setting, seed)
    R, B = team_names(env, "red"), team_names(env, "blue")
    N = len(R)
    q, q_target = QNet().to(DEVICE), QNet().to(DEVICE)
    q_target.load_state_dict(q.state_dict()); q_target.eval()
    opt = torch.optim.Adam(q.parameters(), lr=cfg["lr"], eps=1e-5)
    rng = np.random.default_rng(seed)
    buf = ReplayBuffer(cfg["buffer_capacity"], N, CFG["obs_shape"])
    pool, opponent = [], RandomPolicy(seed=seed + 1)

    obs, _ = env.reset(seed=seed)
    live = set(env.agents)
    x, m = stack_obs(obs, R, live)
    ep_ret = np.zeros(N)
    episodes, history = [], []
    t_start, env_steps, grad_steps, last_log = time.time(), 0, 0, 0
    last_loss = float("nan")

    while env_steps < max_env_steps and (time.time() - t_start) < minutes * 60:
        frac = env_steps / max(1, max_env_steps)
        eps = cfg["eps_end"] + (cfg["eps_start"] - cfg["eps_end"]) * max(
            0.0, 1.0 - frac / cfg["eps_decay_frac"])

        with torch.no_grad():
            greedy = q(torch.as_tensor(x, device=DEVICE)).argmax(-1).cpu().numpy()
        a_np = np.where(rng.random(N) < eps, rng.integers(0, bz.N_ACTIONS, size=N), greedy)

        xb, mb = stack_obs(obs, B, live)
        ab = opponent.act(xb)
        actions = {n: int(u) for n, u, k in zip(R, a_np, m) if k}
        actions.update({n: int(u) for n, u, k in zip(B, ab, mb) if k})

        prev_x = x
        obs, rew, term, trunc, _ = env.step(actions)
        env_steps += 1

        r = shaped_rewards(rew, prev_x, obs, R, m, term) * cfg["reward_scale"]
        tr = [i for i, n in enumerate(R) if trunc.get(n, False) and not term.get(n, False)]
        if tr:  # bootstrap truncated agents in Q units
            x_tr = np.stack([obs[R[i]] for i in tr]).astype(np.float32)
            with torch.no_grad():
                qmax_tr = q_target(torch.as_tensor(x_tr, device=DEVICE)).max(-1).values
            r[tr] += CFG["gamma"] * qmax_tr.cpu().numpy()

        live2 = set(env.agents)
        x_next, m_next = stack_obs(obs, R, live2)
        d = np.array([float(term.get(n, False) or trunc.get(n, False)) for n in R], np.float32)
        buf.add(prev_x, a_np, r, x_next, d, m, m_next)
        ep_ret += r * m

        if not env.agents:
            st = env.get_stats(); st["return"] = float(ep_ret.mean()); episodes.append(st)
            ep_ret[:] = 0
            obs, _ = env.reset()
            opponent = choose_opponent(pool, rng, cfg["selfplay_prob"])
            live2 = set(env.agents)
            x_next, m_next = stack_obs(obs, R, live2)
        live, x, m = live2, x_next, m_next

        # ---- VDN update on a batch of timesteps ----
        if env_steps >= cfg["warmup_steps"] and env_steps % cfg["update_every"] == 0:
            o, a, rr, o2, dd, mm, mm2 = buf.sample(cfg["batch_steps"], rng)
            Bs = o.shape[0]
            q_all = q(o.reshape(Bs * N, *CFG["obs_shape"])).view(Bs, N, -1)
            q_a = q_all.gather(-1, a.unsqueeze(-1)).squeeze(-1)
            with torch.no_grad():
                q_next = q_target(o2.reshape(Bs * N, *CFG["obs_shape"])).view(Bs, N, -1).max(-1).values
                y = rr + CFG["gamma"] * (1.0 - dd) * q_next * mm2
            q_tot, y_tot = (q_a * mm).sum(1), (y * mm).sum(1)
            loss = F.smooth_l1_loss(q_tot, y_tot) / N
            opt.zero_grad(); loss.backward()
            nn.utils.clip_grad_norm_(q.parameters(), CFG["max_grad_norm"]); opt.step()
            grad_steps += 1
            if grad_steps % cfg["target_sync"] == 0:
                q_target.load_state_dict(q.state_dict())
            last_loss = float(loss)

        if env_steps >= cfg["snapshot_after_steps"] and env_steps % cfg["snapshot_every_steps"] == 0:
            pool.append(FrozenQ(q, seed=int(rng.integers(1 << 31))))
            if len(pool) > cfg["pool_size"]:
                pool.pop(0)

        if env_steps - last_log >= cfg["log_every"]:
            last_log = env_steps
            recent = episodes[-10:]
            hi = dict(env_steps=env_steps, minutes=(time.time() - t_start) / 60,
                      episodes=len(episodes),
                      win=np.mean([e["winner"] == "red" for e in recent]) if recent else np.nan,
                      kill_pct=np.mean([100 * e["red_kills"] / e["n_blue"] for e in recent]) if recent else np.nan,
                      death_pct=np.mean([100 * e["red_deaths"] / e["n_red"] for e in recent]) if recent else np.nan,
                      ret=np.mean([e["return"] for e in recent]) if recent else np.nan,
                      eps=eps, loss=last_loss, grad_steps=grad_steps)
            history.append(hi)
            print(f"[{setting}] steps {env_steps:7d} | {hi['minutes']:5.1f} min | eps {eps:.2f} | "
                  f"episodes {len(episodes):4d} | win {hi['win']:.2f} | kill {hi['kill_pct']:5.1f}% | "
                  f"death {hi['death_pct']:5.1f}% | loss {last_loss:7.3f} | "
                  f"{env_steps / (time.time() - t_start):.0f} steps/s")

    print(f"[{setting}] done: {env_steps} env steps | {grad_steps} updates | "
          f"{(time.time() - t_start)/60:.1f} min | {len(episodes)} episodes | pool {len(pool)}")
    return q, history, episodes, pool
