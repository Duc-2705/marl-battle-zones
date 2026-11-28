# %% [markdown]
# ## 6. MAPPO learning algorithm — student editable
#
# Centralised training / decentralised execution: the shared actor acts from local
# observations only; the critic is conditioned on the downsampled global state during
# training. Training opponents come from `make_opponent_sampler` (random, or 50 % staff
# base policy / 50 % random when `TRAIN_OPPONENT_MODE = 'mixed'`).

# %%
MAPPO_CFG = dict(
    max_cycles=MAX_CYCLES, rollout_len=128, gamma=.99, gae_lambda=.95,
    lr=3e-4, epochs=4, minibatch=2048, clip=.2,
    entropy_coef=.01, vf_coef=.5, max_grad_norm=.5,
    reward_args=dict(step_reward=0., dead_penalty=EXP["DEAD_PENALTY"], attack_penalty=-0.02),
    approach_coef=.05, print_every=10,
)


def train_one_setting(setting, seed, budget_seconds, cfg=MAPPO_CFG, init_model=None, init_base=None):
    seed_everything(seed)
    env = bz.parallel_env(setting, max_cycles=cfg['max_cycles'], seed=seed, **cfg['reward_args'])
    R, B = team_names(env, 'red'), team_names(env, 'blue')
    N, T = len(R), cfg['rollout_len']; assert N == 81
    model = MAPPO().to(DEVICE)
    if init_model is not None:
        model.load_state_dict(init_model.state_dict())
    elif init_base is not None and EXP.get("INIT_FROM_BASE"):
        stats = init_actor_from_base(model.actor, init_base)
        print(f"[{setting}] base-policy actor init: matched={stats[0]} "
              f"missing={len(stats[1])} unexpected={len(stats[2])}")
    optimizer = torch.optim.Adam(model.parameters(), lr=cfg['lr'], eps=1e-5)
    sampler = make_opponent_sampler(seed); opponent = sampler()

    obs, _ = env.reset(seed=seed)
    live = set(env.agents)
    x, m = stack_obs(obs, R, live)
    g = downsample_state(env.state())
    buf_o = torch.zeros((T, N, 13, 13, 7), device=DEVICE)
    buf_s = torch.zeros((T, 9, 9, 7), device=DEVICE)
    buf_a = torch.zeros((T, N), device=DEVICE, dtype=torch.long)
    buf_lp, buf_v, buf_r, buf_d, buf_m = (torch.zeros((T, N), device=DEVICE) for _ in range(5))

    history, episodes = [], []
    env_steps = iteration = 0
    ep_return = np.zeros(N, np.float32)
    start = time.monotonic(); deadline = start + budget_seconds

    while time.monotonic() + 2.0 < deadline:
        iteration += 1
        for t in range(T):
            xt = torch.as_tensor(x, dtype=torch.float32, device=DEVICE)
            gt = torch.as_tensor(g, dtype=torch.float32, device=DEVICE)
            with torch.no_grad():
                logits, values = model(xt, gt)
                dist = torch.distributions.Categorical(logits=logits)
                action = dist.sample()
                logp = dist.log_prob(action)
            buf_o[t] = xt; buf_s[t] = gt; buf_a[t] = action; buf_lp[t] = logp
            buf_v[t] = values; buf_m[t] = torch.as_tensor(m, device=DEVICE)

            xb, mb = stack_obs(obs, B, live)
            ab = opponent.act(xb)
            actions = {n: int(a) for n, a, on in zip(R, action.cpu().numpy(), m) if on}
            actions.update({n: int(a) for n, a, on in zip(B, ab, mb) if on})
            nxt, rewards, terms, truncs, _ = env.step(actions)
            env_steps += 1

            raw_r = np.array([rewards.get(n, 0.) for n in R], np.float32)
            ep_return += raw_r * m
            r = raw_r.copy()
            d = np.array([float(terms.get(n, False) or truncs.get(n, False)) for n in R], np.float32)
            if cfg['approach_coef']:
                phi = x[..., 3].sum((1, 2))
                phi_next = np.array([nxt[n][..., 3].sum() if n in nxt and not terms.get(n, False) else 0.
                                     for n in R], np.float32)
                r += cfg['approach_coef'] * (cfg['gamma'] * phi_next - phi)
            if EXP["HP_SHAPING"]:
                phi_hp = x[..., 2].sum((1, 2))
                phi_hp_next = np.array([nxt[n][..., 2].sum() if n in nxt and not terms.get(n, False) else 0.
                                        for n in R], np.float32)
                r += float(EXP["HP_SHAPING"]) * (cfg['gamma'] * phi_hp_next - phi_hp)
            if EXP["GREEN_SHAPING"]:
                phi_g = x[..., 6].sum((1, 2))
                phi_g_next = np.array([nxt[n][..., 6].sum() if n in nxt and not terms.get(n, False) else 0.
                                       for n in R], np.float32)
                r += float(EXP["GREEN_SHAPING"]) * (cfg['gamma'] * phi_g_next - phi_g)
            finished = not env.agents
            # Important: no GAE propagation across env.reset() within a rollout.
            if finished:
                d = np.maximum(d, m)
            buf_r[t] = torch.as_tensor(r * m, device=DEVICE)
            buf_d[t] = torch.as_tensor(d * m, device=DEVICE)
            if finished:
                st = env.get_stats(); st['return'] = float(ep_return.mean()); episodes.append(st)
                ep_return[:] = 0
                nxt, _ = env.reset(); opponent = sampler()
            obs = nxt; live = set(env.agents); x, m = stack_obs(obs, R, live)
            g = downsample_state(env.state())

        with torch.no_grad():
            next_v = model.critic(torch.as_tensor(x, device=DEVICE),
                                  torch.as_tensor(g, device=DEVICE)) * torch.as_tensor(m, device=DEVICE)
            adv = torch.zeros((T, N), device=DEVICE)
            gae = torch.zeros(N, device=DEVICE)
            for t in reversed(range(T)):
                follow = next_v if t == T - 1 else buf_v[t + 1]
                nonterminal = 1.0 - buf_d[t]
                delta = buf_r[t] + cfg['gamma'] * follow * nonterminal - buf_v[t]
                gae = (delta + cfg['gamma'] * cfg['gae_lambda'] * nonterminal * gae) * buf_m[t]
                adv[t] = gae
            targets = adv + buf_v

        valid = buf_m.flatten() > 0
        nvalid = int(valid.sum().item())
        if not nvalid:
            continue
        oall = buf_o.flatten(0, 1)[valid]
        sall = buf_s.repeat_interleave(N, dim=0)[valid]
        aall = buf_a.flatten()[valid]
        logpall = buf_lp.flatten()[valid]
        advantages = adv.flatten()[valid]
        targetall = targets.flatten()[valid]
        advantages = (advantages - advantages.mean()) / (advantages.std(unbiased=False) + 1e-8)

        model.train()
        for _ in range(cfg['epochs']):
            idxs = torch.randperm(nvalid, device=DEVICE)
            for j in range(0, nvalid, cfg['minibatch']):
                k = idxs[j:j + cfg['minibatch']]
                new_logits, new_values = model(oall[k], sall[k])
                distribution = torch.distributions.Categorical(logits=new_logits)
                ratio = (distribution.log_prob(aall[k]) - logpall[k]).exp()
                pgloss = -torch.minimum(ratio * advantages[k],
                                        ratio.clamp(1 - cfg['clip'], 1 + cfg['clip']) * advantages[k]).mean()
                vloss = F.mse_loss(new_values, targetall[k])
                entropy = distribution.entropy().mean()
                loss = pgloss + cfg['vf_coef'] * vloss - cfg['entropy_coef'] * entropy
                optimizer.zero_grad(); loss.backward()
                nn.utils.clip_grad_norm_(model.parameters(), cfg['max_grad_norm'])
                optimizer.step()

        recent = episodes[-10:]
        entry = dict(env_steps=env_steps, minutes=(time.monotonic() - start) / 60,
                     episodes=len(episodes), loss=float(loss.item()), actor_loss=float(pgloss.item()),
                     critic_loss=float(vloss.item()), entropy=float(entropy.item()),
                     win=float(np.mean([e['winner'] == 'red' for e in recent])) if recent else float('nan'),
                     death_pct=float(np.mean([100 * e['red_deaths'] / e['n_red'] for e in recent])) if recent else float('nan'))
        history.append(entry)
        if iteration % cfg['print_every'] == 0:
            print(f'[MAPPO {setting}] it={iteration} steps={env_steps} eps={len(episodes)} '
                  f'win10={entry["win"]:.2f} death10={entry["death_pct"]:.1f}% '
                  f'critic_loss={entry["critic_loss"]:.4f} ent={entry["entropy"]:.3f}')

    env.close()
    print('MAPPO', setting, 'elapsed', round(time.monotonic() - start, 1), 'sec / steps', env_steps)
    return model, history, episodes
