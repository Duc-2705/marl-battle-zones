# %% [markdown]
# ### MAPPO training loop (centralised training, decentralised execution)
#
# One rollout = `rollout_len` environment steps for all 81 red agents. Rewards are the
# stock battle rewards with the kit's anti-suicide / anti-idling shaping, plus a
# potential-based term `c (gamma phi(o') - phi(o))` with `phi(o)` = number of visible
# enemies. The centralised critic is trained on the global state; the actor only ever sees
# local observations. Truncated episodes are bootstrapped with `V(s_T)`.

# %%
MAPPO_CFG = dict(
    train_minutes=CFG["minutes_per_setting"],
    rollout_len=128,
    lr=3e-4, epochs=4, minibatch=4096, clip=0.2,
    ent_coef=0.01, vf_coef=0.5,
    max_iters=int(os.environ.get("BZ_MAX_ITERS", 2000)),
    selfplay_prob=0.75,
    snapshot_every=int(os.environ.get("BZ_SNAPSHOT_EVERY", 25)),
    snapshot_after=int(os.environ.get("BZ_SNAPSHOT_AFTER", 10)), pool_size=5,
    log_every=10,
)


def train_mappo(setting, cfg=MAPPO_CFG, seed=CFG["seed"], minutes=None, max_iters=None):
    seed_everything(seed)
    minutes = cfg["train_minutes"] if minutes is None else minutes
    max_iters = cfg["max_iters"] if max_iters is None else max_iters
    T = cfg["rollout_len"]
    env = make_train_env(setting, seed)
    R, B = team_names(env, "red"), team_names(env, "blue")
    N = len(R)
    actor, critic = Actor().to(DEVICE), Critic().to(DEVICE)
    opt_a = torch.optim.Adam(actor.parameters(), lr=cfg["lr"], eps=1e-5)
    opt_c = torch.optim.Adam(critic.parameters(), lr=cfg["lr"], eps=1e-5)
    rng = np.random.default_rng(seed)
    pool, opponent = [], RandomPolicy(seed=seed + 1)

    b_obs = torch.zeros((T, N, *CFG["obs_shape"]), device=DEVICE)
    b_act = torch.zeros((T, N), dtype=torch.long, device=DEVICE)
    b_logp = torch.zeros((T, N), device=DEVICE)
    b_rew = torch.zeros((T, N), device=DEVICE)
    b_done = torch.zeros((T, N), device=DEVICE)
    b_mask = torch.zeros((T, N), device=DEVICE)
    b_state = torch.zeros((T, 45, 45, 7), device=DEVICE)
    b_state_next = torch.zeros((T, 45, 45, 7), device=DEVICE)

    obs, _ = env.reset(seed=seed)
    live = set(env.agents)
    x, m = stack_obs(obs, R, live)
    gstate = env.state()
    ep_ret = np.zeros(N)
    episodes, history = [], []
    t_start, it = time.time(), 0

    while it < max_iters and (time.time() - t_start) < minutes * 60:
        it += 1
        for t in range(T):
            xt = torch.as_tensor(x, device=DEVICE)
            mt = torch.as_tensor(m, device=DEVICE)
            with torch.no_grad():
                dist = torch.distributions.Categorical(logits=actor(xt))
                a = dist.sample()
            b_obs[t], b_act[t], b_logp[t], b_mask[t] = xt, a, dist.log_prob(a), mt
            b_state[t] = torch.as_tensor(gstate, device=DEVICE)

            xb, mb = stack_obs(obs, B, live)
            ab = opponent.act(xb)
            a_np = a.cpu().numpy()
            actions = {n: int(u) for n, u, k in zip(R, a_np, m) if k}
            actions.update({n: int(u) for n, u, k in zip(B, ab, mb) if k})

            prev_x = x
            obs, rew, term, trunc, _ = env.step(actions)
            gstate_next = env.state()
            b_state_next[t] = torch.as_tensor(gstate_next, device=DEVICE)

            r = shaped_rewards(rew, prev_x, obs, R, m, term)
            tr = [i for i, n in enumerate(R) if trunc.get(n, False) and not term.get(n, False)]
            if tr:  # bootstrap truncated agents with V(s_T)
                with torch.no_grad():
                    v_tr = critic(torch.as_tensor(gstate_next, device=DEVICE).unsqueeze(0)).item()
                r[tr] += CFG["gamma"] * v_tr
            d = np.array([float(term.get(n, False) or trunc.get(n, False)) for n in R], np.float32)
            b_rew[t] = torch.as_tensor(r, device=DEVICE)
            b_done[t] = torch.as_tensor(d * m, device=DEVICE)
            ep_ret += r * m

            if not env.agents:
                st = env.get_stats(); st["return"] = float(ep_ret.mean()); episodes.append(st)
                ep_ret[:] = 0
                obs, _ = env.reset()
                opponent = choose_opponent(pool, rng, cfg["selfplay_prob"])
                live = set(env.agents)
                x, m = stack_obs(obs, R, live)
                gstate = env.state()
            else:
                live = set(env.agents)
                x, m = stack_obs(obs, R, live)
                gstate = gstate_next

        # ---- per-agent GAE with the centralised value ----
        with torch.no_grad():
            v = critic(b_state)                       # (T,)
            v_last = critic(b_state_next[-1:])        # (1,)
        nv = torch.cat([v[1:], v_last], dim=0)
        adv = torch.zeros((T, N), device=DEVICE)
        last = torch.zeros(N, device=DEVICE)
        for t in reversed(range(T)):
            nonterm = 1.0 - b_done[t]
            delta = b_rew[t] + CFG["gamma"] * nv[t] * nonterm - v[t]
            last = (delta + CFG["gamma"] * CFG["gae_lambda"] * nonterm * last) * b_mask[t]
            adv[t] = last
        ret = adv + v.unsqueeze(-1)

        # ---- PPO actor update + centralised critic update ----
        valid = b_mask.flatten() > 0
        o = b_obs.flatten(0, 1)[valid]
        a = b_act.flatten()[valid]
        logp_old = b_logp.flatten()[valid]
        adv_f = adv.flatten()[valid]
        adv_f = (adv_f - adv_f.mean()) / (adv_f.std() + 1e-8)
        c_target = (ret * b_mask).sum(1) / b_mask.sum(1).clamp_min(1.0)
        n = int(valid.sum())

        for _ in range(cfg["epochs"]):
            perm = torch.randperm(n, device=DEVICE)
            for s0 in range(0, n, cfg["minibatch"]):
                idx = perm[s0:s0 + cfg["minibatch"]]
                dist = torch.distributions.Categorical(logits=actor(o[idx]))
                ratio = (dist.log_prob(a[idx]) - logp_old[idx]).exp()
                pg = -torch.min(ratio * adv_f[idx],
                                ratio.clamp(1 - cfg["clip"], 1 + cfg["clip"]) * adv_f[idx]).mean()
                ent = dist.entropy().mean()
                loss_a = pg - cfg["ent_coef"] * ent
                opt_a.zero_grad(); loss_a.backward()
                nn.utils.clip_grad_norm_(actor.parameters(), CFG["max_grad_norm"]); opt_a.step()

            perm = torch.randperm(T, device=DEVICE)
            for s0 in range(0, T, 256):
                idx = perm[s0:s0 + 256]
                loss_c = F.mse_loss(critic(b_state[idx]), c_target[idx])
                opt_c.zero_grad(); (cfg["vf_coef"] * loss_c).backward()
                nn.utils.clip_grad_norm_(critic.parameters(), CFG["max_grad_norm"]); opt_c.step()

        recent = episodes[-10:]
        history.append(dict(
            iter=it, minutes=(time.time() - t_start) / 60, env_steps=it * T, episodes=len(episodes),
            win=np.mean([e["winner"] == "red" for e in recent]) if recent else np.nan,
            kill_pct=np.mean([100 * e["red_kills"] / e["n_blue"] for e in recent]) if recent else np.nan,
            death_pct=np.mean([100 * e["red_deaths"] / e["n_red"] for e in recent]) if recent else np.nan,
            ret=np.mean([e["return"] for e in recent]) if recent else np.nan,
            entropy=float(ent.detach()), value_loss=float(loss_c.detach())))
        if it % cfg["log_every"] == 0:
            h = history[-1]
            print(f"[{setting}] it {it:4d} | {h['minutes']:5.1f} min | steps {it*T:7d} | "
                  f"eps {len(episodes):4d} | win {h['win']:.2f} | kill {h['kill_pct']:5.1f}% | "
                  f"death {h['death_pct']:5.1f}% | ent {h['entropy']:.2f} | pool {len(pool)}")

        if it >= cfg["snapshot_after"] and it % cfg["snapshot_every"] == 0:
            pool.append(FrozenActor(actor))
            if len(pool) > cfg["pool_size"]:
                pool.pop(0)

    print(f"[{setting}] done: {it} iters | {it*T} env steps | "
          f"{(time.time() - t_start)/60:.1f} min | {len(episodes)} episodes | pool {len(pool)}")
    return actor, critic, history, episodes, pool
