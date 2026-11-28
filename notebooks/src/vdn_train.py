# %% [markdown]
# ## 6. VDN learning algorithm — student editable
#
# Off-policy TD learning on a replay buffer of timesteps. The team reward is the mean
# shaped per-agent reward; `Q_tot` is the masked mean of the shared per-agent Q-values.
# Training opponents come from `make_opponent_sampler` (random, or 50 % staff base
# policy / 50 % random when `TRAIN_OPPONENT_MODE = 'mixed'`).

# %%
from collections import deque

VDN_CFG = dict(
    max_cycles=MAX_CYCLES, gamma=.99, lr=2e-4,
    batch_size=8, replay_size=512, warmup=64,
    train_every=4, target_every=150,
    epsilon_start=1.0, epsilon_end=0.05, epsilon_decay_steps=50000,
    max_grad_norm=10.0, print_every=1000,
    reward_args=dict(step_reward=0., dead_penalty=EXP["DEAD_PENALTY"], attack_penalty=-0.02),
    approach_coef=0.05,
)


def train_one_setting(setting, seed, budget_seconds, cfg=VDN_CFG, init_model=None, init_base=None):
    global train_seconds_used
    seed_everything(seed)
    env = bz.parallel_env(setting, max_cycles=cfg['max_cycles'], seed=seed, **cfg['reward_args'])
    R, B = team_names(env, 'red'), team_names(env, 'blue')
    N = len(R); assert N == 81
    online = AgentQ().to(DEVICE)
    if init_model is not None:
        online.load_state_dict(init_model.state_dict())
    elif init_base is not None and EXP.get("INIT_FROM_BASE"):
        stats = init_trunk_from_base(online, init_base)
        print(f"[{setting}] base-policy trunk init: matched={stats[0]} "
              f"missing={len(stats[1])} unexpected={len(stats[2])}")
    target = AgentQ().to(DEVICE); target.load_state_dict(online.state_dict()); target.eval()
    use_qmix = EXP.get("VALUE_ALGO") == "qmix"
    mixer = QMixMixer().to(DEVICE) if use_qmix else None
    target_mixer = QMixMixer().to(DEVICE) if use_qmix else None
    if use_qmix:
        target_mixer.load_state_dict(mixer.state_dict()); target_mixer.eval()
    params = list(online.parameters()) + (list(mixer.parameters()) if mixer is not None else [])
    optim = torch.optim.Adam(params, lr=cfg['lr'])
    buffer = deque(maxlen=cfg['replay_size'])
    sampler = make_opponent_sampler(seed)
    opponent = sampler()
    obs, _ = env.reset(seed=seed)
    live = set(env.agents)
    x, m = stack_obs(obs, R, live)
    s9 = downsample_state(env.state())
    history, episodes = [], []
    env_steps = updates = 0
    episode_return = np.zeros(N, np.float32)
    start = time.monotonic(); deadline = start + budget_seconds
    last_loss = float('nan')

    while time.monotonic() + 1.0 < deadline:
        eps = cfg['epsilon_end'] + (cfg['epsilon_start'] - cfg['epsilon_end']) * max(
            0., 1. - env_steps / cfg['epsilon_decay_steps'])
        with torch.no_grad():
            q = online(torch.as_tensor(x, dtype=torch.float32, device=DEVICE))
            greedy = q.argmax(dim=-1).cpu().numpy()
        rng_a = np.random.randint(bz.N_ACTIONS, size=N)
        act = np.where(np.random.random(N) < eps, rng_a, greedy).astype(np.int64)

        xb, mb = stack_obs(obs, B, live)
        ab = opponent.act(xb)
        actions = {n: int(a) for n, a, on in zip(R, act, m) if on}
        actions.update({n: int(a) for n, a, on in zip(B, ab, mb) if on})
        nxt, rewards, terms, truncs, _ = env.step(actions)
        env_steps += 1
        s9_next = downsample_state(env.state())

        raw_r = np.array([rewards.get(n, 0.) for n in R], np.float32)
        episode_return += raw_r * m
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
        xn, mn = stack_obs(nxt, R, set(env.agents))

        # Fixed-size agent slots; half-precision observations keep the replay buffer small.
        team_r = float((r * m).sum() / N)
        buffer.append((x.astype(np.float16), act.astype(np.uint8), m.astype(np.float32),
                       team_r, xn.astype(np.float16), mn.astype(np.float32), float(finished),
                       s9.astype(np.float16), s9_next.astype(np.float16)))

        if (env_steps % cfg['train_every'] == 0 and len(buffer) >= cfg['warmup']
                and time.monotonic() + 1.0 < deadline):
            batch = random.sample(buffer, min(cfg['batch_size'], len(buffer)))
            ob = torch.as_tensor(np.stack([z[0] for z in batch]), device=DEVICE, dtype=torch.float32)
            ac = torch.as_tensor(np.stack([z[1] for z in batch]), device=DEVICE, dtype=torch.long)
            mask = torch.as_tensor(np.stack([z[2] for z in batch]), device=DEVICE, dtype=torch.float32)
            reward = torch.as_tensor([z[3] for z in batch], device=DEVICE, dtype=torch.float32)
            no = torch.as_tensor(np.stack([z[4] for z in batch]), device=DEVICE, dtype=torch.float32)
            nextmask = torch.as_tensor(np.stack([z[5] for z in batch]), device=DEVICE, dtype=torch.float32)
            ends = torch.as_tensor([z[6] for z in batch], device=DEVICE, dtype=torch.float32)
            ss = torch.as_tensor(np.stack([z[7] for z in batch]), device=DEVICE, dtype=torch.float32)
            ss2 = torch.as_tensor(np.stack([z[8] for z in batch]), device=DEVICE, dtype=torch.float32)
            bsize = ob.shape[0]

            chosen = online(ob.reshape(-1, 13, 13, 7)).reshape(bsize, N, -1).gather(
                -1, ac.unsqueeze(-1)).squeeze(-1)
            q_total = mixer(chosen, ss, mask) if mixer is not None else vdn_mix(chosen, mask)
            with torch.no_grad():
                next_a = online(no.reshape(-1, 13, 13, 7)).reshape(bsize, N, -1).argmax(-1)
                tq = target(no.reshape(-1, 13, 13, 7)).reshape(bsize, N, -1).gather(
                    -1, next_a.unsqueeze(-1)).squeeze(-1)
                next_total = (target_mixer(tq, ss2, nextmask) if target_mixer is not None
                              else vdn_mix(tq, nextmask))
                td_target = reward + cfg['gamma'] * (1.0 - ends) * next_total
            loss = F.smooth_l1_loss(q_total, td_target)
            optim.zero_grad(); loss.backward()
            nn.utils.clip_grad_norm_(params, cfg['max_grad_norm'])
            optim.step(); updates += 1; last_loss = float(loss.item())
            if updates % cfg['target_every'] == 0:
                target.load_state_dict(online.state_dict())
                if target_mixer is not None:
                    target_mixer.load_state_dict(mixer.state_dict())

        if finished:
            stats = env.get_stats(); stats['return'] = float(episode_return.mean()); episodes.append(stats)
            episode_return[:] = 0
            nxt, _ = env.reset(); opponent = sampler()
        obs = nxt; live = set(env.agents); x, m = stack_obs(obs, R, live)
        s9 = downsample_state(env.state())

        if env_steps % cfg['print_every'] == 0:
            recent = episodes[-10:]
            h = dict(env_steps=env_steps, minutes=(time.monotonic() - start) / 60,
                     episodes=len(episodes), epsilon=eps, loss=last_loss, updates=updates,
                     win=float(np.mean([e['winner'] == 'red' for e in recent])) if recent else float('nan'),
                     death_pct=float(np.mean([100 * e['red_deaths'] / e['n_red'] for e in recent])) if recent else float('nan'))
            history.append(h)
            print(f'[VDN {setting}] steps={env_steps} eps={eps:.3f} updates={updates} '
                  f'win10={h["win"]:.2f} death10={h["death_pct"]:.1f}% loss={last_loss:.4f}')

    env.close()
    print('VDN', setting, 'elapsed', round(time.monotonic() - start, 1), 'sec / steps', env_steps)
    return online, history, episodes
