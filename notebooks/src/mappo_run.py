# %% [markdown]
# ## 5. Train on both settings (shared training budget)

# %%
t0 = time.time()

actor_easy, critic_easy, hist_easy, eps_easy, pool_easy = train_mappo("easy")
export_actor(actor_easy, f"{OUT_DIR}/mappo_easy.pt")

actor_hard, critic_hard, hist_hard, eps_hard, pool_hard = train_mappo("hard")
export_actor(actor_hard, f"{OUT_DIR}/mappo_hard.pt")

print(f"total training wall-clock: {(time.time() - t0) / 60:.1f} min "
      f"(budget {CFG['total_train_minutes']:.1f} min)")

# %%
fig, axes = plt.subplots(1, 4, figsize=(18, 3.8))
for name, hist in [("easy", hist_easy), ("hard", hist_hard)]:
    mins = [h["minutes"] for h in hist]
    for ax, key, title in zip(axes, ["win", "kill_pct", "death_pct", "ret"],
                              ["win rate (last 10 eps)", "kill %", "death %", "mean agent return"]):
        ax.plot(mins, [h[key] for h in hist], label=name)
        ax.set_title(title); ax.set_xlabel("minutes")
for ax in axes:
    ax.grid(alpha=.3); ax.legend()
plt.tight_layout(); plt.savefig(f"{OUT_DIR}/mappo_training_curves.png", dpi=120); plt.show()

# %% [markdown]
# ## 6. Evaluation with the official protocol
#
# * `easy` policy on `easy` (20 episodes), `hard` policy on `hard` (50), transfer
#   `easy -> hard` (50), each against the random policy and — when available after
#   09/12 — the released base policy.
# * The policies are **loaded back from the exported TorchScript files**, exactly as in
#   Subtask B.

# %%
base = load_policy(CFG["base_policy_path"]) if CFG["base_policy_path"] else None
policies = {"easy": load_policy(f"{OUT_DIR}/mappo_easy.pt"),
            "hard": load_policy(f"{OUT_DIR}/mappo_hard.pt")}

rows = []


def run_row(train_on, eval_on, opponent_name, opponent, n_episodes):
    r = evaluate(policies[train_on], opponent, eval_on, n_episodes=n_episodes, seed=CFG["eval_seed"])
    rows.append(dict(train_on=train_on, eval_on=eval_on, opponent=opponent_name, **r))
    print(f"{train_on:4s} -> {eval_on:4s} | vs {opponent_name:6s} |", fmt(r))


opponents = [("random", RandomPolicy(seed=7))]
if base is not None:
    opponents.append(("base", base))
for name, opp in opponents:
    run_row("easy", "easy", name, opp, CFG["eval_easy_eps"])
    run_row("hard", "hard", name, opp, CFG["eval_hard_eps"])
    run_row("easy", "hard", name, opp, CFG["eval_hard_eps"])

# %%
results = dict(
    algorithm="MAPPO",
    policy_for_subtask_b="mappo_hard",
    config={k: v for k, v in CFG.items() if k != "reward_args"},
    mappo_config={k: v for k, v in MAPPO_CFG.items()},
    seeds=dict(training=CFG["seed"], evaluation=CFG["eval_seed"]),
    rows=rows,
)
path = f"{OUT_DIR}/results_A.json"
with open(path, "w") as f:
    json.dump(to_jsonable(results), f, indent=2)
print("wrote", path)

# %% [markdown]
# ## 7. Submission checklist
#
# * `mappo_easy.pt`, `mappo_hard.pt` — TorchScript `obs -> logits`, same interface as the kit.
# * `results_A.json` — every row of the Subtask A table.
# * Nominated policy for Subtask B: **`mappo_hard.pt`**.

# %%
print("outputs:", sorted(os.listdir(OUT_DIR)))
print("nominated for Subtask B: mappo_hard.pt")
