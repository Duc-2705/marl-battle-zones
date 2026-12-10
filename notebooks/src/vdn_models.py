# %% [markdown]
# ## 5. Value-based networks (VDN / QMIX / QPLEX) — student editable
#
# `AgentQ` is the shared local Q-network. `QToLogits` exports the **greedy** action as
# near-deterministic logits (the official loader samples from a Categorical distribution,
# and raw Q-values are not logits).
#
# `VALUE_ALGO` selects the mixing rule:
# * `vdn`   — masked mean of the per-agent Q-values (additive factorisation);
# * `qmix`  — monotonic mixing network conditioned on the downsampled global state;
# * `qplex` — duplex-dueling mixer: `Q_tot = V_tot(s) + sum_i w_i(s) A_i`, with
#   `A_i = Q_i(a_i) - max_a Q_i(a)` and positive (softmax) advantage weights;
# * `qtran` — QTRAN factorisation network `Q_tot_hat = f(s, Q_1..Q_N)` trained with the
#   TD loss plus the QTRAN optimal/non-optimal consistency losses;
# * `maddpg` — discrete-action MADDPG: `AgentQ` is the shared deterministic actor and
#   `JointActionCritic` scores the global state together with a 21-bin joint-action
#   histogram (no mixer).

# %%
ALG_NAME = EXP.get("VALUE_ALGO", "vdn")
ALG_FAMILY = "value-based"

# Neighbourhood cells in the 13x13 view, in the order of attack actions 13..20.
ATTACK_CELLS = (70, 71, 72, 83, 85, 96, 97, 98)
MASK_ACTIONS = bool(EXP.get("ACTION_MASK", False))


class AgentQ(nn.Module):
    """Shared local Q-network: observation (B,13,13,7) -> 21 Q-values."""

    def __init__(self, hidden=256, action_mask=None):
        super().__init__()
        self.action_mask = MASK_ACTIONS if action_mask is None else bool(action_mask)
        self.net = nn.Sequential(
            nn.Conv2d(7, 32, 3), nn.ReLU(),
            nn.Conv2d(32, 32, 3), nn.ReLU(),
            nn.Flatten(), nn.Linear(32 * 9 * 9, hidden), nn.ReLU(),
            nn.Linear(hidden, bz.N_ACTIONS))
        self.register_buffer("attack_cells", torch.tensor(ATTACK_CELLS, dtype=torch.long))

    def forward(self, obs):
        q = self.net(obs.permute(0, 3, 1, 2).contiguous())
        if self.action_mask:
            cells = obs.reshape(-1, 169, 7).index_select(1, self.attack_cells)
            targets = cells[..., 3] > 0
            q = torch.cat([q[:, :13], q[:, 13:].masked_fill(~targets, -1e9)], dim=1)
        return q


class AgentQAux(nn.Module):
    """Shared CNN Q plus a per-action auxiliary return head (v19-style).

    `forward` returns the 21 Q-values; `forward_aux` returns a per-action
    auxiliary value trained on the individual n-step return.
    """

    def __init__(self, hidden=256):
        super().__init__()
        self.trunk = nn.Sequential(
            nn.Conv2d(7, 32, 3), nn.ReLU(),
            nn.Conv2d(32, 32, 3), nn.ReLU(),
            nn.Flatten(), nn.Linear(32 * 9 * 9, hidden), nn.ReLU())
        self.head = nn.Linear(hidden, bz.N_ACTIONS)
        self.aux = nn.Sequential(nn.Linear(hidden, 128), nn.ReLU(), nn.Linear(128, bz.N_ACTIONS))
        self.register_buffer("attack_cells", torch.tensor(ATTACK_CELLS, dtype=torch.long))

    def _hidden(self, obs):
        return self.trunk(obs.permute(0, 3, 1, 2).contiguous())

    def forward(self, obs):
        q = self.head(self._hidden(obs))
        if MASK_ACTIONS:
            cells = obs.reshape(-1, 169, 7).index_select(1, self.attack_cells)
            targets = cells[..., 3] > 0
            q = torch.cat([q[:, :13], q[:, 13:].masked_fill(~targets, -1e9)], dim=1)
        return q

    def forward_aux(self, obs):
        return self.aux(self._hidden(obs))


class DuelingAgentQ(nn.Module):
    """CNN trunk with a dueling head: Q = V(o) + A(o,a) - mean A (Chen et al.)."""

    def __init__(self, hidden=256):
        super().__init__()
        self.trunk = nn.Sequential(
            nn.Conv2d(7, 32, 3), nn.ReLU(),
            nn.Conv2d(32, 32, 3), nn.ReLU(),
            nn.Flatten(), nn.Linear(32 * 9 * 9, hidden), nn.ReLU())
        self.value = nn.Linear(hidden, 1)
        self.adv = nn.Linear(hidden, bz.N_ACTIONS)
        self.register_buffer("attack_cells", torch.tensor(ATTACK_CELLS, dtype=torch.long))

    def forward(self, obs):
        h = self.trunk(obs.permute(0, 3, 1, 2).contiguous())
        a = self.adv(h)
        q = self.value(h) + a - a.mean(dim=-1, keepdim=True)
        if MASK_ACTIONS:
            cells = obs.reshape(-1, 169, 7).index_select(1, self.attack_cells)
            targets = cells[..., 3] > 0
            q = torch.cat([q[:, :13], q[:, 13:].masked_fill(~targets, -1e9)], dim=1)
        return q


class FeatureQ(nn.Module):
    """Dueling Q over the geometry teacher's 28 per-action features.

    Q(o,a) = V(o) + A(o,a) - mean_legal A, with illegal actions masked out.
    This is a different inductive bias from the CNN AgentQ: every action is
    scored from hand-computed geometry, so the network never has to learn
    "which cell does action 13 hit" from scratch.
    """

    def __init__(self, hidden=64):
        super().__init__()
        self.features = ActionFeatures()
        self.adv = nn.Sequential(nn.Linear(28, hidden), nn.ReLU(),
                                 nn.Linear(hidden, hidden), nn.ReLU(), nn.Linear(hidden, 1))
        self.value = nn.Sequential(nn.Linear(28, hidden), nn.ReLU(), nn.Linear(hidden, 1))
        self.register_buffer("attack_cells", torch.tensor(ATTACK_CELLS, dtype=torch.long))

    def forward(self, obs):
        feats, legal = self.features(obs)
        context = feats[:, GEO_STAY:GEO_STAY + 1, :].expand_as(feats)
        x = torch.cat((feats, context), dim=-1)
        adv = self.adv(x).squeeze(-1)
        legal_f = legal.to(adv.dtype)
        mean_adv = (adv * legal_f).sum(-1, keepdim=True) / legal_f.sum(-1, keepdim=True).clamp_min(1.0)
        v = self.value(x[:, GEO_STAY, :])
        return (v + adv - mean_adv).masked_fill(~legal, -1e4)


class QToLogits(nn.Module):
    """Greedy Q action -> peaked logits for the official Categorical policy wrapper."""

    def __init__(self, q_network, greedy_logit=25.0):
        super().__init__()
        self.q = q_network
        self.greedy_logit = float(greedy_logit)

    def forward(self, obs):
        q_values = self.q(obs)
        greedy_action = q_values.argmax(dim=-1)
        return F.one_hot(greedy_action, num_classes=q_values.shape[-1]).float() * self.greedy_logit


class JointActionCritic(nn.Module):
    """Centralised joint-action critic for discrete-action MADDPG.

    The global state ``(B, 9, 9, 7)`` goes through the same convolutional stack style
    as ``AgentQ`` (7 -> 32 -> 32 channels, 3x3 kernels, no padding; 9x9 -> 5x5) and is
    flattened to a 128-dim state embedding. The 21-bin joint-action histogram goes
    through ``Linear(21, 64) -> ReLU``; the concatenated 192-dim vector is mapped by
    ``Linear(192, 128) -> ReLU -> Linear(128, 1)`` to a scalar ``Q(s, a)``.
    """

    def __init__(self, hidden=128):
        super().__init__()
        self.state_net = nn.Sequential(
            nn.Conv2d(7, 32, 3), nn.ReLU(),
            nn.Conv2d(32, 32, 3), nn.ReLU(),
            nn.Flatten(), nn.Linear(32 * 5 * 5, hidden), nn.ReLU())
        self.action_net = nn.Sequential(nn.Linear(bz.N_ACTIONS, 64), nn.ReLU())
        self.head = nn.Sequential(
            nn.Linear(hidden + 64, 128), nn.ReLU(),
            nn.Linear(128, 1))

    def forward(self, state, action_hist):
        s = self.state_net(state.permute(0, 3, 1, 2).contiguous())
        a = self.action_net(action_hist)
        return self.head(torch.cat([s, a], dim=-1)).squeeze(-1)


def action_histogram(actions, alive_mask):
    """Per-sample 21-bin action fractions over the fixed 81 agent slots.

    ``actions`` is ``(B, N)`` long and ``alive_mask`` is ``(B, N)``. Dead-agent slots
    are ignored; the result is normalised by the fixed army size (81), matching the
    team-reward normalisation.  This is computed from minibatch tensors only, so the
    replay buffer does not need to store histograms.
    """
    onehot = F.one_hot(actions, num_classes=bz.N_ACTIONS).float()
    alive = (alive_mask > 0).unsqueeze(-1).float()
    return (onehot * alive).sum(dim=1) / 81.0


def vdn_mix(agent_q, alive_mask):
    """Masked additive factorisation, normalised by the (fixed) army size."""
    return (agent_q * alive_mask).sum(dim=-1) / agent_q.shape[-1]


class QMixMixer(nn.Module):
    """Monotonic mixing network: Q_tot = f(state, Q_1..Q_N) (Rashid et al. 2018)."""

    def __init__(self, n_agents=81, state_shape=(9, 9, 7), embed=64, hidden=64):
        super().__init__()
        self.n = n_agents
        self.embed = nn.Sequential(nn.Flatten(), nn.Linear(int(np.prod(state_shape)), embed), nn.ReLU())
        self.hyper_w1 = nn.Sequential(nn.Linear(embed, n_agents * hidden), nn.ReLU())
        self.hyper_b1 = nn.Linear(embed, hidden)
        self.hyper_w2 = nn.Sequential(nn.Linear(embed, hidden), nn.ReLU())
        self.hyper_b2 = nn.Sequential(nn.Linear(embed, hidden), nn.ReLU(), nn.Linear(hidden, 1))

    def forward(self, agent_q, state, alive_mask):
        b = agent_q.shape[0]
        e = self.embed(state)
        w1 = torch.abs(self.hyper_w1(e)).view(b, self.n, -1)
        b1 = self.hyper_b1(e).view(b, 1, -1)
        q = (agent_q * alive_mask).unsqueeze(-1)
        h = torch.relu(torch.bmm(q.transpose(1, 2), w1).squeeze(1) + b1.squeeze(1))
        w2 = torch.abs(self.hyper_w2(e)).view(b, -1, 1)
        b2 = self.hyper_b2(e)
        return torch.bmm(h.unsqueeze(1), w2).squeeze(1).squeeze(1) + b2.squeeze(-1)


class QPlexMixer(nn.Module):
    """QPLEX-style duplex-dueling mixer (stabilised variant).

    V_i(s) = mean_a Q_i(s,a), A_i = Q_i(s,a_i) - V_i(s) (zero-mean over actions), and
    Q_tot = mean_i V_i + sum_i w_i(s) A_i with positive softmax weights.  Using the
    agent Q-values themselves for V_tot keeps the value scale identical to VDN (the
    team reward is a per-agent mean), which avoids the divergence seen when V_tot was a
    free hypernetwork output.
    """

    def __init__(self, n_agents=81, state_shape=(9, 9, 7), embed=64, hidden=64):
        super().__init__()
        self.n = n_agents
        self.embed = nn.Sequential(nn.Flatten(), nn.Linear(int(np.prod(state_shape)), embed), nn.ReLU())
        self.hyper_w = nn.Sequential(nn.Linear(embed, hidden), nn.ReLU(), nn.Linear(hidden, n_agents))

    def forward(self, agent_q_all, actions, state, alive_mask):
        # agent_q_all: (B, N, A), actions: (B, N)
        value = agent_q_all.mean(dim=-1)
        q_taken = agent_q_all.gather(-1, actions.unsqueeze(-1)).squeeze(-1)
        advantage = q_taken - value
        e = self.embed(state)
        w = torch.softmax(self.hyper_w(e), dim=-1) * alive_mask
        w = w / w.sum(dim=-1, keepdim=True).clamp_min(1e-8)
        a_tot = (w * advantage).sum(dim=-1)
        v_tot = (value * alive_mask).sum(dim=-1) / self.n
        return v_tot + a_tot


class QTRANMixer(nn.Module):
    """QTRAN factorisation network: Q_tot_hat = f(s, Q_1..Q_N)."""

    def __init__(self, n_agents=81, state_shape=(9, 9, 7), embed=64, hidden=64):
        super().__init__()
        self.n = n_agents
        self.embed = nn.Sequential(nn.Flatten(), nn.Linear(int(np.prod(state_shape)), embed), nn.ReLU())
        self.net = nn.Sequential(
            nn.Linear(n_agents + embed, hidden), nn.ReLU(),
            nn.Linear(hidden, hidden), nn.ReLU(),
            nn.Linear(hidden, 1))

    def forward(self, agent_q, state, alive_mask):
        q = agent_q * alive_mask
        e = self.embed(state)
        return self.net(torch.cat([q, e], dim=-1)).squeeze(-1)


def init_trunk_from_base(qnet, base_policy):
    """Initialise the convolutional trunk from the staff base-policy actor."""
    sd = base_policy.m.state_dict() if hasattr(base_policy, "m") else base_policy.state_dict()
    qkeys = set(qnet.state_dict().keys())
    best, best_score = {}, -1
    for src in ("trunk.", "features."):
        mapped = {"net." + k[len(src):]: v for k, v in sd.items() if k.startswith(src)}
        score = len(set(mapped) & qkeys)
        if score > best_score:
            best, best_score = mapped, score
    missing, unexpected = qnet.load_state_dict(best, strict=False)
    return best_score, list(missing), list(unexpected)


def save_policy(model, path):
    model.eval().cpu()
    wrapper = QToLogits(model, greedy_logit=25.0).eval()
    with torch.no_grad():
        traced = torch.jit.trace(wrapper, torch.zeros(2, 13, 13, 7))
    torch.jit.save(traced, path)
    model.to(DEVICE)
    return path


class ReplayBuffer:
    """Ring buffer of timesteps: all 81 agent slots of one environment step."""

    def __init__(self, capacity, n_agents, obs_shape=(13, 13, 7), state_shape=(9, 9, 7)):
        self.cap = capacity
        self.o = np.zeros((capacity, n_agents) + obs_shape, np.float16)
        self.o2 = np.zeros_like(self.o)
        self.s = np.zeros((capacity,) + state_shape, np.float16)
        self.s2 = np.zeros_like(self.s)
        self.a = np.zeros((capacity, n_agents), np.int64)
        self.r = np.zeros((capacity, n_agents), np.float32)
        self.d = np.zeros((capacity, n_agents), np.float32)
        self.m = np.zeros((capacity, n_agents), np.float32)
        self.m2 = np.zeros((capacity, n_agents), np.float32)
        self.i, self.n = 0, 0

    def add(self, o, a, r, o2, d, m, m2, s, s2):
        i = self.i
        self.o[i], self.a[i], self.r[i], self.o2[i] = o, a, r, o2
        self.d[i], self.m[i], self.m2[i] = d, m, m2
        self.s[i], self.s2[i] = s, s2
        self.i = (i + 1) % self.cap
        self.n = min(self.n + 1, self.cap)

    def sample(self, k, rng):
        idx = rng.integers(0, self.n, size=k)

        def t(arr, dtype):
            return torch.as_tensor(arr[idx], device=DEVICE, dtype=dtype)

        return (t(self.o, torch.float32), t(self.a, torch.long), t(self.r, torch.float32),
                t(self.o2, torch.float32), t(self.d, torch.float32), t(self.m, torch.float32),
                t(self.m2, torch.float32), t(self.s, torch.float32), t(self.s2, torch.float32))
