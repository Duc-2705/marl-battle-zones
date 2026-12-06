"""Build the Kaggle continuation of the recorded MAPPO Easy actor."""
import ast
from hashlib import sha256
import json

from prepare_mappo_easy_heuristic_only import verified_notebook
from prepare_mappo_easy_late_survival import JOB as LATE_SURVIVAL_JOB
from prepare_mappo_heuristic_mix import DEST, replace_once
from prepare_mappo_survival import REF, SURVIVAL_REWARD


JOB = DEST.parent / "easy-finetune-seed0"
KERNEL = "truonghoangeee/bz-mappo-easy-balanced-finetune"
TRAIN = '''def train(algorithm, setting, cfg, seed, device, bz, seed_everything,
          RandomPolicy, team_names, stack_obs, initialization_path):
    assert algorithm == 'mappo' and setting == 'easy'
    assert cfg['training_opponent'] == 'heuristic7_random'
    seed_everything(seed)
    start = time.monotonic()
    deadline = start + cfg['train_minutes'] * 60
    env = bz.parallel_env(setting, max_cycles=cfg['max_cycles'], seed=seed, **cfg['reward_args'])
    try:
        teams = {side: team_names(env, side) for side in ('red', 'blue')}
        obs, _ = env.reset(seed=seed)
        initial = torch.jit.load(str(initialization_path), map_location=device).eval()
        actor = CombatActor().to(device)
        actor.load_state_dict(initial.state_dict(), strict=True)
        first_obs, _ = stack_obs(obs, teams['red'], set(env.agents))
        first_obs = torch.as_tensor(first_obs, device=device)
        with torch.no_grad():
            torch.testing.assert_close(actor(first_obs), initial(first_obs))
        del initial

        critic = Critic(algorithm, len(teams['red'])).to(device)
        actor_opt = torch.optim.Adam(actor.parameters(), lr=0., eps=1e-5)
        critic_opt = torch.optim.Adam(critic.parameters(), lr=cfg['critic_lr'], eps=1e-5)
        opponent = CurriculumOpponent(seed+1, start, deadline, cfg['heuristic_schedule'])
        checkpoints, side_episodes = {}, {'red': 0, 'blue': 0}
        history, steps, updates = [], 0, 0
        learner = 'red'
        while time.monotonic() < deadline:
            elapsed = time.monotonic() - start
            actor_opt.param_groups[0]['lr'] = cfg['lr'] if elapsed >= cfg['critic_warmup_seconds'] else 0.
            data, obs, episodes, learner = collect(
                env, actor, critic, obs, teams, learner, opponent, cfg, device, deadline, stack_obs,
            )
            if data is None:
                break
            steps += len(data['obs'])
            for episode in episodes:
                side_episodes[episode['learning_side']] += 1
            metrics = update_on_policy(actor, critic, data, actor_opt, critic_opt, algorithm, cfg, deadline)
            if metrics is not None:
                updates += 1
                row = dict(minutes=(time.monotonic()-start)/60, env_steps=steps, updates=updates,
                           actor_lr=actor_opt.param_groups[0]['lr'], side_episodes=dict(side_episodes), **metrics)
                history.append(row)
                if updates == 1 or updates % 25 == 0:
                    print(algorithm, setting, row, flush=True)
            for minute in cfg['checkpoint_minutes']:
                now = time.monotonic()
                if minute not in checkpoints and start + minute*60 <= now < deadline:
                    with torch.random.fork_rng(devices=[]):
                        export_policy(actor, OUT / f'mappo_easy_{minute}m.pt', device)
                    checkpoints[minute] = steps
                    print('checkpoint', setting, minute, 'minutes', steps, 'steps', flush=True)
        assert updates and set(checkpoints) == set(cfg['checkpoint_minutes'])
        assert all(side_episodes.values())
        return actor, history, dict(train_seconds=time.monotonic()-start, env_steps=steps, updates=updates,
                                    side_episodes=side_episodes, opponents=opponent.stats, checkpoints=checkpoints)
    finally:
        env.close()


'''


def prepare():
    notebook = verified_notebook(LATE_SURVIVAL_JOB)
    cells = notebook["cells"]
    training, run = ("".join(cells[i]["source"]) for i in (5, 7))
    old_hash = sha256(training.encode()).hexdigest()
    training = replace_once(training, SURVIVAL_REWARD, "")
    training = replace_once(training, """def collect(env, actor, critic, obs, names, blue_names, opponent, cfg, device,
            deadline, stack_obs, q_mode=False, survival_coef=0.):""",
                            """def collect(env, actor, critic, obs, teams, learner, opponent, cfg, device,
            deadline, stack_obs):""")
    training = replace_once(training, """        x, mask = stack_obs(obs, names, live)
        xb, mb = stack_obs(obs, blue_names, live)
        state = env.state().copy()
""", """        other = 'blue' if learner == 'red' else 'red'
        names, opponent_names = teams[learner], teams[other]
        x, mask = stack_obs(obs, names, live)
        opponent_obs, opponent_mask = stack_obs(obs, opponent_names, live)
        state = env.state(team=learner).copy()
""")
    training = replace_once(training, "blue_action = opponent.act(xb)", "opponent_actions = opponent.act(opponent_obs)")
    training = replace_once(training, "zip(blue_names, blue_action, mb)", "zip(opponent_names, opponent_actions, opponent_mask)")
    training = replace_once(training, "ns = env.state().copy()", "ns = env.state(team=learner).copy()")
    training = replace_once(training, """        if survival_coef:
            margin_change = survivor_margin(ns) - survivor_margin(state)
            r += survival_coef * margin_change / len(names)
        if q_mode:
            # COMA's counterfactual credit assignment assumes a common return.
            r = np.full_like(r, (r * mask).sum() / len(names))
""", "")
    training = replace_once(training, """            stats = env.get_stats()
            episodes.append(stats)
            if hasattr(opponent, 'on_episode_end'):
                opponent.on_episode_end(stats)
            obs, _ = env.reset()
""", """            stats = env.get_stats()
            episodes.append(dict(learning_side=learner))
            relative_winner = {'draw': 'draw', learner: 'red', other: 'blue'}[stats['winner']]
            opponent.on_episode_end({'winner': relative_winner})
            learner = other
            obs, _ = env.reset()
""")
    training = replace_once(training, "return None, obs, episodes", "return None, obs, episodes, learner")
    training = replace_once(training, "return data, obs, episodes", "return data, obs, episodes, learner")
    training = replace_once(training, "            gradient_step(actor_loss, actor_opt, actor.parameters())",
                            "            if actor_opt.param_groups[0]['lr'] > 0:\n"
                            "                gradient_step(actor_loss, actor_opt, actor.parameters())")
    training = training.split("def train(", 1)[0] + TRAIN.rstrip() + "\n"
    reference = json.loads((REF / "manifest.json").read_bytes())
    assert reference["complete"] and reference["config"]["train_minutes"] == 25.
    original_seconds = reference["total_training_seconds"]
    assert original_seconds + 9 * 60 < 3600
    run = replace_once(run, old_hash, sha256(training.encode()).hexdigest())
    run = replace_once(run, "TRAIN_SEED = 0", "TRAIN_SEED = 20262001")
    run = replace_once(run, "train_minutes=25.", "train_minutes=9.")
    run = replace_once(run, "lr=2.5e-4, epochs=4, clip=.2", "lr=5e-5, epochs=4, clip=.1")
    run = replace_once(run, "ent_coef=.015", "ent_coef=.005")
    run = replace_once(run, "survival_coef=1.0, survival_start_minute=15, checkpoint_minutes=20,",
                       "critic_lr=2.5e-4, critic_warmup_seconds=30, checkpoint_minutes=[3, 6],")
    run = replace_once(run, "[[0.2, 0.15], [0.6, 0.35], [1.0, 0.65]]", "[[1.0, 0.65]]")
    run = replace_once(run, "dead_penalty=-.2", "dead_penalty=-.35")
    run = replace_once(run, "mappo_easy_late_survival_seed0", "mappo_easy_finetune_seed0")
    run = replace_once(run, "protocol='heuristic7_random_easy_late_survival_v1', initialization='random_from_scratch',",
                       "protocol='heuristic7_random_easy_finetune_v1', initialization='own_easy_actor',\n"
                       "                initialization_sha256=CONTROL_WEIGHTS['mappo_easy.pt'],\n"
                       f"                original_notebook_training_seconds={original_seconds!r},\n"
                       f"                initialization_training_seconds={reference['training']['easy']['train_and_export_seconds']!r},")
    run = replace_once(run, "write_json('manifest.json', manifest)\nfor setting in ('easy',):",
                       """initialization_paths = [p for p in Path('/kaggle/input').rglob('mappo_easy.pt')
                        if hashlib.sha256(p.read_bytes()).hexdigest() == CONTROL_WEIGHTS['mappo_easy.pt']]
assert len(initialization_paths) == 1, initialization_paths
initialization_path = initialization_paths[0]
write_json('manifest.json', manifest)
for setting in ('easy',):""")
    run = replace_once(run, "seed_everything, RandomPolicy, team_names, stack_obs)\n    export_policy",
                       "seed_everything, RandomPolicy, team_names, stack_obs, initialization_path)\n    export_policy")
    run = replace_once(run, "assert manifest['total_training_seconds'] <= 3600",
                       """manifest['cumulative_notebook_training_seconds'] = (
    manifest['original_notebook_training_seconds'] + manifest['total_training_seconds'])
assert manifest['cumulative_notebook_training_seconds'] <= 3600""")
    run = replace_once(run, "manifest['paired_seed'] = 20261916", "manifest['paired_seed'] = 20262016")
    run = replace_once(run, """    models = {'control': reference_policy(trained), 'survival25': policies[trained]}
    intermediate = OUT / f'mappo_{trained}_{CFG["checkpoint_minutes"]}m.pt'
    assert intermediate.is_file(), intermediate
    models['survival20'] = load_policy(str(intermediate), device=DEVICE)
""", """    models = {'control': reference_policy(trained), 'finetune9': policies[trained]}
    for minute in CFG['checkpoint_minutes']:
        intermediate = OUT / f'mappo_{trained}_{minute}m.pt'
        models[f'finetune{minute}'] = load_policy(str(intermediate), device=DEVICE)
""")
    cells[0]["source"] = [
        "# MAPPO Easy continuation with balanced sides\n",
        "Start from the team's verified MAPPO Easy actor. Initialize the critic and optimizer anew.\n",
        "Continue on Easy for nine minutes with Random and heuristic v7, alternating the learner side by episode.\n",
        "Increase the penalty for losing an agent and use a lower actor learning rate.\n",
        "Evaluate the three continuation checkpoints against staff on fresh paired seeds after training.\n",
    ]
    for index, body in ((5, training), (7, run)):
        cells[index]["source"] = body.splitlines(keepends=True)
    for cell in cells:
        if cell["cell_type"] == "code":
            ast.parse("".join(cell["source"]))
    metadata = json.loads((LATE_SURVIVAL_JOB / "kernel-metadata.json").read_bytes())
    metadata.update(id=KERNEL, title="BZ MAPPO Easy balanced finetune")
    JOB.mkdir(parents=True, exist_ok=True)
    (JOB / "experiment.ipynb").write_text(json.dumps(notebook, ensure_ascii=False, indent=1), encoding="utf-8")
    (JOB / "kernel-metadata.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")


if __name__ == "__main__":
    prepare()
