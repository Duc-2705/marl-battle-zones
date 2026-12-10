# %% [markdown]
# ## 3. Policy interface and official evaluation (DO NOT MODIFY)
#
# `run_episode()` / `evaluate()` are copied verbatim from the starting kit:
# fixed seeds, win/draw/loss by survivors, kill/death percentages.

# %%
class Policy:
    def act(self, obs: np.ndarray) -> np.ndarray:
        raise NotImplementedError


class RandomPolicy(Policy):
    def __init__(self, n_actions=bz.N_ACTIONS, seed=None):
        self.n, self.rng = n_actions, np.random.default_rng(seed)

    def act(self, obs):
        return self.rng.integers(0, self.n, size=len(obs))


class HeuristicPolicy(Policy):
    """Scripted combat bot: attack the weakest adjacent enemy, otherwise step toward
    the nearest visible enemy. Uses the local observation only (no weights, no state)."""

    # (dx, dy) in the same order as the environment's move/attack actions.
    _MOVE = ((0, -2), (-1, -1), (0, -1), (1, -1), (-2, 0), (-1, 0), (0, 0),
             (1, 0), (2, 0), (-1, 1), (0, 1), (1, 1), (0, 2))
    _ATTACK = ((-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1))

    def __init__(self, seed=None):
        self.rng = np.random.default_rng(seed)
        moves = np.array(self._MOVE, dtype=np.float32)
        atk = np.array(self._ATTACK, dtype=np.int32)
        self.moves = moves
        self.move_row, self.move_col = 6 + moves[:, 1].astype(np.int32), 6 + moves[:, 0].astype(np.int32)
        self.atk_row, self.atk_col = 6 + atk[:, 1], 6 + atk[:, 0]
        ys, xs = np.mgrid[0:13, 0:13]
        self.dy = (ys - 6).astype(np.float32)
        self.dx = (xs - 6).astype(np.float32)

    def act(self, obs):
        n = len(obs)
        if n == 0:
            return np.zeros(0, dtype=np.int64)
        enemy = obs[..., 3] > 0
        ehp = obs[..., 4]
        atk_present = enemy[:, self.atk_row, self.atk_col]
        atk_hp = np.where(atk_present, ehp[:, self.atk_row, self.atk_col], 9e9)
        has_adjacent = atk_present.any(axis=1)
        attack_action = 13 + atk_hp.argmin(axis=1)

        dist2 = np.where(enemy, self.dy ** 2 + self.dx ** 2, 1e9).reshape(n, -1)
        nearest = dist2.argmin(axis=1)
        ty = (nearest // 13 - 6).astype(np.float32)
        tx = (nearest % 13 - 6).astype(np.float32)
        visible = dist2.min(axis=1) < 1e8

        norm = np.hypot(self.moves[:, 0], self.moves[:, 1]) + 1e-6
        score = (self.moves[None, :, 0] * tx[:, None]
                 + self.moves[None, :, 1] * ty[:, None]) / norm[None, :]
        blocked = ((obs[..., 0] > 0)[:, self.move_row, self.move_col]
                   | (obs[..., 1] > 0)[:, self.move_row, self.move_col])
        score = np.where(blocked, -1e9, score)
        move_action = score.argmax(axis=1)
        stuck = (score <= -1e8).all(axis=1)

        action = np.where(has_adjacent, attack_action,
                          np.where(visible & ~stuck, move_action, 6))
        return action.astype(np.int64)


class TacticalHeuristicPolicy(HeuristicPolicy):
    """Stronger scripted bot (v2): focus fire, retreat when wounded, heal in green
    zones, and avoid moving next to several enemies. Local observation only."""

    def __init__(self, seed=None, retreat_hp=0.4, heal_hp=0.7):
        super().__init__(seed)
        self.retreat_hp = float(retreat_hp)   # HP is normalised to [0, 1]
        self.heal_hp = float(heal_hp)

    def _danger(self, enemy):
        """Number of enemies in the 8-neighbourhood of every cell."""
        pad = np.pad(enemy.astype(np.float32), ((0, 0), (1, 1), (1, 1)))
        out = np.zeros(pad[:, 1:-1, 1:-1].shape, np.float32)
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                out += pad[:, 1 + dy:14 + dy, 1 + dx:14 + dx]
        return out

    def _aim(self, tx, ty):
        norm = np.hypot(self.moves[:, 0], self.moves[:, 1]) + 1e-6
        return ((self.moves[None, :, 0] * tx[:, None]
                 + self.moves[None, :, 1] * ty[:, None]) / norm[None, :])

    def _blocked_moves(self, obs):
        return ((obs[..., 0] > 0)[:, self.move_row, self.move_col]
                | (obs[..., 1] > 0)[:, self.move_row, self.move_col])

    def _healing_scores(self, blocked, tx, ty, danger_move):
        return np.where(blocked, -1e9, self._aim(tx, ty) - 0.10 * danger_move)

    def _should_retreat(self, myhp, has_adjacent, can_retreat, target_hp):
        return (myhp <= self.retreat_hp) & has_adjacent & can_retreat

    def _attack_action(self, obs, target_hp):
        return 13 + target_hp.argmin(axis=1)

    def _can_heal(self, hurt, green_visible, enemy_distance_sq):
        return hurt & green_visible & (enemy_distance_sq >= 1e8)

    def _movement_scores(self, obs, blocked, aim, danger_move, enemy_distance_sq):
        retreat = np.where(blocked, -1e9, -aim - 0.30 * danger_move)
        advance = np.where(blocked, -1e9, aim - 0.15 * danger_move)
        return retreat, advance

    def act(self, obs):
        n = len(obs)
        if n == 0:
            return np.zeros(0, dtype=np.int64)
        enemy = obs[..., 3] > 0
        ehp = obs[..., 4]
        myhp = obs[:, 6, 6, 2]
        atk_present = enemy[:, self.atk_row, self.atk_col]
        atk_hp = np.where(atk_present, ehp[:, self.atk_row, self.atk_col], 9e9)
        has_adjacent = atk_present.any(axis=1)
        attack_action = self._attack_action(obs, atk_hp)

        dist2 = np.where(enemy, self.dy ** 2 + self.dx ** 2, 1e9).reshape(n, -1)
        nearest = dist2.argmin(axis=1)
        ty = (nearest // 13 - 6).astype(np.float32)
        tx = (nearest % 13 - 6).astype(np.float32)
        enemy_distance_sq = dist2.min(axis=1)
        visible = enemy_distance_sq < 1e8

        danger = self._danger(enemy)
        blocked = self._blocked_moves(obs)
        danger_move = danger[:, self.move_row, self.move_col]

        aim = self._aim(tx, ty)
        retreat, advance = self._movement_scores(obs, blocked, aim, danger_move, enemy_distance_sq)

        green = obs[..., 6] > 0
        gdist2 = np.where(green, self.dy ** 2 + self.dx ** 2, 1e9).reshape(n, -1)
        gnearest = gdist2.argmin(axis=1)
        gty = (gnearest // 13 - 6).astype(np.float32)
        gtx = (gnearest % 13 - 6).astype(np.float32)
        green_visible = gdist2.min(axis=1) < 1e8
        heal = self._healing_scores(blocked, gtx, gty, danger_move)

        stuck = (advance <= -1e8).all(axis=1)
        hurt = myhp <= self.heal_hp
        can_retreat = (retreat > -1e8).any(axis=1)
        # No enemy in view: push forward (agents always perceive their army on the left).
        forward = np.where(self.moves[None, :, 0] > 0, self.moves[None, :, 0], -1e9)
        forward = np.where(blocked, -1e9, forward)
        forward_ok = (forward > -1e8).any(axis=1)

        action = np.where(visible & ~stuck, advance.argmax(axis=1),
                          np.where(forward_ok, forward.argmax(axis=1), 6))
        action = np.where(has_adjacent, attack_action, action)
        withdraw = self._should_retreat(myhp, has_adjacent, can_retreat, atk_hp)
        action = np.where(withdraw, retreat.argmax(axis=1), action)
        can_heal = self._can_heal(hurt, green_visible, enemy_distance_sq)
        action = np.where(can_heal, heal.argmax(axis=1), action)
        return action.astype(np.int64)


class TacticalHeuristicV3Policy(TacticalHeuristicPolicy):
    """V2 with occupied enemy cells blocked and legal waiting during recovery."""

    def _blocked_moves(self, obs):
        enemy_at_destination = obs[:, self.move_row, self.move_col, 3] > 0
        return super()._blocked_moves(obs) | enemy_at_destination

    def _healing_scores(self, blocked, tx, ty, danger_move):
        # The ally at the current cell is the agent itself, so it can stay to heal.
        legal = ~blocked
        legal[:, 6] = True
        remaining_sq = ((tx[:, None] - self.moves[:, 0]) ** 2
                        + (ty[:, None] - self.moves[:, 1]) ** 2)
        return np.where(legal, -remaining_sq - 0.10 * danger_move, -1e9)


class TacticalHeuristicV4Policy(TacticalHeuristicV3Policy):
    """V3 with an exception to retreat when one attack can finish a target."""

    def _should_retreat(self, myhp, has_adjacent, can_retreat, target_hp):
        withdraw = super()._should_retreat(myhp, has_adjacent, can_retreat, target_hp)
        # Battle agents deal 2 damage against 10 maximum HP, normalized to [0, 1].
        can_finish = (target_hp <= 0.2 + 1e-6).any(axis=1)
        return withdraw & ~can_finish


class TacticalHeuristicV5Policy(TacticalHeuristicV3Policy):
    """V3 with configurable recovery, target selection, and positional safety."""

    def __init__(self, seed=None, heal_distance=None, coordinate_attacks=False,
                 cover_retreat=False, formation_advance=False, retreat_hp=.4, heal_hp=.7):
        super().__init__(seed, retreat_hp=retreat_hp, heal_hp=heal_hp)
        self.heal_distance = heal_distance
        self.coordinate_attacks = coordinate_attacks
        self.cover_retreat = cover_retreat
        self.formation_advance = formation_advance

    def _healthy_allies(self, obs):
        allies = (obs[..., 1] > 0) & (obs[..., 2] > self.retreat_hp)
        allies[:, 6, 6] = False
        return allies

    def _can_heal(self, hurt, green_visible, enemy_distance_sq):
        if self.heal_distance is None:
            return super()._can_heal(hurt, green_visible, enemy_distance_sq)
        return hurt & green_visible & (enemy_distance_sq >= self.heal_distance ** 2)

    def _healing_scores(self, blocked, tx, ty, danger_move):
        scores = super()._healing_scores(blocked, tx, ty, danger_move)
        if self.heal_distance is not None:
            scores = np.where(danger_move > 0, -1e9, scores)
        return scores

    def _attack_action(self, obs, target_hp):
        if not self.coordinate_attacks:
            return super()._attack_action(obs, target_hp)
        support = self._danger(self._healthy_allies(obs))[:, self.atk_row, self.atk_col]
        hits_needed = np.maximum(1., np.ceil((target_hp - 1e-6) / .2))
        expected_fill = np.minimum(1., (support + 1.) / hits_needed)
        excess = np.maximum(0., support + 1. - hits_needed)
        score = 2. / hits_needed + expected_fill - .6 * excess
        return 13 + np.where(target_hp < 1e8, score, -1e9).argmax(axis=1)

    def _movement_scores(self, obs, blocked, aim, danger_move, enemy_distance_sq):
        retreat, advance = super()._movement_scores(obs, blocked, aim, danger_move, enemy_distance_sq)
        if not (self.cover_retreat or self.formation_advance):
            return retreat, advance
        direction = aim / np.sqrt(np.maximum(enemy_distance_sq[:, None], 1.))
        support = self._danger(self._healthy_allies(obs))[:, self.move_row, self.move_col]
        if self.cover_retreat:
            green = obs[:, self.move_row, self.move_col, 6] > 0
            safest = -2. * danger_move - .45 * direction + .15 * support + .25 * green
            retreat = np.where(blocked, -1e9, safest)
        if self.formation_advance:
            legal = ~blocked
            legal[:, 6] = True
            exposed = np.maximum(danger_move - support, 0.)
            score = .9 * direction + .15 * support - .55 * danger_move - .35 * exposed
            score[:, 6] += 1e-4  # Stay if a move offers no improvement.
            advance = np.where(legal, score, -1e9)
        return retreat, advance


HEURISTIC5_OPTIONS = {"retreat_hp": .2}


class TacticalHeuristicV6Policy(TacticalHeuristicV5Policy):
    """Re-enter the field after initial contact when no enemy is in view."""

    def __init__(self, seed=None):
        super().__init__(seed, **HEURISTIC5_OPTIONS)
        self.steps = 0

    def act(self, obs):
        actions = super().act(obs)
        self.steps += 1
        if self.steps < 45 or not len(obs):
            return actions

        visible = (obs[..., 3] > 0).any(axis=(1, 2))
        wounded = obs[:, 6, 6, 2] <= self.heal_hp
        green_visible = (obs[..., 6] > 0).any(axis=(1, 2))
        search = (~visible & ~(wounded & green_visible) & (obs[:, 6, 6, 2] > 0))
        if not search.any():
            return actions

        score = np.where(self._blocked_moves(obs[search]), -np.inf, self._search_scores())
        actions[search] = np.where(np.isfinite(score).any(axis=1), score.argmax(axis=1), 6)
        return actions

    def _search_scores(self):
        # Return toward our original half, then alternate horizontal passes.
        elapsed = self.steps - 45
        horizontal = (elapsed // 24) % 2 * 2 - 1
        vertical = (elapsed // 48) % 2 * 2 - 1
        dx, dy = self.moves.T
        return horizontal * dx + .23 * vertical * dy


class TacticalHeuristicV7Policy(TacticalHeuristicV6Policy):
    """Search on both axes when opponents disperse after the opening fight."""

    def _search_scores(self):
        if self.steps < 75:
            return super()._search_scores()
        dx, dy = self.moves.T
        directions = (-dx, -dy, dx, dy)
        phase = ((self.steps - 75) // 20) % len(directions)
        return directions[phase] + .2 * directions[(phase + 1) % len(directions)]


class TacticalHeuristicV8Policy(TacticalHeuristicV7Policy):
    """Prefer supported advances and favorable terrain near visible opponents."""

    def __init__(self, seed=None, cover_retreat=False):
        super().__init__(seed)
        self.cover_retreat = cover_retreat

    def _movement_scores(self, obs, blocked, aim, danger_move, enemy_distance_sq):
        retreat, _ = super()._movement_scores(obs, blocked, aim, danger_move, enemy_distance_sq)
        direction = aim / np.sqrt(np.maximum(enemy_distance_sq[:, None], 1.))
        support = self._danger(self._healthy_allies(obs))[:, self.move_row, self.move_col]
        zones = obs[:, self.move_row, self.move_col, 5:7]
        terrain = .25 * zones[..., 1] - .15 * zones[..., 0]
        exposure = np.maximum(danger_move - 1. - .5 * support, 0.)
        score = direction + .12 * support + terrain - .15 * danger_move - .55 * exposure
        advance = np.where(blocked, -1e9, score)
        if self.cover_retreat:
            safer = danger_move < danger_move[:, 6:7]
            retreat = np.where(~blocked & safer,
                               -2. * danger_move - .4 * direction + .15 * support + terrain,
                               -1e9)
        return retreat, advance


class TacticalHeuristicV9Policy(TacticalHeuristicV7Policy):
    """Send wounded agents to nearby green cells when there is space to heal."""

    def __init__(self, seed=None):
        super().__init__(seed)
        self.move_dist_sq = ((self.dx[None] - self.moves[:, 0, None, None]) ** 2
                             + (self.dy[None] - self.moves[:, 1, None, None]) ** 2)
        self.near_green = self.move_dist_sq[6] <= 9.

    def act(self, obs):
        actions = super().act(obs)
        hp = obs[:, 6, 6, 2]
        on_green = obs[:, 6, 6, 6] > 0
        enemy = obs[..., 3] > 0
        target_nearby = ((obs[..., 6] > 0) & self.near_green).any(axis=(1, 2))
        can_disengage = ~enemy[:, 4:9, 4:9].any(axis=(1, 2))
        recovering = ((hp <= .60) | (on_green & (hp < .90))) & (hp > 0)
        candidates = recovering & target_nearby & can_disengage
        if not candidates.any():
            return actions

        local = obs[candidates]
        on_green = on_green[candidates]
        open_green = ((local[..., 6] > 0) & self.near_green
                      & ~(local[..., [0, 1, 3]] > 0).any(axis=-1))
        open_green[:, 6, 6] = on_green
        goal_distance = np.where(open_green[:, None], self.move_dist_sq, np.inf).min(axis=(2, 3))
        enemy_distance = np.where(enemy[candidates, None], self.move_dist_sq, np.inf).min(axis=(2, 3))
        legal = ~self._blocked_moves(local)
        legal[:, 6] = on_green
        progress = goal_distance < goal_distance[:, 6:7]
        progress[:, 6] = on_green
        safe = legal & (enemy_distance >= 9.) & progress & np.isfinite(goal_distance)
        move_cost = .01 * self.move_dist_sq[:, 6, 6]
        score = np.where(safe, -goal_distance - move_cost, -np.inf)
        actions[candidates] = np.where(safe.any(axis=1), score.argmax(axis=1), actions[candidates])
        return actions


class TacticalHeuristicV10Policy(TacticalHeuristicV9Policy):
    """Use nearby green cover during the opening approach to visible opponents."""

    def act(self, obs):
        actions = super().act(obs)
        if self.steps > 32:
            return actions

        enemy = obs[..., 3] > 0
        enemy_distance_sq = np.where(enemy, self.move_dist_sq[6], np.inf).min(axis=(1, 2))
        green = (obs[..., 6] > 0) & self.near_green
        opening = ((obs[:, 6, 6, 2] >= .70) & (actions < 13)
                   & (enemy_distance_sq >= 9.) & (enemy_distance_sq <= 36.)
                   & green.any(axis=(1, 2)))
        if not opening.any():
            return actions

        local = obs[opening]
        green = green[opening]
        allies = self._healthy_allies(local)
        support = self._danger(allies)[:, self.move_row, self.move_col]
        green_distance = np.sqrt(
            np.where(green[:, None], self.move_dist_sq, np.inf).min(axis=(2, 3)))
        enemy_distance = np.sqrt(
            np.where(enemy[opening, None], self.move_dist_sq, np.inf).min(axis=(2, 3)))
        legal = ~self._blocked_moves(local)
        legal[:, 6] = green_distance[:, 6] <= 1.
        gather = (legal & (support >= 2) & (green_distance <= 2.)
                  & (enemy_distance >= 2.) & (enemy_distance <= np.sqrt(enemy_distance_sq[opening, None]) + 1.))
        score = (-.55 * green_distance - .22 * enemy_distance + .15 * np.minimum(support, 4)
                 - .04 * np.sqrt(self.move_dist_sq[:, 6, 6]))
        preferred = np.where(gather, score, -np.inf)
        actions[opening] = np.where(gather.any(axis=1), preferred.argmax(axis=1), actions[opening])
        return actions


class TacticalHeuristicV11Policy(TacticalHeuristicV9Policy):
    """Withdraw from local focus fire when the current attack cannot finish."""

    def _within_withdrawal_window(self, hp, adjacent):
        return (hp > .20) & (hp <= np.minimum(.60, .20 * adjacent) + 1e-6)

    def act(self, obs):
        actions = super().act(obs)
        enemy = obs[..., 3] > 0
        target_hp = obs[:, self.atk_row, self.atk_col, 4]
        adjacent = enemy[:, self.atk_row, self.atk_col].sum(axis=1)
        chosen_target = np.clip(actions - 13, 0, 7)
        chosen_hp = target_hp[np.arange(len(obs)), chosen_target]
        hp = obs[:, 6, 6, 2]
        at_risk = ((actions >= 13) & (adjacent >= 2) & self._within_withdrawal_window(hp, adjacent)
                   & (chosen_hp > .20 + 1e-6))
        if not at_risk.any():
            return actions

        local = obs[at_risk]
        enemies = enemy[at_risk]
        danger = self._danger(enemies)[:, self.move_row, self.move_col]
        safe = (danger == 0) & ~self._blocked_moves(local)
        allies = self._danger(self._healthy_allies(local))[:, self.move_row, self.move_col]
        green = local[:, self.move_row, self.move_col, 6]
        distance = np.sqrt(
            np.where(enemies[:, None], self.move_dist_sq, np.inf).min(axis=(2, 3)))
        score = .30 * np.minimum(allies, 4.) + .40 * green + .18 * np.minimum(distance, 4.)
        preferred = np.where(safe, score, -np.inf)
        actions[at_risk] = np.where(safe.any(axis=1), preferred.argmax(axis=1), actions[at_risk])
        return actions


class TacticalHeuristicV12Policy(TacticalHeuristicV11Policy):
    """Start the withdrawal one hit earlier, while the unit can still move."""

    def _within_withdrawal_window(self, hp, adjacent):
        incoming = .20 * adjacent
        return (hp > incoming + 1e-6) & (hp <= incoming + .20 + 1e-6)


class TacticalHeuristicV13Policy(TacticalHeuristicV9Policy):
    """Spread finishing blows over reachable enemies with deterministic local reservations."""

    def __init__(self, seed=None, redirect=False):
        super().__init__(seed)
        self.redirect = redirect
        ally_y, ally_x = np.mgrid[4:9, 4:9]
        target_y, target_x = np.mgrid[3:10, 3:10]
        distance = np.maximum(abs(ally_y.ravel()[:, None] - target_y.ravel()),
                              abs(ally_x.ravel()[:, None] - target_x.ravel()))
        self.adjacent_cells = distance == 1
        self.focal_slot = 12
        self.target_actions = np.full(49, -1, dtype=np.int64)
        self.target_actions[(self.atk_row - 3)*7 + (self.atk_col - 3)] = np.arange(13, 21)

    def act(self, obs):
        actions = super().act(obs)
        hp = obs[:, self.atk_row, self.atk_col, 4]
        enemy = obs[:, self.atk_row, self.atk_col, 3] > 0
        weak = enemy & (hp <= .20 + 1e-6)
        chosen = np.clip(actions - 13, 0, 7)
        num_options = (enemy if self.redirect else weak).sum(axis=1)
        eligible = (actions >= 13) & weak[np.arange(len(obs)), chosen] & (num_options >= 2)
        if not eligible.any():
            return actions

        local = obs[eligible]
        nearby_allies = local[:, 4:9, 4:9]
        nearby_targets = local[:, 3:10, 3:10]
        allies = (nearby_allies[..., 1] > 0) & (nearby_allies[..., 2] > .20)
        allies[:, 2, 2] = True
        weak_targets = (nearby_targets[..., 3] > 0) & (nearby_targets[..., 4] <= .20 + 1e-6)
        choices = (self.adjacent_cells & allies.reshape(-1, 25, 1)
                   & weak_targets.reshape(-1, 1, 49))
        counts = choices.sum(axis=2)
        rarity = choices.sum(axis=1)
        # Units with only one finishing target get first choice.
        order = np.argsort(np.where(counts > 0, counts, 50), axis=1, kind="stable")
        rows = np.arange(len(local))
        claimed = np.zeros((len(local), 49), dtype=bool)
        assignment = np.full(len(local), -1, dtype=np.int64)
        for rank in range(int((counts > 0).sum(axis=1).max())):
            attacker = order[:, rank]
            options = choices[rows, attacker] & ~claimed
            target = np.where(options, rarity, 50).argmin(axis=1)
            matched = options[rows, target]
            claimed[rows[matched], target[matched]] = True
            focal = matched & (attacker == self.focal_slot)
            assignment[focal] = self.target_actions[target[focal]]
        if self.redirect:
            alternatives = enemy[eligible] & ~weak[eligible]
            alternative_action = 13 + np.where(alternatives, hp[eligible], np.inf).argmin(axis=1)
            assignment = np.where((assignment < 0) & alternatives.any(axis=1), alternative_action, assignment)
        actions[eligible] = np.where(assignment >= 13, assignment, actions[eligible])
        return actions


class HeuristicEnsemblePolicy(TacticalHeuristicV3Policy):
    """Vote over legal actions from the team's heuristic versions v2–v10."""

    member_names = ("v2", "v3", "v4", "v5", "v6", "v7",
                    "v8-advance", "v8-cover", "v9-recovery", "v10-opening")

    def __init__(self, seed=None, contextual=False):
        super().__init__(seed)
        self.contextual = contextual
        self.search_member = self.member_names.index("v7")
        self.recovery_member = self.member_names.index("v9-recovery")
        self.members = (
            TacticalHeuristicPolicy(seed), TacticalHeuristicV3Policy(seed),
            TacticalHeuristicV4Policy(seed), TacticalHeuristicV5Policy(seed, **HEURISTIC5_OPTIONS),
            TacticalHeuristicV6Policy(seed), TacticalHeuristicV7Policy(seed),
            TacticalHeuristicV8Policy(seed), TacticalHeuristicV8Policy(seed, cover_retreat=True),
            TacticalHeuristicV9Policy(seed), TacticalHeuristicV10Policy(seed),
        )

    def act(self, obs):
        if not len(obs):
            return np.zeros(0, dtype=np.int64)

        proposals = np.stack([policy.act(obs) for policy in self.members])
        v9 = proposals[self.recovery_member]
        agents = np.arange(len(obs))
        weights = np.ones(proposals.shape, dtype=np.float32)
        if self.contextual:
            # Retain all votes while giving the existing search and recovery rules more weight.
            in_contact = (obs[:, self.atk_row, self.atk_col, 3] > 0).any(axis=1)
            enemy_visible = (obs[..., 3] > 0).any(axis=(1, 2))
            near_green = (obs[:, 3:10, 3:10, 6] > 0).any(axis=(1, 2))
            recovery = (obs[:, 6, 6, 2] <= .75) & near_green & ~in_contact
            weights[self.search_member] += 1 + 3 * ~enemy_visible
            weights[self.recovery_member] += 2 + 5 * recovery

        votes = np.zeros((len(obs), 21), dtype=np.float32)
        np.add.at(votes, (agents[None], proposals), weights)
        votes[agents, v9] += .001
        blocked = self._blocked_moves(obs)
        blocked[:, 6] = False
        legal_targets = obs[:, self.atk_row, self.atk_col, 3] > 0
        allowed = np.concatenate((~blocked, legal_targets), axis=1)
        votes = np.where(allowed, votes, -np.inf)
        return np.where(votes.max(axis=1) > 0, votes.argmax(axis=1), 6)


class TorchPolicy(Policy):
    """Wraps any module obs (N,13,13,7) -> logits (N,21)."""

    def __init__(self, module, device=DEVICE, deterministic=False):
        self.m, self.device, self.det = module.to(device).eval(), device, deterministic

    @torch.no_grad()
    def act(self, obs):
        if len(obs) == 0:
            return np.zeros(0, dtype=np.int64)
        logits = self.m(torch.as_tensor(obs, dtype=torch.float32, device=self.device))
        if isinstance(logits, (tuple, list)):
            logits = logits[0]
        a = logits.argmax(-1) if self.det else torch.distributions.Categorical(logits=logits).sample()
        return a.cpu().numpy()


def load_policy(path, **kw) -> TorchPolicy:
    return TorchPolicy(torch.jit.load(path, map_location=DEVICE), **kw)


class OpponentSampler:
    """Training opponent: random, heuristic bot, newest self-play snapshot, or a league.

    Snapshots are produced from the policy being trained in THIS run only; no
    pretrained/baseline policy is ever used.
    """

    def __init__(self, seed, mode="random", pool_size=5, random_mix=0.2, budget_seconds=None):
        self.mode = mode
        self.rng = np.random.default_rng(seed + 900)
        self.random_policy = RandomPolicy(seed=seed + 901)
        self.heuristic_policy = HeuristicPolicy(seed=seed + 902)
        self.heuristic2_policy = TacticalHeuristicPolicy(seed=seed + 903)
        if mode == "heuristic3":
            self.heuristic3_policy = TacticalHeuristicV3Policy(seed=seed + 904)
        elif mode == "heuristic4":
            self.heuristic4_policy = TacticalHeuristicV4Policy(seed=seed + 905)
        elif mode == "heuristic5":
            self.heuristic5_policy = TacticalHeuristicV5Policy(seed=seed + 906, **HEURISTIC5_OPTIONS)
        self.last_kind = None
        if mode in ("league4", "league4_mix"):
            self.bots = [("h1", HeuristicPolicy(seed=seed + 910)),
                         ("h2", TacticalHeuristicPolicy(seed=seed + 911)),
                         ("h13", TacticalHeuristicV13Policy(redirect=True)),
                         ("rand", self.random_policy)]
            self.pfsp = {name: [0.0, 0.0] for name, _ in self.bots}
        self.pool = []
        self.pool_size = max(1, int(pool_size))
        self.random_mix = float(random_mix)
        if mode == "heuristic13_curriculum":
            if budget_seconds is None or budget_seconds <= 0:
                raise ValueError("The heuristic13 curriculum requires a positive training budget.")
            self.curriculum_start = time.monotonic()
            self.curriculum_seconds = budget_seconds

    def record(self, kind, win):
        """PFSP bookkeeping: win-rate per scripted opponent."""
        if getattr(self, "pfsp", None) is not None and kind in self.pfsp:
            self.pfsp[kind][0] += float(win)
            self.pfsp[kind][1] += 1.0

    def add(self, policy):
        self.pool.append(policy)
        if len(self.pool) > self.pool_size:
            self.pool.pop(0)

    def __call__(self):
        if self.mode == "random" or (not self.pool and self.mode in ("selfplay", "league")):
            return self.random_policy
        if self.mode == "heuristic":
            return self.heuristic_policy
        if self.mode == "heuristic_mix":
            return (self.heuristic_policy if self.rng.random() >= self.random_mix
                    else self.random_policy)
        if self.mode == "heuristic2":
            return self.heuristic2_policy
        if self.mode == "heuristic2_mix":
            return (self.heuristic2_policy if self.rng.random() >= self.random_mix
                    else self.random_policy)
        if self.mode == "heuristic3":
            return self.heuristic3_policy
        if self.mode == "heuristic4":
            return self.heuristic4_policy
        if self.mode == "heuristic5":
            return self.heuristic5_policy
        if self.mode == "heuristic6":
            return TacticalHeuristicV6Policy()
        if self.mode == "heuristic7":
            return TacticalHeuristicV7Policy()
        if self.mode == "heuristic13":
            return TacticalHeuristicV13Policy(redirect=True)
        if self.mode == "heuristic13_curriculum":
            fraction = (time.monotonic() - self.curriculum_start) / self.curriculum_seconds
            probability = .15 if fraction < .2 else .35 if fraction < .6 else .65
            if self.rng.random() < probability:
                return TacticalHeuristicV13Policy(redirect=True)
            return self.random_policy
        if self.mode in ("league4", "league4_mix"):
            names = [n for n, _ in self.bots]
            weights = []
            for n in names:
                wins, games = self.pfsp[n]
                rate = wins / games if games else 0.5
                weights.append((1.0 - rate + 0.15) ** 2)
            thresh = self.rng.random() * sum(weights)
            acc = 0.0
            for (n, pol), wt in zip(self.bots, weights):
                acc += wt
                if thresh <= acc:
                    self.last_kind = n
                    return pol
            self.last_kind = names[-1]
            return self.bots[-1][1]
        if self.mode == "selfplay":
            return self.pool[-1]
        if self.mode == "league":
            if self.rng.random() < self.random_mix:
                return self.random_policy
            return self.pool[int(self.rng.integers(0, len(self.pool)))]
        raise ValueError(f"unknown OPPONENT_MODE {self.mode!r}")


def team_names(env, team):
    return [a for a in env.possible_agents if a.startswith(team)]


def stack_obs(obs_dict, names, live, shape=(13, 13, 7)):
    # dict -> (N, 13, 13, 7) array + alive mask over a fixed list of agent slots
    x = np.zeros((len(names),) + shape, dtype=np.float32)
    m = np.zeros(len(names), dtype=np.float32)
    for i, n in enumerate(names):
        if n in live:
            x[i] = obs_dict[n]; m[i] = 1.0
    return x, m


def downsample_state(state):
    """(45,45,7) -> (9,9,7) by mean pooling non-overlapping 5x5 blocks."""
    return np.asarray(state, dtype=np.float32).reshape(9, 5, 9, 5, 7).mean(axis=(1, 3))


def shaping_phi_batch(x, kind):
    """Potential for optional reward shaping over a batch of local observations.

    Channels: 1 = ally presence, 3 = enemy presence, 5 = enemy HP (0..1).
    """
    ally, enemy, ehp = x[..., 1], x[..., 3], x[..., 5]
    if kind == "enemy_hp":
        return -ehp.sum(axis=(1, 2))
    if kind == "adv":
        return ally.sum(axis=(1, 2)) - enemy.sum(axis=(1, 2))
    if kind == "focus":
        masked = np.where(enemy > 0, ehp, np.inf)
        low = masked.min(axis=(1, 2))
        return -np.where(np.isfinite(low), low, 0.0)
    raise ValueError(kind)


def shaping_phi_one(obs, kind):
    """Same potential for a single (13,13,7) observation."""
    ally, enemy, ehp = obs[..., 1], obs[..., 3], obs[..., 5]
    if kind == "enemy_hp":
        return float(-ehp.sum())
    if kind == "adv":
        return float(ally.sum() - enemy.sum())
    if kind == "focus":
        masked = np.where(enemy > 0, ehp, np.inf)
        low = masked.min() if masked.size else np.inf
        return float(-low) if np.isfinite(low) else 0.0
    raise ValueError(kind)


EVAL_SEED = 2026_12_16


def run_episode(env, red_policy, blue_policy, seed, record=False, on_step=None):
    obs, _ = env.reset(seed=seed)
    R, B = team_names(env, "red"), team_names(env, "blue")
    frames = [bz.render_state(env.state(), cell=6)] if record else None
    while env.agents:
        live = set(env.agents)
        xr, mr = stack_obs(obs, R, live); xb, mb = stack_obs(obs, B, live)
        ar, ab = red_policy.act(xr), blue_policy.act(xb)
        actions = {n: int(a) for n, a, m in zip(R, ar, mr) if m}
        actions.update({n: int(a) for n, a, m in zip(B, ab, mb) if m})
        obs, *_ = env.step(actions)
        if on_step is not None:
            on_step(env)
        if record:
            frames.append(bz.render_state(env.state(), cell=6))
    return env.get_stats(), frames


def evaluate(red_policy, blue_policy, setting, n_episodes=20, seed=EVAL_SEED, max_cycles=500):
    env = bz.parallel_env(setting, max_cycles=max_cycles)
    eps = [run_episode(env, red_policy, blue_policy, seed + k)[0] for k in range(n_episodes)]
    n_red, n_blue = eps[0]["n_red"], eps[0]["n_blue"]
    kills = sum(e["red_kills"] for e in eps); deaths = sum(e["red_deaths"] for e in eps)
    return dict(
        setting=setting, episodes=n_episodes,
        win=np.mean([e["winner"] == "red" for e in eps]),
        draw=np.mean([e["winner"] == "draw" for e in eps]),
        loss=np.mean([e["winner"] == "blue" for e in eps]),
        kill_pct=100 * kills / (n_blue * n_episodes),
        death_pct=100 * deaths / (n_red * n_episodes),
        kd_ratio=kills / max(1, deaths),
        mean_len=np.mean([e["frames"] for e in eps]),
    )


def fmt(r):
    return (f"[{r['setting']}] win {100*r['win']:5.1f}% | draw {100*r['draw']:5.1f}% | "
            f"loss {100*r['loss']:5.1f}% | kill {r['kill_pct']:5.1f}% | death {r['death_pct']:5.1f}% | "
            f"K/D {r['kd_ratio']:.2f} | len {r['mean_len']:.0f}")


def to_jsonable(v):
    if isinstance(v, dict):
        return {k: to_jsonable(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return [to_jsonable(x) for x in v]
    if isinstance(v, np.generic):
        return v.item()
    return v
