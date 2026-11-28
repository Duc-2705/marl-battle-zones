# Kaggle experiments — batch 1

Generated 2026-11-28T10:17  
Accounts: Viettran12, TrgDinKai, truongdinhduc06  
Metric: `S_B` computed on the staff base policy (proxy for Subtask B).

## Ranking (completed)

| # | tag | algo | config | best S_B | policy | W/D/L | kill/death | hard random | train min |
|---:|---|---|---|---:|---|---|---|---|---:|
| 1 | mappo_mix70 | mappo | mix=0.70, baseinit=yes, critic=None, algo=None | 0.992 | hard | 100/0/0 | 100.0/7.8 | 100% / kill 100.0% | 55.0 |
| 2 | mappo_init | mappo | init=yes, baseinit=yes, critic=None, algo=None | 0.988 | hard | 100/0/0 | 100.0/11.8 | 100% / kill 100.0% | 55.0 |
| 3 | mappo_d2 | mappo | dead=-2.0, hp=0.02, green=0.01, baseinit=yes, critic=None, algo=None | 0.430 | hard | 0/84/16 | 0.0/6.3 | 0% / kill 0.0% | 55.0 |
| 4 | mappo_initd2mix70 | mappo | mix=0.70, dead=-2.0, hp=0.02, green=0.01, init=yes, baseinit=yes, critic=None, algo=None | 0.381 | hard | 0/72/28 | 0.0/6.9 | 0% / kill 0.0% | 55.0 |

## Controls (previous run)

| tag | algo | config | best S_B | policy | W/D/L | kill/death | hard random | train min |
|---|---|---|---:|---|---|---|---|---:|
| mappo_ctl | mappo | control | 0.944 | easy | 98/0/2 | 99.5/39.2 | 100% / kill 100.0% | 55.0 |
| vdn_ctl | vdn | control | 0.460 | easy | 24/42/34 | 1.5/1.9 | 100% / kill 83.5% | 55.1 |

## Pending / failed

| tag | algo | status | account | error |
|---|---|---|---|---|
| mappo_baseinit_mix70 | mappo | running | TrgDinKai |  |
| mappo_baseinit_mix100 | mappo | pending | - | session limit, retry later |
| mappo_ippo_mix70 | mappo | pending | - | session limit, retry later |
| mappo_ippo_mix100 | mappo | pending | - | session limit, retry later |
| vdn_baseinit_mix70 | vdn | pending | - | session limit, retry later |
| vdn_qmix_mix70 | vdn | pending | - | session limit, retry later |
| vdn_qmix_mix100 | vdn | pending | - | session limit, retry later |
| vdn_qmix_baseinit_mix70 | vdn | pending | - | session limit, retry later |
| mappo_mix70init | mappo | running | Viettran12 |  |
| mappo_mix100 | mappo | pending | - | session limit, retry later |
| mappo_mix70b2035 | mappo | pending | - | session limit, retry later |
| mappo_d2mix70 | mappo | skipped | zhongzhing | unreachable slug; d2 shaping ablation covered by mappo_d2/initd2mix70 |
| mappo_budget2035 | mappo | skipped | tbmdemi | unreachable slug; d2 shaping ablation covered by mappo_d2/initd2mix70 |
| vdn_d2 | vdn | pending | - | session limit, retry later |
| vdn_mix70 | vdn | pending | - | session limit, retry later |
| vdn_init | vdn | pending | - | session limit, retry later |
| vdn_d2mix70 | vdn | pending | - | session limit, retry later |

## Details

### mappo_mix70 — 70% base / 30% random

config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.7, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "INIT_HARD_FROM_EASY": false, "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.9922 · S_B(easy→hard policy) = 0.8899

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.00 | 1620.00 | 76 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 100.00 | 24.38 | 4.10 | 91 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.42 | 238.24 | 54 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 100.00 | 7.83 | 12.78 | 69 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.00 | 4050.00 | 92 |
| easy_to_hard | base_policy | 50 | 94 | 0 | 6 | 97.88 | 59.95 | 1.63 | 239 |

### mappo_init — hard initialised from easy actor

config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.5, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "INIT_HARD_FROM_EASY": true, "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.9882 · S_B(easy→hard policy) = 0.8417

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.25 | 405.00 | 61 |
| easy_to_easy | base_policy | 20 | 85 | 0 | 15 | 90.25 | 62.16 | 1.45 | 162 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.05 | 2025.00 | 39 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 100.00 | 11.78 | 8.49 | 50 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.17 | 578.57 | 52 |
| easy_to_hard | base_policy | 50 | 88 | 0 | 12 | 93.80 | 56.12 | 1.67 | 162 |

### mappo_d2 — death -2 + HP/green shaping

config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.5, "DEAD_PENALTY": -2.0, "HP_SHAPING": 0.02, "GREEN_SHAPING": 0.01, "INIT_HARD_FROM_EASY": false, "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.4297 · S_B(easy→hard policy) = 0.3105

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 0 | 100 | 0 | 0.00 | 0.00 | 0.00 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 65 | 35 | 0.00 | 0.43 | 0.00 | 500 |
| hard_to_hard | random | 50 | 0 | 96 | 4 | 0.00 | 0.07 | 0.00 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 84 | 16 | 0.00 | 6.35 | 0.00 | 483 |
| easy_to_hard | random | 50 | 0 | 96 | 4 | 0.00 | 0.05 | 0.00 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 54 | 46 | 0.00 | 5.53 | 0.00 | 500 |

### mappo_initd2mix70 — init + death -2 + shaping + 70% base

config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.7, "DEAD_PENALTY": -2.0, "HP_SHAPING": 0.02, "GREEN_SHAPING": 0.01, "INIT_HARD_FROM_EASY": true, "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.3811 · S_B(easy→hard policy) = 0.3140

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 0 | 100 | 0 | 0.00 | 0.00 | 0.00 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 70 | 30 | 0.00 | 12.53 | 0.00 | 489 |
| hard_to_hard | random | 50 | 0 | 98 | 2 | 0.00 | 0.02 | 0.00 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 72 | 28 | 0.00 | 6.94 | 0.00 | 493 |
| easy_to_hard | random | 50 | 0 | 92 | 8 | 0.00 | 0.10 | 0.00 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 58 | 42 | 0.00 | 18.00 | 0.00 | 472 |

