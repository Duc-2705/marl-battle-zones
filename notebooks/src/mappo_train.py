# %% [markdown]
# ## 6. Policy-based learning algorithm (MAPPO / IPPO / COMA) — student editable
#
# Centralised training / decentralised execution: the shared actor acts from local
# observations only; the critic is conditioned on the downsampled global state during
# training. `make_opponent_sampler` draws one opponent per episode. The default
# schedule mixes Random with the team's heuristic v13.

# %%
MAPPO_CFG = dict(
    max_cycles=MAX_CYCLES, rollout_len=128, gamma=.99, gae_lambda=.95,
    lr=3e-4, epochs=4, minibatch=2048, clip=.2,
    entropy_coef=.01, vf_coef=.5, max_grad_norm=.5,
    reward_args=dict(step_reward=EXP.get("STEP_REWARD", 0.0), dead_penalty=EXP["DEAD_PENALTY"],
                     attack_penalty=EXP.get("ATTACK_PENALTY", -0.02),
                     attack_opponent_reward=float(EXP.get("ATK_REWARD", 0.2))),
    approach_coef=EXP.get("APPROACH_COEF", 0.05), print_every=10,
    base_kl_coef=EXP.get("BASE_KL_COEF", 0.0),
    coma_critic_lr=3e-4, coma_tau=1.0, coma_entropy_coef=0.01,
)


def train_one_setting(setting, seed, budget_seconds, cfg=MAPPO_CFG, init_model=None, init_base=None):
    if float(EXP.get("BASE_MIX_PROB", 0.0) or 0.0) > 0:
        raise ValueError("baseline opponent is evaluation-only (BASE_MIX_PROB must be 0)")
    if EXP.get("INIT_FROM_BASE"):
        raise ValueError("baseline initialisation is evaluation-only")
    if float(EXP.get("BASE_KL_COEF", 0.0) or 0.0) > 0:
        raise ValueError("baseline KL regularisation is evaluation-only")
    seed_everything(seed)
    env = bz.parallel_env(setting, max_cycles=cfg['max_cycles'], seed=seed, **cfg['reward_args'])
    R, B = team_names(env, 'red'), team_names(env, 'blue')
    N, T = len(R), cfg['rollout_len']; assert N == 81
    use_coma = EXP.get("CRITIC_MODE") == "coma"
    model = (COMA() if use_coma else MAPPO()).to(DEVICE)
    if init_model is not None:
        model.load_state_dict(init_model.state_dict())
    elif init_base is not None and EXP.get("INIT_FROM_BASE"):
        stats = init_actor_from_base(model.actor, init_base)
        print(f"[{setting}] base-policy actor init: matched={stats[0]} "
              f"missing={len(stats[1])} unexpected={len(stats[2])}")
    if use_coma:
        optimizer = torch.optim.Adam([
            {'params': list(model.actor.parameters()), 'lr': cfg['lr']},
            {'params': list(model.critic.parameters()), 'lr': cfg.get('coma_critic_lr', 1e-3)},
        ], eps=1e-5)
    else:
        optimizer = torch.optim.Adam(model.parameters(), lr=cfg['lr'], eps=1e-5)
    sampler = make_opponent_sampler(seed, budget_seconds); opponent = sampler()

    obs, _ = env.reset(seed=seed)
    if float(EXP.get("SYMPLAY", 0.0) or 0.0) and random.random() < float(EXP.get("SYMPLAY", 0.0)):
        R, B = B, R
    live = set(env.agents)
    x, m = stack_obs(obs, R, live)
    g = downsample_state(env.state())
    buf_o = torch.zeros((T, N, 13, 13, 7), device=DEVICE)
    buf_s = torch.zeros((T, 9, 9, 7), device=DEVICE)
    buf_a = torch.zeros((T, N), device=DEVICE, dtype=torch.long)
    buf_lp, buf_v, buf_r, buf_d, buf_m = (torch.zeros((T, N), device=DEVICE) for _ in range(5))
    buf_adv = torch.zeros((T, N), device=DEVICE)
    buf_td = torch.zeros((T, N), device=DEVICE)

    history, episodes = [], []
    env_steps = iteration = 0
    ep_return = np.zeros(N, np.float32)
    start = time.monotonic(); deadline = start + budget_seconds
    next_snapshot = start + max(0.1, float(EXP.get("SELFPLAY_START", 2))) * 60

    while time.monotonic() + 2.0 < deadline:
        iteration += 1
        for t in range(T):
            xt = torch.as_tensor(x, dtype=torch.float32, device=DEVICE)
            gt = torch.as_tensor(g, dtype=torch.float32, device=DEVICE)
            with torch.no_grad():
                logits, critic_out = model(xt, gt)
                dist = torch.distributions.Categorical(logits=logits)
                action = dist.sample()
                logp = dist.log_prob(action)
                if use_coma:
                    values = (dist.probs * critic_out).sum(dim=-1)
                    cf_adv = (critic_out.gather(-1, action.unsqueeze(-1)).squeeze(-1)
                              - values)
                else:
                    values = critic_out
            buf_o[t] = xt; buf_s[t] = gt; buf_a[t] = action; buf_lp[t] = logp
            buf_v[t] = values; buf_m[t] = torch.as_tensor(m, device=DEVICE)
            if use_coma:
                buf_adv[t] = cf_adv * buf_m[t]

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
            _sw = float(EXP.get("SURVIVOR_TRADE_WEIGHT", 0.0) or 0.0)
            _ob = float(EXP.get("OUTCOME_BONUS", 0.0) or 0.0)
            _hpw = float(EXP.get("HP_SWING_WEIGHT", 0.0) or 0.0)
            if _sw or _ob or _hpw:
                xbn, mbn = stack_obs(nxt, B, set(env.agents))
                xnr, mnr = stack_obs(nxt, R, set(env.agents))
                prev_red, prev_blue = float(m.sum()), float(mb.sum())
                next_red, next_blue = float(mnr.sum()), float(mbn.sum())
                if _sw:
                    r = r + _sw * ((prev_blue - next_blue) / N - (prev_red - next_red) / N)
                if _hpw:
                    phi = float(x[..., 2].sum()) - float(xb[..., 2].sum())
                    phi_next = float(xnr[..., 2].sum()) - float(xbn[..., 2].sum())
                    r = r + _hpw * (cfg['gamma'] * phi_next - phi) / N
                if _ob:
                    outcome = (1.0 if next_red > next_blue else -1.0 if next_red < next_blue else 0.0)
                    r = r + _ob * outcome * float(not env.agents)

            finished = not env.agents
            # Important: no GAE propagation across env.reset() within a rollout.
            if finished:
                d = np.maximum(d, m)
            buf_r[t] = torch.as_tensor(r * m, device=DEVICE)
            buf_d[t] = torch.as_tensor(d * m, device=DEVICE)
            if finished:
                st = env.get_stats(); st['return'] = float(ep_return.mean()); episodes.append(st)
                ep_return[:] = 0
                _learner_side = 'red' if R[0].startswith('red') else 'blue'
                sampler.record(getattr(sampler, "last_kind", None), st['winner'] == _learner_side)
                nxt, _ = env.reset()
                if float(EXP.get("SYMPLAY", 0.0) or 0.0) and random.random() < float(EXP.get("SYMPLAY", 0.0)):
                    R, B = B, R
                opponent = sampler()
            obs = nxt; live = set(env.agents); x, m = stack_obs(obs, R, live)
            g = downsample_state(env.state())
            if use_coma:
                with torch.no_grad():
                    xn_t = torch.as_tensor(x, dtype=torch.float32, device=DEVICE)
                    gn_t = torch.as_tensor(g, dtype=torch.float32, device=DEVICE)
                    next_q = model.critic_target(xn_t, gn_t)
                    next_probs = torch.softmax(model.actor(xn_t), dim=-1)
                    v_next = (next_probs * next_q).sum(dim=-1)
                buf_td[t] = (buf_r[t] + cfg['gamma'] * (1.0 - buf_d[t]) * v_next * buf_m[t])

        valid = buf_m.flatten() > 0
        nvalid = int(valid.sum().item())
        if not nvalid:
            continue
        if use_coma:
            advantages = buf_adv.flatten()[valid]
            targetall = buf_td.flatten()[valid]
        else:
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
            advantages = adv.flatten()[valid]
            targetall = targets.flatten()[valid]
        oall = buf_o.flatten(0, 1)[valid]
        sall = buf_s.repeat_interleave(N, dim=0)[valid]
        aall = buf_a.flatten()[valid]
        logpall = buf_lp.flatten()[valid]
        advantages = (advantages - advantages.mean()) / (advantages.std(unbiased=False) + 1e-8)

        _lr_end = float(EXP.get("LR_END", 0.0) or 0.0)
        if _lr_end > 0:
            _prog = min(1.0, max(0.0, (time.monotonic() - start) / max(1.0, budget_seconds)))
            _lr = _lr_end + (cfg['lr'] - _lr_end) * (1.0 - _prog)
            for _g in optimizer.param_groups:
                _g['lr'] = _lr
        model.train()
        for _ in range(cfg['epochs']):
            idxs = torch.randperm(nvalid, device=DEVICE)
            for j in range(0, nvalid, cfg['minibatch']):
                k = idxs[j:j + cfg['minibatch']]
                new_logits, new_critic = model(oall[k], sall[k])
                distribution = torch.distributions.Categorical(logits=new_logits)
                ratio = (distribution.log_prob(aall[k]) - logpall[k]).exp()
                pgloss = -torch.minimum(ratio * advantages[k],
                                        ratio.clamp(1 - cfg['clip'], 1 + cfg['clip']) * advantages[k]).mean()
                if use_coma:
                    q_taken = new_critic.gather(1, aall[k].unsqueeze(1)).squeeze(1)
                    vloss = F.mse_loss(q_taken, targetall[k])
                else:
                    vloss = F.mse_loss(new_critic, targetall[k])
                entropy = distribution.entropy().mean()
                ent_coef = (cfg.get('coma_entropy_coef', cfg['entropy_coef'])
                            if use_coma else cfg['entropy_coef'])
                loss = pgloss + cfg['vf_coef'] * vloss - ent_coef * entropy
                _geo_w = float(EXP.get("GEO_IMIT_WEIGHT", 0.0) or 0.0)
                if _geo_w:
                    _progress = (time.monotonic() - start) / max(1.0, budget_seconds)
                    _warm = float(EXP.get("GEO_WARM_FRAC", 0.0) or 0.0)
                    _w = (1.0 if _progress < _warm else
                          geo_guidance_weight(_geo_w, start, budget_seconds,
                                              float(EXP.get("GEO_IMIT_MIN", 0.0) or 0.0)))
                    if _w:
                        _scores, _legal = geo_teacher_actions(oall[k])
                        _target = _scores.argmax(-1)
                        _logp = torch.log_softmax(new_logits, dim=-1)
                        _ce = -_logp.gather(1, _target.unsqueeze(1)).squeeze(1)
                        _active = _legal.any(-1).float()
                        loss = loss + _w * (_ce * _active).sum() / _active.sum().clamp_min(1.0)
                if cfg.get('base_kl_coef', 0.0) > 0 and base_policy is not None:
                    with torch.no_grad():
                        base_logits = base_policy.m(oall[k])
                        if isinstance(base_logits, (tuple, list)):
                            base_logits = base_logits[0]
                    base_logp = torch.log_softmax(base_logits, dim=-1)
                    policy_logp = torch.log_softmax(new_logits, dim=-1)
                    kl = (base_logp.exp() * (base_logp - policy_logp)).sum(-1).mean()
                    loss = loss + cfg['base_kl_coef'] * kl
                optimizer.zero_grad(); loss.backward()
                nn.utils.clip_grad_norm_(model.parameters(), cfg['max_grad_norm'])
                optimizer.step()

        if use_coma:
            tau = cfg.get('coma_tau', 0.01)
            with torch.no_grad():
                for target_p, p in zip(model.critic_target.parameters(), model.critic.parameters()):
                    target_p.mul_(1.0 - tau).add_(p, alpha=tau)

        # Self-play / league: snapshot THIS run's actor (no pretrained policy).
        if EXP.get("OPPONENT_MODE") in ("selfplay", "league") and time.monotonic() >= next_snapshot:
            snap = MAPPOActor()
            snap.load_state_dict({k: v.detach().cpu() for k, v in model.actor.state_dict().items()})
            sampler.add(TorchPolicy(snap, DEVICE, deterministic=True))
            next_snapshot += max(30.0, float(EXP.get("SNAPSHOT_EVERY", 5)) * 60)

        recent = episodes[-10:]
        entry = dict(env_steps=env_steps, minutes=(time.monotonic() - start) / 60,
                     episodes=len(episodes), loss=float(loss.item()), actor_loss=float(pgloss.item()),
                     critic_loss=float(vloss.item()), entropy=float(entropy.item()),
                     win=float(np.mean([e['winner'] == 'red' for e in recent])) if recent else float('nan'),
                     death_pct=float(np.mean([100 * e['red_deaths'] / e['n_red'] for e in recent])) if recent else float('nan'))
        history.append(entry)
        if iteration % cfg['print_every'] == 0:
            print(f'[{ALG_NAME.upper()} {setting}] it={iteration} steps={env_steps} eps={len(episodes)} '
                  f'win10={entry["win"]:.2f} death10={entry["death_pct"]:.1f}% '
                  f'critic_loss={entry["critic_loss"]:.4f} ent={entry["entropy"]:.3f}')

    env.close()
    print(ALG_NAME, setting, 'elapsed', round(time.monotonic() - start, 1), 'sec / steps', env_steps)
    return model, history, episodes
