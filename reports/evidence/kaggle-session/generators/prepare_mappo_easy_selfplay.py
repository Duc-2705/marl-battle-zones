"""Prepare the Easy-only MAPPO self-play ablation for Kaggle."""
import ast
from hashlib import sha256
import json
from pathlib import Path

from prepare_mappo_heuristic_mix import DEST, replace_once
from prepare_mappo_survival import CHECKPOINT_HOOK, PAIRED_EVAL, REF

JOB = DEST.parent / "easy-selfplay-seed0"

SNAPSHOT_POLICY = '''class SnapshotOpponent:
    def __init__(self, actor, generator):
        self.actor = copy.deepcopy(actor).cpu().eval()
        self.generator = generator

    @torch.no_grad()
    def act(self, obs):
        logits = self.actor(torch.as_tensor(obs, dtype=torch.float32))
        return torch.multinomial(logits.softmax(dim=-1), 1,
                                 generator=self.generator).squeeze(-1).numpy()


'''

CHOOSE = '''    def capture_snapshot(self, actor):
        if self.next_snapshot is not None and time.monotonic() >= self.next_snapshot:
            self.snapshots.append(SnapshotOpponent(actor, self.snapshot_rng))
            self.next_snapshot = next(self.snapshot_times, None)

    def choose(self):
        fraction = (time.monotonic() - self.start) / (self.deadline - self.start)
        v7, snapshot = next(((v7, snapshot) for end, v7, snapshot in self.schedule if fraction < end),
                            tuple(self.schedule[-1][1:]))
        draw = self.rng.random()
        if self.snapshots and draw < snapshot:
            self.name = 'selfplay'
            slot = self.snapshot_select_rng.integers(len(self.snapshots))
            self.policy = self.snapshots[slot]
        elif draw < v7 + snapshot:
            self.name, self.policy = 'heuristic7', TacticalHeuristicV7Policy()
        else:
            self.name, self.policy = 'random', self.random
'''


def prepare():
    control = json.loads((REF / "manifest.json").read_text(encoding="utf-8"))
    submission = json.loads((DEST / "submission.json").read_text(encoding="utf-8"))
    control_nb = DEST / "experiment.ipynb"
    assert control["complete"] and sha256(control_nb.read_bytes()).hexdigest() == submission["source_hash"]
    nb = json.loads(control_nb.read_text(encoding="utf-8"))
    cells = nb["cells"]
    training, opponent, run = ("".join(cells[index]["source"]) for index in (5, 6, 7))
    training = replace_once(training, "cfg['heuristic_schedule'])",
                            "cfg['heuristic_schedule'], cfg['snapshot_minutes'])")
    training = replace_once(training, "        replay = deque(maxlen=cfg['replay_steps'])",
                            "        replay = deque(maxlen=cfg['replay_steps'])\n"
                            "        checkpoints = {}\n"
                            "        checkpoint_saved = False")
    training = replace_once(training, "        if updates == 0:",
                            "            opponent.capture_snapshot(actor)\n"
                            + CHECKPOINT_HOOK + "        if updates == 0:")
    training = replace_once(training, "opponents=getattr(opponent, 'stats', None))",
                            "opponents=getattr(opponent, 'stats', None), checkpoints=checkpoints)")
    opponent = replace_once(opponent, "class CurriculumOpponent:", SNAPSHOT_POLICY + "class CurriculumOpponent:")
    opponent = replace_once(opponent, "def __init__(self, seed, start, deadline, schedule):",
                            "def __init__(self, seed, start, deadline, schedule, snapshot_minutes):")
    opponent = replace_once(opponent, "        self.stats = {name:",
                            "        self.snapshots = []\n"
                            "        self.snapshot_times = iter(start + minute * 60 for minute in snapshot_minutes)\n"
                            "        self.next_snapshot = next(self.snapshot_times, None)\n"
                            "        self.snapshot_rng = torch.Generator(device='cpu').manual_seed(seed + 902)\n"
                            "        self.snapshot_select_rng = np.random.default_rng(seed + 903)\n"
                            "        self.stats = {name:")
    opponent = replace_once(opponent, "for name in ('random', 'heuristic7')}",
                            "for name in ('random', 'heuristic7', 'selfplay')}")
    choose = opponent[opponent.index("    def choose(self):"):opponent.index("    def act(self, obs):", opponent.index("    def choose(self):"))]
    opponent = replace_once(opponent, choose.rstrip(), CHOOSE.rstrip())

    run = replace_once(run, f"SOURCE_HASH = {control['source_sha256']!r}",
                       f"SOURCE_HASH = {sha256(training.encode()).hexdigest()!r}\n"
                       f"MIX_CONTROL_SOURCE_HASH = {control['source_sha256']!r}\n"
                       f"OPPONENT_CODE_HASH = {sha256(opponent.encode()).hexdigest()!r}\n"
                       f"CONTROL_WEIGHTS = {control['checkpoint_sha256']!r}")
    run = replace_once(run, "heuristic_schedule=[[0.2, 0.15], [0.6, 0.35], [1.0, 0.65]],",
                       "heuristic_schedule=[[0.2, 0.15, 0.0], [0.6, 0.35, 0.0], [1.0, 0.45, 0.20]],\n"
                       "           snapshot_minutes=[10, 15, 20], checkpoint_minutes=20,")
    run = replace_once(run, "DEVICE = torch.device('cuda')", "DEVICE = torch.device('cuda')\ntorch.set_num_threads(2)")
    run = replace_once(run, "for setting in ('easy', 'hard'):", "for setting in ('easy',):")
    run = replace_once(run, "/kaggle/working/mappo_heuristic7_random_seed0", "/kaggle/working/mappo_easy_selfplay_seed0")
    run = replace_once(run, "heuristic7_random_combat_v1", "heuristic7_random_selfplay_easy_v1")
    run = replace_once(run, "source_sha256=SOURCE_HASH,",
                       "source_sha256=SOURCE_HASH,\n                opponent_code_sha256=OPPONENT_CODE_HASH,\n"
                       "                mixed_control_source_sha256=MIX_CONTROL_SOURCE_HASH,\n"
                       "                paired_control_checkpoint_sha256=CONTROL_WEIGHTS,")
    run = replace_once(run, "for setting in ('easy', 'hard')}", "for setting in ('easy',)}")
    run = replace_once(run, "[('easy','easy',20), ('hard','hard',50), ('easy','hard',50)]",
                       "[('easy','easy',20), ('easy','hard',50)]")
    paired = PAIRED_EVAL.replace("20261816", "20261916").replace(
        "                   ('hard_to_hard', 'hard', 'hard', 25),\n", "").replace(
        "survival25", "selfplay25").replace("survival20", "selfplay20")
    run = replace_once(run, "manifest['complete'] = True\nwrite_json('manifest.json', manifest)", paired.rstrip())
    for index, body in ((5, training), (6, opponent), (7, run)):
        cells[index]["source"] = body.splitlines(keepends=True)
    cells[0]["source"] = [
        "# MAPPO Easy with late self-play\n",
        "The 25-minute Easy run uses its own snapshots during the final phase.\n",
        "Train with Random and heuristic v7 as before. Evaluate after training.\n",
    ]
    for cell in cells:
        if cell["cell_type"] == "code":
            ast.parse("".join(cell["source"]))
    metadata = json.loads((DEST / "kernel-metadata.json").read_text(encoding="utf-8"))
    metadata.update(id="truonghoangeee/bz-mappo-easy-selfplay-seed-0",
                    title="BZ MAPPO Easy Selfplay seed 0", kernel_sources=[submission["kernel"]])
    JOB.mkdir(parents=True, exist_ok=True)
    (JOB / "experiment.ipynb").write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding="utf-8")
    (JOB / "kernel-metadata.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    print(JOB)


if __name__ == "__main__":
    prepare()
