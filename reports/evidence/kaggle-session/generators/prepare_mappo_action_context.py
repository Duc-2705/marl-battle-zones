"""Build the full-budget MAPPO experiment with per-action actor features."""
import ast
from hashlib import sha256
import json

from prepare_mappo_easy_heuristic_only import verified_notebook
from prepare_mappo_heuristic_mix import DEST, replace_once
from prepare_mappo_survival import CHECKPOINT_HOOK, JOB as SURVIVAL_JOB


JOB = DEST.parent / "action-context-seed0"
KERNEL = "truonghoangeee/bz-mappo-action-context-seed-0"

ACTOR = '''class CombatActor(Actor):
    """Add a shared score from the observation at each action destination."""

    def __init__(self):
        super().__init__()
        self.close_head = nn.Linear(3 * 3 * 7, 21, bias=False)
        self.context = nn.Linear(128, 16)
        self.action_score = nn.Sequential(nn.Linear(29, 32), nn.Tanh(), nn.Linear(32, 1))
        nn.init.orthogonal_(self.close_head.weight, 0.01)
        nn.init.orthogonal_(self.action_score[-1].weight, 0.01)
        nn.init.zeros_(self.action_score[-1].bias)
        dy, dx = torch.tensor(ACTION_OFFSETS).T
        self.register_buffer('action_cells', (dy + 6) * 13 + dx + 6)
        is_attack = torch.arange(21).ge(13).float()
        self.register_buffer('action_geometry', torch.stack((dy / 2, dx / 2, is_attack), dim=-1))

    def forward(self, obs):
        encoded = self.encoder(obs)
        local = obs.flatten(1, 2).index_select(1, self.action_cells)
        nearby = F.avg_pool2d(obs[..., [1, 3]].permute(0, 3, 1, 2), 3, stride=1, padding=1)
        nearby = nearby.flatten(2).index_select(2, self.action_cells).transpose(1, 2)
        hp = obs[:, 6:7, 6, 2:3].expand(-1, 21, -1)
        geometry = self.action_geometry.expand(obs.size(0), -1, -1)
        context = self.context(encoded).tanh().unsqueeze(1).expand(-1, 21, -1)
        action_features = torch.cat((local, nearby, hp, geometry, context), dim=-1)
        correction = self.action_score(action_features).squeeze(-1)
        close = obs[:, 5:8, 5:8, :].flatten(1)
        logits = self.head(encoded) + self.close_head(close) + correction
        attacks = logits[:, 13:].masked_fill(local[:, 13:, 3] <= 0, -1e9)
        return torch.cat((logits[:, :13], attacks), dim=1)


'''

CHECKPOINTS = '''            for minute in cfg['checkpoint_minutes']:
                now = time.monotonic()
                if minute not in checkpoints and start + minute*60 <= now < deadline:
                    with torch.random.fork_rng(devices=[]):
                        export_policy(actor, OUT / f'mappo_{setting}_{minute}m.pt', device)
                    checkpoints[minute] = steps
                    print('checkpoint', setting, minute, 'minutes', steps, 'steps', flush=True)
'''


def prepare():
    notebook = verified_notebook(SURVIVAL_JOB)
    cells = notebook["cells"]
    training, run = ("".join(cells[i]["source"]) for i in (5, 7))
    original_hash = sha256(training.encode()).hexdigest()
    # The engine source declares offsets as (dx, dy), and observations index (dy, dx).
    offset_import = '''from battle_zones.env import MOVE_OFFSETS, ATTACK_OFFSETS

ACTION_OFFSETS = [(dy, dx) for dx, dy in MOVE_OFFSETS + ATTACK_OFFSETS]
assert tuple((dy + 6) * 13 + dx + 6 for dy, dx in ACTION_OFFSETS[13:]) == ATTACK_CELLS


'''
    at = training.index("class CombatActor(")
    end = training.index("def proximity_potential", at)
    training = training[:at] + offset_import + ACTOR + training[end:]
    training = replace_once(training, "        checkpoint_saved = False\n", "")
    training = replace_once(training, CHECKPOINT_HOOK, CHECKPOINTS)
    training = replace_once(training, "        if updates == 0:\n",
                            "        assert set(checkpoints) == set(cfg['checkpoint_minutes']), checkpoints\n"
                            "        if updates == 0:\n")
    run = replace_once(run, original_hash, sha256(training.encode()).hexdigest())
    run = replace_once(run, "CFG = dict(train_minutes=25.,",
                       "SETTINGS = {'easy': dict(train_minutes=30., survival_coef=0.),\n"
                       "            'hard': dict(train_minutes=29., survival_coef=2.)}\n"
                       "CFG = dict(")
    run = replace_once(run, "dict( max_cycles", "dict(max_cycles")
    run = replace_once(run, "survival_coef=2.0, checkpoint_minutes=20,", "checkpoint_minutes=[20, 25],")
    run = replace_once(run, "mappo_survival_seed0", "mappo_action_context_seed0")
    run = replace_once(run, "heuristic7_random_survival_v1", "heuristic7_random_action_context_v1")
    run = replace_once(run, "config=CFG, gpu=", "config=CFG, setting_configs=SETTINGS, gpu=")
    run = replace_once(run, "train('mappo', setting, CFG, TRAIN_SEED, DEVICE, bz,",
                       "train('mappo', setting, dict(CFG, **SETTINGS[setting]), TRAIN_SEED, DEVICE, bz,")
    run = replace_once(run, "manifest['paired_seed'] = 20261816", "manifest['paired_seed'] = 20262216")
    control = json.loads(
        (DEST / "submission.json").read_bytes()
    )
    survival_submission = json.loads((SURVIVAL_JOB / "submission.json").read_bytes())
    survival_manifest_path = SURVIVAL_JOB.parents[2] / "outputs/mappo_survival/combat-seed0/mappo_survival_seed0/manifest.json"
    survival = json.loads(survival_manifest_path.read_bytes())
    assert survival["complete"] and survival["source_sha256"] == original_hash
    hard_hash = survival["checkpoint_sha256"]["mappo_hard_20m.pt"]
    run = replace_once(run, "import hashlib\n", f"HARD_CONTROL_SHA256 = {hard_hash!r}\nimport hashlib\n")
    run = replace_once(run, "    filename = f'mappo_{setting}.pt'\n    expected = CONTROL_WEIGHTS[filename]",
                       "    filename = 'mappo_hard_20m.pt' if setting == 'hard' else 'mappo_easy.pt'\n"
                       "    expected = HARD_CONTROL_SHA256 if setting == 'hard' else CONTROL_WEIGHTS[filename]")
    run = replace_once(run, "                paired_control_checkpoint_sha256=CONTROL_WEIGHTS,",
                       "                paired_control_checkpoint_sha256={\n"
                       "                    'mappo_easy.pt': CONTROL_WEIGHTS['mappo_easy.pt'],\n"
                       "                    'mappo_hard_20m.pt': HARD_CONTROL_SHA256},")
    run = replace_once(run, """    models = {'control': reference_policy(trained), 'survival25': policies[trained]}
    intermediate = OUT / f'mappo_{trained}_{CFG["checkpoint_minutes"]}m.pt'
    if intermediate.is_file():
        models['survival20'] = load_policy(str(intermediate), device=DEVICE)
""", """    models = {'control': reference_policy(trained), 'final': policies[trained]}
    for minute in CFG['checkpoint_minutes']:
        intermediate = OUT / f'mappo_{trained}_{minute}m.pt'
        models[f'minute{minute}'] = load_policy(str(intermediate), device=DEVICE)
""")
    cells[0]["source"] = [
        "# MAPPO with explicit action features\n",
        "Train both actors from scratch on Kaggle. Easy runs 30 minutes and Hard runs 29 minutes.\n",
        "Use the Random and in-house heuristic v7 schedule. Apply survival shaping on Hard.\n",
        "The shared action head sees target or destination features and nearby team counts.\n",
        "Evaluate staff and the previous team checkpoints after training.\n",
    ]
    for index, body in ((5, training), (7, run)):
        cells[index]["source"] = body.splitlines(keepends=True)
    for cell in cells:
        if cell["cell_type"] == "code":
            ast.parse("".join(cell["source"]))
    metadata = json.loads((SURVIVAL_JOB / "kernel-metadata.json").read_bytes())
    metadata.update(id=KERNEL, title="BZ MAPPO action context seed 0",
                    kernel_sources=[control["kernel"], survival_submission["kernel"]])
    JOB.mkdir(parents=True, exist_ok=True)
    (JOB / "experiment.ipynb").write_text(json.dumps(notebook, ensure_ascii=False, indent=1), encoding="utf-8")
    (JOB / "kernel-metadata.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")


if __name__ == "__main__":
    prepare()
