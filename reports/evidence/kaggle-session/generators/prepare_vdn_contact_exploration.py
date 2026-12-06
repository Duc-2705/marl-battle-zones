"""Build a VDN comparison that fixes exploration under the attack mask."""
import ast
from hashlib import sha256
import json
from pathlib import Path

from prepare_mappo_heuristic_mix import replace_once

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent / "marl-battle-zones-workflow"
CONTROL = REPO / "experiments/vdn_combat/A_value_based.ipynb"
JOB = ROOT / "jobs/vdn_contact_exploration/combat-seed0"

EXPLORE = '''def exploratory_actions(obs, attack_probability):
    """Choose legal attacks and favor them when an opponent is in reach."""
    targets = obs.reshape(-1, 169, 7)[:, ATTACK_CELLS, 3] > 0
    prefer_attack = targets.any(axis=1) & (np.random.random(len(obs)) < attack_probability)
    legal = np.concatenate((np.broadcast_to(~prefer_attack[:, None], (len(obs), 13)),
                            targets), axis=1)
    scores = np.random.random(legal.shape)
    return np.where(legal, scores, -1).argmax(axis=1), targets.any(axis=1)


'''

VERIFY_ENGINE = '''assert torch.cuda.is_available(), 'Select a Kaggle GPU before training'
probe = bz.parallel_env('easy', max_cycles=1)
try:
    probe.reset(seed=TRAIN_SEEDS['easy'])
    expected = np.full((13, 13), -1, dtype=np.int32)
    expected.ravel()[list(ATTACK_CELLS)] = np.arange(len(ATTACK_CELLS))
    for handle in probe.handles:
        start, mapping = probe.env.get_view2attack(handle)
        assert start == 13 and np.array_equal(mapping, expected)
finally:
    probe.close()
print('Battle-Zones attack indices verified', flush=True)

'''


def prepare():
    path = REPO / "notebooks/A_value_based.ipynb"
    control_path = CONTROL if CONTROL.is_file() else next(
        (REPO / "experiments/vdn_combat").glob("*.ipynb"))
    notebook = json.loads(path.read_text(encoding="utf-8"))
    control = json.loads(control_path.read_text(encoding="utf-8"))
    cells = notebook["cells"]
    control_exp = next(line for cell in control["cells"] for line in "".join(cell["source"]).splitlines()
                       if line.startswith("EXP = "))
    config = ast.literal_eval(control_exp.split("=", 1)[1].strip())
    assert config["VALUE_ALGO"] == "vdn" and config["ACTION_MASK"] and config["OPPONENT_MODE"] == "random"
    assert not config["BASE_MIX_PROB"] and not config["INIT_FROM_BASE"] and not config["BASE_KL_COEF"]
    config["EXPLORE_ATTACK_PROB"] = .65
    config_src = "".join(cells[8]["source"])
    original = next(line for line in config_src.splitlines() if line.startswith("EXP = "))
    config_src = replace_once(config_src, original, "EXP = " + repr(config))
    start = config_src.index("base_policy = (load_policy")
    stop = config_src.index("# Use the same value", start)
    staff_load = config_src[start:stop].rstrip()
    config_src = config_src[:start] + "base_policy = None\n\n" + config_src[stop:]

    training = "".join(cells[12]["source"])
    training = replace_once(training, "def train_one_setting(", EXPLORE + "def train_one_setting(")
    training = replace_once(training, "    last_loss = float('nan')",
                            "    last_loss = float('nan')\n"
                            "    contacts = attacks_in_contact = 0")
    training = replace_once(training, "        rng_a = np.random.randint(bz.N_ACTIONS, size=N)",
                            "        rng_a, in_range = exploratory_actions(x, EXP['EXPLORE_ATTACK_PROB'])")
    training = replace_once(training, "        ab = opponent.act(xb)",
                            "        in_range &= m.astype(bool)\n"
                            "        contacts += int(in_range.sum())\n"
                            "        attacks_in_contact += int(((act >= 13) & in_range).sum())\n"
                            "        ab = opponent.act(xb)")
    training = replace_once(training, "                     episodes=len(episodes), epsilon=eps, loss=last_loss, updates=updates,",
                            "                     episodes=len(episodes), epsilon=eps, loss=last_loss, updates=updates,\n"
                            "                     contacts=contacts, attacks_in_contact=attacks_in_contact,\n"
                            "                     recent_kills=float(np.mean([e['red_kills'] for e in recent])) if recent else None,")
    training = replace_once(training, "f'win10={h[\"win\"]:.2f} death10={h[\"death_pct\"]:.1f}% loss={last_loss:.4f}')",
                            "f'win10={h[\"win\"]:.2f} death10={h[\"death_pct\"]:.1f}% '\n"
                            "                  f'kills10={h[\"recent_kills\"]} attacks_in_contact={attacks_in_contact}/{contacts} '\n"
                            "                  f'loss={last_loss:.4f}', flush=True)")
    run = VERIFY_ENGINE + "".join(cells[14]["source"])
    evaluation = "import hashlib\n\n" + staff_load + "\n\n" + "".join(cells[18]["source"])
    evaluation = replace_once(evaluation, "    settings=['easy', 'hard'], rows=rows)",
                              f"    training_source_sha256={sha256(training.encode()).hexdigest()!r},\n"
                              f"    reference_notebook_sha256={sha256(control_path.read_bytes()).hexdigest()!r},\n"
                              "    staff_sha256=hashlib.sha256(Path(BASE_POLICY_PATH).read_bytes()).hexdigest() if base_policy else None,\n"
                              "    checkpoint_sha256={name: hashlib.sha256(Path(OUT_DIR, name).read_bytes()).hexdigest()\n"
                              "                       for name in ('vdn_easy.pt', 'vdn_hard.pt')},\n"
                              "    gpu=torch.cuda.get_device_name(0), settings=['easy', 'hard'], rows=rows)")
    evaluation += """
for setting, history in [('easy', easy_history), ('hard', hard_history)]:
    Path(OUT_DIR, f'{setting}_history.json').write_text(json.dumps(to_jsonable(history), indent=2))
"""
    cells[0]["source"] = [
        "# VDN combat with contact-aware exploration\n",
        "Use the Random-only VDN combat control configuration and correct exploration under the attack mask.\n",
        "The staff checkpoint is loaded after training for evaluation.\n",
    ]
    for index, source in ((8, config_src), (12, training), (14, run), (18, evaluation)):
        cells[index]["source"] = source.splitlines(keepends=True)
    for cell in cells:
        if cell["cell_type"] == "code":
            ast.parse("".join(cell["source"]))
    metadata = json.loads((control_path.parent / "kernel-metadata.json").read_text(encoding="utf-8"))
    metadata.update(id="truonghoangeee/bz-vdn-contact-exploration-seed-0",
                    title="BZ VDN contact exploration seed 0",
                    code_file="experiment.ipynb", kernel_sources=[])
    JOB.mkdir(parents=True, exist_ok=True)
    (JOB / "experiment.ipynb").write_text(json.dumps(notebook, ensure_ascii=False, indent=1), encoding="utf-8")
    (JOB / "kernel-metadata.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    print(JOB)


if __name__ == "__main__":
    prepare()
