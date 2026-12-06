# Tactical heuristic experiment history

[Nhật ký nâng cấp heuristic bằng tiếng Việt](heuristic_versions_vi.md)

V13 is the in-house heuristic selected for training in both notebooks. The
default curriculum mixes v13 and Random per episode. V7 remains available
for comparisons. The MAPPO checkpoints below were used for evaluation.
V5 lowered the retreat threshold from 40% HP to 20%.

| Comparison group | Setting | V2 wins | V3 wins | V4 wins | V5 wins |
| --- | --- | ---: | ---: | ---: | ---: |
| Initial comparison | Easy | 4/20 | 8/20 | — | — |
| Initial comparison | Hard | 17/50 | 31/50 | 30/50 | — |
| Development | Hard | — | 12/16 | — | 14/16 |
| Held-out validation | Easy | — | 8/16 | — | 11/16 |
| Held-out validation | Hard | — | 13/24 | — | 23/24 |

- V3 blocks moves into enemy-occupied tiles, allows waiting on a green tile,
  and measures progress toward nearby green tiles. The aggregate comparison
  evaluates those changes together. [Initial comparison](evidence/heuristic-v3-vs-mappo/heuristic_vs_mappo.json)
- V4 prioritizes a finishing attack over retreat where its damage estimate
  allows it. Hard red went from 8/25 wins with v3 to 7/25 with v4. Hard blue
  won 23/25 with both versions. The side diagnostics used shorter games and
  tracked missed finishing opportunities. [V4 comparison](evidence/heuristic-v4-vs-mappo/heuristic_v4_vs_mappo.json) · [Side diagnostics](evidence/heuristic-v4-vs-mappo/side_diagnostics.json)
- Nine variants were compared on eight development seeds, playing each seed
  from both sides. V5 was chosen on Hard red wins, where it won 6/8 versus
  v3's 4/8. The separately seeded validation gave v5 11/12 Hard red wins and
  12/12 Hard blue wins, versus 2/12 and 11/12 for v3. Every validation match
  used the same MAPPO checkpoint for its setting, a 500-cycle cap, and
  survivors to decide the outcome. [Selection and per-side results](evidence/heuristic-v5-vs-mappo/selection_summary.json)

## Reacquiring opponents in v6 and v7

In several Easy games, v5's initial fight ended with both teams outside each
other's view and the survivor gap stayed fixed until step 500. V6 changes how
units search when no enemy is visible, alternating horizontal passes after
step 45. It won all 40 replays from the v5 validation set and 69 of 70 games
on the next seed set. [V5 trace](evidence/heuristic-v6-vs-mappo/v5.json) · [V6 replay trace](evidence/heuristic-v6-vs-mappo/sweep-trace.json) · [V6 Hard validation](evidence/heuristic-v6-vs-mappo/validation-hard.json)

V6's remaining loss was at Hard seed `20261537` as red. By step 100 it had
9 survivors against 10 and saw no opponent at any subsequent sampled step.
V7 adds vertical passes after step 75, scanning along each axis in turn.
On that seed v7 found the opposing army and finished at step 196 with 7
survivors and zero opponents. [Loss trace](evidence/heuristic-v6-vs-mappo/edge-sweep.json) · [Search trace](evidence/heuristic-v6-vs-mappo/edge-sweep-box.json)

| V7 seed set | Seed start | Easy wins | Hard wins |
| --- | ---: | ---: | ---: |
| V5 validation replay | 20261316 | 16/16 | 24/24 |
| V6 validation replay | 20261516 | 20/20 | 50/50 |
| Fresh validation after selecting v7 | 20261616 | 20/20 | 50/50 |

V7 won all 180 games against the same MAPPO combat seed-0 checkpoint for
each setting. Each seed was played once on red and once on blue, with
the same 500-cycle cap. V7 eliminated the opposing team in every game.
These results cover the recorded checkpoints and seeds. [V7 results and source hashes](evidence/heuristic-v7-vs-mappo/summary.json)

## Staff baseline target

The original TorchScript heuristic recorded 20/20 Easy and 50/50 Hard wins in
the earlier staff evaluation. That run put the original heuristic on red in
every match and used the state3 staff checkpoint. The result belongs to the
hashed TorchScript export in that record. [Original staff evaluation](evidence/original-heuristic-staff/heuristic_results.json) · [Provenance](evidence/original-heuristic-staff/provenance.json)

The next target is 100% wins for the current heuristic against the staff
baseline on held-out seeds with both sides represented. V5 won 20/20 Easy
and 48/50 Hard in a separate both-sides Kaggle run against state3. V7's staff
result and its effect on downstream RL training remain to be measured.
[V5 Kaggle staff evaluation](https://www.kaggle.com/code/truonghoangeee/bz-heuristic-v5-versus-staff-both-sides)

## Reproduction

Run the evaluator with the matching MAPPO files, using the SHA-256 values in
the result records to identify them. The recorded validation used
`battle_zones` 1.0.0 and Torch 2.11.0+cpu.

```bash
python scripts/eval_heuristic_vs_mappo.py --mappo-dir /path/to/checkpoints \
  --versions v7 --settings easy hard --seed 20261616 \
  --easy-pairs 10 --hard-pairs 25 --output /path/to/validation.json
```

The evidence folders contain the candidate options, individual results, and
exact source snapshots for the completed runs. The interrupted
`development.json` is kept as a log. Its runner snapshot is unavailable and
its results are excluded from selection.
The earlier environment and training smoke checks at `ef89989` are archived
separately from these strength evaluations. [Workflow smoke evidence](evidence/workflow-smoke-ef89989/)
