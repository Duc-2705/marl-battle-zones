# %% [markdown]
# ## 6. Value-based / MADDPG learning algorithm (VDN / QMIX / QPLEX / QTRAN / MADDPG) — student editable
#
# Off-policy TD learning on a replay buffer of timesteps. The team reward is the mean
# shaped per-agent reward; `Q_tot` is the masked mean of the shared per-agent Q-values.
# `VALUE_ALGO='maddpg'` switches to discrete-action actor-critic: the shared `AgentQ`
# is the deterministic actor and `JointActionCritic` scores `(global state, joint-action
# histogram)`, trained with a Polyak-averaged target actor/critic.
# `make_opponent_sampler` draws one opponent per episode. The default schedule
# mixes Random with the team's heuristic v13.

# %%
from collections import deque

VDN_CFG = dict(
    max_cycles=MAX_CYCLES, gamma=.99, lr=float(EXP.get("VDN_LR", 2e-4)),
    batch_size=int(EXP.get("VDN_BATCH", 8)), replay_size=int(EXP.get("VDN_REPLAY", 512)),
    warmup=int(EXP.get("VDN_WARMUP", 64)),
    train_every=int(EXP.get("VDN_TRAIN_EVERY", 4)), target_every=150,
    epsilon_start=1.0, epsilon_end=float(EXP.get("EPS_END", 0.05)),
    epsilon_decay_steps=int(EXP.get("EPS_DECAY_STEPS", 50000)),
    max_grad_norm=10.0, print_every=1000,
    # Discrete-action MADDPG (VALUE_ALGO='maddpg'): actor lr = VDN_LR above; the
    # critic and Polyak constants are fixed here so no new EXP keys are needed.
    maddpg=dict(critic_lr=3e-4, tau=0.005, entropy_coef=0.01, actor_loss_scale=1.0),
    reward_args=dict(step_reward=EXP.get("STEP_REWARD", 0.0), dead_penalty=EXP["DEAD_PENALTY"],
                     attack_penalty=EXP.get("ATTACK_PENALTY", -0.02),
                     attack_opponent_reward=float(EXP.get("ATK_REWARD", 0.2))),
    approach_coef=EXP.get("APPROACH_COEF", 0.05),
)


def polyak_update(target, source, tau):
    """Soft-update ``target`` towards ``source``: target = (1-tau)*target + tau*source."""
    with torch.no_grad():
        for tp, sp in zip(target.parameters(), source.parameters()):
            tp.mul_(1.0 - tau).add_(sp, alpha=tau)
        for tb, sb in zip(target.buffers(), source.buffers()):
            tb.copy_(sb)


def train_one_setting(setting, seed, budget_seconds, cfg=VDN_CFG, init_model=None, init_base=None):
    global train_seconds_used
    if float(EXP.get("BASE_MIX_PROB", 0.0) or 0.0) > 0:
        raise ValueError("baseline opponent is evaluation-only (BASE_MIX_PROB must be 0)")
    if EXP.get("INIT_FROM_BASE"):
        raise ValueError("baseline initialisation is evaluation-only")
    if float(EXP.get("BASE_KL_COEF", 0.0) or 0.0) > 0:
        raise ValueError("baseline KL regularisation is evaluation-only")
    seed_everything(seed)
    env = bz.parallel_env(setting, max_cycles=cfg['max_cycles'], seed=seed, **cfg['reward_args'])
    R, B = team_names(env, 'red'), team_names(env, 'blue')
    N = len(R); assert N == 81
    use_aux = float(EXP.get("AUX_LOSS_WEIGHT", 0.0) or 0.0) > 0
    if EXP.get("FEATURE_Q"):
        QCLS = FeatureQ
    elif EXP.get("DUELING_Q"):
        QCLS = DuelingAgentQ
    elif use_aux:
        QCLS = AgentQAux
    else:
        QCLS = AgentQ
    online = QCLS().to(DEVICE)
    if init_model is not None:
        online.load_state_dict(init_model.state_dict())
    elif init_base is not None and EXP.get("INIT_FROM_BASE"):
        stats = init_trunk_from_base(online, init_base)
        print(f"[{setting}] base-policy trunk init: matched={stats[0]} "
              f"missing={len(stats[1])} unexpected={len(stats[2])}")
    target = QCLS().to(DEVICE); target.load_state_dict(online.state_dict()); target.eval()
    value_algo = EXP.get("VALUE_ALGO", "vdn")
    use_maddpg = value_algo == "maddpg"
    use_mixer = value_algo in ("qmix", "qplex", "qtran")
    mixer_cls = (QPlexMixer if value_algo == "qplex"
                 else QTRANMixer if value_algo == "qtran" else QMixMixer)
    mixer = mixer_cls().to(DEVICE) if use_mixer else None
    target_mixer = mixer_cls().to(DEVICE) if use_mixer else None
    if use_mixer:
        target_mixer.load_state_dict(mixer.state_dict()); target_mixer.eval()
    critic = target_critic = critic_optim = None
    if use_maddpg:
        # `online` is the shared deterministic actor (the existing AgentQ); the
        # centralised critic sees the downsampled global state + joint-action histogram.
        critic = JointActionCritic().to(DEVICE)
        target_critic = JointActionCritic().to(DEVICE)
        target_critic.load_state_dict(critic.state_dict()); target_critic.eval()
        critic_optim = torch.optim.Adam(critic.parameters(), lr=cfg['maddpg']['critic_lr'])
    params = list(online.parameters()) + (list(mixer.parameters()) if mixer is not None else [])
    optim = torch.optim.Adam(params, lr=cfg['lr'])
    buffer = deque(maxlen=cfg['replay_size'])
    geo_imit = float(EXP.get("GEO_IMIT_WEIGHT", 0.0) or 0.0)
    geo_rank = float(EXP.get("GEO_RANK_WEIGHT", 0.0) or 0.0)
    use_geo = bool(geo_imit or geo_rank)
    engagement = deque(maxlen=2000) if EXP.get("ENGAGEMENT_REPLAY") else None
    recent_steps = deque(maxlen=4)
    nstep = max(1, int(EXP.get("NSTEP", 1) or 1))
    pending = deque()
    sampler = make_opponent_sampler(seed, budget_seconds)
    opponent = sampler()
    obs, _ = env.reset(seed=seed)
    live = set(env.agents)
    x, m = stack_obs(obs, R, live)
    s9 = downsample_state(env.state())
    history, episodes = [], []
    env_steps = updates = 0
    episode_return = np.zeros(N, np.float32)
    start = time.monotonic(); deadline = start + budget_seconds
    next_snapshot = start + max(0.1, float(EXP.get("SELFPLAY_START", 2))) * 60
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
        for _key, _kind in (("ENEMY_HP_SHAPING", "enemy_hp"),
                            ("ADV_SHAPING", "adv"),
                            ("FOCUS_SHAPING", "focus")):
            _coef = float(EXP.get(_key, 0.0) or 0.0)
            if _coef:
                _phi = shaping_phi_batch(x, _kind)
                _phi_next = np.array([
                    shaping_phi_one(nxt[n], _kind)
                    if n in nxt and not terms.get(n, False) else 0.0
                    for n in R], np.float32)
                r += _coef * (cfg['gamma'] * _phi_next - _phi)
        finished = not env.agents
        xn, mn = stack_obs(nxt, R, set(env.agents))

        # Fixed-size agent slots; half-precision observations keep the replay buffer small.
        team_r = float((r * m).sum() / N) * float(EXP.get("REWARD_SCALE", 1.0))
        if EXP.get("SURVIVOR_TRADE_WEIGHT") or EXP.get("OUTCOME_BONUS") or EXP.get("HP_SWING_WEIGHT"):
            prev_red, prev_blue = float(m.sum()), float(mb.sum())
            xbn, mbn = stack_obs(nxt, B, set(env.agents))
            next_red, next_blue = float(mn.sum()), float(mbn.sum())
            trade = (prev_blue - next_blue) / N - (prev_red - next_red) / N
            outcome = (1.0 if next_red > next_blue else -1.0 if next_red < next_blue else 0.0)
            team_r += (float(EXP.get("SURVIVOR_TRADE_WEIGHT", 0.0) or 0.0) * trade
                       + float(EXP.get("OUTCOME_BONUS", 0.0) or 0.0) * outcome * float(finished))
            _hpw = float(EXP.get("HP_SWING_WEIGHT", 0.0) or 0.0)
            if _hpw:
                phi = float(x[..., 2].sum()) - float(xb[..., 2].sum())
                phi_next = float(xn[..., 2].sum()) - float(xbn[..., 2].sum())
                team_r += _hpw * (cfg['gamma'] * phi_next - phi) / N
        transition = (x.astype(np.float16), act.astype(np.uint8), m.astype(np.float32),
                      team_r, xn.astype(np.float16), mn.astype(np.float32), float(finished),
                      s9.astype(np.float16), s9_next.astype(np.float16),
                      (r * m).astype(np.float32))
        if nstep > 1:
            # n-step returns: merge the last `nstep` transitions before storing.
            pending.append(transition)
            if len(pending) >= nstep:
                first, last = pending[0], pending[-1]
                total = sum((cfg['gamma'] ** i) * pending[i][3] for i in range(nstep))
                merged = (first[0], first[1], first[2], float(total),
                          last[4], last[5], last[6], first[7], last[8], first[9])
                buffer.append(merged)
                if engagement is not None:
                    recent_steps.append(merged)
                    if float(first[2].sum() - last[5].sum()) > 0:
                        engagement.extend(recent_steps)
                pending.popleft()
            if finished:
                while pending:
                    first, last = pending[0], pending[-1]
                    total = sum((cfg['gamma'] ** i) * pending[i][3] for i in range(len(pending)))
                    merged = (first[0], first[1], first[2], float(total),
                              last[4], last[5], 1.0, first[7], last[8], first[9])
                    buffer.append(merged)
                    if engagement is not None:
                        recent_steps.append(merged)
                    pending.popleft()
        else:
            buffer.append(transition)
            if engagement is not None:
                recent_steps.append(transition)
                if float(m.sum() - mn.sum()) > 0:
                    engagement.extend(recent_steps)

        if (env_steps % cfg['train_every'] == 0 and len(buffer) >= cfg['warmup']
                and time.monotonic() + 1.0 < deadline):
            batch = random.sample(buffer, min(cfg['batch_size'], len(buffer)))
            if engagement and len(engagement) >= 2 and random.random() < 0.5:
                n_extra = min(2, len(engagement), len(batch))
                batch = batch[:-n_extra] + random.sample(engagement, n_extra)
            ob = torch.as_tensor(np.stack([z[0] for z in batch]), device=DEVICE, dtype=torch.float32)
            ac = torch.as_tensor(np.stack([z[1] for z in batch]), device=DEVICE, dtype=torch.long)
            mask = torch.as_tensor(np.stack([z[2] for z in batch]), device=DEVICE, dtype=torch.float32)
            reward = torch.as_tensor([z[3] for z in batch], device=DEVICE, dtype=torch.float32)
            no = torch.as_tensor(np.stack([z[4] for z in batch]), device=DEVICE, dtype=torch.float32)
            nextmask = torch.as_tensor(np.stack([z[5] for z in batch]), device=DEVICE, dtype=torch.float32)
            ends = torch.as_tensor([z[6] for z in batch], device=DEVICE, dtype=torch.float32)
            ss = torch.as_tensor(np.stack([z[7] for z in batch]), device=DEVICE, dtype=torch.float32)
            ss2 = torch.as_tensor(np.stack([z[8] for z in batch]), device=DEVICE, dtype=torch.float32)
            rind = torch.as_tensor(np.stack([z[9] for z in batch]), device=DEVICE, dtype=torch.float32)
            bsize = ob.shape[0]
            _lr_end = float(EXP.get("LR_END", 0.0) or 0.0)
            if _lr_end > 0:
                _prog = min(1.0, max(0.0, (time.monotonic() - start) / max(1.0, budget_seconds)))
                _lr = _lr_end + (cfg['lr'] - _lr_end) * (1.0 - _prog)
                for _g in optim.param_groups:
                    _g['lr'] = _lr
                if critic_optim is not None:
                    for _g in critic_optim.param_groups:
                        _g['lr'] = _lr

            if use_maddpg:
                mc = cfg['maddpg']
                ob_flat = ob.reshape(-1, 13, 13, 7)
                no_flat = no.reshape(-1, 13, 13, 7)
                # --- Critic: y = team_r + gamma * (1 - done) * Q'_target(s', a')
                # a' is the target actor's argmax one-hot histogram (detached).
                with torch.no_grad():
                    next_a = target(no_flat).reshape(bsize, N, -1).argmax(dim=-1)
                    next_hist = action_histogram(next_a, nextmask)
                    next_q = target_critic(ss2, next_hist)
                    y = reward + cfg['gamma'] * (1.0 - ends) * next_q
                cur_hist = action_histogram(ac, mask)
                critic_loss = F.mse_loss(critic(ss, cur_hist), y)
                critic_optim.zero_grad(); critic_loss.backward()
                nn.utils.clip_grad_norm_(critic.parameters(), cfg['max_grad_norm'])
                critic_optim.step()
                # --- Actor: maximise Q(s, soft histogram) + entropy bonus.
                # The soft histogram uses softmax(actor(o)) over alive agents only,
                # normalised by 81 to match the critic's training histogram scale.
                logits_all = online(ob_flat).reshape(bsize, N, -1)
                probs = torch.softmax(logits_all, dim=-1)
                soft_hist = (probs * mask.unsqueeze(-1)).sum(dim=1) / 81.0
                entropy = -(probs * probs.clamp_min(1e-8).log()).sum(dim=-1)
                entropy = (entropy * mask).sum(dim=-1) / mask.sum(dim=-1).clamp_min(1.0)
                critic.requires_grad_(False)
                actor_loss = -(critic(ss, soft_hist).mean()
                               + mc['entropy_coef'] * entropy.mean())
                actor_loss = actor_loss * mc['actor_loss_scale']
                if use_geo:
                    w_i = geo_guidance_weight(geo_imit, start, budget_seconds, float(EXP.get("GEO_IMIT_MIN", 0.0) or 0.0))
                    w_r = geo_rank_weight_tensor(geo_rank, start, budget_seconds, ob)
                    if w_i or w_r:
                        sc, lg = geo_teacher_actions(ob.reshape(-1, 13, 13, 7))
                        actor_loss = actor_loss + geo_aux_losses(logits_all, sc, lg, mask, w_i, w_r)
                optim.zero_grad(); actor_loss.backward()
                nn.utils.clip_grad_norm_(online.parameters(), cfg['max_grad_norm'])
                optim.step()
                critic.requires_grad_(True)
                updates += 1; last_loss = float(critic_loss.item())
                # Polyak-average BOTH targets every update (tau=0.005).  The effective
                # horizon 1/tau = 200 updates is close to the 150-update hard-copy
                # cadence used by the value-based variants, while keeping the target
                # actor/critic smooth for the actor-critic updates.
                polyak_update(target, online, mc['tau'])
                polyak_update(target_critic, critic, mc['tau'])
            else:
                q_all = online(ob.reshape(-1, 13, 13, 7)).reshape(bsize, N, -1)
                q_taken = q_all.gather(-1, ac.unsqueeze(-1)).squeeze(-1)
                v_tot = (q_all.max(dim=-1).values * mask).sum(dim=-1) / N
                if value_algo == "qplex":
                    q_total = mixer(q_all, ac, ss, mask)
                elif value_algo == "qtran":
                    q_total = vdn_mix(q_taken, mask)
                    q_hat = mixer(q_taken, ss, mask) + v_tot
                else:
                    q_total = mixer(q_taken, ss, mask) if mixer is not None else vdn_mix(q_taken, mask)
                with torch.no_grad():
                    no_flat = no.reshape(-1, 13, 13, 7)
                    tq_all = target(no_flat).reshape(bsize, N, -1)
                    if EXP.get("DOUBLE_Q"):
                        next_a = online(no_flat).reshape(bsize, N, -1).argmax(-1)
                    else:
                        next_a = tq_all.argmax(-1)
                    if value_algo == "qplex":
                        next_total = target_mixer(tq_all, next_a, ss2, nextmask)
                    elif value_algo == "qtran":
                        tq = tq_all.gather(-1, next_a.unsqueeze(-1)).squeeze(-1)
                        next_total = vdn_mix(tq, nextmask)
                    else:
                        tq = tq_all.gather(-1, next_a.unsqueeze(-1)).squeeze(-1)
                        next_total = (target_mixer(tq, ss2, nextmask) if target_mixer is not None
                                      else vdn_mix(tq, nextmask))
                    td_target = reward + cfg['gamma'] * (1.0 - ends) * next_total
                if value_algo == "qtran":
                    greedy = (ac == q_all.argmax(dim=-1)).float()
                    frac_opt = (greedy * mask).sum(dim=-1) / mask.sum(dim=-1).clamp_min(1.0)
                    l_opt = (((q_total - q_hat) ** 2) * frac_opt).mean()
                    l_nopt = ((torch.min(q_total, q_hat - v_tot) ** 2) * (1.0 - frac_opt)).mean()
                    loss = (F.smooth_l1_loss(q_total, td_target)
                            + float(EXP.get("QTRAN_OPT_WEIGHT", 1.0)) * l_opt
                            + float(EXP.get("QTRAN_NOPT_WEIGHT", 0.1)) * l_nopt)
                else:
                    loss = F.smooth_l1_loss(q_total, td_target)
                if use_geo:
                    w_i = geo_guidance_weight(geo_imit, start, budget_seconds, float(EXP.get("GEO_IMIT_MIN", 0.0) or 0.0))
                    w_r = geo_rank_weight_tensor(geo_rank, start, budget_seconds, ob)
                    if w_i or w_r:
                        sc, lg = geo_teacher_actions(ob.reshape(-1, 13, 13, 7))
                        loss = loss + geo_aux_losses(q_all, sc, lg, mask, w_i, w_r)
                if use_aux:
                    _obf = ob.reshape(-1, 13, 13, 7)
                    _nof = no.reshape(-1, 13, 13, 7)
                    aux_raw = online.forward_aux(_obf).reshape(bsize, N, -1)
                    aux_sel = aux_raw.gather(-1, ac.unsqueeze(-1)).squeeze(-1)
                    with torch.no_grad():
                        next_a_aux = online(_nof).reshape(bsize, N, -1).argmax(-1)
                        next_aux = target.forward_aux(_nof).reshape(bsize, N, -1)
                        next_aux_sel = next_aux.gather(-1, next_a_aux.unsqueeze(-1)).squeeze(-1)
                        aux_target = rind + cfg['gamma'] * (1.0 - ends.unsqueeze(-1)) * next_aux_sel
                    aux_loss = (F.smooth_l1_loss(aux_sel, aux_target, reduction="none") * mask).sum() / mask.sum().clamp_min(1.0)
                    loss = loss + float(EXP.get("AUX_LOSS_WEIGHT", 0.0)) * aux_loss
                optim.zero_grad(); loss.backward()
                nn.utils.clip_grad_norm_(params, cfg['max_grad_norm'])
                optim.step(); updates += 1; last_loss = float(loss.item())
                if updates % cfg['target_every'] == 0:
                    target.load_state_dict(online.state_dict())
                    if target_mixer is not None:
                        target_mixer.load_state_dict(mixer.state_dict())

        # Self-play / league: snapshot THIS run's policy (no pretrained policy).
        # `online` is the exported module in every mode: the shared AgentQ Q-network
        # for VDN/QMIX/QPLEX/QTRAN and the shared deterministic actor for MADDPG
        # (the critic/mixer is never part of the TorchPolicy snapshot).
        if EXP.get("OPPONENT_MODE") in ("selfplay", "league") and time.monotonic() >= next_snapshot:
            snap = QCLS()
            snap.load_state_dict({k: v.detach().cpu() for k, v in online.state_dict().items()})
            sampler.add(TorchPolicy(snap, DEVICE, deterministic=True))
            next_snapshot += max(30.0, float(EXP.get("SNAPSHOT_EVERY", 5)) * 60)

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
            print(f'[{ALG_NAME.upper()} {setting}] steps={env_steps} eps={eps:.3f} updates={updates} '
                  f'win10={h["win"]:.2f} death10={h["death_pct"]:.1f}% loss={last_loss:.4f}')

    env.close()
    print(ALG_NAME, setting, 'elapsed', round(time.monotonic() - start, 1), 'sec / steps', env_steps)
    return online, history, episodes
