# %% [markdown]
# ## 7. Train Easy and Hard (shared 60-minute budget)
#
# Wall-clock training time counts environment stepping, optimiser updates and
# checkpointing; evaluation below is **not** counted.

# %%
EASY_BUDGET = 0.25 if SMOKE_TEST else EASY_MINUTES
HARD_BUDGET = 0.25 if SMOKE_TEST else HARD_MINUTES

base_init = base_policy if EXP.get("INIT_FROM_BASE") else None
t0 = time.monotonic()
easy_model, easy_history, easy_episodes = train_one_setting(
    'easy', TRAIN_SEEDS['easy'], allowed_training_seconds(EASY_BUDGET), init_base=base_init)
easy_seconds = time.monotonic() - t0
train_seconds_used += easy_seconds
save_policy(easy_model, os.path.join(OUT_DIR, f'{ALG_NAME}_easy.pt'))
torch.save(easy_model.state_dict(), os.path.join(OUT_DIR, f'{ALG_NAME}_easy_state.pt'))

hard_init = easy_model if EXP["INIT_HARD_FROM_EASY"] else None
t0 = time.monotonic()
hard_model, hard_history, hard_episodes = train_one_setting(
    'hard', TRAIN_SEEDS['hard'], allowed_training_seconds(HARD_BUDGET),
    init_model=hard_init, init_base=base_init)
hard_seconds = time.monotonic() - t0
train_seconds_used += hard_seconds
save_policy(hard_model, os.path.join(OUT_DIR, f'{ALG_NAME}_hard.pt'))
torch.save(hard_model.state_dict(), os.path.join(OUT_DIR, f'{ALG_NAME}_hard_state.pt'))

print(f"Wall-clock training: easy {easy_seconds:.1f}s | hard {hard_seconds:.1f}s | "
      f"total {train_seconds_used:.1f}s ({train_seconds_used / 60:.1f} min)")
assert train_seconds_used <= TRAINING_LIMIT_SECONDS + 2, 'Training exceeded total budget'

# %% [markdown]
# ## 8. Policy export and interface validation

# %%
for setting in ['easy', 'hard']:
    path = os.path.join(OUT_DIR, f'{ALG_NAME}_{setting}.pt')
    exported = torch.jit.load(path, map_location='cpu').eval()
    with torch.no_grad():
        logits = exported(torch.zeros((81, 13, 13, 7), dtype=torch.float32))
    assert logits.shape == (81, 21), (setting, logits.shape)
    assert torch.isfinite(logits).all(), setting
    print('PASS TorchScript interface', setting, tuple(logits.shape))

# %% [markdown]
# ## 9. Performance evaluation (official protocol)
#
# Three experiments × two opponents. If the staff base policy is not attached, those
# rows are written with `status: "pending_base_policy"` instead of being skipped.

# %%
policy_easy = load_policy(os.path.join(OUT_DIR, f'{ALG_NAME}_easy.pt'),
                          deterministic=bool(EXP["DETERMINISTIC_EVAL"]))
policy_hard = load_policy(os.path.join(OUT_DIR, f'{ALG_NAME}_hard.pt'),
                          deterministic=bool(EXP["DETERMINISTIC_EVAL"]))

EVAL_PLAN = [
    ('easy_to_easy', 'easy', policy_easy, N_EASY),
    ('hard_to_hard', 'hard', policy_hard, N_HARD),
    ('easy_to_hard', 'hard', policy_easy, N_HARD),
]
rows = []
for experiment, setting, policy, neps in EVAL_PLAN:
    for opponent_name, other in [('random', RandomPolicy(seed=928)), ('base_policy', base_policy)]:
        row = dict(experiment=experiment, setting=setting, opponent=opponent_name,
                   episodes=neps, eval_seed=EVAL_SEED)
        if other is None:
            row.update(status='pending_base_policy', metrics=None)
            print(experiment, opponent_name, ': pending (attach staff base policy)')
        else:
            result = evaluate(policy, other, setting, n_episodes=neps, seed=EVAL_SEED)
            row.update(status='evaluated', metrics=to_jsonable(result))
            print(experiment, opponent_name, fmt(result))
        rows.append(row)

results_A = dict(
    algorithm=EXP.get("VALUE_ALGO", "vdn"), family=ALG_FAMILY,
    experiment_config=EXP,
    training_seconds=train_seconds_used,
    training_seconds_easy=easy_seconds, training_seconds_hard=hard_seconds,
    train_seeds=TRAIN_SEEDS, eval_seed=EVAL_SEED,
    training_opponent_mode=TRAIN_OPPONENT_MODE, base_policy=BASE_POLICY_PATH or None,
    settings=['easy', 'hard'], rows=rows)
results_file = os.path.join(OUT_DIR, 'results_A.json')
with open(results_file, 'w', encoding='utf-8') as f:
    json.dump(to_jsonable(results_A), f, indent=2, ensure_ascii=False)
print('Saved', results_file)

# %% [markdown]
# ## 10. Training diagnostics
#
# These are **training** metrics, not official evaluation metrics.

# %%
fig, axes = plt.subplots(1, 3, figsize=(16, 4))
for setting, h in [('easy', easy_history), ('hard', hard_history)]:
    if not h:
        continue
    for ax, key, label in zip(axes, ['win', 'death_pct', 'loss'],
                              ['Train win (last 10 eps)', 'Train death % (last 10 eps)', 'Optimization loss']):
        ax.plot([a['env_steps'] for a in h], [a.get(key, float('nan')) for a in h], label=setting)
for ax, label in zip(axes, ['Train win rate (recent)', 'Train death % (recent)', 'Optimization loss']):
    ax.set_xlabel('Environment steps'); ax.set_title(label); ax.legend(); ax.grid(alpha=.2)
plt.tight_layout()
plt.savefig(os.path.join(OUT_DIR, f'{ALG_NAME}_training_curves.png'), dpi=130)
plt.show()

# %% [markdown]
# ## 11. Submission checklist
#
# * `vdn_easy.pt`, `vdn_hard.pt` + `*_state.pt`, `results_A.json`, training curves.
# * For the final submission, merge the `results_A.json` of the value-based and
#   policy-based notebooks into one file containing **both algorithms**.

# %%
print('outputs:', sorted(os.listdir(OUT_DIR)))
