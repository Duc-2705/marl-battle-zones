# %% [markdown]
# ## 5. Value-based networks (VDN / QMIX) — student editable
#
# `AgentQ` is the shared local Q-network. `QToLogits` exports the **greedy** action as
# near-deterministic logits (the official loader samples from a Categorical distribution,
# and raw Q-values are not logits).
#
# `VALUE_ALGO` selects the mixing rule:
# * `vdn`  — masked mean of the per-agent Q-values (additive factorisation);
# * `qmix` — monotonic mixing network conditioned on the downsampled global state.

# %%
ALG_NAME = EXP.get("VALUE_ALGO", "vdn")
ALG_FAMILY = "value-based"


class AgentQ(nn.Module):
    """Shared local Q-network: observation (B,13,13,7) -> 21 Q-values."""

    def __init__(self, hidden=256):
        super().__init__()
        self.net = nn.Sequential(
            nn.Conv2d(7, 32, 3), nn.ReLU(),
            nn.Conv2d(32, 32, 3), nn.ReLU(),
            nn.Flatten(), nn.Linear(32 * 9 * 9, hidden), nn.ReLU(),
            nn.Linear(hidden, bz.N_ACTIONS))

    def forward(self, obs):
        return self.net(obs.permute(0, 3, 1, 2).contiguous())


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
