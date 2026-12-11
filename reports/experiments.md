# Kaggle experiments — batch 1

Generated 2026-12-10T22:50  
Accounts: Viettran12, TrgDinKai, linhkhanhtruong, phongnguyen0301  
Metric: `S_B` computed on the staff base policy (proxy for Subtask B).
Completed-run configuration comes from the downloaded results where recorded.

## Ranking (completed)

| # | tag | family | algo | opp | account | kernel | ver | pulled | config | best S_B | policy | W/D/L | kill/death | hard random | train min |
|---:|---|---|---|---|---|---|---|---|---|---:|---|---|---|---|---|
| 1 | mappo_geo | policy-based | MAPPO | heuristic13_curriculum | Viettran12 | `viettran12/policy-mappo-geo` | v1 | 07:29 08/12/26 | opp=heuristic13_curriculum | 0.981 | hard | 100/0/0 | 98.3/17.8 | 100% / kill 100.0% | 55.1 |
| 2 | qtran_geo_floor_b16 | value-based | QTRAN | heuristic13_curriculum | TrgDinKai | `trgdinkai/value-qtran-geo-floor-b16` | v1 | 09:49 09/12/26 | bs=16/4, opp=heuristic13_curriculum | 0.976 | hard | 100/0/0 | 89.7/13.5 | 100% / kill 93.1% | 55.0 |
| 3 | mappo_geo_combat | policy-based | MAPPO | heuristic13_curriculum | linhkhanhtruong | `linhkhanhtruong/policy-mappo-geo-combat` | v1 | 11:30 08/12/26 | dead=-0.2, step=-0.002, attack=0.00, mask, atk=0.40, appr=0.40, opp=heuristic13_curriculum | 0.973 | hard | 100/0/0 | 99.2/25.9 | 100% / kill 99.9% | 55.0 |
| 4 | mappo_geo_sym_floor | policy-based | MAPPO | heuristic13_curriculum | linhkhanhtruong | `linhkhanhtruong/policy-mappo-geo-sym-floor` | v1 | 22:50 10/12/26 | opp=heuristic13_curriculum | 0.968 | hard | 100/0/0 | 99.0/31.1 | 100% / kill 99.9% | 55.0 |
| 5 | maddpg_combat_selfplay | policy-based | MADDPG | selfplay | phongnguyen0301 | `phongnguyen0301/policy-maddpg-combat-selfplay` | v1 | 02:21 02/12/26 | budget=30/25, dead=-0.2, step=-0.002, lr=2.5e-04, attack=0.00, mask, atk=0.40, appr=0.40, opp=selfplay, maddpg | 0.967 | hard | 100/0/0 | 100.0/32.8 | 100% / kill 100.0% | 55.0 |
| 6 | vdn_geo_shaping | value-based | VDN | heuristic13_curriculum | TrgDinKai | `trgdinkai/value-vdn-geo-shaping` | v1 | 11:40 08/12/26 | opp=heuristic13_curriculum | 0.966 | hard | 100/0/0 | 88.2/22.5 | 100% / kill 25.1% | 55.0 |
| 7 | ippo_geo_combat | policy-based | IPPO | heuristic13_curriculum | phongnguyen0301 | `phongnguyen0301/policy-ippo-geo-combat` | v1 | 10:36 08/12/26 | dead=-0.2, step=-0.002, attack=0.00, mask, atk=0.40, appr=0.40, opp=heuristic13_curriculum | 0.965 | hard | 100/0/0 | 97.5/32.0 | 100% / kill 100.0% | 55.0 |
| 8 | mappo_geo_sym | policy-based | MAPPO | heuristic13_curriculum | Viettran12 | `viettran12/policy-mappo-geo-sym` | v1 | 17:40 10/12/26 | opp=heuristic13_curriculum | 0.965 | hard | 100/0/0 | 97.8/33.1 | 100% / kill 99.9% | 55.0 |
| 9 | mappo_geo_imit03 | policy-based | MAPPO | heuristic13_curriculum | phongnguyen0301 | `phongnguyen0301/policy-mappo-geo-imit03` | v1 | 15:39 08/12/26 | opp=heuristic13_curriculum | 0.965 | hard | 100/0/0 | 97.5/32.9 | 100% / kill 100.0% | 55.0 |
| 10 | ippo_geo_sym | policy-based | IPPO | heuristic13_curriculum | TrgDinKai | `trgdinkai/policy-ippo-geo-sym` | v1 | 18:53 10/12/26 | opp=heuristic13_curriculum | 0.964 | hard | 100/0/0 | 96.1/31.8 | 100% / kill 100.0% | 55.0 |
| 11 | ippo_geo | policy-based | IPPO | heuristic13_curriculum | linhkhanhtruong | `linhkhanhtruong/policy-ippo-geo` | v1 | 07:31 08/12/26 | opp=heuristic13_curriculum | 0.964 | easy | 100/0/0 | 98.4/34.8 | 100% / kill 100.0% | 55.0 |
| 12 | mappo_heur13c_combat | policy-based | MAPPO | heuristic13_curriculum | TrgDinKai | `trgdinkai/policy-mappo-heur13c-combat` | v1 | 23:43 07/12/26 | dead=-0.2, step=-0.002, attack=0.00, mask, atk=0.40, appr=0.40, opp=heuristic13_curriculum | 0.956 | hard | 100/0/0 | 100.0/43.7 | 100% / kill 100.0% | 55.0 |
| 13 | mappo_v19tech_sym | policy-based | MAPPO | heuristic13_curriculum | phongnguyen0301 | `phongnguyen0301/policy-mappo-v19tech-sym` | v1 | 16:17 10/12/26 | opp=heuristic13_curriculum | 0.954 | hard | 100/0/0 | 97.7/43.4 | 100% / kill 100.0% | 55.1 |
| 14 | mappo_v19tech | policy-based | MAPPO | heuristic13_curriculum | Viettran12 | `viettran12/policy-mappo-v19tech` | v1 | 15:37 10/12/26 | opp=heuristic13_curriculum | 0.953 | hard | 100/0/0 | 96.0/43.4 | 100% / kill 100.0% | 55.0 |
| 15 | vdn_rankcond_b16 | value-based | VDN | heuristic13_curriculum | Viettran12 | `viettran12/value-vdn-rankcond-b16` | v1 | 12:50 09/12/26 | bs=16/4, opp=heuristic13_curriculum | 0.952 | hard | 100/0/0 | 97.6/45.5 | 100% / kill 98.8% | 55.0 |
| 16 | ippo_v19tech | policy-based | IPPO | heuristic13_curriculum | TrgDinKai | `trgdinkai/policy-ippo-v19tech` | v1 | 16:15 10/12/26 | opp=heuristic13_curriculum | 0.947 | hard | 100/0/0 | 98.4/50.9 | 100% / kill 100.0% | 55.0 |
| 17 | maddpg_combat_seed2 | policy-based | MADDPG | random | phongnguyen0301 | `phongnguyen0301/policy-maddpg-combat-seed2` | v1 | 08:34 02/12/26 | budget=25/25, dead=-0.2, step=-0.002, lr=2.5e-04, attack=0.00, mask, atk=0.40, appr=0.40, maddpg | 0.942 | hard | 100/0/0 | 97.1/54.7 | 100% / kill 100.0% | 50.0 |
| 18 | mappo_rand_combat | policy-based | MAPPO | random | phongnguyen0301 | `phongnguyen0301/policy-mappo-rand-combat` | v1 | 05:37 02/12/26 | dead=-0.2, step=-0.002, attack=0.00, mask, atk=0.40, appr=0.40 | 0.940 | hard | 100/0/0 | 100.0/60.2 | 100% / kill 100.0% | 55.0 |
| 19 | vdn_geo_imit01 | value-based | VDN | heuristic13 | Viettran12 | `viettran12/value-vdn-geo-imit01` | v1 | 07:35 09/12/26 | opp=heuristic13 | 0.939 | hard | 100/0/0 | 98.5/59.5 | 100% / kill 99.1% | 55.1 |
| 20 | vdn_geo | value-based | VDN | heuristic13_curriculum | TrgDinKai | `trgdinkai/value-vdn-geo` | v1 | 06:35 08/12/26 | opp=heuristic13_curriculum | 0.939 | hard | 100/0/0 | 93.0/54.1 | 100% / kill 34.0% | 55.1 |
| 21 | qtran_v19cfg | value-based | QTRAN | heuristic13_curriculum | TrgDinKai | `trgdinkai/value-qtran-v19cfg` | v1 | 12:00 10/12/26 | bs=24/4, opp=heuristic13_curriculum | 0.938 | hard | 100/0/0 | 98.8/60.9 | 100% / kill 96.2% | 55.1 |
| 22 | mappo_survival | policy-based | MAPPO | heuristic13_curriculum | Viettran12 | `viettran12/policy-mappo-survival` | v1 | 12:06 10/12/26 | opp=heuristic13_curriculum | 0.938 | hard | 100/0/0 | 98.6/61.1 | 100% / kill 100.0% | 55.0 |
| 23 | qtran_aux | value-based | QTRAN | heuristic13_curriculum | phongnguyen0301 | `phongnguyen0301/value-qtran-aux` | v1 | 14:00 10/12/26 | bs=16/4, opp=heuristic13_curriculum | 0.934 | hard | 100/0/0 | 98.8/64.7 | 100% / kill 98.5% | 55.1 |
| 24 | qtran_geo_floor | value-based | QTRAN | heuristic13_curriculum | Viettran12 | `viettran12/value-qtran-geo-floor` | v1 | 04:18 09/12/26 | opp=heuristic13_curriculum | 0.934 | easy | 100/0/0 | 99.3/65.2 | 100% / kill 98.6% | 55.0 |
| 25 | mappo_survival_v13 | policy-based | MAPPO | heuristic13 | TrgDinKai | `trgdinkai/policy-mappo-survival-v13` | v1 | 12:08 10/12/26 | opp=heuristic13 | 0.933 | hard | 100/0/0 | 99.6/66.4 | 100% / kill 99.2% | 55.0 |
| 26 | maddpg_combat_b3025 | policy-based | MADDPG | random | phongnguyen0301 | `phongnguyen0301/policy-maddpg-combat-b3025` | v1 | 23:06 01/12/26 | budget=30/25, dead=-0.2, step=-0.002, lr=2.5e-04, attack=0.00, mask, atk=0.40, appr=0.40, maddpg | 0.933 | hard | 100/0/0 | 99.9/66.8 | 100% / kill 100.0% | 55.0 |
| 27 | vdn_geo_imit01_b16 | value-based | VDN | heuristic13 | Viettran12 | `viettran12/value-vdn-geo-imit01-b16` | v1 | 08:45 09/12/26 | bs=16/4, opp=heuristic13 | 0.932 | hard | 100/0/0 | 96.1/63.6 | 100% / kill 98.8% | 55.1 |
| 28 | vdn_dueling_b16 | value-based | VDN | heuristic13_curriculum | linhkhanhtruong | `linhkhanhtruong/value-vdn-dueling-b16` | v1 | 12:48 09/12/26 | bs=16/4, opp=heuristic13_curriculum | 0.932 | hard | 100/0/0 | 89.6/57.5 | 100% / kill 98.8% | 55.0 |
| 29 | vdn_geo_imit012_b16 | value-based | VDN | heuristic13 | linhkhanhtruong | `linhkhanhtruong/value-vdn-geo-imit012-b16` | v1 | 09:51 09/12/26 | bs=16/4, opp=heuristic13 | 0.932 | easy | 100/0/0 | 98.5/66.5 | 100% / kill 98.4% | 55.1 |
| 30 | maddpg_combat_seed1 | policy-based | MADDPG | random | phongnguyen0301 | `phongnguyen0301/policy-maddpg-combat-seed1` | v1 | 01:18 02/12/26 | budget=25/25, dead=-0.2, step=-0.002, lr=2.5e-04, attack=0.00, mask, atk=0.40, appr=0.40, maddpg | 0.930 | hard | 100/0/0 | 99.9/69.4 | 100% / kill 100.0% | 50.0 |
| 31 | qtran_geo | value-based | QTRAN | heuristic13_curriculum | linhkhanhtruong | `linhkhanhtruong/value-qtran-geo` | v1 | 10:41 08/12/26 | opp=heuristic13_curriculum | 0.930 | hard | 98/0/2 | 90.7/44.9 | 100% / kill 98.1% | 55.1 |
| 32 | mappo_v19tech_full | policy-based | MAPPO | league4 | Viettran12 | `viettran12/policy-mappo-v19tech-full` | v1 | 15:42 10/12/26 | opp=league4 | 0.930 | hard | 100/0/0 | 97.7/68.0 | 100% / kill 99.8% | 55.0 |
| 33 | vdn_geo_floor | value-based | VDN | heuristic13_curriculum | Viettran12 | `viettran12/value-vdn-geo-floor` | v1 | 04:14 09/12/26 | opp=heuristic13_curriculum | 0.930 | hard | 100/0/0 | 99.8/70.2 | 100% / kill 98.9% | 55.1 |
| 34 | vdn_geo_imit01_shaping | value-based | VDN | heuristic13 | TrgDinKai | `trgdinkai/value-vdn-geo-imit01-shaping` | v1 | 08:46 09/12/26 | opp=heuristic13 | 0.928 | easy | 100/0/0 | 99.9/72.2 | 100% / kill 98.5% | 55.1 |
| 35 | vdn_geo_opp13 | value-based | VDN | heuristic13 | linhkhanhtruong | `linhkhanhtruong/value-vdn-geo-opp13` | v1 | 04:21 09/12/26 | opp=heuristic13 | 0.927 | hard | 100/0/0 | 99.3/72.6 | 100% / kill 98.5% | 55.1 |
| 36 | qtran_bigreplay | value-based | QTRAN | heuristic13_curriculum | phongnguyen0301 | `phongnguyen0301/value-qtran-bigreplay` | v1 | 12:03 10/12/26 | bs=24/4, opp=heuristic13_curriculum | 0.926 | hard | 100/0/0 | 98.0/71.7 | 100% / kill 97.4% | 55.1 |
| 37 | qtran_rankcond_b16 | value-based | QTRAN | heuristic13_curriculum | TrgDinKai | `trgdinkai/value-qtran-rankcond-b16` | v1 | 12:51 09/12/26 | bs=16/4, opp=heuristic13_curriculum | 0.925 | hard | 100/0/0 | 98.8/73.8 | 100% / kill 97.2% | 55.0 |
| 38 | maddpg_combat_league | policy-based | MADDPG | league | phongnguyen0301 | `phongnguyen0301/policy-maddpg-combat-league` | v1 | 02:50 02/12/26 | budget=30/25, dead=-0.2, step=-0.002, lr=2.5e-04, attack=0.00, mask, atk=0.40, appr=0.40, opp=league, maddpg | 0.924 | hard | 100/0/0 | 99.8/76.2 | 100% / kill 100.0% | 55.0 |
| 39 | ippo_selfplay_step01_combat | policy-based | IPPO | selfplay | phongnguyen0301 | `phongnguyen0301/policy-ippo-selfplay-step01-combat` | v1 | 05:19 02/12/26 | step=-0.010, mask, atk=0.40, opp=selfplay | 0.923 | hard | 100/0/0 | 85.2/62.2 | 100% / kill 93.8% | 55.0 |
| 40 | vdn_geo_h35 | value-based | VDN | heuristic13_curriculum | linhkhanhtruong | `linhkhanhtruong/value-vdn-geo-h35` | v1 | 21:17 08/12/26 | budget=20/35, opp=heuristic13_curriculum | 0.917 | hard | 98/0/2 | 68.6/35.5 | 100% / kill 35.8% | 55.1 |
| 41 | vdn_geo_combo_b16 | value-based | VDN | heuristic13 | phongnguyen0301 | `phongnguyen0301/value-vdn-geo-combo-b16` | v1 | 07:34 09/12/26 | bs=16/4, opp=heuristic13 | 0.914 | hard | 100/0/0 | 99.7/85.3 | 100% / kill 97.6% | 55.1 |
| 42 | ippo_heur13c | policy-based | IPPO | heuristic13_curriculum | linhkhanhtruong | `linhkhanhtruong/policy-ippo-heur13c` | v1 | 15:15 07/12/26 | opp=heuristic13_curriculum | 0.914 | hard | 94/0/6 | 99.0/36.8 | 100% / kill 100.0% | 55.0 |
| 43 | ippo_selfplay_step01 | policy-based | IPPO | selfplay | TrgDinKai | `trgdinkai/policy-ippo-selfplay-step01` | v1 | 14:10 30/11/26 | step=-0.010, opp=selfplay | 0.909 | easy | 98/0/2 | 77.9/52.5 | 100% / kill 91.4% | 55.0 |
| 44 | maddpg_combat_b3520 | policy-based | MADDPG | random | phongnguyen0301 | `phongnguyen0301/policy-maddpg-combat-b3520` | v1 | 04:37 02/12/26 | budget=35/20, dead=-0.2, step=-0.002, lr=2.5e-04, attack=0.00, mask, atk=0.40, appr=0.40, maddpg | 0.906 | hard | 98/0/2 | 99.4/77.7 | 100% / kill 100.0% | 55.0 |
| 45 | vdn_v19cfg | value-based | VDN | heuristic13_curriculum | Viettran12 | `viettran12/value-vdn-v19cfg` | v1 | 11:58 10/12/26 | bs=24/4, opp=heuristic13_curriculum | 0.889 | hard | 96/0/4 | 99.2/78.3 | 100% / kill 97.8% | 55.1 |
| 46 | maddpg_combat_seed3 | policy-based | MADDPG | random | phongnguyen0301 | `phongnguyen0301/policy-maddpg-combat-seed3` | v1 | 10:16 02/12/26 | budget=25/25, dead=-0.2, step=-0.002, lr=2.5e-04, attack=0.00, mask, atk=0.40, appr=0.40, maddpg | 0.883 | hard | 96/0/4 | 98.6/83.2 | 100% / kill 100.0% | 50.0 |
| 47 | qtran_geo_combo | value-based | QTRAN | heuristic13 | TrgDinKai | `trgdinkai/value-qtran-geo-combo` | v1 | 07:31 09/12/26 | opp=heuristic13 | 0.882 | hard | 96/0/4 | 99.5/85.1 | 100% / kill 98.2% | 55.1 |
| 48 | mappo_rand_ehp02 | policy-based | MAPPO | random | TrgDinKai | `trgdinkai/policy-mappo-rand-ehp02` | v1 | 19:18 29/11/26 | ehp=0.20 | 0.880 | hard | 94/0/6 | 98.7/71.2 | 100% / kill 100.0% | 55.0 |
| 49 | qtran_dueling_b16 | value-based | QTRAN | heuristic13_curriculum | phongnguyen0301 | `phongnguyen0301/value-qtran-dueling-b16` | v1 | 11:52 09/12/26 | bs=16/4, opp=heuristic13_curriculum | 0.877 | easy | 94/0/6 | 96.9/71.4 | 100% / kill 96.8% | 55.1 |
| 50 | vdn_geo_imit015 | value-based | VDN | heuristic13 | TrgDinKai | `trgdinkai/value-vdn-geo-imit015` | v1 | 08:41 09/12/26 | opp=heuristic13 | 0.875 | easy | 94/0/6 | 99.0/75.9 | 100% / kill 98.5% | 55.1 |
| 51 | mappo_heur2_combat | policy-based | MAPPO | heuristic2 | phongnguyen0301 | `phongnguyen0301/policy-mappo-heur2-combat` | v1 | 14:58 02/12/26 | dead=-0.2, step=-0.002, attack=0.00, mask, atk=0.40, appr=0.40, opp=heuristic2 | 0.873 | hard | 94/4/2 | 9.3/3.9 | 100% / kill 50.3% | 55.0 |
| 52 | qtran_geo_imit01 | value-based | QTRAN | heuristic13 | linhkhanhtruong | `linhkhanhtruong/value-qtran-geo-imit01` | v1 | 08:42 09/12/26 | opp=heuristic13 | 0.870 | hard | 94/0/6 | 99.4/81.6 | 100% / kill 98.9% | 55.1 |
| 53 | vdn_geo_b16_floor | value-based | VDN | heuristic13_curriculum | phongnguyen0301 | `phongnguyen0301/value-vdn-geo-b16-floor` | v1 | 04:16 09/12/26 | bs=16/4, opp=heuristic13_curriculum | 0.865 | easy | 92/0/8 | 95.0/65.6 | 100% / kill 90.7% | 55.1 |
| 54 | vdn_geo_b16 | value-based | VDN | heuristic13_curriculum | TrgDinKai | `trgdinkai/value-vdn-geo-b16` | v1 | 21:14 08/12/26 | bs=16/4, opp=heuristic13_curriculum | 0.860 | hard | 90/8/2 | 56.1/48.2 | 100% / kill 53.4% | 55.1 |
| 55 | maddpg_combat_selfplay_seed1 | policy-based | MADDPG | selfplay | phongnguyen0301 | `phongnguyen0301/policy-maddpg-combat-selfplay-seed1` | v1 | 04:36 02/12/26 | budget=30/25, dead=-0.2, step=-0.002, lr=2.5e-04, attack=0.00, mask, atk=0.40, appr=0.40, opp=selfplay, maddpg | 0.859 | hard | 92/0/8 | 84.7/61.3 | 100% / kill 97.8% | 55.0 |
| 56 | mappo_v19tech_league | policy-based | MAPPO | league4 | linhkhanhtruong | `linhkhanhtruong/policy-mappo-v19tech-league` | v1 | 15:41 10/12/26 | opp=league4 | 0.851 | hard | 92/0/8 | 98.4/83.0 | 100% / kill 99.7% | 55.1 |
| 57 | qtran_floor_b16_league | value-based | QTRAN | league | TrgDinKai | `trgdinkai/value-qtran-floor-b16-league` | v1 | 11:51 09/12/26 | bs=16/4, opp=league | 0.851 | hard | 92/0/8 | 99.0/84.4 | 100% / kill 98.2% | 55.1 |
| 58 | vdn_geo_imit01_b16_shaping | value-based | VDN | heuristic13 | Viettran12 | `viettran12/value-vdn-geo-imit01-b16-shaping` | v1 | 09:48 09/12/26 | bs=16/4, opp=heuristic13 | 0.839 | easy | 90/0/10 | 98.7/79.6 | 100% / kill 98.1% | 55.1 |
| 59 | mappo_heur13c | policy-based | MAPPO | heuristic13_curriculum | Viettran12 | `viettran12/policy-mappo-heur13c` | v1 | 15:13 07/12/26 | opp=heuristic13_curriculum | 0.830 | hard | 88/2/10 | 98.5/80.6 | 100% / kill 100.0% | 55.0 |
| 60 | qtran_geo_imit005 | value-based | QTRAN | heuristic13 | phongnguyen0301 | `phongnguyen0301/value-qtran-geo-imit005` | v1 | 08:43 09/12/26 | opp=heuristic13 | 0.826 | easy | 88/2/10 | 98.5/84.7 | 100% / kill 98.5% | 55.1 |
| 61 | mappo_rand_combat_b3025 | policy-based | MAPPO | random | phongnguyen0301 | `phongnguyen0301/policy-mappo-rand-combat-b3025` | v1 | 06:37 02/12/26 | budget=30/25, dead=-0.2, step=-0.002, attack=0.00, mask, atk=0.40, appr=0.40 | 0.822 | hard | 88/0/12 | 98.6/81.0 | 100% / kill 100.0% | 55.0 |
| 62 | qtran_aux_shaping | value-based | QTRAN | heuristic13_curriculum | linhkhanhtruong | `linhkhanhtruong/value-qtran-aux-shaping` | v1 | 14:07 10/12/26 | bs=16/4, opp=heuristic13_curriculum | 0.818 | easy | 88/0/12 | 95.6/81.3 | 100% / kill 97.0% | 55.1 |
| 63 | vdn_aux | value-based | VDN | heuristic13_curriculum | linhkhanhtruong | `linhkhanhtruong/value-vdn-aux` | v1 | 13:58 10/12/26 | bs=16/4, opp=heuristic13_curriculum | 0.816 | hard | 88/0/12 | 92.8/80.9 | 100% / kill 95.9% | 55.1 |
| 64 | vdn_geo_combo | value-based | VDN | heuristic13 | Viettran12 | `viettran12/value-vdn-geo-combo` | v1 | 07:29 09/12/26 | opp=heuristic13 | 0.814 | hard | 88/0/12 | 99.0/89.1 | 100% / kill 98.3% | 55.1 |
| 65 | mappo_heur_combat | policy-based | MAPPO | heuristic | phongnguyen0301 | `phongnguyen0301/policy-mappo-heur-combat` | v1 | 11:46 02/12/26 | dead=-0.2, step=-0.002, attack=0.00, mask, atk=0.40, appr=0.40, opp=heuristic | 0.790 | hard | 84/0/16 | 96.3/77.9 | 100% / kill 99.6% | 55.0 |
| 66 | mappo_selfplay_steppen | policy-based | MAPPO | selfplay | Viettran12 | `viettran12/policy-mappo-selfplay-steppen` | v1 | 15:41 30/11/26 | step=-0.005, opp=selfplay | 0.783 | easy | 82/2/16 | 80.2/61.7 | 100% / kill 10.9% | 55.0 |
| 67 | vdn_geo_imit005 | value-based | VDN | heuristic13 | Viettran12 | `viettran12/value-vdn-geo-imit005` | v1 | 08:39 09/12/26 | opp=heuristic13 | 0.771 | hard | 82/2/16 | 98.5/91.2 | 100% / kill 98.5% | 55.1 |
| 68 | qtran_floor_b16_eps02 | value-based | QTRAN | heuristic13_curriculum | Viettran12 | `viettran12/value-qtran-floor-b16-eps02` | v1 | 12:46 09/12/26 | bs=16/4, opp=heuristic13_curriculum | 0.749 | hard | 80/0/20 | 95.4/86.6 | 100% / kill 98.5% | 55.1 |
| 69 | vdn_geo_combo_shaping | value-based | VDN | heuristic13 | linhkhanhtruong | `linhkhanhtruong/value-vdn-geo-combo-shaping` | v1 | 07:32 09/12/26 | opp=heuristic13 | 0.747 | hard | 80/0/20 | 98.2/91.3 | 100% / kill 98.7% | 55.1 |
| 70 | mappo_rand_focus05 | policy-based | MAPPO | random | Viettran12 | `viettran12/policy-mappo-rand-focus05` | v1 | 18:51 29/11/26 | focus=0.50 | 0.705 | hard | 74/0/26 | 96.3/83.1 | 100% / kill 100.0% | 55.0 |
| 71 | mappo_heur13_combat | policy-based | MAPPO | heuristic13 | Viettran12 | `viettran12/policy-mappo-heur13-combat` | v1 | 09:08 07/12/26 | dead=-0.2, step=-0.002, attack=0.00, mask, atk=0.40, appr=0.40, opp=heuristic13 | 0.701 | hard | 54/42/4 | 7.5/6.0 | 100% / kill 31.7% | 55.1 |
| 72 | mappo_rand_nopen | policy-based | MAPPO | random | truongdinhduc06 | `truongdinhduc06/policy-mappo-rand-nopen` | v1 | 16:39 29/11/26 | attack=0.00 | 0.695 | hard | 72/2/26 | 96.0/85.5 | 100% / kill 100.0% | 55.1 |
| 73 | ippo_selfplay_step01_mask | policy-based | IPPO | selfplay | phongnguyen0301 | `phongnguyen0301/policy-ippo-selfplay-step01-mask` | v1 | 04:34 02/12/26 | step=-0.010, mask, opp=selfplay | 0.682 | easy | 68/8/24 | 54.4/48.3 | 100% / kill 10.8% | 55.0 |
| 74 | mappo_selfplay_step01_hi | policy-based | MAPPO | selfplay | linhkhanhtruong | `linhkhanhtruong/policy-mappo-selfplay-step01-hi` | v1 | 09:28 01/12/26 | step=-0.010, init=yes, opp=selfplay | 0.628 | hard | 62/10/28 | 25.4/33.0 | 100% / kill 66.8% | 55.1 |
| 75 | maddpg_combat_selfplay_b3520 | policy-based | MADDPG | selfplay | phongnguyen0301 | `phongnguyen0301/policy-maddpg-combat-selfplay-b3520` | v1 | 10:16 02/12/26 | budget=35/20, dead=-0.2, step=-0.002, lr=2.5e-04, attack=0.00, mask, atk=0.40, appr=0.40, opp=selfplay, maddpg | 0.612 | hard | 38/52/10 | 1.4/1.3 | 100% / kill 18.8% | 55.0 |
| 76 | maddpg_combat_seed0 | policy-based | MADDPG | random | linhkhanhtruong | `linhkhanhtruong/policy-maddpg-combat-seed0` | v1 | 20:03 01/12/26 | budget=25/25, dead=-0.2, step=-0.002, lr=2.5e-04, attack=0.00, mask, atk=0.40, appr=0.40, maddpg | 0.607 | hard | 60/6/34 | 94.3/91.5 | 100% / kill 100.0% | 50.0 |
| 77 | maddpg_combat_b3025_seed1 | policy-based | MADDPG | random | phongnguyen0301 | `phongnguyen0301/policy-maddpg-combat-b3025-seed1` | v1 | 00:07 02/12/26 | budget=30/25, dead=-0.2, step=-0.002, lr=2.5e-04, attack=0.00, mask, atk=0.40, appr=0.40, maddpg | 0.601 | easy | 60/4/36 | 90.2/85.2 | 100% / kill 100.0% | 55.0 |
| 78 | qtran_geo_b16 | value-based | QTRAN | heuristic13_curriculum | TrgDinKai | `trgdinkai/value-qtran-geo-b16` | v1 | 04:20 09/12/26 | bs=16/4, opp=heuristic13_curriculum | 0.598 | easy | 58/8/34 | 62.0/59.9 | 100% / kill 96.3% | 55.1 |
| 79 | vdn_geo_replay_b32 | value-based | VDN | heuristic13_curriculum | phongnguyen0301 | `phongnguyen0301/value-vdn-geo-replay-b32` | v1 | 21:18 08/12/26 | bs=32/4, opp=heuristic13_curriculum | 0.597 | easy | 36/52/12 | 2.3/1.7 | 100% / kill 69.6% | 55.1 |
| 80 | ippo_selfplay_step005 | policy-based | IPPO | selfplay | Viettran12 | `viettran12/policy-ippo-selfplay-step005` | v1 | 13:34 30/11/26 | step=-0.005, opp=selfplay | 0.586 | easy | 60/0/40 | 86.8/80.8 | 100% / kill 98.7% | 55.0 |
| 81 | ippo_heur13 | policy-based | IPPO | heuristic13 | TrgDinKai | `trgdinkai/policy-ippo-heur13` | v1 | 09:08 07/12/26 | opp=heuristic13 | 0.571 | hard | 30/58/12 | 4.4/5.8 | 100% / kill 15.0% | 55.0 |
| 82 | mappo_heur13 | policy-based | MAPPO | heuristic13 | phongnguyen0301 | `phongnguyen0301/policy-mappo-heur13` | v1 | 09:06 07/12/26 | opp=heuristic13 | 0.564 | easy | 40/34/26 | 12.3/4.2 | 100% / kill 8.1% | 55.0 |
| 83 | vdn_nstep3 | value-based | VDN | heuristic13_curriculum | Viettran12 | `viettran12/value-vdn-nstep3` | v1 | 06:27 09/12/26 | opp=heuristic13_curriculum | 0.548 | hard | 16/80/4 | 1.2/0.9 | 100% / kill 8.5% | 55.1 |
| 84 | mappo_heur2 | policy-based | MAPPO | heuristic2 | phongnguyen0301 | `phongnguyen0301/policy-mappo-heur2` | v1 | 14:35 02/12/26 | opp=heuristic2 | 0.548 | hard | 22/68/10 | 3.2/3.1 | 100% / kill 19.1% | 55.0 |
| 85 | mappo_heur2mix_combat | policy-based | MAPPO | heuristic2_mix | phongnguyen0301 | `phongnguyen0301/policy-mappo-heur2mix-combat` | v1 | 16:02 02/12/26 | dead=-0.2, step=-0.002, attack=0.00, mask, atk=0.40, appr=0.40, opp=heuristic2_mix | 0.537 | easy | 54/0/46 | 79.6/75.1 | 100% / kill 99.9% | 55.1 |
| 86 | qmix_geo | value-based | QMIX | heuristic13_curriculum | Viettran12 | `viettran12/value-qmix-geo` | v1 | 11:34 08/12/26 | opp=heuristic13_curriculum | 0.517 | easy | 36/32/32 | 9.9/9.2 | 100% / kill 95.1% | 55.1 |
| 87 | mappo_selfplay_default | policy-based | MAPPO | selfplay | Viettran12 | `viettran12/policy-mappo-selfplay-default` | v1 | 12:32 30/11/26 | opp=selfplay | 0.490 | easy | 14/70/16 | 1.4/3.3 | 100% / kill 77.7% | 55.0 |
| 88 | qtran_geo_full | value-based | QTRAN | heuristic13_curriculum | phongnguyen0301 | `phongnguyen0301/value-qtran-geo-full` | v1 | 09:13 08/12/26 | opp=heuristic13_curriculum | 0.484 | hard | 46/4/50 | 73.2/73.0 | 100% / kill 94.7% | 55.1 |
| 89 | ippo_selfplay_default | policy-based | IPPO | selfplay | truongdinhduc06 | `truongdinhduc06/policy-ippo-selfplay-default` | v1 | 02:40 30/11/26 | opp=selfplay | 0.484 | hard | 4/88/8 | 0.1/0.2 | 100% / kill 10.6% | 55.0 |
| 90 | mappo_rand | policy-based | MAPPO | random | TrgDinKai | `trgdinkai/policy-mappo-rand` | v1 | 16:35 29/11/26 | control | 0.472 | easy | 46/2/52 | 86.0/89.8 | 100% / kill 100.0% | 55.0 |
| 91 | maddpg_heur | policy-based | MADDPG | heuristic | phongnguyen0301 | `phongnguyen0301/policy-maddpg-heur` | v1 | 01:22 05/12/26 | opp=heuristic, maddpg | 0.459 | hard | 0/90/10 | 0.0/1.2 | 0% / kill 0.0% | 55.1 |
| 92 | qplex_combat | value-based | QPLEX | random | linhkhanhtruong | `linhkhanhtruong/value-qplex-combat` | v1 | 09:09 07/12/26 | dead=-0.2, step=-0.002, attack=0.00, mask, atk=0.40, appr=0.40 | 0.443 | easy | 0/86/14 | 0.0/1.1 | 0% / kill 0.0% | 55.1 |
| 93 | qmix_rand_nopen | value-based | QMIX | random | linhkhanhtruong | `linhkhanhtruong/value-qmix-rand-nopen` | v1 | 07:15 01/12/26 | attack=0.00 | 0.439 | hard | 20/46/34 | 3.7/9.1 | 100% / kill 26.1% | 55.1 |
| 94 | vdn_combat | value-based | VDN | random | phongnguyen0301 | `phongnguyen0301/value-vdn-combat` | v1 | 10:41 02/12/26 | dead=-0.2, step=-0.002, attack=0.00, mask, atk=0.40, appr=0.40 | 0.434 | easy | 0/84/16 | 0.0/1.6 | 0% / kill 0.0% | 55.1 |
| 95 | qmix_scale81 | value-based | QMIX | random | linhkhanhtruong | `linhkhanhtruong/value-qmix-scale81` | v1 | 10:46 01/12/26 | scale=81 | 0.433 | hard | 8/68/24 | 1.7/4.8 | 100% / kill 8.2% | 55.1 |
| 96 | mappo_rand_b2035 | policy-based | MAPPO | random | phongnguyen0301 | `phongnguyen0301/policy-mappo-rand-b2035` | v1 | 07:37 02/12/26 | budget=20/35 | 0.432 | hard | 42/0/58 | 88.5/92.4 | 100% / kill 100.0% | 55.0 |
| 97 | coma_heur | policy-based | COMA | heuristic | phongnguyen0301 | `phongnguyen0301/policy-coma-heur` | v1 | 13:27 02/12/26 | opp=heuristic | 0.432 | hard | 0/84/16 | 0.0/4.3 | 0% / kill 0.0% | 55.0 |
| 98 | mappo_selfplay_step01 | policy-based | MAPPO | selfplay | linhkhanhtruong | `linhkhanhtruong/policy-mappo-selfplay-step01` | v1 | 08:41 01/12/26 | step=-0.010, opp=selfplay | 0.426 | easy | 40/2/58 | 73.7/75.3 | 100% / kill 97.5% | 55.0 |
| 99 | vdn_geo_replay | value-based | VDN | heuristic13_curriculum | Viettran12 | `viettran12/value-vdn-geo-replay` | v1 | 11:39 08/12/26 | opp=heuristic13_curriculum | 0.419 | easy | 4/72/24 | 0.6/1.9 | 100% / kill 82.0% | 55.1 |
| 100 | qplex_geo | value-based | QPLEX | heuristic13_curriculum | TrgDinKai | `trgdinkai/value-qplex-geo` | v1 | 11:36 08/12/26 | opp=heuristic13_curriculum | 0.398 | easy | 4/68/28 | 0.7/6.4 | 88% / kill 2.8% | 55.1 |
| 101 | qmix_scale81_step005 | value-based | QMIX | random | linhkhanhtruong | `linhkhanhtruong/value-qmix-scale81-step005` | v1 | 11:54 01/12/26 | step=-0.005, scale=81 | 0.395 | hard | 0/76/24 | 0.0/8.8 | 0% / kill 0.0% | 55.1 |
| 102 | qmix_scale81_fast | value-based | QMIX | random | linhkhanhtruong | `linhkhanhtruong/value-qmix-scale81-fast` | v1 | 18:04 01/12/26 | scale=81, lr=5.0e-04, bs=32/1 | 0.395 | hard | 0/76/24 | 0.0/9.2 | 0% / kill 0.0% | 55.1 |
| 103 | coma_heur13 | policy-based | COMA | heuristic13 | linhkhanhtruong | `linhkhanhtruong/policy-coma-heur13` | v1 | 09:08 07/12/26 | opp=heuristic13 | 0.379 | easy | 6/58/36 | 2.8/4.2 | 100% / kill 19.2% | 55.0 |
| 104 | maddpg_heur13 | policy-based | MADDPG | heuristic13 | linhkhanhtruong | `linhkhanhtruong/policy-maddpg-heur13` | v1 | 15:17 07/12/26 | opp=heuristic13, maddpg | 0.376 | easy | 8/54/38 | 3.3/6.8 | 0% / kill 6.9% | 55.0 |
| 105 | mappo_rand_adv005 | policy-based | MAPPO | random | truongdinhduc06 | `truongdinhduc06/policy-mappo-rand-adv005` | v1 | 19:07 29/11/26 | adv=0.05 | 0.365 | hard | 0/70/30 | 0.0/14.7 | 0% / kill 0.0% | 55.0 |
| 106 | vdn_geo_full | value-based | VDN | heuristic13_curriculum | Viettran12 | `viettran12/value-vdn-geo-full` | v2 | 08:39 08/12/26 | opp=heuristic13_curriculum | 0.357 | easy | 22/22/56 | 8.3/14.9 | 100% / kill 14.3% | 55.1 |
| 107 | vdn_nstep3_te1 | value-based | VDN | heuristic13_curriculum | TrgDinKai | `trgdinkai/value-vdn-nstep3-te1` | v1 | 07:37 09/12/26 | bs=8/1, opp=heuristic13_curriculum | 0.349 | easy | 14/36/50 | 3.2/10.0 | 100% / kill 97.5% | 55.1 |
| 108 | ippo_rand | policy-based | IPPO | random | TrgDinKai | `trgdinkai/policy-ippo-rand-ippo` | v1 | 17:25 29/11/26 | control | 0.349 | easy | 32/0/68 | 87.3/94.5 | 100% / kill 100.0% | 55.0 |
| 109 | mappo_rand_ehp02_nopen | policy-based | MAPPO | random | Viettran12 | `viettran12/policy-mappo-rand-ehp02-nopen` | v1 | 10:26 30/11/26 | ehp=0.20, attack=0.00 | 0.347 | hard | 30/4/66 | 85.4/94.4 | 100% / kill 100.0% | 55.0 |
| 110 | ippo_selfplay_step01_hi | policy-based | IPPO | selfplay | linhkhanhtruong | `linhkhanhtruong/policy-ippo-selfplay-step01-hi` | v1 | 03:20 01/12/26 | step=-0.010, init=yes, opp=selfplay | 0.338 | hard | 28/4/68 | 43.9/45.9 | 100% / kill 92.9% | 55.0 |
| 111 | qmix_heur13c | value-based | QMIX | heuristic13_curriculum | Viettran12 | `viettran12/value-qmix-heur13c` | v1 | 03:54 08/12/26 | opp=heuristic13_curriculum | 0.327 | easy | 0/58/42 | 0.4/5.9 | 100% / kill 9.6% | 55.1 |
| 112 | maddpg_geo_full | policy-based | MADDPG | heuristic13_curriculum | Viettran12 | `viettran12/policy-maddpg-geo-full` | v2 | 09:15 08/12/26 | opp=heuristic13_curriculum, maddpg | 0.321 | easy | 10/40/50 | 1.3/20.4 | 100% / kill 41.7% | 55.1 |
| 113 | vdn_scale81_eps | value-based | VDN | random | phongnguyen0301 | `phongnguyen0301/value-vdn-scale81-eps` | v1 | 07:25 02/12/26 | scale=81 | 0.317 | hard | 0/56/44 | 0.0/7.1 | 0% / kill 0.0% | 55.1 |
| 114 | mappo_heur | policy-based | MAPPO | heuristic | phongnguyen0301 | `phongnguyen0301/policy-mappo-heur` | v1 | 11:48 02/12/26 | opp=heuristic | 0.304 | hard | 0/56/44 | 0.0/20.0 | 0% / kill 0.0% | 55.1 |
| 115 | qmix_league_default | value-based | QMIX | league | linhkhanhtruong | `linhkhanhtruong/value-qmix-league-default` | v1 | 08:20 01/12/26 | opp=league | 0.302 | easy | 0/52/48 | 0.0/5.5 | 100% / kill 96.4% | 55.1 |
| 116 | vdn_rand_ehp02 | value-based | VDN | random | linhkhanhtruong | `linhkhanhtruong/value-vdn-rand-ehp02` | v1 | 05:07 01/12/26 | ehp=0.20 | 0.293 | easy | 2/48/50 | 1.0/16.3 | 56% / kill 32.4% | 55.1 |
| 117 | qplex_rand_ehp02 | value-based | QPLEX | random | linhkhanhtruong | `linhkhanhtruong/value-qplex-rand-ehp02` | v1 | 05:29 01/12/26 | ehp=0.20 | 0.292 | hard | 2/48/50 | 0.2/16.5 | 98% / kill 19.8% | 55.1 |
| 118 | qplex_heur | value-based | QPLEX | heuristic | phongnguyen0301 | `phongnguyen0301/value-qplex-heur` | v1 | 18:32 02/12/26 | opp=heuristic | 0.290 | hard | 4/44/52 | 1.1/18.6 | 100% / kill 26.9% | 55.1 |
| 119 | qmix_scale81_selfplay | value-based | QMIX | selfplay | linhkhanhtruong | `linhkhanhtruong/value-qmix-scale81-selfplay` | v1 | 12:59 01/12/26 | scale=81, opp=selfplay | 0.289 | easy | 6/40/54 | 0.2/19.1 | 0% / kill 0.0% | 55.1 |
| 120 | vdn_fast | value-based | VDN | random | linhkhanhtruong | `linhkhanhtruong/value-vdn-fast` | v1 | 15:48 01/12/26 | lr=5.0e-04, bs=32/1 | 0.289 | hard | 0/50/50 | 0.1/11.6 | 52% / kill 1.1% | 55.1 |
| 121 | qmix_geo_full | value-based | QMIX | heuristic13_curriculum | TrgDinKai | `trgdinkai/value-qmix-geo-full` | v1 | 08:37 08/12/26 | opp=heuristic13_curriculum | 0.288 | easy | 0/48/52 | 1.8/5.9 | 100% / kill 95.7% | 55.1 |
| 122 | qtran_rand | value-based | QTRAN | random | TrgDinKai | `trgdinkai/value-qtran-rand` | v1 | 00:44 30/11/26 | control | 0.284 | hard | 16/24/60 | 3.1/43.4 | 100% / kill 83.9% | 55.1 |
| 123 | qmix_scale81_ehp02 | value-based | QMIX | random | linhkhanhtruong | `linhkhanhtruong/value-qmix-scale81-ehp02` | v1 | 12:49 01/12/26 | scale=81, ehp=0.20 | 0.283 | easy | 10/32/58 | 0.3/25.5 | 0% / kill 0.0% | 55.1 |
| 124 | qmix_scale81_nopen | value-based | QMIX | random | linhkhanhtruong | `linhkhanhtruong/value-qmix-scale81-nopen` | v1 | 11:44 01/12/26 | scale=81, attack=0.00 | 0.282 | easy | 14/20/66 | 23.0/33.4 | 46% / kill 1.0% | 55.1 |
| 125 | qmix_heur | value-based | QMIX | heuristic | TrgDinKai | `trgdinkai/value-qmix-heur` | v1 | 09:09 07/12/26 | opp=heuristic | 0.279 | hard | 4/44/52 | 0.8/30.2 | 96% / kill 7.7% | 55.1 |
| 126 | qplex_rand_focus05 | value-based | QPLEX | random | linhkhanhtruong | `linhkhanhtruong/value-qplex-rand-focus05` | v1 | 06:11 01/12/26 | focus=0.50 | 0.277 | easy | 0/50/50 | 0.0/23.3 | 44% / kill 4.5% | 55.1 |
| 127 | mappo_rand_ehp02_step01 | policy-based | MAPPO | random | linhkhanhtruong | `linhkhanhtruong/policy-mappo-rand-ehp02-step01` | v1 | 01:45 01/12/26 | step=-0.010, ehp=0.20 | 0.275 | easy | 24/0/76 | 76.7/93.6 | 100% / kill 100.0% | 55.1 |
| 128 | qplex_geo_full | value-based | QPLEX | heuristic13_curriculum | linhkhanhtruong | `linhkhanhtruong/value-qplex-geo-full` | v1 | 08:41 08/12/26 | opp=heuristic13_curriculum | 0.265 | hard | 0/42/58 | 0.0/3.0 | 100% / kill 8.5% | 55.1 |
| 129 | vdn_league_steppen | value-based | VDN | league | Viettran12 | `viettran12/value-vdn-league-steppen` | v1 | 05:38 30/11/26 | step=-0.005, opp=league | 0.259 | hard | 0/44/56 | 0.8/17.7 | 60% / kill 4.0% | 55.1 |
| 130 | qmix_rand_nopen_step01 | value-based | QMIX | random | phongnguyen0301 | `phongnguyen0301/value-qmix-rand-nopen-step01` | v1 | 08:30 02/12/26 | step=-0.010, attack=0.00 | 0.255 | easy | 10/28/62 | 7.7/44.8 | 100% / kill 98.4% | 55.1 |
| 131 | qmix_rand | value-based | QMIX | random | Viettran12 | `viettran12/value-qmix-rand-qmix` | v1 | 00:16 30/11/26 | control | 0.252 | easy | 0/40/60 | 0.1/8.0 | 100% / kill 99.5% | 55.1 |
| 132 | mappo_rand_focus05_nopen | policy-based | MAPPO | random | truongdinhduc06 | `truongdinhduc06/policy-mappo-rand-focus05-nopen` | v1 | 01:35 30/11/26 | focus=0.50, attack=0.00 | 0.251 | hard | 20/2/78 | 80.4/97.4 | 100% / kill 100.0% | 55.0 |
| 133 | vdn_heur13c | value-based | VDN | heuristic13_curriculum | phongnguyen0301 | `phongnguyen0301/value-vdn-heur13c` | v1 | 23:45 07/12/26 | opp=heuristic13_curriculum | 0.250 | hard | 4/34/62 | 2.4/20.6 | 96% / kill 5.7% | 55.1 |
| 134 | vdn_league_default | value-based | VDN | league | TrgDinKai | `trgdinkai/value-vdn-league-default` | v1 | 04:33 30/11/26 | opp=league | 0.247 | hard | 0/44/56 | 0.0/29.5 | 0% / kill 0.0% | 55.1 |
| 135 | vdn_heur | value-based | VDN | heuristic | Viettran12 | `viettran12/value-vdn-heur` | v1 | 04:48 07/12/26 | opp=heuristic | 0.245 | hard | 0/40/60 | 1.1/15.6 | 98% / kill 5.7% | 55.1 |
| 136 | qmix_double_scale81 | value-based | QMIX | random | linhkhanhtruong | `linhkhanhtruong/value-qmix-double-scale81` | v1 | 20:28 01/12/26 | scale=81, dq | 0.240 | easy | 0/40/60 | 0.0/20.0 | 0% / kill 0.1% | 55.1 |
| 137 | qmix_rand_ehp02 | value-based | QMIX | random | linhkhanhtruong | `linhkhanhtruong/value-qmix-rand-ehp02` | v1 | 06:33 01/12/26 | ehp=0.20 | 0.237 | hard | 0/36/64 | 0.0/6.8 | 0% / kill 0.0% | 55.1 |
| 138 | vdn_scale81_fast | value-based | VDN | random | linhkhanhtruong | `linhkhanhtruong/value-vdn-scale81-fast` | v1 | 16:58 01/12/26 | scale=81, lr=5.0e-04, bs=32/1 | 0.232 | hard | 2/36/62 | 0.1/28.0 | 50% / kill 3.2% | 55.1 |
| 139 | vdn_selfplay_default | value-based | VDN | selfplay | TrgDinKai | `trgdinkai/value-vdn-selfplay-default` | v1 | 12:35 30/11/26 | opp=selfplay | 0.220 | hard | 0/34/66 | 0.0/16.1 | 0% / kill 0.0% | 55.1 |
| 140 | maddpg_geo | policy-based | MADDPG | heuristic13_curriculum | phongnguyen0301 | `phongnguyen0301/policy-maddpg-geo` | v1 | 11:37 08/12/26 | opp=heuristic13_curriculum, maddpg | 0.216 | hard | 0/34/66 | 0.0/20.3 | 36% / kill 1.6% | 55.1 |
| 141 | mappo_rand_b3025 | policy-based | MAPPO | random | Viettran12 | `viettran12/policy-mappo-rand-b3025` | v1 | 20:49 29/11/26 | budget=30/25 | 0.214 | hard | 16/0/84 | 83.7/97.8 | 100% / kill 100.0% | 55.1 |
| 142 | vdn_scale81 | value-based | VDN | random | linhkhanhtruong | `linhkhanhtruong/value-vdn-scale81` | v1 | 10:32 01/12/26 | scale=81 | 0.210 | hard | 0/38/62 | 0.1/42.4 | 100% / kill 24.5% | 55.1 |
| 143 | coma_rand | policy-based | COMA | random | truongdinhduc06 | `truongdinhduc06/policy-coma-rand` | v1 | 20:24 29/11/26 | control | 0.206 | easy | 14/2/84 | 63.7/77.9 | 100% / kill 95.7% | 55.0 |
| 144 | ippo_rand_nopen | policy-based | IPPO | random | TrgDinKai | `trgdinkai/policy-ippo-rand-nopen` | v1 | 02:03 30/11/26 | attack=0.00 | 0.202 | easy | 14/2/84 | 77.7/96.0 | 100% / kill 100.0% | 55.1 |
| 145 | mappo_rand_dead05 | policy-based | MAPPO | random | Viettran12 | `viettran12/policy-mappo-rand-dead05` | v1 | 17:26 29/11/26 | dead=-0.5 | 0.195 | easy | 14/0/86 | 80.9/97.7 | 100% / kill 100.0% | 55.0 |
| 146 | vdn_bigreplay | value-based | VDN | heuristic13_curriculum | linhkhanhtruong | `linhkhanhtruong/value-vdn-bigreplay` | v1 | 12:01 10/12/26 | bs=24/4, opp=heuristic13_curriculum | 0.194 | hard | 14/4/82 | 61.7/95.9 | 100% / kill 98.1% | 55.1 |
| 147 | qtran_featq | value-based | QTRAN | heuristic13_curriculum | linhkhanhtruong | `linhkhanhtruong/value-qtran-featq` | v1 | 04:47 09/12/26 | opp=heuristic13_curriculum | 0.193 | easy | 0/30/70 | 9.7/36.6 | 0% / kill 0.0% | 55.1 |
| 148 | mappo_rand_hi | policy-based | MAPPO | random | truongdinhduc06 | `truongdinhduc06/policy-mappo-rand-hi` | v1 | 19:20 29/11/26 | init=yes | 0.192 | hard | 14/0/86 | 77.6/97.4 | 100% / kill 100.0% | 55.0 |
| 149 | qtran_heur13 | value-based | QTRAN | heuristic13 | TrgDinKai | `trgdinkai/value-qtran-heur13` | v1 | 22:32 07/12/26 | opp=heuristic13 | 0.156 | easy | 6/10/84 | 41.5/73.6 | 100% / kill 96.6% | 55.1 |
| 150 | qplex_heur13 | value-based | QPLEX | heuristic13 | phongnguyen0301 | `phongnguyen0301/value-qplex-heur13` | v1 | 22:31 07/12/26 | opp=heuristic13 | 0.144 | easy | 2/20/78 | 0.2/52.5 | 98% / kill 14.7% | 55.1 |
| 151 | coma_league_default | policy-based | COMA | league | Viettran12 | `viettran12/policy-coma-league-default` | v1 | 03:04 30/11/26 | opp=league | 0.126 | easy | 8/2/90 | 25.5/71.7 | 100% / kill 100.0% | 55.1 |
| 152 | qtran_aux_b24 | value-based | QTRAN | heuristic13_curriculum | TrgDinKai | `trgdinkai/value-qtran-aux-b24` | v1 | 14:03 10/12/26 | bs=24/4, opp=heuristic13_curriculum | 0.126 | easy | 6/2/92 | 65.8/96.1 | 100% / kill 96.0% | 55.1 |
| 153 | mappo_rand_nopen_dead15 | policy-based | MAPPO | random | truongdinhduc06 | `truongdinhduc06/policy-mappo-rand-nopen-dead15` | v1 | 01:40 30/11/26 | dead=-1.5, attack=0.00 | 0.122 | hard | 6/0/94 | 73.7/99.3 | 100% / kill 100.0% | 55.0 |
| 154 | vdn_scale81_step005 | value-based | VDN | random | linhkhanhtruong | `linhkhanhtruong/value-vdn-scale81-step005` | v1 | 14:04 01/12/26 | step=-0.005, scale=81 | 0.118 | easy | 0/20/80 | 0.3/62.3 | 100% / kill 35.7% | 55.1 |
| 155 | vdn_heur2 | value-based | VDN | heuristic2 | phongnguyen0301 | `phongnguyen0301/value-vdn-heur2` | v1 | 15:41 02/12/26 | opp=heuristic2 | 0.108 | hard | 6/0/94 | 7.5/47.4 | 88% / kill 7.7% | 55.1 |
| 156 | qtran_heur | value-based | QTRAN | heuristic | phongnguyen0301 | `phongnguyen0301/value-qtran-heur` | v1 | 01:19 05/12/26 | opp=heuristic | 0.105 | easy | 2/6/92 | 11.5/46.2 | 100% / kill 81.7% | 55.1 |
| 157 | qtran_selfplay_default | value-based | QTRAN | selfplay | linhkhanhtruong | `linhkhanhtruong/value-qtran-selfplay-default` | v1 | 02:51 01/12/26 | opp=selfplay | 0.095 | easy | 0/10/90 | 28.1/73.5 | 100% / kill 94.7% | 55.1 |
| 158 | coma_selfplay_default | policy-based | COMA | selfplay | TrgDinKai | `trgdinkai/policy-coma-selfplay-default` | v1 | 04:26 30/11/26 | opp=selfplay | 0.093 | easy | 2/0/98 | 54.3/77.7 | 100% / kill 95.5% | 55.0 |
| 159 | ippo_league_default | policy-based | IPPO | league | truongdinhduc06 | `truongdinhduc06/policy-ippo-league-default` | v1 | 02:44 30/11/26 | opp=league | 0.089 | easy | 2/0/98 | 71.6/98.7 | 100% / kill 100.0% | 55.0 |
| 160 | vdn_featq_floor | value-based | VDN | heuristic13_curriculum | phongnguyen0301 | `phongnguyen0301/value-vdn-featq-floor` | v1 | 05:24 09/12/26 | opp=heuristic13_curriculum | 0.077 | easy | 0/0/100 | 49.4/72.7 | 100% / kill 52.1% | 55.1 |
| 161 | qplex_league_default | value-based | QPLEX | league | TrgDinKai | `trgdinkai/value-qplex-league-default` | v1 | 16:40 30/11/26 | opp=league | 0.076 | easy | 0/12/88 | 0.6/72.7 | 100% / kill 71.0% | 55.1 |
| 162 | vdn_heur13 | value-based | VDN | heuristic13 | phongnguyen0301 | `phongnguyen0301/value-vdn-heur13` | v1 | 09:09 07/12/26 | opp=heuristic13 | 0.071 | easy | 0/2/98 | 50.1/87.1 | 96% / kill 7.3% | 55.1 |
| 163 | mappo_rand_nopen_adv005 | policy-based | MAPPO | random | Viettran12 | `viettran12/policy-mappo-rand-nopen-adv005` | v1 | 02:01 30/11/26 | adv=0.05, attack=0.00 | 0.068 | easy | 2/0/98 | 51.5/99.1 | 100% / kill 100.0% | 55.1 |
| 164 | vdn_featq | value-based | VDN | heuristic13_curriculum | TrgDinKai | `trgdinkai/value-vdn-featq` | v1 | 22:44 08/12/26 | opp=heuristic13_curriculum | 0.064 | easy | 0/0/100 | 42.1/78.1 | 100% / kill 43.3% | 55.1 |
| 165 | vdn_featq_shaping | value-based | VDN | heuristic13_curriculum | phongnguyen0301 | `phongnguyen0301/value-vdn-featq-shaping` | v1 | 04:45 09/12/26 | opp=heuristic13_curriculum | 0.061 | easy | 0/0/100 | 46.1/85.1 | 100% / kill 42.6% | 55.1 |
| 166 | mappo_rand_ehp02_b2035 | policy-based | MAPPO | random | linhkhanhtruong | `linhkhanhtruong/policy-mappo-rand-ehp02-b2035` | v1 | 09:40 01/12/26 | budget=20/35, ehp=0.20 | 0.059 | hard | 0/0/100 | 58.9/100.0 | 100% / kill 100.0% | 55.1 |
| 167 | ippo_heur | policy-based | IPPO | heuristic | phongnguyen0301 | `phongnguyen0301/policy-ippo-heur` | v1 | 13:24 02/12/26 | opp=heuristic | 0.059 | easy | 0/6/94 | 0.0/65.2 | 0% / kill 0.0% | 55.0 |
| 168 | vdn_featq_nstep3 | value-based | VDN | heuristic13_curriculum | TrgDinKai | `trgdinkai/value-vdn-featq-nstep3` | v1 | 05:10 09/12/26 | opp=heuristic13_curriculum | 0.055 | hard | 0/0/100 | 36.9/82.0 | 100% / kill 41.1% | 55.1 |
| 169 | mappo_rand_ehp01 | policy-based | MAPPO | random | TrgDinKai | `trgdinkai/policy-mappo-rand-ehp01` | v1 | 01:47 30/11/26 | ehp=0.10 | 0.051 | hard | 0/0/100 | 51.2/100.0 | 100% / kill 100.0% | 55.1 |
| 170 | mappo_league_default | policy-based | MAPPO | league | TrgDinKai | `trgdinkai/policy-mappo-league-default` | v1 | 12:33 30/11/26 | opp=league | 0.049 | hard | 2/0/98 | 29.8/96.5 | 100% / kill 100.0% | 55.0 |
| 171 | qplex_rand | value-based | QPLEX | random | truongdinhduc06 | `truongdinhduc06/value-qplex-rand` | v1 | 00:31 30/11/26 | control | 0.047 | easy | 0/2/98 | 36.7/98.0 | 100% / kill 94.0% | 55.1 |
| 172 | qmix_heur13 | value-based | QMIX | heuristic13 | Viettran12 | `viettran12/value-qmix-heur13` | v1 | 10:09 07/12/26 | opp=heuristic13 | 0.036 | easy | 0/0/100 | 35.4/99.7 | 100% / kill 48.8% | 55.1 |
| 173 | qtran_rand_ehp02 | value-based | QTRAN | random | linhkhanhtruong | `linhkhanhtruong/value-qtran-rand-ehp02` | v1 | 07:38 01/12/26 | ehp=0.20 | 0.034 | easy | 0/4/96 | 2.1/84.2 | 100% / kill 36.6% | 55.1 |
| 174 | qmix_fast | value-based | QMIX | random | linhkhanhtruong | `linhkhanhtruong/value-qmix-fast` | v1 | 16:54 01/12/26 | lr=5.0e-04, bs=32/1 | 0.033 | easy | 0/4/96 | 0.3/83.2 | 100% / kill 19.2% | 55.1 |
| 175 | mappo_rand_focus02 | policy-based | MAPPO | random | Viettran12 | `viettran12/policy-mappo-rand-focus02` | v1 | 03:48 30/11/26 | focus=0.20 | 0.032 | hard | 0/0/100 | 32.3/100.0 | 100% / kill 100.0% | 55.0 |
| 176 | vdn_aux_b24 | value-based | VDN | heuristic13_curriculum | Viettran12 | `viettran12/value-vdn-aux-b24` | v1 | 14:02 10/12/26 | bs=24/4, opp=heuristic13_curriculum | 0.030 | easy | 0/0/100 | 29.5/99.1 | 100% / kill 92.8% | 55.1 |
| 177 | vdn_rand | value-based | VDN | random | TrgDinKai | `trgdinkai/value-vdn-rand` | v1 | 20:51 29/11/26 | control | 0.029 | hard | 0/0/100 | 29.3/100.0 | 98% / kill 54.7% | 55.1 |
| 178 | qtran_league_default | value-based | QTRAN | league | linhkhanhtruong | `linhkhanhtruong/value-qtran-league-default` | v1 | 04:02 01/12/26 | opp=league | 0.025 | hard | 0/0/100 | 24.6/99.9 | 100% / kill 98.0% | 55.1 |
| 179 | qmix_selfplay_default | value-based | QMIX | selfplay | TrgDinKai | `trgdinkai/value-qmix-selfplay-default` | v1 | 13:37 30/11/26 | opp=selfplay | 0.015 | easy | 0/0/100 | 15.5/100.0 | 100% / kill 85.1% | 55.1 |
| 180 | vdn_double_scale81 | value-based | VDN | random | linhkhanhtruong | `linhkhanhtruong/value-vdn-double-scale81` | v1 | 19:06 01/12/26 | scale=81, dq | 0.015 | hard | 0/0/100 | 14.7/100.0 | 100% / kill 82.3% | 55.1 |
| 181 | vdn_rand_nopen | value-based | VDN | random | linhkhanhtruong | `linhkhanhtruong/value-vdn-rand-nopen` | v1 | 04:23 01/12/26 | attack=0.00 | 0.010 | easy | 0/0/100 | 9.7/100.0 | 100% / kill 78.5% | 55.1 |
| 182 | qmix_heur2 | value-based | QMIX | heuristic2 | phongnguyen0301 | `phongnguyen0301/value-qmix-heur2` | v1 | 18:02 02/12/26 | opp=heuristic2 | 0.007 | hard | 0/0/100 | 3.9/96.5 | 48% / kill 2.6% | 55.1 |
| 183 | maddpg_rand | policy-based | MADDPG | random | linhkhanhtruong | `linhkhanhtruong/policy-maddpg-rand` | v1 | 14:09 01/12/26 | maddpg | 0.006 | hard | 0/0/100 | 0.0/94.2 | 0% / kill 0.0% | 55.1 |
| 184 | qplex_selfplay_default | value-based | QPLEX | selfplay | TrgDinKai | `trgdinkai/value-qplex-selfplay-default` | v1 | 15:41 30/11/26 | opp=selfplay | 0.005 | easy | 0/0/100 | 5.1/100.0 | 0% / kill 0.0% | 55.1 |
| 185 | maddpg_scale81 | policy-based | MADDPG | random | linhkhanhtruong | `linhkhanhtruong/policy-maddpg-scale81` | v1 | 15:08 01/12/26 | scale=81, maddpg | 0.000 | hard | 0/0/100 | 0.0/99.8 | 0% / kill 0.0% | 55.1 |
| 186 | qmix_scale81_combat | value-based | QMIX | random | phongnguyen0301 | `phongnguyen0301/value-qmix-scale81-combat` | v1 | 06:21 02/12/26 | scale=81, mask, atk=0.40 | 0.000 | hard | 0/0/100 | 0.0/99.9 | 0% / kill 0.0% | 55.0 |
| 187 | qmix_combat | value-based | QMIX | random | phongnguyen0301 | `phongnguyen0301/value-qmix-combat` | v1 | 10:44 02/12/26 | dead=-0.2, step=-0.002, attack=0.00, mask, atk=0.40, appr=0.40 | 0.000 | hard | 0/0/100 | 0.0/100.0 | 0% / kill 0.0% | 55.1 |

## Details

### mappo_geo — MAPPO + geometry teacher imitation (auxiliary cross-entropy)

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: Viettran12 · kernel: `viettran12/policy-mappo-geo` · version: v1  
pulled: 07:29 08/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.0, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0}`  
training: 55.1 min  
S_B(hard policy) = 0.9806 · S_B(easy→hard policy) = 0.9643

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.00 | 1620.00 | 49 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 97.10 | 35.80 | 2.71 | 346 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 99.95 | 0.00 | 4048.00 | 86 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 98.35 | 17.75 | 5.54 | 261 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.88 | 0.00 | 4045.00 | 106 |
| easy_to_hard | base_policy | 50 | 100 | 0 | 0 | 96.91 | 32.59 | 2.97 | 368 |

# mappo_geo — MAPPO + geometry teacher imitation (valid)

Config: `OPPONENT_MODE=heuristic13_curriculum`, `GEO_IMIT_WEIGHT=0.2` (chỉ imitation, không ranking, không combat preset, không replay/shaping). S_B = **0.981** (hard 0.981 / easy 0.961 / transfer 0.964).

## Kết quả
- Hard vs base: **win 100%**, kill 98.3%, **death 17.8%**, 261 bước → 0.981.
- Easy vs base: win 100%, kill 97.1%, death 35.8%, 346 bước → 0.961.
- Transfer vs base: win 100%, kill 96.9%, death 32.6%, 368 bước → 0.964.
- Vs random: 100% thắng, kill ~100%, 49–106 bước.

## Đánh giá: kết quả tốt nhất toàn bộ dự án
| Run | S_B hard | win | kill | death | transfer |
|---|---:|---:|---:|---:|---:|
| **mappo_geo** | **0.981** | 100% | 98.3% | **17.8%** | **0.964** |
| maddpg_combat_selfplay | 0.967 | 100% | 100% | 32.8% | 0.477 |
| mappo_heur13c_combat | 0.956 | 100% | 100% | 43.7% | 0.721 |
| mappo_rand_combat | 0.940 | 100% | 100% | 60.2% | 0.658 |
| vdn_geo | 0.939 | 100% | 93.0% | 54.1% | 0.353 |

- Chỉ thêm **imitation CE 0.2** (không ranking, không preset, không shaping) đã đưa MAPPO vượt mọi run trước đó.
- Điểm mạnh quyết định: **death 17.8%** — vừa thắng 100% vừa giữ quân tốt nhất trong tất cả run.
- **Transfer 0.964** — gần như không mất phong độ khi đổi setting (các bản cũ 0.48–0.72).
- Không cần combat preset: teacher đã cung cấp hành vi tấn công/tiếp cận hợp lý.

## Kết luận
- `mappo_geo` là **ứng viên số 1 của nhóm** cho cả Subtask A và B: 0.981 hard, transfer 0.964, baseline-free.
- Cấu hình tối giản dễ tái lập: MAPPO + v13 curriculum + `GEO_IMIT_WEIGHT=0.2`.
- Chờ `*_geo_full` và `ippo_geo` để kiểm tra thêm; hiện chưa cấu hình nào vượt mốc này.

### qtran_geo_floor_b16 — QTRAN floors + curriculum + batch 16

family: value-based · algorithm: QTRAN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: TrgDinKai · kernel: `trgdinkai/value-qtran-geo-floor-b16` · version: v1  
pulled: 09:49 09/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 16, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qtran", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.02, "GEO_RANK_MIN": 0.08, "FEATURE_Q": false, "NSTEP": 1}`  
training: 55.0 min  
S_B(hard policy) = 0.9761 · S_B(easy→hard policy) = 0.9444

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 98.70 | 0.00 | 1599.00 | 434 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 96.54 | 52.53 | 1.84 | 373 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 93.09 | 0.00 | 3770.00 | 500 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 89.65 | 13.53 | 6.63 | 483 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 98.27 | 0.02 | 3980.00 | 415 |
| easy_to_hard | base_policy | 50 | 100 | 0 | 0 | 98.91 | 54.47 | 1.82 | 238 |

# vdn_qtran_geo_floor_b16 — QTRAN floors + curriculum + batch 16 (**kỷ lục value-based**)

Config: `VALUE_ALGO=qtran`, `OPPONENT_MODE=heuristic13_curriculum`, imitation 0.2→0.02, ranking 0.8→0.08, **batch 16**. S_B = **0.976** (hard 0.976 / easy 0.944 / transfer 0.944).

## Kết quả — thắng 100% ở cả ba setting
- Hard vs base: **win 100%**, kill 89.7%, **death 13.5%**, 483 bước → **0.976**.
- Easy vs base: win 100%, kill 96.5%, death 52.5%, 373 bước → 0.944.
- Transfer vs base: **win 100%**, kill 98.9%, death 54.5%, 238 bước → **0.944**.
- Vs random: 100% thắng, kill 93–99%.

## Đánh giá: kỷ lục mới của value-based và của cả dự án tính tới giờ với QTRAN
| Model | hard | transfer | death hard |
|---|---:|---:|---:|
| **qtran_geo_floor_b16** | **0.976** | **0.944** | **13.5%** |
| vdn_geo_shaping (kỷ lục cũ) | 0.966 | 0.033 | 22.5% |
| qtran_geo_floor (không b16) | 0.927 | 0.934 | 72.7% |
| vdn_geo_imit01_b16 | 0.932 | 0.907 | 63.6% |
| mappo_geo (policy-based) | 0.981 | 0.964 | 17.8% |

- **Batch 16 là mảnh ghép còn thiếu cho QTRAN**: từ 0.927/0.934 lên **0.976/0.944**, death 72.7% → **13.5%**.
- Lần đầu một model value-based đạt **100% thắng ở cả 3 setting** với death rất thấp — gần ngang MAPPO `mappo_geo` (0.981/0.964, death 17.8%).
- Khác với VDN (batch 16 làm hard giảm nhẹ), QTRAN hưởng lợi toàn diện: mixer phức tạp hơn cần batch lớn để ổn định gradient của aux loss.

## Kết luận
- **`vdn_qtran_geo_floor_b16` là cấu hình value-based tốt nhất từ trước tới giờ**: 0.976/0.944, 100% win, death 13.5%.
- Công thức: QTRAN + curriculum + guidance floors (0.2→0.02, 0.8→0.08) + batch 16.
- Đây là ứng viên nộp chính cho Subtask A nhánh value-based và rất cạnh tranh cho Subtask B.
- Hướng tiếp: quét batch 24/32 cho QTRAN và imitation 0.25 quanh điểm này.

### mappo_geo_combat — MAPPO + geometry imitation + combat preset (stack both levers)

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: linhkhanhtruong · kernel: `linhkhanhtruong/policy-mappo-geo-combat` · version: v1  
pulled: 11:30 08/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.002, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -0.2, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": 0.0, "ACTION_MASK": true, "ATK_REWARD": 0.4, "APPROACH_COEF": 0.4, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.0, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0}`  
training: 55.0 min  
S_B(hard policy) = 0.9733 · S_B(easy→hard policy) = 0.9546

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.00 | 1620.00 | 44 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 99.94 | 36.23 | 2.76 | 68 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 99.90 | 0.00 | 4046.00 | 89 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 99.19 | 25.85 | 3.84 | 210 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.98 | 0.00 | 4049.00 | 75 |
| easy_to_hard | base_policy | 50 | 100 | 0 | 0 | 98.17 | 43.53 | 2.26 | 234 |

# mappo_geo_combat — MAPPO + imitation + combat preset (valid)

Config: v13 curriculum, `GEO_IMIT_WEIGHT=0.2` + combat preset (mask, atk 0.4, dead -0.2, step -0.002, appr 0.4, attack 0). S_B = **0.973** (hard 0.973 / easy 0.964 / transfer 0.955).

## Kết quả
- Hard vs base: **win 100%**, kill 99.2%, death 25.9%, 210 bước → 0.973.
- Easy vs base: win 100%, kill 99.9%, death 36.2%, 68 bước → 0.964.
- Transfer vs base: win 100%, kill 98.2%, death 43.5%, 234 bước → 0.955.
- Vs random: 100% thắng, kill ~100%, 44–89 bước.

## Đánh giá
| Run | S_B hard | death | transfer |
|---|---:|---:|---:|
| **mappo_geo** (imitation thuần) | **0.981** | **17.8%** | 0.964 |
| **mappo_geo_combat** | 0.973 | 25.9% | 0.955 |
| mappo_ippo_geo_combat | 0.965 | 32.0% | 0.963 |
| mappo_heur13c_combat (không teacher) | 0.956 | 43.7% | 0.721 |

- Thêm combat preset vào bản imitation tốt nhất lại **giảm nhẹ** (0.981 → 0.973) vì death tăng 17.8% → 25.9%.
- Transfer cũng giảm nhẹ (0.964 → 0.955).
- Nghĩa là teacher đã cung cấp đủ hành vi chiến đấu; preset chỉ thêm phần thưởng tấn công khiến policy liều hơn.

## Kết luận
- Ứng viên số 1 vẫn là **`mappo_geo`** (0.981, death 17.8%, transfer 0.964).
- Combat preset chỉ nên bật khi **không có teacher** (0.956) hoặc cho IPPO (0.965).

### mappo_geo_sym_floor — MAPPO imitation 0.2 with floor 0.02 + symplay

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: linhkhanhtruong · kernel: `linhkhanhtruong/policy-mappo-geo-sym-floor` · version: v1  
pulled: 22:50 10/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.0, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.02, "GEO_RANK_MIN": 0.0, "FEATURE_Q": false, "NSTEP": 1, "DUELING_Q": false, "GEO_RANK_MIN_VISIBLE": 0.0, "GEO_RANK_MIN_HIDDEN": 0.0, "HP_SWING_WEIGHT": 0.0, "LR_END": 0.0, "AUX_LOSS_WEIGHT": 0.0, "ACTOR_FEATURES": false, "ACTOR_QUADS": false, "HARD_LEGAL": false, "GEO_WARM_FRAC": 0.0, "SYMPLAY": 0.5}`  
training: 55.0 min  
S_B(hard policy) = 0.9679 · S_B(easy→hard policy) = 0.9530

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 99.94 | 0.00 | 1619.00 | 85 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 95.56 | 39.94 | 2.39 | 328 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 99.88 | 0.00 | 4045.00 | 103 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 98.96 | 31.06 | 3.19 | 200 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.00 | 4050.00 | 68 |
| easy_to_hard | base_policy | 50 | 100 | 0 | 0 | 95.53 | 42.49 | 2.25 | 326 |

*Chờ Claude phân tích (analysis queue).*

### maddpg_combat_selfplay — MADDPG combat (teammate notebook) + self-play snapshots, easy 30 / hard 25

family: policy-based · algorithm: MADDPG  
protocol: valid (baseline-free training)  
opponent: selfplay  
account: phongnguyen0301 · kernel: `phongnguyen0301/policy-maddpg-combat-selfplay` · version: v1  
pulled: 02:21 02/12/26  
config: `{"EASY_MINUTES": 30.0, "HARD_MINUTES": 25.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.002, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.00025, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -0.2, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": 0.0, "ACTION_MASK": true, "ATK_REWARD": 0.4, "APPROACH_COEF": 0.4, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "selfplay", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "maddpg", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.9672 · S_B(easy→hard policy) = 0.4768

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.00 | 1620.00 | 134 |
| easy_to_easy | base_policy | 20 | 30 | 0 | 70 | 31.48 | 83.77 | 0.38 | 356 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.00 | 4050.00 | 52 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 100.00 | 32.79 | 3.05 | 65 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.95 | 0.00 | 4048.00 | 116 |
| easy_to_hard | base_policy | 50 | 50 | 0 | 50 | 43.83 | 67.04 | 0.65 | 381 |

# vdn_maddpg_combat_selfplay — MADDPG combat + self-play (valid)

Config: notebook MADDPG combat của thành viên (CombatActor + mask + reward chiến đấu), easy 30 / hard 25, đối thủ **self-play** (snapshot mới nhất của chính run, chụp mỗi 5 phút sau phút thứ 2, pool 5). S_B = **0.967** (hard 0.967 / easy 0.477). Training 3301 s.

## Tốt ở đâu
- **Hard vs base: thắng 100%, kill 100%, death chỉ 32.8%**, 65 bước → **S_B 0.967 — cao nhất trong toàn bộ các run hợp lệ** (vượt IPPO self-play 0.909 và b3025 0.933).
- **Không còn “đánh đổi quân”:** death 32.8% so với 66.8–73.3% ở các bản random-opponent; kill vẫn tuyệt đối → policy vừa thắng nhanh vừa giữ quân tốt hơn.
- Easy (transfer) vs base cũng cải thiện: thắng 50%, kill 43.8%, death 67.0% → S_B 0.477 (các bản random chỉ 0.22–0.26).
- Vs random hoàn hảo, episode ngắn (52–134 bước).

## Chưa tốt ở đâu
- Dòng easy vẫn là điểm yếu (0.477): actor easy thua 50% trước base.
- Mới có 1 seed; họ notebook này đã cho thấy phương sai rất lớn (0.19–0.93 giữa các seed), nên chưa thể khẳng định self-play ổn định.

## Nguyên nhân khả dĩ
- Self-play buộc policy đối phó với chính chiến thuật combat của mình → học giữ quân và phối hợp tốt hơn (death giảm một nửa), thay vì lao vào đổi quân trước random yếu.
- Đây là lần đầu self-play **có lợi** trong repo: các nhánh value-based/off-policy trước đây sụp vì replay buffer lỗi thời; ở đây MADDPG + combat reward + snapshot từ chính run (đúng luật) lại ổn định.

## Đề xuất (đã queue)
- `maddpg_combat_selfplay_seed1` — lặp seed 1 để kiểm định độ ổn định (ưu tiên cao).
- So sánh tiếp với `maddpg_combat_league` (đang chạy) để chọn giữa self-play và league cho submission.

### vdn_geo_shaping — VDN + geometry imitation/ranking + survivor/outcome rewards only

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: TrgDinKai · kernel: `trgdinkai/value-vdn-geo-shaping` · version: v1  
pulled: 11:40 08/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 2.0, "OUTCOME_BONUS": 0.6}`  
training: 55.0 min  
S_B(hard policy) = 0.9657 · S_B(easy→hard policy) = 0.0385

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 96.85 | 0.00 | 1569.00 | 491 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 38.89 | 100.00 | 0.39 | 111 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 25.11 | 0.00 | 1017.00 | 500 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 88.20 | 22.49 | 3.92 | 500 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 97.36 | 0.07 | 1314.33 | 460 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 35.70 | 97.16 | 0.37 | 178 |

# vdn_geo_shaping — VDN + guidance + survivor/outcome rewards only (valid)

Config: `VALUE_ALGO=vdn`, v13 curriculum, imitation 0.2 + ranking 0.8 + **chỉ survivor 2.0 / outcome 0.6** (không replay). S_B = **0.966** (hard 0.966 / easy 0.036).

## Kết quả
- Hard vs base: **win 100%**, kill 88.2%, **death 22.5%**, 500 bước → **0.966**.
- Easy vs base: **thua 100%**, kill 38.9%, death 100%, 111 bước → 0.036.
- Transfer vs base: **thua 100%**, kill 35.7%, death 97.2%, 178 bước → 0.033.
- Vs random: 100% thắng, kill 25–97%.

## Đánh giá: shaping giúp hard nhưng phá transfer
| VDN | S_B hard | S_B transfer | death hard |
|---|---:|---:|---:|
| **vdn_geo** (imitation + ranking) | 0.939 | **0.353** | 54.1% |
| **vdn_geo_shaping** (+ survivor/outcome) | **0.966** | **0.033** | **22.5%** |
| vdn_geo_replay (+ engagement replay) | 0.400 | 0.419 | 60.2% |
| vdn_geo_full (+ cả hai) | 0.262 | 0.107 | 9.8% |

- Shaping **giúp hard rõ rệt**: thắng 100%, death chỉ 22.5% (tốt nhất nhánh VDN), điểm 0.966.
- Nhưng **transfer sụp hoàn toàn** (thua 100%, death ~100%): policy hard chuyên biệt hoá theo phần thưởng sống sót, không chuyển được sang easy→hard.
- Điều này khác với mục tiêu Subtask B (cần policy làm việc ở cả hai setting).

## Kết luận
- **Shaping có lợi cho hard, replay có hại**: hai thành phần của bản "full" tác động ngược chiều.
- Nếu chỉ nộp **một policy hard**, `vdn_geo_shaping` 0.966 là lựa chọn value-based tốt nhất.
- Nếu cần **transfer**, `vdn_geo` (0.939/0.353) cân bằng hơn — dù transfer vẫn thấp; MAPPO `mappo_geo` (0.981/0.964) vẫn vượt trội ở cả hai.

### ippo_geo_combat — IPPO + geometry imitation + combat preset

family: policy-based · algorithm: IPPO  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: phongnguyen0301 · kernel: `phongnguyen0301/policy-ippo-geo-combat` · version: v1  
pulled: 10:36 08/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.002, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -0.2, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": 0.0, "ACTION_MASK": true, "ATK_REWARD": 0.4, "APPROACH_COEF": 0.4, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "local", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.0, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0}`  
training: 55.0 min  
S_B(hard policy) = 0.9655 · S_B(easy→hard policy) = 0.9630

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.00 | 1620.00 | 46 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 99.51 | 35.86 | 2.77 | 145 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 99.95 | 0.00 | 4048.00 | 65 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 97.48 | 32.02 | 3.04 | 280 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.95 | 0.00 | 4048.00 | 82 |
| easy_to_hard | base_policy | 50 | 100 | 0 | 0 | 98.96 | 35.98 | 2.75 | 196 |

# mappo_ippo_geo_combat — IPPO + imitation + combat preset (valid)

Config: `CRITIC_MODE=local`, v13 curriculum, `GEO_IMIT_WEIGHT=0.2` + full combat preset (mask, atk 0.4, dead -0.2, step -0.002, appr 0.4, attack 0). S_B = **0.965** (hard 0.965 / easy 0.964 / transfer 0.963).

## Kết quả
- Hard vs base: **win 100%**, kill 97.5%, death 32.0%, 280 bước → 0.965.
- Easy vs base: win 100%, kill 99.5%, death 35.9%, 145 bước → 0.964.
- Transfer vs base: win 100%, kill 99.0%, death 36.0%, 196 bước → 0.963.
- Vs random: 100% thắng, kill 100%, 46–82 bước.

## Đánh giá
| Run | S_B hard | death | transfer |
|---|---:|---:|---:|
| **mappo_geo** (MAPPO, imitation) | **0.981** | **17.8%** | 0.964 |
| **mappo_ippo_geo_combat** | 0.965 | 32.0% | **0.963** |
| mappo_ippo_geo (IPPO, imitation) | 0.961 | 36.7% | 0.964 |
| mappo_heur13c_combat (combat, không teacher) | 0.956 | 43.7% | 0.721 |

- Combat preset + imitation giúp IPPO tăng nhẹ so với imitation thuần (0.961 → 0.965) và giảm death (36.7% → 32.0%).
- **Cả 3 setting đều ≥0.963** — bản ổn định nhất về mặt transfer (ngang `mappo_geo`).
- Vẫn kém `mappo_geo` ở hard vì death cao hơn (32.0% vs 17.8%).

## Kết luận
- Stack imitation + combat preset **không vượt** bản imitation thuần của MAPPO (0.981) — preset chủ yếu giúp các bản không có teacher.
- Ứng viên nộp: `mappo_geo` (0.981) và `mappo_ippo_geo_combat` (0.965, transfer 0.963).

### mappo_geo_sym — MAPPO teacher imitation (0.2) + symplay (train both sides)

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: Viettran12 · kernel: `viettran12/policy-mappo-geo-sym` · version: v1  
pulled: 17:40 10/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.0, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.0, "GEO_RANK_MIN": 0.0, "FEATURE_Q": false, "NSTEP": 1, "DUELING_Q": false, "GEO_RANK_MIN_VISIBLE": 0.0, "GEO_RANK_MIN_HIDDEN": 0.0, "HP_SWING_WEIGHT": 0.0, "LR_END": 0.0, "AUX_LOSS_WEIGHT": 0.0, "ACTOR_FEATURES": false, "ACTOR_QUADS": false, "HARD_LEGAL": false, "GEO_WARM_FRAC": 0.0, "SYMPLAY": 0.5}`  
training: 55.0 min  
S_B(hard policy) = 0.9647 · S_B(easy→hard policy) = 0.9630

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.00 | 1620.00 | 56 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 99.51 | 33.70 | 2.95 | 189 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 99.88 | 0.00 | 4045.00 | 99 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 97.80 | 33.14 | 2.95 | 315 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.00 | 4050.00 | 58 |
| easy_to_hard | base_policy | 50 | 100 | 0 | 0 | 99.14 | 36.12 | 2.74 | 212 |

# mappo_geo_sym — MAPPO mappo_geo + symplay (valid)

Config: như `mappo_geo` (imitation 0.2, curriculum) + `SYMPLAY=0.5`. S_B = **0.965** (hard 0.965 / transfer 0.963).

## Kết quả — thắng 100% cả 3 setting
- Hard vs base: **win 100%**, kill 97.8%, death 33.1%, 315 bước → 0.965.
- Easy vs base: win 100%, kill 99.5%, death 33.7% → 0.973.
- Transfer vs base: **win 100%**, kill 99.1%, death 36.1% → 0.963.

## Đánh giá
| MAPPO | hard | transfer |
|---|---:|---:|
| **mappo_geo** (không symplay) | **0.981** | **0.964** |
| **mappo_geo_sym** | 0.965 | 0.963 |
| mappo_v19tech_sym | 0.954 | 0.948 |

- Symplay trên cấu hình kỷ lục **giảm hard nhẹ** (−0.016) và gần như giữ transfer (−0.001).
- Death hard 17.8% → 33.1%: train hai phe khiến policy chơi đều hai hướng nhưng bớt "tối ưu" cho vai đỏ mà eval dùng.

## Kết luận
- **Symplay không cải thiện S_B** trên cấu hình tốt nhất; kỷ lục `mappo_geo` 0.981/0.964 vẫn giữ.
- Đây là kỹ thuật duy nhất của v19 không gây hại lớn, nhưng cũng không có lợi — nên bỏ khỏi cấu hình nộp.
- Còn `ippo_geo_sym`, `geo_sym_floor` để hoàn tất.

### mappo_geo_imit03 — MAPPO + geometry imitation weight 0.3 (strength sweep)

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: phongnguyen0301 · kernel: `phongnguyen0301/policy-mappo-geo-imit03` · version: v1  
pulled: 15:39 08/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.3, "GEO_RANK_WEIGHT": 0.0, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0}`  
training: 55.0 min  
S_B(hard policy) = 0.9645 · S_B(easy→hard policy) = 0.9618

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.00 | 1620.00 | 64 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 97.10 | 40.06 | 2.42 | 433 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 99.95 | 0.00 | 4048.00 | 72 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 97.48 | 32.94 | 2.96 | 308 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.98 | 0.00 | 4049.00 | 86 |
| easy_to_hard | base_policy | 50 | 100 | 0 | 0 | 97.48 | 35.73 | 2.73 | 288 |

# mappo_geo_imit03 — MAPPO + imitation 0.3 (valid)

Config: v13 curriculum, `GEO_IMIT_WEIGHT=0.3` (tăng từ 0.2), không ranking/preset. S_B = **0.965** (hard 0.965 / easy 0.952 / transfer 0.952).

## Kết quả
- Hard vs base: **win 100%**, kill 97.5%, death 32.9%, 308 bước → 0.965.
- Easy vs base: win 100%, kill 97.1%, death 40.1%, 433 bước → 0.952.
- Transfer vs base: win 100%, kill 97.5%, death 35.7%, 288 bước → 0.952.
- Vs random: 100% thắng, kill 100%, 64–86 bước.

## Đánh giá: 0.2 là điểm ngọt
| imitation weight | S_B hard | death | transfer |
|---|---:|---:|---:|
| **0.2** (`mappo_geo`) | **0.981** | **17.8%** | **0.964** |
| 0.3 (`mappo_geo_imit03`) | 0.965 | 32.9% | 0.952 |

- Tăng trọng số imitation làm policy bám teacher mạnh hơn nhưng **mất cân bằng với GAE**: death tăng 17.8% → 32.9%, điểm giảm 0.981 → 0.965.
- Cả hai đều thắng 100% ở mọi setting; khác biệt nằm ở hiệu quả giữ quân.

## Kết luận
- Giữ **`GEO_IMIT_WEIGHT=0.2`** cho cấu hình nộp bài (`mappo_geo`, 0.981).
- Sweep 0.1 chưa thử; nếu muốn tối ưu thêm có thể chạy 0.1 nhưng lợi ích kỳ vọng nhỏ.

### ippo_geo_sym — IPPO teacher imitation + symplay

family: policy-based · algorithm: IPPO  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: TrgDinKai · kernel: `trgdinkai/policy-ippo-geo-sym` · version: v1  
pulled: 18:53 10/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "local", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.0, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.0, "GEO_RANK_MIN": 0.0, "FEATURE_Q": false, "NSTEP": 1, "DUELING_Q": false, "GEO_RANK_MIN_VISIBLE": 0.0, "GEO_RANK_MIN_HIDDEN": 0.0, "HP_SWING_WEIGHT": 0.0, "LR_END": 0.0, "AUX_LOSS_WEIGHT": 0.0, "ACTOR_FEATURES": false, "ACTOR_QUADS": false, "HARD_LEGAL": false, "GEO_WARM_FRAC": 0.0, "SYMPLAY": 0.5}`  
training: 55.0 min  
S_B(hard policy) = 0.9644 · S_B(easy→hard policy) = 0.9537

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 99.88 | 0.00 | 1618.00 | 97 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 96.05 | 45.56 | 2.11 | 393 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 99.95 | 0.00 | 4048.00 | 82 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 96.12 | 31.75 | 3.03 | 397 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.98 | 0.00 | 4049.00 | 68 |
| easy_to_hard | base_policy | 50 | 100 | 0 | 0 | 97.75 | 44.10 | 2.22 | 282 |

*Chờ Claude phân tích (analysis queue).*

### ippo_geo — IPPO + geometry teacher imitation

family: policy-based · algorithm: IPPO  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: linhkhanhtruong · kernel: `linhkhanhtruong/policy-ippo-geo` · version: v1  
pulled: 07:31 08/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "local", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.0, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0}`  
training: 55.0 min  
S_B(hard policy) = 0.9606 · S_B(easy→hard policy) = 0.9636

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.00 | 1620.00 | 42 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 97.04 | 40.19 | 2.41 | 367 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 99.98 | 0.00 | 4049.00 | 63 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 97.31 | 36.69 | 2.65 | 294 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.00 | 4050.00 | 51 |
| easy_to_hard | base_policy | 50 | 100 | 0 | 0 | 98.40 | 34.77 | 2.83 | 270 |

# mappo_ippo_geo — IPPO + geometry teacher imitation (valid)

Config: `CRITIC_MODE=local` (IPPO), `OPPONENT_MODE=heuristic13_curriculum`, `GEO_IMIT_WEIGHT=0.2`, shaping mặc định. S_B = **0.964** (hard 0.961 / transfer 0.964 / easy 0.951).

## Kết quả
- Hard vs base: **win 100%**, kill 97.3%, **death 36.7%**, 294 bước → 0.961.
- Easy vs base: win 100%, kill 97.0%, death 40.2%, 367 bước → 0.951.
- Transfer vs base: win 100%, kill 98.4%, death 34.8%, 270 bước → **0.964**.
- Vs random: 100% thắng, kill ~100%, 42–63 bước.

## Đánh giá
| Run | S_B hard | win | kill | death | transfer |
|---|---:|---:|---:|---:|---:|
| mappo_geo | **0.981** | 100% | 98.3% | 17.8% | 0.964 |
| **mappo_ippo_geo** | 0.961 | 100% | 97.3% | 36.7% | **0.964** |
| maddpg_combat_selfplay | 0.967 | 100% | 100% | 32.8% | 0.477 |
| mappo_heur13c_combat | 0.956 | 100% | 100% | 43.7% | 0.721 |

- IPPO (critic cục bộ) với cùng teacher gần đạt MAPPO: 0.961 vs 0.981 ở hard, và **transfer bằng nhau (0.964)**.
- So với IPPO không teacher (`ippo_heur13c` 0.914, death 36.8%) — imitation nâng kill từ 99% nhưng death giảm nhẹ; điểm cộng nằm ở tính ổn định: cả 3 setting đều >0.95.
- Death 34.8–40.2%: mất quân nhiều hơn MAPPO teacher (17.8%) nhưng vẫn giữ được thắng 100%.

## Kết luận
- Teacher guidance hiệu quả với **cả MAPPO lẫn IPPO**; IPPO là lựa chọn nhẹ hơn (không cần global critic) mà gần như tương đương.
- Hai cấu hình nộp bài tốt nhất hiện tại: `mappo_geo` (0.981, transfer 0.964) và `mappo_ippo_geo` (0.961/0.964).

### mappo_heur13c_combat — MAPPO + combat preset vs v13 curriculum

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: TrgDinKai · kernel: `trgdinkai/policy-mappo-heur13c-combat` · version: v1  
pulled: 23:43 07/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.002, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -0.2, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": 0.0, "ACTION_MASK": true, "ATK_REWARD": 0.4, "APPROACH_COEF": 0.4, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.9563 · S_B(easy→hard policy) = 0.7206

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 99.88 | 0.00 | 1618.00 | 94 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 100.00 | 49.94 | 2.00 | 51 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 99.95 | 0.02 | 4048.00 | 61 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 100.00 | 43.70 | 2.29 | 51 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.28 | 0.02 | 4021.00 | 240 |
| easy_to_hard | base_policy | 50 | 74 | 2 | 24 | 84.57 | 63.93 | 1.32 | 292 |

# mappo_heur13c_combat — MAPPO combat preset vs v13 curriculum (valid)

Config: combat preset (`ACTION_MASK`, `ATK_REWARD=0.4`, `DEAD_PENALTY=-0.2`, `STEP_REWARD=-0.002`, `APPROACH_COEF=0.4`, `ATTACK_PENALTY=0`) + `OPPONENT_MODE=heuristic13_curriculum`. S_B = **0.956** (hard 0.956 / easy 0.950).

## Kết quả
- Hard vs base: **win 100%**, kill 100.0%, death 43.7%, **51 bước** → 0.956.
- Easy vs base: win 100%, kill 100.0%, death 49.9%, 51 bước → 0.950.
- Transfer vs base: win 74%, draw 2%, thua 24%, kill 84.6%, death 63.9%, 292 bước → 0.721.
- Vs random: 100% thắng, kill ~100%, 61–240 bước.

## Đánh giá: kết quả tốt nhất của MAPPO
| Run | S_B hard | win | kill | death | len |
|---|---:|---:|---:|---:|---:|
| **mappo_heur13c_combat** | **0.956** | 100% | 100% | 43.7% | 51 |
| maddpg_combat_selfplay | 0.967 | 100% | 100% | 32.8% | — |
| mappo_rand_combat | 0.940 | 100% | 100% | 60.2% | 40 |
| mappo_heur2_combat | 0.873 | 94% | 9.3% | 3.9% | 500 |
| mappo_heur13c (không preset) | 0.830 | 88% | 98.5% | 80.6% | 151 |
| mappo_heur13 (v13 thuần) | 0.262 | 6% | 2.4% | 8.6% | 500 |

- Combat preset + curriculum v13 là tổ hợp **tốt nhất cho MAPPO**: vừa thắng 100%, vừa giữ quân tốt hơn `mappo_rand_combat` (death 43.7% vs 60.2%).
- Trận kết thúc cực nhanh (51 bước) — dứt điểm gọn, không kéo dài.
- Transfer vẫn là điểm yếu duy nhất (0.721), dù cao hơn hẳn bản không preset (0.425).

## Kết luận
- Đây là **ứng viên số 1 của nhóm cho Subtask A** (policy-based): `mappo` + combat preset + v13 curriculum, 25/30 phút, không dùng baseline trong train.
- Về tổng thể chỉ kém `maddpg_combat_selfplay` 0.967 (nhưng bản MADDPG đó death 32.8% — nhỉnh hơn ở khoản giữ quân, còn MAPPO có transfer tốt hơn nhiều: 0.721 vs 0.477).

### mappo_v19tech_sym — MAPPO v19 techniques + train both sides (symplay)

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: phongnguyen0301 · kernel: `phongnguyen0301/policy-mappo-v19tech-sym` · version: v1  
pulled: 16:17 10/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.15, "GEO_RANK_WEIGHT": 0.0, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.02, "GEO_RANK_MIN": 0.0, "FEATURE_Q": false, "NSTEP": 1, "DUELING_Q": false, "GEO_RANK_MIN_VISIBLE": 0.0, "GEO_RANK_MIN_HIDDEN": 0.0, "HP_SWING_WEIGHT": 0.0, "LR_END": 0.0, "AUX_LOSS_WEIGHT": 0.0, "ACTOR_FEATURES": true, "ACTOR_QUADS": true, "HARD_LEGAL": true, "GEO_WARM_FRAC": 0.15, "SYMPLAY": 0.5}`  
training: 55.1 min  
S_B(hard policy) = 0.9542 · S_B(easy→hard policy) = 0.9482

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 99.94 | 0.00 | 1619.00 | 96 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 99.07 | 45.80 | 2.16 | 237 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 99.95 | 0.00 | 4048.00 | 88 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 97.65 | 43.43 | 2.25 | 353 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.95 | 0.00 | 4048.00 | 79 |
| easy_to_hard | base_policy | 50 | 100 | 0 | 0 | 98.10 | 49.88 | 1.97 | 244 |

# mappo_v19tech_sym — MAPPO v19-techniques + symplay (valid)

Config: features + quad + hard mask + warm start + `SYMPLAY=0.5` (curriculum opponent). S_B = **0.954** (hard 0.954 / transfer 0.948).

## Kết quả — thắng 100% cả 3 setting
- Hard vs base: **win 100%**, kill 97.7%, death 43.4%, 353 bước → 0.954.
- Easy vs base: win 100%, kill 99.1%, death 45.8% → 0.951.
- Transfer vs base: **win 100%**, kill 98.1%, death 49.9% → 0.948.

## Đánh giá
| MAPPO | hard | transfer |
|---|---:|---:|
| **v19tech_sym** | **0.954** | **0.948** |
| v19tech | 0.953 | 0.944 |
| v19tech_full (league + sym) | 0.930 | 0.871 |
| v19tech_league | 0.851 | 0.783 |
| mappo_geo (kỷ lục) | **0.981** | **0.964** |

- Symplay **có lợi nhẹ** khi đối thủ là curriculum: +0.001 hard, +0.004 transfer, death giảm (43.4% như cũ nhưng ổn định hơn).
- Tác dụng rõ hơn khi ghép với league (+0.08 hard) — tức symplay chủ yếu **bù đắp** thiệt hại của đối thủ yếu, không phải đòn bẩy mạnh độc lập.

## Kết luận vòng 39 (port kỹ thuật v19 sang policy-based)

| Kỹ thuật | Tác dụng đo được |
|---|---|
| Features 33-dim + quadrant + hard mask + warm start | +0.0 so với mappo_geo? → **−0.028 hard**, −0.020 transfer |
| League4 + PFSP | **−0.10 hard** (hại) |
| Symplay | +0.001…+0.08 (tùy nền) — **trung tính đến có lợi nhẹ** |

- Bộ kỹ thuật v19 **không giúp policy-based của ta vượt teacher thuần**; tốt nhất là 0.954 vs kỷ lục 0.981.
- Giá trị thực của vòng này: xác nhận **features/mask/warm-start an toàn** (không phá như với value-based) và **league4/PFSP có hại** trong cả hai nhánh.
- Hướng còn lại đáng thử: `mappo_geo` (imitation 0.2, không features) **+ symplay**, vì symplay là kỹ thuật duy nhất không gây hại.

### mappo_v19tech — MAPPO + 33-dim action features + quadrant head + hard legality mask + teacher warm start

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: Viettran12 · kernel: `viettran12/policy-mappo-v19tech` · version: v1  
pulled: 15:37 10/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.15, "GEO_RANK_WEIGHT": 0.0, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.02, "GEO_RANK_MIN": 0.0, "FEATURE_Q": false, "NSTEP": 1, "DUELING_Q": false, "GEO_RANK_MIN_VISIBLE": 0.0, "GEO_RANK_MIN_HIDDEN": 0.0, "HP_SWING_WEIGHT": 0.0, "LR_END": 0.0, "AUX_LOSS_WEIGHT": 0.0, "ACTOR_FEATURES": true, "ACTOR_QUADS": true, "HARD_LEGAL": true, "GEO_WARM_FRAC": 0.15, "SYMPLAY": 0.0}`  
training: 55.0 min  
S_B(hard policy) = 0.9526 · S_B(easy→hard policy) = 0.9443

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 99.94 | 0.00 | 1619.00 | 73 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 100.00 | 51.30 | 1.95 | 51 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.00 | 4050.00 | 65 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 96.00 | 43.41 | 2.21 | 367 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.95 | 0.00 | 4048.00 | 76 |
| easy_to_hard | base_policy | 50 | 100 | 0 | 0 | 98.99 | 54.69 | 1.81 | 180 |

# mappo_v19tech — MAPPO + 33-dim action features + quadrant head + hard mask + warm start (valid)

Config: v13 curriculum, imitation 0.15 (warm start 15% budget ở weight 1.0, sàn 0.02), `ACTOR_FEATURES`, `ACTOR_QUADS`, `HARD_LEGAL`. S_B = **0.953** (hard 0.953 / transfer 0.944).

## Kết quả — thắng 100% cả 3 setting
- Hard vs base: **win 100%**, kill 96.0%, death 43.4%, 367 bước → 0.953.
- Easy vs base: win 100%, kill 100%, death 51.3%, **51 bước** → 0.951.
- Transfer vs base: **win 100%**, kill 99.0%, death 54.7% → 0.944.
- Vs random: 100% thắng, kill 100%, 65–76 bước.

## Đánh giá
| MAPPO | hard | transfer | death hard |
|---|---:|---:|---:|
| **mappo_geo** (imitation thuần) | **0.981** | **0.964** | 17.8% |
| **mappo_v19tech** | 0.953 | 0.944 | 43.4% |
| mappo_survival | 0.938 | 0.936 | 61.1% |
| mappo_heur13c_combat | 0.956 | 0.721 | 43.7% |

- Bộ kỹ thuật v19 **hoạt động ở mức khá**: 0.953/0.944, thắng 100% mọi setting, trận hard 367 bước (dài hơn hẳn mappo_geo 261 — đánh chậm mà chắc).
- Vẫn kém `mappo_geo` 0.028 ở hard và 0.020 ở transfer; death cao hơn (43.4% vs 17.8%).
- So với các bản trước, đây là **bản lai v19 tốt nhất cho MAPPO** (hơn survival +0.015 hard).

## Nhận xét
- Features + quad + hard mask + warm start **không phá** policy (khác FeatureQ thuần của value-based) — nhánh CNN vẫn giữ vai trò chính, feature chỉ bổ trợ.
- Warm-start imitation giúp khởi đầu nhanh (easy 51 bước) nhưng không vượt được bản imitation thuần dài hạn.

## Kết luận tạm
- Kỷ lục MAPPO vẫn là `mappo_geo` (0.981/0.964).
- Chờ 4 run còn lại — đặc biệt `v19tech_full` (league4 + symplay) xem phần đối thủ/train 2 phe có tạo khác biệt không.

### vdn_rankcond_b16 — VDN visibility-conditional ranking floors + batch 16 (v14)

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: Viettran12 · kernel: `viettran12/value-vdn-rankcond-b16` · version: v1  
pulled: 12:50 09/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 16, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.02, "GEO_RANK_MIN": 0.0, "FEATURE_Q": false, "NSTEP": 1, "DUELING_Q": false, "GEO_RANK_MIN_VISIBLE": 0.1, "GEO_RANK_MIN_HIDDEN": 0.02}`  
training: 55.0 min  
S_B(hard policy) = 0.9521 · S_B(easy→hard policy) = 0.5643

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 95.19 | 0.00 | 1542.00 | 500 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 90.37 | 73.58 | 1.23 | 479 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 98.81 | 0.00 | 4002.00 | 403 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 97.60 | 45.46 | 2.15 | 345 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 93.56 | 0.07 | 1263.00 | 500 |
| easy_to_hard | base_policy | 50 | 56 | 4 | 40 | 77.98 | 77.70 | 1.00 | 441 |

# vdn_rankcond_b16 — VDN visibility-conditional ranking floors + batch 16 (valid)

Config: như `vdn_qtran_floor_b16` nhưng VDN + **ranking floor phụ thuộc tầm nhìn**: 0.10 khi thấy địch, 0.02 khi không (kỹ thuật v14). S_B = **0.952** (hard 0.952 / transfer 0.564).

## Kết quả
- Hard vs base: **win 100%**, kill 97.6%, **death 45.5%**, 345 bước → **0.952**.
- Easy vs base: win 100%, kill 90.4%, death 73.6% → 0.884.
- Transfer vs base: win 56%, draw 4%, thua 40%, kill 78.0%, death 77.7% → 0.564.
- Vs random: 100% thắng.

## Đánh giá: kỹ thuật v14 **có tác dụng** với VDN, đổi transfer lấy hard
| VDN (floor + b16) | hard | transfer | death hard |
|---|---:|---:|---:|
| imit01_b16 (floors cố định) | 0.932 | **0.907** | 63.6% |
| **rankcond_b16 (floors theo tầm nhìn)** | **0.952** | 0.564 | **45.5%** |
| shaping | 0.966 | 0.033 | 22.5% |

- Ranking mạnh khi có địch + yếu khi không có địch cho **hard tốt hơn** (0.932 → 0.952) và **giữ quân tốt hơn** (death 63.6% → 45.5%).
- Nhưng transfer giảm mạnh (0.907 → 0.564): policy chuyên biệt hoá cho pha giao tranh, kém linh hoạt khi đổi setting.
- Đây là kỹ thuật port đầu tiên **vượt được baseline tương ứng** ở một cột (hard 0.952 > 0.932).

## Kết luận
- Conditional floors là kỹ thuật đáng giá của v14; nếu cần hard, `vdn_rankcond_b16` là lựa chọn VDN tốt thứ hai sau shaping (0.966).
- Có thể tinh chỉnh cặp floor (ví dụ 0.06/0.10) để cân bằng lại transfer — hướng cho vòng sau.
- Còn `qtran_rankcond_b16` để xem QTRAN có hưởng lợi tương tự không.

### ippo_v19tech — IPPO with the same v19 techniques

family: policy-based · algorithm: IPPO  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: TrgDinKai · kernel: `trgdinkai/policy-ippo-v19tech` · version: v1  
pulled: 16:15 10/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "local", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.15, "GEO_RANK_WEIGHT": 0.0, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.02, "GEO_RANK_MIN": 0.0, "FEATURE_Q": false, "NSTEP": 1, "DUELING_Q": false, "GEO_RANK_MIN_VISIBLE": 0.0, "GEO_RANK_MIN_HIDDEN": 0.0, "HP_SWING_WEIGHT": 0.0, "LR_END": 0.0, "AUX_LOSS_WEIGHT": 0.0, "ACTOR_FEATURES": true, "ACTOR_QUADS": true, "HARD_LEGAL": true, "GEO_WARM_FRAC": 0.15, "SYMPLAY": 0.0}`  
training: 55.0 min  
S_B(hard policy) = 0.9475 · S_B(easy→hard policy) = 0.9406

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.00 | 1620.00 | 64 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 99.26 | 52.28 | 1.90 | 190 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 99.95 | 0.00 | 4048.00 | 83 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 98.37 | 50.89 | 1.93 | 280 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.90 | 0.00 | 4046.00 | 103 |
| easy_to_hard | base_policy | 50 | 100 | 0 | 0 | 98.52 | 57.95 | 1.70 | 270 |

# mappo_ippo_v19tech — IPPO + bộ kỹ thuật v19 (valid)

Config: `CRITIC_MODE=local` + features 33-dim + quadrant head + hard mask + warm start (imit 0.15→0.02). S_B = **0.947** (hard 0.947 / transfer 0.941).

## Kết quả — thắng 100% cả 3 setting
- Hard vs base: **win 100%**, kill 98.4%, death 50.9%, 280 bước → 0.947.
- Easy vs base: win 100%, kill 99.3%, death 52.3% → 0.949.
- Transfer vs base: **win 100%**, kill 98.5%, death 58.0% → 0.941.

## Đánh giá
| Policy (cùng bộ kỹ thuật v19) | hard | transfer |
|---|---:|---:|
| MAPPO `mappo_v19tech` | **0.953** | **0.944** |
| **IPPO `mappo_ippo_v19tech`** | 0.947 | 0.941 |
| mappo_geo (kỷ lục, không kỹ thuật v19) | **0.981** | **0.964** |
| mappo_ippo_geo | 0.961 | 0.964 |

- IPPO gần bằng MAPPO với cùng kỹ thuật (0.947 vs 0.953), thắng 100% mọi setting.
- Vẫn dưới các bản không dùng kỹ thuật v19 (`mappo_geo` 0.981, `mappo_ippo_geo` 0.961).

## Kết luận
- Bộ kỹ thuật v19 **hoạt động ổn định cho cả MAPPO lẫn IPPO** (đều ~0.95, 100% win) nhưng **không vượt** cấu hình teacher thuần.
- Còn `v19tech_sym` — run cuối, quyết định symplay có phải đòn bẩy mới.

### maddpg_combat_seed2 — MADDPG combat (teammate notebook), 25/25 min, seed 2

family: policy-based · algorithm: MADDPG  
protocol: valid (baseline-free training)  
opponent: random  
account: phongnguyen0301 · kernel: `phongnguyen0301/policy-maddpg-combat-seed2` · version: v1  
pulled: 08:34 02/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 25.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.002, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.00025, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -0.2, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": 0.0, "ACTION_MASK": true, "ATK_REWARD": 0.4, "APPROACH_COEF": 0.4, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "random", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "maddpg", "DETERMINISTIC_EVAL": false}`  
training: 50.0 min  
S_B(hard policy) = 0.9424 · S_B(easy→hard policy) = 0.4657

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.06 | 1620.00 | 37 |
| easy_to_easy | base_policy | 20 | 50 | 0 | 50 | 86.05 | 86.67 | 0.99 | 440 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 99.98 | 0.05 | 2024.50 | 51 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 97.06 | 54.67 | 1.78 | 404 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.95 | 0.07 | 1349.33 | 93 |
| easy_to_hard | base_policy | 50 | 46 | 0 | 54 | 78.91 | 81.26 | 0.97 | 344 |

# vdn_maddpg_combat_seed2 — combat MADDPG 25/25, seed 2 (valid)

Config: notebook MADDPG combat của thành viên, easy 25 / hard 25, `TRAIN_SEED=2`. S_B = **0.942** (hard 0.942 / easy 0.466).

## Kết quả
- Hard vs base: **thắng 100%**, kill 97.1%, death 54.7%, 404 bước → 0.942.
- Easy (transfer) vs base: thắng 46%, kill 78.9%, death 81.3% → 0.466.
- Vs random: 100% win, kill ~100%, 37–93 bước.

## Bức tranh seed của cấu hình 25/25 (random opponent)
| seed | S_B hard | S_B transfer |
|---|---|---|
| 0 | 0.607 | 0.222 |
| 1 | 0.930 | 0.264 |
| 2 | **0.942** | **0.466** |

- **2/3 seed đạt ≥0.93**, 1 seed kém (0.607) → tỉ lệ “trúng” ~2/3, trung bình hard ≈ 0.83.
- So với self-play (0.967 và 0.859 qua 2 seed): random-opponent có đỉnh cao hơn nhưng đuôi thấp hơn; self-play ổn định hơn.
- Dòng transfer vẫn là điểm yếu (0.22–0.47), không phụ thuộc seed.

## Kết luận
- 0.93–0.97 là năng lực **có thật nhưng xác suất**: cứ 3 seed thì ~2 đạt, 1 sụp.
- Chiến lược nộp bài hợp lý: chạy nhiều seed, chọn seed tốt dựa trên val không dùng base (ví dụ đánh giá trên random + self-play snapshots), hoặc dùng self-play để giảm phương sai.

### mappo_rand_combat — MAPPO random + full combat preset (mask, atk 0.4, dead -0.2, step -0.002, approach 0.4)

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: random  
account: phongnguyen0301 · kernel: `phongnguyen0301/policy-mappo-rand-combat` · version: v1  
pulled: 05:37 02/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.002, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -0.2, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": 0.0, "ACTION_MASK": true, "ATK_REWARD": 0.4, "APPROACH_COEF": 0.4, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "random", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.9398 · S_B(easy→hard policy) = 0.6580

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.25 | 405.00 | 32 |
| easy_to_easy | base_policy | 20 | 85 | 5 | 10 | 98.27 | 80.19 | 1.23 | 139 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.07 | 1350.00 | 36 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 100.00 | 60.20 | 1.66 | 40 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.93 | 0.15 | 674.50 | 96 |
| easy_to_hard | base_policy | 50 | 68 | 2 | 30 | 91.85 | 85.90 | 1.07 | 306 |

# mappo_rand_combat — MAPPO random + combat preset port từ notebook thành viên (valid)

Config: `ACTION_MASK=True`, `ATK_REWARD=0.4`, `DEAD_PENALTY=-0.2`, `STEP_REWARD=-0.002`, `APPROACH_COEF=0.4`, `ATTACK_PENALTY=0.0`, đối thủ random, budget mặc định 25/30. S_B = **0.940** (hard 0.940 / easy 0.658).

## Kết quả
- Hard vs base: **thắng 100%, kill 100%, death 60.2%, chỉ 40 bước** → S_B 0.940.
- Easy (transfer) vs base: thắng 68%, thua 30%, kill 91.9%, death 85.9% → 0.658.
- Vs random: 100% win, kill 100%, death 0.07%, episode 32–96 bước.

## Ý nghĩa
- **Đây là kết quả cao nhất trong code của mình** và gần đỉnh MADDPG-combat của thành viên (0.967 self-play / 0.933 random).
- Combat preset (mask + thưởng đánh dày + phạt chết nhẹ + approach mạnh) chuyển sang MAPPO gần như nguyên vẹn: hard 100% win chỉ sau 40 bước — tấn công quyết liệt và hiệu quả hơn hẳn cấu hình cũ (`mappo_rand` 0.472, `rand_nopen` 0.695).
- Dòng easy-transfer 0.658 tốt hơn nhiều so với self-play IPPO combat (0.401), nhưng vẫn là điểm yếu chung của mọi run combat.

## So sánh tổng hợp (hợp lệ)
| run | S_B hard | S_B transfer |
|---|---|---|
| MADDPG combat selfplay (notebook ngoài) | 0.967 | 0.477 |
| **MAPPO rand_combat (code mình)** | **0.940** | **0.658** |
| MADDPG combat 30/25 random | 0.933 | 0.828 |
| IPPO selfplay combat | 0.923 | 0.401 |
| IPPO selfplay step01 (baseline cũ) | 0.909 | – |

## Đề xuất (đã queue)
- `mappo_rand_combat_b3025` — cùng preset nhưng easy 30 / hard 25 (đổi ngân sách về phía easy như notebook thành viên): nhắm nâng dòng transfer 0.658.
- Kết quả `vdn_qmix_scale81_combat` (đang chạy) sẽ cho biết preset này có cứu được nhánh value-based không.

### vdn_geo_imit01 — VDN combo with imitation weight 0.1

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13  
account: Viettran12 · kernel: `viettran12/value-vdn-geo-imit01` · version: v1  
pulled: 07:35 09/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.1, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.01, "GEO_RANK_MIN": 0.08, "FEATURE_Q": false, "NSTEP": 1}`  
training: 55.1 min  
S_B(hard policy) = 0.9390 · S_B(easy→hard policy) = 0.7665

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 96.98 | 0.00 | 1571.00 | 470 |
| easy_to_easy | base_policy | 20 | 80 | 0 | 20 | 98.64 | 91.11 | 1.08 | 105 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 99.14 | 0.00 | 4015.00 | 325 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 98.54 | 59.51 | 1.66 | 298 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 96.81 | 0.00 | 3921.00 | 475 |
| easy_to_hard | base_policy | 50 | 82 | 0 | 18 | 97.73 | 87.23 | 1.12 | 167 |

# vdn_geo_imit01 — VDN combo with imitation 0.1 (valid)

Config: v13-only opponent + floors (imitation 0.1→0.01, ranking 0.8→0.08). S_B = **0.939** (hard 0.939 / transfer 0.767).

## Kết quả
- Hard vs base: **win 100%**, kill 98.5%, **death 59.5%**, 298 bước → **0.939**.
- Easy vs base: win 80%, kill 98.6%, death 91.1%, 105 bước → 0.748.
- Transfer vs base: **win 82%**, kill 97.7%, death 87.2% → **0.767**.
- Vs random: 100% thắng, kill 97–99%.

## Đánh giá: dung hoà được hai đòn bẩy bằng cách hạ imitation
| VDN | hard | transfer | death hard |
|---|---:|---:|---:|
| vdn_geo (baseline) | 0.939 | 0.353 | 54.1% |
| vdn_geo_combo (imit 0.2, sàn + v13) | 0.814 | 0.716 | 89.1% |
| **vdn_geo_imit01 (imit 0.1, sàn + v13)** | **0.939** | **0.767** | 59.5% |

- **Cùng cấu hình combo** nhưng imitation 0.2 → 0.1: hard từ 0.814 lên **0.939**, transfer 0.716 → 0.767, death 89.1% → **59.5%**.
- Đây là cấu hình **cân bằng tốt nhất của VDN**: giữ được đỉnh hard (0.939) đồng thời transfer gấp đôi baseline (0.767).
- Xác nhận nguyên nhân combo thất bại trước đó: **imitation quá mạnh** + đối thủ quá mạnh + sàn → policy all-in. Hạ imitation là chìa khoá.

## Kết luận
- `vdn_geo_imit01` là **ứng viên VDN tốt nhất**: 0.939 hard / 0.767 transfer.
- So với `vdn_qtran_geo_floor` (0.927/0.934): QTRAN vẫn tốt hơn về transfer, VDN tốt hơn về hard.
- Bài học tổng: không phải "không thể kết hợp" mà là **phải cân bằng cường độ** — imitation weight là núm điều chỉnh chính.

### vdn_geo — VDN + geometry teacher imitation/ranking (no extra shaping)

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: TrgDinKai · kernel: `trgdinkai/value-vdn-geo` · version: v1  
pulled: 06:35 08/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0}`  
training: 55.1 min  
S_B(hard policy) = 0.9389 · S_B(easy→hard policy) = 0.3529

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 14.63 | 0.00 | 237.00 | 500 |
| easy_to_easy | base_policy | 20 | 75 | 15 | 10 | 4.88 | 2.41 | 2.03 | 500 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 34.00 | 0.00 | 1377.00 | 500 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 93.01 | 54.15 | 1.72 | 471 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 22.47 | 0.02 | 910.00 | 500 |
| easy_to_hard | base_policy | 50 | 18 | 28 | 54 | 7.11 | 10.25 | 0.69 | 494 |

# vdn_geo — VDN + geometry teacher (imitation + ranking) (valid)

Config: `VALUE_ALGO=vdn`, `OPPONENT_MODE=heuristic13_curriculum`, `GEO_IMIT_WEIGHT=0.2`, `GEO_RANK_WEIGHT=0.8`, **không** engagement replay / survivor-outcome shaping. S_B = **0.939** (hard 0.939 / easy 0.763).

## Kết quả
- Hard vs base: **win 100%**, kill 93.0%, death 54.1%, 471 bước → 0.939.
- Easy vs base: win 75%, draw 15%, thua 10%, kill 4.9%, death 2.4% → 0.763.
- Transfer vs base: win 18%, draw 28%, thua 54%, kill 7.1%, death 10.2% → 0.353.
- Vs random: 100% thắng cả 3 setting, kill 15–34%.

## Đánh giá: bước nhảy lớn nhất của nhánh value-based
| Run (VDN) | S_B hard | win | kill | death |
|---|---:|---:|---:|---:|
| **vdn_geo** (imitation + ranking) | **0.939** | 100% | 93.0% | 54.1% |
| `vdn_heur13c` (v13 curriculum) | 0.250 | 4% | 2.4% | 20.6% |
| `vdn_combat` (combat + random) | 0.434 | 0% | 0% | ~0% |
| `vdn_maddpg_heur` (MADDPG, draw) | 0.459 | 0% | 0% | 1.2% |
| `vdn_heur13` / `vdn_heur2` | 0.071 / 0.108 | 0–6% | — | — |

- Chỉ thêm **aux loss imitation + ranking từ teacher** (không đổi đối thủ, không thêm shaping) đã đưa VDN từ 0.25 lên **0.939** — vượt trần cũ 0.459 gấp đôi, và tiệm cận bản gốc của nhóm bạn (v4 0.943).
- Lần đầu nhánh VDN **thắng 100% trước staff** với kill 93% (không phải nhờ hoà).
- Death 54.1% ở hard: vẫn đánh đổi quân, nhưng giờ đổi được thắng lợi.

## Kết luận
- Xác nhận chẩn đoán trước đó: value-based **không thiếu đối thủ, thiếu tín hiệu học**; teacher guidance chính là tín hiệu đó.
- `vdn_geo` là ứng viên value-based số 1 của nhóm (0.939), chỉ kém `maddpg_combat_selfplay` 0.967 và `mappo_heur13c_combat` 0.956.
- Các run `*_geo_full` (thêm engagement replay + survivor/outcome) đang chạy để xem có vượt 0.94 không.

### qtran_v19cfg — QTRAN with the v19 recipe (floors, batch 24, replay 4096, n-step 3, full shaping, LR decay)

family: value-based · algorithm: QTRAN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: TrgDinKai · kernel: `trgdinkai/value-qtran-v19cfg` · version: v1  
pulled: 12:00 10/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 24, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 4096, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qtran", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.15, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 2.0, "OUTCOME_BONUS": 0.6, "GEO_IMIT_MIN": 0.02, "GEO_RANK_MIN": 0.0, "FEATURE_Q": false, "NSTEP": 3, "DUELING_Q": false, "GEO_RANK_MIN_VISIBLE": 0.03, "GEO_RANK_MIN_HIDDEN": 0.08, "HP_SWING_WEIGHT": 0.8, "LR_END": 5e-05}`  
training: 55.1 min  
S_B(hard policy) = 0.9380 · S_B(easy→hard policy) = 0.3362

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 99.69 | 0.00 | 1615.00 | 237 |
| easy_to_easy | base_policy | 20 | 35 | 0 | 65 | 89.26 | 95.80 | 0.93 | 246 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 96.20 | 0.00 | 3896.00 | 484 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 98.84 | 60.89 | 1.62 | 214 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.73 | 0.00 | 4039.00 | 242 |
| easy_to_hard | base_policy | 50 | 30 | 2 | 68 | 81.83 | 93.65 | 0.87 | 289 |

# vdn_qtran_v19cfg — QTRAN với công thức v19 (valid)

Config: QTRAN + floors 0.03/0.08, batch 24, replay 4096, NSTEP 3, survivor 2.0, outcome 0.6, HP-swing 0.8, LR decay. S_B = **0.938** (hard 0.938 / transfer 0.336).

## Kết quả
- Hard vs base: **win 100%**, kill 98.8%, death 60.9%, 214 bước → 0.938.
- Easy vs base: win 35%, kill 89.3%, death 95.8% → 0.372.
- Transfer vs base: **thua 68%**, kill 81.8%, death 93.7% → 0.336.
- Vs random: 100% thắng.

## Đánh giá
| QTRAN | hard | transfer |
|---|---:|---:|
| **`qtran_floor_b16`** (kỷ lục) | **0.976** | **0.944** |
| `qtran_rankcond_b16` | 0.925 | 0.918 |
| **`qtran_v19cfg`** | 0.938 | **0.336** |

- Hard gần bằng baseline (0.938 vs 0.976) nhưng **transfer sụp** (0.336 vs 0.944) — cùng mô-típ VDN.
- Kết hợp n-step 3 + replay 4096 không mang lại lợi ích; giống hệt kết luận cũ: **n-step của họ cần aux head per-action để ổn định**, thiếu phần đó thì phá transfer.

## Kết luận sơ bộ vòng 36
- Hai run v19cfg (VDN 0.889, QTRAN 0.938) đều **dưới kỷ lục** và phá transfer.
- Giả thuyết chính xác hoá: công thức v19 = (feature+CNN hybrid) + (aux return head) + (n-step) + (replay lớn) + (PFSP/symplay); port thiếu aux head thì n-step phản tác dụng.
- Chờ `bigreplay` (không shaping) để xác nhận n-step là thủ phạm, và `mappo_survival` cho policy-based.

### mappo_survival — MAPPO + survivor/outcome/HP-swing shaping + LR decay

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: Viettran12 · kernel: `viettran12/policy-mappo-survival` · version: v1  
pulled: 12:06 10/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.0, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 2.0, "OUTCOME_BONUS": 0.6, "GEO_IMIT_MIN": 0.02, "GEO_RANK_MIN": 0.0, "FEATURE_Q": false, "NSTEP": 1, "DUELING_Q": false, "GEO_RANK_MIN_VISIBLE": 0.0, "GEO_RANK_MIN_HIDDEN": 0.0, "HP_SWING_WEIGHT": 0.8, "LR_END": 5e-05}`  
training: 55.0 min  
S_B(hard policy) = 0.9375 · S_B(easy→hard policy) = 0.9358

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 99.81 | 0.00 | 1617.00 | 126 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 98.70 | 64.44 | 1.53 | 318 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 99.95 | 0.00 | 4048.00 | 87 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 98.59 | 61.06 | 1.61 | 307 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.80 | 0.00 | 4042.00 | 119 |
| easy_to_hard | base_policy | 50 | 100 | 0 | 0 | 99.19 | 63.38 | 1.56 | 242 |

# mappo_survival — MAPPO + survivor/outcome/HP-swing + LR decay (valid)

Config: MAPPO v13 curriculum, imitation 0.2 (floor 0.02), `SURVIVOR_TRADE_WEIGHT=2.0`, `OUTCOME_BONUS=0.6`, `HP_SWING_WEIGHT=0.8`, `LR 3e-4→5e-5`. S_B = **0.938** (hard 0.938 / transfer 0.936).

## Kết quả — thắng 100% ở cả 3 setting
- Hard vs base: **win 100%**, kill 98.6%, death 61.1%, 307 bước → 0.938.
- Easy vs base: win 100%, kill 98.7%, death 64.4% → 0.937.
- Transfer vs base: **win 100%**, kill 99.2%, death 63.4% → **0.936**.
- Vs random: 100% thắng, kill ~100%.

## Đánh giá
| MAPPO | hard | transfer | death hard |
|---|---:|---:|---:|
| **mappo_geo** (imitation thuần) | **0.981** | **0.964** | 17.8% |
| mappo_survival (shaping + LR decay) | 0.938 | 0.936 | 61.1% |
| mappo_heur13c_combat | 0.956 | 0.721 | 43.7% |

- Shaping kiểu v19 **giảm cả hai cột** so với `mappo_geo`: hard 0.981 → 0.938, transfer 0.964 → 0.936.
- Death hard tăng mạnh (17.8% → 61.1%): survivor-margin khuyến khích trao đổi quân, trong khi teacher thuần của ta vốn giữ quân tốt hơn.
- Điểm cộng: **100% thắng cả 3 setting**, ổn định cao; nhưng không vượt kỷ lục.

## Kết luận
- Reward shaping kiểu v19 **không cải thiện MAPPO** của ta — hợp với nhận xét trước đó: teacher imitation đã cung cấp tín hiệu tốt hơn shaping thủ công.
- Chờ `mappo_survival_v13` và các run aux/value để hoàn tất vòng 36–37.
- Vòng 37 (aux return head) là hướng port đúng còn lại; n-step/replay/shaping đều đã bị loại.

### qtran_aux — QTRAN + per-action auxiliary return head + floors + batch 16

family: value-based · algorithm: QTRAN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: phongnguyen0301 · kernel: `phongnguyen0301/value-qtran-aux` · version: v1  
pulled: 14:00 10/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 16, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qtran", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.02, "GEO_RANK_MIN": 0.08, "FEATURE_Q": false, "NSTEP": 1, "DUELING_Q": false, "GEO_RANK_MIN_VISIBLE": 0.0, "GEO_RANK_MIN_HIDDEN": 0.0, "HP_SWING_WEIGHT": 0.0, "LR_END": 0.0, "AUX_LOSS_WEIGHT": 0.2}`  
training: 55.1 min  
S_B(hard policy) = 0.9341 · S_B(easy→hard policy) = 0.9285

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 97.53 | 0.00 | 1580.00 | 481 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 98.02 | 52.41 | 1.87 | 249 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 98.52 | 0.00 | 3990.00 | 405 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 98.81 | 64.72 | 1.53 | 236 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 96.64 | 0.00 | 3914.00 | 496 |
| easy_to_hard | base_policy | 50 | 98 | 0 | 2 | 97.04 | 52.57 | 1.85 | 312 |

# vdn_qtran_aux — QTRAN + aux return head per-action (valid)

Config: QTRAN + floors 0.02/0.08, batch 16, aux loss 0.2 (aux target 1-bước). S_B = **0.934** (hard 0.934 / transfer 0.928).

## Kết quả
- Hard vs base: **win 100%**, kill 98.8%, death 64.7%, 236 bước → 0.934.
- Easy vs base: win 100%, kill 98.0%, death 52.4% → 0.948.
- Transfer vs base: **win 98%**, kill 97.0%, death 52.6% → 0.928.
- Vs random: 100% thắng.

## Đánh giá
| QTRAN | hard | transfer |
|---|---:|---:|
| **qtran_floor_b16** (kỷ lục) | **0.976** | **0.944** |
| **qtran_aux** | 0.934 | 0.928 |
| qtran_rankcond_b16 | 0.925 | 0.918 |

- Aux head sát kỷ lục (0.934/0.928 vs 0.976/0.944) và **thắng 100% ở hard**, nhưng không vượt.
- Chênh lệch chủ yếu ở death hard (64.7% vs 13.5% của bản kỷ lục) — bản kỷ lục giữ quân tốt hơn hẳn.
- Như với VDN: aux target 1-bước không tạo tín hiệu mới đủ mạnh; v19 dùng aux n-step.

## Kết luận tạm
- Aux head **an toàn** (không phá như n-step) nhưng **không cải thiện**.
- Hai run còn lại của vòng: `vdn_aux_b24`, `vdn_qtran_aux_b24` (scale replay lớn), `vdn_qtran_aux_shaping` (aux + shaping) — nếu vẫn dưới 0.976 thì chốt: v19 không port được.

### qtran_geo_floor — QTRAN + guidance decaying to floors 0.02/0.08

family: value-based · algorithm: QTRAN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: Viettran12 · kernel: `viettran12/value-qtran-geo-floor` · version: v1  
pulled: 04:18 09/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qtran", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.02, "GEO_RANK_MIN": 0.08}`  
training: 55.0 min  
S_B(hard policy) = 0.9271 · S_B(easy→hard policy) = 0.9341

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 96.60 | 0.00 | 1565.00 | 476 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 97.90 | 63.83 | 1.53 | 354 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 98.62 | 0.00 | 3994.00 | 363 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 99.78 | 72.72 | 1.37 | 126 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 97.63 | 0.00 | 3954.00 | 456 |
| easy_to_hard | base_policy | 50 | 100 | 0 | 0 | 99.28 | 65.21 | 1.52 | 172 |

# vdn_qtran_geo_floor — QTRAN + guidance floors (valid)

Config: `VALUE_ALGO=qtran`, v13 curriculum, imitation 0.2→**0.02**, ranking 0.8→**0.08**. S_B = **0.934** (hard 0.927 / transfer 0.934).

## Kết quả — thắng 100% ở cả ba setting
- Hard vs base: **win 100%**, kill 99.8%, death 72.7%, 126 bước → 0.927.
- Easy vs base: win 100%, kill 97.9%, death 63.8%, 354 bước → 0.934.
- Transfer vs base: **win 100%**, kill 99.3%, death 65.2%, 172 bước → **0.934**.
- Vs random: 100% thắng, kill 97–99%.

## Đánh giá: sàn guidance lại thắng
| QTRAN | S_B hard | S_B transfer |
|---|---:|---:|
| vdn_qtran_geo (decay về 0) | 0.930 | 0.673 |
| **vdn_qtran_geo_floor (sàn)** | **0.927** | **0.934** |
| vdn_qtran_geo_full (replay+shaping) | 0.484 | 0.189 |

- Hard giữ nguyên (0.927 vs 0.930) nhưng **transfer tăng 0.673 → 0.934** — mức transfer cao nhất toàn dự án (vượt cả `mappo_geo` 0.964? không, 0.934 < 0.964, nhưng là cao nhất của value-based).
- **Thắng 100% ở cả easy, hard và transfer** — lần đầu một model value-based của ta làm được điều này.
- Death 64–73%: vẫn đánh đổi quân nhưng thắng tuyệt đối.

## Kết luận
- **Sàn guidance là cải tiến cấu trúc quan trọng nhất của vòng 30**, tác dụng với cả VDN và QTRAN, chủ yếu ở transfer.
- Ứng viên value-based tốt nhất hiện tại: **`vdn_qtran_geo_floor`** (0.927 hard / 0.934 transfer, 100% win).
- Chờ `vdn_qtran_geo_b16`, `vdn_qtran_featq` để hoàn tất bức tranh.

### mappo_survival_v13 — MAPPO survival shaping vs v13-only opponent

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: heuristic13  
account: TrgDinKai · kernel: `trgdinkai/policy-mappo-survival-v13` · version: v1  
pulled: 12:08 10/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.0, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 2.0, "OUTCOME_BONUS": 0.6, "GEO_IMIT_MIN": 0.02, "GEO_RANK_MIN": 0.0, "FEATURE_Q": false, "NSTEP": 1, "DUELING_Q": false, "GEO_RANK_MIN_VISIBLE": 0.0, "GEO_RANK_MIN_HIDDEN": 0.0, "HP_SWING_WEIGHT": 0.8, "LR_END": 5e-05}`  
training: 55.0 min  
S_B(hard policy) = 0.9332 · S_B(easy→hard policy) = 0.8601

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 99.81 | 0.00 | 1617.00 | 189 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 99.14 | 71.48 | 1.39 | 238 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 99.21 | 0.00 | 4018.00 | 297 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 99.58 | 66.40 | 1.50 | 152 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.21 | 0.00 | 4018.00 | 252 |
| easy_to_hard | base_policy | 50 | 92 | 0 | 8 | 97.43 | 73.36 | 1.33 | 260 |

# mappo_survival_v13 — MAPPO survival shaping vs v13-only opponent (valid)

Config: như `mappo_survival` nhưng `OPPONENT_MODE=heuristic13` (v13 thuần). S_B = **0.933** (hard 0.933 / transfer 0.860).

## Kết quả
- Hard vs base: **win 100%**, kill 99.6%, death 66.4%, 152 bước → 0.933.
- Easy vs base: win 100%, kill 99.1%, death 71.5% → 0.926.
- Transfer vs base: win 92%, kill 97.4%, death 73.4% → 0.860.

## Đánh giá
| MAPPO | đối thủ | hard | transfer |
|---|---|---:|---:|
| **mappo_geo** | curriculum | **0.981** | **0.964** |
| mappo_survival | curriculum | 0.938 | 0.936 |
| **mappo_survival_v13** | v13 thuần | 0.933 | 0.860 |

- Đổi sang v13 thuần **không cải thiện** khi đã có shaping (khác trường hợp imitation thuần: `vdn_geo_opp13` tăng transfer 0.353 → 0.777).
- Cả hai bản survival đều kém `mappo_geo` ở cả hai cột → shaping v19 không hợp MAPPO của ta.

## Kết luận
- Kỷ lục MAPPO vẫn là `mappo_geo` (0.981/0.964).
- Vòng 36–37 xác nhận: chỉ còn **aux return head** (đang chạy) là giả thuyết chưa bị bác bỏ.

### maddpg_combat_b3025 — MADDPG combat (teammate notebook), easy 30 / hard 25 min

family: policy-based · algorithm: MADDPG  
protocol: valid (baseline-free training)  
opponent: random  
account: phongnguyen0301 · kernel: `phongnguyen0301/policy-maddpg-combat-b3025` · version: v1  
pulled: 23:06 01/12/26  
config: `{"EASY_MINUTES": 30.0, "HARD_MINUTES": 25.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.002, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.00025, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -0.2, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": 0.0, "ACTION_MASK": true, "ATK_REWARD": 0.4, "APPROACH_COEF": 0.4, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "random", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "maddpg", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.9331 · S_B(easy→hard policy) = 0.8276

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.12 | 810.00 | 34 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 100.00 | 62.22 | 1.61 | 40 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.07 | 1350.00 | 34 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 99.90 | 66.79 | 1.50 | 69 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.93 | 0.07 | 1349.00 | 73 |
| easy_to_hard | base_policy | 50 | 88 | 0 | 12 | 96.81 | 73.26 | 1.32 | 161 |

# vdn_maddpg_combat_b3025 — MADDPG combat, easy 30 / hard 25 (valid)

Config: notebook của thành viên (`maddpg_discrete`, CombatActor + mask + reward chiến đấu), chỉ đổi budget `easy 30 min / hard 25 min`. S_B = **0.933** (hard 0.933 / easy 0.828). Training 3300 s.

## Tốt ở đâu
- **Hard vs base: thắng 100%**, kill 99.9%, death 66.8%, chỉ 69 bước → S_B 0.933.
- **Easy (transfer) vs base: thắng 88%**, kill 96.8%, death 73.3%, 161 bước → S_B 0.828 (trước đó chỉ 0.222).
- Vs random tuyệt đối: hard/easy/transfer đều 100% win, kill ~100%, death ~0.07%.
- **Đây là kết quả hợp lệ cao nhất từ trước tới nay**, vượt IPPO self-play step −0.01 (0.909) và bản 25/25 của chính notebook này (0.607).

## Chưa tốt ở đâu
- Death vs base vẫn cao (66.8% hard, 73.3% easy) — thắng bằng cách đánh đổi quân, đánh nhanh (69–161 bước).
- Nếu đối thủ giỏi hơn base hiện tại, chiến thuật “lao vào” có thể bị trừng phạt.

## Nguyên nhân: +5 phút cho easy đổi toàn bộ cục diện
- Easy là map cố định → policy học combat nhanh; 30 phút đủ để hội tụ kỹ năng tấn công/phối hợp.
- Hard map ngẫu nhiên nhưng chỉ cần 25 phút: policy khởi đầu từ hành vi tốt hơn (không cần học lại từ đầu), kết quả hard vẫn 100% win.
- Ở bản 25/25, actor easy yếu (0.222) kéo S_B xuống 0.607; +5 phút cho easy nâng cả hai dòng.
- Xác nhận: **phân bổ thời gian là đòn bẩy mạnh nhất** đối với notebook combat này, mạnh hơn mọi thay đổi hyperparameter đã thử.

## Đề xuất (đã queue)
- `maddpg_combat_b3520` — easy 35 / hard 20 (tổng 55 phút): kiểm tra xu hướng “tăng thời gian easy còn cải thiện”.
- `maddpg_combat_b3025_seed1` — cùng cấu hình, seed 1: kiểm định độ ổn định của 0.933.

### vdn_geo_imit01_b16 — VDN imitation 0.1 + floors + v13-only + batch 16

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13  
account: Viettran12 · kernel: `viettran12/value-vdn-geo-imit01-b16` · version: v1  
pulled: 08:45 09/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 16, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.1, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.01, "GEO_RANK_MIN": 0.08, "FEATURE_Q": false, "NSTEP": 1}`  
training: 55.1 min  
S_B(hard policy) = 0.9324 · S_B(easy→hard policy) = 0.9070

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 97.78 | 0.00 | 1584.00 | 484 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 99.94 | 74.38 | 1.34 | 88 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 98.79 | 0.00 | 4001.00 | 370 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 96.07 | 63.63 | 1.51 | 399 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 98.22 | 0.00 | 3978.00 | 428 |
| easy_to_hard | base_policy | 50 | 98 | 0 | 2 | 98.84 | 75.85 | 1.30 | 173 |

# vdn_geo_imit01_b16 — VDN imitation 0.1 + floors + v13-only + batch 16 (valid)

Config: v13-only opponent, floors (imitation 0.1→0.01, ranking 0.8→0.08), `VDN_BATCH=16`. S_B = **0.932** (hard 0.932 / transfer **0.907**).

## Kết quả
- Hard vs base: **win 100%**, kill 96.1%, **death 63.6%**, 399 bước → **0.932**.
- Easy vs base: **win 100%**, kill 99.9%, death 74.4%, 88 bước → 0.926.
- Transfer vs base: **win 98%**, kill 98.8%, death 75.9% → **0.907**.
- Vs random: 100% thắng, kill 98–99%.

## Đánh giá: cấu hình VDN cân bằng tốt nhất
| VDN | hard | transfer | death hard |
|---|---:|---:|---:|
| vdn_geo_imit01 (batch 8) | **0.939** | 0.767 | 59.5% |
| **vdn_geo_imit01_b16 (batch 16)** | 0.932 | **0.907** | 63.6% |
| vdn_geo_imit015 | 0.781 | 0.875 | 89.2% |
| vdn_geo_b16_floor | 0.705 | 0.865 | — |
| vdn_qtran_geo_floor | 0.927 | **0.934** | 72.7% |

- Batch 16 cộng với lại giúp transfer **0.767 → 0.907** mà hard gần như không đổi (0.939 → 0.932) — đây là lần đầu một cấu hình VDN giữ được cả hai cột ~0.93.
- **Thắng 100% ở hard và easy, 98% ở transfer** — mức ổn định tốt nhất của toàn nhánh value-based.
- Death 63.6%: vẫn đánh đổi quân nhưng kiểm soát hơn các bản combo trước.

## Kết luận
- **`vdn_geo_imit01_b16` là ứng viên value-based số 1 hiện tại** (0.932 hard / 0.907 transfer), chỉ kém `vdn_qtran_geo_floor` ở transfer 0.027 nhưng hơn ở hard.
- Công thức: VDN + v13-only + floors + imitation 0.1 + batch 16.
- Còn `vdn_geo_imit01_shaping` để xem shaping có đẩy hard vượt 0.94 không.

### vdn_dueling_b16 — VDN dueling CNN Q + floors + batch 16 (v11 dueling)

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-vdn-dueling-b16` · version: v1  
pulled: 12:48 09/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 16, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.02, "GEO_RANK_MIN": 0.08, "FEATURE_Q": false, "NSTEP": 1, "DUELING_Q": true, "GEO_RANK_MIN_VISIBLE": 0.0, "GEO_RANK_MIN_HIDDEN": 0.0}`  
training: 55.0 min  
S_B(hard policy) = 0.9321 · S_B(easy→hard policy) = 0.8485

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 96.98 | 0.00 | 1571.00 | 495 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 99.81 | 76.60 | 1.30 | 105 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 98.84 | 0.00 | 4003.00 | 393 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 89.60 | 57.53 | 1.56 | 415 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 96.69 | 0.00 | 3916.00 | 491 |
| easy_to_hard | base_policy | 50 | 90 | 0 | 10 | 97.63 | 69.09 | 1.41 | 256 |

# vdn_dueling_b16 — VDN dueling CNN Q + floors + batch 16 (valid)

Config: như `vdn_qtran_floor_b16` nhưng VDN mixer + dueling Q. S_B = **0.932** (hard 0.932 / transfer 0.849).

## Kết quả
- Hard vs base: **win 100%**, kill 89.6%, death 57.5%, 415 bước → 0.932.
- Easy vs base: win 100%, kill 99.8%, death 76.6% → 0.862.
- Transfer vs base: win 90%, kill 97.6%, death 69.1% → 0.849.
- Vs random: 100% thắng.

## Đánh giá: dueling trung tính với VDN, có hại với QTRAN
| Model | hard | transfer |
|---|---:|---:|
| VDN imit01_b16 (không dueling) | **0.932** | **0.907** |
| **VDN dueling_b16** | 0.932 | 0.849 |
| QTRAN floor_b16 (không dueling) | **0.976** | **0.944** |
| QTRAN dueling_b16 | 0.747 | 0.877 |

- Với VDN, dueling **không đổi hard** (0.932) nhưng giảm transfer 0.907 → 0.849.
- Với QTRAN, dueling phá nặng (0.976 → 0.747).
- Kết luận: dueling không mang lại lợi ích trong pipeline 55 phút của ta; lợi ích của teammate (nếu có) đến từ tổ hợp nhiều thay đổi + reward khác.

## Kết luận
- Giữ `AgentQ` CNN chuẩn, `DUELING_Q=False`.
- Còn `rankcond_b16` và `qtran_rankcond_b16` — kỹ thuật cuối của vòng 35.

### vdn_geo_imit012_b16 — VDN imitation 0.12 + floors + v13-only + batch 16

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-vdn-geo-imit012-b16` · version: v1  
pulled: 09:51 09/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 16, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.12, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.012, "GEO_RANK_MIN": 0.08, "FEATURE_Q": false, "NSTEP": 1}`  
training: 55.1 min  
S_B(hard policy) = 0.8079 · S_B(easy→hard policy) = 0.9320

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 95.99 | 0.00 | 1555.00 | 500 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 97.04 | 59.88 | 1.62 | 392 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 98.40 | 0.00 | 3985.00 | 435 |
| hard_to_hard | base_policy | 50 | 86 | 2 | 12 | 98.86 | 86.99 | 1.14 | 96 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 96.69 | 0.00 | 3916.00 | 479 |
| easy_to_hard | base_policy | 50 | 100 | 0 | 0 | 98.47 | 66.52 | 1.48 | 299 |

# vdn_geo_imit012_b16 — VDN imitation 0.12 + batch 16 (valid)

Config: v13-only, floors, imitation **0.12**, batch 16. S_B = **0.932** (hard 0.808 / transfer 0.932).

## Kết quả
- Hard vs base: win 86%, draw 2%, thua 12%, kill 98.9%, death 87.0%, 96 bước → 0.808.
- Easy vs base: **win 100%**, kill 97.0%, death 59.9% → 0.937.
- Transfer vs base: **win 100%**, kill 98.5%, death 66.5% → **0.932**.
- Vs random: 100% thắng.

## Đánh giá: 0.10–0.12 là một cao nguyên
| imitation + batch 16 | hard | transfer |
|---|---:|---:|
| 0.10 (`vdn_geo_imit01_b16`) | **0.932** | 0.907 |
| **0.12 (`vdn_geo_imit012_b16`)** | 0.808 | **0.932** |
| 0.15 (batch 8) | 0.781 | 0.875 |

- Transfer tăng lên 0.932 (thắng 100%) nhưng hard rơi còn 0.808 do death 87% ở hard.
- Không có cải thiện tổng thể so với 0.10; 0.10 vẫn cân bằng hơn.
- Batch 16 giữ được transfer cao ngay cả khi hard kém — policy tổng quát hoá tốt.

## Kết luận
- Giữ **imitation 0.10 + batch 16** làm cấu hình VDN cân bằng; 0.12 chỉ nên dùng nếu ưu tiên transfer thuần.
- Vòng 34 kết thúc; kỷ lục mới của value-based là **`vdn_qtran_geo_floor_b16` 0.976/0.944**.

### maddpg_combat_seed1 — MADDPG combat (teammate notebook), seed 1

family: policy-based · algorithm: MADDPG  
protocol: valid (baseline-free training)  
opponent: random  
account: phongnguyen0301 · kernel: `phongnguyen0301/policy-maddpg-combat-seed1` · version: v1  
pulled: 01:18 02/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 25.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.002, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.00025, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -0.2, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": 0.0, "ACTION_MASK": true, "ATK_REWARD": 0.4, "APPROACH_COEF": 0.4, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "random", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "maddpg", "DETERMINISTIC_EVAL": false}`  
training: 50.0 min  
S_B(hard policy) = 0.9305 · S_B(easy→hard policy) = 0.2642

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.12 | 810.00 | 33 |
| easy_to_easy | base_policy | 20 | 70 | 5 | 25 | 97.28 | 89.32 | 1.09 | 135 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.05 | 2025.00 | 32 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 99.85 | 69.38 | 1.44 | 85 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.98 | 0.07 | 1349.67 | 84 |
| easy_to_hard | base_policy | 50 | 22 | 2 | 76 | 76.15 | 95.90 | 0.79 | 205 |

# vdn_maddpg_combat_seed1 — bản gốc 25/25, seed 1 (valid)

Config: MADDPG combat của thành viên, easy 25 / hard 25, `TRAIN_SEED=1`. S_B = **0.930** (hard 0.930 / easy 0.264). Training 3001 s.

## Kết quả
- **Hard vs base: thắng 100%**, kill 99.85%, death 69.4%, chỉ 85 bước → S_B 0.930.
- Easy (transfer) vs base: thắng 22%, thua 76%, kill 76.1%, death 95.9% → S_B easy 0.264.
- Vs random: 100% win, kill ~100%, death 0.05%.

## Bức tranh đầy đủ sau 4 run cùng họ notebook

| run | seed | budget | hard vs base | S_B hard | S_B transfer |
|---|---|---|---|---|---|
| combat_seed0 | 0 | 25/25 | 60% win | 0.607 | 0.222 |
| combat_seed1 | 1 | 25/25 | **100% win** | **0.930** | 0.264 |
| b3025 | 0 | 30/25 | **100% win** | **0.933** | 0.828 |
| b3025_seed1 | 1 | 30/25 | 14% win | 0.194 | 0.601 |

- **Phân bố lưỡng cực:** hard actor hoặc hội tụ thành “thắng 100%” (2/4 run, S_B ~0.93) hoặc sụp (0.19–0.61). Không có run nào ở khoảng giữa.
- Trung bình S_B hard ≈ 0.67; trung bình best_sb ≈ 0.77; độ lệch chuẩn rất lớn (~0.36).
- Budget không quyết định: 25/25 seed1 đạt 0.93 ngang 30/25 seed0; 30/25 seed1 lại sụp. **Seed/đường hội tụ mới là yếu tố quyết định.**
- Dòng easy (actor easy → map hard) dao động 0.22–0.83, kém ổn định hơn cả hard.

## Ý nghĩa
- Notebook này có tiềm năng rất cao (0.93 xuất hiện 2 lần) nhưng **không đáng tin nếu chỉ chạy 1 seed**.
- Muốn dùng cho submission phải: chạy nhiều seed, chọn theo tiêu chí không dùng base (ví dụ val trên random/self-play), hoặc giảm phương sai bằng self-play/league.
- Đang kiểm chứng đúng hướng đó: `maddpg_combat_league` vừa chạy, `maddpg_combat_selfplay` chờ slot.

## Đề xuất
- Thêm 2 seed nữa (2, 3) cho cấu hình 25/25 để ước lượng tỉ lệ “trúng” (~50%?) trước khi chọn seed nộp bài.
- Nếu league/selfplay cho kết quả ổn định quanh 0.8+, đó là cấu hình nên nộp thay vì bản random-opponent may rủi.

### qtran_geo — QTRAN + geometry imitation/ranking only (minimal)

family: value-based · algorithm: QTRAN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-qtran-geo` · version: v1  
pulled: 10:41 08/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qtran", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0}`  
training: 55.1 min  
S_B(hard policy) = 0.9298 · S_B(easy→hard policy) = 0.6730

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 94.69 | 0.00 | 1534.00 | 500 |
| easy_to_easy | base_policy | 20 | 90 | 5 | 5 | 72.72 | 62.16 | 1.17 | 469 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 98.07 | 0.00 | 3972.00 | 421 |
| hard_to_hard | base_policy | 50 | 98 | 0 | 2 | 90.67 | 44.86 | 2.02 | 392 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 95.21 | 0.00 | 3856.00 | 487 |
| easy_to_hard | base_policy | 50 | 70 | 2 | 28 | 84.32 | 79.28 | 1.06 | 435 |

# vdn_qtran_geo — QTRAN + geometry imitation/ranking (minimal) (valid)

Config: `VALUE_ALGO=qtran`, v13 curriculum, `GEO_IMIT_WEIGHT=0.2`, `GEO_RANK_WEIGHT=0.8`, không replay, không shaping. S_B = **0.930** (hard 0.930 / easy 0.851).

## Kết quả
- Hard vs base: **win 98%**, thua 2%, kill 90.7%, death 44.9%, 392 bước → **0.930**.
- Easy vs base: win 90%, draw 5%, kill 72.7%, death 62.2% → 0.851.
- Transfer vs base: win 70%, draw 2%, kill 84.3%, death 79.3% → 0.673.
- Vs random: 100% thắng, kill 95–98%.

## Đánh giá: cấu hình tối giản cứu QTRAN
| QTRAN | S_B hard | W/D/L | kill | death |
|---|---:|---|---:|---:|
| heuristic v13 thuần | 0.156 | 6/2/92 | 55.4% | 92.8% |
| geo_full (replay + shaping) | 0.484 | 46/4/50 | 73.2% | 73.0% |
| **geo minimal** | **0.930** | **98/0/2** | 90.7% | 44.9% |

- Từ 0.156 → **0.930** chỉ nhờ imitation + ranking, **không cần** replay/shaping.
- Lần đầu QTRAN giữ quân tốt (death 44.9%) trong khi thắng 98%.
- Xếp hạng value-based với teacher tối giản: VDN 0.939 > **QTRAN 0.930** ≫ QPLEX/QMIX (đang chờ).

## Kết luận
- Xác nhận lần nữa: **chỉ cần teacher imitation/ranking**, các thành phần "full" làm hỏng.
- QTRAN là ứng viên value-based thứ hai (0.930), sau `vdn_geo` 0.939.

### mappo_v19tech_full — MAPPO v19 techniques + league4 PFSP + symplay (full port)

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: league4  
account: Viettran12 · kernel: `viettran12/policy-mappo-v19tech-full` · version: v1  
pulled: 15:42 10/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "league4", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.15, "GEO_RANK_WEIGHT": 0.0, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.02, "GEO_RANK_MIN": 0.0, "FEATURE_Q": false, "NSTEP": 1, "DUELING_Q": false, "GEO_RANK_MIN_VISIBLE": 0.0, "GEO_RANK_MIN_HIDDEN": 0.0, "HP_SWING_WEIGHT": 0.0, "LR_END": 0.0, "AUX_LOSS_WEIGHT": 0.0, "ACTOR_FEATURES": true, "ACTOR_QUADS": true, "HARD_LEGAL": true, "GEO_WARM_FRAC": 0.15, "SYMPLAY": 0.5}`  
training: 55.0 min  
S_B(hard policy) = 0.9297 · S_B(easy→hard policy) = 0.8714

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 99.94 | 0.00 | 1619.00 | 124 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 98.83 | 72.59 | 1.36 | 247 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 99.83 | 0.00 | 4043.00 | 151 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 97.70 | 68.00 | 1.44 | 263 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.90 | 0.00 | 4046.00 | 140 |
| easy_to_hard | base_policy | 50 | 92 | 2 | 6 | 97.26 | 69.88 | 1.39 | 285 |

# mappo_v19tech_full — MAPPO v19-techniques + league4 + symplay (valid)

Config: features + quad + hard mask + warm start + `league4` PFSP + `SYMPLAY=0.5`. S_B = **0.930** (hard 0.930 / transfer 0.871).

## Kết quả
- Hard vs base: **win 100%**, kill 97.7%, death 68.0%, 263 bước → 0.930.
- Easy vs base: win 100%, kill 98.8%, death 72.6% → 0.891.
- Transfer vs base: win 92%, draw 2%, kill 97.3%, death 69.9% → 0.871.

## Đánh giá
| MAPPO (cùng features/mask/warm) | đối thủ | hard | transfer |
|---|---|---:|---:|
| **v19tech** | curriculum | **0.953** | **0.944** |
| v19tech_league | league4 | 0.851 | 0.783 |
| **v19tech_full** | league4 + symplay | 0.930 | 0.871 |

- Symplay **kéo lại** phần thiệt hại của league4 (0.851 → 0.930 hard; 0.783 → 0.871 transfer) nhưng không bằng bản curriculum thuần.
- Death hard 68% — cao hơn v19tech (43%) và mappo_geo (17.8%).

## Kết luận
- **Symplay có tác dụng dương** (cứu được +0.08 hard so với league), đáng thử ghép với curriculum thay vì league4.
- Kỷ lục MAPPO vẫn là `mappo_geo` 0.981/0.964; bản v19tech thuần (0.953/0.944) là bản lai tốt nhất.
- Còn `ippo_v19tech`, `v19tech_sym` — nếu `sym` (curriculum + symplay) > 0.953 thì symplay là đòn bẩy mới cho vòng sau.

### vdn_geo_floor — VDN + guidance decaying to floors 0.02/0.08 instead of zero

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: Viettran12 · kernel: `viettran12/value-vdn-geo-floor` · version: v1  
pulled: 04:14 09/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.02, "GEO_RANK_MIN": 0.08}`  
training: 55.1 min  
S_B(hard policy) = 0.9296 · S_B(easy→hard policy) = 0.7481

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 95.74 | 0.00 | 1551.00 | 500 |
| easy_to_easy | base_policy | 20 | 80 | 5 | 15 | 95.00 | 87.78 | 1.08 | 374 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 98.86 | 0.00 | 4004.00 | 385 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 99.83 | 70.22 | 1.42 | 132 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 93.75 | 0.05 | 1898.50 | 497 |
| easy_to_hard | base_policy | 50 | 80 | 0 | 20 | 86.96 | 78.89 | 1.10 | 479 |

# vdn_geo_floor — VDN + guidance decaying to floors 0.02/0.08 (valid)

Config: `VALUE_ALGO=vdn`, v13 curriculum, imitation 0.2→**0.02**, ranking 0.8→**0.08** (thay vì về 0). S_B = **0.930** (hard 0.930 / easy 0.767 / transfer 0.748).

## Kết quả
- Hard vs base: **win 100%**, kill 99.8%, death 70.2%, 132 bước → 0.930.
- Easy vs base: win 80%, draw 5%, kill 95.0%, death 87.8% → 0.767.
- Transfer vs base: **win 80%**, kill 87.0%, death 78.9% → **0.748**.
- Vs random: 100% thắng, kill 94–99%, 385–497 bước.

## Đánh giá: hard giữ nguyên, transfer tăng gấp đôi
| VDN | S_B hard | S_B transfer | death hard |
|---|---:|---:|---:|
| vdn_geo (decay về 0) | **0.939** | 0.353 | 54.1% |
| **vdn_geo_floor (sàn 0.02/0.08)** | 0.930 | **0.748** | 70.2% |
| vdn_geo_b16 (batch 16) | 0.860 | 0.508 | 48.2% |
| vdn_geo_shaping | 0.966 | 0.033 | 22.5% |

- Hard gần như không đổi (0.930 vs 0.939) nhưng **transfer tăng từ 0.353 lên 0.748** — mức transfer tốt nhất của nhánh value-based tới giờ.
- Giữ tín hiệu teacher suốt run (không tắt hẳn) giúp policy không "quên" cách chơi khi chuyển setting.
- Đánh đổi: death hard tăng 54% → 70.2% (chơi máu hơn), nhưng vẫn thắng 100%.

## Kết luận
- **Sàn guidance là một cải tiến thật cho transfer** — đây là thay đổi lịch (schedule), không phải tuning vô nghĩa.
- Ứng viên value-based cân bằng nhất: `vdn_geo_floor` (0.930 hard / 0.748 transfer), hơn `vdn_geo` về transfer, hơn `vdn_geo_b16` về hard.
- Kiểm tra tiếp: `vdn_geo_b16_floor` (batch 16 + sàn) và `vdn_featq_floor`.

### vdn_geo_imit01_shaping — VDN imitation 0.1 + floors + v13-only + survivor/outcome

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13  
account: TrgDinKai · kernel: `trgdinkai/value-vdn-geo-imit01-shaping` · version: v1  
pulled: 08:46 09/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.1, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 2.0, "OUTCOME_BONUS": 0.6, "GEO_IMIT_MIN": 0.01, "GEO_RANK_MIN": 0.08, "FEATURE_Q": false, "NSTEP": 1}`  
training: 55.1 min  
S_B(hard policy) = 0.8932 · S_B(easy→hard policy) = 0.9277

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 96.30 | 0.00 | 1560.00 | 480 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 99.51 | 65.49 | 1.52 | 179 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 98.54 | 0.00 | 3991.00 | 425 |
| hard_to_hard | base_policy | 50 | 96 | 2 | 2 | 99.33 | 82.12 | 1.21 | 178 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 97.31 | 0.00 | 3941.00 | 459 |
| easy_to_hard | base_policy | 50 | 100 | 0 | 0 | 99.88 | 72.22 | 1.38 | 111 |

# vdn_geo_imit01_shaping — VDN imitation 0.1 + floors + v13-only + shaping (valid)

Config: v13-only, floors (imit 0.1→0.01, rank 0.8→0.08), `SURVIVOR_TRADE_WEIGHT=2.0`, `OUTCOME_BONUS=0.6`. S_B = **0.928** (hard 0.893 / transfer **0.928**).

## Kết quả
- Hard vs base: win 96%, draw 2%, thua 2%, kill 99.3%, death 82.1%, 178 bước → 0.893.
- Easy vs base: **win 100%**, kill 99.5%, death 65.5% → 0.936.
- Transfer vs base: **win 100%**, kill 99.9%, death 72.2%, 111 bước → **0.928**.
- Vs random: 100% thắng, kill 96–99%.

## Đánh giá: shaping đổi hard lấy transfer
| VDN (imit 0.1 + floors + v13-only) | hard | transfer | death hard |
|---|---:|---:|---:|
| batch 8 | **0.939** | 0.767 | 59.5% |
| **batch 16** | 0.932 | 0.907 | 63.6% |
| **shaping** | 0.893 | **0.928** | 82.1% |

- Shaping ở cấu hình cân bằng **không** phá transfer như trước (0.928, thắng 100% transfer) — nhờ imitation chỉ 0.1 thay vì 0.2.
- Hard giảm nhẹ còn 0.893 do death tăng (82.1%).
- Đây là **transfer cao thứ hai** của toàn dự án value-based, sau `vdn_qtran_geo_floor` (0.934).

## Kết luận
- Ba biến thể của cùng công thức, mỗi cái tối ưu một hướng:
  - Hard: `vdn_geo_imit01` 0.939
  - Cân bằng: **`vdn_geo_imit01_b16` 0.932/0.907**
  - Transfer: `vdn_geo_imit01_shaping` 0.928 (hard 0.893)
- Tổ hợp b16 + shaping (chưa chạy) là ứng viên tự nhiên để đạt ≥0.93 ở cả hai cột.

### vdn_geo_opp13 — VDN + guidance trained against v13 only (no random mix)

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-vdn-geo-opp13` · version: v1  
pulled: 04:21 09/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.0, "GEO_RANK_MIN": 0.0}`  
training: 55.1 min  
S_B(hard policy) = 0.9267 · S_B(easy→hard policy) = 0.7770

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 96.67 | 0.00 | 1566.00 | 451 |
| easy_to_easy | base_policy | 20 | 95 | 0 | 5 | 98.33 | 81.42 | 1.21 | 306 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 98.47 | 0.00 | 3988.00 | 387 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 99.31 | 72.57 | 1.37 | 230 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 96.07 | 0.00 | 3891.00 | 494 |
| easy_to_hard | base_policy | 50 | 82 | 2 | 16 | 97.16 | 84.17 | 1.15 | 251 |

# vdn_geo_opp13 — VDN + guidance vs v13-only opponent (valid)

Config: `VALUE_ALGO=vdn`, `OPPONENT_MODE=heuristic13` (**không trộn random**), imitation 0.2 + ranking 0.8. S_B = **0.927** (hard 0.927 / transfer 0.777).

## Kết quả
- Hard vs base: **win 100%**, kill 99.3%, death 72.6%, 230 bước → 0.927.
- Easy vs base: win 95%, kill 98.3%, death 81.4% → 0.733.
- Transfer vs base: **win 82%**, draw 2%, kill 97.2%, death 84.2% → **0.777**.
- Vs random: 100% thắng, kill 96–98%.

## Đánh giá: bỏ mix random cũng là một đòn bẩy
| VDN | S_B hard | transfer | opponent |
|---|---:|---:|---|
| vdn_geo | 0.939 | 0.353 | curriculum (v13+random) |
| **vdn_geo_opp13** | 0.927 | **0.777** | **v13 thuần** |
| vdn_geo_floor | 0.930 | 0.748 | curriculum + sàn |
| vdn_geo_b16_floor | 0.705 | 0.865 | curriculum + sàn + batch 16 |

- Đổi sang đối thủ v13 thuần cho **hard gần như giữ nguyên** nhưng **transfer tăng 0.353 → 0.777** — tương đương bản có sàn guidance (0.748).
- Nghĩa là phần "random trộn vào" huấn luyện làm policy chuyên biệt hoá hard, giảm khả năng chuyển setting; với teacher đã đủ mạnh, mix random không cần thiết.

## Kết luận
- Hai cách độc lập đều cải thiện transfer: **sàn guidance** hoặc **bỏ mix random**. Có thể kết hợp cả hai ở vòng sau (`heuristic13` + floor).
- Hard tốt nhất vẫn là 0.939 (`vdn_geo`) và 0.966 (`vdn_geo_shaping`); transfer tốt nhất là 0.865 (`b16_floor`) trong nhánh VDN.

### qtran_bigreplay — QTRAN floors 0.03/0.08 + batch 24 + replay 4096 + n-step 3 (no extra shaping)

family: value-based · algorithm: QTRAN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: phongnguyen0301 · kernel: `phongnguyen0301/value-qtran-bigreplay` · version: v1  
pulled: 12:03 10/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 24, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 4096, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qtran", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.02, "GEO_RANK_MIN": 0.0, "FEATURE_Q": false, "NSTEP": 3, "DUELING_Q": false, "GEO_RANK_MIN_VISIBLE": 0.03, "GEO_RANK_MIN_HIDDEN": 0.08, "HP_SWING_WEIGHT": 0.0, "LR_END": 0.0}`  
training: 55.1 min  
S_B(hard policy) = 0.9263 · S_B(easy→hard policy) = 0.3295

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 98.40 | 0.00 | 1594.00 | 455 |
| easy_to_easy | base_policy | 20 | 10 | 0 | 90 | 65.49 | 95.56 | 0.69 | 227 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 97.38 | 0.00 | 3944.00 | 481 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 98.02 | 71.70 | 1.37 | 243 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 98.00 | 0.07 | 1323.00 | 439 |
| easy_to_hard | base_policy | 50 | 30 | 2 | 68 | 68.07 | 86.57 | 0.79 | 374 |

# vdn_qtran_bigreplay — QTRAN + replay 4096 + batch 24 + n-step 3 (valid)

Config: QTRAN, floors 0.03/0.08, `VDN_BATCH=24`, `VDN_REPLAY=4096`, `NSTEP=3`, không shaping. S_B = **0.926** (hard 0.926 / transfer 0.330).

## Kết quả
- Hard vs base: **win 100%**, kill 98.0%, death 71.7%, 243 bước → 0.926.
- Easy vs base: win 10%, kill 65.5%, death 95.6% → 0.112.
- Transfer vs base: win 30%, kill 68.1%, death 86.6% → 0.330.
- Vs random: 100% thắng.

## Đánh giá
| QTRAN | hard | transfer |
|---|---:|---:|
| **qtran_floor_b16** (kỷ lục) | **0.976** | **0.944** |
| qtran_v19cfg (n-step + shaping) | 0.938 | 0.336 |
| **qtran_bigreplay** (n-step, không shaping) | 0.926 | 0.330 |
| vdn_bigreplay (cùng cấu hình, VDN) | 0.194 | 0.044 |

- Với QTRAN, n-step + replay lớn **không sụp hard** như VDN (0.926) nhưng **transfer vẫn hỏng** (0.330).
- Xác nhận: n-step 3 là thành phần không tương thích — QTRAN chịu được ở hard nhưng mất khả năng chuyển setting.

## Kết luận
- Giữ n-step = 1; replay 512/batch 16 là cấu hình tốt nhất.

### qtran_rankcond_b16 — QTRAN visibility-conditional ranking floors + batch 16

family: value-based · algorithm: QTRAN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: TrgDinKai · kernel: `trgdinkai/value-qtran-rankcond-b16` · version: v1  
pulled: 12:51 09/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 16, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qtran", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.02, "GEO_RANK_MIN": 0.0, "FEATURE_Q": false, "NSTEP": 1, "DUELING_Q": false, "GEO_RANK_MIN_VISIBLE": 0.1, "GEO_RANK_MIN_HIDDEN": 0.02}`  
training: 55.0 min  
S_B(hard policy) = 0.9250 · S_B(easy→hard policy) = 0.9182

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 98.21 | 0.00 | 1591.00 | 473 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 99.75 | 66.85 | 1.49 | 161 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 97.16 | 0.00 | 3935.00 | 486 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 98.79 | 73.83 | 1.34 | 271 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 98.30 | 0.00 | 3981.00 | 445 |
| easy_to_hard | base_policy | 50 | 98 | 0 | 2 | 99.56 | 65.33 | 1.52 | 146 |

# vdn_qtran_rankcond_b16 — QTRAN visibility-conditional ranking floors (valid)

Config: như kỷ lục `qtran_floor_b16` nhưng ranking floor theo tầm nhìn (0.10 thấy địch / 0.02 không thấy). S_B = **0.925** (hard 0.925 / transfer 0.918).

## Kết quả
- Hard vs base: **win 100%**, kill 98.8%, death 73.8%, 271 bước → 0.925.
- Easy vs base: win 100%, kill 99.8%, death 66.9% → 0.933.
- Transfer vs base: **win 98%**, kill 99.6%, death 65.3% → 0.918.
- Vs random: 100% thắng.

## Đánh giá: có lợi cho VDN, không lợi cho QTRAN
| Model | hard | transfer |
|---|---:|---:|
| QTRAN floor_b16 (floors cố định) | **0.976** | **0.944** |
| QTRAN rankcond_b16 | 0.925 | 0.918 |
| VDN imit01_b16 | 0.932 | 0.907 |
| VDN rankcond_b16 | **0.952** | 0.564 |

- Với QTRAN, conditional floors **giảm nhẹ cả hai cột** (0.976 → 0.925; 0.944 → 0.918).
- Lý do khả dĩ: QTRAN đã có ràng buộc tối ưu riêng nên ranking mạnh khi giao chiến (floor 0.10) không cần thiết; floors cố định 0.08 cân bằng hơn.
- Với VDN, cặp 0.10/0.02 lại giúp hard (0.932 → 0.952) vì VDN thiếu ràng buộc phụ.

## Kết luận
- Conditional floors là **kỹ thuật phụ thuộc mixer**: hợp VDN, không hợp QTRAN.
- Kỷ lục value-based vẫn là **`vdn_qtran_floor_b16` 0.976/0.944**.
- Kết quả vòng 35: chỉ `vdn_rankcond_b16` vượt baseline tương ứng (ở hard), 5 kỹ thuật còn lại trung tính hoặc có hại.

### maddpg_combat_league — MADDPG combat (teammate notebook) + league of own snapshots (20% random), easy 30 / hard 25

family: policy-based · algorithm: MADDPG  
protocol: valid (baseline-free training)  
opponent: league  
account: phongnguyen0301 · kernel: `phongnguyen0301/policy-maddpg-combat-league` · version: v1  
pulled: 02:50 02/12/26  
config: `{"EASY_MINUTES": 30.0, "HARD_MINUTES": 25.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.002, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.00025, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -0.2, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": 0.0, "ACTION_MASK": true, "ATK_REWARD": 0.4, "APPROACH_COEF": 0.4, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "league", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "maddpg", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.9236 · S_B(easy→hard policy) = 0.1384

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.00 | 1620.00 | 52 |
| easy_to_easy | base_policy | 20 | 10 | 0 | 90 | 30.80 | 96.67 | 0.32 | 83 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 99.95 | 0.00 | 4048.00 | 63 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 99.78 | 76.17 | 1.31 | 74 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.85 | 0.00 | 4044.00 | 97 |
| easy_to_hard | base_policy | 50 | 12 | 2 | 86 | 28.86 | 94.49 | 0.31 | 152 |

# vdn_maddpg_combat_league — MADDPG combat + league (valid)

Config: notebook MADDPG combat của thành viên, easy 30 / hard 25, đối thủ **league**: 20% random + 80% lấy đều từ pool 5 snapshot của chính run (chụp mỗi 5 phút sau phút thứ 2). S_B = **0.924** (hard 0.924 / easy 0.138). Training 3301 s.

## Tốt ở đâu
- **Hard vs base: thắng 100%**, kill 99.8%, death 76.2%, 74 bước → **S_B 0.924**.
- Vs random tuyệt đối: 100% win, kill ~100%, death 0%.

## Chưa tốt ở đâu
- **Easy (transfer) sụp:** thắng 12%, thua 86%, kill 28.9%, death 94.5% → S_B 0.138 (tệ nhất trong các bản combat).
- Death vs base cao (76.2%) — chiến thuật đổi quân, kém hơn self-play (32.8%).

## So sánh 6 run cùng họ combat (tất cả hợp lệ)

| run | đối thủ | budget | S_B hard | S_B transfer | death (base) |
|---|---|---|---|---|---|
| 25/25 seed0 | random | 25/25 | 0.607 | 0.222 | 91.5% |
| 25/25 seed1 | random | 25/25 | 0.930 | 0.264 | 69.4% |
| 30/25 seed0 | random | 30/25 | 0.933 | 0.828 | 66.8% |
| 30/25 seed1 | random | 30/25 | 0.194 | 0.601 | 97.3% |
| 30/25 seed0 | **selfplay** | 30/25 | **0.967** | 0.477 | **32.8%** |
| 30/25 seed0 | **league** | 30/25 | 0.924 | 0.138 | 76.2% |

- **Self-play là biến thể tốt nhất**: hard 0.967 và death thấp nhất (32.8%) — vừa thắng nhanh vừa giữ quân.
- **League** vẫn đạt hard 0.92 nhưng đánh đổi quân nhiều và làm easy-transfer tệ đi.
- Cả hai đều chưa vượt qua được vấn đề gốc: **dòng easy-transfer rất bấp bênh** (0.14–0.83) và phương sai theo seed lớn.

## Nguyên nhân khả dĩ
- League trộn 20% random khiến phân phối đối thủ phân tán; actor hard ổn nhưng actor easy (map cố định, ít đa dạng) học lệch.
- Self-play tạo đối thủ mạnh dần đúng mức, giúp cả hai setting hội tụ chiến thuật giữ quân.

## Đề xuất (đã queue)
- `maddpg_combat_selfplay_seed1` (đang chạy) — kiểm định độ ổn định.
- `maddpg_combat_selfplay_b3520` — self-play + easy 35 / hard 20: nhắm trực tiếp dòng easy-transfer đang yếu.
- Loại league khỏi ứng viên submission trừ khi cần đối thủ đa dạng cho Subtask B.

### ippo_selfplay_step01_combat — IPPO self-play + step -0.01 + action mask + attack reward 0.4

family: policy-based · algorithm: IPPO  
protocol: valid (baseline-free training)  
opponent: selfplay  
account: phongnguyen0301 · kernel: `phongnguyen0301/policy-ippo-selfplay-step01-combat` · version: v1  
pulled: 05:19 02/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.01, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": true, "ATK_REWARD": 0.4, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "selfplay", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "local", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.9230 · S_B(easy→hard policy) = 0.4013

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 96.23 | 0.00 | 1559.00 | 500 |
| easy_to_easy | base_policy | 20 | 65 | 10 | 25 | 83.33 | 79.94 | 1.04 | 500 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 93.75 | 0.00 | 3797.00 | 487 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 85.16 | 62.17 | 1.37 | 484 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 96.59 | 0.00 | 3912.00 | 448 |
| easy_to_hard | base_policy | 50 | 36 | 4 | 60 | 80.91 | 83.60 | 0.97 | 469 |

# mappo_ippo_selfplay_step01_combat — IPPO self-play + step −0.01 + mask + attack reward 0.4 (valid)

Config: `CRITIC_MODE=local`, `OPPONENT_MODE=selfplay`, `STEP_REWARD=-0.01`, `ACTION_MASK=True`, `ATK_REWARD=0.4`. S_B = **0.923** (hard 0.923 / easy 0.401).

## Kết quả
- Hard vs base: **thắng 100%**, kill 85.2%, death 62.2%, 484 bước → S_B **0.923**.
- Easy (transfer) vs base: thắng 36%, thua 60%, kill 80.9%, death 83.6% → 0.401.
- Vs random: 100% win, kill 94–96%, death 0%.

## So sánh 3 biến thể IPPO self-play
| biến thể | mask | atk reward | S_B hard | draw vs base |
|---|---|---|---|---|
| step01 (gốc) | ✗ | 0.2 | 0.909 | – |
| step01_mask | ✓ | 0.2 | 0.556 | **86%** |
| step01_combat | ✓ | 0.4 | **0.923** | 0% |

- **Xác nhận giả thuyết:** mask chỉ có lợi khi đi kèm thưởng công kích. Mask một mình tạo cân bằng hoà; thêm +0.4/đòn trúng thì kill tăng vọt (từ 0.5% lên 85.2%) và draw biến mất.
- So với baseline 0.909: hard +0.014 và giữ được 100% win; đây là cấu hình policy-based **tốt nhất của code mình** (không cần notebook ngoài).
- Episode dài hơn (484 vs ~450) và death vs base 62.2% — vẫn là lối đánh đổi quân.

## Đối chiếu với MADDPG combat
- Self-play MADDPG của thành viên: 0.967 (seed0) / 0.859 (seed1) — hard cao hơn nhưng phụ thuộc notebook ngoài và seed.
- `ippo_selfplay_step01_combat` đạt 0.923 trong code của mình, tái lập được bằng spec, nên là ứng viên mạnh cho **policy-based notebook chính thức**.

## Đề xuất
- Chạy thêm 1 seed cho cấu hình này để xác nhận độ ổn định (đã có 1 run).
- Kết quả `mappo_rand_combat` (đang chạy) sẽ cho biết combat preset có lợi cả khi đối thủ random không.

### vdn_geo_h35 — VDN + guidance with easy 20 / hard 35 minute split

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-vdn-geo-h35` · version: v1  
pulled: 21:17 08/12/26  
config: `{"EASY_MINUTES": 20.0, "HARD_MINUTES": 35.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.0, "GEO_RANK_MIN": 0.0}`  
training: 55.1 min  
S_B(hard policy) = 0.9171 · S_B(easy→hard policy) = 0.3745

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 36.85 | 0.00 | 597.00 | 500 |
| easy_to_easy | base_policy | 20 | 80 | 15 | 5 | 4.88 | 2.04 | 2.39 | 500 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 35.75 | 0.00 | 1448.00 | 500 |
| hard_to_hard | base_policy | 50 | 98 | 0 | 2 | 68.64 | 35.53 | 1.93 | 500 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 50.47 | 0.02 | 2044.00 | 500 |
| easy_to_hard | base_policy | 50 | 32 | 6 | 62 | 21.46 | 26.96 | 0.80 | 500 |

# vdn_geo_h35 — VDN + guidance, easy 20 / hard 35 phút (valid)

Config: `VALUE_ALGO=vdn`, v13 curriculum, imitation 0.2 + ranking 0.8, **EASY 20 / HARD 35** phút. S_B = **0.917** (hard 0.917 / easy 0.803 / transfer 0.375).

## Kết quả
- Hard vs base: **win 98%**, thua 2%, kill 68.6%, death 35.5%, 500 bước → 0.917.
- Easy vs base: win 80%, draw 15%, kill 4.9%, death 2.0% → **0.803**.
- Transfer vs base: win 32%, draw 6%, kill 21.5%, death 27.0% → 0.375.
- Vs random: 100% thắng cả 3 setting, kill 36–51%.

## Đánh giá
| VDN | S_B hard | S_B easy | transfer | death hard |
|---|---:|---:|---:|---:|
| **vdn_geo** (25/30) | **0.939** | 0.763 | 0.353 | 54.1% |
| **vdn_geo_h35** (20/35) | 0.917 | **0.803** | 0.375 | **35.5%** |
| vdn_geo_b16 (25/30) | 0.860 | 0.580 | 0.508 | 48.2% |

- Thêm 5 phút hard **không** tăng điểm hard (0.939 → 0.917) dù death giảm mạnh (54% → 35.5%) — vì guidance decay trải trên ngân sách dài hơn nên tín hiệu teacher yếu sớm hơn tính theo thời gian.
- Easy (chỉ 20 phút) lại **tăng** 0.763 → 0.803 — dường như ít thời gian hơn giúp easy không bị overfit;
- Transfer gần như không đổi (0.353 → 0.375).

## Kết luận
- Đổi phân bổ ngân sách không cải thiện metric chính; ảnh hưởng chủ yếu lên death/easy.
- Nếu kết hợp H35 với batch 16 (bù số update) có thể hữu ích — nhưng chưa có run đó; `vdn_geo_b16_floor` đang chạy ở 25/30.
- Chờ `vdn_geo_floor` và `vdn_geo_b16_floor` để xem sàn guidance có phải hướng đúng.

### vdn_geo_combo_b16 — VDN combo + batch 16 (transfer-oriented)

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13  
account: phongnguyen0301 · kernel: `phongnguyen0301/value-vdn-geo-combo-b16` · version: v1  
pulled: 07:34 09/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 16, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.02, "GEO_RANK_MIN": 0.08, "FEATURE_Q": false, "NSTEP": 1}`  
training: 55.1 min  
S_B(hard policy) = 0.9144 · S_B(easy→hard policy) = 0.8145

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 95.99 | 0.00 | 1555.00 | 495 |
| easy_to_easy | base_policy | 20 | 85 | 0 | 15 | 98.83 | 86.85 | 1.14 | 151 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 97.63 | 0.00 | 3954.00 | 440 |
| hard_to_hard | base_policy | 50 | 100 | 0 | 0 | 99.70 | 85.33 | 1.17 | 164 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 97.01 | 0.00 | 3929.00 | 497 |
| easy_to_hard | base_policy | 50 | 88 | 0 | 12 | 97.56 | 87.06 | 1.12 | 175 |

# vdn_geo_combo_b16 — VDN combo + batch 16 (valid)

Config: floors + v13-only opponent + `VDN_BATCH=16`. S_B = **0.914** (hard 0.914 / transfer 0.815).

## Kết quả
- Hard vs base: **win 100%**, kill 99.7%, **death 85.3%**, 164 bước → 0.914.
- Easy vs base: win 85%, kill 98.8%, death 86.9% → 0.828.
- Transfer vs base: win 88%, kill 97.6%, death 87.1% → **0.815**.
- Vs random: 100% thắng, kill 96–98%.

## Đánh giá: batch 16 làm dịu combo nhưng không cứu
| VDN | hard | transfer | death hard |
|---|---:|---:|---:|
| vdn_geo_floor (sàn) | 0.930 | 0.748 | 70.2% |
| vdn_geo_opp13 (v13 thuần) | 0.927 | 0.777 | 72.6% |
| vdn_geo_combo | 0.814 | 0.716 | 89.1% |
| **vdn_geo_combo_b16** | **0.914** | **0.815** | 85.3% |
| vdn_geo_b16_floor | 0.705 | **0.865** | — |

- Batch 16 **giảm thiệt hại** của combo (0.814 → 0.914 hard, 0.716 → 0.815 transfer): ít update hơn → policy bớt hung hăng.
- Nhưng death vẫn 85.3% và không vượt được các cấu hình đơn lẻ: `vdn_geo_floor` 0.930 hard, `vdn_geo_b16_floor` 0.865 transfer.

## Kết luận
- Combo + batch 16 là **bản combo tốt nhất** nhưng vẫn thua đòn bẩy đơn lẻ.
- Khẳng định cuối: các cơ chế tương tác tiêu cực; nên chọn cấu hình đơn mục tiêu.
- Chờ `imit01` (imitation 0.1) — phép thử cuối cho việc dung hoà; nếu vẫn thấp thì đóng vòng 32.

### ippo_heur13c — IPPO vs v13 curriculum

family: policy-based · algorithm: IPPO  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: linhkhanhtruong · kernel: `linhkhanhtruong/policy-ippo-heur13c` · version: v1  
pulled: 15:15 07/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "local", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.9142 · S_B(easy→hard policy) = 0.4035

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.00 | 1620.00 | 69 |
| easy_to_easy | base_policy | 20 | 50 | 10 | 40 | 94.88 | 86.23 | 1.10 | 376 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.00 | 4050.00 | 81 |
| hard_to_hard | base_policy | 50 | 94 | 0 | 6 | 98.96 | 36.77 | 2.69 | 137 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.83 | 0.00 | 4043.00 | 127 |
| easy_to_hard | base_policy | 50 | 38 | 0 | 62 | 84.22 | 84.77 | 0.99 | 223 |

# mappo_ippo_heur13c — IPPO vs v13 curriculum (valid)

Config: `CRITIC_MODE=local` (IPPO), `OPPONENT_MODE=heuristic13_curriculum` (v13 15/35/65% + Random), shaping mặc định. S_B = **0.914** (hard 0.914 / easy 0.549).

## Kết quả
- Hard vs base: **win 94%**, thua 6%, kill 99.0%, **death 36.8%**, 137 bước → **0.914**.
- Easy vs base: win 50%, draw 10%, thua 40%, kill 94.9%, death 86.2%, 376 bước → 0.549.
- Transfer vs base: win 38%, thua 62%, kill 84.2%, death 84.8%, 223 bước → 0.403.
- Vs random: **100% thắng cả 3 setting, kill ~100%**, 69–127 bước.

## Đánh giá: bản tốt nhất trong nhóm curriculum
| Run | S_B hard | win | kill | **death** | len |
|---|---:|---:|---:|---:|---:|
| **ippo_heur13c** | **0.914** | **94%** | 99.0% | **36.8%** | 137 |
| mappo_heur13c | 0.830 | 88% | 98.5% | 80.6% | 151 |
| mappo_heur2_combat | 0.873 | 94% | 9.3% | 3.9% | 500 |
| mappo_rand_combat | **0.940** | 100% | 100% | 60.2% | 40 |

- Điểm khác biệt lớn nhất: **death chỉ 36.8%** — vừa dứt điểm nhanh (137 bước) vừa giữ được quân, tốt hơn cả `mappo_rand_combat` (death 60.2%) ở setting hard.
- Transfer vẫn là điểm yếu (0.403) do death 84.8% khi chuyển sang hard.
- IPPO (critic cục bộ) vượt MAPPO cùng curriculum 0.830 → 0.914 ở hard.

## Kết luận
- Ứng viên **thứ hai** cho toàn bộ bài (0.914), sau `mappo_rand_combat` 0.940, trên `mappo_heur2_combat` 0.873.
- Nếu cần policy "thắng nhanh, ít mất quân" trước baseline hiện tại, `ippo_heur13c` là lựa chọn cân bằng nhất.
- Chờ `mappo_heur13c_combat` (đang chạy) để xem thêm preset có đẩy lên >0.94 không.

### ippo_selfplay_step01 — IPPO self-play + step reward -0.01

family: policy-based · algorithm: IPPO  
protocol: valid (baseline-free training)  
opponent: selfplay  
account: TrgDinKai · kernel: `trgdinkai/policy-ippo-selfplay-step01` · version: v1  
pulled: 14:10 30/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.01, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "selfplay", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "local", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.0732 · S_B(easy→hard policy) = 0.9094

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 78.27 | 0.19 | 422.67 | 500 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 69.38 | 49.38 | 1.41 | 500 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 91.38 | 0.07 | 1233.67 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 52.47 | 79.28 | 0.66 | 500 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 79.43 | 0.07 | 1072.33 | 500 |
| easy_to_hard | base_policy | 50 | 98 | 0 | 2 | 77.85 | 52.47 | 1.48 | 500 |

# mappo_ippo_selfplay_step01 — IPPO self-play + step reward -0.01 (valid)

Config: `CRITIC_MODE=local`, `OPPONENT_MODE=selfplay`, `STEP_REWARD=-0.01`, `BASE_MIX_PROB=0`. S_B = **0.909** (hard 0.073 / easy 0.909).

## Tốt ở đâu
- **Easy policy cực mạnh:** easy→hard vs base thắng **98%**, kill 77.9%, death 52.5% → S_B **0.909**.
- Easy vs base trên easy: thắng 100%, kill 69.4%.
- Hard/easy vs random và transfer random: 100% thắng, kill 78–91%.
- **S_B 0.909 là cao nhất trong toàn bộ batch valid** (vượt ehp02 0.880).

## Chưa tốt ở đâu
- Hard policy vẫn **thua base 100%**, kill 52.5%, death 79.3% → S_B hard 0.073.
- Episode 500 bước ở hầu hết cặp (kể cả khi thắng) — vẫn còn dấu hiệu kéo dài trận.

## Nguyên nhân khả dĩ
- Step penalty -0.01 đủ mạnh để phá hoàn toàn draw equilibrium: policy tấn công thật, kill tăng vọt.
- Easy policy học được chiến thuật tổng quát tốt, transfer sang hard thắng 98% base.
- Hard policy (train trực tiếp trên hard) lại kém — có thể do self-play snapshot + hard layout khó, hoặc dao động huấn luyện; trong khi easy policy transfer lại ổn định.

## Đề xuất
1. `mappo_ippo_selfplay_step01_hi` — IPPO self-play + step -0.01 + **hard init from easy**: tận dụng easy policy 0.909 để cứu hard policy (hợp lệ, không dùng pretrained ngoài).
2. `mappo_selfplay_step01` — MAPPO self-play + step -0.01: kiểm tra central critic có hưởng lợi tương tự.

### maddpg_combat_b3520 — MADDPG combat (teammate notebook), easy 35 / hard 20 min

family: policy-based · algorithm: MADDPG  
protocol: valid (baseline-free training)  
opponent: random  
account: phongnguyen0301 · kernel: `phongnguyen0301/policy-maddpg-combat-b3520` · version: v1  
pulled: 04:37 02/12/26  
config: `{"EASY_MINUTES": 35.0, "HARD_MINUTES": 20.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.002, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.00025, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -0.2, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": 0.0, "ACTION_MASK": true, "ATK_REWARD": 0.4, "APPROACH_COEF": 0.4, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "random", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "maddpg", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.9058 · S_B(easy→hard policy) = 0.5494

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.06 | 1620.00 | 36 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 99.81 | 72.35 | 1.38 | 64 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 99.98 | 0.05 | 2024.50 | 42 |
| hard_to_hard | base_policy | 50 | 98 | 0 | 2 | 99.43 | 77.68 | 1.28 | 142 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.95 | 0.07 | 1349.33 | 84 |
| easy_to_hard | base_policy | 50 | 54 | 4 | 42 | 89.09 | 87.65 | 1.02 | 332 |

# vdn_maddpg_combat_b3520 — combat MADDPG, easy 35 / hard 20, random (valid)

Config: notebook MADDPG combat của thành viên, đối thủ random, `easy 35 / hard 20` (tổng 55 phút), seed 0. S_B = **0.906** (hard 0.906 / easy 0.549).

## Kết quả
- Hard vs base: **thắng 98%**, kill 99.4%, death 77.7%, 142 bước → S_B 0.906.
- Easy (transfer) vs base: thắng 54%, thua 42%, kill 89.1%, death 87.7% → S_B 0.549.
- Vs random: 100% win, kill ~100%, death ~0.05%.

## Ý nghĩa
- easy 35 / hard 20 **không vượt** easy 30 / hard 25 (0.933 seed0), nhưng **dòng transfer tốt hơn hẳn** (0.549 vs 0.828? — thực ra 0.828 của b3025 cao hơn; so với 25/25 là 0.222 thì tốt hơn).
- Củng cố: tăng thời gian cho easy cải thiện dòng transfer; giảm hard xuống 20 phút vẫn đủ để hard đạt 98% win (hard map ngẫu nhiên dễ hơn cho combat policy khi đã có nền).
- Tổng hợp random-opponent 5 run: 0.607 / 0.930 / 0.933 / 0.194 / 0.906 — vẫn còn 1 run sụp, phương sai chưa được giải quyết bằng budget.

## Đề xuất
- Nếu chọn random-opponent: cấu hình 30/25 seed0 (0.933) hoặc 35/20 seed0 (0.906, transfer tốt hơn).
- Self-play (0.967 / 0.859 qua 2 seed) vẫn là hướng ổn định hơn; nên chạy thêm self-play với easy 35/hard 20 (`maddpg_combat_selfplay_b3520`, đang chờ) để kết hợp cả hai ưu điểm.

### vdn_v19cfg — VDN with the v19 recipe: floors 0.03/0.08, batch 24, replay 4096, n-step 3, full shaping, LR decay

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: Viettran12 · kernel: `viettran12/value-vdn-v19cfg` · version: v1  
pulled: 11:58 10/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 24, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 4096, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.15, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 2.0, "OUTCOME_BONUS": 0.6, "GEO_IMIT_MIN": 0.02, "GEO_RANK_MIN": 0.0, "FEATURE_Q": false, "NSTEP": 3, "DUELING_Q": false, "GEO_RANK_MIN_VISIBLE": 0.03, "GEO_RANK_MIN_HIDDEN": 0.08, "HP_SWING_WEIGHT": 0.8, "LR_END": 5e-05}`  
training: 55.1 min  
S_B(hard policy) = 0.8889 · S_B(easy→hard policy) = 0.1581

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 96.98 | 0.00 | 1571.00 | 486 |
| easy_to_easy | base_policy | 20 | 45 | 0 | 55 | 90.93 | 96.36 | 0.94 | 247 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 97.78 | 0.02 | 3960.00 | 471 |
| hard_to_hard | base_policy | 50 | 96 | 0 | 4 | 99.21 | 78.30 | 1.27 | 166 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 94.44 | 0.02 | 3825.00 | 484 |
| easy_to_hard | base_policy | 50 | 10 | 0 | 90 | 72.47 | 94.32 | 0.77 | 291 |

# vdn_v19cfg — VDN với công thức v19 (replay 4096, batch 24, n-step 3, shaping đầy đủ) (valid)

Config: VDN + floors 0.03/0.08, batch 24, replay 4096, **NSTEP=3**, survivor 2.0, outcome 0.6, **HP-swing 0.8**, **LR 2e-4→5e-5**. S_B = **0.889** (hard 0.889 / transfer 0.158).

## Kết quả
- Hard vs base: win 96%, thua 4%, kill 99.2%, **death 78.3%**, 166 bước → 0.889.
- Easy vs base: win 45%, kill 90.9%, death 96.4% → 0.483.
- Transfer vs base: **thua 90%**, kill 72.5%, death 94.3% → **0.158**.
- Vs random: 100% thắng.

## Đánh giá: công thức v19 không chuyển hoá nguyên khối
| VDN | hard | transfer |
|---|---:|---:|
| `vdn_geo` (imitation+ranking, batch 8) | **0.939** | 0.353 |
| `vdn_geo_imit01` (floors + v13-only) | **0.939** | **0.767** |
| `vdn_rankcond_b16` | 0.952 | 0.564 |
| **vdn_v19cfg** | 0.889 | **0.158** |

- Hard khá (0.889, death 78%) nhưng **transfer sụp còn 0.158** — thua 90% khi chuyển easy→hard.
- Nghi phạm chính vẫn là **n-step 3**: trước đó `vdn_nstep3` (0.071) và `nstep3_te1` (0.349) đều hỏng; lần này có big replay + shaping nên đỡ hơn nhưng vẫn phá transfer.
- Big replay (4096) + batch 24 một mình chưa đủ bù; HP-swing/LR decay không cứu được.

## Kết luận
- **Công thức v19 phụ thuộc vào kiến trúc của họ** (feature+CNN hybrid, aux head dự đoán return per-action) — thiếu các phần đó, n-step + replay lớn không hoạt động.
- Giữ `vdn_geo`/`vdn_imit01` cho VDN; chờ `qtran_v19cfg` và `bigreplay` (không n-step? vẫn có n-step) để xác nhận.

### maddpg_combat_seed3 — MADDPG combat (teammate notebook), 25/25 min, seed 3

family: policy-based · algorithm: MADDPG  
protocol: valid (baseline-free training)  
opponent: random  
account: phongnguyen0301 · kernel: `phongnguyen0301/policy-maddpg-combat-seed3` · version: v1  
pulled: 10:16 02/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 25.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.002, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.00025, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -0.2, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": 0.0, "ACTION_MASK": true, "ATK_REWARD": 0.4, "APPROACH_COEF": 0.4, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "random", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "maddpg", "DETERMINISTIC_EVAL": false}`  
training: 50.0 min  
S_B(hard policy) = 0.8834 · S_B(easy→hard policy) = 0.1006

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 99.94 | 0.06 | 1619.00 | 60 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 67.10 | 100.00 | 0.67 | 144 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.00 | 4050.00 | 35 |
| hard_to_hard | base_policy | 50 | 96 | 0 | 4 | 98.59 | 83.21 | 1.18 | 227 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.80 | 0.05 | 2021.00 | 133 |
| easy_to_hard | base_policy | 50 | 4 | 0 | 96 | 66.59 | 98.02 | 0.68 | 223 |

# vdn_maddpg_combat_seed3 — combat MADDPG 25/25, seed 3 (valid)

Config: notebook MADDPG combat của thành viên, easy 25 / hard 25, `TRAIN_SEED=3`. S_B = **0.883** (hard 0.883 / easy 0.101).

## Kết quả
- Hard vs base: thắng 96%, kill 98.6%, death 83.2%, 227 bước → 0.883.
- Easy (transfer) vs base: thắng 4%, thua 96%, death 98.0% → 0.101.
- Vs random: 100% win, kill ~100%.

## Bức tranh seed đầy đủ (25/25, random opponent)
| seed | S_B hard | S_B transfer |
|---|---|---|
| 0 | 0.607 | 0.222 |
| 1 | 0.930 | 0.264 |
| 2 | 0.942 | 0.466 |
| 3 | 0.883 | 0.101 |

- Hard trung bình ≈ **0.84**, 3/4 seed ≥0.88. Không còn seed nào sụp sâu (<0.6) → tỉ lệ “trúng” thực tế cao hơn ước lượng ban đầu.
- **Dòng transfer vẫn tệ và không theo quy luật** (0.10–0.47): actor easy 25 phút thường không đủ mạnh trước base.

## Kết luận
- Hard row của notebook này đáng tin ở mức ~0.85–0.94 nếu chạy 3–4 seed và chọn.
- Muốn nâng điểm tổng, phải xử lý dòng transfer: dồn thời gian cho easy (30–35 phút) — đã có bằng chứng `b3025` (transfer 0.828) nhưng đổi lại hard dao động mạnh.

### qtran_geo_combo — QTRAN + guidance floors + v13-only opponent

family: value-based · algorithm: QTRAN  
protocol: valid (baseline-free training)  
opponent: heuristic13  
account: TrgDinKai · kernel: `trgdinkai/value-qtran-geo-combo` · version: v1  
pulled: 07:31 09/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qtran", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.02, "GEO_RANK_MIN": 0.08, "FEATURE_Q": false, "NSTEP": 1}`  
training: 55.1 min  
S_B(hard policy) = 0.8823 · S_B(easy→hard policy) = 0.7991

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 95.12 | 0.00 | 1541.00 | 500 |
| easy_to_easy | base_policy | 20 | 75 | 0 | 25 | 97.90 | 87.22 | 1.12 | 150 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 98.20 | 0.00 | 3977.00 | 440 |
| hard_to_hard | base_policy | 50 | 96 | 0 | 4 | 99.48 | 85.14 | 1.17 | 135 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 96.69 | 0.02 | 3916.00 | 495 |
| easy_to_hard | base_policy | 50 | 86 | 0 | 14 | 98.20 | 87.06 | 1.13 | 115 |

# vdn_qtran_geo_combo — QTRAN + floors + v13-only opponent (valid)

Config: `VALUE_ALGO=qtran`, `OPPONENT_MODE=heuristic13`, imitation 0.2→0.02, ranking 0.8→0.08. S_B = **0.882** (hard 0.882 / transfer 0.799).

## Kết quả
- Hard vs base: win 96%, thua 4%, kill 99.5%, **death 85.1%**, 135 bước → 0.882.
- Easy vs base: win 75%, kill 97.9%, death 87.2%, 150 bước → 0.728.
- Transfer vs base: win 86%, kill 98.2%, death 87.1%, 115 bước → 0.799.
- Vs random: 100% thắng, kill 95–98%.

## Đánh giá: cùng mô-típ "all-in"
| QTRAN | hard | transfer | death hard |
|---|---:|---:|---:|
| geo_floor (chỉ sàn) | **0.927** | **0.934** | 72.7% |
| **geo_combo (sàn + v13 thuần)** | 0.882 | 0.799 | **85.1%** |
| geo (baseline) | 0.930 | 0.673 | 44.9% |

- Giống hệt VDN combo: kết hợp hai đòn bẩy làm **death tăng vọt (72.7% → 85.1%)**, điểm giảm ở cả hard và transfer.
- Trận ngắn (115–150 bước) — policy all-in, thắng bằng quét sạch.

## Kết luận
- Quy luật đã xác nhận trên cả VDN và QTRAN: **sàn guidance và đối thủ v13 thuần không cộng dồn**; cùng lúc sẽ đẩy policy sang cực đoan tấn công.
- Cấu hình value-based tốt nhất vẫn là đơn lẻ: `vdn_qtran_geo_floor` (0.927/0.934), `vdn_geo` (0.939), `vdn_geo_shaping` (0.966).
- Chờ `vdn_geo_imit01` (imitation 0.1) để xem có "dung hoà" được hai đòn bẩy không; `combo_b16` / `combo_shaping` dự kiến cùng mô-típ.

### mappo_rand_ehp02 — Random opponent + enemy-HP shaping 0.2

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: random  
account: TrgDinKai · kernel: `trgdinkai/policy-mappo-rand-ehp02` · version: v1  
pulled: 19:18 29/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.2, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.8795 · S_B(easy→hard policy) = 0.0001

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 0 | 0 | 100 | 0.00 | 4.81 | 0.00 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 0.00 | 100.00 | 0.00 | 74 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.10 | 1012.50 | 37 |
| hard_to_hard | base_policy | 50 | 94 | 0 | 6 | 98.72 | 71.21 | 1.39 | 65 |
| easy_to_hard | random | 50 | 0 | 6 | 94 | 0.00 | 5.28 | 0.00 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 0.00 | 99.85 | 0.00 | 130 |

# mappo_rand_ehp02 — enemy-HP shaping 0.2 (valid)

Config: `ENEMY_HP_SHAPING=0.2`, `BASE_MIX_PROB=0`. S_B = **0.8795** (hard 0.8795 / easy 0.0001).

## Tốt ở đâu
- Hard vs base: thắng **94%**, kill 98.7%, chỉ 64.7 bước — kết quả hard tốt nhất trong toàn bộ batch valid.
- Hard vs random: 100% thắng, kill 100%, 37 bước.
- S_B hard 0.8795, vượt xa `mappo_rand_focus05` (0.705) và `mappo_rand_nopen` (0.695).

## Chưa tốt ở đâu
- Easy policy **chết hoàn toàn**: easy vs random thua 100%, kill **0%**, 500 bước; easy vs base thua 100%, death 100%.
- Easy→hard vs base: thua 100%, kill 0% → S_B easy 0.0001.
- Death hard vẫn 71.2%.

## Nguyên nhân khả dĩ
- Enemy-HP shaping thưởng giảm tổng HP địch trong view → hard policy học cách áp sát và dứt điểm rất hiệu quả (kill 98.7%).
- Ở easy, potential này có thể tạo hành vi ngược: policy đi vòng/không giao chiến (kill 0% vs random) — có thể do scale shaping lấn át hoặc tương tác với layout easy.
- Đây là hiện tượng tách biệt setting rõ nhất từ trước tới nay: hard rất mạnh, easy vô dụng.

## Đề xuất
1. `mappo_rand_ehp01` — `ENEMY_HP_SHAPING=0.1`: giảm một nửa lực shaping, kỳ vọng cứu easy policy mà vẫn giữ hard >0.8.
2. `mappo_rand_ehp02_nopen` — `ENEMY_HP_SHAPING=0.2` + `ATTACK_PENALTY=0`: thêm aggression để easy policy chịu tấn công, kỳ vọng hard >0.88.

### qtran_dueling_b16 — QTRAN dueling CNN Q + floors + batch 16

family: value-based · algorithm: QTRAN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: phongnguyen0301 · kernel: `phongnguyen0301/value-qtran-dueling-b16` · version: v1  
pulled: 11:52 09/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 16, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qtran", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.02, "GEO_RANK_MIN": 0.08, "FEATURE_Q": false, "NSTEP": 1, "DUELING_Q": true, "GEO_RANK_MIN_VISIBLE": 0.0, "GEO_RANK_MIN_HIDDEN": 0.0}`  
training: 55.1 min  
S_B(hard policy) = 0.7473 · S_B(easy→hard policy) = 0.8775

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 98.15 | 0.00 | 1590.00 | 428 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 99.88 | 78.83 | 1.27 | 119 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 96.81 | 0.00 | 3921.00 | 481 |
| hard_to_hard | base_policy | 50 | 80 | 0 | 20 | 97.90 | 90.59 | 1.08 | 112 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 98.35 | 0.10 | 995.75 | 398 |
| easy_to_hard | base_policy | 50 | 94 | 0 | 6 | 96.89 | 71.41 | 1.36 | 249 |

# vdn_qtran_dueling_b16 — QTRAN dueling CNN Q + floors + batch 16 (valid)

Config: như kỷ lục `qtran_floor_b16` nhưng Q-network là **dueling** (V + A − mean A). S_B = **0.877** (hard 0.747 / transfer 0.877).

## Kết quả
- Hard vs base: win 80%, thua 20%, kill 97.9%, **death 90.6%**, 112 bước → 0.747.
- Easy vs base: **win 100%**, kill 99.9%, death 78.8% → 0.861.
- Transfer vs base: win 94%, kill 96.9%, death 71.4% → **0.877**.
- Vs random: 100% thắng.

## Đánh giá: dueling không cải thiện, còn làm policy hung hăng hơn
| QTRAN floor + b16 | hard | transfer | death hard |
|---|---:|---:|---:|
| **chuẩn** | **0.976** | **0.944** | 13.5% |
| **dueling** | 0.747 | 0.877 | **90.6%** |

- Death hard 13.5% → **90.6%**: dueling khiến policy lao vào giao tranh dù vẫn thắng random 100%.
- Transfer giảm nhẹ (0.944 → 0.877), hard giảm mạnh.
- Cùng mô-típ với FeatureQ: thay đổi kiến trúc Q phá cân bằng đã đạt được bằng teacher + floors, ít nhất trong 55 phút train.

## Kết luận
- **Dueling là kỹ thuật của teammate không chuyển hoá sang ta** (họ dùng cả bộ: dueling + n-step + league trên nền reward khác).
- Giữ `AgentQ` CNN chuẩn. Còn `eps02`, `dueling_b16` (VDN), `rankcond ×2`.

### vdn_geo_imit015 — VDN floors + v13-only opponent with imitation 0.15

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13  
account: TrgDinKai · kernel: `trgdinkai/value-vdn-geo-imit015` · version: v1  
pulled: 08:41 09/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.15, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.015, "GEO_RANK_MIN": 0.08, "FEATURE_Q": false, "NSTEP": 1}`  
training: 55.1 min  
S_B(hard policy) = 0.7814 · S_B(easy→hard policy) = 0.8751

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 97.90 | 0.00 | 1586.00 | 452 |
| easy_to_easy | base_policy | 20 | 90 | 0 | 10 | 98.64 | 81.05 | 1.22 | 151 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 98.54 | 0.00 | 3991.00 | 413 |
| hard_to_hard | base_policy | 50 | 84 | 0 | 16 | 98.59 | 89.19 | 1.11 | 87 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 97.53 | 0.00 | 3950.00 | 464 |
| easy_to_hard | base_policy | 50 | 94 | 0 | 6 | 99.01 | 75.93 | 1.30 | 118 |

# vdn_geo_imit015 — VDN imitation 0.15 (valid)

Config: v13-only opponent + floors, imitation **0.15**, ranking 0.8. S_B = **0.875** (hard 0.781 / transfer **0.875**).

## Kết quả
- Hard vs base: win 84%, thua 16%, kill 98.6%, death 89.2%, 87 bước → 0.781.
- Easy vs base: win 90%, kill 98.6%, death 81.0% → 0.859.
- Transfer vs base: **win 94%**, kill 99.0%, death 75.9%, 118 bước → **0.875**.
- Vs random: 100% thắng, kill 97–99%.

## Đánh giá: transfer đạt đỉnh ở 0.15
| imitation | S_B hard | transfer | death hard |
|---|---:|---:|---:|
| 0.05 | 0.771 | 0.630 | 91.2% |
| **0.10** | **0.939** | 0.767 | 59.5% |
| **0.15** | 0.781 | **0.875** | 89.2% |
| 0.20 | 0.814 | 0.716 | 89.1% |

- **Hard đỉnh ở 0.10** (0.939, death 59.5%).
- **Transfer đỉnh ở 0.15** (0.875, thắng 94%) — mức transfer tốt nhất của VDN, vượt cả `vdn_geo_b16_floor` (0.865).
- Hai mục tiêu có điểm tối ưu khác nhau: 0.10 cho hard, 0.15 cho transfer.

## Kết luận
- Đường cong imitation rõ ràng: 0.10 = hard-optimal, 0.15 = transfer-optimal.
- Bộ ba VDN tốt nhất:
  - Hard: `vdn_geo_imit01` **0.939**
  - Cân bằng: `vdn_geo_imit01` (0.939/0.767)
  - Transfer: **`vdn_geo_imit015` 0.875**
- Chờ `vdn_qtran_geo_imit01` để xem QTRAN có đạt cả hai cột cao hơn không.

### mappo_heur2_combat — MAPPO combat preset vs tactical heuristic bot v2

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: heuristic2  
account: phongnguyen0301 · kernel: `phongnguyen0301/policy-mappo-heur2-combat` · version: v1  
pulled: 14:58 02/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.002, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -0.2, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": 0.0, "ACTION_MASK": true, "ATK_REWARD": 0.4, "APPROACH_COEF": 0.4, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic2", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.8734 · S_B(easy→hard policy) = 0.7734

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 26.42 | 0.00 | 428.00 | 500 |
| easy_to_easy | base_policy | 20 | 80 | 20 | 0 | 11.17 | 7.53 | 1.48 | 500 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 50.27 | 0.00 | 2036.00 | 500 |
| hard_to_hard | base_policy | 50 | 94 | 4 | 2 | 9.26 | 3.90 | 2.37 | 500 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 27.41 | 0.00 | 1110.00 | 500 |
| easy_to_hard | base_policy | 50 | 74 | 20 | 6 | 9.04 | 7.63 | 1.18 | 493 |

# mappo_heur2_combat — MAPPO combat preset vs tactical bot v2 (valid)

Config: combat preset (`ACTION_MASK`, `ATK_REWARD=0.4`, `DEAD_PENALTY=-0.2`, `STEP_REWARD=-0.002`, `APPROACH_COEF=0.4`, `ATTACK_PENALTY=0`), `OPPONENT_MODE=heuristic2`, budget 25/30. S_B = **0.873** (hard 0.873 / easy 0.773).

## Kết quả
- Hard vs base: **thắng 94%**, draw 4%, thua 2%, **kill 9.3%**, **death 3.9%**, đủ 500 bước → 0.873.
- Easy (transfer) vs base: thắng 74%, draw 20%, kill 9.0%, death 7.6% → 0.773.
- Vs random: 100% win, kill 27–50%, 500 bước.

## So sánh 3 biến thể combat (MAPPO)
| đối thủ train | S_B hard | S_B transfer | win (base) | kill | death | len |
|---|---|---|---|---|---|---|
| random | **0.940** | 0.658 | 100% | 100% | 60.2% | **40** |
| heuristic v1 | 0.790 | 0.765 | 84% | 96.3% | 77.9% | 290 |
| **heuristic v2** | 0.873 | **0.773** | 94% | **9.3%** | **3.9%** | 500 |

- **Hai phong cách thắng khác hẳn:**
  - vs random: **quét sạch** (kill 100%, 40 bước) nhưng đổi quân nhiều (death 60%).
  - vs bot v2: **thắng trên điểm** — sống sót gần như nguyên vẹn (death 3.9%), giữ vị trí tới hết 500 bước, thắng vì còn nhiều quân hơn; kill chỉ 9%.
- **Cân bằng 2 dòng tốt nhất**: trung bình 0.823 (vs 0.799 của random, 0.778 của v1).
- S_B 0.873 thấp hơn 0.940 nhưng **bền vững hơn về mặt chiến thuật**: không phụ thuộc vào việc tiêu diệt nhanh, ít rủi ro khi gặp baseline mạnh hơn ở Subtask B.

## Kết luận / đề xuất
- Hai ứng viên nộp bài cho policy-based:
  1. `mappo_rand_combat` — trần S_B cao nhất (0.940) nhưng đánh đổi quân mạnh;
  2. `mappo_heur2_combat` — 0.873, giữ quân tốt, transfer tốt hơn, có thể an toàn hơn trước baseline mới.
- Nên thử thêm biến thể lai `heuristic2_mix` (20% random) để giữ tốc độ kill của random và độ bền của bot.

### qtran_geo_imit01 — QTRAN floors + v13-only opponent with imitation 0.1

family: value-based · algorithm: QTRAN  
protocol: valid (baseline-free training)  
opponent: heuristic13  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-qtran-geo-imit01` · version: v1  
pulled: 08:42 09/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qtran", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.1, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.01, "GEO_RANK_MIN": 0.08, "FEATURE_Q": false, "NSTEP": 1}`  
training: 55.1 min  
S_B(hard policy) = 0.8698 · S_B(easy→hard policy) = 0.8165

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 98.33 | 0.00 | 1593.00 | 419 |
| easy_to_easy | base_policy | 20 | 85 | 0 | 15 | 98.83 | 90.25 | 1.10 | 102 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 98.89 | 0.00 | 4005.00 | 388 |
| hard_to_hard | base_policy | 50 | 94 | 0 | 6 | 99.36 | 81.60 | 1.22 | 107 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 98.40 | 0.00 | 3985.00 | 427 |
| easy_to_hard | base_policy | 50 | 86 | 4 | 10 | 98.69 | 86.17 | 1.15 | 130 |

# vdn_qtran_geo_imit01 — QTRAN imitation 0.1 + v13-only (valid)

Config: `VALUE_ALGO=qtran`, v13-only opponent + floors, imitation 0.1. S_B = **0.870** (hard 0.870 / transfer 0.817).

## Kết quả
- Hard vs base: win 94%, thua 6%, kill 99.4%, death 81.6%, 107 bước → 0.870.
- Easy vs base: win 85%, kill 98.8%, death 90.2% → 0.759.
- Transfer vs base: win 86%, draw 4%, kill 98.7%, death 86.2% → 0.817.
- Vs random: 100% thắng.

## Đánh giá: QTRAN cần imitation cao hơn VDN
| QTRAN | imitation | đối thủ | hard | transfer | death hard |
|---|---|---:|---:|---:|---:|
| **qtran_geo_floor** | **0.2** | curriculum | **0.927** | **0.934** | 72.7% |
| qtran_geo_imit01 | 0.1 | v13 thuần | 0.870 | 0.817 | 81.6% |
| qtran_geo_combo | 0.2 | v13 thuần | 0.882 | 0.799 | 85.1% |

- Với QTRAN, hạ imitation xuống 0.1 **không** giúp: cả hard lẫn transfer đều thấp hơn bản imit 0.2 + curriculum.
- Nghĩa là điểm tối ưu imitation **phụ thuộc mixer và đối thủ**: VDN cần 0.1 (với v13 thuần), QTRAN cần 0.2 (với curriculum trộn random).
- Death vẫn cao (81.6%) — QTRAN khó giữ quân hơn VDN khi cùng cấu hình.

## Kết luận
- **QTRAN tốt nhất vẫn là `vdn_qtran_geo_floor` (0.927/0.934)** — giữ imit 0.2 + curriculum.
- Không có cấu hình QTRAN nào đạt cả hai cột >0.9 như kỳ vọng; nhưng 0.927/0.934 vẫn là ứng viên transfer mạnh nhất của value-based.
- Chờ `qtran_geo_imit005`, `imit01_b16`, `imit01_shaping` để đóng vòng 33.

### vdn_geo_b16_floor — VDN + guidance floors and batch 16

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: phongnguyen0301 · kernel: `phongnguyen0301/value-vdn-geo-b16-floor` · version: v1  
pulled: 04:16 09/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 16, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.02, "GEO_RANK_MIN": 0.08}`  
training: 55.1 min  
S_B(hard policy) = 0.7046 · S_B(easy→hard policy) = 0.8654

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 96.23 | 0.00 | 1559.00 | 500 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 99.01 | 58.21 | 1.70 | 223 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 90.67 | 0.00 | 3672.00 | 500 |
| hard_to_hard | base_policy | 50 | 74 | 2 | 24 | 88.12 | 83.56 | 1.05 | 441 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 94.79 | 0.05 | 1919.50 | 499 |
| easy_to_hard | base_policy | 50 | 92 | 0 | 8 | 94.96 | 65.58 | 1.45 | 365 |

# vdn_geo_b16_floor — VDN + guidance floors + batch 16 (valid)

Config: `VALUE_ALGO=vdn`, v13 curriculum, imitation 0.2→0.02, ranking 0.8→0.08, **batch 16**. S_B = **0.865** (hard 0.705 / transfer **0.865**).

## Kết quả
- Hard vs base: win 74%, draw 2%, thua 24%, kill 88.1%, death 83.6%, 441 bước → 0.705.
- Easy vs base: **win 100%**, kill 99.0%, death 58.2%, 223 bước → 0.941.
- Transfer vs base: **win 92%**, kill 95.0%, death 65.6%, 365 bước → **0.865**.
- Vs random: 100% thắng, kill 91–96%.

## Đánh giá: transfer tốt nhất từ trước tới giờ
| VDN | S_B hard | S_B transfer |
|---|---:|---:|
| vdn_geo | **0.939** | 0.353 |
| vdn_geo_floor | 0.930 | 0.748 |
| **vdn_geo_b16_floor** | 0.705 | **0.865** |
| vdn_geo_b16 | 0.860 | 0.508 |
| vdn_geo_shaping | 0.966 | 0.033 |

- **Transfer 0.865** — cao nhất toàn bộ nhánh value-based và vượt cả MAPPO `mappo_geo` (0.964? không — MAPPO 0.964 vẫn cao hơn), nhưng đây là mức tốt nhất của VDN.
- Hard giảm còn 0.705 (thua 24%) — batch 16 làm ít update hơn nên hard kém "khéo" hơn.
- Easy đạt 0.941 (thắng 100%) — bất ngờ vì chỉ train 25 phút.

## Kết luận
- **Sàn guidance + batch lớn** tạo ra policy tổng quát nhất (transfer 0.865) nhưng hy sinh hard.
- Bộ ba lựa chọn value-based theo mục tiêu:
  - Hard tối đa: `vdn_geo_shaping` 0.966
  - Cân bằng: `vdn_geo` 0.939 / `vdn_geo_floor` 0.930 (transfer 0.748)
  - Transfer tối đa: **`vdn_geo_b16_floor` 0.865**
- Đây là bằng chứng rõ ràng rằng **lịch guidance + batch** là hai đòn bẩy thật, không phải nhiễu tuning.

### vdn_geo_b16 — VDN + guidance with batch 16 (less TD/aux gradient noise)

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: TrgDinKai · kernel: `trgdinkai/value-vdn-geo-b16` · version: v1  
pulled: 21:14 08/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 16, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.0, "GEO_RANK_MIN": 0.0}`  
training: 55.1 min  
S_B(hard policy) = 0.8598 · S_B(easy→hard policy) = 0.5079

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 10.43 | 0.00 | 169.00 | 500 |
| easy_to_easy | base_policy | 20 | 25 | 70 | 5 | 0.56 | 0.25 | 2.25 | 500 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 53.38 | 0.00 | 2162.00 | 500 |
| hard_to_hard | base_policy | 50 | 90 | 8 | 2 | 56.07 | 48.25 | 1.16 | 500 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 11.21 | 0.00 | 454.00 | 500 |
| easy_to_hard | base_policy | 50 | 20 | 62 | 18 | 0.77 | 0.84 | 0.91 | 500 |

# vdn_geo_b16 — VDN + guidance with batch 16 (valid)

Config: `VALUE_ALGO=vdn`, v13 curriculum, imitation 0.2 + ranking 0.8, **`VDN_BATCH=16`** (mặc định 8). S_B = **0.860** (hard 0.860 / transfer 0.508).

## Kết quả
- Hard vs base: win 90%, draw 8%, thua 2%, kill 56.1%, death 48.2%, 500 bước → 0.860.
- Easy vs base: win 25%, **draw 70%**, kill 0.6%, death 0.2% → 0.580.
- Transfer vs base: win 20%, **draw 62%**, kill 0.8%, death 0.8% → **0.508**.
- Vs random: 100% thắng cả 3 setting, kill 10–53%.

## Đánh giá: batch lớn hơn đổi hard lấy transfer
| VDN | S_B hard | S_B transfer | death hard |
|---|---:|---:|---:|
| **vdn_geo** (batch 8) | **0.939** | 0.353 | 54.1% |
| **vdn_geo_b16** (batch 16) | 0.860 | **0.508** | 48.2% |
| vdn_geo_shaping | 0.966 | 0.033 | 22.5% |

- Hard **giảm** 0.939 → 0.860 (thua 2% thay vì 0%, death 48.2%), nhưng **transfer tăng** 0.353 → 0.508 — policy ổn định hơn, bớt chuyên biệt hoá hard.
- Ở easy/transfer, policy chuyển sang lối hoà (draw 62–70%, kill <1%) — vẫn là "phòng thủ".
- Batch lớn làm học chậm hơn trên cùng 30 phút hard (ít update hơn), nên giảm độ "khéo" ở hard.

## Kết luận
- Batch 16 **không** vượt baseline ở metric chính, nhưng là cải thiện đáng kể về transfer — hữu ích cho Subtask B.
- Nếu muốn dùng: kết hợp batch 16 + hard 35 phút (run `vdn_geo_h35` đang chạy) để bù số update.
- Chờ `vdn_geo_floor`, `vdn_geo_h35`, `vdn_geo_b16_floor` để tìm cấu hình tối ưu.

### maddpg_combat_selfplay_seed1 — MADDPG combat + self-play, easy 30 / hard 25, seed 1

family: policy-based · algorithm: MADDPG  
protocol: valid (baseline-free training)  
opponent: selfplay  
account: phongnguyen0301 · kernel: `phongnguyen0301/policy-maddpg-combat-selfplay-seed1` · version: v1  
pulled: 04:36 02/12/26  
config: `{"EASY_MINUTES": 30.0, "HARD_MINUTES": 25.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.002, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.00025, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -0.2, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": 0.0, "ACTION_MASK": true, "ATK_REWARD": 0.4, "APPROACH_COEF": 0.4, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "selfplay", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "maddpg", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.8594 · S_B(easy→hard policy) = 0.0433

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 99.51 | 0.00 | 1612.00 | 373 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 34.26 | 99.81 | 0.34 | 125 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 97.78 | 0.00 | 3960.00 | 458 |
| hard_to_hard | base_policy | 50 | 92 | 0 | 8 | 84.72 | 61.33 | 1.38 | 482 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.75 | 0.05 | 2020.00 | 239 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 42.62 | 99.33 | 0.43 | 241 |

# vdn_maddpg_combat_selfplay_seed1 — self-play, seed 1 (valid)

Config: MADDPG combat của thành viên, self-play (snapshot mới nhất của chính run), easy 30 / hard 25, `TRAIN_SEED=1`. S_B = **0.859** (hard 0.859 / easy 0.043).

## Kết quả
- Hard vs base: **thắng 92%**, kill 84.7%, death 61.3%, episode 482 bước → S_B 0.859.
- Easy (transfer) vs base: **thua 100%**, kill 42.6%, death 99.3% → S_B 0.043.
- Vs random: 100% win, kill ~98–100%, nhưng episode dài (458 bước hard).

## Ý nghĩa: self-play ổn định hơn random-opponent rõ rệt
| run | đối thủ | seed | S_B hard |
|---|---|---|---|
| combat_selfplay | selfplay | 0 | **0.967** |
| combat_selfplay_seed1 | selfplay | 1 | **0.859** |
| random 25/25 | random | 0 / 1 | 0.607 / 0.930 |
| random 30/25 | random | 0 / 1 | 0.933 / 0.194 |
| random 35/20 | random | 0 | 0.906 |

- Random-opponent: trung bình ~0.71 nhưng có run sụp còn 0.19.
- Self-play: 0.967 và 0.859 — **cả 2 seed đều ≥0.85**, khoảng biến thiên hẹp hơn nhiều. Đây là bằng chứng đầu tiên self-play giảm phương sai đúng như kỳ vọng.
- Cái giá: dòng easy-transfer sụp (0.477 → 0.043) và episode dài hơn (policy thận trọng hơn).

## Kết luận
- Self-play là hướng ổn định nhất cho **dòng hard**; nhưng dòng easy cần xử lý riêng (nhiều khả năng do actor easy bị kéo về chiến thuật phòng thủ của self-play).
- Ứng viên nộp bài: self-play seed0 (0.967) nếu chấp nhận hard-row; cần thêm seed để xác nhận ~0.85–0.97.

### mappo_v19tech_league — MAPPO v19 techniques + 4-bot league with PFSP

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: league4  
account: linhkhanhtruong · kernel: `linhkhanhtruong/policy-mappo-v19tech-league` · version: v1  
pulled: 15:41 10/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "league4", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.15, "GEO_RANK_WEIGHT": 0.0, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.02, "GEO_RANK_MIN": 0.0, "FEATURE_Q": false, "NSTEP": 1, "DUELING_Q": false, "GEO_RANK_MIN_VISIBLE": 0.0, "GEO_RANK_MIN_HIDDEN": 0.0, "HP_SWING_WEIGHT": 0.0, "LR_END": 0.0, "AUX_LOSS_WEIGHT": 0.0, "ACTOR_FEATURES": true, "ACTOR_QUADS": true, "HARD_LEGAL": true, "GEO_WARM_FRAC": 0.15, "SYMPLAY": 0.0}`  
training: 55.1 min  
S_B(hard policy) = 0.8514 · S_B(easy→hard policy) = 0.7831

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 99.88 | 0.00 | 1618.00 | 116 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 99.44 | 76.98 | 1.29 | 162 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 99.70 | 0.00 | 4038.00 | 198 |
| hard_to_hard | base_policy | 50 | 92 | 0 | 8 | 98.37 | 83.01 | 1.19 | 219 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.78 | 0.00 | 4041.00 | 174 |
| easy_to_hard | base_policy | 50 | 82 | 2 | 16 | 98.42 | 79.33 | 1.24 | 137 |

# mappo_v19tech_league — MAPPO v19-techniques + league4 PFSP (valid)

Config: như `mappo_v19tech` nhưng đối thủ = `league4` (h1, h2, v13, random) với trọng số PFSP ∝ (1−winrate+0.15)². S_B = **0.851** (hard 0.851 / transfer 0.783).

## Kết quả
- Hard vs base: win 92%, thua 8%, kill 98.4%, **death 83.0%**, 219 bước → 0.851.
- Easy vs base: win 100%, kill 99.4%, death 77.0% → 0.890.
- Transfer vs base: win 82%, kill 98.4%, death 79.3% → 0.783.

## Đánh giá
| MAPPO (cùng bộ kỹ thuật) | đối thủ | hard | transfer |
|---|---|---:|---:|
| **v19tech** | curriculum (v13+random) | **0.953** | **0.944** |
| **v19tech_league** | league4 PFSP | 0.851 | 0.783 |

- League 4 bot + PFSP **giảm cả hai cột** (−0.10 hard, −0.16 transfer) và tăng death hard 43% → 83%.
- Cùng kết luận với bản league của value-based (`vdn_qtran_floor_b16_league` 0.851): pool 4 bot (trong đó 2 bot yếu h1/h2) làm loãng tín hiệu, policy học cách đánh bot yếu thay vì teacher mạnh.

## Kết luận
- **PFSP/league không chuyển hoá** sang pipeline của ta; curriculum v13+random vẫn tốt hơn.
- Còn `ippo_v19tech`, `v19tech_sym`, `v19tech_full` (full = league4 + symplay → dự kiến chịu ảnh hưởng xấu từ league4).

### qtran_floor_b16_league — QTRAN floors + batch 16 against a league of own snapshots (v11 league)

family: value-based · algorithm: QTRAN  
protocol: valid (baseline-free training)  
opponent: league  
account: TrgDinKai · kernel: `trgdinkai/value-qtran-floor-b16-league` · version: v1  
pulled: 11:51 09/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 16, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "league", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qtran", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.02, "GEO_RANK_MIN": 0.08, "FEATURE_Q": false, "NSTEP": 1, "DUELING_Q": false, "GEO_RANK_MIN_VISIBLE": 0.0, "GEO_RANK_MIN_HIDDEN": 0.0}`  
training: 55.1 min  
S_B(hard policy) = 0.8506 · S_B(easy→hard policy) = 0.3749

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 97.59 | 0.00 | 1581.00 | 478 |
| easy_to_easy | base_policy | 20 | 85 | 0 | 15 | 98.83 | 88.40 | 1.12 | 108 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 98.25 | 0.00 | 3979.00 | 439 |
| hard_to_hard | base_policy | 50 | 92 | 0 | 8 | 99.04 | 84.44 | 1.17 | 134 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 97.31 | 0.07 | 1313.67 | 473 |
| easy_to_hard | base_policy | 50 | 36 | 0 | 64 | 82.52 | 95.58 | 0.86 | 141 |

# vdn_qtran_floor_b16_league — QTRAN + floors + batch 16 vs league (valid)

Config: như kỷ lục `qtran_floor_b16` nhưng `OPPONENT_MODE=league` (pool snapshot của chính run + 20% random). S_B = **0.851** (hard 0.851 / transfer 0.375).

## Kết quả
- Hard vs base: win 92%, thua 8%, kill 99.0%, death 84.4%, 134 bước → 0.851.
- Easy vs base: win 85%, kill 98.8%, death 88.4% → 0.813.
- Transfer vs base: **thua 64%**, kill 82.5%, death 95.6% → **0.375**.
- Vs random: 100% thắng.

## Đánh giá: league yếu hơn curriculum rõ rệt
| QTRAN floor + b16 | đối thủ | hard | transfer |
|---|---|---:|---:|
| **kỷ lục** | curriculum (v13+random) | **0.976** | **0.944** |
| league | snapshot của chính run + random | 0.851 | 0.375 |

- Hard giảm 0.976 → 0.851; transfer sụp 0.944 → 0.375 (thua 64%).
- Lý do: pool self-play của chính run khởi đầu yếu, chỉ có ~50 phút nên snapshot chưa đủ mạnh; 20% random còn làm loãng. Curriculum dùng teacher v13 mạnh từ đầu nên ổn định hơn hẳn.

## Kết luận
- Kỹ thuật league của teammate (v11) **không chuyển hoá** sang pipeline của ta trong 55 phút — cần run dài hơn hoặc pool khởi tạo từ teacher mạnh.
- Giữ curriculum làm đối thủ chuẩn.
- Còn 5 run vòng 35: eps02, dueling ×2, rankcond ×2.

### vdn_geo_imit01_b16_shaping — VDN balanced recipe + batch 16 + survivor/outcome

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13  
account: Viettran12 · kernel: `viettran12/value-vdn-geo-imit01-b16-shaping` · version: v1  
pulled: 09:48 09/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 16, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.1, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 2.0, "OUTCOME_BONUS": 0.6, "GEO_IMIT_MIN": 0.01, "GEO_RANK_MIN": 0.08, "FEATURE_Q": false, "NSTEP": 1}`  
training: 55.1 min  
S_B(hard policy) = 0.6817 · S_B(easy→hard policy) = 0.8391

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 95.31 | 0.00 | 1544.00 | 500 |
| easy_to_easy | base_policy | 20 | 90 | 0 | 10 | 99.26 | 78.70 | 1.26 | 134 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 98.15 | 0.00 | 3975.00 | 426 |
| hard_to_hard | base_policy | 50 | 72 | 0 | 28 | 97.51 | 91.78 | 1.06 | 113 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 94.89 | 0.00 | 3843.00 | 471 |
| easy_to_hard | base_policy | 50 | 90 | 0 | 10 | 98.67 | 79.56 | 1.24 | 147 |

# vdn_geo_imit01_b16_shaping — VDN balanced + batch 16 + shaping (valid)

Config: v13-only, floors, imitation 0.1, batch 16, survivor/outcome. S_B = **0.839** (hard 0.682 / transfer 0.839).

## Kết quả
- Hard vs base: win 72%, thua 28%, kill 97.5%, **death 91.8%**, 113 bước → 0.682.
- Easy vs base: win 90%, kill 99.3%, death 78.7% → 0.856.
- Transfer vs base: win 90%, kill 98.7%, death 79.6% → 0.839.
- Vs random: 100% thắng.

## Đánh giá: gộp 3 núm lại hỏng
| VDN | hard | transfer | death hard |
|---|---:|---:|---:|
| b16 (không shaping) | **0.932** | 0.907 | 63.6% |
| shaping (không b16) | 0.893 | **0.928** | 82.1% |
| **b16 + shaping** | 0.682 | 0.839 | **91.8%** |

- Gộp batch 16 + shaping đẩy death lên **91.8%**, trận 113 bước — all-in trở lại.
- Quy luật lặp lại: **tối đa 2 núm tín hiệu cùng lúc**; núm thứ ba luôn phá cân bằng.

## Kết luận
- Cấu hình value-based tốt nhất vẫn là hai biến thể cân bằng:
  - `vdn_geo_imit01_b16` — 0.932/0.907 (cân bằng)
  - `vdn_geo_imit01_shaping` — 0.893/0.928 (transfer)
  - `vdn_geo_imit01` — 0.939/0.767 (hard)
- Chờ `qtran_geo_floor_b16` và `imit012_b16` để đóng vòng 34.

### mappo_heur13c — MAPPO vs v13 curriculum (15/35/65% v13 + Random)

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: Viettran12 · kernel: `viettran12/policy-mappo-heur13c` · version: v1  
pulled: 15:13 07/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.8299 · S_B(easy→hard policy) = 0.4247

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.00 | 1620.00 | 83 |
| easy_to_easy | base_policy | 20 | 35 | 0 | 65 | 80.56 | 87.78 | 0.92 | 183 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.05 | 2025.00 | 54 |
| hard_to_hard | base_policy | 50 | 88 | 2 | 10 | 98.52 | 80.59 | 1.22 | 151 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.93 | 0.00 | 4047.00 | 96 |
| easy_to_hard | base_policy | 50 | 40 | 2 | 58 | 80.86 | 84.15 | 0.96 | 348 |

# mappo_heur13c — MAPPO vs v13 curriculum (valid)

Config: `OPPONENT_MODE=heuristic13_curriculum` (v13 chiếm 15% → 35% → 65% theo 3 giai đoạn 0–20%, 20–60%, 60–100% ngân sách mỗi setting; phần còn lại Random), shaping mặc định, không combat preset. S_B = **0.830** (hard 0.830 / easy 0.373).

## Kết quả
- Hard vs base: **win 88%**, draw 2%, thua 10%, kill 98.5%, death 80.6%, 151 bước → **0.830**.
- Easy vs base: win 35%, thua 65%, kill 80.6%, death 87.8% → 0.373.
- Transfer vs base: win 40%, draw 2%, thua 58%, kill 80.9%, death 84.1%, 348 bước → 0.425.
- Vs random: **100% thắng cả 3 setting, kill ~100%**, chỉ 54–96 bước.

## Đánh giá: curriculum đổi hẳn phong cách học
| Đối thủ train | S_B hard | win vs base | kill | death | len |
|---|---:|---:|---:|---:|---:|
| v13 thuần (`mappo_heur13`) | 0.262 | 6% | 2.4% | 8.6% | 500 |
| **v13 curriculum** | **0.830** | **88%** | **98.5%** | **80.6%** | **151** |
| v2 thuần + preset (`mappo_heur2_combat`) | 0.873 | 94% | 9.3% | 3.9% | 500 |
| random + preset (`mappo_rand_combat`) | 0.940 | 100% | 100% | 60.2% | 40 |

- Trộn Random vào đã đưa policy trở lại lối **dứt điểm nhanh** (kill ~100%, trận 54–151 bước) thay vì hoà 500 bước.
- Không cần combat preset mà vẫn đạt 0.830 — ngang với `mappo_heur2_combat` (0.873) và chỉ kém `mappo_rand_combat` (0.940).
- Điểm yếu nằm ở **Easy (0.373)** và **transfer (0.425)**: death 84–88% nghĩa là vẫn đánh đổi quân toàn bộ.

## Kết luận
- Xác nhận phát hiện của teammate: **v13 curriculum > v13 thuần** (0.830 vs 0.262 khi gặp base).
- Đây là ứng viên sáng giá thứ ba cho MAPPO, sau `mappo_rand_combat` (0.940) và `mappo_heur2_combat` (0.873); chờ `mappo_heur13c_combat` để xem preset có đẩy qua 0.9 không.

### qtran_geo_imit005 — QTRAN floors + v13-only opponent with imitation 0.05

family: value-based · algorithm: QTRAN  
protocol: valid (baseline-free training)  
opponent: heuristic13  
account: phongnguyen0301 · kernel: `phongnguyen0301/value-qtran-geo-imit005` · version: v1  
pulled: 08:43 09/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qtran", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.05, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.005, "GEO_RANK_MIN": 0.08, "FEATURE_Q": false, "NSTEP": 1}`  
training: 55.1 min  
S_B(hard policy) = 0.5151 · S_B(easy→hard policy) = 0.8258

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 97.28 | 0.00 | 1576.00 | 461 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 99.69 | 81.23 | 1.23 | 150 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 98.47 | 0.00 | 3988.00 | 419 |
| hard_to_hard | base_policy | 50 | 52 | 0 | 48 | 95.33 | 96.20 | 0.99 | 103 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 97.88 | 0.00 | 3964.00 | 448 |
| easy_to_hard | base_policy | 50 | 88 | 2 | 10 | 98.54 | 84.74 | 1.16 | 152 |

# vdn_qtran_geo_imit005 — QTRAN imitation 0.05 (valid)

Config: `VALUE_ALGO=qtran`, v13-only + floors, imitation 0.05. S_B = **0.826** (hard 0.515 / transfer 0.826).

## Kết quả
- Hard vs base: win 52%, thua 48%, kill 95.3%, **death 96.2%**, 103 bước → 0.515.
- Easy vs base: win 100%, kill 99.7%, death 81.2% → 0.859.
- Transfer vs base: win 88%, draw 2%, kill 98.5%, death 84.7% → **0.826**.
- Vs random: 100% thắng.

## Đánh giá: QTRAN cần imitation cao, càng thấp càng hỏng hard
| QTRAN imitation | đối thủ | hard | transfer |
|---|---|---:|---:|
| 0.05 | v13 thuần | 0.515 | 0.826 |
| 0.10 | v13 thuần | 0.870 | 0.817 |
| 0.15 | — | *(chưa chạy)* | — |
| **0.20** | **curriculum** | **0.927** | **0.934** |

- Xu hướng đơn điệu: imitation càng cao (trong dải đã thử) QTRAN càng tốt; 0.05 làm hard sụp (thắng 52%, death 96%).
- Ngược với VDN (đỉnh ở 0.10). Mixer tuyến tính đơn giản hơn (VDN) cần ít guidance hơn; QTRAN có thêm ràng buộc tối ưu nên cần nhiều guidance hơn.

## Kết luận
- `vdn_qtran_geo_floor` (imit 0.2 + curriculum + sàn) vẫn là QTRAN tốt nhất: **0.927/0.934**.
- Đóng hồ sơ quét imitation cho QTRAN; hướng còn lại nếu muốn cải thiện là thử imit 0.25–0.3 với curriculum (chưa chạy).

### mappo_rand_combat_b3025 — MAPPO random + combat preset, easy 30 / hard 25 min

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: random  
account: phongnguyen0301 · kernel: `phongnguyen0301/policy-mappo-rand-combat-b3025` · version: v1  
pulled: 06:37 02/12/26  
config: `{"EASY_MINUTES": 30.0, "HARD_MINUTES": 25.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.002, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -0.2, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": 0.0, "ACTION_MASK": true, "ATK_REWARD": 0.4, "APPROACH_COEF": 0.4, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "random", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.8216 · S_B(easy→hard policy) = 0.6429

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.37 | 270.00 | 34 |
| easy_to_easy | base_policy | 20 | 95 | 0 | 5 | 98.95 | 75.49 | 1.31 | 79 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 99.98 | 0.12 | 809.80 | 45 |
| hard_to_hard | base_policy | 50 | 88 | 0 | 12 | 98.57 | 80.99 | 1.22 | 119 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.88 | 0.20 | 505.62 | 120 |
| easy_to_hard | base_policy | 50 | 66 | 2 | 32 | 93.85 | 86.94 | 1.08 | 176 |

# mappo_rand_combat_b3025 — MAPPO combat preset, easy 30 / hard 25 (valid)

Config: combat preset (`ACTION_MASK`, `ATK_REWARD=0.4`, `DEAD_PENALTY=-0.2`, `STEP_REWARD=-0.002`, `APPROACH_COEF=0.4`, `ATTACK_PENALTY=0`), đối thủ random, budget easy 30 / hard 25. S_B = **0.822** (hard 0.822 / easy 0.657).

## Kết quả
- Hard vs base: thắng 88%, thua 12%, kill 98.6%, death 81.0%, 119 bước.
- Easy (transfer) vs base: thắng 66%, kill 93.9%, death 86.9%, 176 bước → 0.657.
- Vs random: 100% win, kill ~100%.

## So với bản 25/30 (`mappo_rand_combat` = 0.940)
- **Đổi budget sang easy không cải thiện transfer** (0.657 vs 0.658) nhưng **làm hard giảm 0.118** (0.940 → 0.822) vì hard chỉ còn 25 phút.
- Với MAPPO combat, **hard cần đủ 30 phút**; 25 phút cho easy là đủ (dòng transfer không tăng thêm).

## So sánh với MADDPG combat
- Ở MADDPG, 30/25 tốt hơn 25/25 (0.933 vs 0.607) — hướng ngược lại. Khác biệt do actor-critic off-policy vs on-policy: MAPPO cần nhiều dữ liệu hard hơn, MADDPG cần easy hội tụ kỹ hơn.
- Kết luận: budget tối ưu **phụ thuộc thuật toán**, không chuyển nguyên giữa hai họ.

## Kết luận
- Giữ `mappo_rand_combat` (25/30) = 0.940 làm cấu hình MAPPO tốt nhất.
- Không thêm biến thể budget cho MAPPO combat.

### qtran_aux_shaping — QTRAN aux head + floors + survivor/outcome/HP-swing + batch 16

family: value-based · algorithm: QTRAN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-qtran-aux-shaping` · version: v1  
pulled: 14:07 10/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 16, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qtran", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 2.0, "OUTCOME_BONUS": 0.6, "GEO_IMIT_MIN": 0.02, "GEO_RANK_MIN": 0.08, "FEATURE_Q": false, "NSTEP": 1, "DUELING_Q": false, "GEO_RANK_MIN_VISIBLE": 0.0, "GEO_RANK_MIN_HIDDEN": 0.0, "HP_SWING_WEIGHT": 0.8, "LR_END": 0.0, "AUX_LOSS_WEIGHT": 0.2}`  
training: 55.1 min  
S_B(hard policy) = 0.6660 · S_B(easy→hard policy) = 0.8184

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 98.33 | 0.00 | 1593.00 | 423 |
| easy_to_easy | base_policy | 20 | 95 | 0 | 5 | 98.89 | 80.62 | 1.23 | 250 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 96.96 | 0.00 | 3927.00 | 474 |
| hard_to_hard | base_policy | 50 | 70 | 0 | 30 | 94.22 | 88.17 | 1.07 | 314 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 97.78 | 0.10 | 990.00 | 477 |
| easy_to_hard | base_policy | 50 | 88 | 0 | 12 | 95.63 | 81.26 | 1.18 | 330 |

# vdn_qtran_aux_shaping — QTRAN aux head + shaping (valid)

Config: QTRAN + aux 0.2 + survivor 2.0/outcome 0.6/HP-swing 0.8, floors, batch 16. S_B = **0.818** (hard 0.666 / transfer 0.818).

## Kết quả
- Hard vs base: win 70%, thua 30%, kill 94.2%, **death 88.2%**, 314 bước → 0.666.
- Easy vs base: win 95%, kill 98.9%, death 80.6% → 0.860.
- Transfer vs base: win 88%, kill 95.6%, death 81.3% → 0.818.

## Đánh giá
| QTRAN | hard | transfer |
|---|---:|---:|
| **qtran_floor_b16** (kỷ lục) | **0.976** | **0.944** |
| qtran_aux | 0.934 | 0.928 |
| **qtran_aux_shaping** | 0.666 | 0.818 |

- Ghép aux + shaping **tệ hơn từng thành phần**: death hard 88.2%, hard chỉ 0.666.
- Cùng quy luật đã thấy nhiều lần: **tối đa 2 núm tín hiệu**, thêm aux vào shaping đẩy policy sang đánh đổi quân cực đoan.

## Kết luận vòng 37 (aux head)

| Run | S_B hard |
|---|---:|
| vdn_aux | 0.816 |
| qtran_aux | 0.934 |
| vdn_aux_b24 | 0.016 |
| qtran_aux_b24 | 0.126 |
| qtran_aux_shaping | 0.666 |

- **Aux head 1-bước không vượt kỷ lục**; kết hợp với replay lớn hoặc shaping đều có hại.
- Recipe v19 coi như đóng hồ sơ: chỉ giữ floors + batch 16 + đối thủ v13.

### vdn_aux — VDN + per-action auxiliary return head + floors + batch 16

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-vdn-aux` · version: v1  
pulled: 13:58 10/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 16, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.02, "GEO_RANK_MIN": 0.08, "FEATURE_Q": false, "NSTEP": 1, "DUELING_Q": false, "GEO_RANK_MIN_VISIBLE": 0.0, "GEO_RANK_MIN_HIDDEN": 0.0, "HP_SWING_WEIGHT": 0.0, "LR_END": 0.0, "AUX_LOSS_WEIGHT": 0.2}`  
training: 55.1 min  
S_B(hard policy) = 0.8159 · S_B(easy→hard policy) = 0.7552

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 96.67 | 0.00 | 1566.00 | 492 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 93.64 | 58.89 | 1.59 | 461 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 95.88 | 0.00 | 3883.00 | 495 |
| hard_to_hard | base_policy | 50 | 88 | 0 | 12 | 92.84 | 80.94 | 1.15 | 362 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 96.52 | 0.07 | 1303.00 | 475 |
| easy_to_hard | base_policy | 50 | 80 | 0 | 20 | 86.52 | 71.28 | 1.21 | 417 |

# vdn_aux — VDN + aux return head per-action (valid)

Config: VDN + floors 0.02/0.08, batch 16, n-step 1, **`AUX_LOSS_WEIGHT=0.2`** (aux head dự đoán return của action được chọn). S_B = **0.816** (hard 0.816 / transfer 0.755).

## Kết quả
- Hard vs base: win 88%, thua 12%, kill 92.8%, death 80.9%, 362 bước → 0.816.
- Easy vs base: **win 100%**, kill 93.6%, death 58.9% → 0.888.
- Transfer vs base: win 80%, kill 86.5%, death 71.3% → 0.755.
- Vs random: 100% thắng.

## Đánh giá
| VDN | hard | transfer |
|---|---:|---:|
| **vdn_geo** (không aux) | **0.939** | 0.353 |
| **vdn_geo_imit01** (không aux) | **0.939** | **0.767** |
| **vdn_aux** | 0.816 | 0.755 |

- Aux head **không cải thiện hard** (0.939 → 0.816), transfer gần ngang bản tốt nhất (0.755 vs 0.767).
- Có thể do ta dùng **aux target 1-bước**, trong khi v19 dùng **aux target n-step (γ riêng)**; thiếu phần n-step thì aux chỉ là bản sao Q head, thêm nhiễu.
- Death vẫn cao (71–81%) — lối đánh đổi quân.

## Kết luận tạm
- Aux head một mình chưa đủ; nếu muốn đúng công thức v19 phải ghép **aux n-step + n-step Q** cùng lúc — nhưng n-step Q đã được chứng minh phá pipeline của ta (0.194–0.938 ở các lần trước).
- Chờ `qtran_aux`, `*_aux_b24`, `qtran_aux_shaping` để xác nhận aux không hiệu quả với mọi mixer.

### vdn_geo_combo — VDN + guidance floors + v13-only opponent (combo of both levers)

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13  
account: Viettran12 · kernel: `viettran12/value-vdn-geo-combo` · version: v1  
pulled: 07:29 09/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.02, "GEO_RANK_MIN": 0.08, "FEATURE_Q": false, "NSTEP": 1}`  
training: 55.1 min  
S_B(hard policy) = 0.8139 · S_B(easy→hard policy) = 0.7159

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 95.86 | 0.00 | 1553.00 | 479 |
| easy_to_easy | base_policy | 20 | 85 | 0 | 15 | 98.83 | 89.63 | 1.10 | 130 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 98.35 | 0.00 | 3983.00 | 446 |
| hard_to_hard | base_policy | 50 | 88 | 0 | 12 | 98.99 | 89.06 | 1.11 | 113 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 95.78 | 0.00 | 3879.00 | 483 |
| easy_to_hard | base_policy | 50 | 76 | 0 | 24 | 97.04 | 89.11 | 1.09 | 130 |

# vdn_geo_combo — VDN + guidance floors + v13-only opponent (valid)

Config: `OPPONENT_MODE=heuristic13` (v13 thuần), imitation 0.2→0.02, ranking 0.8→0.08. S_B = **0.814** (hard 0.814 / transfer 0.716).

## Kết quả
- Hard vs base: win 88%, thua 12%, kill 99.0%, **death 89.1%**, 113 bước → 0.814.
- Easy vs base: win 85%, kill 98.8%, death 89.6%, 130 bước → 0.836.
- Transfer vs base: win 76%, kill 97.0%, death 89.1%, 130 bước → 0.716.
- Vs random: 100% thắng, kill 96–98%.

## Đánh giá: hai đòn bẩy KHÔNG cộng dồn
| VDN | hard | transfer | death hard |
|---|---:|---:|---:|
| vdn_geo_floor (chỉ sàn) | **0.930** | 0.748 | 70.2% |
| vdn_geo_opp13 (chỉ v13 thuần) | 0.927 | 0.777 | 72.6% |
| **vdn_geo_combo (cả hai)** | **0.814** | 0.716 | **89.1%** |

- Kết hợp lại **thấp hơn cả hai bản riêng lẻ** ở cả hard và transfer.
- Nguyên nhân rõ: **death nhảy lên 89%** (so với 70–72%). Tín hiệu teacher bị giữ suốt run + đối thủ v13 thuần quá mạnh → policy lao vào giao tranh tuyệt đối, thắng bằng cách giết sạch nhưng mất gần hết quân.
- Trận kết thúc cực nhanh (113 bước) — đổi hướng từ "đánh có kiểm soát" sang "all-in".

## Kết luận
- **Các đòn bẩy có tương tác, không cộng tuyến tính**: sàn guidance và đối thủ mạnh riêng rẽ đều tốt, nhưng cùng lúc thì đẩy policy sang cực đoan.
- Nếu muốn kết hợp, cần giảm một trong hai: imitation mạnh hơn nhưng đối thủ trộn nhẹ, hoặc v13 thuần với guidance tắt sớm hơn (không sàn). `vdn_geo_imit01` (imitation 0.1) đang chạy là phép thử cho hướng đầu.
- Kết quả tốt nhất value-based vẫn là các cấu hình đơn lẻ: `vdn_qtran_geo_floor` 0.927/0.934, `vdn_geo` 0.939/0.353.

### mappo_heur_combat — MAPPO + combat preset vs scripted heuristic bot

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: heuristic  
account: phongnguyen0301 · kernel: `phongnguyen0301/policy-mappo-heur-combat` · version: v1  
pulled: 11:46 02/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.002, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -0.2, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": 0.0, "ACTION_MASK": true, "ATK_REWARD": 0.4, "APPROACH_COEF": 0.4, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.7903 · S_B(easy→hard policy) = 0.7649

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 99.57 | 0.00 | 1613.00 | 224 |
| easy_to_easy | base_policy | 20 | 95 | 0 | 5 | 99.14 | 68.95 | 1.44 | 168 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 99.56 | 0.00 | 4032.00 | 221 |
| hard_to_hard | base_policy | 50 | 84 | 0 | 16 | 96.27 | 77.93 | 1.24 | 290 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.60 | 0.00 | 4034.00 | 208 |
| easy_to_hard | base_policy | 50 | 80 | 0 | 20 | 96.17 | 71.26 | 1.35 | 219 |

# mappo_heur_combat — MAPPO combat preset, đối thủ heuristic bot (valid)

Config: combat preset (`ACTION_MASK`, `ATK_REWARD=0.4`, `DEAD_PENALTY=-0.2`, `STEP_REWARD=-0.002`, `APPROACH_COEF=0.4`, `ATTACK_PENALTY=0`), `OPPONENT_MODE=heuristic`, budget 25/30. S_B = **0.790** (hard 0.790 / easy 0.765).

## Kết quả
- Hard vs base: thắng 84%, thua 16%, kill 96.3%, death 77.9%, **290 bước** → 0.790.
- Easy (transfer) vs base: thắng 80%, kill 96.2%, death 71.3%, 219 bước → 0.765.
- Vs random: 100% win, kill ~99.6%, episode 208–224 bước.

## So với train bằng random (`mappo_rand_combat` = 0.940)
| đối thủ train | S_B hard | S_B transfer | win (base) | len | death (base) |
|---|---|---|---|---|---|
| random | **0.940** | 0.658 | 100% | **40** | 60.2% |
| heuristic bot | 0.790 | **0.765** | 84% | 290 | 77.9% |

- Đối thủ mạnh hơn làm policy **đánh chậm và dè dặt hơn**: episode dài gấp ~7 lần, death vs base tăng, win hard giảm 16 điểm.
- Bù lại **dòng transfer tăng** (0.658 → 0.765): policy tổng quát hơn trước đối thủ khác phân phối.
- Trung bình 2 dòng: rand_combat 0.799 vs heur_combat 0.778 — random vẫn nhỉnh hơn một chút.

## Nguyên nhân khả dĩ
- Bot heuristic luôn tiến tới và đánh, nên policy học "đấu lâu, đổi đòn" thay vì "lao vào kill nhanh"; khi gặp base (đánh theo đội hình), lối đánh chậm này kém hiệu quả hơn.
- Combat reward vẫn giữ được kill cao (96%) nên không rơi vào thoái hoá; khác hẳn value-based.

## Đề xuất
- `mappo_heur` (không combat preset, đang chạy) sẽ cho biết đối thủ bot tự nó có giúp gì không.
- Nếu chỉ transfer được lợi: thử `heuristic_mix` (20% random) hoặc curriculum random → heuristic (đổi đối thủ giữa chừng) để giữ tốc độ kill của random và độ tổng quát của bot.

### mappo_selfplay_steppen — MAPPO self-play + step reward -0.005

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: selfplay  
account: Viettran12 · kernel: `viettran12/policy-mappo-selfplay-steppen` · version: v1  
pulled: 15:41 30/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.005, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "selfplay", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.1500 · S_B(easy→hard policy) = 0.7825

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 98.21 | 0.06 | 1591.00 | 443 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 78.83 | 49.26 | 1.60 | 484 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 10.91 | 0.72 | 15.24 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 24 | 76 | 0.62 | 46.67 | 0.01 | 474 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 98.07 | 0.00 | 3972.00 | 399 |
| easy_to_hard | base_policy | 50 | 82 | 2 | 16 | 80.17 | 61.65 | 1.30 | 457 |

# mappo_selfplay_steppen — MAPPO self-play + step -0.005 (valid)

Config: `OPPONENT_MODE=selfplay`, `STEP_REWARD=-0.005`, `BASE_MIX_PROB=0`. S_B = **0.783** (hard 0.150 / easy 0.783).

## Tốt ở đâu
- Easy→hard vs base: **thắng 82%**, kill 80.2%, death 61.7% → S_B 0.783.
- Easy vs base trên easy: thắng 100%, kill 78.8%.
- Easy vs random 100%, kill 98.2%.

## Chưa tốt ở đâu
- Hard vs base: draw 24%, thua 76%, **kill 0.6%**, death 46.7% → S_B hard 0.150.
- Hard vs random: thắng 100% nhưng kill chỉ 10.9%, 500 bước.
- Episode dài 400–500 bước ở hầu hết cặp.

## Nguyên nhân khả dĩ
- Step penalty phá draw equilibrium, easy policy tấn công thật và transfer tốt (82% thắng base).
- Hard policy vẫn yếu: train trực tiếp trên hard + self-play snapshot khó hội tụ; kill 0.6% cho thấy gần như không giao chiến.
- So sánh: IPPO step -0.005 = 0.586; IPPO step -0.01 = 0.909 → **step -0.01 mạnh hơn**, và MAPPO step -0.005 (0.783) nằm giữa.

## Đề xuất
1. `mappo_selfplay_step01_hi` — MAPPO self-play + step -0.01 + **hard init from easy**: tận dụng easy policy 0.783 để cứu hard policy (giống chiến lược đã queue cho IPPO).
2. `mappo_selfplay_step01` (đã pending) — MAPPO step -0.01 không hard-init, để so sánh.

### vdn_geo_imit005 — VDN floors + v13-only opponent with imitation 0.05

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13  
account: Viettran12 · kernel: `viettran12/value-vdn-geo-imit005` · version: v1  
pulled: 08:39 09/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.05, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.005, "GEO_RANK_MIN": 0.08, "FEATURE_Q": false, "NSTEP": 1}`  
training: 55.1 min  
S_B(hard policy) = 0.7713 · S_B(easy→hard policy) = 0.4983

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 94.44 | 0.00 | 1530.00 | 500 |
| easy_to_easy | base_policy | 20 | 35 | 0 | 65 | 94.26 | 96.85 | 0.97 | 58 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 98.52 | 0.00 | 3990.00 | 394 |
| hard_to_hard | base_policy | 50 | 82 | 2 | 16 | 98.52 | 91.21 | 1.08 | 123 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 95.28 | 0.00 | 3859.00 | 484 |
| easy_to_hard | base_policy | 50 | 50 | 0 | 50 | 94.37 | 96.10 | 0.98 | 94 |

# vdn_geo_imit005 — VDN imitation 0.05 (valid)

Config: v13-only opponent + floors, imitation **0.05**, ranking 0.8. S_B = **0.771** (hard 0.771 / transfer 0.630).

## Kết quả
- Hard vs base: win 82%, draw 2%, thua 16%, kill 98.5%, **death 91.2%**, 123 bước → 0.771.
- Easy vs base: win 35%, thua 65%, kill 94.3%, death 96.9%, 58 bước → 0.391.
- Transfer vs base: win 50%, thua 50%, kill 94.4%, death 96.1% → 0.630.
- Vs random: 100% thắng, kill 94–99%.

## Đánh giá: 0.1 là điểm ngọt, không phải càng thấp càng tốt
| imitation | S_B hard | transfer | death hard |
|---|---:|---:|---:|
| 0.05 | 0.771 | 0.630 | **91.2%** |
| **0.10** | **0.939** | **0.767** | **59.5%** |
| 0.20 | 0.814 | 0.716 | 89.1% |

- Quan hệ **hình chữ U**: quá thấp (0.05) → thiếu guidance, policy all-in (death 91%); quá cao (0.2) → bám teacher cứng, cũng all-in (death 89%); **0.1 cân bằng cả hai** (death 59.5%).
- Easy/transfer sụp ở 0.05 (death ~96%) — policy không học được cách giữ quân khi không có đủ guidance.

## Kết luận
- `GEO_IMIT_WEIGHT=0.1` là cấu hình tối ưu cho VDN (0.939 / 0.767).
- Chờ `vdn_geo_imit015` (0.15) để xác nhận đỉnh nằm trong khoảng 0.1–0.15.

### qtran_floor_b16_eps02 — QTRAN floors + batch 16 with epsilon floor 0.02 (v8 exploration decay)

family: value-based · algorithm: QTRAN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: Viettran12 · kernel: `viettran12/value-qtran-floor-b16-eps02` · version: v1  
pulled: 12:46 09/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 16, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.02, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qtran", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.02, "GEO_RANK_MIN": 0.08, "FEATURE_Q": false, "NSTEP": 1, "DUELING_Q": false, "GEO_RANK_MIN_VISIBLE": 0.0, "GEO_RANK_MIN_HIDDEN": 0.0}`  
training: 55.1 min  
S_B(hard policy) = 0.7489 · S_B(easy→hard policy) = 0.7335

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 98.52 | 0.00 | 1596.00 | 420 |
| easy_to_easy | base_policy | 20 | 100 | 0 | 0 | 99.81 | 80.31 | 1.24 | 130 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 98.47 | 0.00 | 3988.00 | 402 |
| hard_to_hard | base_policy | 50 | 80 | 0 | 20 | 95.43 | 86.57 | 1.10 | 277 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 97.73 | 0.02 | 3958.00 | 429 |
| easy_to_hard | base_policy | 50 | 78 | 0 | 22 | 95.80 | 86.30 | 1.11 | 164 |

# vdn_qtran_floor_b16_eps02 — QTRAN floors + b16 với epsilon floor 0.02 (valid)

Config: như kỷ lục `qtran_floor_b16` nhưng `EPS_END=0.02` (kỹ thuật v8: giảm khám phá trước đối thủ mạnh). S_B = **0.749** (hard 0.749 / transfer 0.734).

## Kết quả
- Hard vs base: win 80%, thua 20%, kill 95.4%, death 86.6%, 277 bước → 0.749.
- Easy vs base: win 100%, kill 99.8%, death 80.3% → 0.861.
- Transfer vs base: win 78%, kill 95.8%, death 86.3% → 0.734.
- Vs random: 100% thắng.

## Đánh giá: giảm exploration có hại
| QTRAN floor + b16 | EPS_END | hard | transfer | death hard |
|---|---:|---:|---:|---:|
| **chuẩn** | 0.05 | **0.976** | **0.944** | 13.5% |
| **eps02** | 0.02 | 0.749 | 0.734 | **86.6%** |

- Giảm epsilon 0.05 → 0.02 làm **hard 0.976 → 0.749**, death 13.5% → 86.6%.
- Lý do: với batch 16 + replay 512, mỗi update đã ít; exploration thấp khiến buffer kém đa dạng, policy rơi vào lối chơi hung hăng cục bộ và không quay lại được.
- Kỹ thuật v8 của teammate hiệu quả trong bối cảnh của họ (nhiều update hơn, reward khác), không chuyển sang ta.

## Kết luận
- Giữ `EPS_END=0.05`.
- Vòng 35 đến giờ: league 0.851, dueling 0.877, eps02 0.749 — **không kỹ thuật đơn lẻ nào vượt 0.976**. Còn `dueling_b16` (VDN) và 2 `rankcond`.

### vdn_geo_combo_shaping — VDN combo + survivor/outcome rewards (hard-oriented)

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-vdn-geo-combo-shaping` · version: v1  
pulled: 07:32 09/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 2.0, "OUTCOME_BONUS": 0.6, "GEO_IMIT_MIN": 0.02, "GEO_RANK_MIN": 0.08, "FEATURE_Q": false, "NSTEP": 1}`  
training: 55.1 min  
S_B(hard policy) = 0.7469 · S_B(easy→hard policy) = 0.7169

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 96.11 | 0.00 | 1557.00 | 497 |
| easy_to_easy | base_policy | 20 | 75 | 0 | 25 | 97.96 | 91.05 | 1.08 | 105 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 98.74 | 0.02 | 3999.00 | 402 |
| hard_to_hard | base_policy | 50 | 80 | 0 | 20 | 98.17 | 91.28 | 1.08 | 142 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 96.02 | 0.02 | 3889.00 | 488 |
| easy_to_hard | base_policy | 50 | 76 | 0 | 24 | 97.23 | 88.32 | 1.10 | 134 |

# vdn_geo_combo_shaping — VDN combo + survivor/outcome (valid)

Config: floors + v13-only opponent + `SURVIVOR_TRADE_WEIGHT=2.0`, `OUTCOME_BONUS=0.6`. S_B = **0.747** (hard 0.747 / transfer 0.741).

## Kết quả
- Hard vs base: win 80%, thua 20%, kill 98.2%, **death 91.3%**, 142 bước → 0.747.
- Easy vs base: win 75%, kill 98.0%, death 91.0%, 105 bước → 0.714.
- Transfer vs base: win 76%, kill 97.2%, death 88.3% → 0.741.
- Vs random: 100% thắng, kill 96–99%.

## Đánh giá
| VDN | hard | transfer | death hard |
|---|---:|---:|---:|
| vdn_geo_shaping (chỉ shaping) | **0.966** | 0.033 | 22.5% |
| vdn_geo_combo (sàn + v13) | 0.814 | 0.716 | 89.1% |
| **vdn_geo_combo_shaping** | 0.747 | 0.741 | **91.3%** |

- Thêm shaping vào combo còn **làm tệ hơn** (0.814 → 0.747): death chạm 91.3%, trận 105–142 bước.
- Trước đây shaping **một mình** cho death 22.5% (bản tốt nhất về giữ quân); khi kết hợp với đối thủ v13 thuần + sàn, tác dụng đảo ngược hoàn toàn.

## Kết luận
- Ba đòn bẩy (sàn, v13 thuần, shaping) **không thể xếp chồng** — mỗi lần thêm vào đều đẩy policy xa hơn về phía all-in và giảm điểm.
- Chốt: dùng **đòn bẩy đơn lẻ**, chọn theo mục tiêu. `vdn_geo_shaping` giữ kỷ lục hard (0.966), `vdn_qtran_geo_floor` tốt nhất về tổng quát (0.927/0.934).

### mappo_rand_focus05 — Random opponent + focus-fire shaping 0.5

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: random  
account: Viettran12 · kernel: `viettran12/policy-mappo-rand-focus05` · version: v1  
pulled: 18:51 29/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.5, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.7052 · S_B(easy→hard policy) = 0.0503

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.12 | 810.00 | 34 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 51.85 | 100.00 | 0.52 | 35 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.02 | 4050.00 | 37 |
| hard_to_hard | base_policy | 50 | 74 | 0 | 26 | 96.27 | 83.11 | 1.16 | 156 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.37 | 270.00 | 38 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 50.05 | 99.70 | 0.50 | 133 |

# mappo_rand_focus05 — focus-fire shaping 0.5 (valid)

Config: `BASE_MIX_PROB=0`, `FOCUS_SHAPING=0.5`. S_B = **0.705** (hard 0.705 / easy 0.050).

## Tốt ở đâu
- Hard vs base: thắng **74%**, kill 96.3%, 156 bước — nhỉnh hơn `mappo_rand_nopen` (72%, 96.0%).
- Hard/easy vs random: 100% thắng, kill 100%, 34–37 bước.
- Transfer random: 100% thắng.
- S_B 0.705 — **cao nhất trong leaderboard valid hiện tại** (hơn nopen 0.695 một chút).

## Chưa tốt ở đâu
- Hard vs base death vẫn **83.1%**.
- Easy policy sụp hoàn toàn: easy vs base trên easy **thua 100%**, kill 51.9%, death 100%, chỉ 35 bước.
- Easy→hard vs base: thua 100%, kill 50.0%, death 99.7% → S_B easy 0.050 (tệ nhất từ trước tới nay).

## Nguyên nhân khả dĩ
- Focus shaping thưởng dứt điểm địch yếu nhất → policy hard tập trung đúng mục tiêu, kill tăng nhẹ.
- Ở easy setting, policy lao vào mục tiêu yếu mà bỏ qua đội hình → bị quét sạch trong ~35 bước, death 100%.
- Hệ số 0.5 có thể quá mạnh, tạo hành vi “chasing” cực đoan; hard chịu được vì địa hình/zone khác, easy thì không.

## Đề xuất
1. `mappo_rand_focus02` — `FOCUS_SHAPING=0.2`: giảm lực shaping để cứu easy policy, kỳ vọng hard vẫn ~0.7.
2. `mappo_rand_focus05_nopen` — `FOCUS_SHAPING=0.5` + `ATTACK_PENALTY=0`: kết hợp focus với đòn bẩy mạnh nhất hiện tại (nopen), kỳ vọng hard >0.72.

### mappo_heur13_combat — MAPPO + combat preset vs team heuristic bot v13

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: heuristic13  
account: Viettran12 · kernel: `viettran12/policy-mappo-heur13-combat` · version: v1  
pulled: 09:08 07/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.002, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -0.2, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": 0.0, "ACTION_MASK": true, "ATK_REWARD": 0.4, "APPROACH_COEF": 0.4, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.7014 · S_B(easy→hard policy) = 0.6030

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 25.25 | 0.00 | 409.00 | 500 |
| easy_to_easy | base_policy | 20 | 65 | 15 | 20 | 9.32 | 9.63 | 0.97 | 483 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 31.65 | 0.00 | 1282.00 | 500 |
| hard_to_hard | base_policy | 50 | 54 | 42 | 4 | 7.46 | 6.05 | 1.23 | 500 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 28.89 | 0.00 | 1170.00 | 500 |
| easy_to_hard | base_policy | 50 | 44 | 38 | 18 | 6.49 | 7.53 | 0.86 | 494 |

*Chờ Claude phân tích (analysis queue).*

### mappo_rand_nopen — Random opponent + no attack penalty

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: random  
account: truongdinhduc06 · kernel: `truongdinhduc06/policy-mappo-rand-nopen` · version: v1  
pulled: 16:39 29/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": 0.0, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.6946 · S_B(easy→hard policy) = 0.2910

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.00 | 1620.00 | 52 |
| easy_to_easy | base_policy | 20 | 10 | 0 | 90 | 76.98 | 96.23 | 0.80 | 206 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.02 | 4050.00 | 37 |
| hard_to_hard | base_policy | 50 | 72 | 2 | 26 | 96.05 | 85.46 | 1.12 | 138 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.98 | 0.02 | 4049.00 | 74 |
| easy_to_hard | base_policy | 50 | 24 | 4 | 72 | 77.93 | 94.96 | 0.82 | 257 |

# mappo_rand_nopen — random opponent + no attack penalty (valid protocol)

Config: `BASE_MIX_PROB=0`, `ATTACK_PENALTY=0`. S_B = **0.695** (hard 0.695 / easy 0.291).

## Tốt ở đâu
- Hard vs base: thắng **72%** (so với 32% của `mappo_rand`), kill 96.0% — bỏ attack penalty cải thiện mạnh khả năng chiến đấu.
- Hard vs random: 100% thắng, kill 100%, 37 bước.
- Transfer random: 100% thắng.
- S_B hard 0.695 — cao nhất trong batch valid hiện tại.

## Chưa tốt ở đâu
- Death trước base vẫn **85.5%**; easy policy transfer rất kém: thắng 24%, death 95% → S_B easy 0.291.
- Easy vs base trên easy chỉ thắng 10%, death 96% — easy policy collapse khi gặp base.
- S_B 0.695 < 0.95; death quá cao.

## Nguyên nhân khả dĩ
- Bỏ attack penalty → policy tấn công không do dự, kill cao; nhưng không có cơ chế học giữ quân vì random opponent không trừng phạt đủ.
- Easy policy collapse: ở easy setting, policy học hành vi aggressive nhưng base phản công hiệu quả → thua nặng.
- Death 85–95% là điểm nghẽn cần xử lý: tăng phạt chết hoặc shaping tụ quân.

## Đề xuất
1. `mappo_rand_nopen_dead15` — `ATTACK_PENALTY=0`, `DEAD_PENALTY=-1.5`: giảm death 85% trong khi giữ kill 96%.
2. `mappo_rand_nopen_adv005` — `ATTACK_PENALTY=0`, `ADV_SHAPING=0.05`: thưởng cục bộ đông hơn địch để học đánh hội đồng, kỳ vọng giảm death.

### ippo_selfplay_step01_mask — IPPO self-play + step -0.01 + action mask (mask ablation)

family: policy-based · algorithm: IPPO  
protocol: valid (baseline-free training)  
opponent: selfplay  
account: phongnguyen0301 · kernel: `phongnguyen0301/policy-ippo-selfplay-step01-mask` · version: v1  
pulled: 04:34 02/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.01, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": true, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "selfplay", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "local", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.5563 · S_B(easy→hard policy) = 0.6821

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 89.01 | 0.06 | 1442.00 | 500 |
| easy_to_easy | base_policy | 20 | 95 | 0 | 5 | 78.77 | 65.74 | 1.20 | 500 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 10.81 | 0.00 | 438.00 | 500 |
| hard_to_hard | base_policy | 50 | 14 | 86 | 0 | 0.52 | 0.22 | 2.33 | 500 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 87.51 | 0.00 | 3544.00 | 493 |
| easy_to_hard | base_policy | 50 | 68 | 8 | 24 | 54.44 | 48.35 | 1.13 | 482 |

# mappo_ippo_selfplay_step01_mask — IPPO self-play + step −0.01 + action mask (valid)

Config: `CRITIC_MODE=local`, `OPPONENT_MODE=selfplay`, `STEP_REWARD=-0.01`, `ACTION_MASK=True`, các knob khác mặc định (atk reward 0.2). S_B = **0.682** (hard 0.556 / easy 0.682).

## Kết quả
- Hard vs base: thắng 14%, **draw 86%**, kill 0.5%, death 0.2%, đủ 500 bước → S_B 0.556.
- Easy (transfer) vs base: thắng 68%, thua 24%, kill 54.4%, death 48.3% → 0.682.
- Vs random: thắng 100% nhưng episode dài (500 bước, kill 10.8% ở hard).

## So với baseline không mask (`mappo_ippo_selfplay_step01` = 0.909)
- **Mask một mình làm giảm mạnh dòng hard** (0.909 → 0.556) bằng cách đẩy policy vào **cân bằng hoà**: khi không đánh được ô trống, policy chọn phòng thủ/giữ vị trí và để trận kéo tới timeout (86% draw).
- Chỉ số kill tụt từ ~94% xuống 0.5% — policy gần như không giao chiến.
- Dòng transfer tăng (0.682) nhưng không bù được.

## Nguyên nhân khả dĩ
- Trong self-play, mask loại bỏ “action đánh” khỏi không gian hành vi ở phần lớn thời điểm (địch chưa vào ô kề) → tín hiệu học tấn công thưa hơn; step −0.01 lại phạt kéo dài nhưng không đủ để thúc giao chiến.
- Mask hữu ích cho mô hình combat có thêm reward đánh dày (xem `rand_combat`/`ippo_selfplay_step01_combat` đang chạy), nhưng **tách riêng mask thì có hại**.

## Kết luận
- Không dùng mask đơn lẻ cho IPPO self-play; chờ kết quả `ippo_selfplay_step01_combat` (mask + atk 0.4) để xác nhận mask chỉ hiệu quả khi đi kèm thưởng công kích.

### mappo_selfplay_step01_hi — MAPPO self-play + step -0.01 + hard init from easy

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: selfplay  
account: linhkhanhtruong · kernel: `linhkhanhtruong/policy-mappo-selfplay-step01-hi` · version: v1  
pulled: 09:28 01/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.01, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "selfplay", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": true, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.6284 · S_B(easy→hard policy) = 0.0922

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 95 | 5 | 0 | 3.40 | 0.19 | 18.33 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 20 | 80 | 0.12 | 34.32 | 0.00 | 457 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 66.81 | 0.00 | 2706.00 | 500 |
| hard_to_hard | base_policy | 50 | 62 | 10 | 28 | 25.41 | 33.01 | 0.77 | 454 |
| easy_to_hard | random | 50 | 82 | 18 | 0 | 4.47 | 0.20 | 22.62 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 8 | 92 | 0.05 | 39.83 | 0.00 | 437 |

# mappo_selfplay_step01_hi — MAPPO self-play + step -0.01 + hard init from easy

Config: `OPPONENT_MODE=selfplay`, `STEP_REWARD=-0.01`, `INIT_HARD_FROM_EASY=True`, `BASE_MIX_PROB=0`. S_B = **0.628** (hard 0.628 / easy 0.092).

## Tốt ở đâu
- **Hard vs base: thắng 62%, draw 10%, chỉ thua 28%, death 33.0%** — hard policy tốt nhất trong nhóm step/self-play.
- Hard vs random: thắng 100%, kill 66.8%.
- Hard episode 454 bước.

## Chưa tốt ở đâu
- **Easy policy sụp:** easy vs base thua 80%, kill 0.12%; easy→hard vs base thua 92%, kill 0.05% → S_B easy 0.092.
- Easy vs random chỉ thắng 95% nhưng kill 3.4%.
- S_B tổng 0.628, thấp hơn bản không hard-init của IPPO (0.909) và MAPPO (0.783/0.426 tùy step).

## Nguyên nhân khả dĩ
- Hard-init giúp hard policy rất nhiều: từ 0% lên 62% thắng base, death giảm còn 33%.
- Nhưng easy policy lại sụp (từ 40–95% xuống 0%) — hiện tượng đã gặp ở IPPO hard-init. Nguyên nhân có thể do tương tác train/eval giữa hai setting hoặc dao động self-play; chưa đủ bằng chứng để khẳng định.
- Kết quả không nhất quán: hard-init tốt cho hard, hại easy.

## Đề xuất
- Không queue thêm hard-init cho đến khi hiểu vì sao easy policy sụp.
- Nếu chấp nhận tối ưu hard, cấu hình này cho hard policy mạnh nhất (62% win) — nhưng không dùng được cho cả 6 dòng.

### maddpg_combat_selfplay_b3520 — MADDPG combat + self-play, easy 35 / hard 20 min

family: policy-based · algorithm: MADDPG  
protocol: valid (baseline-free training)  
opponent: selfplay  
account: phongnguyen0301 · kernel: `phongnguyen0301/policy-maddpg-combat-selfplay-b3520` · version: v1  
pulled: 10:16 02/12/26  
config: `{"EASY_MINUTES": 35.0, "HARD_MINUTES": 20.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.002, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.00025, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -0.2, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": 0.0, "ACTION_MASK": true, "ATK_REWARD": 0.4, "APPROACH_COEF": 0.4, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "selfplay", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "maddpg", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.6121 · S_B(easy→hard policy) = 0.0555

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 99.81 | 0.06 | 1617.00 | 135 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 51.05 | 97.53 | 0.52 | 382 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 18.77 | 0.00 | 760.00 | 500 |
| hard_to_hard | base_policy | 50 | 38 | 52 | 10 | 1.38 | 1.28 | 1.08 | 500 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.02 | 4050.00 | 73 |
| easy_to_hard | base_policy | 50 | 0 | 2 | 98 | 44.15 | 96.62 | 0.46 | 375 |

# vdn_maddpg_combat_selfplay_b3520 — self-play, easy 35 / hard 20 (valid)

Config: MADDPG combat self-play (snapshot mới nhất của chính run), `easy 35 / hard 20`, seed 0. S_B = **0.612** (hard 0.612 / easy 0.056).

## Kết quả
- Hard vs base: thắng 38%, **draw 52%**, thua 10%, **kill 1.4%, death 1.3%**, đủ 500 bước → 0.612.
- Easy (transfer) vs base: **thua 98%**, kill 44.1%, death 96.6% → 0.056.
- Vs random: thắng 100% nhưng episode dài (500 bước, kill 18.8% hard).

## So với self-play 30/25 (0.967)
- Giảm hard xuống 20 phút khiến policy rơi vào **cân bằng phòng thủ**: gần như không giao chiến (kill 1.4%, death 1.3%), hòa 52% — S_B chỉ còn 0.612.
- Dòng transfer cũng sụp (0.056) dù easy được 35 phút: kéo dài easy không bù được việc hard thiếu thời gian, và self-play làm policy thận trọng hơn.
- Kết luận: với MADDPG combat + self-play, **hard cần ít nhất 25 phút**; 20 phút là dưới ngưỡng hội tụ.

## So sánh đầy đủ self-play (30/25)
| seed | S_B hard | S_B transfer |
|---|---|---|
| 0 | **0.967** | 0.477 |
| 1 | 0.859 | 0.043 |
| (35/20, seed 0) | 0.612 | 0.056 |

- 30/25 self-play: 0.967 / 0.859 — vẫn là cấu hình ổn định nhất.
- 35/20: 0.612 — loại.

### maddpg_combat_seed0 — MADDPG discrete + combat actor/rewards (teammate notebook), random opponent

family: policy-based · algorithm: MADDPG  
protocol: valid (baseline-free training)  
opponent: random  
account: linhkhanhtruong · kernel: `linhkhanhtruong/policy-maddpg-combat-seed0` · version: v1  
pulled: 20:03 01/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 25.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.002, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.00025, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -0.2, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": 0.0, "ACTION_MASK": true, "ATK_REWARD": 0.4, "APPROACH_COEF": 0.4, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "random", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "maddpg", "DETERMINISTIC_EVAL": false}`  
training: 50.0 min  
S_B(hard policy) = 0.6068 · S_B(easy→hard policy) = 0.2219

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.00 | 1620.00 | 35 |
| easy_to_easy | base_policy | 20 | 65 | 0 | 35 | 93.46 | 84.94 | 1.10 | 202 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 99.95 | 0.10 | 1012.00 | 55 |
| hard_to_hard | base_policy | 50 | 60 | 6 | 34 | 94.32 | 91.53 | 1.03 | 367 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.05 | 2025.00 | 49 |
| easy_to_hard | base_policy | 50 | 18 | 0 | 82 | 73.14 | 95.26 | 0.77 | 290 |

# vdn_maddpg_combat_seed0 — MADDPG rời rạc + CombatActor của thành viên (valid)

Config (nguyên bản của thành viên, chỉ thêm dòng eval base): `maddpg_discrete`, `combat_maddpg=True`, lr 2.5e-4, `replay_steps=512`, `batch_steps=8`, `tau=0.01`, reward args `step -0.002 / dead -0.2 / attack_penalty 0 / attack_opponent_reward 0.4`, `approach_coef=0.4`, train 25 phút/setting, đối thủ random. S_B = **0.607** (hard 0.607 / easy 0.222).

## Tốt ở đâu
- **Hard vs base: thắng 60%, draw 6%, kill 94.3%** — cao thứ hai trong toàn bộ các run hợp lệ (chỉ sau IPPO self-play step −0.01 = 0.909), vượt xa `qmix_scale81` (0.433) và mọi run giá trị khác.
- Vs random áp đảo tuyệt đối: hard 100% win, kill 99.95%, death 0.1%, chỉ **55 bước**; transfer 100% win, kill 100%, 49 bước; easy 100% win, 35 bước.
- Huấn luyện đúng 50 phút (3001 s), 6 dòng eval đầy đủ sau khi thêm base.

## Chưa tốt ở đâu
- **Easy (transfer) vs base yếu:** thắng 18%, thua 82%, death 95.3% → S_B easy 0.222. Actor easy chưa đủ mạnh khi gặp base.
- Death vs base rất cao (91.5% hard, 95.3% easy) — chiến thuật đánh đổi quân mạnh; thắng nhờ kill 94% nhưng nếu base giỏi hơn sẽ sụp.
- S_B trung bình 6 dòng bị kéo xuống bởi dòng easy.

## Vì sao ăn đứt MADDPG của mình (0.006)
1. **CombatActor:** head 3×3 cục bộ + **mask hành động tấn công** chỉ khi ô địch có quân → không bao giờ đánh hụt, học nhanh.
2. **Reward chiến đấu dày:** +0.4 mỗi đòn trúng, approach 0.4, dead −0.2, step −0.002 → tín hiệu tấn công rõ ràng; bản của mình chỉ có reward gốc + approach 0.05.
3. **Gumbel-softmax straight-through + replay action của các agent khác** khi tính policy gradient — actor nhận gradient đúng của Q(s,a_i) mà vẫn giữ tính rời rạc.
4. Curriculum ngầm: easy (map cố định) hội tụ combat trước, hard (map ngẫu nhiên) chỉ cần tinh chỉnh.

## Đề xuất
- Đây là **ứng viên value/actor-critic tốt nhất** cho report và là bằng chứng rằng “MADDPG + combat shaping + masking” hội tụ được.
- Hướng tiếp theo (khi có quota 05/12): (a) chạy seed khác để kiểm định độ ổn định; (b) tăng budget hard lên 30 phút; (c) port CombatActor/mask sang MAPPO để so sánh công bằng trong cùng khung của mình.

### maddpg_combat_b3025_seed1 — MADDPG combat (teammate notebook), easy 30 / hard 25 min, seed 1

family: policy-based · algorithm: MADDPG  
protocol: valid (baseline-free training)  
opponent: random  
account: phongnguyen0301 · kernel: `phongnguyen0301/policy-maddpg-combat-b3025-seed1` · version: v1  
pulled: 00:07 02/12/26  
config: `{"EASY_MINUTES": 30.0, "HARD_MINUTES": 25.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.002, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.00025, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -0.2, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": 0.0, "ACTION_MASK": true, "ATK_REWARD": 0.4, "APPROACH_COEF": 0.4, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "random", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "maddpg", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.1944 · S_B(easy→hard policy) = 0.6010

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.12 | 810.00 | 34 |
| easy_to_easy | base_policy | 20 | 75 | 5 | 20 | 90.93 | 88.33 | 1.03 | 500 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 99.98 | 0.02 | 4049.00 | 59 |
| hard_to_hard | base_policy | 50 | 14 | 0 | 86 | 79.68 | 97.31 | 0.82 | 159 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.80 | 0.00 | 4042.00 | 112 |
| easy_to_hard | base_policy | 50 | 60 | 4 | 36 | 90.17 | 85.16 | 1.06 | 367 |

# vdn_maddpg_combat_b3025_seed1 — cùng cấu hình 0.933 nhưng seed 1 (valid)

Config: MADDPG combat của thành viên, easy 30 / hard 25, `TRAIN_SEED=1` (bản gốc seed 0). S_B = **0.601** (hard 0.194 / easy 0.601).

## Kết quả
- Hard vs base: **chỉ thắng 14%**, thua 86%, kill 79.7%, death 97.3%, 159 bước → S_B hard 0.194.
- Easy (transfer) vs base: thắng 60%, kill 90.2%, death 85.2%, 367 bước → S_B easy 0.601.
- Vs random vẫn tuyệt đối (100% win, kill ~100%).

## Ý nghĩa: 0.933 là may mắn của seed 0, không phải sức mạnh ổn định
Ba lần chạy cùng họ cấu hình:

| run | seed | budget | hard vs base | easy→hard vs base | S_B |
|---|---|---|---|---|---|
| b3025 | 0 | 30/25 | **100% win** | 88% win | **0.933** |
| b3025_seed1 | 1 | 30/25 | 14% win | 60% win | 0.601 |
| combat_seed0 (gốc) | 0 | 25/25 | 60% win | 18% win | 0.607 |

- Phương sai giữa seed 0 và seed 1 ở dòng hard là **86 điểm phần trăm win** — với training theo wall-clock, mỗi seed rơi vào một “thung lũng” hội tụ khác nhau.
- Dòng easy ổn định hơn (0.22 → 0.83 → 0.60) nhưng vẫn dao động lớn.
- Vì vậy **không thể tuyên bố 0.933 là năng lực thật**; ước lượng trung thực là ~0.6–0.7 với độ lệch chuẩn lớn, cần ≥3 seed mới đủ tin.

## Hệ quả cho submission
- Nếu nộp notebook này làm ứng viên chính, cần chọn seed có kết quả tốt **và** kiểm chứng bằng nhiều seed; hoặc dùng ensemble/checkpoint-selection dựa trên eval (không dùng base để train).
- Các run `selfplay`/`league` sắp chạy có thể giảm phương sai (đối thủ đa dạng hơn random) — đó là giả thuyết đáng kiểm tra nhất hiện tại.

### qtran_geo_b16 — QTRAN + guidance with batch 16

family: value-based · algorithm: QTRAN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: TrgDinKai · kernel: `trgdinkai/value-qtran-geo-b16` · version: v1  
pulled: 04:20 09/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 16, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qtran", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.0, "GEO_RANK_MIN": 0.0}`  
training: 55.1 min  
S_B(hard policy) = 0.2978 · S_B(easy→hard policy) = 0.5981

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 98.77 | 0.00 | 1600.00 | 371 |
| easy_to_easy | base_policy | 20 | 60 | 0 | 40 | 78.58 | 75.74 | 1.04 | 422 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 96.30 | 0.00 | 3900.00 | 477 |
| hard_to_hard | base_policy | 50 | 26 | 0 | 74 | 78.15 | 88.37 | 0.88 | 388 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 85.90 | 0.00 | 3479.00 | 469 |
| easy_to_hard | base_policy | 50 | 58 | 8 | 34 | 61.98 | 59.85 | 1.04 | 479 |

# vdn_qtran_geo_b16 — QTRAN + guidance with batch 16 (valid)

Config: `VALUE_ALGO=qtran`, v13 curriculum, imitation 0.2 + ranking 0.8, **batch 16**. S_B = **0.598** (hard 0.298 / transfer 0.598).

## Kết quả
- Hard vs base: win 26%, thua 74%, kill 78.1%, death 88.4%, 388 bước → 0.298.
- Easy vs base: win 60%, kill 78.6%, death 75.7% → 0.500.
- Transfer vs base: win 58%, draw 8%, kill 62.0%, death 59.9% → **0.598**.
- Vs random: 100% thắng, kill 86–99%.

## Đánh giá
| QTRAN | S_B hard | transfer |
|---|---:|---:|
| vdn_qtran_geo (batch 8) | **0.930** | 0.673 |
| vdn_qtran_geo_floor (batch 8 + sàn) | 0.927 | **0.934** |
| **vdn_qtran_geo_b16** (batch 16) | 0.298 | 0.598 |

- Batch 16 **làm hỏng hard** của QTRAN mạnh hơn cả VDN (0.930 → 0.298): số update ít hơn + mixer phức tạp hơn → hội tụ chậm.
- Transfer cũng chỉ 0.598 (thấp hơn bản batch 8 + sàn 0.934).

## Kết luận
- Với QTRAN, **batch 8 là bắt buộc**; nếu muốn nhiều dữ liệu hơn mỗi update thì phải tăng thời gian train chứ không tăng batch.
- `vdn_qtran_geo_floor` (0.927 / 0.934) vẫn là cấu hình QTRAN tốt nhất.

### vdn_geo_replay_b32 — VDN + guidance + engagement replay retested with batch 32

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: phongnguyen0301 · kernel: `phongnguyen0301/value-vdn-geo-replay-b32` · version: v1  
pulled: 21:18 08/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 32, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": true, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.0, "GEO_RANK_MIN": 0.0}`  
training: 55.1 min  
S_B(hard policy) = 0.4174 · S_B(easy→hard policy) = 0.5967

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 10.86 | 0.00 | 176.00 | 500 |
| easy_to_easy | base_policy | 20 | 30 | 60 | 10 | 2.22 | 1.91 | 1.16 | 500 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 69.60 | 0.00 | 2819.00 | 500 |
| hard_to_hard | base_policy | 50 | 38 | 6 | 56 | 61.38 | 72.00 | 0.85 | 412 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 13.36 | 0.00 | 541.00 | 500 |
| easy_to_hard | base_policy | 50 | 36 | 52 | 12 | 2.35 | 1.65 | 1.42 | 500 |

# vdn_geo_replay_b32 — VDN + guidance + engagement replay, batch 32 (valid)

Config: `VALUE_ALGO=vdn`, v13 curriculum, imitation 0.2 + ranking 0.8 + `ENGAGEMENT_REPLAY=True`, **`VDN_BATCH=32`**. S_B = **0.597** (hard 0.417 / transfer 0.597).

## Kết quả
- Hard vs base: win 38%, draw 6%, thua 56%, kill 61.4%, death 72.0%, 412 bước → 0.417.
- Easy vs base: win 30%, **draw 60%**, kill 2.2%, death 1.9% → 0.537.
- Transfer vs base: win 36%, draw 52%, kill 2.3%, death 1.7% → **0.597**.
- Vs random: 100% thắng, kill 11–70%.

## Đánh giá: batch lớn giúp replay nhưng không cứu được
| VDN | S_B hard | S_B transfer |
|---|---:|---:|
| **vdn_geo** (không replay, batch 8) | **0.939** | 0.353 |
| vdn_geo_replay (replay, batch 8) | 0.400 | 0.419 |
| **vdn_geo_replay_b32** (replay, batch 32) | **0.417** | **0.597** |

- Tăng batch từ 8 → 32 **không cải thiện hard** (0.400 → 0.417) nhưng **transfer tăng mạnh** (0.419 → 0.597) — replay + batch lớn tạo policy ổn định, chơi hoà tốt ở easy/transfer.
- Vẫn kém xa bản không replay ở hard (0.939). Kết luận: replay **thật sự có hại** cho hard, không phải chỉ do batch nhỏ.

## Kết luận
- Nếu mục tiêu là **transfer**, replay + batch 32 (0.597) là con số transfer tốt nhất của nhánh VDN tới giờ — hơn cả batch 16 (0.508).
- Nếu mục tiêu là **hard**, bỏ replay là bắt buộc.
- Hướng tối ưu còn lại: sàn guidance (`vdn_geo_floor`, `vdn_geo_b16_floor` đang chạy).

### ippo_selfplay_step005 — IPPO self-play + step reward -0.005

family: policy-based · algorithm: IPPO  
protocol: valid (baseline-free training)  
opponent: selfplay  
account: Viettran12 · kernel: `viettran12/policy-ippo-selfplay-step005` · version: v1  
pulled: 13:34 30/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.005, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "selfplay", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "local", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.1443 · S_B(easy→hard policy) = 0.5860

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 99.75 | 0.06 | 1616.00 | 302 |
| easy_to_easy | base_policy | 20 | 75 | 0 | 25 | 98.09 | 88.46 | 1.11 | 234 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 98.72 | 0.00 | 3998.00 | 369 |
| hard_to_hard | base_policy | 50 | 4 | 6 | 90 | 77.43 | 89.14 | 0.87 | 500 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.78 | 0.00 | 4041.00 | 284 |
| easy_to_hard | base_policy | 50 | 60 | 0 | 40 | 86.77 | 80.79 | 1.07 | 331 |

# mappo_ippo_selfplay_step005 — IPPO self-play + step reward -0.005 (valid)

Config: `CRITIC_MODE=local`, `OPPONENT_MODE=selfplay`, `STEP_REWARD=-0.005`, `BASE_MIX_PROB=0`. S_B = **0.586** (hard 0.144 / easy 0.586).

## Tốt ở đâu
- Easy vs base: **thắng 75%, kill 98.1%**, 234 bước (so với self-play không phạt step: draw 70%, kill 0.8%).
- Easy→hard vs base: **thắng 60%, kill 86.8%**, 331 bước → S_B easy **0.586** (trước đó 0.466 toàn draw).
- Hard/easy vs random: 100% thắng, kill ~99%.

## Chưa tốt ở đâu
- Hard vs base: chỉ thắng 4%, death **89.1%**, kill 77.4%, 500 bước → S_B hard 0.144.
- Easy→hard death 80.8%; easy vs base death 88.5% — vẫn đổi quân nhiều.
- S_B tổng 0.586, thấp hơn MAPPO ehp02 (0.880) và focus05 (0.705).

## Nguyên nhân khả dĩ
- Step penalty -0.005 **phá được draw equilibrium**: policy chuyển từ “đứng nhìn” sang tấn công thật, kill tăng vọt.
- Tuy nhiên aggression tăng kéo theo death 80–89%; hard vẫn không đủ sức trước base.
- Đây là minh chứng rõ: vấn đề của self-play IPPO là **thiếu động lực kết thúc trận**, không phải thiếu kỹ năng.

## Đề xuất
- `mappo_ippo_selfplay_step01` (step -0.01) đã có trong pipeline — kiểm tra liệu phạt mạnh hơn có giảm draw thêm mà không tăng death quá mức.
- `mappo_selfplay_steppen` (MAPPO, step -0.005) cũng đang chạy — so sánh central vs local critic dưới cùng cơ chế.

### ippo_heur13 — IPPO vs team heuristic bot v13

family: policy-based · algorithm: IPPO  
protocol: valid (baseline-free training)  
opponent: heuristic13  
account: TrgDinKai · kernel: `trgdinkai/policy-ippo-heur13` · version: v1  
pulled: 09:08 07/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "local", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.5707 · S_B(easy→hard policy) = 0.3938

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 14.75 | 0.00 | 239.00 | 500 |
| easy_to_easy | base_policy | 20 | 25 | 45 | 30 | 3.15 | 3.89 | 0.81 | 500 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 15.01 | 0.00 | 608.00 | 500 |
| hard_to_hard | base_policy | 50 | 30 | 58 | 12 | 4.44 | 5.78 | 0.77 | 500 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 11.33 | 0.15 | 76.50 | 500 |
| easy_to_hard | base_policy | 50 | 10 | 54 | 36 | 1.11 | 3.31 | 0.34 | 500 |

*Chờ Claude phân tích (analysis queue).*

### mappo_heur13 — MAPPO vs team heuristic bot v13 (target distribution / focus fire)

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: heuristic13  
account: phongnguyen0301 · kernel: `phongnguyen0301/policy-mappo-heur13` · version: v1  
pulled: 09:06 07/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.2618 · S_B(easy→hard policy) = 0.5641

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 12.47 | 0.00 | 202.00 | 500 |
| easy_to_easy | base_policy | 20 | 30 | 50 | 20 | 2.16 | 1.54 | 1.40 | 500 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 8.12 | 0.10 | 82.25 | 500 |
| hard_to_hard | base_policy | 50 | 6 | 30 | 64 | 2.44 | 8.64 | 0.28 | 500 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 13.75 | 0.00 | 557.00 | 500 |
| easy_to_hard | base_policy | 50 | 40 | 34 | 26 | 12.35 | 4.22 | 2.92 | 500 |

*Chờ Claude phân tích (analysis queue).*

### vdn_nstep3 — CNN AgentQ + guidance with 3-step returns

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: Viettran12 · kernel: `viettran12/value-vdn-nstep3` · version: v1  
pulled: 06:27 09/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.0, "GEO_RANK_MIN": 0.0, "FEATURE_Q": false, "NSTEP": 3}`  
training: 55.1 min  
S_B(hard policy) = 0.5483 · S_B(easy→hard policy) = 0.1582

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 65.31 | 0.06 | 1058.00 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 6.91 | 69.26 | 0.10 | 500 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 8.49 | 0.00 | 344.00 | 500 |
| hard_to_hard | base_policy | 50 | 16 | 80 | 4 | 1.21 | 0.91 | 1.32 | 500 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 60.59 | 0.00 | 2454.00 | 500 |
| easy_to_hard | base_policy | 50 | 10 | 2 | 88 | 6.00 | 35.75 | 0.17 | 500 |

# vdn_nstep3 — CNN AgentQ + 3-step returns (valid)

Config: `VALUE_ALGO=vdn`, CNN AgentQ, imitation 0.2 + ranking 0.8, `NSTEP=3`, v13 curriculum. S_B = **0.548** (hard 0.548 / transfer 0.158).

## Kết quả
- Hard vs base: win 16%, **draw 80%**, kill 1.2%, death 0.9%, 500 bước → 0.548 (điểm từ hoà).
- Easy vs base: thua 100%, kill 6.9%, death 69.3% → 0.038.
- Transfer vs base: thua 88%, kill 6.0%, death 35.8% → 0.158.
- Vs random: 100% thắng nhưng hard chỉ kill 8.5% (500 bước).

## Đánh giá: n-step không giúp, mà còn làm policy thụ động
| VDN (CNN) | S_B hard | kill hard | ghi chú |
|---|---:|---:|---|
| vdn_geo (1-step) | **0.939** | 93.0% | thắng 100% |
| **vdn_nstep3** | 0.548 | 1.2% | hoà 80%, không giết ai |

## Nguyên nhân khả dĩ

1. **Số update giảm 3 lần**: mỗi 3 bước môi trường mới sinh 1 transition; `train_every=4` giữ nguyên → cùng 55 phút nhưng ít gradient step hơn nhiều, agent học không kịp.
2. **Reward thưa + n-step**: reward chủ yếu là approach shaping/team mean, không có tín hiệu dày để n-step "nhìn xa" có lợi; ngược lại n-step khuếch đại nhiễu.
3. Off-policy target với n-step cần hiệu chỉnh (importance ratio hoặc Retrace) — bản đơn giản dễ lệch.

## Kết luận

- n-step **không phải đòn bẩy** ở cấu hình hiện tại; có thể thử lại với `VDN_TRAIN_EVERY=1` để bù số update, nhưng kỳ vọng thấp.
- Hai đòn bẩy thật sự đã chứng minh: **sàn guidance** (transfer 0.353 → 0.748 với VDN, 0.673 → 0.934 với QTRAN) và **bỏ mix random** (transfer → 0.777). Batch 16 chỉ nên dùng khi ưu tiên transfer.
- Cấu hình value-based tốt nhất hiện tại: `vdn_qtran_geo_floor` (0.927/0.934) và `vdn_geo` (0.939/0.353).

### mappo_heur2 — MAPPO vs tactical heuristic bot v2

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: heuristic2  
account: phongnguyen0301 · kernel: `phongnguyen0301/policy-mappo-heur2` · version: v1  
pulled: 14:35 02/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic2", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.5481 · S_B(easy→hard policy) = 0.0932

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 19.26 | 0.00 | 312.00 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 35 | 65 | 3.95 | 42.16 | 0.09 | 460 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 19.11 | 0.00 | 774.00 | 500 |
| hard_to_hard | base_policy | 50 | 22 | 68 | 10 | 3.21 | 3.09 | 1.04 | 500 |
| easy_to_hard | random | 50 | 98 | 2 | 0 | 29.43 | 0.47 | 62.74 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 12 | 88 | 7.01 | 61.85 | 0.11 | 339 |

# mappo_heur2 — MAPPO, đối thủ tactical bot v2 (valid)

Config: MAPPO mặc định (không combat preset), `OPPONENT_MODE=heuristic2` (bot v2: focus fire, retreat khi thương, heal green zone, tiến về phía địch). S_B = **0.548** (hard 0.548 / easy 0.093).

## Kết quả
- Hard vs base: thắng 22%, **draw 68%**, thua 10%, kill 3.2%, death 3.1%, đủ 500 bước → 0.548.
- Easy (transfer) vs base: thua 88%, kill 7.0% → 0.093.
- Vs random: 100% win nhưng kill chỉ 19–29% và episode 500 bước (thắng nhờ sống sót nhiều hơn, không phải quét sạch).

## So với các đối thủ khác (MAPPO, không combat preset)
| đối thủ train | S_B hard | kill (base) | draw (base) |
|---|---|---|---|
| random | 0.472 | ~0% | – |
| heuristic v1 | 0.304 | 0% | 56% |
| **heuristic v2** | **0.548** | 3.2% | 68% |
| random + combat preset | **0.940** | 100% | 0% |

- Bot v2 (chủ động tấn công) **tốt hơn v1 rõ rệt**: hard 0.304 → 0.548, có 22% win trước base thay vì 0%.
- Nhưng vẫn là policy thận trọng: kill 3.2%, death 3.1%, 68% draw — chưa giao chiến quyết liệt.
- Transfer sụp (0.093): actor easy học né tránh.

## Kết luận
- Đối thủ mạnh hơn giúp **có thêm win** ngay cả khi không có combat preset, nhưng trần vẫn thấp (~0.55) so với 0.940 của combat preset.
- Ứng viên đáng chờ tiếp theo: `mappo_heur2_combat` (v2 + combat preset) — kỳ vọng vượt 0.940 hoặc ít nhất cải thiện transfer.

### mappo_heur2mix_combat — MAPPO combat preset vs tactical bot v2 mixed with 20% random

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: heuristic2_mix  
account: phongnguyen0301 · kernel: `phongnguyen0301/policy-mappo-heur2mix-combat` · version: v1  
pulled: 16:02 02/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.002, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -0.2, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": 0.0, "ACTION_MASK": true, "ATK_REWARD": 0.4, "APPROACH_COEF": 0.4, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic2_mix", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.1907 · S_B(easy→hard policy) = 0.5365

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 99.94 | 0.00 | 1619.00 | 116 |
| easy_to_easy | base_policy | 20 | 90 | 0 | 10 | 98.89 | 70.25 | 1.41 | 115 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 99.88 | 0.00 | 4045.00 | 127 |
| hard_to_hard | base_policy | 50 | 10 | 6 | 84 | 81.38 | 94.64 | 0.86 | 301 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 98.59 | 0.00 | 3993.00 | 327 |
| easy_to_hard | base_policy | 50 | 54 | 0 | 46 | 79.58 | 75.06 | 1.06 | 355 |

# mappo_heur2mix_combat — MAPPO combat preset, bot v2 trộn 20% random (valid)

Config: combat preset + `OPPONENT_MODE=heuristic2_mix`, `RANDOM_MIX=0.2`. S_B = **0.537** (hard 0.191 / easy 0.537).

## Kết quả
- Hard vs base: thắng 10%, **thua 84%**, kill 81.4%, **death 94.6%**, 301 bước → 0.191.
- Easy (transfer) vs base: thắng 54%, kill 79.6%, death 75.1% → 0.537.
- Vs random: 100% win, kill ~99%, 116–327 bước.

## Đánh giá: trộn 20% random phá chiến thuật giữ quân của v2
| đối thủ train | S_B hard | S_B transfer | win hard | kill | death |
|---|---|---|---|---|---|
| bot v2 (thuần) | **0.873** | 0.773 | 94% | 9.3% | **3.9%** |
| bot v2 + 20% random | 0.191 | 0.537 | 10% | 81.4% | 94.6% |
| random (thuần) | 0.940 | 0.658 | 100% | 100% | 60.2% |

- Chỉ 20% random đã kéo policy trở lại lối **đánh đổi quân** (kill 81%, death 95%) — mất hoàn toàn chiến thuật "giữ vị trí, thắng trên điểm" của bản thuần v2.
- Hard thua 84% trước base; transfer cũng thấp hơn bản v2 thuần (0.537 vs 0.773).

## Kết luận
- **Không trộn random** khi train với bot v2; phong cách học rất nhạy với đối thủ.
- Hai ứng viên cuối cho policy-based vẫn là `mappo_rand_combat` (0.940 — quét sạch) và `mappo_heur2_combat` (0.873 — giữ quân), tuỳ ưu tiên rủi ro khi gặp baseline mới.

### qmix_geo — QMIX + geometry imitation/ranking only (minimal)

family: value-based · algorithm: QMIX  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: Viettran12 · kernel: `viettran12/value-qmix-geo` · version: v1  
pulled: 11:34 08/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qmix", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0}`  
training: 55.1 min  
S_B(hard policy) = 0.0531 · S_B(easy→hard policy) = 0.5167

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 56.60 | 0.06 | 917.00 | 500 |
| easy_to_easy | base_policy | 20 | 55 | 5 | 40 | 15.00 | 11.91 | 1.26 | 500 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 95.06 | 0.00 | 3850.00 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 53.09 | 100.00 | 0.53 | 47 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 40.69 | 0.02 | 1648.00 | 500 |
| easy_to_hard | base_policy | 50 | 36 | 32 | 32 | 9.85 | 9.16 | 1.08 | 500 |

# vdn_qmix_geo — QMIX + geometry imitation/ranking (minimal) (valid)

Config: `VALUE_ALGO=qmix`, v13 curriculum, `GEO_IMIT_WEIGHT=0.2`, `GEO_RANK_WEIGHT=0.8`, không replay/shaping. S_B = **0.517** (hard 0.053 / transfer 0.517).

## Kết quả
- Hard vs base: **thua 100%**, kill 53.1%, **death 100%**, chỉ **47 bước** → 0.053.
- Easy vs base: win 55%, draw 5%, kill 15.0%, death 11.9% → 0.563.
- Transfer vs base: win 36%, draw 32%, kill 9.9%, death 9.2% → **0.517**.
- Vs random: 100% thắng, kill 41–95%.

## Đánh giá
| QMIX | S_B hard | ghi chú |
|---|---:|---|
| heuristic v13 thuần | 0.036 | thua base |
| geo_full (replay + shaping) | 0.036 | chết sạch |
| **geo minimal** | **0.053** | vẫn thua 100% ở hard |
| qmix_rand_nopen (trần cũ) | 0.439 | draw 46% |

- QMIX **vẫn sụp ở hard** ngay cả với bản tối giản: kill 53% nhưng chết sạch trong 47 bước — policy lao vào giao tranh không giữ đội hình.
- Điểm 0.517 chủ yếu đến từ **transfer** (draw 32%, death thấp), không phải hard.
- So với VDN 0.939 và QTRAN 0.930 cùng teacher: QMIX kém xa — mixer + ranking loss có thể xung đột mạnh hơn.

## Kết luận
- Value-based với teacher tối giản: **VDN 0.939 > QTRAN 0.930 ≫ QMIX 0.517** (QPLEX/MADDPG đang chờ).
- QMIX là mixer duy nhất không hưởng lợi từ teacher — nên loại khỏi danh sách ứng viên nộp.

### mappo_selfplay_default — MAPPO vs newest self-play snapshot

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: selfplay  
account: Viettran12 · kernel: `viettran12/policy-mappo-selfplay-default` · version: v1  
pulled: 12:32 30/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "selfplay", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.0877 · S_B(easy→hard policy) = 0.4901

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 9.51 | 0.00 | 154.00 | 500 |
| easy_to_easy | base_policy | 20 | 40 | 60 | 0 | 0.80 | 0.06 | 13.00 | 500 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 77.70 | 0.02 | 3147.00 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 36.72 | 48.99 | 0.75 | 500 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 8.37 | 0.00 | 339.00 | 500 |
| easy_to_hard | base_policy | 50 | 14 | 70 | 16 | 1.43 | 3.28 | 0.44 | 496 |

# mappo_selfplay_default — MAPPO vs self-play snapshot (valid)

Config: `OPPONENT_MODE=selfplay`, `BASE_MIX_PROB=0`. S_B = **0.490** (hard 0.088 / easy 0.490).

## Tốt ở đâu
- Easy vs base: **draw 70%, thắng 14%, thua 16%**, death 3.3% — gần như không chết.
- Easy→hard vs base: draw 70%, thắng 14%, death 3.3% → S_B 0.490.
- Hard/easy vs random: thắng 100% (kill 8–78%).

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 36.7%, death 49.0%, 500 bước.
- Kill rất thấp: easy vs base 0.8%, transfer base 1.4%, transfer random 8.4%.
- Hard vs random kill 77.7% nhưng 500 bước — dứt điểm chậm.
- S_B 0.490 chủ yếu nhờ **draw** ở easy, không phải thắng.

## Nguyên nhân khả dĩ
- Self-play MAPPO cũng rơi vào **draw equilibrium**, nhưng khác IPPO: hard vẫn thua 100% thay vì draw.
- Policy học cách sống sót/ né tránh ở easy (death 3%), trong khi hard không đủ lực để chống base.
- Không có tín hiệu phạt kéo dài trận; `step_reward=0` và kill reward thưa.

## Đề xuất
- Đã có `mappo_selfplay_steppen` (step -0.005) trong pending — đúng hướng để phá draw equilibrium.
- Không queue thêm biến thể self-play thuần.

### qtran_geo_full — QTRAN + geometry guidance + engagement replay + survivor/outcome rewards

family: value-based · algorithm: QTRAN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: phongnguyen0301 · kernel: `phongnguyen0301/value-qtran-geo-full` · version: v1  
pulled: 09:13 08/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qtran", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": true, "SURVIVOR_TRADE_WEIGHT": 2.0, "OUTCOME_BONUS": 0.6}`  
training: 55.1 min  
S_B(hard policy) = 0.4841 · S_B(easy→hard policy) = 0.1388

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 99.44 | 0.00 | 1611.00 | 322 |
| easy_to_easy | base_policy | 20 | 35 | 5 | 60 | 86.73 | 91.98 | 0.94 | 406 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 94.74 | 0.00 | 3837.00 | 492 |
| hard_to_hard | base_policy | 50 | 46 | 4 | 50 | 73.16 | 73.01 | 1.00 | 489 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 98.96 | 0.02 | 4008.00 | 404 |
| easy_to_hard | base_policy | 50 | 8 | 2 | 90 | 63.01 | 96.17 | 0.66 | 248 |

# vdn_qtran_geo_full — QTRAN + guidance + replay + shaping (valid)

Config: `VALUE_ALGO=qtran`, v13 curriculum, imitation 0.2 + ranking 0.8 + engagement replay + survivor 2.0 / outcome 0.6. S_B = **0.484** (hard 0.484 / transfer 0.189).

## Kết quả
- Hard vs base: **win 46%**, draw 4%, thua 50%, kill 73.2%, death 73.0%, 489 bước → 0.484.
- Easy vs base: win 35%, kill 86.7%, death 92.0% → 0.440.
- Transfer vs base: win 8%, kill 63.0%, death 96.2% → 0.189.
- Vs random: 100% thắng, kill 95–99%.

## Đánh giá
| Run | S_B hard | W/D/L | kill | death |
|---|---:|---|---:|---:|
| **vdn_geo** (VDN, imitation+ranking) | **0.939** | 100/0/0 | 93.0% | 54.1% |
| **vdn_qtran_geo_full** | **0.484** | 46/4/50 | 73.2% | 73.0% |
| vdn_qmix_geo_full | 0.036 | 0/0/100 | 36.1% | 100% |
| vdn_qplex_geo_full | 0.265 | 0/42/58 | 0.0% | 3.0% |
| qmix_scale81 (trần cũ) | 0.433 | 8/68/24 | 1.7% | 4.8% |

- QTRAN là bản "full" tốt nhất nhưng vẫn chỉ **ngang trần cũ** (0.484 vs 0.459–0.484), vì lối chơi đánh đổi quân: kill 73% nhưng death 73%.
- Transfer yếu (0.189) — chết 96% khi chuyển setting.

## Kết luận
- Thứ tự value-based: **VDN + imitation/ranking (0.939)** ≫ QTRAN full (0.484) > QPLEX full (0.265) > QMIX full (0.036).
- Kết luận chung của vòng `geo_full`: chỉ **bản tối giản** mới hiệu quả; bật replay + shaping làm mất cân bằng TD/imitation. Nếu muốn cứu QTRAN/QMIX/QPLEX, nên chạy lại chúng với đúng cấu hình của `vdn_geo` (chỉ imitation + ranking).

### ippo_selfplay_default — IPPO vs newest self-play snapshot

family: policy-based · algorithm: IPPO  
protocol: valid (baseline-free training)  
opponent: selfplay  
account: truongdinhduc06 · kernel: `truongdinhduc06/policy-ippo-selfplay-default` · version: v1  
pulled: 02:40 30/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "selfplay", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "local", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.4839 · S_B(easy→hard policy) = 0.4661

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 17.16 | 0.00 | 278.00 | 500 |
| easy_to_easy | base_policy | 20 | 60 | 35 | 5 | 3.21 | 1.17 | 2.74 | 500 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 10.59 | 0.00 | 429.00 | 500 |
| hard_to_hard | base_policy | 50 | 4 | 88 | 8 | 0.10 | 0.20 | 0.50 | 500 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 16.84 | 0.02 | 682.00 | 500 |
| easy_to_hard | base_policy | 50 | 28 | 36 | 36 | 7.19 | 9.11 | 0.79 | 495 |

# mappo_ippo_selfplay_default — IPPO vs self-play snapshot (valid)

Config: `CRITIC_MODE=local`, `OPPONENT_MODE=selfplay`, `BASE_MIX_PROB=0`. S_B = **0.484** (hard 0.484 / easy 0.466).

## Tốt ở đâu
- Hard vs base: **draw 88%**, chỉ thua 8%, death 0.2% — gần như không bị tiêu diệt.
- Easy vs base: thắng 60%, draw 35%, death 1.2%.
- Random rows: thắng 100%.

## Chưa tốt ở đâu
- Hard vs base kill chỉ **0.1%**, 500 bước — hai bên đứng nhìn nhau.
- Easy vs base kill 3.2%; random kills chỉ 10–17%, episode 500 bước.
- S_B 0.484 chủ yếu nhờ **draw** (công thức cho draw 0.5 ≈ 0.4 điểm) và death thấp, không phải nhờ thắng.

## Nguyên nhân khả dĩ
- Self-play với local critic tạo **cân bằng né tránh**: cả hai bên học cách không giao chiến để không chết → draw hàng loạt.
- Không có tín hiệu nào phạt việc kéo dài trận; `step_reward=0`, kill reward thưa.
- Đây là hiện tượng reward/metric gaming: S_B cao giả tạo, kill gần 0.

## Đề xuất
1. `mappo_ippo_selfplay_step005` — thêm `STEP_REWARD=-0.005` để phạt kéo dài trận.
2. `mappo_ippo_selfplay_step01` — `STEP_REWARD=-0.01`, kiểm tra liệu phạt mạnh hơn có buộc phải dứt điểm.
3. `mappo_selfplay_steppen` — cùng phạt step cho MAPPO self-play (đề phòng MAPPO cũng rơi vào draw equilibrium).

### mappo_rand — Random opponent (valid protocol), default shaping

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: random  
account: TrgDinKai · kernel: `trgdinkai/policy-mappo-rand` · version: v1  
pulled: 16:35 29/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.3532 · S_B(easy→hard policy) = 0.4722

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.12 | 810.00 | 38 |
| easy_to_easy | base_policy | 20 | 75 | 10 | 15 | 96.91 | 84.14 | 1.15 | 266 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.27 | 368.18 | 38 |
| hard_to_hard | base_policy | 50 | 32 | 2 | 66 | 82.25 | 93.06 | 0.88 | 289 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.10 | 1012.50 | 41 |
| easy_to_hard | base_policy | 50 | 46 | 2 | 52 | 86.00 | 89.83 | 0.96 | 283 |

# mappo_rand — random opponent, default shaping (valid protocol)

Config: `BASE_MIX_PROB=0`, shaping mặc định. S_B = **0.472** (hard 0.353 / easy 0.472).

## Tốt ở đâu
- Hard/easy vs random: thắng **100%**, kill 100%, gần như không chết; episode 38–41 bước.
- Transfer random: 100% thắng, kill 100%.
- Easy vs base trên easy: thắng 75% — policy vẫn có kỹ năng cơ bản.

## Chưa tốt ở đâu
- Hard vs base: chỉ thắng 32%, **death 93.1%**, kill 82.2%, 289 bước.
- Easy→hard vs base: thắng 46%, death 89.8% → S_B easy 0.472.
- S_B 0.472 — thấp hơn rất nhiều so với các run cũ dùng baseline làm đối thủ (0.99), nhưng đây là baseline hợp lệ đầu tiên.

## Nguyên nhân khả dĩ
- Training chỉ với random → policy học cách áp đảo đối thủ yếu, không học được chiến thuật trước đối thủ mạnh như base.
- Death 93% trước base cho thấy policy lao vào giao chiến mà không giữ quân.
- Đây là giới hạn cố hữu của random-only; cần cơ chế tạo đối thủ mạnh hơn **mà không dùng baseline** (self-play/league) hoặc shaping dạy combat.

## Đề xuất
- Chưa queue thêm cho config gốc; `mappo_rand_nopen` (đã xong) cho thấy bỏ attack penalty cải thiện mạnh. Hướng tiếp theo nên là **self-play** (dùng checkpoint của chính mình làm đối thủ) — cần code, sẽ đề xuất riêng.

### maddpg_heur — MADDPG (discrete) vs scripted heuristic bot

family: policy-based · algorithm: MADDPG  
protocol: valid (baseline-free training)  
opponent: heuristic  
account: phongnguyen0301 · kernel: `phongnguyen0301/policy-maddpg-heur` · version: v1  
pulled: 01:22 05/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "maddpg", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.4588 · S_B(easy→hard policy) = 0.4211

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 0 | 70 | 30 | 0.00 | 0.43 | 0.00 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 70 | 30 | 0.00 | 6.42 | 0.00 | 484 |
| hard_to_hard | random | 50 | 0 | 48 | 52 | 0.00 | 2.00 | 0.00 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 90 | 10 | 0.00 | 1.19 | 0.00 | 500 |
| easy_to_hard | random | 50 | 0 | 76 | 24 | 0.00 | 0.47 | 0.00 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 82 | 18 | 0.00 | 6.94 | 0.00 | 485 |

# vdn_maddpg_heur — discrete MADDPG vs heuristic bot v1 (valid)

Config: `VALUE_ALGO=maddpg` (discrete actor + joint-action critic), `OPPONENT_MODE=heuristic`, shaping mặc định. S_B = **0.459** (hard 0.459 / easy 0.421) — cao nhất nhánh value-based, nhưng **0 kill**.

## Kết quả
- Hard vs base: win 0%, **draw 90%**, thua 10%, **kill 0.0%**, death 1.2%, 500 bước → 0.459.
- Easy (transfer) vs base: draw 82%, thua 18%, kill 0%, death 6.9% → 0.421.
- Easy_to_easy vs base: draw 70%, thua 30%, kill 0%, death 6.4% → 0.380.
- Vs random: hard draw 48% / thua 52%, kill 0%, death 2.0%; easy_to_hard draw 76%.

## Đánh giá: S_B cao nhờ hoà, không phải nhờ đánh
| run | S_B | W/D/L vs base | kill | death |
|---|---|---|---|---|
| **vdn_maddpg_heur** | **0.459** | 0/90/10 | **0.0%** | 1.2% |
| qmix_scale81 (trần cũ) | 0.433 | — | — | — |
| vdn_combat | 0.434 | 0/≈100/0 | 0% | ~0% |
| vdn_qplex_heur | 0.290 | 4/44/52 | 1.1% | 18.6% |

- Policy học được chiến thuật **"không giao chiến"**: 500 bước, gần như không mất quân (death 1.2%) nhưng cũng **không hạ được lính nào** (kill 0.0% trên cả 6 row).
- Công thức S_B thưởng mạnh cho hoà (0.8·0.5·D) và phạt nhẹ K/D trong ±100 → draw 90% + death thấp cho 0.459 dù không có bất kỳ trận thắng nào.
- Chỉ cần 10% trận thua là đủ kéo xuống; nếu baseline mới chủ động truy quét, policy này sẽ vỡ (như maddpg bản random từng thua).

## Kết luận
- Về **con số S_B**, đây là ứng viên value-based tốt nhất (0.459 > 0.433).
- Về **chất lượng chiến đấu**, vẫn kém xa MAPPO: `mappo_rand_combat` 0.940 (100% win, kill 100%) và `mappo_heur2_combat` 0.873 (94% win).
- Nếu báo cáo cần "policy biết thắng", dùng MAPPO; nếu chỉ tối ưu S_B kỳ vọng trước baseline hiện tại, maddpg_heur là phương án rủi ro cao (phụ thuộc baseline không chủ động).

### qplex_combat — QPLEX + full combat preset (no reward scale)

family: value-based · algorithm: QPLEX  
protocol: valid (baseline-free training)  
opponent: random  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-qplex-combat` · version: v1  
pulled: 09:09 07/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.002, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -0.2, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": 0.0, "ACTION_MASK": true, "ATK_REWARD": 0.4, "APPROACH_COEF": 0.4, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "random", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qplex", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.2449 · S_B(easy→hard policy) = 0.4429

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 0 | 70 | 30 | 0.00 | 0.62 | 0.00 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 80 | 20 | 0.00 | 2.16 | 0.00 | 500 |
| hard_to_hard | random | 50 | 0 | 30 | 70 | 0.00 | 2.99 | 0.00 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 40 | 60 | 0.00 | 15.09 | 0.00 | 467 |
| easy_to_hard | random | 50 | 0 | 50 | 50 | 0.00 | 1.11 | 0.00 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 86 | 14 | 0.00 | 1.09 | 0.00 | 500 |

*Chờ Claude phân tích (analysis queue).*

### qmix_rand_nopen — QMIX, random opponent + no attack penalty

family: value-based · algorithm: QMIX  
protocol: valid (baseline-free training)  
opponent: random  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-qmix-rand-nopen` · version: v1  
pulled: 07:15 01/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": 0.0, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qmix", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.4386 · S_B(easy→hard policy) = 0.0118

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 71.36 | 4.32 | 16.51 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 11.05 | 100.00 | 0.11 | 61 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 26.12 | 0.20 | 132.25 | 500 |
| hard_to_hard | base_policy | 50 | 20 | 46 | 34 | 3.68 | 9.06 | 0.41 | 498 |
| easy_to_hard | random | 50 | 98 | 0 | 2 | 58.84 | 7.04 | 8.36 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 11.78 | 100.00 | 0.12 | 74 |

# vdn_rand_qmix_nopen — QMIX + no attack penalty (valid)

Config: `VALUE_ALGO=qmix`, `ATTACK_PENALTY=0`, `BASE_MIX_PROB=0`. S_B = **0.439** (hard 0.439 / easy 0.012).

## Tốt ở đâu
- Hard vs base: **thắng 20%, draw 46%, death chỉ 9.1%** — có tiến bộ rõ so với QMIX random (0.252; thắng 0%).
- Hard vs random: thắng 100%, kill 26.1%.
- Transfer random: thắng 98%, kill 58.8%.

## Chưa tốt ở đâu
- Hard vs base kill chỉ **3.7%**, 498 bước — thắng nhờ draw/điểm, không dứt điểm.
- Easy policy sụp: easy vs base thua 100%, death 100%, kill 11.1%; easy S_B 0.012.
- Easy→hard vs base thua 100%, death 100%.
- S_B 0.439 chủ yếu nhờ draw + death thấp; combat thực chất còn yếu.

## Nguyên nhân khả dĩ
- Bỏ attack penalty giúp QMIX aggressive hơn (có 20% thắng base, death giảm mạnh), nhưng policy vẫn chưa học dứt điểm (kill 3.7%) và dễ sụp ở easy.
- Value-based thiếu base-init; QMIX mixer vẫn dao động.

## Đề xuất
1. `vdn_rand_qmix_nopen_step01` — QMIX + no attack penalty + `STEP_REWARD=-0.01`: phạt kéo dài trận để tăng kill/win (draw 46% hiện tại), tương tự cơ chế đã giúp IPPO self-play.

### vdn_combat — VDN + full combat preset (mask, atk 0.4, dead -0.2, step -0.002, approach 0.4)

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: random  
account: phongnguyen0301 · kernel: `phongnguyen0301/value-vdn-combat` · version: v1  
pulled: 10:41 02/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.002, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -0.2, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": 0.0, "ACTION_MASK": true, "ATK_REWARD": 0.4, "APPROACH_COEF": 0.4, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "random", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0000 · S_B(easy→hard policy) = 0.4344

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 0 | 70 | 30 | 0.00 | 0.62 | 0.00 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 80 | 20 | 0.00 | 2.16 | 0.00 | 500 |
| hard_to_hard | random | 50 | 0 | 24 | 76 | 0.00 | 5.33 | 0.00 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 0.00 | 100.00 | 0.00 | 63 |
| easy_to_hard | random | 50 | 0 | 50 | 50 | 0.00 | 1.11 | 0.00 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 84 | 16 | 0.00 | 1.58 | 0.00 | 500 |

# vdn_combat — VDN + combat preset (mask, atk 0.4, dead −0.2, step −0.002, approach 0.4) (valid)

Config: `VALUE_ALGO=vdn`, đầy đủ combat preset như MAPPO `rand_combat`, đối thủ random, budget 25/30. S_B = **0.434** (hard 0.000 / easy 0.434).

## Kết quả
- Hard vs base: **thua 100%**, kill 0%, death 100%, chỉ 63 bước.
- Easy (transfer) vs base: **draw 84%**, kill 0%, death 1.6% → 0.434 — toàn bộ điểm đến từ draw.
- **Hard vs random: thua 76%**, draw 24%, kill 0; easy vs random thua 30%, draw 70%; transfer vs random draw 50%.

## Đánh giá: thất bại thật, không phải "gần đạt"
- Kill 0% ở **cả 6 dòng** nghĩa là policy **chưa từng học tấn công**; thua cả random (dù random không phối hợp).
- S_B 0.434 chỉ là hiệu ứng draw (0.8×0.5×0.84 ≈ 0.34) cộng chênh lệch chết nhỏ — **không phản ánh năng lực**.
- Cùng preset MAPPO đạt 0.940 với kill 100% trong 40 bước → khác biệt nằm ở **thuật toán**, không phải reward.

## Nguyên nhân khả dĩ
- Q-learning + action mask: Q của 8 action đánh bị đặt −1e9 khi không có địch kề; với ε-greedy 5% và replay 512, tín hiệu học tấn công quá thưa → Q không bao giờ vượt "stay".
- VDN cộng tuyến tính Q_i, không có mixer để lan truyền tín hiệu kill toàn đội; combo shift-step nhỏ (−0.002) không đủ thúc kết thúc trận.
- Chưa thấy khác biệt với `qmix_scale81_combat` (0.00007): preset combat hiện **không dùng được cho value-based** ở budget 55 phút.

## Đề xuất
- Chờ `qmix_combat` và `qplex_combat` (đang chạy/chờ) để xác nhận mixer không cứu được.
- Nếu cả hai đều kill ~0: kết luận chắc chắn value-based dừng ở `qmix_scale81` 0.433; mọi cải thiện phải đến từ actor-critic.

### qmix_scale81 — QMIX with team reward x81

family: value-based · algorithm: QMIX  
protocol: valid (baseline-free training)  
opponent: random  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-qmix-scale81` · version: v1  
pulled: 10:46 01/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 81.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "random", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qmix", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.4329 · S_B(easy→hard policy) = 0.3187

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 16.30 | 0.12 | 132.00 | 500 |
| easy_to_easy | base_policy | 20 | 5 | 20 | 75 | 0.19 | 27.35 | 0.01 | 451 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 8.20 | 0.17 | 47.43 | 500 |
| hard_to_hard | base_policy | 50 | 8 | 68 | 24 | 1.70 | 4.81 | 0.35 | 492 |
| easy_to_hard | random | 50 | 98 | 0 | 2 | 14.99 | 1.06 | 14.12 | 500 |
| easy_to_hard | base_policy | 50 | 8 | 42 | 50 | 0.27 | 13.53 | 0.02 | 480 |

# vdn_qmix_scale81 — QMIX reward ×81 (valid, random opponent)

Config: `VALUE_ALGO=qmix`, `REWARD_SCALE=81`, `BASE_MIX_PROB=0`, còn lại mặc định. S_B = **0.433** (hard 0.433 / easy 0.319).

## Tốt ở đâu
- **Cao nhất trong các value-based hợp lệ**, ngang `qmix_rand_nopen` 0.439; hơn hẳn VDN scale81 0.210 và `vdn_rand_qmix` 0.252.
- **Easy policy không còn sụp:** S_B easy 0.319 (win 8%, draw 42%, death 13.5%) — khác hẳn VDN scale81 (0.003).
- Rất khó bị giết: death hard 4.8%, easy 13.5%; hard vs random death 0.17%.
- Random rows gần tuyệt đối: hard random 100% win, easy random 100%, transfer random 98%.

## Chưa tốt ở đâu
- Hard vs base: **draw 68%**, thắng 8%, thua 24%, kill 1.7%, episode 492 bước (sát timeout 500) → S_B 0.433.
- Easy vs base: draw 42%, thua 50%, kill 0.27%.
- Kill rate cực thấp ở mọi dòng vs base → không thể vượt 0.5 dù sống tốt.

## Nguyên nhân khả dĩ
- Reward scale ×81 giúp QMIX học nhanh và ổn định hơn hẳn (mixer hội tụ), nhưng policy vẫn hội tụ về **cân bằng kéo dài trận**: `ATTACK_PENALTY=-0.02` phạt mỗi đòn đánh, không có thưởng giết → đứng ngoài giao chiến tới timeout là tối ưu cục bộ.
- QMIX monotonic + 81 agent: mixer khó biểu diễn “focus fire” nên kill tập thể gần như không hình thành.
- Draw 68% nghĩa là 2/3 trận kết thúc hòa sau 492 bước — chi phí cơ hội rất lớn so với win (0.8 điểm mỗi trận).

## Đề xuất (đã queue)
- `qmix_scale81_nopen` (đang chạy) — bỏ attack penalty để phá chế độ không đánh.
- `qmix_scale81_step005` — step −0.005 để phạt kéo dài trận, trực tiếp nhắm 68% draw.

### mappo_rand_b2035 — Default shaping + easy 20 / hard 35 min

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: random  
account: phongnguyen0301 · kernel: `phongnguyen0301/policy-mappo-rand-b2035` · version: v1  
pulled: 07:37 02/12/26  
config: `{"EASY_MINUTES": 20.0, "HARD_MINUTES": 35.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "random", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.4322 · S_B(easy→hard policy) = 0.3331

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.06 | 1620.00 | 39 |
| easy_to_easy | base_policy | 20 | 70 | 0 | 30 | 95.19 | 83.95 | 1.13 | 171 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.15 | 675.00 | 36 |
| hard_to_hard | base_policy | 50 | 42 | 0 | 58 | 88.54 | 92.37 | 0.96 | 140 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.07 | 1350.00 | 51 |
| easy_to_hard | base_policy | 50 | 30 | 2 | 68 | 78.69 | 93.63 | 0.84 | 285 |

# mappo_rand_b2035 — MAPPO random, easy 20 / hard 35 (valid)

Config: MAPPO mặc định (không combat preset), đối thủ random, `EASY_MINUTES=20`, `HARD_MINUTES=35`. S_B = **0.432** (hard 0.432 / easy 0.333).

## Kết quả
- Hard vs base: thắng 42%, thua 58%, kill 88.5%, death 92.4%, 140 bước → 0.432.
- Easy (transfer) vs base: thắng 30%, thua 68%, kill 78.7%, death 93.6% → 0.333.
- Vs random: 100% win, kill 100%, episode 36–51 bước.

## So sánh với budget mặc định (`mappo_rand` 25/30 = 0.472)
- Dồn thêm 5 phút cho hard (35) và cắt easy xuống 20 **không cải thiện hard** (0.432 < 0.472) và **làm transfer xấu đi** (0.333).
- Cùng kết luận với `rand_combat_b3025`: với MAPPO, 30 phút hard là đủ; cắt easy chỉ làm hại dòng transfer.
- Death vs base rất cao (92–94%) — policy mặc định đánh đổi quân mạnh, thiếu cơ chế giữ quân mà combat preset cung cấp.

## Kết luận
- Không thêm biến thể budget cho MAPPO.
- Chốt: MAPPO tốt nhất là `mappo_rand_combat` (0.940); MAPPO mặc định tốt nhất là `mappo_rand` 0.472 (25/30).

### coma_heur — COMA vs scripted heuristic bot

family: policy-based · algorithm: COMA  
protocol: valid (baseline-free training)  
opponent: heuristic  
account: phongnguyen0301 · kernel: `phongnguyen0301/policy-coma-heur` · version: v1  
pulled: 13:27 02/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "coma", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.4317 · S_B(easy→hard policy) = 0.4263

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 0 | 70 | 30 | 0.00 | 0.62 | 0.00 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 70 | 30 | 0.00 | 2.96 | 0.00 | 500 |
| hard_to_hard | random | 50 | 0 | 76 | 24 | 0.00 | 0.47 | 0.00 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 84 | 16 | 0.00 | 4.32 | 0.00 | 494 |
| easy_to_hard | random | 50 | 0 | 50 | 50 | 0.00 | 1.11 | 0.00 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 82 | 18 | 0.00 | 1.73 | 0.00 | 500 |

# mappo_coma_heur — COMA, đối thủ heuristic bot v1 (valid)

Config: `CRITIC_MODE=coma`, `OPPONENT_MODE=heuristic`, shaping mặc định. S_B = **0.432** (hard 0.432 / easy 0.409).

## Kết quả
- Hard vs base: 0% win, **draw 84%**, loss 16%, kill 0%, death 4.3%, 494 bước.
- Easy/transfer vs base: draw 82% / 50%, kill 0%.
- **Vs random: draw 76%** (hard), kill 0%.

## Đánh giá: cùng một kiểu "đứng yên", S_B bị thổi bởi draw
- Kill 0% ở cả 6 dòng → policy không giao chiến.
- S_B 0.432 gồm ~0.336 từ draw (0.8 × 0.5 × 0.84) + chênh lệch death thấp; **không phản ánh năng lực**.
- Ba thuật toán policy-based với cùng đối thủ heuristic v1: MAPPO 0.304, IPPO 0.059, COMA 0.432 — tất cả kill 0, xác nhận **đối thủ mạnh không kèm thưởng công kích = policy né tránh**.

## Kết luận
- Không dùng S_B để so sánh các run này; phải đọc kill%/win% (đều ~0).
- Chờ 4 run `heuristic2` (bot v2 chủ động) và các run còn lại của v1 (`vdn/qmix/qplex/qtran/maddpg_heur`) để hoàn thiện bảng.

### mappo_selfplay_step01 — MAPPO self-play + step reward -0.01

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: selfplay  
account: linhkhanhtruong · kernel: `linhkhanhtruong/policy-mappo-selfplay-step01` · version: v1  
pulled: 08:41 01/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.01, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "selfplay", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.0288 · S_B(easy→hard policy) = 0.4264

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 98.15 | 0.06 | 1590.00 | 448 |
| easy_to_easy | base_policy | 20 | 95 | 5 | 0 | 80.37 | 59.57 | 1.35 | 500 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 97.51 | 0.57 | 171.70 | 456 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 28.40 | 99.56 | 0.29 | 95 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 94.57 | 0.07 | 1276.67 | 493 |
| easy_to_hard | base_policy | 50 | 40 | 2 | 58 | 73.70 | 75.26 | 0.98 | 497 |

# mappo_selfplay_step01 — MAPPO self-play + step reward -0.01 (valid)

Config: `OPPONENT_MODE=selfplay`, `STEP_REWARD=-0.01`, `BASE_MIX_PROB=0`. S_B = **0.426** (hard 0.029 / easy 0.426).

## Tốt ở đâu
- Easy vs base trên easy: **thắng 95%**, kill 80.4%, death 59.6%.
- Easy→hard vs base: thắng 40%, kill 73.7%.
- Random rows: 100% thắng, kill 94–98%.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 28.4%, death 99.6%, chỉ 95 bước.
- S_B 0.426 — kém hơn hẳn MAPPO step -0.005 (0.783) và IPPO step -0.01 (0.909).
- Episode 450–500 bước ở hầu hết cặp.

## Nguyên nhân khả dĩ
- Step penalty -0.01 quá mạnh với MAPPO central critic: hard policy lao vào chết (death 99.6%), easy policy vẫn tốt nhưng transfer chỉ 40%.
- So sánh: IPPO step -0.01 = 0.909; MAPPO step -0.005 = 0.783; MAPPO step -0.01 = 0.426.
- **Tương tác thuật toán × step penalty rất rõ**: cùng -0.01 tốt cho IPPO nhưng hại MAPPO.

## Đề xuất
- Không queue thêm MAPPO step -0.01. Giữ `mappo_selfplay_steppen` (-0.005, 0.783) và `mappo_ippo_selfplay_step01` (-0.01, 0.909) làm best.

### vdn_geo_replay — VDN + geometry imitation/ranking + engagement replay only

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: Viettran12 · kernel: `viettran12/value-vdn-geo-replay` · version: v1  
pulled: 11:39 08/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": true, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0}`  
training: 55.1 min  
S_B(hard policy) = 0.3999 · S_B(easy→hard policy) = 0.4186

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 7.78 | 0.00 | 126.00 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 80 | 20 | 0.12 | 1.11 | 0.11 | 500 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 81.95 | 0.00 | 3319.00 | 498 |
| hard_to_hard | base_policy | 50 | 36 | 4 | 60 | 56.17 | 60.25 | 0.93 | 479 |
| easy_to_hard | random | 50 | 98 | 2 | 0 | 7.73 | 0.00 | 313.00 | 500 |
| easy_to_hard | base_policy | 50 | 4 | 72 | 24 | 0.57 | 1.93 | 0.29 | 500 |

# vdn_geo_replay — VDN + guidance + engagement replay only (valid)

Config: `VALUE_ALGO=vdn`, v13 curriculum, imitation 0.2 + ranking 0.8 + **chỉ engagement replay** (không shaping). S_B = **0.419** (hard 0.400 / transfer 0.419).

## Kết quả
- Hard vs base: win 36%, draw 4%, thua 60%, kill 56.2%, death 60.2%, 479 bước → 0.400.
- Easy vs base: draw 80%, thua 20%, kill 0.1%, death 1.1% → 0.099.
- Transfer vs base: draw 72%, thua 24%, kill 0.6%, death 1.9% → 0.419.
- Vs random: 98–100% thắng, kill 8–82%.

## Đánh giá: replay là thủ phạm
| VDN | S_B hard | kill | death |
|---|---:|---:|---:|
| **vdn_geo** (imitation + ranking) | **0.939** | 93.0% | 54.1% |
| **vdn_geo_replay** (+ engagement replay) | **0.400** | 56.2% | 60.2% |
| vdn_geo_full (+ replay + shaping) | 0.262 | 3.7% | 9.8% |

- Chỉ thêm engagement replay đã kéo 0.939 → 0.400. Đây là yếu tố phá chính.
- Kill vẫn còn (56% ở hard) nhưng easy/transfer sụp về lối hoà (kill <1%).
- Với batch 8, việc thay tới 2/8 mẫu bằng transition "quanh cửa sổ thương vong" làm lệch phân phối TD và phá cân bằng với imitation.

## Kết luận
- **Engagement replay là thành phần có hại** trong codebase của ta (khác notebook gốc của nhóm bạn — họ dùng replay 4096 + batch lớn hơn).
- Chờ `vdn_geo_shaping` để xác nhận shaping có hại hay không; nếu shaping trung tính thì công thức cuối chỉ nên là imitation + ranking.

### qplex_geo — QPLEX + geometry imitation/ranking only (minimal)

family: value-based · algorithm: QPLEX  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: TrgDinKai · kernel: `trgdinkai/value-qplex-geo` · version: v1  
pulled: 11:36 08/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qplex", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0}`  
training: 55.1 min  
S_B(hard policy) = 0.3156 · S_B(easy→hard policy) = 0.3984

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 7.28 | 0.00 | 118.00 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 25 | 75 | 0.25 | 2.41 | 0.10 | 500 |
| hard_to_hard | random | 50 | 88 | 12 | 0 | 2.77 | 0.00 | 112.00 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 58 | 42 | 0.00 | 16.44 | 0.00 | 490 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 6.99 | 0.05 | 141.50 | 500 |
| easy_to_hard | base_policy | 50 | 4 | 68 | 28 | 0.74 | 6.37 | 0.12 | 498 |

# vdn_qplex_geo — QPLEX + geometry imitation/ranking (minimal) (valid)

Config: `VALUE_ALGO=qplex`, v13 curriculum, `GEO_IMIT_WEIGHT=0.2`, `GEO_RANK_WEIGHT=0.8`, không replay/shaping. S_B = **0.398** (hard 0.316 / transfer 0.398).

## Kết quả
- Hard vs base: thua 42%, **draw 58%**, **kill 0.0%**, death 16.4%, 490 bước → 0.316.
- Easy vs base: thua 75%, draw 25%, kill 0.2% → 0.245.
- Transfer vs base: draw **68%**, thua 28%, kill 0.7%, death 6.4% → **0.398**.
- Vs random: thắng 88–100%, kill 3–7%.

## Đánh giá
| QPLEX | S_B | kiểu chơi |
|---|---:|---|
| heuristic v13 thuần | 0.144 | hoà, 0 kill |
| **geo minimal** | **0.398** | draw 58–68%, 0 kill |
| geo_full | 0.265 | hoà, 0 kill |
| qplex_combat (preset + random) | 0.443 | hoà, 0 kill |

- Minimal giúp QPLEX từ 0.144 → 0.398, nhưng vẫn **0 kill trước base** — policy chọn đứng yên/giữ quân thay vì dứt điểm.
- Thấp hơn cả bản combat preset (0.443), tức teacher không giúp QPLEX vượt trần cũ.
- Kém xa VDN (0.939) và QTRAN (0.930) cùng teacher.

## Kết luận
- Xếp hạng value-based với teacher tối giản: **VDN 0.939 > QTRAN 0.930 ≫ QMIX 0.517 (transfer) > QPLEX 0.398**.
- Chỉ VDN và QTRAN là ứng viên value-based thực sự; QPLEX/QMIX nên loại.

### qmix_scale81_step005 — QMIX reward x81 + step reward -0.005

family: value-based · algorithm: QMIX  
protocol: valid (baseline-free training)  
opponent: random  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-qmix-scale81-step005` · version: v1  
pulled: 11:54 01/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.005, "REWARD_SCALE": 81.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "random", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qmix", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.3952 · S_B(easy→hard policy) = 0.2777

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 0 | 40 | 60 | 0.00 | 1.36 | 0.00 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 30 | 70 | 0.00 | 26.98 | 0.00 | 428 |
| hard_to_hard | random | 50 | 0 | 96 | 4 | 0.00 | 0.05 | 0.00 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 76 | 24 | 0.00 | 8.77 | 0.00 | 483 |
| easy_to_hard | random | 50 | 0 | 30 | 70 | 0.00 | 2.99 | 0.00 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 48 | 52 | 0.00 | 14.30 | 0.00 | 476 |

# vdn_qmix_scale81_step005 — QMIX ×81 + step −0.005 (valid)

Config: `VALUE_ALGO=qmix`, `REWARD_SCALE=81`, `STEP_REWARD=-0.005`, `BASE_MIX_PROB=0`. S_B = **0.395** (hard 0.395 / easy 0.278).

## Tốt ở đâu
- Ít chết nhất trong toàn bộ nhóm value-based: death hard vs base 8.8%, vs random 0.05%; không thua nặng trận nào vs random (draw 96%).
- S_B 0.395 vẫn khá cao so với mặt bằng value-based — nhưng **hoàn toàn đến từ draw**, không có trận thắng nào.

## Chưa tốt ở đâu
- **Kill 0.00% ở cả 6 dòng, win 0% ở cả 6 dòng** → policy thoái hoá “không đánh”.
- Hard vs base: 0% win, **draw 76%**, thua 24%, 483 bước; transfer vs base thua 70%.
- So với `qmix_scale81` (0.433): step penalty làm mất toàn bộ 8% win, biến thành draw.

## Nguyên nhân khả dĩ
- Step reward −0.005 bị nhân bởi `REWARD_SCALE=81` → −0.405/agent/bước; cộng dồn 500 bước ≈ −200. Q-value âm rất lớn, TD error lớn với lr 2e-4 → Q bão hoà/biến dạng, argmax gần như vô nghĩa.
- Hệ quả: policy chọn “không hành động” ở mọi tình huống (kill đúng bằng 0), chỉ hưởng draw — trùng với hiện tượng mất ổn định chứ không phải tối ưu kéo dài trận như kỳ vọng.
- Kết hợp với kết quả `qmix_scale81_nopen` (0.282): mọi thay đổi nhỏ quanh `qmix_scale81` đều làm hỏng hội tụ → cấu hình mặc định có thể nằm rất gần biên ổn định.

## Đề xuất (đã queue)
- `qmix_scale81_selfplay` — giữ nguyên cấu hình đã hội tụ tốt nhất, chỉ đổi đối thủ sang self-play (đòn bẩy lớn nhất từng đưa policy-based lên 0.909), thay vì tinh chỉnh penalty.
- Không dùng step reward > 0.0005 khi đã có reward scale lớn.

### qmix_scale81_fast — QMIX reward x81 + high-intensity updates

family: value-based · algorithm: QMIX  
protocol: valid (baseline-free training)  
opponent: random  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-qmix-scale81-fast` · version: v1  
pulled: 18:04 01/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 81.0, "DOUBLE_Q": false, "VDN_LR": 0.0005, "VDN_BATCH": 32, "VDN_TRAIN_EVERY": 1, "VDN_WARMUP": 256, "VDN_REPLAY": 2000, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "random", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qmix", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.3948 · S_B(easy→hard policy) = 0.3696

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 0 | 70 | 30 | 0.00 | 0.43 | 0.00 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 70 | 30 | 0.00 | 6.42 | 0.00 | 484 |
| hard_to_hard | random | 50 | 0 | 96 | 4 | 0.00 | 0.05 | 0.00 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 76 | 24 | 0.00 | 9.23 | 0.00 | 485 |
| easy_to_hard | random | 50 | 0 | 76 | 24 | 0.00 | 0.47 | 0.00 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 70 | 30 | 0.00 | 10.37 | 0.00 | 477 |

# vdn_qmix_scale81_fast — QMIX ×81 + cường độ cao (valid)

Config: `VALUE_ALGO=qmix`, `REWARD_SCALE=81`, `VDN_LR=5e-4`, `VDN_BATCH=32`, `VDN_TRAIN_EVERY=1`, `VDN_WARMUP=256`, `VDN_REPLAY=2000`. S_B = **0.395** (hard 0.395 / easy 0.370).

## Tốt ở đâu
- S_B 0.395 — cao thứ hai trong toàn bộ value-based, sát `qmix_scale81` (0.433).
- Death rất thấp (hard 9.2%, easy 10.4%, vs random 0.05%); easy không sụp (0.370).

## Chưa tốt ở đâu
- **Kill 0.00% và win 0% ở cả 6 dòng** — toàn bộ S_B đến từ draw (hard vs base 76% draw; hard vs random 96% draw).
- Đây là policy “đứng yên”: không thua, không thắng, không đánh.

## Nguyên nhân khả dĩ
- `fast` (lr 5e-4, batch 32, mỗi bước) + scale ×81 khiến Q_mix bão hoà; argmax sụp về một action cố định (không đánh). Cùng cơ chế đã thấy ở `qmix_scale81_step005` (kill 0) và `vdn_scale81_step005`.
- Chỉ cấu hình gốc chậm của QMIX ×81 mới giữ được hành vi đánh (kill 1.7%, win 8%).

## Kết luận
- **`qmix_scale81` (0.433) là giá trị cuối cùng của nhánh value-based.** Mọi biến thể (nopen 0.282, step005 0.395 thoái hoá, ehp02 0.283, selfplay 0.289, fast 0.395 thoái hoá, fast 0.395) đều ≤ bản gốc.
- Dừng tinh chỉnh value-based; giữ các run còn lại (`vdn_double_scale81`, `vdn_qmix_double_scale81`, `vdn_scale81_eps`) chạy nốt để hoàn thiện bảng so sánh.

### coma_heur13 — COMA vs team heuristic bot v13

family: policy-based · algorithm: COMA  
protocol: valid (baseline-free training)  
opponent: heuristic13  
account: linhkhanhtruong · kernel: `linhkhanhtruong/policy-coma-heur13` · version: v1  
pulled: 09:08 07/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "coma", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.3069 · S_B(easy→hard policy) = 0.3786

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 12.59 | 0.00 | 204.00 | 500 |
| easy_to_easy | base_policy | 20 | 10 | 35 | 55 | 5.00 | 6.48 | 0.77 | 500 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 19.23 | 0.02 | 779.00 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 54 | 46 | 1.16 | 10.27 | 0.11 | 487 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 12.40 | 0.40 | 31.38 | 500 |
| easy_to_hard | base_policy | 50 | 6 | 58 | 36 | 2.81 | 4.20 | 0.67 | 500 |

*Chờ Claude phân tích (analysis queue).*

### maddpg_heur13 — MADDPG (discrete) vs team heuristic bot v13

family: policy-based · algorithm: MADDPG  
protocol: valid (baseline-free training)  
opponent: heuristic13  
account: linhkhanhtruong · kernel: `linhkhanhtruong/policy-maddpg-heur13` · version: v1  
pulled: 15:17 07/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "maddpg", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.0003 · S_B(easy→hard policy) = 0.3765

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 11.98 | 0.12 | 97.00 | 500 |
| easy_to_easy | base_policy | 20 | 20 | 30 | 50 | 2.35 | 3.83 | 0.61 | 500 |
| hard_to_hard | random | 50 | 0 | 0 | 100 | 6.91 | 59.33 | 0.12 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 0.07 | 99.75 | 0.00 | 126 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 22.44 | 0.35 | 64.93 | 500 |
| easy_to_hard | base_policy | 50 | 8 | 54 | 38 | 3.26 | 6.79 | 0.48 | 500 |

# vdn_maddpg_heur13 — MADDPG (discrete) vs heuristic v13 (valid)

Config: `VALUE_ALGO=maddpg`, `OPPONENT_MODE=heuristic13`, shaping mặc định. S_B = **0.376** (hard 0.000 / transfer 0.376).

## Kết quả
- Hard vs base: **thua 100%**, kill 0.1%, death 99.8%, 126 bước → ≈0.
- Easy vs base: win 20%, draw 30%, thua 50%, kill 2.3%, death 3.8% → 0.379.
- Transfer vs base: win 8%, draw 54%, thua 38%, kill 3.3%, death 6.8% → **0.376**.
- Vs random: easy/transfer thắng 100%; **hard thua 100%** (kill 6.9%, death 59.3%).

## Đánh giá
- Đây là bản MADDPG tệ nhất trong chuỗi đối thủ: `maddpg_heur` (v1) 0.459 → `maddpg_heur13` 0.376.
- Hard thua cả random lẫn base; policy không giữ được đội hình trước đối thủ chủ động.
- Điểm chỉ còn nhờ draw 54% ở setting transfer — cùng dạng "hoà nuôi điểm" nhưng yếu hơn bản v1.

## Kết luận
- Với v13, MADDPG không còn là ứng viên value-based; trần nhánh vẫn là `vdn_maddpg_heur` 0.459 và `qmix_scale81` 0.433.
- Nhánh value-based coi như đã chốt: không cấu hình nào vượt 0.46.

### mappo_rand_adv005 — Random opponent + numerical-advantage shaping 0.05

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: random  
account: truongdinhduc06 · kernel: `truongdinhduc06/policy-mappo-rand-adv005` · version: v1  
pulled: 19:07 29/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.05, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.3653 · S_B(easy→hard policy) = 0.0143

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 99.14 | 0.19 | 535.33 | 368 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 8.95 | 99.75 | 0.09 | 123 |
| hard_to_hard | random | 50 | 0 | 80 | 20 | 0.00 | 0.42 | 0.00 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 70 | 30 | 0.00 | 14.69 | 0.00 | 480 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 98.20 | 0.25 | 397.70 | 428 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 13.70 | 99.43 | 0.14 | 189 |

# mappo_rand_adv005 — numerical-advantage shaping 0.05 (valid)

Config: `ADV_SHAPING=0.05`, `BASE_MIX_PROB=0`. S_B = **0.365** (hard 0.365 / easy 0.014).

## Tốt ở đâu
- Easy vs random: thắng 100%, kill 99.1% (nhưng mất 368 bước).
- Transfer random: thắng 100%, kill 98.2%.

## Chưa tốt ở đâu
- Hard vs base: **draw 70%**, kill **0%**, chỉ chết 14.7%, 480 bước — policy camping, không giao chiến.
- Hard vs random: draw 80%, kill 0%, 500 bước.
- Easy vs base: thua 100%, kill 8.9%, death 99.8%.
- Easy→hard vs base: thua 100%, kill 13.7% → S_B easy 0.014.

## Nguyên nhân khả dĩ
- Potential `ally_count − enemy_count` thưởng cho việc đứng gần đồng đội và tránh nơi đông địch → policy học **tụ quân/camping** thay vì tấn công.
- Hệ số 0.05 đủ mạnh để lấn át kill reward; kết quả kill 0% ở hard là dấu hiệu reward hacking điển hình.
- Ở easy, policy vẫn thắng random nhưng khi gặp base thì bị quét sạch.

## Đề xuất
- Không queue thêm numerical-advantage shaping. Kết luận: shaping này gây thụ động, không phù hợp.

### vdn_geo_full — VDN + geometry guidance + engagement replay + survivor/outcome rewards

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: Viettran12 · kernel: `viettran12/value-vdn-geo-full` · version: v2  
pulled: 08:39 08/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": true, "SURVIVOR_TRADE_WEIGHT": 2.0, "OUTCOME_BONUS": 0.6}`  
training: 55.1 min  
S_B(hard policy) = 0.2619 · S_B(easy→hard policy) = 0.3574

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 37.22 | 0.37 | 100.50 | 500 |
| easy_to_easy | base_policy | 20 | 45 | 35 | 20 | 9.26 | 14.57 | 0.64 | 500 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 14.32 | 0.00 | 580.00 | 500 |
| hard_to_hard | base_policy | 50 | 4 | 34 | 62 | 3.70 | 9.78 | 0.38 | 500 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 31.09 | 0.30 | 104.92 | 500 |
| easy_to_hard | base_policy | 50 | 22 | 22 | 56 | 8.35 | 14.91 | 0.56 | 500 |

# vdn_geo_full — VDN + guidance + replay + shaping (valid)

Config: `VALUE_ALGO=vdn`, `OPPONENT_MODE=heuristic13_curriculum`, `GEO_IMIT_WEIGHT=0.2`, `GEO_RANK_WEIGHT=0.8`, `ENGAGEMENT_REPLAY=True`, `SURVIVOR_TRADE_WEIGHT=2.0`, `OUTCOME_BONUS=0.6`. S_B = **0.357** (hard 0.262 / transfer 0.357).

## Kết quả
- Hard vs base: win 4%, **draw 34%**, thua 62%, kill 3.7%, death 9.8%, 500 bước → 0.262.
- Easy vs base: win 45%, draw 35%, thua 20%, kill 9.3%, death 14.6% → 0.557.
- Transfer vs base: win 22%, draw 22%, thua 56%, kill 8.3%, death 14.9% → 0.357.
- Vs random: 100% thắng cả 3 setting, kill 14–37%, 500 bước.

## Đánh giá: thêm kỹ thuật lại làm hỏng kết quả
| VDN | S_B hard | W/D/L vs base | kill | death | len |
|---|---:|---|---:|---:|---:|
| **vdn_geo** (imitation + ranking) | **0.939** | 100/0/0 | 93.0% | 54.1% | 471 |
| **vdn_geo_full** (+ replay + shaping) | **0.262** | 4/34/62 | 3.7% | 9.8% | 500 |
| vdn_heur13c (không teacher) | 0.250 | 4/34/62 | 2.4% | 20.6% | 500 |

- Chỉ thêm **engagement replay + survivor/outcome shaping** đã kéo VDN từ 0.939 xuống **0.262** — quay lại đúng lối "hoà, không giết ai" như bản không teacher.
- Kill tụt từ 93% → 3.7%; death thấp (9.8%) nhưng vô nghĩa vì không dứt điểm được.
- Nghi vấn: (1) survivor/outcome shaping áp lên team reward làm lệch TD target so với imitation; (2) engagement replay lấy mẫu quanh cửa sổ thương vong nhưng batch chỉ 8 → làm loãng mẫu TD; (3) hệ số 2.0/0.6 lấy từ notebook của nhóm bạn nhưng khung reward của ta khác (có approach shaping, reward = mean per-agent).

## Kết luận
- **Công thức tối ưu là bản tối giản**: imitation + ranking, không replay, không shaping.
- Muốn thử lại phần shaping nên tách riêng từng yếu tố (replay-only, shaping-only) với hệ số nhỏ hơn, thay vì bật cả ba cùng lúc.

### vdn_nstep3_te1 — 3-step returns with train-every 1 (restores update count)

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: TrgDinKai · kernel: `trgdinkai/value-vdn-nstep3-te1` · version: v1  
pulled: 07:37 09/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 1, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.0, "GEO_RANK_MIN": 0.0, "FEATURE_Q": false, "NSTEP": 3}`  
training: 55.1 min  
S_B(hard policy) = 0.0706 · S_B(easy→hard policy) = 0.3493

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 28.64 | 0.00 | 464.00 | 500 |
| easy_to_easy | base_policy | 20 | 35 | 45 | 20 | 4.07 | 5.12 | 0.80 | 500 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 97.48 | 0.05 | 1974.00 | 449 |
| hard_to_hard | base_policy | 50 | 2 | 0 | 98 | 52.25 | 97.65 | 0.54 | 183 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 30.84 | 0.17 | 178.43 | 500 |
| easy_to_hard | base_policy | 50 | 14 | 36 | 50 | 3.23 | 9.98 | 0.32 | 500 |

# vdn_nstep3_te1 — 3-step returns with train-every 1 (valid)

Config: `NSTEP=3`, `VDN_TRAIN_EVERY=1` (khôi phục số update), imitation 0.2 + ranking 0.8, v13 curriculum. S_B = **0.349** (hard 0.071 / transfer 0.349).

## Kết quả
- Hard vs base: **thua 98%**, kill 52.2%, **death 97.7%**, 183 bước → 0.071.
- Easy vs base: win 35%, draw 45%, kill 4.1%, death 5.1% → 0.440.
- Transfer vs base: win 14%, draw 36%, kill 3.2%, death 10.0% → 0.349.
- Vs random: 100% thắng.

## Đánh giá: n-step bị bác bỏ dứt điểm
| VDN | S_B hard |
|---|---:|
| vdn_geo (1-step) | **0.939** |
| vdn_nstep3 (n=3, train_every 4) | 0.548 |
| **vdn_nstep3_te1 (n=3, train_every 1)** | **0.071** |

- Khôi phục số update **không** giúp; thậm chí còn tệ hơn (0.548 → 0.071), hard thua 98% với death 97.7%.
- Nguyên nhân sâu hơn: n-step off-policy target của ta không có importance correction; việc trộn transition nhiều bước làm target lệch mạnh khi policy đang thay đổi nhanh (đặc biệt với mixer φ).
- Kết luận: **n-step không dùng được** trong pipeline hiện tại, cần Retrace/importance ratio mới đáng thử lại.

## Kết luận vòng 32

- Sai: n-step, FeatureQ, replay, xếp chồng đòn bẩy ở cường độ cao.
- Đúng: **điều chỉnh cường độ imitation** — `vdn_geo_imit01` (imit 0.1) cho 0.939 hard / 0.767 transfer, tốt nhất cho VDN.
- Hướng vòng sau: quét imitation 0.05 / 0.15 cho VDN và áp dụng imit 0.1 cho QTRAN.

### ippo_rand — IPPO (local critic), random opponent (valid protocol)

family: policy-based · algorithm: IPPO  
protocol: valid (baseline-free training)  
opponent: random  
account: TrgDinKai · kernel: `trgdinkai/policy-ippo-rand-ippo` · version: v1  
pulled: 17:25 29/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "local", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.1894 · S_B(easy→hard policy) = 0.3488

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.19 | 540.00 | 36 |
| easy_to_easy | base_policy | 20 | 60 | 0 | 40 | 94.14 | 88.46 | 1.06 | 210 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.17 | 578.57 | 42 |
| hard_to_hard | base_policy | 50 | 14 | 0 | 86 | 75.26 | 97.90 | 0.77 | 169 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.10 | 1012.50 | 38 |
| easy_to_hard | base_policy | 50 | 32 | 0 | 68 | 87.26 | 94.49 | 0.92 | 174 |

# mappo_rand_ippo — IPPO (local critic), random opponent (valid)

Config: `CRITIC_MODE=local`, `BASE_MIX_PROB=0`. S_B = **0.349** (hard 0.189 / easy 0.349).

## Tốt ở đâu
- Hard/easy vs random: thắng 100%, kill 100%, gần như không chết (36–42 bước).
- Transfer random: 100% thắng.
- Easy vs base trên easy: thắng 60%, kill 94.1% — có kỹ năng combat cơ bản.

## Chưa tốt ở đâu
- Hard vs base: chỉ thắng 14%, **death 97.9%**, kill 75.3%, 169 bước.
- Easy→hard vs base: thắng 32%, death 94.5% → S_B 0.349.
- S_B 0.349, thấp hơn MAPPO random (0.472) và kém xa MAPPO nopen (0.695).

## Nguyên nhân khả dĩ
- Local critic thiếu thông tin toàn cục → advantage nhiễu hơn khi phải đối đầu base; policy lao vào chết (death 98%).
- So với MAPPO cùng protocol, central critic giúp ổn định hơn rõ rệt (+0.123 S_B).
- IPPO vẫn học tốt vs random nhưng không đủ để chiến đấu với base.

## Đề xuất
1. `mappo_rand_ippo_nopen` — IPPO + `ATTACK_PENALTY=0`: bỏ attack penalty từng giúp MAPPO tăng mạnh (0.472→0.695); kiểm tra IPPO có hưởng lợi tương tự.

### mappo_rand_ehp02_nopen — Random opponent + enemy-HP shaping 0.2 + no attack penalty

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: random  
account: Viettran12 · kernel: `viettran12/policy-mappo-rand-ehp02-nopen` · version: v1  
pulled: 10:26 30/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.2, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": 0.0, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.3469 · S_B(easy→hard policy) = 0.2535

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.19 | 540.00 | 50 |
| easy_to_easy | base_policy | 20 | 5 | 0 | 95 | 80.86 | 98.40 | 0.82 | 224 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.07 | 1350.00 | 38 |
| hard_to_hard | base_policy | 50 | 30 | 4 | 66 | 85.36 | 94.42 | 0.90 | 144 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.98 | 0.10 | 1012.25 | 49 |
| easy_to_hard | base_policy | 50 | 20 | 2 | 78 | 82.37 | 96.84 | 0.85 | 149 |

# mappo_rand_ehp02_nopen — enemy-HP 0.2 + no attack penalty (valid)

Config: `BASE_MIX_PROB=0`, `ENEMY_HP_SHAPING=0.2`, `ATTACK_PENALTY=0`. S_B = **0.347** (hard 0.347 / easy 0.254).

## Tốt ở đâu
- Hard vs base: thắng 30%, kill 85.4%, death 94.4%, 144 bước.
- Easy policy được cứu một phần: easy→hard vs base thắng 20%, kill 82.4% (so với **0%** của `ehp02` không nopen).
- Random rows: 100% thắng, kill 100%.

## Chưa tốt ở đâu
- Hard vs base death vẫn **94.4%**; S_B hard 0.347, giảm mạnh so với `ehp02` (0.880).
- Easy vs base: chỉ thắng 5%, death 98.4%.
- Easy→hard vs base: thua 78%, death 96.8% → S_B easy 0.254.

## Nguyên nhân khả dĩ
- Thêm `ATTACK_PENALTY=0` vào ehp02 làm mất cân bằng: ehp02 vốn đã tăng aggression, bỏ attack penalty đẩy thêm → policy lao vào chết (death 94–98%).
- Đổi lại easy policy bớt “chết” hơn (từ 0 lên 0.254) nhưng hard mất gần 0.53 S_B.
- Tổng S_B 0.347 < ehp02 (0.880): **ehp02 đơn lẻ vẫn tốt hơn**.

## Đề xuất
- Không queue thêm tổ hợp ehp + nopen. Kết luận: enemy-HP shaping chỉ nên dùng đơn lẻ (`ehp02`), dù easy policy vẫn là điểm yếu cần giải quyết riêng.

### ippo_selfplay_step01_hi — IPPO self-play + step -0.01 + hard init from easy

family: policy-based · algorithm: IPPO  
protocol: valid (baseline-free training)  
opponent: selfplay  
account: linhkhanhtruong · kernel: `linhkhanhtruong/policy-ippo-selfplay-step01-hi` · version: v1  
pulled: 03:20 01/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.01, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "selfplay", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": true, "INIT_FROM_BASE": false, "CRITIC_MODE": "local", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.3380 · S_B(easy→hard policy) = 0.0617

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 95.80 | 0.06 | 1552.00 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 45.99 | 83.83 | 0.55 | 500 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 92.91 | 0.02 | 3763.00 | 495 |
| hard_to_hard | base_policy | 50 | 28 | 4 | 68 | 43.88 | 45.85 | 0.96 | 500 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 93.28 | 0.07 | 1259.33 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 45.31 | 83.63 | 0.54 | 491 |

# mappo_ippo_selfplay_step01_hi — IPPO self-play + step -0.01 + hard init from easy

Config: `CRITIC_MODE=local`, `OPPONENT_MODE=selfplay`, `STEP_REWARD=-0.01`, `INIT_HARD_FROM_EASY=True`, `BASE_MIX_PROB=0`. S_B = **0.338** (hard 0.338 / easy 0.062).

## Tốt ở đâu
- Hard vs base: thắng 28%, kill 43.9%, death 45.9% — nhỉnh hơn bản không hard-init (thắng 0%).
- Hard/easy vs random: 100% thắng, kill 93–96%.

## Chưa tốt ở đâu
- **Easy policy sụp hoàn toàn:** easy→hard vs base thua 100%, kill 45.3%, death 83.6% (bản không hard-init: **thắng 98%**).
- Easy vs base trên easy: thua 100%.
- S_B tổng 0.338, giảm mạnh so với `mappo_ippo_selfplay_step01` (0.909).
- Episode 500 bước ở mọi cặp.

## Nguyên nhân khả dĩ
- Hard-init từ easy không những không cứu hard policy mà còn **phá easy policy**: kết quả eval easy giảm từ 98% → 0%.
- Có thể việc copy trọng số giữa hai setting làm lệch quá trình train/eval (dùng chung model state), hoặc hard-init khiến policy hard dao động và ảnh hưởng checkpoint easy.
- Kết quả khớp với các run cũ: hard-init từ easy làm transfer kém hơn.

## Đề xuất
- Không queue thêm hard-init. Kết luận: **không dùng `INIT_HARD_FROM_EASY`** trong protocol hiện tại; giữ `mappo_ippo_selfplay_step01` (0.909) làm best.

### qmix_heur13c — QMIX vs v13 curriculum

family: value-based · algorithm: QMIX  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: Viettran12 · kernel: `viettran12/value-qmix-heur13c` · version: v1  
pulled: 03:54 08/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qmix", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.2459 · S_B(easy→hard policy) = 0.3265

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 75 | 25 | 0 | 1.42 | 0.06 | 23.00 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 50 | 50 | 0.00 | 11.98 | 0.00 | 500 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 9.56 | 0.02 | 387.00 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 40 | 60 | 0.57 | 14.69 | 0.04 | 486 |
| easy_to_hard | random | 50 | 88 | 10 | 2 | 6.74 | 0.69 | 9.75 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 58 | 42 | 0.40 | 5.85 | 0.07 | 500 |

# vdn_qmix_heur13c — QMIX vs v13 curriculum (valid)

Config: `VALUE_ALGO=qmix`, `OPPONENT_MODE=heuristic13_curriculum`, shaping mặc định. S_B = **0.327** (hard 0.246 / transfer 0.327).

## Kết quả
- Hard vs base: win 0%, **draw 40%**, thua 60%, kill 0.6%, death 14.7%, 486 bước → 0.246.
- Easy vs base: draw 50%, thua 50%, kill 0%, death 12.0% → 0.264.
- Transfer vs base: draw **58%**, thua 42%, kill 0.4%, death 5.9% → **0.327**.
- Vs random: hard 100% thắng, easy 75% (25% draw), transfer 88%.

## Đánh giá
- QMIX + curriculum là bản QMIX tốt nhất tới giờ (trước đó `qmix_rand_nopen` 0.439 vẫn cao hơn, nhưng đó là cấu hình random + no-penalty).
- Toàn bộ điểm đến từ **draw** (40–58%), kill gần như bằng 0 — đúng mô-típ "đứng yên, không mất quân" của value-based: death thấp (5.9–14.7%) nhưng không hạ được ai.
- Trước random lại tụt ở easy (75%) và transfer (88%) — policy bị kéo lệch bởi heuristic.

## Kết luận
- Curriculum giúp QMIX từ 0.036 (`qmix_heur13`) lên 0.327, tiến gần trần cũ 0.439 nhưng vẫn bằng draw.
- Nhánh value-based vẫn chờ vòng `*_geo_*` (teacher imitation/ranking) để có đòn bẩy thật.

### maddpg_geo_full — MADDPG (discrete) + geometry guidance + engagement replay + survivor/outcome rewards

family: policy-based · algorithm: MADDPG  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: Viettran12 · kernel: `viettran12/policy-maddpg-geo-full` · version: v2  
pulled: 09:15 08/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "maddpg", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": true, "SURVIVOR_TRADE_WEIGHT": 2.0, "OUTCOME_BONUS": 0.6}`  
training: 55.1 min  
S_B(hard policy) = 0.3154 · S_B(easy→hard policy) = 0.3209

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 30.00 | 0.00 | 486.00 | 500 |
| easy_to_easy | base_policy | 20 | 10 | 30 | 60 | 1.05 | 12.65 | 0.08 | 483 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 41.68 | 0.47 | 88.84 | 500 |
| hard_to_hard | base_policy | 50 | 14 | 34 | 52 | 0.79 | 33.43 | 0.02 | 399 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 29.93 | 0.12 | 242.40 | 500 |
| easy_to_hard | base_policy | 50 | 10 | 40 | 50 | 1.26 | 20.37 | 0.06 | 461 |

# vdn_maddpg_geo_full — MADDPG (discrete) + guidance + replay + shaping (valid)

Config: `VALUE_ALGO=maddpg`, v13 curriculum, imitation 0.2 + ranking 0.8 + engagement replay + survivor 2.0 / outcome 0.6. S_B = **0.321** (hard 0.315 / transfer 0.321).

## Kết quả
- Hard vs base: win 14%, draw 34%, thua 52%, kill 0.8%, death 33.4%, 399 bước → 0.315.
- Easy vs base: win 10%, draw 30%, thua 60%, kill 1.0%, death 12.7% → 0.330.
- Transfer vs base: draw 40%, thua 50%, kill 1.3%, death 20.4% → 0.321.
- Vs random: 100% thắng, kill 30–42%.

## Đánh giá
- Tốt hơn MADDPG + v13 thuần (`vdn_maddpg_heur13` 0.376? tương đương) và hơn bản `maddpg_heur` 0.459? — không: 0.321 < 0.459.
- Kill trước base gần 0 (0.8–1.3%) → vẫn là "hoà nuôi điểm" (draw 30–40%), death vừa.
- Trong nhóm full: QTRAN 0.484 > VDN 0.357 > **MADDPG 0.321** > QPLEX 0.265 > QMIX 0.036.

## Kết luận
- Bản full không giúp MADDPG vượt trần cũ (0.459) chứ chưa nói tới `maddpg_combat_selfplay` 0.967.
- Kết thúc vòng 28: **cấu hình tối giản imitation+ranking là đòn bẩy thật** (VDN 0.939, MAPPO 0.981); bản full chỉ nên bỏ hoặc thử tách riêng từng thành phần với hệ số nhỏ.

### vdn_scale81_eps — VDN reward x81 + slower exploration decay

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: random  
account: phongnguyen0301 · kernel: `phongnguyen0301/value-vdn-scale81-eps` · version: v1  
pulled: 07:25 02/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 81.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.1, "EPS_DECAY_STEPS": 100000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "random", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.3169 · S_B(easy→hard policy) = 0.0146

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 21.30 | 5.74 | 3.71 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 6.67 | 100.00 | 0.07 | 75 |
| hard_to_hard | random | 50 | 0 | 92 | 8 | 0.00 | 0.10 | 0.00 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 56 | 44 | 0.00 | 7.11 | 0.00 | 493 |
| easy_to_hard | random | 50 | 80 | 2 | 18 | 14.05 | 7.38 | 1.90 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 6.52 | 91.88 | 0.07 | 203 |

# vdn_scale81_eps — VDN ×81 + exploration chậm hơn (EPS_END 0.1, decay 100k) (valid)

Config: `VALUE_ALGO=vdn`, `REWARD_SCALE=81`, `EPS_END=0.1`, `EPS_DECAY_STEPS=100000`, đối thủ random. S_B = **0.317** (hard 0.317 / easy ≈0.00).

## Kết quả
- Hard vs base: **0% win, draw 56%**, loss 44%, kill 0%, death 7.1% → 0.317.
- Easy (transfer) vs base: thua 100%, kill 6.5%, death 91.9% → ~0.
- **Hard vs random: draw 92%, win 0%, kill 0%** — gần như chỉ hòa.
- Easy vs random 100% win; transfer vs random 80%.

## Đánh giá
- S_B 0.317 cao hơn `vdn_scale81` (0.210) **chỉ vì draw được tính 0.5 trận thắng**, nhưng chất lượng thực tế tệ hơn: policy **không thắng trận nào trước base**, thậm chí không thắng nổi random (92% draw).
- Đây là biến thể “đứng yên” thứ 6 của nhánh VDN/QMIX ×81: exploration chậm khiến policy bám vào hành vi an toàn, không dám giao chiến.
- Xác nhận: mọi thay đổi quanh `scale81` (nopen, step, fast, dq, combat, eps) đều dẫn tới policy thụ động hoặc phân kỳ; chỉ `qmix_scale81` giữ được hành vi thật (0.433).

## Kết luận
- Không dùng S_B một mình để xếp hạng các run “toàn draw” — cần đọc thêm win% và kill%.
- Nhánh value-based chốt: `qmix_scale81` 0.433 là tốt nhất; các run còn lại chỉ để hoàn thiện bảng.

### mappo_heur — MAPPO vs scripted heuristic bot (attack weakest adjacent / approach nearest)

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: heuristic  
account: phongnguyen0301 · kernel: `phongnguyen0301/policy-mappo-heur` · version: v1  
pulled: 11:48 02/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.3040 · S_B(easy→hard policy) = 0.2558

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 0 | 95 | 5 | 0.00 | 0.06 | 0.00 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 60 | 40 | 0.00 | 19.14 | 0.00 | 486 |
| hard_to_hard | random | 50 | 0 | 98 | 2 | 0.00 | 0.02 | 0.00 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 56 | 44 | 0.00 | 19.95 | 0.00 | 480 |
| easy_to_hard | random | 50 | 0 | 100 | 0 | 0.00 | 0.00 | 0.00 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 46 | 54 | 0.00 | 28.25 | 0.00 | 482 |

# mappo_heur — MAPPO mặc định, đối thủ heuristic bot (valid)

Config: MAPPO, `OPPONENT_MODE=heuristic`, shaping mặc định (không combat preset), budget 25/30. S_B = **0.304** (hard 0.304 / easy 0.273).

## Kết quả
- Hard vs base: 0% win, **draw 56%**, kill 0%, death 20.0%, 480 bước.
- Easy (transfer) vs base: 0% win, draw 46%, kill 0%.
- **Vs random: draw 98%** (hard), kill 0%, death 0.02%; transfer vs random draw 100%.

## Đánh giá: đối thủ mạnh hơn khiến policy "đứng yên"
- Kill 0% ở cả 6 dòng, thậm chí **hoà gần hết với random** — policy học cách né tránh giao chiến hoàn toàn.
- So với train bằng random (`mappo_rand` 0.472): đối thủ heuristic mạnh hơn làm policy co lại, tệ hơn cả bản random.
- Khi có combat preset (`mappo_heur_combat` 0.790) thì hiện tượng này biến mất (kill 96%) → **vấn đề là thiếu tín hiệu thưởng công kích**, không phải đối thủ.

## So sánh 4 hướng MAPPO
| đối thủ train | combat preset | S_B | kill vs base |
|---|---|---|---|
| random | ✗ | 0.472 | ~0% (passive) |
| random | ✓ | **0.940** | 100% |
| heuristic | ✗ | 0.304 | 0% (hoà 56–98%) |
| heuristic | ✓ | 0.790 | 96% |

## Kết luận
- Heuristic bot **không tự nó** giúp MAPPO; chỉ có ích khi đi kèm combat preset (đổi lấy transfer tốt hơn, hard thấp hơn).
- Ứng viên tốt nhất vẫn là `mappo_rand_combat` (0.940).
- Các run heuristic còn lại (`ippo_heur`, `coma_heur`, `vdn/qmix/qplex/qtran/maddpg_heur`) có khả năng cao cũng rơi vào "đứng yên" — kết quả sẽ xác nhận đây là hiệu ứng hệ thống.

### qmix_league_default — QMIX vs league of own snapshots

family: value-based · algorithm: QMIX  
protocol: valid (baseline-free training)  
opponent: league  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-qmix-league-default` · version: v1  
pulled: 08:20 01/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "league", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qmix", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0055 · S_B(easy→hard policy) = 0.3025

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 15 | 30 | 55 | 0.86 | 1.79 | 0.48 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 30 | 70 | 0.25 | 17.59 | 0.01 | 500 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 96.40 | 1.51 | 64.00 | 487 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 4.96 | 99.43 | 0.05 | 122 |
| easy_to_hard | random | 50 | 10 | 40 | 50 | 0.62 | 2.20 | 0.28 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 52 | 48 | 0.00 | 5.53 | 0.00 | 500 |

# vdn_qmix_league_default — QMIX vs league of snapshots (valid)

Config: `VALUE_ALGO=qmix`, `OPPONENT_MODE=league`, `RANDOM_MIX=0.2`, `BASE_MIX_PROB=0`. S_B = **0.302** (hard 0.006 / easy 0.302).

## Tốt ở đâu
- Hard vs random: thắng 100%, kill 96.4%.
- Easy→hard vs base: draw 52%, death 5.5% — sống sót tốt.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 4.96%, death 99.4%, 122 bước.
- Easy vs random: **thắng 15%, thua 55%**, kill 0.9% — thậm chí không đánh được random.
- Easy vs base: thua 70%, draw 30%, kill 0.25%.
- S_B 0.302 chủ yếu nhờ draw; combat gần như bằng 0.

## Nguyên nhân khả dĩ
- QMIX + league không hội tụ: mixer lệch với đối thủ đa dạng, policy chọn né tránh hoặc thua cả random.
- Kill trước base 5%, trước random 0.9%: không có khả năng chiến đấu thực sự.
- Xác nhận QMIX thất bại với self-play/league trong protocol baseline-free.

## Đề xuất
- Loại QMIX khỏi hướng self-play/league. Value-based không cạnh tranh được; tập trung MAPPO/IPPO.

### vdn_rand_ehp02 — VDN, random opponent + enemy-HP shaping 0.2

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: random  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-vdn-rand-ehp02` · version: v1  
pulled: 05:07 01/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.2, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0023 · S_B(easy→hard policy) = 0.2927

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 21.73 | 0.12 | 176.00 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 40 | 60 | 1.98 | 18.33 | 0.11 | 454 |
| hard_to_hard | random | 50 | 56 | 4 | 40 | 32.42 | 26.52 | 1.22 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 0.35 | 98.05 | 0.00 | 180 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 18.81 | 0.47 | 40.11 | 500 |
| easy_to_hard | base_policy | 50 | 2 | 48 | 50 | 1.01 | 16.32 | 0.06 | 469 |

# vdn_rand_ehp02 — VDN + enemy-HP shaping 0.2 (valid)

Config: `VALUE_ALGO=vdn`, `ENEMY_HP_SHAPING=0.2`, `BASE_MIX_PROB=0`. S_B = **0.293** (hard 0.002 / easy 0.293).

## Tốt ở đâu
- Easy→hard vs base: **draw 48%, death 16.3%** — policy sống sót tốt.
- Easy vs random: thắng 100%; transfer random 100%.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill **0.35%**, death 98.0%, 180 bước.
- Easy vs base: thua 60%, draw 40%, kill 2.0%.
- Hard vs random: chỉ thắng 56%, kill 32.4% (tệ hơn VDN random).
- S_B 0.293 chủ yếu nhờ **draw** ở easy, không phải thắng; kill gần 0.

## Nguyên nhân khả dĩ
- Enemy-HP shaping không giúp VDN: Q-learning vẫn không học được combat; policy chọn né tránh (draw, death thấp).
- Khác MAPPO: ehp02 đưa MAPPO lên 0.880 ở hard, nhưng VDN chỉ 0.002.
- Value-based thiếu base-init và tín hiệu học ổn định; shaping dày không đủ.

## Đề xuất
- Không queue thêm VDN + shaping. Kết luận: value-based không cạnh tranh trong protocol baseline-free; tập trung MAPPO/IPPO self-play + step penalty.

### qplex_rand_ehp02 — QPLEX + enemy-HP shaping 0.2, random opponent (valid protocol)

family: value-based · algorithm: QPLEX  
protocol: valid (baseline-free training)  
opponent: random  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-qplex-rand-ehp02` · version: v1  
pulled: 05:29 01/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.2, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qplex", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.2917 · S_B(easy→hard policy) = 0.2558

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 22.41 | 0.06 | 363.00 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 40 | 60 | 0.00 | 18.58 | 0.00 | 467 |
| hard_to_hard | random | 50 | 98 | 0 | 2 | 19.80 | 1.98 | 10.03 | 500 |
| hard_to_hard | base_policy | 50 | 2 | 48 | 50 | 0.22 | 16.52 | 0.01 | 483 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 17.31 | 1.04 | 16.69 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 42 | 58 | 0.22 | 12.40 | 0.02 | 478 |

# vdn_vdn_rand_qplex_ehp02 — QPLEX + enemy-HP shaping 0.2 (valid)

Config: `VALUE_ALGO=qplex`, `ENEMY_HP_SHAPING=0.2`, `BASE_MIX_PROB=0`. S_B = **0.292** (hard 0.292 / easy 0.256).

## Tốt ở đâu
- Hard vs base: draw 48%, thua 50%, **death 16.5%** — sống sót tốt.
- Easy→hard vs base: draw 42%, death 12.4%.
- Random rows: thắng ~100%, death thấp.

## Chưa tốt ở đâu
- Kill gần như **0%** ở mọi cặp với base (0.22%).
- Hard vs base chỉ thắng 2%; easy vs base thắng 0%.
- S_B 0.292 chủ yếu nhờ draw + death thấp, không phải thắng.
- Hard vs random kill chỉ 19.8%, episode 500 bước.

## Nguyên nhân khả dĩ
- QPLEX + ehp02 cũng rơi vào **draw equilibrium**: policy học né tránh, không giao chiến; kill 0.2%.
- Enemy-HP shaping không tạo được tín hiệu combat cho QPLEX vì mixer advantage gần phẳng.
- Xác nhận QPLEX không khả thi trong protocol baseline-free, kể cả khi thêm shaping.

## Đề xuất
- Loại QPLEX hoàn toàn; không queue thêm.

### qplex_heur — QPLEX vs scripted heuristic bot

family: value-based · algorithm: QPLEX  
protocol: valid (baseline-free training)  
opponent: heuristic  
account: phongnguyen0301 · kernel: `phongnguyen0301/value-qplex-heur` · version: v1  
pulled: 18:32 02/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qplex", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.2904 · S_B(easy→hard policy) = 0.2360

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 0 | 40 | 60 | 0.00 | 1.36 | 0.00 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 30 | 70 | 0.00 | 26.98 | 0.00 | 428 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 26.94 | 0.35 | 77.93 | 500 |
| hard_to_hard | base_policy | 50 | 4 | 44 | 52 | 1.06 | 18.64 | 0.06 | 447 |
| easy_to_hard | random | 50 | 0 | 30 | 70 | 0.00 | 2.99 | 0.00 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 40 | 60 | 0.00 | 24.00 | 0.00 | 454 |

# vdn_qplex_heur — QPLEX vs heuristic bot v1 (valid)

Config: `VALUE_ALGO=qplex`, `OPPONENT_MODE=heuristic`, shaping mặc định. S_B = **0.290** (hard 0.290 / easy 0.290).

## Kết quả
- Hard vs base: thắng 4%, **draw 44%**, thua 52%, kill 1.1%, death 18.6%, 447 bước.
- Easy/transfer vs base: draw 40% / 30%, kill 0%.
- Vs random: hard thắng 100% (kill 26.9%, death 0.35%, 500 bước); **easy vs random thua 60%**; transfer vs random thua 70%.

## Đánh giá
- Lại là policy "đứng yên": kill ~0% trước base, S_B 0.290 chủ yếu từ draw.
- Thắng random nhờ sống sót (kill 27% sau 500 bước), nhưng actor easy còn thua random 60% — chất lượng hướng dẫn của bot v1 kém.
- Trong nhóm v1 heuristic: VDN 0.108 (v2), QMIX 0.007 (v2), QPLEX 0.290, VDN v1 (đang chờ) — đều thấp.

## Kết luận
- Value-based không cải thiện với bất kỳ đối thủ nào; trần 0.433 (`qmix_scale81`) vẫn giữ.
- Các run value heur còn lại (`vdn_heur`, `vdn_qmix_heur`, `vdn_qtran_heur`, `vdn_maddpg_heur`, `vdn_qplex_combat`) đã được giữ đến 05/12 do hết quota — dự kiến cùng mức thấp.

### qmix_scale81_selfplay — QMIX reward x81 + self-play opponent

family: value-based · algorithm: QMIX  
protocol: valid (baseline-free training)  
opponent: selfplay  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-qmix-scale81-selfplay` · version: v1  
pulled: 12:59 01/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 81.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "selfplay", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qmix", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0003 · S_B(easy→hard policy) = 0.2892

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 26.54 | 0.00 | 430.00 | 500 |
| easy_to_easy | base_policy | 20 | 5 | 30 | 65 | 0.12 | 12.22 | 0.01 | 483 |
| hard_to_hard | random | 50 | 0 | 0 | 100 | 0.00 | 63.63 | 0.00 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 0.00 | 99.65 | 0.00 | 145 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 24.25 | 0.37 | 65.47 | 500 |
| easy_to_hard | base_policy | 50 | 6 | 40 | 54 | 0.25 | 19.09 | 0.01 | 468 |

# vdn_qmix_scale81_selfplay — QMIX ×81 + self-play (valid, nhưng hard sụp)

Config: `VALUE_ALGO=qmix`, `REWARD_SCALE=81`, `OPPONENT_MODE=selfplay`, `BASE_MIX_PROB=0`. S_B = **0.289** (hard 0.000 / easy 0.289).

## Tốt ở đâu
- Easy policy ổn: easy vs random thắng 100%; transfer vs random thắng 100%, kill 24.2%.
- Easy (transfer) vs base: win 6%, draw 40%, thua 54%, death 19.1% → S_B easy 0.289.
- Chỉ số S_B tổng 0.289 **hoàn toàn đến từ dòng easy**, không phải từ hard.

## Chưa tốt ở đâu
- **Hard policy sụp hoàn toàn:** vs base thua 100%, death 99.65%, kill 0%, chỉ 145 bước; **vs random cũng thua 100%**, death 63.6%, kill 0%.
- S_B hard = 0.0003 — tệ nhất trong toàn bộ nhóm value-based.
- So với `qmix_scale81` (0.433): self-play làm mất toàn bộ năng lực của hard actor.

## Nguyên nhân khả dĩ
- Self-play với value-based không có cơ chế ổn định: snapshot đối thủ lấy từ chính actor đang phân kỳ → vòng phản hồi độc hại, hard actor thoái hoá (không đánh, chết nhanh).
- QMIX ×81 dù đã hội tụ với random, khi đối thủ đổi phân phối liên tục thì replay buffer cũ trộn với phân phối mới → Q target lệch, mixer sụp.
- Trùng với bằng chứng trước đó: `qmix_selfplay_default` 0.015, `vdn_selfplay_default` 0.220 — self-play chỉ hiệu quả với policy-based on-policy (IPPO 0.909), không hiệu quả với off-policy value-based.

## Đề xuất
- Không thử thêm self-play/league cho value-based.
- Giữ `qmix_scale81` (0.433) làm đại diện value-based tốt nhất; chờ kết quả `vdn_fast`, `vdn_scale81_fast`, `vdn_double_scale81`, `vdn_qmix_double_scale81`, `vdn_scale81_eps`.

### vdn_fast — VDN high-intensity updates (lr 5e-4, batch 32, every step)

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: random  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-vdn-fast` · version: v1  
pulled: 15:48 01/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0005, "VDN_BATCH": 32, "VDN_TRAIN_EVERY": 1, "VDN_WARMUP": 256, "VDN_REPLAY": 2000, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "random", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.2886 · S_B(easy→hard policy) = 0.0078

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 70 | 10 | 20 | 3.95 | 2.04 | 1.94 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 0.62 | 99.88 | 0.01 | 122 |
| hard_to_hard | random | 50 | 52 | 40 | 8 | 1.14 | 0.37 | 3.07 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 50 | 50 | 0.15 | 11.58 | 0.01 | 500 |
| easy_to_hard | random | 50 | 82 | 4 | 14 | 11.93 | 2.86 | 4.16 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 0.40 | 92.62 | 0.00 | 232 |

# vdn_fast — VDN cường độ cập nhật cao (lr 5e-4, batch 32, train mỗi bước) (valid)

Config: `VDN_LR=5e-4`, `VDN_BATCH=32`, `VDN_TRAIN_EVERY=1`, `VDN_WARMUP=256`, `VDN_REPLAY=2000`, `BASE_MIX_PROB=0`. S_B = **0.289** (hard 0.289 / easy 0.008).

## Tốt ở đâu
- **Hard tốt nhất trong họ VDN:** S_B 0.289 — vượt `vdn_scale81` (0.210), `vdn_rand_qmix` (0.252), gần bằng QMIX ×81 (0.433).
- Hard vs base: draw 50%, thua 50%, death chỉ 11.6%, cầm cự đủ 500 bước; so với VDN gốc (death 100%, S_B 0.029) là bước tiến lớn.
- Hard vs random: win 52%, draw 40%, death 0.37%; transfer vs random win 82%; easy vs random win 70%.

## Chưa tốt ở đâu
- Hard vs base vẫn **0% win**, kill 0.15% — vẫn là chế độ kéo dài trận, chỉ giảm được chết.
- **Easy policy sụp:** easy (transfer) vs base thua 100%, death 92.6%, 232 bước → S_B easy 0.008.
- Easy vs random chỉ thắng 70% (thấp hơn 100% của các cấu hình tốt).

## Nguyên nhân khả dĩ
- Tăng cường độ cập nhật giúp VDN học được chính sách sống sót tốt hơn nhiều (hard), nhưng budget easy 25 phút với lr 5e-4/batch 32 bị chi phối bởi phân phối random → overfit sang thế trận dài, mất khả năng thắng base.
- “Fast” là đòn bẩy **có tác dụng thật** cho value-based (khác mọi shaping/penalty đã thử) — đáng chuyển sang QMIX vì QMIX ×81 đang là cấu hình tốt nhất.

## Đề xuất (đã queue)
- `qmix_fast` — QMIX + cường độ cao (kiểm chứng đòn bẩy trên họ mixer).
- `qmix_scale81_fast` — QMIX ×81 (0.433) + fast, kỳ vọng phá 68% draw của cấu hình tốt nhất.

### qmix_geo_full — QMIX + geometry guidance + engagement replay + survivor/outcome rewards

family: value-based · algorithm: QMIX  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: TrgDinKai · kernel: `trgdinkai/value-qmix-geo-full` · version: v1  
pulled: 08:37 08/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qmix", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": true, "SURVIVOR_TRADE_WEIGHT": 2.0, "OUTCOME_BONUS": 0.6}`  
training: 55.1 min  
S_B(hard policy) = 0.0361 · S_B(easy→hard policy) = 0.2879

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 4.38 | 0.00 | 71.00 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 15 | 85 | 1.36 | 4.51 | 0.30 | 500 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 95.65 | 0.17 | 553.43 | 492 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 36.15 | 100.00 | 0.36 | 89 |
| easy_to_hard | random | 50 | 94 | 6 | 0 | 7.14 | 0.77 | 9.32 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 48 | 52 | 1.75 | 5.85 | 0.30 | 500 |

# vdn_qmix_geo_full — QMIX + geometry guidance + replay + shaping (valid)

Config: `VALUE_ALGO=qmix`, `OPPONENT_MODE=heuristic13_curriculum`, `GEO_IMIT_WEIGHT=0.2`, `GEO_RANK_WEIGHT=0.8`, `ENGAGEMENT_REPLAY=True`, `SURVIVOR_TRADE_WEIGHT=2.0`, `OUTCOME_BONUS=0.6`. S_B = **0.288** (hard 0.036 / transfer 0.288).

## Kết quả
- Hard vs base: **thua 100%**, kill 36.1%, **death 100%**, 89 bước → 0.036.
- Easy vs base: thua 85%, draw 15%, kill 1.4%, death 4.5% → 0.077.
- Transfer vs base: draw 48%, thua 52%, kill 1.8%, death 5.9% → 0.288.
- Vs random: hard 100% (kill 95.7%), transfer 94%, easy 100% (kill 4.4% — 500 bước).

## Đánh giá
| Run | S_B hard | ghi chú |
|---|---:|---|
| **vdn_geo** (VDN, chỉ imitation+ranking) | **0.939** | thắng 100%, kill 93% |
| vdn_heur13c (QMIX, không teacher) | 0.246 | draw 40% |
| **vdn_qmix_geo_full** | **0.036** | thua 100%, chết sạch trong 89 bước |

- Cùng teacher nhưng QMIX **sụp hoàn toàn** ở hard: kill được 36% nhưng mất sạch quân trong 89 bước — lối chơi lao vào giao tranh không có hậu thuẫn.
- Trước random lại thắng đậm (kill 96%) nhưng easy chỉ kill 4.4% sau 500 bước — hành vi không ổn định giữa các setting.
- Nghi vấn kỹ thuật: aux loss được áp trên `q_all` từng agent trong khi TD loss chạy trên `Q_tot` qua mixer; với QMIX hai gradient này tranh chấp mạnh hơn VDN (mixer phi tuyến) → policy bị kéo lệch.

## Kết luận
- Teacher guidance **không chuyển tự động sang mọi mixer**: VDN hưởng lợi lớn (0.939), QMIX thì hỏng.
- Cần thử QMIX với **chỉ imitation** (không ranking/replay/shaping) — giống cấu hình đã thắng ở VDN — trước khi kết luận QMIX không hợp.

### qtran_rand — QTRAN, random opponent (valid protocol)

family: value-based · algorithm: QTRAN  
protocol: valid (baseline-free training)  
opponent: random  
account: TrgDinKai · kernel: `trgdinkai/value-qtran-rand` · version: v1  
pulled: 00:44 30/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qtran", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.2837 · S_B(easy→hard policy) = 0.0095

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 96.98 | 5.86 | 16.54 | 492 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 0.25 | 99.81 | 0.00 | 135 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 83.88 | 5.63 | 14.90 | 500 |
| hard_to_hard | base_policy | 50 | 16 | 24 | 60 | 3.14 | 43.41 | 0.07 | 378 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 92.72 | 7.70 | 12.04 | 494 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 1.01 | 91.53 | 0.01 | 224 |

# vdn_rand_qtran — QTRAN, random opponent (valid)

Config: `VALUE_ALGO=qtran`, `BASE_MIX_PROB=0`. S_B = **0.284** (hard 0.284 / easy 0.009).

## Tốt ở đâu
- Hard vs base: thắng 16%, draw 24%, kill 3.1%, death 43.4% — nhỉnh hơn VDN (0.029) và QMIX (0.016) ở nhánh hard.
- Easy vs random: thắng 100%, kill 97.0%.
- Transfer random: thắng 100%, kill 92.7%.

## Chưa tốt ở đâu
- Hard vs base vẫn thua 60%, kill 3.1% — gần như không gây sát thương.
- Easy policy vs base: thua 100%, kill 1.0%, death 91.5%, 224 bước.
- Hard vs random: kill 83.9% nhưng 500 bước — dứt điểm chậm.
- S_B 0.284, thấp hơn nhiều so với MAPPO (0.47–0.88).

## Nguyên nhân khả dĩ
- QTRAN không base-init: factorisation loss không hội tụ trong 55 phút; Q_tot yếu, policy chủ yếu học né tránh.
- Hard nhỉnh hơn VDN/QMIX nhờ loss phụ, nhưng easy vẫn sụp (kill 1% vs base).
- Không có đối thủ mạnh trong training nên tín hiệu combat thưa.

## Đề xuất
1. `vdn_rand_qtran_ehp02` — QTRAN + `ENEMY_HP_SHAPING=0.2`: bổ sung tín hiệu sát thương dày, kiểm tra loss QTRAN có hưởng lợi như MAPPO.

### qmix_scale81_ehp02 — QMIX reward x81 + enemy-HP shaping 0.2

family: value-based · algorithm: QMIX  
protocol: valid (baseline-free training)  
opponent: random  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-qmix-scale81-ehp02` · version: v1  
pulled: 12:49 01/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 81.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.2, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "random", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qmix", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0588 · S_B(easy→hard policy) = 0.2829

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 18.89 | 2.84 | 6.65 | 500 |
| easy_to_easy | base_policy | 20 | 15 | 30 | 55 | 0.49 | 15.68 | 0.03 | 495 |
| hard_to_hard | random | 50 | 0 | 4 | 96 | 0.00 | 14.57 | 0.00 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 8 | 92 | 0.00 | 73.16 | 0.00 | 445 |
| easy_to_hard | random | 50 | 98 | 0 | 2 | 18.96 | 1.95 | 9.72 | 500 |
| easy_to_hard | base_policy | 50 | 10 | 32 | 58 | 0.32 | 25.46 | 0.01 | 449 |

# vdn_qmix_scale81_ehp02 — QMIX ×81 + enemy-HP shaping 0.2 (valid)

Config: `VALUE_ALGO=qmix`, `REWARD_SCALE=81`, `ENEMY_HP_SHAPING=0.2`, `BASE_MIX_PROB=0`. S_B = **0.283** (hard 0.059 / easy 0.283).

## Tốt ở đâu
- Easy policy tốt hơn hẳn bản gốc: transfer vs base win 10%, kill 0.32%, death 25.5%; easy vs random 100% win; transfer vs random 98% win, kill 19.0%.
- Shaping có tác dụng ở setting easy → S_B easy 0.283 cao hơn 0.059 của hard.

## Chưa tốt ở đâu
- **Hard policy sụp hoàn toàn:** vs base thua 92%, death 73.2%, kill 0%; **vs random thua 96%, kill 0%** — tệ hơn cả `vdn_rand` (thắng 100% vs random).
- S_B hard 0.059, S_B tổng 0.283 — thấp hơn `qmix_scale81` 0.433.

## Nguyên nhân khả dĩ
- Enemy-HP shaping 0.2 kết hợp reward scale 81 tạo tín hiệu phụ rất lớn → hard training phân kỳ (kill 0, chết nhiều, thậm chí thua random).
- Trong 4 biến thể quanh `qmix_scale81`, đây là biến thể tệ nhất: nopen 0.282, step005 0.395 (thoái hoá), ehp02 0.283 (hard sụp), gốc 0.433.
- Kết luận: `qmix_scale81` là **cực trị nhọn**; mọi shaping/penalty thêm vào đều phá cân bằng đã hội tụ.

## Đề xuất
- Không thêm biến thể shaping quanh QMIX ×81 nữa.
- Chờ kết quả nhóm đòn bẩy khác đã queue: `qmix_scale81_selfplay` (đối thủ mạnh hơn), `vdn_scale81_fast`/`vdn_fast` (cường độ cập nhật), `vdn_qmix_double_scale81` (Double-Q), `vdn_scale81_eps` (exploration chậm hơn).

### qmix_scale81_nopen — QMIX reward x81 + no attack penalty

family: value-based · algorithm: QMIX  
protocol: valid (baseline-free training)  
opponent: random  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-qmix-scale81-nopen` · version: v1  
pulled: 11:44 01/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 81.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": 0.0, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "random", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qmix", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.2771 · S_B(easy→hard policy) = 0.2816

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 42.59 | 0.86 | 49.29 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 52.59 | 80.80 | 0.65 | 412 |
| hard_to_hard | random | 50 | 46 | 50 | 4 | 1.04 | 0.15 | 7.00 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 50 | 50 | 2.17 | 25.04 | 0.09 | 499 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 31.83 | 1.14 | 28.02 | 500 |
| easy_to_hard | base_policy | 50 | 14 | 20 | 66 | 23.01 | 33.38 | 0.69 | 484 |

# vdn_qmix_scale81_nopen — QMIX ×81, bỏ attack penalty (valid)

Config: `VALUE_ALGO=qmix`, `REWARD_SCALE=81`, `ATTACK_PENALTY=0`, `BASE_MIX_PROB=0`. S_B = **0.282** (hard 0.282 / easy 0.282).

## Tốt ở đâu
- Easy/transfer vs random tuyệt đối: 100% win, kill 42.6% / 31.8%, death <1.2%.
- Easy vs base cải thiện rõ: kill 23.0% (so với 0.27% của `qmix_scale81`), win 14% — chứng tỏ bỏ phạt đánh giúp policy easy dám giao chiến.
- Transfer random 100% win.

## Chưa tốt ở đâu
- Hard vs base: **0% win**, draw 50%, thua 50%, kill 2.2%, death 25.0% → S_B 0.282 (thấp hơn 0.433 của `qmix_scale81`).
- **Hard vs random tệ đi hẳn:** chỉ 46% win, **draw 50%**, kill 1.0% (bản có phạt đánh: 100% win). Policy học đứng yên cả trận.
- So với `qmix_scale81`: bỏ phạt đánh đổi 8% win lấy 50% draw, death hard tăng 4.8% → 25%.

## Nguyên nhân khả dĩ
- Với QMIX + reward ×81, `ATTACK_PENALTY=-0.02` **có lợi**: nó tạo gradient âm khi đánh vô ích, đẩy policy kết thúc trận nhanh hơn; bỏ nó khiến policy trôi về trạng thái “không làm gì” (draw 50% cả với random).
- Kill vẫn ~1–2%: thiếu tín hiệu thưởng cho sát thương, trong khi QMIX monotonic khó hình thành focus-fire ở 81 agent.
- Bản thân draw không bị phạt: hòa sau 500 bước không khác gì thắng trong TD target ngắn hạn nếu không có step cost.

## Đề xuất (đã queue)
- `qmix_scale81_step005` (đang chạy) — phạt bước để phá draw.
- `qmix_scale81_ehp02` — thêm enemy-HP shaping 0.2 để có thưởng dày cho sát thương (đòn bẩy từng giúp VDN: 0.029 → 0.293).

### qmix_heur — QMIX vs scripted heuristic bot

family: value-based · algorithm: QMIX  
protocol: valid (baseline-free training)  
opponent: heuristic  
account: TrgDinKai · kernel: `trgdinkai/value-qmix-heur` · version: v1  
pulled: 09:09 07/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qmix", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.2786 · S_B(easy→hard policy) = 0.1439

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 7.84 | 0.19 | 42.33 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 5 | 95 | 0.49 | 60.06 | 0.01 | 500 |
| hard_to_hard | random | 50 | 96 | 2 | 2 | 7.70 | 0.37 | 20.80 | 500 |
| hard_to_hard | base_policy | 50 | 4 | 44 | 52 | 0.81 | 30.17 | 0.03 | 425 |
| easy_to_hard | random | 50 | 94 | 6 | 0 | 8.77 | 0.02 | 355.00 | 500 |
| easy_to_hard | base_policy | 50 | 2 | 16 | 82 | 0.22 | 36.30 | 0.01 | 458 |

*Chờ Claude phân tích (analysis queue).*

### qplex_rand_focus05 — QPLEX + focus-fire shaping 0.5, random opponent (valid protocol)

family: value-based · algorithm: QPLEX  
protocol: valid (baseline-free training)  
opponent: random  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-qplex-rand-focus05` · version: v1  
pulled: 06:11 01/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.5, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qplex", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0226 · S_B(easy→hard policy) = 0.2767

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 70 | 5 | 25 | 6.11 | 4.38 | 1.39 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 15 | 85 | 0.00 | 59.94 | 0.00 | 356 |
| hard_to_hard | random | 50 | 44 | 20 | 36 | 4.47 | 4.47 | 1.00 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 2 | 98 | 0.44 | 85.85 | 0.01 | 266 |
| easy_to_hard | random | 50 | 48 | 42 | 10 | 3.48 | 1.53 | 2.27 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 50 | 50 | 0.00 | 23.28 | 0.00 | 470 |

# vdn_rand_qplex_focus05 — QPLEX + focus-fire shaping 0.5 (valid)

Config: `VALUE_ALGO=qplex`, `FOCUS_SHAPING=0.5`, `BASE_MIX_PROB=0`. S_B = **0.277** (hard 0.023 / easy 0.277).

## Tốt ở đâu
- Easy→hard vs base: draw 50%, death 23.3% — sống sót tốt.
- Easy vs random: thắng 70%.

## Chưa tốt ở đâu
- Hard vs base: **thua 98%**, kill **0.44%**, death 85.9%, 266 bước.
- Easy vs base: thua 85%, kill 0%, death 59.9%.
- Easy→hard vs base: draw 50%, thua 50%, kill **0%**.
- Random rows: hard chỉ thắng 44% vs random, kill 4.5%.
- S_B 0.277 chủ yếu nhờ draw; kill gần 0.

## Nguyên nhân khả dĩ
- QPLEX + focus cũng rơi vào draw equilibrium; focus shaping không tạo được hành vi dứt điểm vì Q-value phẳng.
- Kill trước base 0–0.4%: policy gần như không giao chiến.
- Xác nhận QPLEX không khả thi với mọi shaping đã thử.

## Đề xuất
- Loại QPLEX hoàn toàn; không queue thêm.

### mappo_rand_ehp02_step01 — Enemy-HP shaping 0.2 + step reward -0.01

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: random  
account: linhkhanhtruong · kernel: `linhkhanhtruong/policy-mappo-rand-ehp02-step01` · version: v1  
pulled: 01:45 01/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.01, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.2, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "random", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0497 · S_B(easy→hard policy) = 0.2751

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.12 | 810.00 | 37 |
| easy_to_easy | base_policy | 20 | 50 | 5 | 45 | 90.49 | 88.58 | 1.02 | 229 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.05 | 2025.00 | 44 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 49.60 | 99.90 | 0.50 | 80 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.02 | 4050.00 | 53 |
| easy_to_hard | base_policy | 50 | 24 | 0 | 76 | 76.74 | 93.63 | 0.82 | 145 |

# mappo_rand_ehp02_step01 — enemy-HP 0.2 + step -0.01 (valid)

Config: `BASE_MIX_PROB=0`, `ENEMY_HP_SHAPING=0.2`, `STEP_REWARD=-0.01`. S_B = **0.275** (hard 0.050 / easy 0.275).

## Tốt ở đâu
- Hard/easy vs random: 100% thắng, kill 100%.
- Easy vs base trên easy: thắng 50%, kill 90.5%.
- Easy→hard vs base: thắng 24%, kill 76.7% (so với 0% của ehp02 thuần).

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 49.6%, death **99.9%**, chỉ 80 bước.
- Easy→hard death 93.6%.
- S_B hard 0.050 — sụp so với `ehp02` thuần (0.880).

## Nguyên nhân khả dĩ
- Ehp02 vốn đã tăng aggression mạnh; step penalty -0.01 cộng thêm áp lực thời gian → policy lao vào chết ngay (death ~94–100%).
- Easy được cải thiện nhẹ (từ 0 lên 0.275) nhưng hard mất gần 0.83 S_B.
- Tiếp tục xác nhận: **các shaping/penalty mạnh không nên stack**; ehp02 và step penalty chỉ hiệu quả khi dùng riêng với cơ chế phù hợp (step hợp với self-play).

## Đề xuất
- Không queue thêm tổ hợp ehp + step. `ehp02` thuần vẫn là hard tốt nhất (0.880); step penalty thuần + self-play là tổng thể tốt nhất (0.909).

### qplex_geo_full — QPLEX + geometry guidance + engagement replay + survivor/outcome rewards

family: value-based · algorithm: QPLEX  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-qplex-geo-full` · version: v1  
pulled: 08:41 08/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qplex", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": true, "SURVIVOR_TRADE_WEIGHT": 2.0, "OUTCOME_BONUS": 0.6}`  
training: 55.1 min  
S_B(hard policy) = 0.2650 · S_B(easy→hard policy) = 0.1034

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 19.69 | 0.25 | 79.75 | 500 |
| easy_to_easy | base_policy | 20 | 5 | 0 | 95 | 17.10 | 42.59 | 0.40 | 500 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 8.49 | 0.10 | 86.00 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 42 | 58 | 0.00 | 3.04 | 0.00 | 500 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 30.91 | 0.10 | 313.00 | 500 |
| easy_to_hard | base_policy | 50 | 4 | 0 | 96 | 9.38 | 38.02 | 0.25 | 500 |

# vdn_qplex_geo_full — QPLEX + guidance + replay + shaping (valid)

Config: `VALUE_ALGO=qplex`, `OPPONENT_MODE=heuristic13_curriculum`, `GEO_IMIT_WEIGHT=0.2`, `GEO_RANK_WEIGHT=0.8`, `ENGAGEMENT_REPLAY=True`, `SURVIVOR_TRADE_WEIGHT=2.0`, `OUTCOME_BONUS=0.6`. S_B = **0.265** (hard 0.265 / transfer 0.080).

## Kết quả
- Hard vs base: win 0%, **draw 42%**, thua 58%, **kill 0.0%**, death 3.0%, 500 bước → 0.265.
- Easy vs base: thua 95%, kill 17.1%, death 42.6% → 0.105.
- Transfer vs base: thua 96%, kill 9.4%, death 38.0% → **0.080**.
- Vs random: 100% thắng, kill 8–31%, 500 bước.

## Đánh giá
| QPLEX | S_B hard | kill | death |
|---|---:|---:|---:|
| vdn_qplex_heur13 (không teacher) | 0.144 | 0.2% | 60.7% |
| **vdn_qplex_geo_full** | **0.265** | 0.0% | 3.0% |
| vdn_qplex_combat (preset + random) | 0.443 | 0.0% | ~1% |

- Cải thiện so với bản không teacher nhưng vẫn **hoà là chính** (draw 42%, 0 kill trước base).
- Transfer sụp (0.080): thua 96%, chết 38%.
- Cùng bản "full" với VDN (0.357) và QMIX (0.288) — cả ba đều quanh 0.26–0.36, xác nhận **bản full không hợp với codebase của ta**.

## Kết luận
- QPLEX + geometry full thấp hơn cả QPLEX + combat preset (0.443).
- Nhánh value-based: chỉ **VDN + imitation/ranking thuần** là đột phá (0.939); các mixer còn lại cần cấu hình tối giản riêng, chưa thử.

### vdn_league_steppen — VDN league + step reward -0.005

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: league  
account: Viettran12 · kernel: `viettran12/value-vdn-league-steppen` · version: v1  
pulled: 05:38 30/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.005, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "league", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.2591 · S_B(easy→hard policy) = 0.0628

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 95 | 5 | 0 | 12.72 | 5.86 | 2.17 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 6.91 | 100.00 | 0.07 | 116 |
| hard_to_hard | random | 50 | 60 | 8 | 32 | 4.00 | 2.96 | 1.35 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 44 | 56 | 0.77 | 17.68 | 0.04 | 500 |
| easy_to_hard | random | 50 | 72 | 4 | 24 | 13.95 | 7.68 | 1.82 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 10 | 90 | 3.16 | 80.32 | 0.04 | 196 |

# vdn_league_steppen — VDN league + step penalty -0.005 (valid)

Config: `VALUE_ALGO=vdn`, `OPPONENT_MODE=league`, `STEP_REWARD=-0.005`, `BASE_MIX_PROB=0`. S_B = **0.259** (hard 0.259 / easy 0.063).

## Tốt ở đâu
- Hard vs base: draw 44%, death giảm còn 17.7% (so với 29.5% khi không phạt step).
- Hard vs random: thắng 60% (trước đó 0%) — step penalty có tác dụng buộc giao chiến nhẹ.

## Chưa tốt ở đâu
- Hard vs base vẫn **thua 56%, kill 0.77%**, 500 bước — draw equilibrium chưa bị phá.
- Hard vs random kill chỉ 4.0%, thua 32% (trước đó thua 48%, draw 52%) — chuyển từ draw sang thua.
- Easy vs base thua 100%, death 100%; easy S_B 0.063 (giảm so với 0.082).
- S_B hard 0.259 gần như không đổi (0.247 → 0.259).

## Nguyên nhân khả dĩ
- Step penalty -0.005 quá nhỏ để phá draw equilibrium trước base; chỉ đủ làm policy bớt draw trước random nhưng không tạo được kill.
- VDN Q-learning với league vẫn hội tụ về hành vi thụ động; phạt thời gian không giải quyết được thiếu tín hiệu combat.
- Tăng mạnh step penalty có thể gây thêm bất ổn (như các shaping khác).

## Đề xuất
- Không queue thêm VDN league/step. Kết luận: league không phù hợp với VDN trong protocol baseline-free; VDN tốt nhất vẫn là random opponent + default shaping.

### qmix_rand_nopen_step01 — QMIX + no attack penalty + step reward -0.01

family: value-based · algorithm: QMIX  
protocol: valid (baseline-free training)  
opponent: random  
account: phongnguyen0301 · kernel: `phongnguyen0301/value-qmix-rand-nopen-step01` · version: v1  
pulled: 08:30 02/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.01, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": 0.0, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "random", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qmix", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0002 · S_B(easy→hard policy) = 0.2549

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 96.30 | 0.43 | 222.86 | 499 |
| easy_to_easy | base_policy | 20 | 5 | 0 | 95 | 14.14 | 83.58 | 0.17 | 263 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 98.44 | 11.16 | 8.82 | 379 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 0.17 | 100.00 | 0.00 | 42 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 95.56 | 0.74 | 129.00 | 492 |
| easy_to_hard | base_policy | 50 | 10 | 28 | 62 | 7.73 | 44.81 | 0.17 | 374 |

# vdn_rand_qmix_nopen_step01 — QMIX, random, bỏ phạt đánh + step −0.01 (valid)

Config: `VALUE_ALGO=qmix`, `ATTACK_PENALTY=0`, `STEP_REWARD=-0.01`, đối thủ random. S_B = **0.255** (hard ≈0.0 / easy 0.255).

## Kết quả
- Hard vs base: **thua 100%**, kill 0.17%, death 100%, chỉ **42 bước** — policy lao vào chết ngay.
- Easy (transfer) vs base: thắng 10%, draw 28%, kill 7.7%, death 44.8% → 0.255.
- Vs random: 100% win (hard kill 98.4%; chain dài 378–499 bước).

## Nguyên nhân
- Bỏ attack penalty + phạt step mạnh trên QMIX tạo policy “xông lên” trước đối thủ mạnh, nhưng không có phối hợp giữ quân: chết 100% trong 42 bước khi gặp base.
- Trước random (không phối hợp) thì vẫn thắng tuyệt đối — đúng dấu hiệu overfit vào đối thủ yếu.
- Cùng họ với `vdn_fast`/`qmix_fast`/`vdn_qmix_double_scale81`: các thay đổi quanh QMIX/VDN đều hoặc thoái hoá, hoặc aggressive-suicidal.

## Kết luận
- Nhánh value-based khép lại: `qmix_scale81` 0.433 là tốt nhất; không còn biến thể nào vượt.
- Toàn bộ cải thiện mạnh trong ngày đến từ actor-critic + combat preset (MAPPO rand_combat 0.940) và MADDPG-combat của thành viên (0.93–0.97).

### qmix_rand — QMIX, random opponent (valid protocol)

family: value-based · algorithm: QMIX  
protocol: valid (baseline-free training)  
opponent: random  
account: Viettran12 · kernel: `viettran12/value-qmix-rand-qmix` · version: v1  
pulled: 00:16 30/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qmix", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0161 · S_B(easy→hard policy) = 0.2521

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 45 | 55 | 0 | 1.17 | 0.12 | 9.50 | 500 |
| easy_to_easy | base_policy | 20 | 5 | 30 | 65 | 0.19 | 8.70 | 0.02 | 484 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 99.51 | 2.57 | 38.75 | 335 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 8.54 | 92.42 | 0.09 | 270 |
| easy_to_hard | random | 50 | 90 | 10 | 0 | 3.53 | 0.17 | 20.43 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 40 | 60 | 0.12 | 8.05 | 0.02 | 495 |

# vdn_rand_qmix — QMIX, random opponent (valid)

Config: `VALUE_ALGO=qmix`, `BASE_MIX_PROB=0`. S_B = **0.252** (hard 0.016 / easy 0.252).

## Tốt ở đâu
- Hard vs random: thắng 100%, kill 99.5%, death 2.6%.
- Transfer random: thắng 90%, death 0.2%.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 8.5%, death 92.4%, 270 bước.
- Easy policy vs base: thua 100%, kill 0.1%, draw 40% — policy gần như không giao chiến.
- Easy vs random: chỉ thắng 45%, draw 55%, kill 1.2%, 500 bước.
- S_B 0.252 — thấp hơn MAPPO rất nhiều (0.47–0.88), nhỉnh hơn VDN (0.029).

## Nguyên nhân khả dĩ
- QMIX không base-init: mixer + hypernetwork cần nhiều dữ liệu; random opponent không tạo áp lực đủ để Q-value học combat.
- Easy policy đặc biệt thụ động (kill 1.2% vs random) — dấu hiệu Q_tot phẳng ở setting easy.
- Hard policy học được cách diệt random nhưng không chuyển sang base.

## Đề xuất
1. `vdn_rand_qmix_ehp02` — QMIX + `ENEMY_HP_SHAPING=0.2`: enemy-HP shaping đã đưa MAPPO lên 0.88; kiểm tra QMIX có hưởng lợi.
2. `vdn_rand_qmix_nopen` — QMIX + `ATTACK_PENALTY=0`: bỏ attack penalty để tăng aggression (MAPPO tăng 0.47→0.70).

### mappo_rand_focus05_nopen — Random opponent + focus-fire shaping 0.5 + no attack penalty

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: random  
account: truongdinhduc06 · kernel: `truongdinhduc06/policy-mappo-rand-focus05-nopen` · version: v1  
pulled: 01:35 30/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.5, "ATTACK_PENALTY": 0.0, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.2510 · S_B(easy→hard policy) = 0.0725

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.06 | 1620.00 | 48 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 60.56 | 100.00 | 0.61 | 35 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.20 | 506.25 | 38 |
| hard_to_hard | base_policy | 50 | 20 | 2 | 78 | 80.40 | 97.38 | 0.83 | 107 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.12 | 810.00 | 50 |
| easy_to_hard | base_policy | 50 | 2 | 0 | 98 | 56.15 | 99.60 | 0.56 | 106 |

# mappo_rand_focus05_nopen — focus-fire 0.5 + no attack penalty (valid)

Config: `BASE_MIX_PROB=0`, `FOCUS_SHAPING=0.5`, `ATTACK_PENALTY=0`. S_B = **0.251** (hard 0.251 / easy 0.073).

## Tốt ở đâu
- Hard/easy vs random: thắng 100%, kill 100%, 38–50 bước.
- Transfer random: 100% thắng, kill 100%.

## Chưa tốt ở đâu
- Hard vs base: chỉ thắng 20%, death **97.4%**, kill 80.4%, 107 bước.
- Easy policy sụp: easy vs base thua 100%, death 100%, chỉ 35 bước; easy→hard vs base thắng 2%, death 99.6%.
- S_B 0.251 — tệ hơn hẳn từng thành phần riêng:
  - `mappo_rand_focus05`: 0.705
  - `mappo_rand_nopen`: 0.695

## Nguyên nhân khả dĩ
- Tương tác tiêu cực: focus shaping thưởng lao vào mục tiêu yếu, còn bỏ attack penalty thưởng tấn công không do dự → cộng lại thành hành vi tự sát, death ~100%.
- Không còn cơ chế nào khuyến khích giữ quân; base trừng phạt ngay.
- Kết quả xác nhận không nên stack các shaping “aggressive” với nhau.

## Đề xuất
- Không queue thêm tổ hợp focus + nopen. Nếu muốn thử focus, giữ `ATTACK_PENALTY=-0.02` và giảm hệ số (`mappo_rand_focus02` đang pending).

### vdn_heur13c — VDN vs v13 curriculum

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: phongnguyen0301 · kernel: `phongnguyen0301/value-vdn-heur13c` · version: v1  
pulled: 23:45 07/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.2498 · S_B(easy→hard policy) = 0.1450

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 30 | 20 | 50 | 1.79 | 2.84 | 0.63 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 5 | 95 | 4.57 | 71.17 | 0.06 | 398 |
| hard_to_hard | random | 50 | 96 | 4 | 0 | 5.68 | 0.02 | 230.00 | 500 |
| hard_to_hard | base_policy | 50 | 4 | 34 | 62 | 2.37 | 20.59 | 0.12 | 500 |
| easy_to_hard | random | 50 | 42 | 36 | 22 | 2.57 | 1.80 | 1.42 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 20 | 80 | 1.56 | 36.59 | 0.04 | 465 |

# vdn_heur13c — VDN vs v13 curriculum (valid)

Config: `VALUE_ALGO=vdn`, `OPPONENT_MODE=heuristic13_curriculum` (v13 15/35/65% + Random), shaping mặc định. S_B = **0.250** (hard 0.250 / easy 0.031).

## Kết quả
- Hard vs base: win 4%, **draw 34%**, thua 62%, kill 2.4%, death 20.6%, 500 bước → 0.250.
- Easy vs base: thua 95%, kill 4.6%, death 71.2% → 0.031.
- Transfer vs base: thua 80%, kill 1.6%, death 36.6% → 0.107.
- Vs random: hard thắng 96%, nhưng easy chỉ 30% và transfer 42%.

## Đánh giá
- Curriculum giúp hơn v13 thuần (`vdn_heur13` 0.071) nhưng vẫn chỉ ở mức hoà — draw 34% ở hard, kill 2.4%.
- Trước random lại **yếu đi rõ rệt** ở easy (30% thắng) và transfer (42%) — policy bị kéo lệch về lối chơi ứng phó heuristic.
- Xếp hạng VDN: random+combat 0.434 > **v13 curriculum 0.250** > v1 heuristic 0.245 > v13 thuần 0.071 > v2 heuristic 0.108.

## Kết luận
- Với VDN, curriculum không tạo ra bước nhảy như với MAPPO (0.830/0.956) — value-based vẫn thiếu tín hiệu học.
- Kỳ vọng còn lại cho nhánh value nằm ở vòng `*_geo_*` (teacher imitation/ranking + engagement replay), đang chờ slot.

### vdn_league_default — VDN vs league of own snapshots

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: league  
account: TrgDinKai · kernel: `trgdinkai/value-vdn-league-default` · version: v1  
pulled: 04:33 30/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "league", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.2465 · S_B(easy→hard policy) = 0.0820

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 26.85 | 3.27 | 8.21 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 20.49 | 100.00 | 0.20 | 78 |
| hard_to_hard | random | 50 | 0 | 52 | 48 | 0.00 | 1.51 | 0.00 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 44 | 56 | 0.00 | 29.46 | 0.00 | 490 |
| easy_to_hard | random | 50 | 90 | 4 | 6 | 21.46 | 3.26 | 6.58 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 12 | 88 | 14.64 | 80.59 | 0.18 | 200 |

# vdn_league_default — VDN vs league of snapshots (valid)

Config: `VALUE_ALGO=vdn`, `OPPONENT_MODE=league`, `RANDOM_MIX=0.2`, `BASE_MIX_PROB=0`. S_B = **0.247** (hard 0.247 / easy 0.082).

## Tốt ở đâu
- Easy vs random: thắng 100% (kill 26.9%).
- Transfer random: thắng 90%, kill 21.5%.
- S_B 0.247 cao hơn VDN random (0.029) nhờ draw nhiều.

## Chưa tốt ở đâu
- Hard vs base: **draw 44%, thua 56%, kill 0%**, death 29.5%, 490 bước.
- Hard vs random: **draw 52%, thua 48%, kill 0%**.
- Easy vs base: thua 100%, kill 20.5%, death 100%.
- Easy→hard vs base: thua 88%, kill 14.6%, death 80.6% → S_B 0.082.

## Nguyên nhân khả dĩ
- VDN league học **né tránh**: kill 0% ở hard, draw cao → S_B 0.247 chủ yếu từ draw, không phải thắng.
- League (snapshot cũ + random) không tạo được tín hiệu combat ổn định; Q-learning với ε-greedy hội tụ về hành vi an toàn/thụ động.
- Tương tự hiện tượng draw-equilibrium của IPPO self-play.

## Đề xuất
1. `vdn_league_steppen` — VDN league + `STEP_REWARD=-0.005`: phạt kéo dài trận để phá draw equilibrium, buộc policy giao chiến.

### vdn_heur — VDN vs scripted heuristic bot

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic  
account: Viettran12 · kernel: `viettran12/value-vdn-heur` · version: v1  
pulled: 04:48 07/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.2455 · S_B(easy→hard policy) = 0.1913

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 10.06 | 0.06 | 163.00 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 10 | 90 | 3.09 | 21.11 | 0.15 | 461 |
| hard_to_hard | random | 50 | 98 | 2 | 0 | 5.65 | 0.07 | 76.33 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 40 | 60 | 1.06 | 15.60 | 0.07 | 490 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 8.59 | 0.30 | 29.00 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 26 | 74 | 2.10 | 14.79 | 0.14 | 491 |

*Chờ Claude phân tích (analysis queue).*

### qmix_double_scale81 — QMIX reward x81 + Double-Q

family: value-based · algorithm: QMIX  
protocol: valid (baseline-free training)  
opponent: random  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-qmix-double-scale81` · version: v1  
pulled: 20:28 01/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 81.0, "DOUBLE_Q": true, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "random", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qmix", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0000 · S_B(easy→hard policy) = 0.2400

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 0 | 40 | 60 | 0.00 | 1.36 | 0.00 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 30 | 70 | 0.00 | 26.98 | 0.00 | 428 |
| hard_to_hard | random | 50 | 0 | 18 | 82 | 0.10 | 5.48 | 0.02 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 0.00 | 99.95 | 0.00 | 82 |
| easy_to_hard | random | 50 | 0 | 30 | 70 | 0.00 | 2.99 | 0.00 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 40 | 60 | 0.00 | 19.95 | 0.00 | 453 |

# vdn_qmix_double_scale81 — QMIX ×81 + Double-Q (valid)

Config: `VALUE_ALGO=qmix`, `REWARD_SCALE=81`, `DOUBLE_Q=True`, `BASE_MIX_PROB=0`. S_B = **0.240** (hard 0.000 / easy 0.240).

## Kết quả
- **Hard policy sụp:** vs base thua 100%, death 99.95%, kill 0%, chỉ 82 bước; **vs random thua 82%**, kill 0.1% — policy thoái hoá “không đánh”.
- Easy policy cũng yếu: vs random **thua 60%**, kill 0; transfer vs base draw 40%, thua 60%, kill 0.
- S_B 0.240 chỉ còn nhờ draw ở dòng easy; S_B hard ≈ 0.00005.

## Nguyên nhân khả dĩ
- `qmix_scale81` (0.433) vốn là cực trị nhọn; thêm Double-Q đẩy Q-target vượt ngưỡng ổn định → Q bão hoà, argmax sụp về action cố định (không đánh).
- Cùng dấu hiệu với `qmix_scale81_step005` và `qmix_scale81_fast` (kill 0, draw cao): mọi thay đổi quanh cấu hình QMIX ×81 đều dẫn tới policy “đứng yên”.
- Ngược lại, VDN ×81 + Double-Q (`vdn_double_scale81`) lại rất hung hãn vs random (kill 82%) nhưng chết 100% vs base — hai họ phản ứng trái ngược với cùng một thay đổi.

## Kết luận
- Nhánh value-based hoàn tất: **QMIX ×81 = 0.433** vẫn là tốt nhất; Double-Q không giúp.
- Bất ngờ lớn nhất: notebook MADDPG-combat của thành viên đạt **0.607** — vượt toàn bộ nhánh value-based nhờ CombatActor + reward chiến đấu dày; nên ưu tiên khai thác hướng đó khi có quota.

### qmix_rand_ehp02 — QMIX, random opponent + enemy-HP shaping 0.2

family: value-based · algorithm: QMIX  
protocol: valid (baseline-free training)  
opponent: random  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-qmix-rand-ehp02` · version: v1  
pulled: 06:33 01/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.2, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qmix", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.2372 · S_B(easy→hard policy) = 0.0275

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 5 | 10 | 85 | 2.04 | 9.26 | 0.22 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 0.00 | 100.00 | 0.00 | 80 |
| hard_to_hard | random | 50 | 0 | 30 | 70 | 0.00 | 3.14 | 0.00 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 36 | 64 | 0.00 | 6.79 | 0.00 | 500 |
| easy_to_hard | random | 50 | 6 | 32 | 62 | 1.80 | 4.20 | 0.43 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 4 | 96 | 0.25 | 88.79 | 0.00 | 178 |

# vdn_rand_qmix_ehp02 — QMIX + enemy-HP shaping 0.2 (valid)

Config: `VALUE_ALGO=qmix`, `ENEMY_HP_SHAPING=0.2`, `BASE_MIX_PROB=0`. S_B = **0.237** (hard 0.237 / easy 0.027).

## Tốt ở đâu
- Hard vs base: draw 36%, death chỉ 6.8% — sống sót tốt.
- Hard vs random: draw 30%, death 3.1%.

## Chưa tốt ở đâu
- **Kill 0%** ở mọi cặp hard (base, random, transfer).
- Hard vs random **thua 70%**, win 0%.
- Easy vs random chỉ thắng 5%, thua 85%, kill 2.0%.
- Easy vs base thua 100%, death 100%.
- S_B 0.237 chủ yếu nhờ draw; không có combat thực sự.

## Nguyên nhân khả dĩ
- QMIX + ehp02 học hành vi **né tránh hoàn toàn**: kill 0%, draw cao, death thấp.
- Mixer QMIX không hội tụ; enemy-HP shaping không đủ tạo tín hiệu tấn công cho value-based.
- Khác MAPPO: ehp02 đưa MAPPO lên 0.880 hard; QMIX chỉ 0.237 và kill 0.

## Đề xuất
- Loại QMIX khỏi hướng shaping. Value-based không cạnh tranh trong protocol baseline-free.

### vdn_scale81_fast — VDN reward x81 + high-intensity updates

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: random  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-vdn-scale81-fast` · version: v1  
pulled: 16:58 01/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 81.0, "DOUBLE_Q": false, "VDN_LR": 0.0005, "VDN_BATCH": 32, "VDN_TRAIN_EVERY": 1, "VDN_WARMUP": 256, "VDN_REPLAY": 2000, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "random", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.2320 · S_B(easy→hard policy) = 0.2213

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 16.79 | 0.93 | 18.13 | 500 |
| easy_to_easy | base_policy | 20 | 5 | 10 | 85 | 0.68 | 24.20 | 0.03 | 450 |
| hard_to_hard | random | 50 | 50 | 12 | 38 | 3.16 | 2.72 | 1.16 | 500 |
| hard_to_hard | base_policy | 50 | 2 | 36 | 62 | 0.07 | 28.02 | 0.00 | 438 |
| easy_to_hard | random | 50 | 98 | 2 | 0 | 11.83 | 1.06 | 11.14 | 500 |
| easy_to_hard | base_policy | 50 | 4 | 30 | 66 | 1.06 | 31.73 | 0.03 | 432 |

# vdn_scale81_fast — VDN ×81 + cường độ cao (valid)

Config: `VALUE_ALGO=vdn`, `REWARD_SCALE=81`, `VDN_LR=5e-4`, `VDN_BATCH=32`, `VDN_TRAIN_EVERY=1`, `VDN_WARMUP=256`, `VDN_REPLAY=2000`, `BASE_MIX_PROB=0`. S_B = **0.232** (hard 0.232 / easy 0.221).

## Tốt ở đâu
- **Cân bằng nhất trong họ VDN:** hard 0.232 / easy 0.221 — lần đầu easy không sụp (so với `vdn_fast` easy 0.008, `vdn_scale81` easy 0.003).
- Easy vs random 100% (kill 16.8%); transfer vs random 98% (kill 11.8%).
- Hard vs base: win 2%, draw 36%, death 28% — có win lẻ, không còn thua trắng.

## Chưa tốt ở đâu
- S_B 0.232 vẫn thấp hơn `vdn_fast` (0.289, hard) và xa `qmix_scale81` (0.433).
- **Hard vs random kém bất thường:** chỉ win 50%, thua 38% (các cấu hình tốt đều 100%) → scale + fast đẩy policy lệch khỏi phân phối random.
- Kill vs base vẫn ~0.1–1%, draw 36–30%.

## Nguyên nhân khả dĩ
- Scale ×81 và fast cùng tăng tốc học nhưng theo hai hướng: scale làm gradient TD lớn, fast làm mỗi mẫu được học nhiều lần → policy hội tụ nhanh vào thế trận thận trọng, cân bằng hai setting nhưng đánh đổi khả năng áp đảo random.
- VDN vẫn là trần ~0.29 (hard) / 0.23 (cân bằng); QMIX ×81 vượt trội nhờ mixer.

## Đề xuất
- Không thêm biến thể VDN nữa.
- Chờ `qmix_scale81_fast` (đang chạy) — ứng viên cuối cùng có thể vượt 0.433.

### vdn_selfplay_default — VDN vs newest self-play snapshot

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: selfplay  
account: TrgDinKai · kernel: `trgdinkai/value-vdn-selfplay-default` · version: v1  
pulled: 12:35 30/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "selfplay", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.2199 · S_B(easy→hard policy) = 0.0031

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 85 | 5 | 10 | 14.38 | 7.78 | 1.85 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 0.00 | 100.00 | 0.00 | 62 |
| hard_to_hard | random | 50 | 0 | 72 | 28 | 0.00 | 0.54 | 0.00 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 34 | 66 | 0.00 | 16.07 | 0.00 | 476 |
| easy_to_hard | random | 50 | 68 | 6 | 26 | 9.70 | 7.19 | 1.35 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 0.64 | 97.51 | 0.01 | 189 |

# vdn_selfplay_default — VDN vs self-play snapshot (valid)

Config: `VALUE_ALGO=vdn`, `OPPONENT_MODE=selfplay`, `BASE_MIX_PROB=0`. S_B = **0.220** (hard 0.220 / easy 0.003).

## Tốt ở đâu
- Hard vs base: draw 34%, death chỉ 16.1% (thấp hơn nhiều run khác).
- Easy vs random: thắng 85%, kill 14.4%.
- Transfer random: thắng 68%, kill 9.7%.

## Chưa tốt ở đâu
- Hard vs base: thua 66%, **kill 0%**, 476 bước.
- Hard vs random: **draw 72%, thua 28%, kill 0%** — thụ động.
- Easy vs base: thua 100%, kill 0.6%, death 97.5%.
- Easy→hard vs base: thua 100%, kill 0.6% → S_B easy 0.003.
- S_B 0.220 chủ yếu nhờ draw ở hard, không phải thắng.

## Nguyên nhân khả dĩ
- VDN self-play hội tụ về né tránh: kill 0% ở hard, draw cao; Q-learning không có tín hiệu buộc giao chiến.
- Easy policy sụp khi gặp base (death 97.5%) — transfer kém như các run value-based khác.
- Self-play không giải quyết được điểm yếu cốt lõi của VDN trong protocol baseline-free.

## Đề xuất
- Không queue thêm VDN self-play. Kết luận: VDN tốt nhất vẫn là random opponent + default shaping (S_B 0.029) hoặc league (0.247), nhưng đều thấp; value-based khó cạnh tranh với MAPPO trong protocol này.

### maddpg_geo — MADDPG (discrete) + geometry imitation/ranking only (minimal)

family: policy-based · algorithm: MADDPG  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: phongnguyen0301 · kernel: `phongnguyen0301/policy-maddpg-geo` · version: v1  
pulled: 11:37 08/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "maddpg", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0}`  
training: 55.1 min  
S_B(hard policy) = 0.2157 · S_B(easy→hard policy) = 0.0131

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 70.68 | 3.58 | 19.74 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 6.17 | 100.00 | 0.06 | 36 |
| hard_to_hard | random | 50 | 36 | 18 | 46 | 1.60 | 2.96 | 0.54 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 34 | 66 | 0.00 | 20.27 | 0.00 | 453 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 75.38 | 3.33 | 22.61 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 12.37 | 99.28 | 0.12 | 141 |

# vdn_maddpg_geo — MADDPG (discrete) + geometry imitation/ranking (minimal) (valid)

Config: `VALUE_ALGO=maddpg`, v13 curriculum, `GEO_IMIT_WEIGHT=0.2`, `GEO_RANK_WEIGHT=0.8`, không replay/shaping. S_B = **0.216** (hard 0.216 / easy 0.062).

## Kết quả
- Hard vs base: win 0%, draw 34%, thua 66%, **kill 0.0%**, death 20.3%, 453 bước → 0.216.
- Easy vs base: **thua 100%**, death 100%, chỉ 36 bước → 0.062.
- Transfer vs base: thua 100%, kill 12.4%, death 99.3%, 141 bước → 0.048.
- Vs random: hard chỉ thắng 36% (!), easy/transfer 100%.

## Đánh giá
| MADDPG | S_B | ghi chú |
|---|---:|---|
| heuristic v13 thuần | 0.376 | hoà nuôi điểm |
| geo_full (replay + shaping) | 0.321 | hoà |
| **geo minimal** | **0.216** | hỏng, thua cả random ở hard |
| maddpg_heur (v1) | 0.459 | trần cũ |
| maddpg_combat_selfplay | 0.967 | self-play + preset |

- Minimal là bản **tệ nhất**: thua 100% trước base ở easy/transfer, và ở hard chỉ thắng random 36%.
- Aux loss imitation/ranking áp lên actor logits xung đột với critic joint-action của MADDPG — policy vừa không học được teacher vừa mất khả năng cũ.
- MADDPG chỉ mạnh khi dùng **combat preset + self-play** (0.967), không phải teacher.

## Kết luận
- Teacher không chuyển được sang MADDPG; giữ nguyên cấu hình `maddpg_combat_selfplay` làm đại diện MADDPG.
- Tổng kết value-based + teacher tối giản: **VDN 0.939 > QTRAN 0.930 ≫ QMIX 0.517 > QPLEX 0.398 > MADDPG 0.216**.

### mappo_rand_b3025 — Random opponent + easy 30 / hard 25 min

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: random  
account: Viettran12 · kernel: `viettran12/policy-mappo-rand-b3025` · version: v1  
pulled: 20:49 29/11/26  
config: `{"EASY_MINUTES": 30.0, "HARD_MINUTES": 25.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.2140 · S_B(easy→hard policy) = 0.0529

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.19 | 540.00 | 36 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 54.88 | 100.00 | 0.55 | 33 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.05 | 2025.00 | 38 |
| hard_to_hard | base_policy | 50 | 16 | 0 | 84 | 83.73 | 97.78 | 0.86 | 177 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.22 | 450.00 | 42 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 52.77 | 99.90 | 0.53 | 83 |

# mappo_rand_b3025 — random opponent + easy 30 / hard 25 (valid)

Config: `EASY_MINUTES=30`, `HARD_MINUTES=25`, `BASE_MIX_PROB=0`. S_B = **0.214** (hard 0.214 / easy 0.053).

## Tốt ở đâu
- Hard/easy vs random: thắng 100%, kill 100%, 36–41 bước.
- Transfer random: 100% thắng.

## Chưa tốt ở đâu
- Hard vs base: chỉ thắng 16%, kill 83.7%, death **97.8%**, 177 bước.
- Easy policy transfer sụp: easy→hard vs base thua 100%, kill 52.8%, death 99.9% → S_B easy 0.053.
- S_B 0.214, kém xa `mappo_rand` (25/30, S_B 0.472).

## Nguyên nhân khả dĩ
- Giảm hard từ 30 → 25 phút làm policy hard yếu trước base (death 97.8%).
- Tăng easy 25 → 30 không cải thiện transfer (easy policy vẫn chết 100% khi gặp base), vì random opponent không tạo áp lực đủ để học combat.
- Kết quả khớp với protocol cũ: 25/30 là phân bổ tốt nhất; bớt thời gian hard là hại.

## Đề xuất
- Không queue thêm biến thể budget. Giữ 25/30.

### vdn_scale81 — VDN with team reward x81 (sum scale)

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: random  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-vdn-scale81` · version: v1  
pulled: 10:32 01/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 81.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "random", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.2098 · S_B(easy→hard policy) = 0.0034

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 85 | 0 | 15 | 35.80 | 26.54 | 1.35 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 3.33 | 100.00 | 0.03 | 36 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 24.52 | 3.85 | 6.37 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 38 | 62 | 0.12 | 42.37 | 0.00 | 399 |
| easy_to_hard | random | 50 | 88 | 0 | 12 | 41.14 | 19.83 | 2.07 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 3.11 | 99.75 | 0.03 | 60 |

# vdn_scale81 — VDN reward ×81 (valid, random opponent)

Config: `VALUE_ALGO=vdn`, `REWARD_SCALE=81`, `BASE_MIX_PROB=0`, các knob khác mặc định. S_B = **0.210** (hard 0.210 / easy 0.003).

## Tốt ở đâu
- **Scale 81 có tác dụng rõ rệt:** S_B 0.210 so với `vdn_rand` 0.029 và `vdn_rand_nopen` 0.010 — tăng gần 7 lần. TD target lớn hơn giúp Q-value thoát khỏi vùng gần 0.
- Hard vs random: thắng 100%, kill 24.5%, death 3.85%.
- Hard vs base: **không chết nhiều** (death 42.4%), cầm cự được 399 bước.

## Chưa tốt ở đâu
- Hard vs base: **kill chỉ 0.12%**, draw **38%**, thua 62% → S_B 0.210.
- Easy policy sụp hoàn toàn: easy vs base thua 100%, kill 3.3%, death **100%**, chỉ 36 bước; easy→hard vs base death 99.75%, 60 bước → S_B easy 0.003.
- Vẫn kém xa mức tốt nhất hợp lệ của value-based: QMIX nopen 0.439.

## Nguyên nhân khả dĩ
- Scale chỉ sửa *độ lớn* tín hiệu, không sửa *hình dạng* reward: `ATTACK_PENALTY=-0.02` vẫn phạt mỗi lần đánh → policy hội tụ về chế độ **sống sót/kéo dài** (kill ~0, draw 38%) thay vì tiêu diệt.
- Easy policy (25 phút, map dễ) học được ít hơn hẳn và chuyển giao sang hard kém; bất đối xứng easy/hard thể hiện rõ ở đây.
- VDN giả định Q_tot = ΣQ_i; với 81 agent và reward thưa, phép cộng không tuyến tính hoá được tín hiệu → cần mixer (QMIX) chứ scale đơn thuần không đủ.

## Đề xuất (đã queue)
- `qmix_scale81_nopen` — ghép 2 đòn bẩy đã từng có tác dụng riêng: scale 81 (cho VDN) + bỏ attack penalty (cho QMIX 0.439).
- `vdn_scale81_step005` — thêm step reward −0.005 để phá chế độ draw 38%.

### coma_rand — COMA, random opponent (valid protocol)

family: policy-based · algorithm: COMA  
protocol: valid (baseline-free training)  
opponent: random  
account: truongdinhduc06 · kernel: `truongdinhduc06/policy-coma-rand` · version: v1  
pulled: 20:24 29/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "coma", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.0175 · S_B(easy→hard policy) = 0.2058

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 94.94 | 1.11 | 85.44 | 497 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 72.96 | 86.54 | 0.84 | 500 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 95.68 | 1.36 | 70.45 | 499 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 17.46 | 99.98 | 0.17 | 59 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 93.33 | 0.86 | 108.00 | 500 |
| easy_to_hard | base_policy | 50 | 14 | 2 | 84 | 63.70 | 77.90 | 0.82 | 500 |

# mappo_rand_coma — COMA, random opponent (valid)

Config: `CRITIC_MODE=coma`, `BASE_MIX_PROB=0`. S_B = **0.206** (hard 0.017 / easy 0.206).

## Tốt ở đâu
- Hard vs random: thắng 100%, kill 95.7%, death 1.4%.
- Easy vs random: thắng 100%, kill 94.9%.
- Transfer random: thắng 100%, kill 93.3%.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 17.5%, death **99.98%**, chỉ 59 bước — chết gần như ngay.
- Easy→hard vs base: thắng 14%, kill 63.7%, death 77.9% → S_B 0.206.
- Easy vs base trên easy: thua 100%, kill 73.0%, death 86.5%.
- Episode vs random kéo dài ~497–500 bước dù kill 93–96% — dứt điểm rất chậm.

## Nguyên nhân khả dĩ
- COMA không có base-init: counterfactual critic Q(s,a) cần nhiều dữ liệu; với random opponent tín hiệu yếu, advantage lệch → policy lao vào chết khi gặp base.
- Trước đây COMA + base-init đạt 0.97–0.98, nhưng base-init giờ bị cấm; bản thân COMA không tự hội tụ trong 55 phút.
- Episode 500 bước vs random cho thấy policy cũng không học được cách kết thúc trận.

## Đề xuất
- **Không queue thêm COMA** trong protocol baseline-free. Kết luận: COMA chỉ khả thi khi có base-init (không còn được phép), nên loại khỏi hướng chính.

### ippo_rand_nopen — IPPO (local critic) + random opponent + no attack penalty

family: policy-based · algorithm: IPPO  
protocol: valid (baseline-free training)  
opponent: random  
account: TrgDinKai · kernel: `trgdinkai/policy-ippo-rand-nopen` · version: v1  
pulled: 02:03 30/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": 0.0, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "local", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.1267 · S_B(easy→hard policy) = 0.2017

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.06 | 1620.00 | 45 |
| easy_to_easy | base_policy | 20 | 40 | 0 | 60 | 85.68 | 90.12 | 0.95 | 206 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 99.95 | 0.12 | 809.60 | 63 |
| hard_to_hard | base_policy | 50 | 8 | 0 | 92 | 60.00 | 97.28 | 0.62 | 205 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.98 | 0.10 | 1012.25 | 68 |
| easy_to_hard | base_policy | 50 | 14 | 2 | 84 | 77.65 | 96.00 | 0.81 | 257 |

# mappo_rand_ippo_nopen — IPPO (local critic) + no attack penalty (valid)

Config: `CRITIC_MODE=local`, `ATTACK_PENALTY=0`, `BASE_MIX_PROB=0`. S_B = **0.202** (hard 0.127 / easy 0.202).

## Tốt ở đâu
- Hard/easy vs random: thắng 100%, kill ~100%, 45–68 bước.
- Transfer random: 100% thắng.

## Chưa tốt ở đâu
- Hard vs base: chỉ thắng 8%, kill 60.0%, death **97.3%**, 205 bước.
- Easy→hard vs base: thắng 14%, kill 77.7%, death 96.0% → S_B 0.202.
- S_B 0.202, **thấp hơn** IPPO mặc định (`mappo_rand_ippo` = 0.349).

## Nguyên nhân khả dĩ
- Bỏ attack penalty giúp MAPPO (0.472→0.695) nhưng **hại IPPO**: local critic thiếu thông tin toàn cục, cộng thêm aggression không kiểm soát → policy lao vào chết (death 96–97%).
- IPPO không có cơ chế phối hợp toàn đội; khi tăng aggression, các agent chết rời rạc thay vì áp đảo.
- Tương tác thuật toán–shaping rõ rệt: cùng một thay đổi reward có thể tốt cho central critic nhưng xấu cho local critic.

## Đề xuất
- Không queue thêm IPPO + shaping aggression. IPPO không phải hướng chính trong protocol baseline-free; nếu cần, chỉ giữ IPPO mặc định để so sánh.

### mappo_rand_dead05 — Random opponent + death penalty -0.5

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: random  
account: Viettran12 · kernel: `viettran12/policy-mappo-rand-dead05` · version: v1  
pulled: 17:26 29/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -0.5, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.0420 · S_B(easy→hard policy) = 0.1952

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.06 | 1620.00 | 41 |
| easy_to_easy | base_policy | 20 | 35 | 5 | 60 | 89.69 | 94.57 | 0.95 | 231 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.07 | 1350.00 | 40 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 41.95 | 100.00 | 0.42 | 33 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.98 | 0.07 | 1349.67 | 63 |
| easy_to_hard | base_policy | 50 | 14 | 0 | 86 | 80.89 | 97.68 | 0.83 | 235 |

# mappo_rand_dead05 — random opponent + death -0.5 (valid)

Config: `DEAD_PENALTY=-0.5`, `BASE_MIX_PROB=0`. S_B = **0.195** (hard 0.042 / easy 0.195).

## Tốt ở đâu
- Hard/easy vs random: thắng 100%, kill 100%, gần như không chết (40 bước).
- Transfer random: 100% thắng.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 42.0%, death **100%**, chỉ 33 bước — thua nhanh.
- Easy→hard vs base: thắng 14%, death 97.7% → S_B 0.195.
- Easy vs base trên easy: thắng 35%, death 94.6%.
- S_B 0.195, tệ hơn hẳn `mappo_rand` (death -1.0, S_B 0.472).

## Nguyên nhân khả dĩ
- Với random opponent, phạt chết -0.5 quá nhẹ: policy lao vào đánh đổi quân, không học giữ đội hình; khi gặp base thì bị quét sạch trong ~33 bước.
- Không có baseline làm đối thủ, policy không có tín hiệu nào buộc phải thận trọng; phạt chết là tín hiệu chính để học survivability — giảm nó xuống -0.5 là phản tác dụng.
- Kết quả này xác nhận death -1.0 vẫn là điểm tốt nhất trong protocol random-only.

## Đề xuất
- Không queue thêm biến thể giảm phạt chết. Hướng đúng là tăng phạt chết khi đi kèm no-attack-penalty (`mappo_rand_nopen_dead15` đang pending) hoặc shaping tụ quân (`adv005`).

### vdn_bigreplay — VDN floors 0.03/0.08 + batch 24 + replay 4096 + n-step 3 (no extra shaping)

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-vdn-bigreplay` · version: v1  
pulled: 12:01 10/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 24, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 4096, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.02, "GEO_RANK_MIN": 0.0, "FEATURE_Q": false, "NSTEP": 3, "DUELING_Q": false, "GEO_RANK_MIN_VISIBLE": 0.03, "GEO_RANK_MIN_HIDDEN": 0.08, "HP_SWING_WEIGHT": 0.0, "LR_END": 0.0}`  
training: 55.1 min  
S_B(hard policy) = 0.1938 · S_B(easy→hard policy) = 0.0103

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 96.17 | 2.78 | 34.62 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 8.27 | 98.70 | 0.08 | 355 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 98.10 | 0.00 | 3973.00 | 442 |
| hard_to_hard | base_policy | 50 | 14 | 4 | 82 | 61.70 | 95.90 | 0.64 | 220 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 92.57 | 3.16 | 29.29 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 8.49 | 98.20 | 0.09 | 441 |

# vdn_bigreplay — VDN + replay 4096 + batch 24 + n-step 3 (không shaping) (valid)

Config: VDN, floors 0.03/0.08, `VDN_BATCH=24`, `VDN_REPLAY=4096`, `NSTEP=3`, không survivor/outcome/HP-swing. S_B = **0.194** (hard 0.194 / transfer 0.044).

## Kết quả
- Hard vs base: win 14%, draw 4%, thua 82%, kill 61.7%, **death 95.9%**, 220 bước → 0.194.
- Easy vs base: **thua 100%**, kill 8.3%, death 98.7% → 0.021.
- Transfer vs base: **thua 100%**, kill 8.5%, death 98.2% → 0.044.
- Vs random: 100% thắng.

## Đánh giá: xác nhận n-step là thủ phạm
| VDN | n-step | replay/batch | S_B hard |
|---|---|---:|---:|
| vdn_geo | 1 | 512 / 8 | **0.939** |
| vdn_v19cfg | 3 | 4096 / 24 | 0.889 |
| **vdn_bigreplay** | 3 | 4096 / 24 | **0.194** |

- Bỏ shaping ra thì **tệ hơn hẳn** (0.889 → 0.194): n-step 3 với replay/batch lớn nhưng thiếu aux head → TD target lệch, policy vỡ (death 96–99%).
- Như vậy "big replay + batch 24" **không** phải nguyên nhân gây sụp; chính **n-step** là thứ không tương thích với pipeline của ta.

## Kết luận
- Port v19 chỉ nên làm phần **aux return head** + hybrid feature/CNN (giữ n-step = 1), không dùng n-step trần.
- Chờ `qtran_bigreplay` (dự kiến tương tự) và `mappo_survival` (MAPPO không dùng n-step → khả năng cao hơn).

### qtran_featq — QTRAN with dueling FeatureQ + guidance

family: value-based · algorithm: QTRAN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-qtran-featq` · version: v1  
pulled: 04:47 09/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qtran", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.0, "GEO_RANK_MIN": 0.0, "FEATURE_Q": true, "NSTEP": 1}`  
training: 55.1 min  
S_B(hard policy) = 0.1752 · S_B(easy→hard policy) = 0.1932

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 45.12 | 0.62 | 73.10 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 30 | 70 | 10.12 | 38.64 | 0.26 | 424 |
| hard_to_hard | random | 50 | 0 | 98 | 2 | 0.00 | 0.02 | 0.00 | 500 |
| hard_to_hard | base_policy | 50 | 4 | 12 | 84 | 4.35 | 9.11 | 0.48 | 500 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 40.96 | 0.74 | 55.30 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 30 | 70 | 9.73 | 36.57 | 0.27 | 433 |

# vdn_qtran_featq — QTRAN with FeatureQ (valid)

Config: `VALUE_ALGO=qtran`, `FEATURE_Q=True`, imitation 0.2 + ranking 0.8, v13 curriculum. S_B = **0.193** (hard 0.175 / transfer 0.193).

## Kết quả
- Hard vs base: win 4%, draw 12%, thua 84%, kill 4.3%, death 9.1% → 0.175.
- Easy vs base: thua 70%, kill 10.1%, death 38.6% → 0.105.
- Transfer vs base: draw 30%, thua 70%, kill 9.7% → 0.193.
- Vs random: easy/transfer thắng 100%, **hard hoà 98% với 0 kill** — policy "đứng hình" trước random ở hard.

## Đánh giá
- FeatureQ + QTRAN còn tệ hơn + VDN (0.031–0.061): kill trước base chỉ 4–10%.
- Hiện tượng mới: hard vs random hoà 98% — Q network bị mask/dueling khiến policy chọn đứng yên hàng loạt.
- Xác nhận lần thứ ba: **kiến trúc FeatureQ không phù hợp** với pipeline của ta, bất kể mixer hay shaping.

## Kết luận
- Đóng hồ sơ FeatureQ. Trọng tâm value-based tiếp tục là CNN AgentQ + các đòn bẩy tín hiệu đã chứng minh: sàn guidance, đối thủ v13 thuần, batch lớn cho transfer.
- Kết quả tốt nhất value-based: `vdn_qtran_geo_floor` 0.927/0.934, `vdn_geo` 0.939, `vdn_geo_shaping` 0.966.

### mappo_rand_hi — Random opponent + hard init from easy (own policy)

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: random  
account: truongdinhduc06 · kernel: `truongdinhduc06/policy-mappo-rand-hi` · version: v1  
pulled: 19:20 29/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "INIT_HARD_FROM_EASY": true, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.1922 · S_B(easy→hard policy) = 0.1911

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.12 | 810.00 | 42 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 76.36 | 96.98 | 0.79 | 252 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.15 | 675.00 | 38 |
| hard_to_hard | base_policy | 50 | 14 | 0 | 86 | 77.60 | 97.43 | 0.80 | 94 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.98 | 0.12 | 809.80 | 72 |
| easy_to_hard | base_policy | 50 | 14 | 0 | 86 | 75.90 | 96.77 | 0.78 | 241 |

# mappo_rand_hi — hard init from easy (valid)

Config: `INIT_HARD_FROM_EASY=True`, `BASE_MIX_PROB=0`. S_B = **0.192** (hard 0.192 / easy 0.191).

## Tốt ở đâu
- Hard/easy vs random: thắng 100%, kill 100%, 37–42 bước.
- Transfer random: 100% thắng.

## Chưa tốt ở đâu
- Hard vs base: chỉ thắng 14%, kill 77.6%, death **97.4%**, 94 bước.
- Easy vs base: thua 100% (trên easy) và 14% win khi transfer sang hard.
- S_B 0.192, tệ hơn `mappo_rand` (0.472) — hard-init từ easy không giúp mà còn hại.

## Nguyên nhân khả dĩ
- Easy policy (học với random) chưa đủ mạnh trước base; hard khởi tạo từ nó kế thừa hành vi yếu và bị base trừng phạt.
- Việc copy trọng số làm hard policy mất đa dạng khởi đầu, không học được chiến thuật riêng cho hard.
- Kết quả khớp với các run cũ (dùng baseline): hard-init từ easy làm transfer kém hơn.

## Đề xuất
- Không queue thêm hard-init. Kết luận: trong protocol random-only, hard-init từ easy không có lợi; nên huấn luyện hard độc lập.

### qtran_heur13 — QTRAN vs team heuristic bot v13

family: value-based · algorithm: QTRAN  
protocol: valid (baseline-free training)  
opponent: heuristic13  
account: TrgDinKai · kernel: `trgdinkai/value-qtran-heur13` · version: v1  
pulled: 22:32 07/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qtran", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.1186 · S_B(easy→hard policy) = 0.1559

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 58.15 | 0.25 | 235.50 | 500 |
| easy_to_easy | base_policy | 20 | 35 | 10 | 55 | 36.48 | 37.41 | 0.98 | 500 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 96.57 | 0.07 | 1303.67 | 489 |
| hard_to_hard | base_policy | 50 | 6 | 2 | 92 | 55.41 | 92.84 | 0.60 | 257 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 57.11 | 1.14 | 50.28 | 500 |
| easy_to_hard | base_policy | 50 | 6 | 10 | 84 | 41.46 | 73.60 | 0.56 | 375 |

# vdn_qtran_heur13 — QTRAN vs heuristic v13 (valid)

Config: `VALUE_ALGO=qtran`, `OPPONENT_MODE=heuristic13`, shaping mặc định. S_B = **0.156** (hard 0.119 / transfer 0.156).

## Kết quả
- Hard vs base: win 6%, draw 2%, **thua 92%**, kill 55.4%, **death 92.8%**, 257 bước → 0.119.
- Easy vs base: win 35%, draw 10%, thua 55%, kill 36.5%, death 37.4% → 0.419 (không dùng để chấm).
- Transfer vs base: win 6%, draw 10%, thua 84%, kill 41.5%, death 73.6% → 0.156.
- Vs random: thắng 100%, kill 57–97%.

## Đánh giá
- Khác QPLEX: QTRAN **có giao chiến thật** (kill 55% hard, 97% trước random) nhưng vẫn bị quét sạch (death 93%).
- Lối chơi "đánh đổi quân" — giết được nửa đội hình địch nhưng mất gần hết quân mình.
- Xếp hạng QTRAN: v1 heuristic 0.105 → **v13 0.156** → (chưa có bản combat preset).

## Kết luận
- QTRAN nhỉnh hơn QPLEX (0.144) và VDN (0.071) trước v13, nhưng vẫn cách xa ngưỡng 0.4.
- Nhóm value-based thuần túy đã bão hoà ~0.15 trước đối thủ mạnh; kỳ vọng tiếp theo đặt vào vòng geometry teacher.

### qplex_heur13 — QPLEX vs team heuristic bot v13

family: value-based · algorithm: QPLEX  
protocol: valid (baseline-free training)  
opponent: heuristic13  
account: phongnguyen0301 · kernel: `phongnguyen0301/value-qplex-heur13` · version: v1  
pulled: 22:31 07/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qplex", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0875 · S_B(easy→hard policy) = 0.1437

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 23.70 | 3.46 | 6.86 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 0.00 | 34.07 | 0.00 | 415 |
| hard_to_hard | random | 50 | 98 | 0 | 2 | 14.69 | 1.83 | 8.04 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 12 | 88 | 0.25 | 60.74 | 0.00 | 304 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 22.12 | 1.88 | 11.79 | 500 |
| easy_to_hard | base_policy | 50 | 2 | 20 | 78 | 0.20 | 52.52 | 0.00 | 328 |

# vdn_qplex_heur13 — QPLEX vs heuristic v13 (valid)

Config: `VALUE_ALGO=qplex`, `OPPONENT_MODE=heuristic13`, shaping mặc định. S_B = **0.144** (hard 0.088 / transfer 0.144).

## Kết quả
- Hard vs base: win 0%, draw 12%, **thua 88%**, kill 0.2%, death 60.7%, 304 bước → 0.088.
- Easy vs base: thua 100%, kill 0.0%, death 34.1% → 0.066.
- Transfer vs base: win 2%, draw 20%, thua 78%, kill 0.2%, death 52.5% → 0.144.
- Vs random: thắng 98–100%, kill 15–24%, death ~2%.

## Đánh giá
- Gần như **không hạ được quân nào** trước base (kill 0–0.2%) — lại là kiểu policy "đứng yên" của nhánh value-based.
- Thua random 2% ở hard, còn lại thắng nhờ sống sót 500 bước, không dứt điểm.
- Xếp hạng QPLEX theo đối thủ: v1 heuristic 0.290 → **v13 0.144** → combat+random 0.443.

## Kết luận
- Đổi sang đối thủ mạnh hơn (v13) làm QPLEX **giảm** điểm — xác nhận lần nữa: value-based không hưởng lợi từ đối thủ mạnh khi thiếu tín hiệu học tốt.
- Đây chính là khoảng trống mà vòng `*_geo_*` (teacher guidance) đang nhắm vào.

### coma_league_default — COMA vs league of own snapshots

family: policy-based · algorithm: COMA  
protocol: valid (baseline-free training)  
opponent: league  
account: Viettran12 · kernel: `viettran12/policy-coma-league-default` · version: v1  
pulled: 03:04 30/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "league", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "coma", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0330 · S_B(easy→hard policy) = 0.1258

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 99.94 | 0.00 | 1619.00 | 144 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 19.07 | 93.89 | 0.20 | 325 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 99.95 | 0.49 | 202.40 | 98 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 26.99 | 94.02 | 0.29 | 500 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.21 | 0.02 | 4018.00 | 316 |
| easy_to_hard | base_policy | 50 | 8 | 2 | 90 | 25.48 | 71.70 | 0.36 | 430 |

# mappo_coma_league_default — COMA vs league of snapshots (valid)

Config: `CRITIC_MODE=coma`, `OPPONENT_MODE=league`, `RANDOM_MIX=0.2`, `BASE_MIX_PROB=0`. S_B = **0.126** (hard 0.033 / easy 0.126).

## Tốt ở đâu
- Hard/easy vs random: thắng 100%, kill gần 100%.
- Transfer random: 100% thắng, kill 99.2%.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 27.0%, death 94.0%, 500 bước.
- Easy vs base: thua 100%, kill 19.1%, death 93.9%.
- Easy→hard vs base: thắng 8%, kill 25.5%, death 71.7% → S_B 0.126.
- S_B 0.126, tệ hơn COMA random (0.206) và kém xa MAPPO/VND.

## Nguyên nhân khả dĩ
- COMA cần counterfactual critic hội tụ; league đa dạng làm advantage nhiễu hơn nữa → policy không học được combat trước base.
- Kill vs base chỉ 19–27% cho thấy policy gần như không gây sát thương; death 94% là bị quét sạch.
- Self-play/league không cứu được thuật toán có critic chưa ổn định.

## Đề xuất
- Không queue thêm COMA self-play/league. Kết luận: COMA chỉ từng hiệu quả khi có base-init (đã bị cấm); trong protocol hiện tại nên loại.

### qtran_aux_b24 — QTRAN aux head + floors + batch 24 + replay 4096 (v19 scale, n-step 1)

family: value-based · algorithm: QTRAN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: TrgDinKai · kernel: `trgdinkai/value-qtran-aux-b24` · version: v1  
pulled: 14:03 10/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 24, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 4096, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qtran", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.02, "GEO_RANK_MIN": 0.08, "FEATURE_Q": false, "NSTEP": 1, "DUELING_Q": false, "GEO_RANK_MIN_VISIBLE": 0.0, "GEO_RANK_MIN_HIDDEN": 0.0, "HP_SWING_WEIGHT": 0.0, "LR_END": 0.0, "AUX_LOSS_WEIGHT": 0.2}`  
training: 55.1 min  
S_B(hard policy) = 0.0781 · S_B(easy→hard policy) = 0.1256

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 98.33 | 0.00 | 1593.00 | 410 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 69.14 | 99.26 | 0.70 | 146 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 96.05 | 0.00 | 3890.00 | 500 |
| hard_to_hard | base_policy | 50 | 2 | 0 | 98 | 62.00 | 99.88 | 0.62 | 58 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 98.05 | 0.07 | 1323.67 | 437 |
| easy_to_hard | base_policy | 50 | 6 | 2 | 92 | 65.78 | 96.15 | 0.68 | 309 |

# vdn_qtran_aux_b24 — QTRAN aux head + replay 4096 + batch 24 (valid)

Config: QTRAN + aux 0.2 + floors, batch 24, replay 4096, n-step 1. S_B = **0.126** (hard 0.126 / transfer 0.126).

## Kết quả
- Hard vs base: win 2%, **thua 98%**, kill 62.0%, **death 99.9%**, 58 bước → 0.128.
- Easy vs base: **thua 100%**, kill 69.1%, death 99.3% → 0.069.
- Transfer vs base: win 6%, draw 2%, thua 92%, kill 65.8%, death 96.1% → 0.133.
- Vs random: 100% thắng.

## Đánh giá
| QTRAN | replay/batch | S_B hard |
|---|---|---:|
| qtran_aux | 512 / 16 | **0.934** |
| **qtran_aux_b24** | 4096 / 24 | **0.126** |

- Cùng kết luận với VDN: **replay 4096 + batch 24 phá sập** trong pipeline 55 phút của ta (death ~100%, trận 58 bước); replay 512 / batch 16 là vùng an toàn.
- Aux 1-bước an toàn nhưng không vượt kỷ lục; scale replay lớn của v19 không dùng được.

## Kết luận
- Recipe v19 chỉ port được phần **floors + batch 16 + đối thủ v13** (đã có), không port được n-step/replay lớn/aux-b24.
- Còn `vdn_qtran_aux_shaping` — run cuối của vòng 37.

### mappo_rand_nopen_dead15 — Random opponent + no attack penalty + death -1.5

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: random  
account: truongdinhduc06 · kernel: `truongdinhduc06/policy-mappo-rand-nopen-dead15` · version: v1  
pulled: 01:40 30/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.5, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": 0.0, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.1225 · S_B(easy→hard policy) = 0.0449

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.06 | 1620.00 | 41 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 54.63 | 99.38 | 0.55 | 83 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.12 | 810.00 | 43 |
| hard_to_hard | base_policy | 50 | 6 | 0 | 94 | 73.73 | 99.26 | 0.74 | 129 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.12 | 810.00 | 46 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 44.79 | 99.90 | 0.45 | 66 |

# mappo_rand_nopen_dead15 — no attack penalty + death -1.5 (valid)

Config: `BASE_MIX_PROB=0`, `ATTACK_PENALTY=0`, `DEAD_PENALTY=-1.5`. S_B = **0.122** (hard 0.122 / easy 0.045).

## Tốt ở đâu
- Hard/easy vs random: thắng 100%, kill 100%, 41–46 bước.
- Transfer random: 100% thắng, kill 100%.

## Chưa tốt ở đâu
- Hard vs base: chỉ thắng 6%, kill 73.7%, death **99.3%**, 129 bước.
- Easy policy vs base: thua 100%, kill 44.8%, death 99.9%, chỉ 66 bước.
- S_B 0.122 — tệ hơn rất nhiều so với `nopen` (death -1.0, S_B 0.695).

## Nguyên nhân khả dĩ
- Phạt chết -1.5 quá nặng khi không có base-init: policy học cách né giao chiến, nhưng khi gặp base thì vẫn bị quét sạch (death ~99%).
- Reward signal lệch: phạt chết lớn lấn át kill reward, policy mất khả năng chiến đấu chủ động.
- Xác nhận lại: death penalty **-1.0 là điểm tối ưu**; tăng lên -1.2/-1.5 đều phản tác dụng trong protocol random-only.

## Đề xuất
- Không queue thêm biến thể death penalty. Giữ `DEAD_PENALTY=-1.0`.

### vdn_scale81_step005 — VDN reward x81 + step reward -0.005

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: random  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-vdn-scale81-step005` · version: v1  
pulled: 14:04 01/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.005, "REWARD_SCALE": 81.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "random", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0145 · S_B(easy→hard policy) = 0.1180

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 0 | 15 | 85 | 0.49 | 4.88 | 0.10 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 0.25 | 75.62 | 0.00 | 300 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 35.68 | 8.86 | 4.03 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 13.58 | 99.06 | 0.14 | 252 |
| easy_to_hard | random | 50 | 26 | 36 | 38 | 1.16 | 1.53 | 0.76 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 20 | 80 | 0.27 | 62.32 | 0.00 | 335 |

# vdn_scale81_step005 — VDN ×81 + step −0.005 (valid)

Config: `VALUE_ALGO=vdn`, `REWARD_SCALE=81`, `STEP_REWARD=-0.005`, `BASE_MIX_PROB=0`. S_B = **0.118** (hard 0.015 / easy 0.118).

## Tốt ở đâu
- Hard vs random vẫn tuyệt đối: thắng 100%, kill 35.7%, death 8.9%.
- Transfer vs random có tiến bộ so với VDN gốc: win 26%, draw 36% (thay vì thua phần lớn).

## Chưa tốt ở đâu
- Hard vs base: thua 100%, death 99.1%, kill 13.6%, chỉ 252 bước → S_B 0.015.
- **Easy policy sụp:** easy vs random **thua 85%**, kill 0.49%; easy vs base thua 80%, death 62.3% → S_B easy 0.118.
- S_B tổng 0.118 thấp hơn cả `vdn_scale81` (0.210) và `vdn_rand` (0.029 chỉ ở nhánh hard nhưng easy tốt hơn).

## Nguyên nhân khả dĩ
- Step −0.005 × scale 81 = −0.405/bước → phá hội tụ của cả hai setting, đúng như đã thấy ở `qmix_scale81_step005` (kill 0 hoàn toàn).
- Hard policy trở nên hung hãn nhưng chết gần hết (death 99%); easy policy mất khả năng thắng random — hai setting phân kỳ theo hai kiểu khác nhau.
- Củng cố kết luận: **không dùng step penalty khi `REWARD_SCALE` lớn**; VDN không thể vượt QMIX ×81 (0.433).

## Đề xuất
- Không thêm biến thể step + scale cho value-based.
- Chờ `vdn_fast`, `vdn_scale81_fast`, `vdn_double_scale81`, `vdn_qmix_double_scale81`, `vdn_scale81_eps` và 2 run MADDPG mới.

### vdn_heur2 — VDN vs tactical heuristic bot v2

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic2  
account: phongnguyen0301 · kernel: `phongnguyen0301/value-vdn-heur2` · version: v1  
pulled: 15:41 02/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic2", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.1081 · S_B(easy→hard policy) = 0.0310

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 55.86 | 2.22 | 25.14 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 37.90 | 99.63 | 0.38 | 317 |
| hard_to_hard | random | 50 | 88 | 6 | 6 | 7.73 | 2.99 | 2.59 | 500 |
| hard_to_hard | base_policy | 50 | 6 | 0 | 94 | 7.53 | 47.38 | 0.16 | 500 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 54.05 | 2.32 | 23.29 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 30.91 | 99.88 | 0.31 | 164 |

# vdn_heur2 — VDN vs tactical bot v2 (valid)

Config: `VALUE_ALGO=vdn`, `OPPONENT_MODE=heuristic2`, shaping mặc định. S_B = **0.108** (hard 0.108 / easy 0.000).

## Kết quả
- Hard vs base: thắng 6%, **thua 94%**, kill 7.5%, death 47.4%, 500 bước.
- Easy (transfer) vs base: thua 100%, kill 30.9%, death 99.9%.
- Vs random: hard win 88% (kill 7.7%, death 3.0% — thắng nhờ sống sót), easy/transfer 100%.

## Đánh giá
- Đối thủ v2 giúp policy **sống sót tốt hơn** (death vs random 3% thay vì ~100%) nhưng **không đánh bại được base** (6% win).
- So với MAPPO cùng đối thủ (`mappo_heur2` 0.548): value-based kém hơn 5 lần → giới hạn nằm ở **cơ chế học off-policy**, không phải đối thủ.
- So với value-based + combat preset (`vdn_combat` 0.434 toàn draw; `qmix_combat` ≈0): không có cải thiện rõ rệt nào cho nhánh value.

## Kết luận
- Value-based vẫn đứng ở nhóm 0.1–0.43 dù đổi đối thủ random → heuristic v1 → heuristic v2.
- Ứng viên value-based tốt nhất vẫn là `qmix_scale81` (0.433), thuộc cấu hình cũ không dùng preset combat.

### qtran_heur — QTRAN vs scripted heuristic bot

family: value-based · algorithm: QTRAN  
protocol: valid (baseline-free training)  
opponent: heuristic  
account: phongnguyen0301 · kernel: `phongnguyen0301/value-qtran-heur` · version: v1  
pulled: 01:19 05/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qtran", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0663 · S_B(easy→hard policy) = 0.1053

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 68.40 | 0.00 | 1108.00 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 10.43 | 65.74 | 0.16 | 487 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 81.65 | 0.05 | 1653.50 | 500 |
| hard_to_hard | base_policy | 50 | 2 | 2 | 96 | 39.56 | 97.28 | 0.41 | 117 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 65.01 | 0.00 | 2633.00 | 500 |
| easy_to_hard | base_policy | 50 | 2 | 6 | 92 | 11.53 | 46.22 | 0.25 | 466 |

*Chờ Claude phân tích (analysis queue).*

### qtran_selfplay_default — QTRAN vs newest self-play snapshot

family: value-based · algorithm: QTRAN  
protocol: valid (baseline-free training)  
opponent: selfplay  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-qtran-selfplay-default` · version: v1  
pulled: 02:51 01/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "selfplay", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qtran", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0312 · S_B(easy→hard policy) = 0.0946

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 15.68 | 0.99 | 15.88 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 10 | 90 | 7.16 | 29.20 | 0.25 | 438 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 94.69 | 0.27 | 348.64 | 497 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 31.19 | 100.00 | 0.31 | 90 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 13.04 | 0.72 | 18.21 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 10 | 90 | 28.10 | 73.48 | 0.38 | 328 |

# vdn_qtran_selfplay_default — QTRAN vs self-play snapshot (valid)

Config: `VALUE_ALGO=qtran`, `OPPONENT_MODE=selfplay`, `BASE_MIX_PROB=0`. S_B = **0.095** (hard 0.031 / easy 0.095).

## Tốt ở đâu
- Hard vs random: thắng 100%, kill 94.7%.
- Easy vs random: thắng 100%.
- Transfer random: 100% thắng.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 31.2%, death **100%**, chỉ 90 bước.
- Easy vs base: thua 90%, kill 7.2%, death 29.2%.
- Easy→hard vs base: thua 90%, kill 28.1%, death 73.5% → S_B 0.095.
- S_B 0.095, tệ hơn QTRAN random (0.284) và league (0.1? tương đương).

## Nguyên nhân khả dĩ
- QTRAN factorisation loss không hội tụ trong 55 phút khi không có base-init; self-play làm đối thủ thay đổi, càng khó học.
- Kill trước base 28–31%, death 100% → lao vào chết.
- Xác nhận QTRAN không khả thi ở cả random/selfplay/league.

## Đề xuất
- Loại QTRAN khỏi hướng chính. Không queue thêm.

### coma_selfplay_default — COMA vs newest self-play snapshot

family: policy-based · algorithm: COMA  
protocol: valid (baseline-free training)  
opponent: selfplay  
account: TrgDinKai · kernel: `trgdinkai/policy-coma-selfplay-default` · version: v1  
pulled: 04:26 30/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "selfplay", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "coma", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.0046 · S_B(easy→hard policy) = 0.0926

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 42.59 | 0.19 | 230.00 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 70.93 | 100.00 | 0.71 | 100 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 95.53 | 0.25 | 386.90 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 4.49 | 99.90 | 0.04 | 95 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 31.75 | 0.17 | 183.71 | 500 |
| easy_to_hard | base_policy | 50 | 2 | 0 | 98 | 54.30 | 77.70 | 0.70 | 348 |

# mappo_coma_selfplay_default — COMA vs self-play snapshot (valid)

Config: `CRITIC_MODE=coma`, `OPPONENT_MODE=selfplay`, `BASE_MIX_PROB=0`. S_B = **0.093** (hard 0.005 / easy 0.093).

## Tốt ở đâu
- Hard/easy vs random: thắng 100%, kill 32–96% (episode 500 bước).

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill **4.5%**, death 99.9%, 95 bước.
- Easy vs base: thua 100%, kill 70.9%, death 100%.
- Easy→hard vs base: thắng 2%, kill 54.3%, death 77.7% → S_B 0.093.
- S_B 0.093, tệ hơn COMA random (0.206) và COMA league (0.126).

## Nguyên nhân khả dĩ
- COMA counterfactual critic không hội tụ trong 55 phút khi không có base-init; self-play chỉ làm đối thủ thay đổi, không giải quyết được critic.
- Hard kill 4.5% trước base: policy gần như không tấn công; death 99.9% là bị quét sạch.
- Cả 3 chế độ đối thủ (random/selfplay/league) đều thất bại → vấn đề nằm ở thuật toán, không ở đối thủ.

## Đề xuất
- Loại COMA khỏi hướng chính trong protocol baseline-free. Không queue thêm.

### ippo_league_default — IPPO vs league of own snapshots

family: policy-based · algorithm: IPPO  
protocol: valid (baseline-free training)  
opponent: league  
account: truongdinhduc06 · kernel: `truongdinhduc06/policy-ippo-league-default` · version: v1  
pulled: 02:44 30/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "league", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "local", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.0818 · S_B(easy→hard policy) = 0.0890

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 99.94 | 0.06 | 1619.00 | 107 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 74.32 | 100.00 | 0.74 | 81 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.00 | 4050.00 | 74 |
| hard_to_hard | base_policy | 50 | 2 | 2 | 96 | 57.26 | 99.43 | 0.58 | 117 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.98 | 0.15 | 674.83 | 94 |
| easy_to_hard | base_policy | 50 | 2 | 0 | 98 | 71.63 | 98.67 | 0.73 | 245 |

# mappo_ippo_league_default — IPPO vs league of snapshots (valid)

Config: `CRITIC_MODE=local`, `OPPONENT_MODE=league`, `RANDOM_MIX=0.2`, `BASE_MIX_PROB=0`. S_B = **0.089** (hard 0.082 / easy 0.089).

## Tốt ở đâu
- Hard/easy vs random: thắng 100%, kill ~100%.
- Transfer random: 100% thắng.

## Chưa tốt ở đâu
- Hard vs base: thắng 2%, draw 2%, **thua 96%**, kill 57.3%, death **99.4%**, 117 bước.
- Easy vs base: thua 100%, death 100%, kill 74.3%.
- Easy→hard vs base: thắng 2%, thua 98%, death 98.7%.
- S_B 0.089 — sụp hoàn toàn, khác hẳn self-play IPPO (0.484 nhờ draw).

## Nguyên nhân khả dĩ
- League sample cả snapshot cũ + 20% random → đối thủ không nhất quán; policy không hình thành chiến thuật ổn định, lao vào chết trước base (death ~99%).
- Khác self-play: self-play rơi vào né tránh (draw), league lại rơi vào aggressive/thua nhanh.
- Local critic + đối thủ đa dạng là tổ hợp xấu trong 55 phút.

## Đề xuất
- Không queue thêm IPPO league. Kết luận: IPPO không phù hợp với self-play/league trong protocol baseline-free; chỉ giữ IPPO mặc định làm baseline so sánh.

### vdn_featq_floor — FeatureQ + guidance decaying to floors

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: phongnguyen0301 · kernel: `phongnguyen0301/value-vdn-featq-floor` · version: v1  
pulled: 05:24 09/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.02, "GEO_RANK_MIN": 0.08, "FEATURE_Q": true, "NSTEP": 1}`  
training: 55.1 min  
S_B(hard policy) = 0.0617 · S_B(easy→hard policy) = 0.0767

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 56.60 | 0.19 | 305.67 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 52.16 | 72.10 | 0.72 | 500 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 52.12 | 0.84 | 62.09 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 43.68 | 81.95 | 0.53 | 467 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 60.91 | 0.40 | 154.19 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 49.43 | 72.69 | 0.68 | 494 |

# vdn_featq_floor — FeatureQ + guidance floors (valid)

Config: `FEATURE_Q=True`, imitation 0.2→0.02, ranking 0.8→0.08, v13 curriculum. S_B = **0.077** (hard 0.033 / easy 0.041).

## Kết quả
- Hard vs base: **thua 100%**, kill 43.7%, death 82.0% → 0.033.
- Easy vs base: thua 100%, kill 52.2%, death 72.1% → 0.041.
- Transfer vs base: thua 100%, kill 49.4%, death 72.7% → 0.046.
- Vs random: 100% thắng, kill 52–61%.

## Đánh giá
- Sàn guidance cũng không cứu FeatureQ (0.031 → 0.077, vẫn thua base 100%).

## Tổng kết 5 biến thể FeatureQ
| Biến thể | S_B hard |
|---|---:|
| featq (VDN) | 0.031 |
| featq_shaping | 0.029 |
| featq_nstep3 | 0.028 |
| featq_floor | 0.033 |
| qtran_featq | 0.175 |

- Dải 0.03–0.18, tất cả thua base 100% (trừ QTRAN hoà nhiều nhưng vẫn thấp).
- **Kết luận cuối: kiến trúc per-action feature Q không dùng được trong codebase này.** Lý do: quá ít tham số/thông tin, masking cứng, không có state toàn cục.

## Hướng tiếp
- `vdn_nstep3` (CNN + 3-step) là run cuối đáng đánh giá.
- Nếu n-step không vượt 0.939, cấu hình value-based tốt nhất nên chốt ở tổ hợp: CNN + guidance sàn + đối thủ v13 thuần (+ shaping nếu chỉ cần hard).

### qplex_league_default — QPLEX vs league of own snapshots

family: value-based · algorithm: QPLEX  
protocol: valid (baseline-free training)  
opponent: league  
account: TrgDinKai · kernel: `trgdinkai/value-qplex-league-default` · version: v1  
pulled: 16:40 30/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "league", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qplex", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0535 · S_B(easy→hard policy) = 0.0759

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 24.81 | 0.49 | 50.25 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 25 | 75 | 0.49 | 44.81 | 0.01 | 446 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 70.96 | 1.19 | 59.88 | 500 |
| hard_to_hard | base_policy | 50 | 2 | 0 | 98 | 34.72 | 97.21 | 0.36 | 96 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 25.90 | 3.19 | 8.13 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 12 | 88 | 0.59 | 72.69 | 0.01 | 220 |

# vdn_qplex_league_default — QPLEX vs league of snapshots (valid)

Config: `VALUE_ALGO=qplex`, `OPPONENT_MODE=league`, `RANDOM_MIX=0.2`, `BASE_MIX_PROB=0`. S_B = **0.076** (hard 0.054 / easy 0.076).

## Tốt ở đâu
- Hard/easy vs random: thắng 100%, kill 71.0% / 24.8%.
- Transfer random: 100% thắng.

## Chưa tốt ở đâu
- Hard vs base: thua 98%, kill 34.7%, death **97.2%**, 96 bước.
- Easy vs base: thua 75%, draw 25%, kill 0.5%, death 44.8%.
- Easy→hard vs base: thua 88%, kill 0.6%, death 72.7%.
- S_B 0.076 — thấp hơn QPLEX self-play (0.005) một chút nhưng vẫn vô dụng.

## Nguyên nhân khả dĩ
- QPLEX + league không hội tụ: mixer advantage gần phẳng, policy không học được combat trước base.
- Kill trước base 0.5–34.7%, death 45–97% → vừa thụ động vừa chết.
- Xác nhận lần cuối: QPLEX không khả thi trong protocol baseline-free, ở cả 3 chế độ random/selfplay/league.

## Đề xuất
- Loại QPLEX hoàn toàn. Không queue thêm.

### vdn_heur13 — VDN vs team heuristic bot v13

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13  
account: phongnguyen0301 · kernel: `phongnguyen0301/value-vdn-heur13` · version: v1  
pulled: 09:09 07/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0197 · S_B(easy→hard policy) = 0.0710

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 42.10 | 3.02 | 13.92 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 56.23 | 89.75 | 0.63 | 458 |
| hard_to_hard | random | 50 | 96 | 2 | 2 | 7.26 | 0.44 | 16.33 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 19.70 | 100.00 | 0.20 | 85 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 35.21 | 5.31 | 6.63 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 2 | 98 | 50.10 | 87.11 | 0.58 | 324 |

*Chờ Claude phân tích (analysis queue).*

### mappo_rand_nopen_adv005 — Random opponent + no attack penalty + numerical-advantage shaping 0.05

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: random  
account: Viettran12 · kernel: `viettran12/policy-mappo-rand-nopen-adv005` · version: v1  
pulled: 02:01 30/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.05, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": 0.0, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0288 · S_B(easy→hard policy) = 0.0683

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.00 | 1620.00 | 39 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 62.16 | 99.44 | 0.63 | 80 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.10 | 1012.50 | 53 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 28.79 | 100.00 | 0.29 | 34 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.00 | 4050.00 | 43 |
| easy_to_hard | base_policy | 50 | 2 | 0 | 98 | 51.46 | 99.11 | 0.52 | 188 |

# mappo_rand_nopen_adv005 — no attack penalty + numerical-advantage 0.05 (valid)

Config: `BASE_MIX_PROB=0`, `ATTACK_PENALTY=0`, `ADV_SHAPING=0.05`. S_B = **0.068** (hard 0.029 / easy 0.068).

## Tốt ở đâu
- Hard/easy vs random: thắng 100%, kill 100%, 39–53 bước.
- Transfer random: 100% thắng, kill 100%.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 28.8%, death **100%**, chỉ 34 bước.
- Easy→hard vs base: thắng 2%, kill 51.5%, death 99.1%.
- S_B 0.068 — tệ hơn hẳn từng thành phần:
  - `adv005` một mình: 0.365
  - `nopen` một mình: 0.695

## Nguyên nhân khả dĩ
- Tương tác tiêu cực tương tự `focus05 + nopen`: bỏ attack penalty (lao vào đánh) + advantage shaping (bám cụm/tìm số đông) tạo hành vi hỗn loạn, không giữ đội hình.
- Cả hai shaping đều làm lệch tín hiệu reward gốc; cộng lại khiến policy chết ngay trước base (34 bước).
- Xác nhận: **không nên stack các shaping với nhau**, đặc biệt khi một cái đã làm tăng aggression.

## Đề xuất
- Không queue thêm tổ hợp adv + nopen. Nếu muốn thử advantage, dùng đơn lẻ với hệ số nhỏ hơn (nhưng `adv005` đơn lẻ cũng đã gây camping, 0.365).

### vdn_featq — VDN with dueling FeatureQ (per-action geometric features) + guidance

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: TrgDinKai · kernel: `trgdinkai/value-vdn-featq` · version: v1  
pulled: 22:44 08/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.0, "GEO_RANK_MIN": 0.0, "FEATURE_Q": true, "NSTEP": 1}`  
training: 55.1 min  
S_B(hard policy) = 0.0566 · S_B(easy→hard policy) = 0.0640

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 48.95 | 0.31 | 158.60 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 43.33 | 79.51 | 0.55 | 500 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 43.28 | 0.54 | 79.68 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 43.95 | 87.31 | 0.50 | 396 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 49.88 | 0.59 | 84.17 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 42.07 | 78.10 | 0.54 | 471 |

# vdn_featq — VDN with dueling FeatureQ (valid)

Config: `VALUE_ALGO=vdn`, v13 curriculum, `FEATURE_Q=True` (per-action geometric features + dueling + legality mask), imitation 0.2 + ranking 0.8. S_B = **0.064** (hard 0.031 / easy 0.033).

## Kết quả
- Hard vs base: **thua 100%**, kill 44.0%, **death 87.3%**, 396 bước → 0.031.
- Easy vs base: thua 100%, kill 43.3%, death 79.5% → 0.033.
- Transfer vs base: thua 100%, kill 42.1%, death 78.1% → 0.036.
- Vs random: 100% thắng, kill ~43–50%, 500 bước.

## Đánh giá: kiến trúc FeatureQ thất bại ở cấu hình này
| VDN | S_B hard | kill | death |
|---|---:|---:|---:|
| **vdn_geo** (CNN AgentQ + guidance) | **0.939** | 93.0% | 54.1% |
| **vdn_featq** (FeatureQ + guidance) | **0.031** | 44.0% | 87.3% |

- Policy vẫn **giao chiến** (kill 44%, thắng random 100%) nhưng **thua sạch trước base** và chết 87% quân.
- Đây là dạng "đánh đổi quân" cũ mà guidance từng sửa được với CNN — với FeatureQ thì không.

## Giả thuyết nguyên nhân

1. **Năng lực biểu diễn**: FeatureQ chỉ ~2k tham số, Q(o,a) là hàm tuyến tính–2 lớp của 28 đặc trưng thủ công. CNN AgentQ (~600k) học được tương tác không gian mà 14 đặc trưng không chứa (ví dụ: đội hình, đường rút nhiều bước, tương quan giữa các action liên tiếp).
2. **Không có thông tin trạng thái toàn cục**: features chỉ mô tả action tại chỗ; VDN mixer nhận 81 Q nhưng không có state toàn cục như QMIX/QTRAN.
3. **Masking cứng**: action bất hợp lệ bị −1e4, nên khi mọi action "hợp lệ" đều tệ (ví dụ đứng giữa 2 địch), policy không còn lựa chọn "đánh liều" để thoát — khác CNN vẫn có thể chọn action biên.
4. Teammate đạt 0.943 với kiến trúc này **nhưng** dùng thêm survivor/outcome shaping + replay 4096 + training dài — tức kiến trúc nhỏ cần tín hiệu reward dày hơn, không chỉ imitation.

## Kết luận tạm

- FeatureQ **một mình chưa đủ** trong pipeline của ta; cần xem `vdn_featq_shaping` (đang chạy) để kiểm tra giả thuyết (4) — nếu có shaping mà vẫn thấp thì kiến trúc không phù hợp.
- Kết quả này cũng cho thấy "đột phá" không nằm ở việc đổi kiến trúc Q đơn thuần; có thể phải đổi **cách tạo tín hiệu** (shaping/n-step) trên nền CNN hiện có — `vdn_nstep3` đang chạy là phép thử cho hướng đó.

### vdn_featq_shaping — FeatureQ + guidance + survivor/outcome rewards

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: phongnguyen0301 · kernel: `phongnguyen0301/value-vdn-featq-shaping` · version: v1  
pulled: 04:45 09/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 2.0, "OUTCOME_BONUS": 0.6, "GEO_IMIT_MIN": 0.0, "GEO_RANK_MIN": 0.0, "FEATURE_Q": true, "NSTEP": 1}`  
training: 55.1 min  
S_B(hard policy) = 0.0539 · S_B(easy→hard policy) = 0.0611

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 48.15 | 0.56 | 86.67 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 49.20 | 82.96 | 0.59 | 448 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 42.59 | 0.69 | 61.61 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 42.91 | 89.01 | 0.48 | 353 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 48.96 | 0.69 | 70.82 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 46.12 | 85.06 | 0.54 | 436 |

# vdn_featq_shaping — FeatureQ + survivor/outcome rewards (valid)

Config: `FEATURE_Q=True` (dueling FeatureQ), imitation 0.2 + ranking 0.8, `SURVIVOR_TRADE_WEIGHT=2.0`, `OUTCOME_BONUS=0.6`. S_B = **0.061** (hard 0.029 / easy 0.033).

## Kết quả
- Hard vs base: **thua 100%**, kill 42.9%, **death 89.0%**, 353 bước → 0.029.
- Easy vs base: thua 100%, kill 49.2%, death 83.0% → 0.033.
- Transfer vs base: thua 100%, kill 46.1%, death 85.1% → 0.036.
- Vs random: 100% thắng, kill 43–49%.

## Đánh giá: shaping không cứu được FeatureQ
| FeatureQ | S_B hard | kill | death |
|---|---:|---:|---:|
| `vdn_featq` (không shaping) | 0.031 | 44.0% | 87.3% |
| **`vdn_featq_shaping`** | **0.029** | 42.9% | 89.0% |
| CNN `vdn_geo` | 0.939 | 93.0% | 54.1% |

- Thêm shaping **không đổi gì** (0.031 → 0.029): vấn đề không phải thiếu reward mà là **kiến trúc**.
- Policy vẫn giao chiến (kill ~43%) và thắng random, nhưng trước base thì sụp — Q từ 28 đặc trưng thủ công không đủ để biểu diễn chính sách cần thiết.

## Kết luận
- **Giả thuyết "FeatureQ là đột phá" bị bác bỏ** trong codebase của ta, kể cả khi thêm shaping.
- Lý do khả dĩ: thiếu thông tin toàn cục/đội hình, ~2k tham số, masking cứng — trong khi CNN AgentQ (~600k) học được các tương tác không gian mà 14 đặc trưng không chứa.
- Chuyển trọng tâm về CNN + các đòn bẩy tín hiệu (sàn guidance, n-step, đối thủ) — đang cho kết quả thật: VDN 0.939, QTRAN floor 0.934 với transfer 0.934.

### mappo_rand_ehp02_b2035 — Enemy-HP shaping 0.2 + easy 20 / hard 35 min

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: random  
account: linhkhanhtruong · kernel: `linhkhanhtruong/policy-mappo-rand-ehp02-b2035` · version: v1  
pulled: 09:40 01/12/26  
config: `{"EASY_MINUTES": 20.0, "HARD_MINUTES": 35.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.2, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "random", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0589 · S_B(easy→hard policy) = 0.0566

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.06 | 1620.00 | 39 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 64.20 | 99.75 | 0.64 | 57 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.30 | 337.50 | 37 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 58.86 | 99.98 | 0.59 | 42 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.95 | 0.05 | 2024.00 | 90 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 55.90 | 99.33 | 0.56 | 95 |

# mappo_rand_ehp02_b2035 — enemy-HP 0.2 + easy 20 / hard 35 (valid)

Config: `ENEMY_HP_SHAPING=0.2`, `EASY_MINUTES=20`, `HARD_MINUTES=35`, `BASE_MIX_PROB=0`. S_B = **0.059** (hard 0.059 / easy 0.057).

## Tốt ở đâu
- Hard/easy vs random: thắng 100%, kill 100%.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 58.9%, death **99.98%**, chỉ 42 bước.
- Easy vs base: thua 100%, kill 64.2%, death 99.75%.
- Easy→hard vs base: thua 100%, kill 55.9%, death 99.3%.
- S_B 0.059 — sụp so với `ehp02` 25/30 (0.880).

## Nguyên nhân khả dĩ
- Giảm easy xuống 20 phút + tăng hard 35 phút với ehp02 khiến policy cực kỳ aggressive nhưng không có thời gian học giữ quân → chết gần như ngay (42–95 bước).
- Easy 20 phút quá ít để ổn định policy easy; hard 35 phút bị chi phối bởi shaping mạnh.
- Xác nhận: **25/30 là phân bổ tốt nhất**; thêm thời gian hard không bù được việc cắt easy.

## Đề xuất
- Không queue thêm biến thể budget + ehp. Giữ `ehp02` với 25/30 (hard 0.880) và chấp nhận easy yếu; hướng sửa easy nên là step penalty/self-play chứ không phải đổi budget.

### ippo_heur — IPPO vs scripted heuristic bot

family: policy-based · algorithm: IPPO  
protocol: valid (baseline-free training)  
opponent: heuristic  
account: phongnguyen0301 · kernel: `phongnguyen0301/policy-ippo-heur` · version: v1  
pulled: 13:24 02/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "local", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.0353 · S_B(easy→hard policy) = 0.0588

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 0 | 90 | 10 | 0.00 | 0.12 | 0.00 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 0.00 | 73.09 | 0.00 | 500 |
| hard_to_hard | random | 50 | 0 | 98 | 2 | 0.00 | 0.02 | 0.00 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 0.00 | 64.74 | 0.00 | 498 |
| easy_to_hard | random | 50 | 0 | 96 | 4 | 0.00 | 0.07 | 0.00 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 6 | 94 | 0.00 | 65.21 | 0.00 | 500 |

# mappo_ippo_heur — IPPO, đối thủ heuristic bot v1 (valid)

Config: `CRITIC_MODE=local`, `OPPONENT_MODE=heuristic`, shaping mặc định. S_B = **0.059** (hard 0.000 / easy 0.059).

## Kết quả
- Hard vs base: **thua 100%**, kill 0%, death 64.7%, 498 bước.
- Easy/transfer vs base: thua 94–100%, kill 0%.
- **Vs random: hoà 90–98%**, kill 0% — policy "đứng yên" hoàn toàn.

## Đánh giá
- Lặp lại đúng hiệu ứng của `mappo_heur` (0.304): khi đối thủ là bot mạnh mà **không có thưởng công kích**, policy học cách né tránh thay vì giao chiến.
- IPPO (critic cục bộ) còn tệ hơn MAPPO: hoà gần hết với random, thua sạch trước base.
- Kết luận hệ thống: **đối thủ mạnh hơn chỉ hữu ích khi kèm combat preset** (mask + atk 0.4), như đã thấy với MAPPO `heur_combat` 0.790.

## Đề xuất
- Các run heuristic v1 còn lại (`coma_heur`, `vdn/qmix/qplex/qtran/maddpg_heur`) dự kiến cùng kết cục; giữ để hoàn thiện bảng.
- Ưu tiên 4 run `heuristic2` (bot v2 chủ động tấn công ngay từ đầu) — kỳ vọng cao hơn hẳn vì đối thủ không còn "đứng chờ".

### vdn_featq_nstep3 — FeatureQ + guidance with 3-step returns

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: TrgDinKai · kernel: `trgdinkai/value-vdn-featq-nstep3` · version: v1  
pulled: 05:10 09/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.0, "GEO_RANK_MIN": 0.0, "FEATURE_Q": true, "NSTEP": 3}`  
training: 55.1 min  
S_B(hard policy) = 0.0548 · S_B(easy→hard policy) = 0.0487

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 41.91 | 0.31 | 135.80 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 37.10 | 92.28 | 0.40 | 358 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 41.06 | 0.79 | 51.97 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 36.86 | 82.05 | 0.45 | 435 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 43.38 | 0.62 | 70.28 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 36.81 | 88.15 | 0.42 | 394 |

# vdn_featq_nstep3 — FeatureQ + 3-step returns (valid)

Config: `FEATURE_Q=True`, imitation 0.2 + ranking 0.8, `NSTEP=3`. S_B = **0.055** (hard 0.028 / easy 0.030).

## Kết quả
- Hard vs base: **thua 100%**, kill 36.9%, **death 82.0%**, 435 bước → 0.028.
- Easy vs base: thua 100%, kill 37.1%, death 92.3% → 0.030.
- Transfer vs base: thua 100%, kill 36.8%, death 88.1% → 0.031.
- Vs random: 100% thắng, kill 37–43%.

## Đánh giá
- n-step không cứu được FeatureQ (0.031 không n-step → 0.028 có n-step).
- Bốn biến thể FeatureQ đã thử (VDN, VDN+shaping, VDN+n-step, QTRAN): tất cả 0.03–0.19. Kết luận dứt điểm: **kiến trúc không phù hợp trong pipeline của ta**.
- Điều đáng chờ là `vdn_nstep3` — cùng n-step nhưng trên CNN AgentQ, để tách tác động của n-step khỏi FeatureQ.

## Kết luận
- FeatureQ: đóng hồ sơ sau 4 run.
- CNN AgentQ + guidance (sàn) + đối thủ v13 thuần vẫn là hướng chính; `vdn_nstep3` sẽ cho biết n-step có phải đòn bẩy tiếp theo.

### mappo_rand_ehp01 — Random opponent + enemy-HP shaping 0.1

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: random  
account: TrgDinKai · kernel: `trgdinkai/policy-mappo-rand-ehp01` · version: v1  
pulled: 01:47 30/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.1, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0512 · S_B(easy→hard policy) = 0.0167

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 0 | 30 | 70 | 0.00 | 2.10 | 0.00 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 0.00 | 96.79 | 0.00 | 412 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.17 | 578.57 | 45 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 51.16 | 100.00 | 0.51 | 32 |
| easy_to_hard | random | 50 | 0 | 28 | 72 | 0.00 | 2.69 | 0.00 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 0.00 | 83.26 | 0.00 | 403 |

# mappo_rand_ehp01 — enemy-HP shaping 0.1 (valid)

Config: `BASE_MIX_PROB=0`, `ENEMY_HP_SHAPING=0.1`. S_B = **0.051** (hard 0.051 / easy 0.017).

## Tốt ở đâu
- Hard vs random: thắng 100%, kill 100%, 45 bước.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 51.2%, death **100%**, chỉ 32 bước.
- Easy vs random: **thua 70%, draw 30%, kill 0%**, 500 bước — policy hoàn toàn thụ động.
- Easy→hard vs base: thua 100%, kill 0%, death 83.3%.
- S_B 0.051 — tệ hơn rất nhiều so với `ehp02` (hard 0.880).

## Nguyên nhân khả dĩ
- Enemy-HP shaping rất nhạy với hệ số: 0.2 giúp hard bùng nổ (kill 98.7%), nhưng 0.1 lại làm policy thụ động ở easy (kill 0% vs random) và chết ngay trước base.
- Có thể do tương tác phi tuyến với reward gốc: hệ số nhỏ không đủ định hướng, nhưng vẫn đủ làm lệch cân bằng exploration/exploitation.
- Không có “cửa sổ ổn định” rõ ràng cho shaping này.

## Đề xuất
- Không queue thêm biến thể enemy-HP đơn lẻ. Chờ `mappo_rand_ehp02_nopen` (ehp 0.2 + bỏ attack penalty) để xem có cứu được easy policy không.

### mappo_league_default — MAPPO vs league of own snapshots (20% random mix)

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: league  
account: TrgDinKai · kernel: `trgdinkai/policy-mappo-league-default` · version: v1  
pulled: 12:33 30/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "league", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.0493 · S_B(easy→hard policy) = 0.0469

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.12 | 810.00 | 67 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 53.46 | 100.00 | 0.53 | 105 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.22 | 450.00 | 79 |
| hard_to_hard | base_policy | 50 | 2 | 0 | 98 | 29.78 | 96.52 | 0.31 | 438 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 99.95 | 0.02 | 4048.00 | 96 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 46.62 | 99.73 | 0.47 | 150 |

# mappo_league_default — MAPPO vs league of snapshots (valid)

Config: `OPPONENT_MODE=league`, `RANDOM_MIX=0.2`, `BASE_MIX_PROB=0`. S_B = **0.049** (hard 0.049 / easy 0.047).

## Tốt ở đâu
- Hard/easy vs random: thắng 100%, kill 100%.
- Transfer random: 100% thắng, kill 99.95%.

## Chưa tốt ở đâu
- Hard vs base: **thua 98%**, kill 29.8%, death **96.5%**, 438 bước.
- Easy vs base: thua 100%, kill 53.5%, death 100%.
- Easy→hard vs base: thua 100%, kill 46.6%, death 99.7%.
- S_B 0.049 — sụp hoàn toàn, khác self-play MAPPO (0.490 nhờ draw).

## Nguyên nhân khả dĩ
- League trộn snapshot cũ + 20% random → đối thủ không nhất quán; policy không hình thành chiến thuật ổn định, lao vào chết trước base (death ~97–100%).
- Self-play thuần rơi vào draw; league lại rơi vào thua nhanh — cùng thuật toán, hai kiểu thất bại.
- MAPPO central critic không đủ để xử lý phân phối đối thủ thay đổi liên tục trong 55 phút.

## Đề xuất
- Không queue thêm MAPPO league thuần. Nếu muốn cứu league, cần curriculum/ưu tiên snapshot mạnh (PFSP) hoặc giảm `RANDOM_MIX`; nhưng kết quả hiện tại cho thấy self-play + step penalty là hướng đáng thử hơn.

### qplex_rand — QPLEX, random opponent (valid protocol)

family: value-based · algorithm: QPLEX  
protocol: valid (baseline-free training)  
opponent: random  
account: truongdinhduc06 · kernel: `truongdinhduc06/value-qplex-rand` · version: v1  
pulled: 00:31 30/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qplex", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0074 · S_B(easy→hard policy) = 0.0468

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 88.27 | 1.67 | 52.96 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 47.16 | 100.00 | 0.47 | 114 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 94.02 | 7.53 | 12.49 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 7.38 | 99.95 | 0.07 | 76 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 79.58 | 2.32 | 34.29 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 2 | 98 | 36.74 | 97.95 | 0.38 | 155 |

## 1. Tóm tắt kết quả

`vdn_rand_qplex` (QPLEX, đối thủ random, protocol hợp lệ) đạt **S_B = 0.0468** với policy easy và **0.0074** với policy hard; `best_policy = easy`. Đây là mức gần cuối bảng valid: thấp hơn QMIX rand (0.252) khoảng 5 lần và kém xa MAPPO rand (0.472) cũng như các biến thể shaping của MAPPO (0.695–0.880). So với lần chạy VDN rand trước đó (0.029 theo `reports/experiments.md`), QPLEX chỉ nhỉnh hơn không đáng kể.

| Cặp đánh giá | W/D/L | kill % | death % | len |
|---|---:|---:|---:|---:|
| easy → easy vs random | 100/0/0 | 88.3 | 1.7 | 500 |
| easy → easy vs base | 0/0/100 | 47.2 | 100.0 | 114 |
| hard → hard vs random | 100/0/0 | 94.0 | 7.5 | 500 |
| hard → hard vs base | 0/0/100 | 7.4 | 100.0 | 76 |
| easy → hard vs random | 100/0/0 | 79.6 | 2.3 | 500 |
| easy → hard vs base | 0/2/98 | 36.7 | 98.0 | 155 |

Mẫu hình rất rõ: **bất khả chiến bại trước random, bách chiến bách bại trước base**. Policy không hề chết đứng: nó đánh được 36.7–47.2% quân base ở các cặp dùng policy easy, nhưng đổi lại chết 98–100% và thua sạch. Nói cách khác, nút thắt không phải khả năng gây sát thương mà là khả năng sống sót và phối hợp trước một đối thủ biết focus-fire.

## 2. Cái gì đã hiệu quả

1. **Mixer ổn định, không phân kỳ.** Bản QPLEX cũ từng sụp về 0.006 với death 99.7%; bản stabilised hiện tại (V_i = mean_a Q_i, V_tot lấy từ Q thay vì hypernet tự do) huấn luyện ổn định: loss ~1e-4, win10 = 1.0, death10 ~2% trong cả hai phase. Việc sửa V_tot là đúng hướng.
2. **Áp đảo random rất thuyết phục.** Hard vs random: thắng 100%, kill 94.0%, death 7.5%; easy vs random: thắng 100%, kill 88.3%, death 1.7%; easy→hard vs random: thắng 100%, kill 79.6%, death 2.3%. Đây là mức giao chiến tốt hơn hẳn VDN rand trong lần pull cũ (hard kill 54.7%, death 34.9%) và cho thấy local Q network + advantage mixing học được kỹ năng áp sát, tấn công, tiêu diệt mục tiêu yếu.
3. **Easy policy có giá trị chuyển giao.** Easy model đánh base được kill 47.2% (easy setting) và 36.7% (hard setting), trong khi hard model chỉ kill 7.4% và sống ngắn hơn (76 so với 155 bước). 25 phút easy tạo nền chiến đấu tốt hơn 30 phút hard nối tiếp.
4. **Không có dấu hiệu mất ổn định số học.** Không có spike loss kéo dài, không NaN, target network cập nhật đều; QPLEX có thể train tiếp an toàn nếu có tín hiệu học tốt hơn.

## 3. Cái gì chưa hiệu quả

1. **0% thắng base ở cả 4 cặp**, death 98–100%. Đặc biệt hard policy chỉ kill 7.4% và bị xoá sổ trong 76 bước — gần như không giao chiến được với base.
2. **S_B 0.047 quá thấp so với chính tiềm năng đã thể hiện.** QPLEX kill 47.2% quân base ở easy nhưng S_B gần 0 vì thua 100%: toàn bộ điểm đến từ số hạng kill, không có điểm win/draw. QMIX rand (S_B 0.252) thực ra kill chỉ 0.1% và chủ yếu draw 40% (W/D/L 0/40/60) — QMIX sống sót/thụ động tốt hơn, còn QPLEX đánh nhiều nhưng chết hết. Metric S_B thưởng win/draw rất nặng (trọng số 0.8), nên gây damage mà không sống gần như không có điểm.
3. **Thắng random nhưng không dứt điểm.** Cả các cặp vs random đều kéo dài đúng 500 bước với 6–12% quân địch còn sống. `win` ở đây là thắng theo số survivor khi truncation (`env.get_stats()`), không phải tiêu diệt sạch. Con số 100% win bị thổi phồng; policy dừng ở trạng thái đang thắng chứ không học cách kết thúc trận.
4. **Hard phase làm policy tệ đi.** Cùng một policy easy, khi đem sang hard, đánh base tốt hơn hẳn policy hard được train thêm 30 phút (kill 36.7% so với 7.4%, sống 155 so với 76 bước). 30 phút hard với random không tạo thêm kỹ năng mà còn làm mất bớt khả năng chiến đấu tổng quát.
5. **Không tận dụng được lợi thế factorization.** QPLEX không vượt được QMIX (0.252) và kém xa mọi MAPPO. So sánh với các run QPLEX mix70 (0.449) và base-init mix70 (0.484) — vốn dùng base trong training nên invalid — cho thấy phần lớn điểm số trước đây đến từ việc được train với base, không phải từ mixer.

## 4. Nguyên nhân khả dĩ

1. **Distribution shift random → base là nguyên nhân gốc.** Q-function chỉ đúng trên phân phối state do random tạo ra. Gặp base, chuỗi quan sát rơi ra ngoài phân phối; greedy argmax khai thác sai số Q ngoài phân phối nên chết nhanh. Đây là vấn đề chung của value-based dưới protocol baseline-free: QMIX 0.252, QPLEX 0.047, VDN 0.029, trong khi các bản từng train với base đạt 0.45–0.98. QPLEX không phải ngoại lệ.
2. **Không có tín hiệu học trạng thái bị áp đảo.** Từ khoảng 12k–14k bước, win10 đã bằng 1.0 và death10 ~2%; epsilon giảm về 0.05 sau 50k bước. Replay chỉ 512 bước, batch 8, gần như chỉ chứa trajectory thắng trước random. Q không bao giờ học value của trạng thái thua, bị focus-fire, mất đội hình — nên khi gặp base, policy không có hành vi phục hồi.
3. **Credit assignment của QPLEX yếu cho hành vi đội nhóm.** `Q_tot = mean_i V_i + Σ_i w_i A_i` với `w = softmax(hyper_w(s))` chuẩn hoá trên 81 agent (tổng bằng 1). Thành phần phụ thuộc hành động là trung bình có trọng số của các advantage đã centering, bị chặn bởi max|A_i|; khi Q gần phẳng (loss ~1e-4), tín hiệu hành động rất nhỏ so với V_tot. Softmax 81 chiều dễ bão hoà, chỉ một vài agent đóng góp vào advantage; không có cơ chế nào thưởng trực tiếp cho focus-fire. Trước random, hành vi áp sát và đánh là đủ; trước base, thiếu phối hợp để dồn sát thương và rút lui → bị tiêu diệt.
4. **Reward thưa và bị pha loãng.** Team reward là trung bình trên 81 agent; kill reward bị chia 81; attack penalty -0.02 mỗi bước; không có reward trực tiếp cho thắng trận. Q_tot bị chi phối bởi V gần hằng, advantage là phần dư nhỏ. Điều này khớp với loss rất thấp nhưng policy không học được chiến thuật trao đổi lực lượng.
5. **Train quá lâu với đối thủ yếu.** Sau khi đã đạt win10 = 1.0 vs random, 30 phút hard còn lại chỉ củng cố hành vi bắt nạt random và làm policy hard kém hơn easy khi gặp base. Việc dừng ở 500 bước với 6–12% địch còn sống cho thấy policy hài lòng với trạng thái thắng theo survivor, không học dứt điểm.
6. **Biến thể QPLEX chưa đầy đủ.** Đây là bản stabilised với V_i = mean_a Q_i, không có value/advantage stream riêng như QPLEX gốc. Nó đủ ổn định nhưng có thể thiếu capacity biểu diễn credit assignment cho 81 agent; đây là nguyên nhân phụ, không phải nguyên nhân chính.

## 5. Đề xuất tiếp theo

**Ưu tiên 1 — `vdn_rand_qplex_ehp02`:** `VALUE_ALGO=qplex`, `ENEMY_HP_SHAPING=0.2`.
Đây là đòn bẩy shaping mạnh nhất đã kiểm chứng trong protocol hợp lệ: MAPPO rand ehp02 đạt S_B 0.880, cao nhất batch. Enemy-HP shaping là potential-based, cung cấp tín hiệu dày mỗi bước cho việc gây sát thương, không phụ thuộc việc thắng random. Với QPLEX, tín hiệu này làm advantage A_i có phương sai lớn hơn và bám theo hành động tấn công, trực tiếp chống lại điểm yếu Q gần phẳng ở mục 4.3. Thí nghiệm cũng bổ trợ cho `vdn_rand_ehp02` đang chờ: nếu VDN hưởng lợi mà QPLEX không, kết luận là mixer/credit assignment của QPLEX có vấn đề; nếu cả hai hưởng lợi, shaping là hướng chung cho value-based.

**Ưu tiên 2 — `vdn_rand_qplex_focus05`:** `VALUE_ALGO=qplex`, `FOCUS_SHAPING=0.5`.
Focus-fire shaping thưởng việc dồn hỏa lực vào địch yếu nhất — đúng hành vi phối hợp mà QPLEX đang thiếu. MAPPO focus05 đạt 0.705. Với QPLEX, đây là phép thử trực tiếp giả thuyết credit assignment: shaping biến mục tiêu đội nhóm thành tín hiệu local, dense, bù lại việc softmax weight không học được phân bổ trách nhiệm. Kỳ vọng: kill vs base tăng và death giảm vì trận đấu kết thúc nhanh hơn, ít thời gian phơi nhiễm.

Cả hai đều hợp lệ (baseline-free), chỉ dùng knob có trong `DEFAULT_EXP`, và không trùng cấu hình nào trên leaderboard.

## 6. Cách đọc kết quả vòng sau

- Nếu `ehp02` tăng kill nhưng death vẫn ~100%: vấn đề là sống sót/phối hợp, không phải sát thương → ưu tiên `focus05` và cân nhắc kết hợp cả hai ở vòng sau.
- Nếu `focus05` tăng kill và giảm death rõ: credit assignment là nút thắt; có thể chạy `qplex + ehp02 + focus05`.
- Nếu cả hai vẫn ~0.05: QPLEX không phù hợp protocol baseline-free; dừng QPLEX, giữ làm thí nghiệm thất bại trong báo cáo và dồn compute cho MAPPO (ehp02/focus05/nopen).

### qmix_heur13 — QMIX vs team heuristic bot v13

family: value-based · algorithm: QMIX  
protocol: valid (baseline-free training)  
opponent: heuristic13  
account: Viettran12 · kernel: `viettran12/value-qmix-heur13` · version: v1  
pulled: 10:09 07/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qmix", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0203 · S_B(easy→hard policy) = 0.0357

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 64.14 | 2.96 | 21.65 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 37.10 | 100.00 | 0.37 | 51 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 48.84 | 5.80 | 8.42 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 20.27 | 99.98 | 0.20 | 93 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 67.65 | 3.43 | 19.71 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 35.36 | 99.65 | 0.35 | 139 |

# vdn_qmix_heur13 — QMIX vs heuristic v13 thuần (valid)

Config: `VALUE_ALGO=qmix`, `OPPONENT_MODE=heuristic13`, shaping mặc định. S_B = **0.036** (hard 0.020 / transfer 0.036).

## Kết quả
- Hard vs base: **thua 100%**, kill 20.3%, **death 100%**, 93 bước → 0.020.
- Easy vs base: thua 100%, kill 37.1%, death 100%, 51 bước → 0.037.
- Transfer vs base: thua 100%, kill 35.4%, death 99.7%, 139 bước → 0.036.
- Vs random: 100% thắng, kill 49–68%.

## Đánh giá
- QMIX + v13 thuần **thua sạch trước base**, chết toàn bộ trong 51–139 bước: lao vào giao tranh rồi tan rã.
- Trước random vẫn thắng nhưng kill chỉ ~50–68%/500 bước — không dứt điểm.
- So với QMIX + curriculum (`vdn_qmix_heur13c` 0.246) và QMIX + teacher (`vdn_qmix_geo` 0.517 nhờ transfer): v13 thuần là cấu hình tệ nhất.

## Kết luận
- QMIX là mixer yếu nhất của nhóm với mọi đối thủ (0.036–0.517); không có cấu hình nào đáng cân nhắc để nộp.

### qtran_rand_ehp02 — QTRAN, random opponent + enemy-HP shaping 0.2

family: value-based · algorithm: QTRAN  
protocol: valid (baseline-free training)  
opponent: random  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-qtran-rand-ehp02` · version: v1  
pulled: 07:38 01/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.2, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qtran", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0270 · S_B(easy→hard policy) = 0.0339

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 10.12 | 0.25 | 41.00 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 65 | 35 | 0.00 | 5.49 | 0.00 | 479 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 36.57 | 8.25 | 4.43 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 2 | 98 | 10.12 | 91.09 | 0.11 | 131 |
| easy_to_hard | random | 50 | 94 | 2 | 4 | 29.41 | 1.75 | 16.77 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 4 | 96 | 2.12 | 84.25 | 0.03 | 169 |

# vdn_rand_qtran_ehp02 — QTRAN + enemy-HP shaping 0.2 (valid)

Config: `VALUE_ALGO=qtran`, `ENEMY_HP_SHAPING=0.2`, `BASE_MIX_PROB=0`. S_B = **0.034** (hard 0.027 / easy 0.034).

## Tốt ở đâu
- Hard vs random: thắng 100%, kill 36.6%.
- Easy vs random: thắng 100%; transfer random 94%.

## Chưa tốt ở đâu
- Hard vs base: **thua 98%**, kill 10.1%, death 91.1%, 131 bước.
- Easy vs base: thua 35%, draw 65%, kill 0%, death 5.5% (draw-heavy).
- Easy→hard vs base: thua 96%, kill 2.1%, death 84.2%.
- S_B 0.034, thấp hơn QTRAN random (0.284) và self-play (0.095).

## Nguyên nhân khả dĩ
- Enemy-HP shaping không giúp QTRAN: factorisation loss vẫn không hội tụ; policy chọn né tránh/draw hoặc chết.
- Kill trước base 2–10%, death 84–91%: vừa thụ động vừa bị quét sạch.
- Xác nhận QTRAN thất bại với mọi shaping đã thử.

## Đề xuất
- Loại QTRAN hoàn toàn; không queue thêm.

### qmix_fast — QMIX high-intensity updates (lr 5e-4, batch 32, every step)

family: value-based · algorithm: QMIX  
protocol: valid (baseline-free training)  
opponent: random  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-qmix-fast` · version: v1  
pulled: 16:54 01/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0005, "VDN_BATCH": 32, "VDN_TRAIN_EVERY": 1, "VDN_WARMUP": 256, "VDN_REPLAY": 2000, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "random", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qmix", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0032 · S_B(easy→hard policy) = 0.0331

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 9.81 | 0.43 | 22.71 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 0.37 | 97.90 | 0.00 | 184 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 19.19 | 0.99 | 19.43 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 3.21 | 100.00 | 0.03 | 93 |
| easy_to_hard | random | 50 | 98 | 2 | 0 | 8.96 | 0.54 | 16.50 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 4 | 96 | 0.27 | 83.16 | 0.00 | 197 |

# vdn_qmix_fast — QMIX cường độ cập nhật cao (valid)

Config: `VALUE_ALGO=qmix`, `VDN_LR=5e-4`, `VDN_BATCH=32`, `VDN_TRAIN_EVERY=1`, `VDN_WARMUP=256`, `VDN_REPLAY=2000`, `BASE_MIX_PROB=0`. S_B = **0.033** (hard 0.003 / easy 0.033).

## Tốt ở đâu
- Vs random hoàn hảo: hard random win 100% (kill 19.2%, death 0.99%), easy random 100%, transfer random 98%.
- Critic/mixer học nhanh, không lỗi hội tụ về mặt TD.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, death 100%, kill 3.2%, chỉ **93 bước** — policy lao vào chết ngay.
- Easy (transfer) vs base: thua 96%, death 83.2%, 197 bước.
- S_B 0.033 — kém xa `qmix_scale81` (0.433).

## Nguyên nhân khả dĩ
- `fast` (lr 5e-4, batch 32, train mỗi bước) **chỉ có lợi cho VDN** (0.029 → 0.289) nhưng **hại QMIX**: mixer + hypernetwork cập nhật quá mạnh → Q_tot lệch nhanh, policy hard chọn “xông lên chết”.
- QMIX cần cấu hình chậm/ổn định với reward scale ×81 (0.433); mọi thay đổi cường độ/penalty/shaping đều phá.
- Xác nhận: đòn bẩy hyperparameter tối ưu **khác nhau theo thuật toán** — không thể chuyển nguyên cấu hình giữa VDN và QMIX.

## Đề xuất
- Chờ `qmix_scale81_fast` (đang queue) để kiểm tra liệu scale ×81 có bảo vệ QMIX khỏi việc tăng cường độ hay không.
- Nếu vẫn kém: chốt `qmix_scale81` (0.433) là cấu hình value-based tốt nhất và dừng nhánh tinh chỉnh.

### mappo_rand_focus02 — Random opponent + focus-fire shaping 0.2

family: policy-based · algorithm: MAPPO  
protocol: valid (baseline-free training)  
opponent: random  
account: Viettran12 · kernel: `viettran12/policy-mappo-rand-focus02` · version: v1  
pulled: 03:48 30/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.2, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.0323 · S_B(easy→hard policy) = 0.0189

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 100.00 | 0.19 | 540.00 | 46 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 19.07 | 100.00 | 0.19 | 31 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.07 | 1350.00 | 40 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 32.30 | 100.00 | 0.32 | 31 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 100.00 | 0.30 | 337.50 | 49 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 18.69 | 99.83 | 0.19 | 109 |

# mappo_rand_focus02 — focus-fire shaping 0.2 (valid)

Config: `BASE_MIX_PROB=0`, `FOCUS_SHAPING=0.2`. S_B = **0.032** (hard 0.032 / easy 0.019).

## Tốt ở đâu
- Hard/easy vs random: thắng 100%, kill 100%, 40–49 bước.
- Transfer random: 100% thắng.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 32.3%, death **100%**, chỉ 31 bước.
- Easy vs base: thua 100%, kill 19.1%, death 100%.
- Easy→hard vs base: thua 100%, kill 18.7%, death 99.8%.
- S_B 0.032 — tệ hơn rất nhiều so với `focus05` (0.5, S_B 0.705).

## Nguyên nhân khả dĩ
- Focus shaping cực kỳ nhạy hệ số: 0.5 giúp hard (0.705), 0.2 lại phá cả hai nhánh.
- Có thể 0.2 đủ làm lệch tín hiệu nhưng không đủ mạnh để tạo hành vi “dứt điểm” rõ ràng → policy rơi vào trạng thái hỗn loạn, chết ngay.
- Lưu ý: đây là single-seed; độ nhạy có thể một phần do phương sai seed, nhưng mức sụp 0.705 → 0.032 quá lớn để chỉ là nhiễu.

## Đề xuất
- Không queue thêm focus. Kết luận: focus shaping không ổn định; nếu báo cáo, chỉ ghi nhận `focus05` như một điểm may mắn/không reproducible, không dùng làm cấu hình chính.

### vdn_aux_b24 — VDN aux head + floors + batch 24 + replay 4096 (v19 scale, n-step 1)

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: heuristic13_curriculum  
account: Viettran12 · kernel: `viettran12/value-vdn-aux-b24` · version: v1  
pulled: 14:02 10/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 24, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 4096, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic13_curriculum", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false, "GEO_IMIT_WEIGHT": 0.2, "GEO_RANK_WEIGHT": 0.8, "GEO_DECAY_FRAC": 1.0, "ENGAGEMENT_REPLAY": false, "SURVIVOR_TRADE_WEIGHT": 0.0, "OUTCOME_BONUS": 0.0, "GEO_IMIT_MIN": 0.02, "GEO_RANK_MIN": 0.08, "FEATURE_Q": false, "NSTEP": 1, "DUELING_Q": false, "GEO_RANK_MIN_VISIBLE": 0.0, "GEO_RANK_MIN_HIDDEN": 0.0, "HP_SWING_WEIGHT": 0.0, "LR_END": 0.0, "AUX_LOSS_WEIGHT": 0.2}`  
training: 55.1 min  
S_B(hard policy) = 0.0157 · S_B(easy→hard policy) = 0.0303

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 96.11 | 0.06 | 1557.00 | 493 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 9.88 | 100.00 | 0.10 | 43 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 92.84 | 0.05 | 1880.00 | 498 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 15.65 | 100.00 | 0.16 | 58 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 95.83 | 0.17 | 554.43 | 486 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 29.46 | 99.11 | 0.30 | 152 |

# vdn_aux_b24 — VDN aux head + replay 4096 + batch 24 (valid)

Config: VDN aux 0.2, batch 24, replay 4096, floors 0.02/0.08, n-step 1. S_B = **0.030** (hard 0.016 / transfer 0.030).

## Kết quả
- Hard vs base: **thua 100%**, kill 15.7%, **death 100%**, 58 bước → 0.016.
- Easy vs base: thua 100%, kill 9.9%, death 100%, 43 bước → 0.010.
- Transfer vs base: thua 100%, kill 29.5%, death 99.1% → 0.030.
- Vs random: 100% thắng.

## Đánh giá
| VDN | replay/batch | S_B hard |
|---|---|---:|
| vdn_aux | 512 / 16 | **0.816** |
| **vdn_aux_b24** | 4096 / 24 | **0.016** |

- Big replay + batch 24 **phá sập** model (death 100%, chết trong 43–58 bước).
- Nguyên nhân khả dĩ: với buffer 4096 (≈1.5 GB) nhưng chỉ ~55 phút train, phân phối mẫu cũ đi lẫn mới, target lệch; batch 24 + train_every 4 giảm số update hiệu dụng; aux head thêm nhiễu.
- Đây là lần thứ ba "replay lớn" gây hại (trước: nstep, bigreplay) — trong pipeline của ta replay 512 là phù hợp.

## Kết luận
- Loại hướng replay/batch lớn của v19.
- Còn `qtran_aux_b24` (dự kiến tương tự) và `qtran_aux_shaping` (aux + shaping) — run cuối đáng chờ.

### vdn_rand — VDN, random opponent (valid protocol)

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: random  
account: TrgDinKai · kernel: `trgdinkai/value-vdn-rand` · version: v1  
pulled: 20:51 29/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0293 · S_B(easy→hard policy) = 0.0100

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 76.91 | 7.41 | 10.38 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 7.35 | 100.00 | 0.07 | 47 |
| hard_to_hard | random | 50 | 98 | 2 | 0 | 54.69 | 34.89 | 1.57 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 29.26 | 100.00 | 0.29 | 39 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 63.41 | 9.73 | 6.52 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 8.67 | 98.69 | 0.09 | 131 |

# vdn_rand — VDN, random opponent (valid)

Config: `VALUE_ALGO=vdn`, `BASE_MIX_PROB=0`. S_B = **0.029** (hard 0.029 / easy 0.010).

## Tốt ở đâu
- Easy vs random: thắng 100%, kill 76.9% (nhưng 500 bước).
- Transfer random: thắng 100%, kill 63.4%.
- Hard vs random: thắng 98%, kill 54.7%, death 34.9% (500 bước).

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 29.3%, death **100%**, chỉ 38.5 bước.
- Easy→hard vs base: thua 100%, kill 8.7%, death 98.7% → S_B 0.010.
- Ngay cả vs random cũng chậm: episode 500 bước, kill chỉ 55–77%.
- S_B 0.029 — thấp nhất trong batch valid; kém xa MAPPO (0.47–0.88).

## Nguyên nhân khả dĩ
- VDN không có base-init và không có đối thủ mạnh trong training → Q-value không học được chiến thuật trước base; policy chết ngay trong ~38 bước.
- ε-greedy + random opponent tạo tín hiệu thưa; TD learning cần nhiều dữ liệu hơn 55 phút để hội tụ.
- Episode 500 bước vs random cho thấy Q cũng chưa học được cách dứt điểm.

## Đề xuất
1. `vdn_rand_nopen` — `VALUE_ALGO=vdn` + `ATTACK_PENALTY=0`: bỏ attack penalty từng giúp MAPPO tăng mạnh (0.472→0.695); kiểm tra value-based có hưởng lợi.
2. `vdn_rand_ehp02` — `VALUE_ALGO=vdn` + `ENEMY_HP_SHAPING=0.2`: enemy-HP shaping đưa MAPPO lên 0.88; có thể giúp Q-learning có tín hiệu combat dày hơn.

### qtran_league_default — QTRAN vs league of own snapshots

family: value-based · algorithm: QTRAN  
protocol: valid (baseline-free training)  
opponent: league  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-qtran-league-default` · version: v1  
pulled: 04:02 01/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "league", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qtran", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0247 · S_B(easy→hard policy) = 0.0123

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 61.17 | 0.31 | 198.20 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 0.62 | 100.00 | 0.01 | 140 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 97.95 | 0.20 | 495.88 | 464 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 24.62 | 99.88 | 0.25 | 116 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 51.19 | 0.42 | 121.94 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 2 | 98 | 0.49 | 96.20 | 0.01 | 118 |

# vdn_qtran_league_default — QTRAN vs league of snapshots (valid)

Config: `VALUE_ALGO=qtran`, `OPPONENT_MODE=league`, `RANDOM_MIX=0.2`, `BASE_MIX_PROB=0`. S_B = **0.025** (hard 0.025 / easy 0.012).

## Tốt ở đâu
- Hard vs random: thắng 100%, kill 98.0%.
- Easy vs random: thắng 100%, kill 61.2%.
- Transfer random: 100% thắng.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 24.6%, death **99.9%**, 116 bước.
- Easy vs base: thua 100%, kill 0.6%, death 100%.
- Easy→hard vs base: thua 98%, kill 0.5%, death 96.2%.
- S_B 0.025 — thấp hơn QTRAN random (0.284) và self-play (0.095).

## Nguyên nhân khả dĩ
- QTRAN + league không hội tụ: factorisation loss + đối thủ đa dạng → Q_tot lệch, policy lao vào chết.
- Kill trước base 0.5–24.6%, death ~100%: vừa thụ động vừa bị quét sạch.
- Xác nhận lần cuối: QTRAN thất bại ở cả 3 chế độ.

## Đề xuất
- Loại QTRAN hoàn toàn. Không queue thêm.

### qmix_selfplay_default — QMIX vs newest self-play snapshot

family: value-based · algorithm: QMIX  
protocol: valid (baseline-free training)  
opponent: selfplay  
account: TrgDinKai · kernel: `trgdinkai/value-qmix-selfplay-default` · version: v1  
pulled: 13:37 30/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "selfplay", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qmix", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0134 · S_B(easy→hard policy) = 0.0155

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 70.37 | 11.05 | 6.37 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 14.75 | 100.00 | 0.15 | 54 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 85.06 | 2.17 | 39.15 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 13.33 | 99.93 | 0.13 | 72 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 64.69 | 13.09 | 4.94 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 15.48 | 100.00 | 0.15 | 54 |

# vdn_qmix_selfplay_default — QMIX vs self-play snapshot (valid)

Config: `VALUE_ALGO=qmix`, `OPPONENT_MODE=selfplay`, `BASE_MIX_PROB=0`. S_B = **0.015** (hard 0.013 / easy 0.015).

## Tốt ở đâu
- Hard/easy vs random: thắng 100%, kill 65–85%.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 13.3%, death **99.9%**, chỉ 72 bước.
- Easy vs base: thua 100%, kill 14.8%, death 100%, 54 bước.
- Easy→hard vs base: thua 100%, kill 15.5%, death 100%.
- S_B 0.015 — gần như thấp nhất trong toàn bộ batch valid.

## Nguyên nhân khả dĩ
- QMIX self-play không hội tụ: mixer + hypernetwork với đối thủ snapshot thay đổi liên tục → Q_tot lệch, policy lao vào chết ngay (54–72 bước).
- Kill trước base chỉ 13–15%: gần như không gây sát thương.
- Value-based (VDN/QMIX) đều thất bại với self-play/league trong 55 phút; vấn đề là thiếu base-init (bị cấm), không phải đối thủ.

## Đề xuất
- Không queue thêm QMIX self-play/league. Kết luận: value-based không cạnh tranh được trong protocol baseline-free; MAPPO vẫn là hướng chính.

### vdn_double_scale81 — VDN reward x81 + Double-Q

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: random  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-vdn-double-scale81` · version: v1  
pulled: 19:06 01/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 81.0, "DOUBLE_Q": true, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "random", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0147 · S_B(easy→hard policy) = 0.0143

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 55.68 | 11.05 | 5.04 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 15.68 | 100.00 | 0.16 | 34 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 82.27 | 8.49 | 9.69 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 14.72 | 100.00 | 0.15 | 57 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 59.90 | 13.31 | 4.50 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 14.32 | 99.98 | 0.14 | 74 |

# vdn_double_scale81 — VDN ×81 + Double-Q (valid)

Config: `VALUE_ALGO=vdn`, `REWARD_SCALE=81`, `DOUBLE_Q=True`, `BASE_MIX_PROB=0`. S_B = **0.015** (hard 0.015 / easy 0.014).

## Tốt ở đâu
- **Vs random rất mạnh:** hard 100% win, **kill 82.3%**, death 8.5%; easy random 100% win (kill 55.7%); transfer random 100% win (kill 59.9%).
- Kill vs random cao nhất trong toàn bộ nhánh VDN — Double-Q + scale giúp policy chủ động tấn công khi đối thủ yếu.

## Chưa tốt ở đâu
- **Vs base sụp hoàn toàn:** hard thua 100%, death 100%, chỉ **57 bước** (kill 14.7%); transfer thua 100%, 74 bước.
- S_B 0.015 — thấp hơn `vdn_scale81` (0.210) và `qmix_scale81` (0.433).

## Nguyên nhân khả dĩ
- Double-Q + reward scale ×81 đẩy policy sang kiểu “lao lên đánh”: hiệu quả trước random (không phối hợp) nhưng bị base trừng phạt ngay (chết 100% trong ~60 bước).
- Không có cơ chế giữ đội hình/HP như các cấu hình có phạt đánh hoặc draw dài; hành vi aggressive tối ưu reward ngắn hạn nhưng thua trận.
- Đối chiếu: `qmix_scale81` (không Double-Q) thận trọng hơn, death 4.8%, draw 68%, S_B 0.433 — nghĩa là Double-Q đổi “sống sót” lấy “sát thương”, và trong setting này sống sót quan trọng hơn.

## Đề xuất
- Không thêm biến thể Double-Q cho value-based.
- Chờ `vdn_qmix_double_scale81` (đang chạy) để xác nhận liệu mixer có trung hoà được tác dụng phụ của Double-Q không.

### vdn_rand_nopen — VDN, random opponent + no attack penalty

family: value-based · algorithm: VDN  
protocol: valid (baseline-free training)  
opponent: random  
account: linhkhanhtruong · kernel: `linhkhanhtruong/value-vdn-rand-nopen` · version: v1  
pulled: 04:23 01/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": 0.0, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "vdn", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0071 · S_B(easy→hard policy) = 0.0097

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 95 | 5 | 0 | 53.09 | 29.38 | 1.81 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 15.25 | 100.00 | 0.15 | 49 |
| hard_to_hard | random | 50 | 100 | 0 | 0 | 78.54 | 11.88 | 6.61 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 7.11 | 100.00 | 0.07 | 50 |
| easy_to_hard | random | 50 | 92 | 0 | 8 | 52.30 | 28.81 | 1.81 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 9.70 | 100.00 | 0.10 | 86 |

# vdn_rand_nopen — VDN + no attack penalty (valid)

Config: `VALUE_ALGO=vdn`, `ATTACK_PENALTY=0`, `BASE_MIX_PROB=0`. S_B = **0.010** (hard 0.007 / easy 0.010).

## Tốt ở đâu
- Hard vs random: thắng 100%, kill 78.5%.
- Easy vs random: thắng 95%.

## Chưa tốt ở đâu
- Hard vs base: **thua 100%**, kill 7.1%, death **100%**, chỉ 50 bước.
- Easy vs base: thua 100%, kill 15.3%, death 100%.
- Easy→hard vs base: thua 100%, kill 9.7%, death 100%.
- S_B 0.010, gần như không cải thiện so với VDN random (0.029).

## Nguyên nhân khả dĩ
- Bỏ attack penalty không giúp VDN: Q-learning vẫn không học được combat trước base; policy lao vào chết trong ~50 bước.
- VDN thiếu base-init (bị cấm) và tín hiệu reward thưa; aggression tăng nhưng không có kỹ năng.
- Khác MAPPO: nopen giúp MAPPO (0.472→0.695) nhưng không giúp VDN.

## Đề xuất
- Không queue thêm VDN + shaping. Value-based không cạnh tranh được trong protocol baseline-free; tập trung vào MAPPO/IPPO self-play + step penalty.

### qmix_heur2 — QMIX vs tactical heuristic bot v2

family: value-based · algorithm: QMIX  
protocol: valid (baseline-free training)  
opponent: heuristic2  
account: phongnguyen0301 · kernel: `phongnguyen0301/value-qmix-heur2` · version: v1  
pulled: 18:02 02/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": false, "ATK_REWARD": 0.2, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "heuristic2", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qmix", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0073 · S_B(easy→hard policy) = 0.0047

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 66.91 | 1.60 | 41.69 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 7.22 | 100.00 | 0.07 | 58 |
| hard_to_hard | random | 50 | 48 | 24 | 28 | 2.57 | 1.88 | 1.37 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 3.85 | 96.54 | 0.04 | 347 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 56.02 | 2.84 | 19.73 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 4.67 | 100.00 | 0.05 | 79 |

# vdn_qmix_heur2 — QMIX vs tactical bot v2 (valid)

Config: `VALUE_ALGO=qmix`, `OPPONENT_MODE=heuristic2`, shaping mặc định. S_B = **0.007** (hard 0.007 / easy ≈0).

## Kết quả
- Hard vs base: **thua 100%**, kill 3.9%, death 96.5%, 347 bước.
- Easy (transfer) vs base: thua 100%, kill 4.7%, death 100%.
- Vs random: hard win 48%, draw 24%, **thua 28%**, kill 2.6% — thua cả random.

## Đánh giá
- QMIX vs bot v2 còn tệ hơn VDN cùng đối thủ (`vdn_heur2` 0.108): policy vừa không thắng base vừa không thắng random.
- Xác nhận lần cuối: value-based **không hưởng lợi từ đối thủ mạnh hơn** — mọi cấu hình (random, heuristic v1/v2, combat preset, scale81, fast, double-Q) đều ≤ 0.433.
- Khác biệt với policy-based: MAPPO với cùng bot v2 đạt 0.548 (không preset) và 0.873 (có preset).

## Kết luận
- Nhánh value-based chốt ở `qmix_scale81` 0.433; các run heuristic còn lại chỉ để hoàn thiện bảng.
- Mọi cải thiện tiềm năng cho điểm số phải đến từ actor-critic + combat preset.

### maddpg_rand — MADDPG (discrete, shared actor + joint-action critic), random opponent

family: policy-based · algorithm: MADDPG  
protocol: valid (baseline-free training)  
opponent: random  
account: linhkhanhtruong · kernel: `linhkhanhtruong/policy-maddpg-rand` · version: v1  
pulled: 14:09 01/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "random", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "maddpg", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0058 · S_B(easy→hard policy) = 0.0010

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 100 | 0 | 0 | 67.84 | 4.75 | 14.27 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 0.43 | 100.00 | 0.00 | 50 |
| hard_to_hard | random | 50 | 0 | 0 | 100 | 0.00 | 21.06 | 0.00 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 0.00 | 94.17 | 0.00 | 465 |
| easy_to_hard | random | 50 | 100 | 0 | 0 | 63.41 | 5.26 | 12.06 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 0.91 | 99.88 | 0.01 | 113 |

# vdn_maddpg_rand — MADDPG rời rạc, đối thủ random (valid)

Config: `VALUE_ALGO=maddpg`, `REWARD_SCALE=1`, `BASE_MIX_PROB=0`. S_B = **0.006** (hard 0.006 / easy 0.001). Training đủ 55 phút (3304 s).

## Tốt ở đâu
- **Easy policy rất mạnh:** easy vs random thắng 100%, kill 67.8%, death 4.8%; transfer easy lên map hard vs random cũng thắng 100%, kill 63.4% — cao nhất trong toàn bộ các experiment value-based về kill.
- Kiến trúc actor-critic chạy đúng: export TorchScript, eval 6 dòng đầy đủ, không lỗi runtime.

## Chưa tốt ở đâu
- **Hard policy thoái hoá:** vs base thua 100%, kill 0%, death 94.2%; **vs random cũng thua 100%**, kill 0%, đánh đủ 500 bước.
- Easy (transfer) vs base thua 100%, death 99.9%, chỉ 113 bước → S_B easy 0.001.
- S_B 0.006 — thấp nhất trong nhóm value/actor-critic, chỉ ngang `vdn_rand_nopen` 0.010.

## Nguyên nhân khả dĩ
- Bất đối xứng rõ: actor train trên **easy (map cố định)** học rất tốt, actor train trên **hard (map random)** phân kỳ. Trong MADDPG, critic hard nhận histogram hành động + state 9×9; với zone ngẫu nhiên, phân phối state đổi mỗi episode, replay buffer cũ nhanh lỗi thời → target Q sai, actor bị đẩy về “không đánh”.
- Actor loss không có baseline/advantage nên phương sai cao hơn PPO; 81 agent chia sẻ policy nhưng histogram chỉ mô tả phân phối tổng, mất thông tin ai đánh ai → khó hình thành phối hợp.
- Giống pattern self-play: off-policy + phân phối đối thủ/map thay đổi nhanh = mất ổn định (VDN/QMIX cũng vậy, chỉ QMIX ×81 trụ được).

## Đề xuất
- Chờ `maddpg_scale81` (đang chạy) xem reward scale có cứu hard như đã cứu VDN (0.029 → 0.210) và QMIX (0.252 → 0.433).
- Nếu `maddpg_scale81` vẫn thoái hoá: không đầu tư thêm GPU cho MADDPG; giữ như một mục “đã thử” trong report với phân tích easy-works/hard-diverges.

### qplex_selfplay_default — QPLEX vs newest self-play snapshot

family: value-based · algorithm: QPLEX  
protocol: valid (baseline-free training)  
opponent: selfplay  
account: TrgDinKai · kernel: `trgdinkai/value-qplex-selfplay-default` · version: v1  
pulled: 15:41 30/11/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "selfplay", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qplex", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0013 · S_B(easy→hard policy) = 0.0052

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 50 | 30 | 20 | 1.85 | 1.36 | 1.36 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 5.31 | 100.00 | 0.05 | 160 |
| hard_to_hard | random | 50 | 0 | 8 | 92 | 0.00 | 8.10 | 0.00 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 1.28 | 100.00 | 0.01 | 67 |
| easy_to_hard | random | 50 | 84 | 4 | 12 | 9.33 | 2.84 | 3.29 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 5.11 | 99.95 | 0.05 | 190 |

# vdn_qplex_selfplay_default — QPLEX vs self-play snapshot (valid)

Config: `VALUE_ALGO=qplex`, `OPPONENT_MODE=selfplay`, `BASE_MIX_PROB=0`. S_B = **0.005** (hard 0.001 / easy 0.005).

## Tốt ở đâu
- Gần như không có: easy vs random chỉ thắng 50%, draw 30%, kill 1.9%.
- Transfer random thắng 84% nhưng kill 9.3%.

## Chưa tốt ở đâu
- Hard vs base: thua 100%, kill **1.3%**, death 100%, 67 bước.
- Easy vs base: thua 100%, kill 5.1%, death 100%.
- Hard vs random: **thua 92%, kill 0%** — thậm chí không đánh được random.
- S_B 0.005 — thấp nhất toàn bộ batch valid.

## Nguyên nhân khả dĩ
- QPLEX + self-play phân kỳ hoàn toàn: mixer advantage gần phẳng, policy không học được hành vi tấn công ngay cả với random.
- QPLEX vốn đã kém ở random-only (0.047–0.449); self-play làm tệ hơn.
- Xác nhận QPLEX không khả thi trong protocol baseline-free.

## Đề xuất
- Loại QPLEX hoàn toàn. Không queue thêm.

### maddpg_scale81 — MADDPG + reward x81

family: policy-based · algorithm: MADDPG  
protocol: valid (baseline-free training)  
opponent: random  
account: linhkhanhtruong · kernel: `linhkhanhtruong/policy-maddpg-scale81` · version: v1  
pulled: 15:08 01/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 81.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "random", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "maddpg", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0002 · S_B(easy→hard policy) = 0.0001

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 0 | 0 | 100 | 0.00 | 57.78 | 0.00 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 0.00 | 99.75 | 0.00 | 132 |
| hard_to_hard | random | 50 | 0 | 0 | 100 | 0.00 | 57.88 | 0.00 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 0.00 | 99.80 | 0.00 | 113 |
| easy_to_hard | random | 50 | 0 | 0 | 100 | 0.00 | 57.93 | 0.00 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 0.00 | 99.90 | 0.00 | 72 |

# vdn_maddpg_scale81 — MADDPG + reward ×81 (valid)

Config: `VALUE_ALGO=maddpg`, `REWARD_SCALE=81`, `BASE_MIX_PROB=0`. S_B = **0.0002** (hard 0.0002 / easy 0.0001).

## Kết quả
- **Thua 100% ở cả 6 dòng**, kể cả trước random; kill 0% ở mọi dòng.
- Hard vs base: death 99.8%, 113 bước; easy (transfer) vs base: death 99.9%, 72 bước.
- Hard vs random: thua 100%, death 57.9%, đủ 500 bước; easy vs random thua 100%.

## Nguyên nhân khả dĩ
- Khi reward scale ×81, critic output lớn → actor loss `−Q(s, soft-hist)` có gradient rất lớn, actor bị đẩy ra khỏi vùng hành vi hợp lệ ngay từ đầu; khác với TD learning (chỉ scale target), actor-critic khuếch đại cả gradient policy.
- So sánh trực tiếp: với VDN/QMIX, scale ×81 **cứu** hội tụ (0.029→0.210, 0.252→0.433); với MADDPG nó **phá** hoàn toàn. Đây là khác biệt bản chất giữa TD và deterministic policy gradient.
- Bản không scale (`vdn_maddpg_rand` 0.006) dù sao vẫn có easy policy mạnh; bản scale mất luôn cả easy.

## Kết luận
- MADDPG rời rạc (histogram critic) **không cạnh tranh** trong bài này: hard training phân kỳ ở cả 2 cấu hình.
- Không đốt thêm GPU cho MADDPG. Giữ trong report như một thuật toán đã thử với phân tích: kiến trúc chạy đúng (export hợp lệ, eval 6 dòng) nhưng không hội tụ ở setting hard.

### qmix_scale81_combat — QMIX reward x81 + action mask + attack reward 0.4

family: value-based · algorithm: QMIX  
protocol: valid (baseline-free training)  
opponent: random  
account: phongnguyen0301 · kernel: `phongnguyen0301/value-qmix-scale81-combat` · version: v1  
pulled: 06:21 02/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": 0.0, "REWARD_SCALE": 81.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -1.0, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": -0.02, "ACTION_MASK": true, "ATK_REWARD": 0.4, "APPROACH_COEF": 0.05, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "random", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qmix", "DETERMINISTIC_EVAL": false}`  
training: 55.0 min  
S_B(hard policy) = 0.0001 · S_B(easy→hard policy) = 0.0001

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 0 | 0 | 100 | 0.00 | 55.43 | 0.00 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 0.00 | 100.00 | 0.00 | 39 |
| hard_to_hard | random | 50 | 0 | 24 | 76 | 0.00 | 5.33 | 0.00 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 0.00 | 99.93 | 0.00 | 81 |
| easy_to_hard | random | 50 | 0 | 0 | 100 | 0.00 | 57.53 | 0.00 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 0.00 | 99.93 | 0.00 | 67 |

# vdn_qmix_scale81_combat — QMIX ×81 + combat preset (valid)

Config: `VALUE_ALGO=qmix`, `REWARD_SCALE=81`, `ACTION_MASK=True`, `ATK_REWARD=0.4`, đối thủ random. S_B = **0.00007** — sụp hoàn toàn.

## Kết quả
- **Thua 100% ở cả 6 dòng, kill 0% ở mọi dòng.**
- Hard vs base: death 99.9%, 81 bước; easy/transfer vs base: chết 99.9%, 67 bước.
- **Thua cả random:** hard vs random thua 76% (draw 24%, kill 0); easy vs random thua 100%; transfer vs random thua 100%.

## Nguyên nhân
- `qmix_scale81` (0.433) là cực trị nhọn: thêm bất kỳ thay đổi nào (nopen, step, fast, Double-Q, và nay là mask + atk 0.4) đều làm Q_mix bão hoà → argmax sụp về một hành vi cố định, kill = 0.
- Mask tấn công làm hành vi “không đánh” càng dễ rơi vào: Q của các action đánh bị đẩy về −1e9 khi không có địch kề, và policy không bao giờ học cách tiến vào tầm.
- Đây là lần sụp thứ 5 của nhánh QMIX ×81 — xác nhận không thể chuyển preset combat sang value-based theo cách tương tự policy-based.

## Kết luận
- **Combat preset (mask + atk 0.4 + reward chiến đấu) chỉ hiệu quả với actor-critic**: MAPPO `rand_combat` 0.940, IPPO self-play combat 0.923, MADDPG combat 0.86–0.97.
- Value-based dừng ở `qmix_scale81` (0.433); không đầu tư thêm GPU cho các biến thể combat của VDN/QMIX.
- Vẫn chạy nốt `vdn_scale81_eps` và `vdn_rand_qmix_nopen_step01` để hoàn thiện bảng so sánh.

### qmix_combat — QMIX + full combat preset (no reward scale)

family: value-based · algorithm: QMIX  
protocol: valid (baseline-free training)  
opponent: random  
account: phongnguyen0301 · kernel: `phongnguyen0301/value-qmix-combat` · version: v1  
pulled: 10:44 02/12/26  
config: `{"EASY_MINUTES": 25.0, "HARD_MINUTES": 30.0, "BASE_MIX_PROB": 0.0, "STEP_REWARD": -0.002, "REWARD_SCALE": 1.0, "DOUBLE_Q": false, "VDN_LR": 0.0002, "VDN_BATCH": 8, "VDN_TRAIN_EVERY": 4, "VDN_WARMUP": 64, "VDN_REPLAY": 512, "EPS_END": 0.05, "EPS_DECAY_STEPS": 50000, "DEAD_PENALTY": -0.2, "HP_SHAPING": 0.0, "GREEN_SHAPING": 0.0, "ENEMY_HP_SHAPING": 0.0, "ADV_SHAPING": 0.0, "FOCUS_SHAPING": 0.0, "ATTACK_PENALTY": 0.0, "ACTION_MASK": true, "ATK_REWARD": 0.4, "APPROACH_COEF": 0.4, "BASE_KL_COEF": 0.0, "QTRAN_OPT_WEIGHT": 1.0, "QTRAN_NOPT_WEIGHT": 0.1, "OPPONENT_MODE": "random", "SNAPSHOT_EVERY": 5, "SELFPLAY_START": 2, "POOL_SIZE": 5, "RANDOM_MIX": 0.2, "INIT_HARD_FROM_EASY": false, "INIT_FROM_BASE": false, "CRITIC_MODE": "global", "VALUE_ALGO": "qmix", "DETERMINISTIC_EVAL": false}`  
training: 55.1 min  
S_B(hard policy) = 0.0000 · S_B(easy→hard policy) = 0.0000

| experiment | opponent | ep | W | D | L | kill % | death % | K/D | len |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| easy_to_easy | random | 20 | 0 | 0 | 100 | 0.00 | 55.43 | 0.00 | 500 |
| easy_to_easy | base_policy | 20 | 0 | 0 | 100 | 0.00 | 100.00 | 0.00 | 39 |
| hard_to_hard | random | 50 | 0 | 0 | 100 | 0.00 | 57.53 | 0.00 | 500 |
| hard_to_hard | base_policy | 50 | 0 | 0 | 100 | 0.00 | 99.95 | 0.00 | 58 |
| easy_to_hard | random | 50 | 0 | 0 | 100 | 0.00 | 57.53 | 0.00 | 500 |
| easy_to_hard | base_policy | 50 | 0 | 0 | 100 | 0.00 | 99.95 | 0.00 | 58 |

# vdn_qmix_combat — QMIX + combat preset (no reward scale) (valid)

Config: `VALUE_ALGO=qmix`, `ACTION_MASK=True`, `ATK_REWARD=0.4`, `DEAD_PENALTY=-0.2`, `STEP_REWARD=-0.002`, `APPROACH_COEF=0.4`, `ATTACK_PENALTY=0.0`, đối thủ random. S_B = **0.00005** — sụp hoàn toàn.

## Kết quả
- **Thua 100% ở cả 6 dòng, kill 0% mọi dòng.**
- Hard vs base: death 99.95%, 58 bước; easy/transfer vs base: chết 99.95%, 58 bước.
- **Thua cả random:** hard/easy/transfer vs random đều thua 100% (draw 0), death 55–58%.

## So sánh 3 thuật toán với cùng combat preset
| thuật toán | S_B | kill (base) | kết luận |
|---|---|---|---|
| MAPPO | **0.940** | 100% (40 bước) | preset phát huy tối đa |
| VDN | 0.434 | 0% (toàn draw) | policy không tấn công |
| QMIX | **0.00005** | 0% | sụp cả trước random |

- Cùng một reward/mask, khoảng cách 4 bậc độ lớn → **giới hạn nằm ở thuật toán value-based**, không phải ở thiết kế reward.
- QMIX tệ hơn VDN: mixer bão hoà khi Q của action đánh bị mask −1e9 và thưởng đánh 0.4 xuất hiện thưa → Q_tot lệch, argmax chọn hành vi chết.

## Kết luận (gần chung cuộc)
- Combat preset **không dùng được cho value-based** ở bất kỳ biến thể nào đã thử: VDN, QMIX (có/không scale81), kể cả khi bỏ scale.
- Value-based dừng ở `qmix_scale81` 0.433; đang chờ `qplex_combat` để đóng lại hoàn toàn (dự kiến cũng thấp).
- Hướng cải thiện duy nhất còn lại cho value-based: đổi cơ chế học (ví dụ distributional/dueling, hoặc bỏ mask) — ngoài phạm vi thời gian hiện tại.

