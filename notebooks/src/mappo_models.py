# %% [markdown]
# ## 5. Policy-based networks (MAPPO / IPPO / COMA) — student editable
#
# * `MAPPOActor` — shared local actor `(N,13,13,7) -> (N,21)`; the only exported part.
# * `downsample_state` — 45×45×7 global state -> 9×9×7 spatial summary.
# * `CentralCritic` — V(o_i, s) conditioned on the agent's local observation and the
#   global summary; used for training only.
# * `LocalCritic` — V(o_i), the IPPO-style independent critic.
# * `COMACritic` — Q(o_i, s, ·): one Q-value per action, used for the COMA
#   counterfactual baseline `A_i = Q(s,a_i) - sum_a pi(a|o_i) Q(s,a)`.

# %%
ALG_NAME = {"local": "ippo", "coma": "coma"}.get(EXP.get("CRITIC_MODE"), "mappo")
ALG_FAMILY = "policy-based"

# Neighbourhood cells in the 13x13 view, in the order of attack actions 13..20.
ATTACK_CELLS = (70, 71, 72, 83, 85, 96, 97, 98)
MASK_ACTIONS = bool(EXP.get("ACTION_MASK", False))


class MAPPOActor(nn.Module):
    """CNN actor, optionally fused with 33-dim action features, a four-quadrant
    spatial context head, and a hard legality mask over all 21 actions."""

    def __init__(self, hidden=256, action_mask=None):
        super().__init__()
        self.action_mask = MASK_ACTIONS if action_mask is None else bool(action_mask)
        self.geo_fuse = bool(EXP.get("ACTOR_FEATURES", False))
        self.quad = bool(EXP.get("ACTOR_QUADS", False))
        self.hard_legal = bool(EXP.get("HARD_LEGAL", False))
        self.conv = nn.Sequential(
            nn.Conv2d(7, 32, 3), nn.ReLU(),
            nn.Conv2d(32, 32, 3), nn.ReLU())
        self.fc = nn.Sequential(nn.Flatten(), nn.Linear(32 * 9 * 9, hidden), nn.ReLU())
        self.logits = nn.Linear(hidden, bz.N_ACTIONS)
        nn.init.orthogonal_(self.logits.weight, 0.01)
        nn.init.zeros_(self.logits.bias)
        if self.geo_fuse:
            self.geo_features = ActionFeatures()
            self.geo_head = nn.Sequential(nn.Linear(33, 64), nn.ReLU(), nn.Linear(64, 1))
        if self.quad:
            self.quad_proj = nn.Sequential(nn.Linear(4 * 32, 32), nn.ReLU())
            self.quad_head = nn.Linear(32, bz.N_ACTIONS)
        self.register_buffer("attack_cells", torch.tensor(ATTACK_CELLS, dtype=torch.long))

    def forward(self, obs):
        fmap = self.conv(obs.permute(0, 3, 1, 2).contiguous())
        logits = self.logits(self.fc(fmap))
        if self.quad:
            qs = [fmap[:, :, :4, :4].mean(dim=(-2, -1)), fmap[:, :, :4, 4:].mean(dim=(-2, -1)),
                  fmap[:, :, 4:, :4].mean(dim=(-2, -1)), fmap[:, :, 4:, 4:].mean(dim=(-2, -1))]
            logits = logits + self.quad_head(self.quad_proj(torch.cat(qs, dim=-1)))
        legal_full = None
        if self.geo_fuse or self.hard_legal:
            feats, legal = self.geo_features(obs)
            legal_full = legal
            if self.geo_fuse:
                ctx = feats[:, GEO_STAY:GEO_STAY + 1, :].expand_as(feats)
                extra = torch.stack((legal.to(feats.dtype), feats[..., 8], feats[..., 11],
                                     feats[..., 12], feats[..., 13]), dim=-1)
                logits = logits + self.geo_head(torch.cat((feats, ctx, extra), dim=-1)).squeeze(-1)
        if self.action_mask:
            cells = obs.reshape(-1, 169, 7).index_select(1, self.attack_cells)
            targets = cells[..., 3] > 0
            logits = torch.cat([logits[:, :13],
                                logits[:, 13:].masked_fill(~targets, -1e9)], dim=1)
        if self.hard_legal and legal_full is not None:
            logits = logits.masked_fill(~legal_full, -1e9)
        return logits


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


class COMACritic(nn.Module):
    """Q(o_i, s, ·): 21 Q-values per agent for the COMA counterfactual baseline."""

    def __init__(self):
        super().__init__()
        self.local = nn.Sequential(nn.Flatten(), nn.Linear(13 * 13 * 7, 128), nn.ReLU())
        self.global_net = nn.Sequential(
            nn.Conv2d(7, 16, 3, padding=1), nn.ReLU(),
            nn.Conv2d(16, 16, 3, stride=2, padding=1), nn.ReLU(),
            nn.Flatten(), nn.Linear(16 * 5 * 5, 128), nn.ReLU())
        self.q = nn.Sequential(nn.Linear(256, 128), nn.ReLU(), nn.Linear(128, bz.N_ACTIONS))

    def forward(self, obs, state9):
        if state9.ndim == 3:
            state9 = state9.unsqueeze(0).expand(obs.shape[0], -1, -1, -1)
        local = self.local(obs)
        g = self.global_net(state9.permute(0, 3, 1, 2).contiguous())
        return self.q(torch.cat([local, g], dim=-1))


class COMA(nn.Module):
    """COMA actor-critic: shared actor + counterfactual Q-critic with a target copy."""

    def __init__(self):
        super().__init__()
        self.actor = MAPPOActor()
        self.critic = COMACritic()
        self.critic_target = COMACritic()
        self.critic_target.load_state_dict(self.critic.state_dict())
        for p in self.critic_target.parameters():
            p.requires_grad_(False)

    def forward(self, obs, state9):
        return self.actor(obs), self.critic(obs, state9)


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
