# Tactical heuristic experiment history

V5 is the current candidate for use as an in-house training opponent. Its only
enabled change from v3 is a retreat threshold of 20% HP instead of 40%. Both
training notebooks select it with `EXP["OPPONENT_MODE"] = "heuristic5"`.
The MAPPO checkpoints below were used only for evaluation.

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

## Staff baseline target

The original TorchScript heuristic recorded 20/20 Easy and 50/50 Hard wins in
the earlier staff evaluation. That run put the original heuristic on red in
every match and used the state3 staff checkpoint. The result belongs to the
hashed TorchScript export in that record. [Original staff evaluation](evidence/original-heuristic-staff/heuristic_results.json) · [Provenance](evidence/original-heuristic-staff/provenance.json)

The next target is 100% wins for the current heuristic against the staff
baseline on held-out seeds with both sides represented. The v2–v5 results
above measure strength against MAPPO. V5's effect on downstream RL training
also remains to be measured.

## Reproduction

Run the evaluator with the matching MAPPO files, using the SHA-256 values in
the result records to identify them. The recorded validation used
`battle_zones` 1.0.0 and Torch 2.11.0+cpu.

```bash
python scripts/eval_heuristic_vs_mappo.py --mappo-dir /path/to/checkpoints \
  --versions v3 v5 --settings easy hard --seed 20261316 \
  --easy-pairs 8 --hard-pairs 12 --output /path/to/validation.json
```

The evidence folders contain the candidate options, individual results, and
exact source snapshots for the completed runs. The interrupted
`development.json` is kept as a log. Its runner snapshot is unavailable and
its results are excluded from selection.
The earlier environment and training smoke checks at `ef89989` are archived
separately from these strength evaluations. [Workflow smoke evidence](evidence/workflow-smoke-ef89989/)
