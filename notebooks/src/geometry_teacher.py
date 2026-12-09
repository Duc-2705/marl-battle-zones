# %% [markdown]
# ## 5b. Geometry teacher (scripted) and auxiliary guidance
#
# A rule-based teacher scores all 21 actions from hand-designed geometric
# features of the 13x13 view. It has no learned parameters. When
# `GEO_IMIT_WEIGHT` / `GEO_RANK_WEIGHT` are positive the learner also imitates
# the teacher's action and ranks its values like the teacher's scores; the
# weight decays to zero over the first `GEO_DECAY_FRAC` of the training budget.
# The staff baseline is never involved: the teacher is in-house code.

# %%
from battle_zones.env import ATTACK_OFFSETS, MOVE_OFFSETS, VIEW_RADIUS

GEO_STAY = MOVE_OFFSETS.index((0, 0))
GEO_MOVE_COUNT = len(MOVE_OFFSETS)
GEO_FEATURES = None


class ActionFeatures(nn.Module):
    """Geometric features for every action, computed from one 13x13x7 view."""

    def __init__(self):
        super().__init__()
        moves = torch.tensor(MOVE_OFFSETS)
        attacks = torch.tensor(ATTACK_OFFSETS)
        offsets = torch.cat((moves, attacks))
        landings = torch.cat((moves, moves[GEO_STAY].expand(len(attacks), -1)))
        axis = torch.arange(-VIEW_RADIUS, VIEW_RADIUS + 1)
        dy, dx = torch.meshgrid(axis, axis, indexing="ij")
        cells = torch.stack((dx.flatten(), dy.flatten()), dim=1)
        distances = (landings[:, None] - cells).abs().amax(dim=2)
        self.register_buffer("distance", distances)
        cell_size = 2 * VIEW_RADIUS + 1
        center = VIEW_RADIUS * (cell_size + 1)
        self.register_buffer("target_index", center + offsets[:, 0] + cell_size * offsets[:, 1])
        self.register_buffer("landing_index", center + landings[:, 0] + cell_size * landings[:, 1])
        self.register_buffer("neighbor_kernel", ((distances <= 1) & (distances > 0)).T.float().contiguous())
        self.register_buffer("support_kernel", (1.0 - distances.T / 4).clamp_min(0).contiguous())
        reach = (attacks[:, None] - cells).abs().amax(dim=2)
        self.register_buffer("attack_support", ((reach == 1) & cells.ne(0).any(dim=1)).T.float().contiguous())
        self.register_buffer("other", cells.ne(0).any(dim=1))
        self.register_buffer("center", torch.tensor(center))
        self.register_buffer("geometry", offsets.float() / 2)
        self.register_buffer("attack_action", torch.arange(bz.N_ACTIONS) >= GEO_MOVE_COUNT)

    def forward(self, obs):
        grid = obs.flatten(1, 2)
        landing = grid.index_select(1, self.landing_index)
        target = grid.index_select(1, self.target_index)
        own_hp = obs[:, VIEW_RADIUS, VIEW_RADIUS, 2:3]
        friends = (grid[..., 1] > 0) & self.other
        enemies = grid[..., 3] > 0
        ally_support = (friends * grid[..., 2]) @ self.support_kernel
        exposure = enemies.to(grid.dtype) @ self.neighbor_kernel
        enemy_force = (enemies * grid[..., 4]) @ self.support_kernel
        distance = torch.where(enemies[:, None], self.distance, 10).amin(dim=2).to(grid.dtype)
        zone_value = torch.where(grid[..., 5] > 0, 0.0, 0.5 + 0.5 * grid[..., 6])
        route = (zone_value[:, None] - 0.12 * self.distance).masked_fill(grid[:, None, :, 0] > 0, -2.0)
        recovery = route.amax(dim=2)
        support_on_target = friends.to(grid.dtype) @ self.attack_support
        attack_allies = F.pad(support_on_target, (GEO_MOVE_COUNT, 0))
        can_move = (target[..., 0] <= 0) & ((target[..., 1] <= 0) | (self.landing_index == self.center))
        can_move &= target[..., 3] <= 0
        legal = torch.where(self.attack_action, target[..., 3] > 0, can_move)
        stay = (self.landing_index == self.center) & ~self.attack_action
        legal = legal | stay
        values = torch.stack((
            own_hp.expand(-1, bz.N_ACTIONS),
            (distance[:, GEO_STAY:GEO_STAY + 1] - distance) / 2,
            (ally_support / 5).clamp(max=2),
            exposure / 8,
            (enemy_force / 5).clamp(max=2),
            recovery,
            target[..., 4],
            attack_allies / 8,
            self.attack_action.expand_as(distance).to(grid.dtype),
            self.geometry[:, 0].expand_as(distance),
            self.geometry[:, 1].expand_as(distance),
            stay.expand_as(distance).to(grid.dtype),
            enemies.any(1, keepdim=True).expand_as(distance).to(grid.dtype),
            landing[..., 6],
        ), dim=2)
        return values, legal


def teacher_scores(features):
    """Rule-based score for every action (no learned parameters)."""
    hp, progress, ally, exposed, enemy, recovery, target_hp, help, attack, dx, dy, stay, visible, green = features.unbind(-1)
    injury = ((0.62 - hp) / 0.62).clamp(min=0)
    contact_risk = exposed * (1.0 + 1.5 * injury) / (1.0 + ally)
    move = (
        0.68 * progress + 0.6 * dx * (1 - visible) - 0.04 * dy.abs()
        + 0.42 * ally - 0.28 * enemy - 1.4 * contact_risk
        + injury * (0.9 * recovery + 0.35 * green) - 0.065 * stay
    )
    strike = 1.5 + 0.9 * (1 - target_hp) + 0.32 * help - 2.0 * injury * exposed
    return torch.where(attack > 0, strike, move)


def geo_features():
    global GEO_FEATURES
    if GEO_FEATURES is None:
        GEO_FEATURES = ActionFeatures().to(DEVICE)
    return GEO_FEATURES


@torch.no_grad()
def geo_teacher_actions(obs_batch):
    """Teacher action and score/legality tensors for a flat observation batch."""
    feats, legal = geo_features()(obs_batch)
    scores = teacher_scores(feats).masked_fill(~legal, -1e9)
    return scores, legal


class GeometryTeacher:
    """Scripted opponent that plays the teacher's greedy action."""

    def __init__(self, device=None):
        self.device = device or DEVICE

    @torch.no_grad()
    def act(self, obs):
        x = torch.as_tensor(obs, dtype=torch.float32, device=self.device)
        scores, _legal = geo_teacher_actions(x)
        return scores.argmax(-1).cpu().numpy()


def geo_guidance_weight(base_weight, start, budget_seconds, floor=0.0):
    """Linear decay of an auxiliary weight to a floor over GEO_DECAY_FRAC of the run."""
    frac = float(EXP.get("GEO_DECAY_FRAC", 1.0) or 0.0)
    if base_weight <= 0 or budget_seconds <= 0:
        return 0.0
    floor = min(max(float(floor or 0.0), 0.0), base_weight)
    elapsed = max(0.0, time.monotonic() - start)
    progress = elapsed / (budget_seconds * max(frac, 1e-6))
    return floor + max(0.0, base_weight - floor) * max(0.0, 1.0 - progress)


def geo_rank_weight_tensor(base_weight, start, budget_seconds, obs_batch):
    """Ranking weight per agent; floors can depend on whether an enemy is visible."""
    fv = float(EXP.get("GEO_RANK_MIN_VISIBLE", 0.0) or 0.0)
    fh = float(EXP.get("GEO_RANK_MIN_HIDDEN", 0.0) or 0.0)
    if not (fv or fh):
        return geo_guidance_weight(base_weight, start, budget_seconds,
                                   float(EXP.get("GEO_RANK_MIN", 0.0) or 0.0))
    vis = (obs_batch[..., 3] > 0).any(dim=(2, 3)).to(torch.float32).reshape(-1)
    wv = geo_guidance_weight(base_weight, start, budget_seconds, fv)
    wh = geo_guidance_weight(base_weight, start, budget_seconds, fh)
    return vis * wv + (1.0 - vis) * wh


def geo_aux_losses(q_or_logits, scores, legal, alive, imit_weight, rank_weight):
    """Imitation + ranking losses over a flat (B*N, 21) Q/logit tensor."""
    flat = q_or_logits.reshape(-1, bz.N_ACTIONS)
    alive = alive.reshape(-1)
    loss = 0.0
    target = scores.argmax(-1)
    if imit_weight:
        ce = F.cross_entropy(flat, target, reduction="none")
        loss = loss + imit_weight * (ce * alive).sum() / alive.sum().clamp_min(1.0)
    if rank_weight is not None and (torch.is_tensor(rank_weight) or rank_weight):
        rel_q = flat - flat.amax(dim=-1, keepdim=True)
        rel_s = scores - scores.amax(dim=-1, keepdim=True)
        active = legal & (alive.unsqueeze(-1) > 0)
        err = F.smooth_l1_loss(rel_q, rel_s, reduction="none")
        w = rank_weight.reshape(-1, 1) if torch.is_tensor(rank_weight) else rank_weight
        loss = loss + (err * active * w).sum() / active.sum().clamp_min(1.0)
    return loss
