# %% [markdown]
# ## 5. Policy-based networks (MAPPO) — student editable
#
# * `MAPPOActor` — shared local actor `(N,13,13,7) -> (N,21)`; the only exported part.
# * `downsample_state` — 45×45×7 global state -> 9×9×7 spatial summary.
# * `CentralCritic` — V(o_i, s) conditioned on the agent's local observation and the
#   global summary; used for training only.
# Replace this cell to try HAPPO / COMA / MADDPG while preserving the actor interface.

# %%
ALG_NAME = "ippo" if EXP.get("CRITIC_MODE") == "local" else "mappo"
ALG_FAMILY = "policy-based"


class MAPPOActor(nn.Module):
    def __init__(self, hidden=256):
        super().__init__()
        self.features = nn.Sequential(
            nn.Conv2d(7, 32, 3), nn.ReLU(),
            nn.Conv2d(32, 32, 3), nn.ReLU(),
            nn.Flatten(), nn.Linear(32 * 9 * 9, hidden), nn.ReLU())
        self.logits = nn.Linear(hidden, bz.N_ACTIONS)
        nn.init.orthogonal_(self.logits.weight, 0.01)
        nn.init.zeros_(self.logits.bias)

    def forward(self, obs):
        return self.logits(self.features(obs.permute(0, 3, 1, 2).contiguous()))


# downsample_state() lives in common_env_eval.py (shared with the value-based notebook).


class CentralCritic(nn.Module):
    """V(o_i, s): shared critic conditioned on the local observation and global summary."""

    def __init__(self):
        super().__init__()
        self.local = nn.Sequential(nn.Flatten(), nn.Linear(13 * 13 * 7, 128), nn.ReLU())
        self.global_net = nn.Sequential(
            nn.Conv2d(7, 16, 3, padding=1), nn.ReLU(),
            nn.Conv2d(16, 16, 3, stride=2, padding=1), nn.ReLU(),
            nn.Flatten(), nn.Linear(16 * 5 * 5, 128), nn.ReLU())
        self.value = nn.Sequential(nn.Linear(256, 128), nn.ReLU(), nn.Linear(128, 1))

    def forward(self, obs, state9):
        if state9.ndim == 3:
            state9 = state9.unsqueeze(0).expand(obs.shape[0], -1, -1, -1)
        local = self.local(obs)
        g = self.global_net(state9.permute(0, 3, 1, 2).contiguous())
        return self.value(torch.cat([local, g], dim=-1)).squeeze(-1)


class LocalCritic(nn.Module):
    """V(o_i): independent (IPPO-style) critic that ignores the global state."""

    def __init__(self, hidden=128):
        super().__init__()
        self.net = nn.Sequential(nn.Flatten(), nn.Linear(13 * 13 * 7, hidden), nn.ReLU(),
                                 nn.Linear(hidden, 1))

    def forward(self, obs, state9=None):
        return self.net(obs).squeeze(-1)


class MAPPO(nn.Module):
    def __init__(self):
        super().__init__()
        self.actor = MAPPOActor()
        self.critic = LocalCritic() if EXP.get("CRITIC_MODE") == "local" else CentralCritic()

    def forward(self, obs, state9):
        return self.actor(obs), self.critic(obs, state9)


def init_actor_from_base(actor, base_policy):
    """Copy the staff base-policy actor weights into our actor (same architecture)."""
    sd = base_policy.m.state_dict() if hasattr(base_policy, "m") else base_policy.state_dict()
    options = ((("trunk.", "features."), ("pi.", "logits.")),
               (("features.", "features."), ("logits.", "logits.")))
    actor_keys = set(actor.state_dict().keys())
    best, best_score = {}, -1
    for pairs in options:
        mapped = {}
        for k, v in sd.items():
            for src, dst in pairs:
                if k.startswith(src):
                    mapped[dst + k[len(src):]] = v
                    break
        score = len(set(mapped) & actor_keys)
        if score > best_score:
            best, best_score = mapped, score
    missing, unexpected = actor.load_state_dict(best, strict=False)
    return best_score, list(missing), list(unexpected)


def save_policy(model, path):
    model.actor.cpu().eval()
    torch.jit.save(torch.jit.trace(model.actor, torch.zeros(2, 13, 13, 7)), path)
    model.to(DEVICE)
    return path
