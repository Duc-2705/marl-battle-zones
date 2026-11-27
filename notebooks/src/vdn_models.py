# %% [markdown]
# ## 5. Value-based networks (VDN) — student editable
#
# `AgentQ` is the shared local Q-network. `QToLogits` exports the **greedy** action as
# near-deterministic logits (the official loader samples from a Categorical distribution,
# and raw Q-values are not logits). Replace this cell to try QMIX / QPLEX / QTRAN.

# %%
ALG_NAME = "vdn"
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


def save_policy(model, path):
    model.eval().cpu()
    wrapper = QToLogits(model, greedy_logit=25.0).eval()
    with torch.no_grad():
        traced = torch.jit.trace(wrapper, torch.zeros(2, 13, 13, 7))
    torch.jit.save(traced, path)
    model.to(DEVICE)
    return path
