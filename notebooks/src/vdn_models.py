# %% [markdown]
# ## 4. VDN network, self-play opponents and replay buffer
#
# **Value Decomposition Networks** (Sunehag et al. 2018): one shared Q-network per agent,
# and `Q_tot = sum_i Q_i(o_i, a_i)`. Because the decomposition is additive, the joint
# greedy action is simply the per-agent argmax. Dead agents are masked out of the sum.
#
# The exported actor returns `Q * 10`, which is a (near-greedy) Boltzmann logit vector:
# the interface `obs -> logits` is unchanged, so the official `load_policy` works.

# %%
class QNet(nn.Module):
    def __init__(self, obs_shape=(13, 13, 7), n_actions=bz.N_ACTIONS, hidden=256):
        super().__init__()
        h, w, c = obs_shape
        self.trunk = nn.Sequential(
            nn.Conv2d(c, 32, 3), nn.ReLU(),
            nn.Conv2d(32, 32, 3), nn.ReLU(),
            nn.Flatten(), nn.Linear(32 * (h - 4) * (w - 4), hidden), nn.ReLU())
        self.q = nn.Linear(hidden, n_actions)
        nn.init.orthogonal_(self.q.weight, 0.01); nn.init.zeros_(self.q.bias)

    def forward(self, obs):
        return self.q(self.trunk(obs.permute(0, 3, 1, 2)))


class QValueActor(nn.Module):
    """Exported policy: Q-values scaled to act as near-greedy logits."""

    def __init__(self, qnet, scale=10.0):
        super().__init__()
        self.qnet, self.scale = qnet, float(scale)

    def forward(self, obs):
        return self.qnet(obs) * self.scale


class FrozenQ(nn.Module):
    """A frozen snapshot of the Q-network, used as a blue-team opponent."""

    def __init__(self, qnet, seed=0, eps=0.05):
        super().__init__()
        self.qnet = copy.deepcopy(qnet).eval()
        for p in self.qnet.parameters():
            p.requires_grad_(False)
        self.rng, self.eps = np.random.default_rng(seed), eps

    @torch.no_grad()
    def act(self, obs):
        if len(obs) == 0:
            return np.zeros(0, dtype=np.int64)
        a = self.qnet(torch.as_tensor(obs, dtype=torch.float32, device=DEVICE)).argmax(-1).cpu().numpy()
        if self.eps > 0:
            ex = self.rng.random(len(a)) < self.eps
            a[ex] = self.rng.integers(0, bz.N_ACTIONS, size=int(ex.sum()))
        return a


def choose_opponent(pool, rng, selfplay_prob):
    if pool and rng.random() < selfplay_prob:
        return pool[int(rng.integers(len(pool)))]
    return RandomPolicy(seed=int(rng.integers(1 << 31)))


class ReplayBuffer:
    """Ring buffer of timesteps: all 81 agent slots of one environment step."""

    def __init__(self, capacity, n_agents, obs_shape=(13, 13, 7)):
        self.cap = capacity
        self.o = np.zeros((capacity, n_agents) + obs_shape, np.float16)
        self.o2 = np.zeros_like(self.o)
        self.a = np.zeros((capacity, n_agents), np.int64)
        self.r = np.zeros((capacity, n_agents), np.float32)
        self.d = np.zeros((capacity, n_agents), np.float32)
        self.m = np.zeros((capacity, n_agents), np.float32)
        self.m2 = np.zeros((capacity, n_agents), np.float32)
        self.i, self.n = 0, 0

    def add(self, o, a, r, o2, d, m, m2):
        i = self.i
        self.o[i], self.a[i], self.r[i], self.o2[i] = o, a, r, o2
        self.d[i], self.m[i], self.m2[i] = d, m, m2
        self.i = (i + 1) % self.cap
        self.n = min(self.n + 1, self.cap)

    def sample(self, k, rng):
        idx = rng.integers(0, self.n, size=k)

        def t(arr, dtype):
            return torch.as_tensor(arr[idx], device=DEVICE, dtype=dtype)

        return (t(self.o, torch.float32), t(self.a, torch.long), t(self.r, torch.float32),
                t(self.o2, torch.float32), t(self.d, torch.float32), t(self.m, torch.float32),
                t(self.m2, torch.float32))
