# %% [markdown]
# ## 4. MAPPO networks, self-play opponents and training
#
# * **Actor** (shared by all 81 agents): 2 conv layers -> 256 -> 21 logits. It is the only
#   part exported for evaluation (decentralised execution).
# * **Critic**: centralised value V(s) on the global state `(45, 45, 7)`.
# * **Self-play**: frozen snapshots of the actor are added to a pool along training;
#   each episode the blue team is controlled either by a snapshot or by a random policy.

# %%
class Actor(nn.Module):
    def __init__(self, obs_shape=(13, 13, 7), n_actions=bz.N_ACTIONS, hidden=256):
        super().__init__()
        h, w, c = obs_shape
        self.trunk = nn.Sequential(
            nn.Conv2d(c, 32, 3), nn.ReLU(),
            nn.Conv2d(32, 32, 3), nn.ReLU(),
            nn.Flatten(), nn.Linear(32 * (h - 4) * (w - 4), hidden), nn.ReLU())
        self.pi = nn.Linear(hidden, n_actions)
        nn.init.orthogonal_(self.pi.weight, 0.01); nn.init.zeros_(self.pi.bias)

    def forward(self, obs):
        return self.pi(self.trunk(obs.permute(0, 3, 1, 2)))


class Critic(nn.Module):
    def __init__(self, state_shape=(45, 45, 7), hidden=256):
        super().__init__()
        c = state_shape[-1]
        self.trunk = nn.Sequential(
            nn.Conv2d(c, 32, 4, stride=2), nn.ReLU(),      # 45 -> 21
            nn.Conv2d(32, 64, 3), nn.ReLU(),               # 21 -> 19
            nn.Conv2d(64, 64, 3), nn.ReLU(),               # 19 -> 17
            nn.Flatten(), nn.Linear(64 * 17 * 17, hidden), nn.ReLU())
        self.v = nn.Linear(hidden, 1)
        nn.init.orthogonal_(self.v.weight, 1.0); nn.init.zeros_(self.v.bias)

    def forward(self, state):
        if state.dim() == 3:
            state = state.unsqueeze(0)
        return self.v(self.trunk(state.permute(0, 3, 1, 2))).squeeze(-1)


class FrozenActor(nn.Module):
    """A frozen snapshot of the actor, used as a blue-team opponent."""

    def __init__(self, actor):
        super().__init__()
        self.actor = copy.deepcopy(actor).eval()
        for p in self.actor.parameters():
            p.requires_grad_(False)

    @torch.no_grad()
    def act(self, obs):
        if len(obs) == 0:
            return np.zeros(0, dtype=np.int64)
        logits = self.actor(torch.as_tensor(obs, dtype=torch.float32, device=DEVICE))
        return torch.distributions.Categorical(logits=logits).sample().cpu().numpy()


def choose_opponent(pool, rng, selfplay_prob):
    if pool and rng.random() < selfplay_prob:
        return pool[int(rng.integers(len(pool)))]
    return RandomPolicy(seed=int(rng.integers(1 << 31)))
