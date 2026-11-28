# Alternatives compared in euros, paired by seed against hold

Typed plays, seeds 1, 2, 3, 4, 5, 6, 7, 8, 3 rounds, `anthropic/claude-haiku-5.5`, same 8 actors; only the move changes. Each move is compared with the `hold` reference move (the EUR 6M not spent) on the same seed, so reactions that happen anyway cancel. Euros: 24-month gross margin from `sim/world.py`, re-simulated at summary time from each run's final lever state (`sim/engine.vs_hold`). REV_PER_EUR (revenue per spearhead euro) is an ungrounded constant (3 by default), so the ranking is also shown under 1..5.

## Move minus hold, 24-month gross margin (EUR)

| Move | Seeds | Mean | Min | Max | Bootstrap 90% of the mean | Seeds beating hold | Month-23 run-rate vs hold, mean EUR/month [min, max] |
|---|---|---|---|---|---|---|---|
| sea-all-in | 8 | -1.31M | -3.96M | +1.90M | [-2.52M, +0.01M] | 3 of 8 | +373,541 [+213,163, +508,043] |
| sea-all-in-defend | 8 | +0.18M | -4.76M | +4.44M | [-1.23M, +1.54M] | 4 of 8 | +409,728 [+169,188, +638,091] |
| us-all-in | 8 | -2.32M | -6.30M | +0.07M | [-3.59M, -1.14M] | 1 of 8 | +296,032 [+56,118, +453,893] |
| split | 8 | +2.80M | -2.83M | +8.45M | [+1.13M, +4.46M] | 7 of 8 | +528,229 [+249,273, +803,236] |
| staged | 8 | +0.61M | -1.10M | +4.24M | [-0.27M, +1.63M] | 4 of 8 | +368,695 [+161,841, +589,945] |

Per seed (move minus hold, EUR M):

| Move | s1 | s2 | s3 | s4 | s5 | s6 | s7 | s8 |
|---|---|---|---|---|---|---|---|---|
| sea-all-in | +0.23M | +1.73M | -2.72M | -3.28M | -2.29M | +1.90M | -3.96M | -2.09M |
| sea-all-in-defend | +4.44M | -0.13M | -0.72M | -4.76M | +0.78M | +0.61M | -0.10M | +1.36M |
| us-all-in | -4.38M | +0.07M | -0.58M | -3.71M | -6.30M | -1.89M | -0.59M | -1.16M |
| split | +8.45M | +3.07M | +3.63M | -2.83M | +3.54M | +2.12M | +1.56M | +2.85M |
| staged | -1.10M | +4.24M | -0.33M | -0.56M | -0.07M | +2.13M | +0.28M | +0.33M |

## Ranking under the revenue-per-euro sweep (mean of move minus hold)

| REV_PER_EUR | sea-all-in | sea-all-in-defend | us-all-in | split | staged | Ranking |
|---|---|---|---|---|---|---|
| 1 | -4.14M (0/8 > 0) | -3.02M (1/8 > 0) | -4.44M (0/8 > 0) | -0.00M (5/8 > 0) | -1.31M (1/8 > 0) | hold > split > staged > sea-all-in-defend > sea-all-in > us-all-in |
| 2 | -2.72M (2/8 > 0) | -1.42M (1/8 > 0) | -3.37M (0/8 > 0) | +1.41M (7/8 > 0) | -0.35M (2/8 > 0) | split > hold > staged > sea-all-in-defend > sea-all-in > us-all-in |
| 3 | -1.31M (3/8 > 0) | +0.18M (4/8 > 0) | -2.32M (1/8 > 0) | +2.80M (7/8 > 0) | +0.61M (4/8 > 0) | split > staged > sea-all-in-defend > hold > sea-all-in > us-all-in |
| 4 | +0.10M (3/8 > 0) | +1.78M (7/8 > 0) | -1.28M (3/8 > 0) | +4.19M (7/8 > 0) | +1.58M (8/8 > 0) | split > sea-all-in-defend > staged > sea-all-in > hold > us-all-in |
| 5 | +1.50M (6/8 > 0) | +3.38M (7/8 > 0) | -0.25M (4/8 > 0) | +5.58M (7/8 > 0) | +2.54M (8/8 > 0) | split > sea-all-in-defend > staged > sea-all-in > hold > us-all-in |

Same full ranking at every value 1..5: **False**. Same top move at every value: **False**. Same order among the moves (hold left out): **False**. Values where the mean beats hold: sea-all-in 4, 5; sea-all-in-defend 3, 4, 5; us-all-in none; split 2, 3, 4, 5; staged 3, 4, 5.

## Each move vs the SEA proposal (sea-all-in), same seed

| Move | Mean difference | Min | Max | Bootstrap 90% | Seeds where it beats the proposal |
|---|---|---|---|---|---|
| sea-all-in-defend | +1.49M | -1.86M | +4.21M | [+0.03M, +2.88M] | 5 of 8: s1, s3, s5, s7, s8 |
| us-all-in | -1.01M | -4.61M | +3.37M | [-2.65M, +0.64M] | 3 of 8: s3, s7, s8 |
| split | +4.11M | +0.22M | +8.22M | [+2.41M, +5.75M] | 8 of 8: s1, s2, s3, s4, s5, s6, s7, s8 |
| staged | +1.92M | -1.33M | +4.24M | [+0.94M, +2.82M] | 7 of 8: s2, s3, s4, s5, s6, s7, s8 |

## Stable responses: waterfall drivers (actor x lever) in at least 75% of seeds

Euros here are each driver's waterfall line vs no reaction (path-dependent; quote totals, not single lines). 'Also under hold' marks a driver that recurs without the move too: a response to the situation, not to the move.

| Move | Actor | Lever | Seeds | Median EUR | Sign (neg/pos) | Also under hold |
|---|---|---|---|---|---|---|
| hold | harbor_ridge | hr_effort_index | 8 of 8 | -1.87M | 8/0 | - |
| hold | us_competitor | us_win_rate_pct | 8 of 8 | -1.46M | 8/0 | - |
| hold | sea_customers | sea_volume_change_pct | 8 of 8 | -1.05M | 8/0 | - |
| hold | sea_competitor | sea_volume_change_pct | 8 of 8 | -0.30M | 8/0 | - |
| hold | us_customers | us_service_renewal_rate_pct | 8 of 8 | -0.25M | 8/0 | - |
| hold | operations | brno_us_hours_week | 6 of 8 | +0.01M | 0/6 | - |
| sea-all-in | us_competitor | us_win_rate_pct | 8 of 8 | -1.41M | 8/0 | yes |
| sea-all-in | vireon | us_spend_eur_m | 8 of 8 | -1.36M | 8/0 | no |
| sea-all-in | sales_org | sales_effort_sea_index | 8 of 8 | -1.00M | 8/0 | no |
| sea-all-in | us_customers | us_volume_change_pct | 8 of 8 | -0.99M | 8/0 | no |
| sea-all-in | sea_customers | sea_volume_change_pct | 8 of 8 | -0.97M | 8/0 | yes |
| sea-all-in | vireon_move | sea_spend_eur_m | 8 of 8 | +0.86M | 0/8 | no |
| sea-all-in | sea_competitor | sea_volume_change_pct | 8 of 8 | -0.56M | 8/0 | yes |
| sea-all-in | vireon | sea_spend_eur_m | 8 of 8 | +0.55M | 0/8 | no |
| sea-all-in | us_customers | us_service_renewal_rate_pct | 8 of 8 | -0.43M | 8/0 | yes |
| sea-all-in | harbor_ridge | hr_effort_index | 8 of 8 | -0.22M | 4/4 | yes |
| sea-all-in | operations | brno_us_hours_week | 8 of 8 | +0.06M | 0/8 | yes |
| sea-all-in-defend | us_competitor | us_win_rate_pct | 8 of 8 | -2.26M | 8/0 | yes |
| sea-all-in-defend | harbor_ridge | hr_effort_index | 8 of 8 | +1.44M | 2/6 | yes |
| sea-all-in-defend | us_customers | us_volume_change_pct | 8 of 8 | -1.13M | 8/0 | no |
| sea-all-in-defend | sea_customers | sea_volume_change_pct | 8 of 8 | -1.00M | 8/0 | yes |
| sea-all-in-defend | vireon_move | sea_spend_eur_m | 8 of 8 | +0.86M | 0/8 | no |
| sea-all-in-defend | sales_org | sales_effort_sea_index | 8 of 8 | -0.82M | 8/0 | no |
| sea-all-in-defend | sea_competitor | sea_volume_change_pct | 8 of 8 | -0.64M | 8/0 | yes |
| sea-all-in-defend | sales_org | us_win_rate_pct | 8 of 8 | +0.62M | 0/8 | no |
| sea-all-in-defend | us_customers | us_service_renewal_rate_pct | 8 of 8 | -0.43M | 8/0 | yes |
| sea-all-in-defend | operations | brno_us_hours_week | 8 of 8 | +0.05M | 1/7 | yes |
| us-all-in | vireon_move | us_spend_eur_m | 8 of 8 | -3.35M | 8/0 | no |
| us-all-in | vireon | us_spend_eur_m | 7 of 8 | +1.64M | 0/7 | no |
| us-all-in | us_competitor | us_win_rate_pct | 8 of 8 | -1.54M | 8/0 | yes |
| us-all-in | us_customers | us_volume_change_pct | 8 of 8 | -1.52M | 8/0 | no |
| us-all-in | vireon | sea_spend_eur_m | 7 of 8 | -1.08M | 7/0 | no |
| us-all-in | sea_customers | sea_volume_change_pct | 8 of 8 | -0.80M | 8/0 | yes |
| us-all-in | us_customers | us_service_renewal_rate_pct | 8 of 8 | -0.54M | 8/0 | yes |
| us-all-in | sea_competitor | sea_volume_change_pct | 8 of 8 | -0.51M | 8/0 | yes |
| us-all-in | operations | brno_us_hours_week | 8 of 8 | +0.13M | 0/8 | yes |
| us-all-in | harbor_ridge | hr_effort_index | 8 of 8 | -0.06M | 4/4 | yes |
| split | harbor_ridge | hr_effort_index | 8 of 8 | +1.83M | 1/7 | yes |
| split | us_competitor | us_win_rate_pct | 8 of 8 | -1.80M | 8/0 | yes |
| split | vireon_move | us_spend_eur_m | 8 of 8 | -1.38M | 8/0 | no |
| split | sales_org | us_win_rate_pct | 8 of 8 | +0.76M | 0/8 | no |
| split | us_customers | us_volume_change_pct | 7 of 8 | -0.66M | 7/0 | no |
| split | sales_org | sales_effort_sea_index | 8 of 8 | -0.66M | 8/0 | no |
| split | sea_competitor | sea_volume_change_pct | 7 of 8 | -0.64M | 7/0 | yes |
| split | vireon_move | sea_spend_eur_m | 8 of 8 | +0.50M | 0/8 | no |
| split | us_customers | us_service_renewal_rate_pct | 8 of 8 | -0.50M | 8/0 | yes |
| split | sea_customers | sea_volume_change_pct | 8 of 8 | -0.44M | 5/3 | yes |
| split | operations | brno_us_hours_week | 8 of 8 | +0.16M | 0/8 | yes |
| staged | us_competitor | us_win_rate_pct | 8 of 8 | -1.70M | 8/0 | yes |
| staged | sea_customers | sea_volume_change_pct | 8 of 8 | -1.08M | 8/0 | yes |
| staged | sea_competitor | sea_volume_change_pct | 8 of 8 | -0.71M | 8/0 | yes |
| staged | us_customers | us_volume_change_pct | 6 of 8 | -0.58M | 6/0 | no |
| staged | sales_org | us_win_rate_pct | 6 of 8 | +0.52M | 0/6 | no |
| staged | sales_org | sales_effort_sea_index | 8 of 8 | -0.39M | 8/0 | no |
| staged | vireon_move | sea_spend_eur_m | 8 of 8 | +0.36M | 0/8 | no |
| staged | us_customers | us_service_renewal_rate_pct | 8 of 8 | -0.13M | 8/0 | yes |
| staged | operations | brno_us_hours_week | 8 of 8 | +0.04M | 0/8 | yes |

## Per run: traceability and euro checks

| Run | Numbers traced | Missing citations | Under 90% | `engine.check_transcript` |
|---|---|---|---|---|
| cmp-hold-s1-typed | 92.9% of 14 | 0 | no | ok |
| cmp-hold-s2-typed | 100.0% of 19 | 1 | no | ok |
| cmp-hold-s3-typed | 100.0% of 14 | 0 | no | ok |
| cmp-hold-s4-typed | 95.5% of 22 | 0 | no | ok |
| cmp-hold-s5-typed | 100.0% of 12 | 0 | no | ok |
| cmp-hold-s6-typed | 95.5% of 22 | 0 | no | ok |
| cmp-hold-s7-typed | 94.4% of 18 | 0 | no | ok |
| cmp-hold-s8-typed | 94.7% of 19 | 0 | no | ok |
| cmp-sea-all-in-s1-typed | 93.9% of 33 | 0 | no | ok |
| cmp-sea-all-in-s2-typed | 100.0% of 18 | 0 | no | ok |
| cmp-sea-all-in-s3-typed | 100.0% of 18 | 2 | no | ok |
| cmp-sea-all-in-s4-typed | 100.0% of 19 | 0 | no | ok |
| cmp-sea-all-in-s5-typed | 100.0% of 14 | 0 | no | ok |
| cmp-sea-all-in-s6-typed | 100.0% of 17 | 0 | no | ok |
| cmp-sea-all-in-s7-typed | 100.0% of 17 | 0 | no | ok |
| cmp-sea-all-in-s8-typed | 100.0% of 33 | 1 | no | ok |
| cmp-sea-all-in-defend-s1-typed | 100.0% of 17 | 1 | no | ok |
| cmp-sea-all-in-defend-s2-typed | 88.2% of 17 | 0 | **yes** | ok |
| cmp-sea-all-in-defend-s3-typed | 100.0% of 20 | 1 | no | ok |
| cmp-sea-all-in-defend-s4-typed | 100.0% of 14 | 0 | no | ok |
| cmp-sea-all-in-defend-s5-typed | 100.0% of 23 | 2 | no | ok |
| cmp-sea-all-in-defend-s6-typed | 100.0% of 24 | 0 | no | ok |
| cmp-sea-all-in-defend-s7-typed | 88.9% of 18 | 0 | **yes** | ok |
| cmp-sea-all-in-defend-s8-typed | 90.0% of 10 | 0 | no | ok |
| cmp-us-all-in-s1-typed | 80.0% of 15 | 0 | **yes** | ok |
| cmp-us-all-in-s2-typed | 100.0% of 29 | 0 | no | ok |
| cmp-us-all-in-s3-typed | 95.7% of 23 | 0 | no | ok |
| cmp-us-all-in-s4-typed | 93.3% of 15 | 1 | no | ok |
| cmp-us-all-in-s5-typed | 84.0% of 25 | 0 | **yes** | ok |
| cmp-us-all-in-s6-typed | 96.3% of 27 | 0 | no | ok |
| cmp-us-all-in-s7-typed | 100.0% of 22 | 0 | no | ok |
| cmp-us-all-in-s8-typed | 95.2% of 21 | 0 | no | ok |
| cmp-split-s1-typed | 96.4% of 28 | 0 | no | ok |
| cmp-split-s2-typed | 100.0% of 23 | 0 | no | ok |
| cmp-split-s3-typed | 100.0% of 21 | 0 | no | ok |
| cmp-split-s4-typed | 95.7% of 23 | 0 | no | ok |
| cmp-split-s5-typed | 100.0% of 17 | 1 | no | ok |
| cmp-split-s6-typed | 86.7% of 15 | 0 | **yes** | ok |
| cmp-split-s7-typed | 82.4% of 17 | 0 | **yes** | ok |
| cmp-split-s8-typed | 93.5% of 31 | 0 | no | ok |
| cmp-staged-s1-typed | 88.9% of 18 | 0 | **yes** | ok |
| cmp-staged-s2-typed | 83.3% of 18 | 0 | **yes** | ok |
| cmp-staged-s3-typed | 85.7% of 21 | 1 | **yes** | ok |
| cmp-staged-s4-typed | 90.9% of 22 | 0 | no | ok |
| cmp-staged-s5-typed | 90.9% of 11 | 1 | no | ok |
| cmp-staged-s6-typed | 93.1% of 29 | 2 | no | ok |
| cmp-staged-s7-typed | 90.0% of 10 | 0 | no | ok |
| cmp-staged-s8-typed | 91.7% of 36 | 1 | no | ok |

Runs under 90% traced: 9 of 48.

## Robustness rows ($0, re-simulated from the recorded final levers)

*Adaptive* = as played (Vireon's company turns may reallocate the budget). *Fixed spend* = the same final levers with the spend levers forced back to the move's own allocation. *Without s1* drops those seeds.

| Move minus hold | Adaptive | Adaptive without s1 | Fixed spend | Fixed spend without s1 |
|---|---|---|---|---|
| sea-all-in | -1.31M [-2.52M, +0.01M], 3/8 > 0 | -1.53M [-2.84M, -0.10M], 2/7 > 0 | -0.04M [-1.23M, +1.16M], 5/8 > 0 | -0.18M [-1.53M, +1.16M], 4/7 > 0 |
| sea-all-in-defend | +0.18M [-1.23M, +1.54M], 4/8 > 0 | -0.42M [-1.75M, +0.56M], 3/7 > 0 | +0.55M [-0.75M, +1.81M], 5/8 > 0 | -0.00M [-1.17M, +0.95M], 4/7 > 0 |
| us-all-in | -2.32M [-3.59M, -1.14M], 1/8 > 0 | -2.02M [-3.39M, -0.83M], 1/7 > 0 | -2.78M [-4.04M, -1.62M], 0/8 > 0 | -2.55M [-3.95M, -1.30M], 0/7 > 0 |
| split | +2.80M [+1.13M, +4.46M], 7/8 > 0 | +1.99M [+0.51M, +3.09M], 6/7 > 0 | +2.82M [+1.24M, +4.44M], 7/8 > 0 | +2.03M [+0.70M, +3.07M], 6/7 > 0 |
| staged | +0.61M [-0.27M, +1.63M], 4/8 > 0 | +0.86M [-0.06M, +1.94M], 4/7 > 0 | +1.58M [+0.71M, +2.53M], 7/8 > 0 | +1.68M [+0.69M, +2.73M], 6/7 > 0 |

| Pair (same seed) | Adaptive | Adaptive without s1 | Fixed spend | Fixed spend without s1 |
|---|---|---|---|---|
| sea-all-in minus sea-all-in-defend | -1.49M [-2.88M, -0.03M], wins 3/8 (s2, s4, s6) | -1.10M [-2.57M, +0.34M], wins 3/7 (s2, s4, s6) | -0.59M [-2.18M, +1.12M], wins 3/8 (s2, s4, s6) | -0.18M [-1.90M, +1.57M], wins 3/7 (s2, s4, s6) |
| sea-all-in minus us-all-in | +1.01M [-0.64M, +2.65M], wins 5/8 (s1, s2, s4, s5, s6) | +0.49M [-1.10M, +2.11M], wins 4/7 (s2, s4, s5, s6) | +2.74M [+0.89M, +4.56M], wins 6/8 (s1, s2, s4, s5, s6, s8) | +2.37M [+0.35M, +4.37M], wins 5/7 (s2, s4, s5, s6, s8) |
| sea-all-in minus split | -4.11M [-5.75M, -2.41M], wins 0/8 | -3.52M [-5.04M, -1.95M], wins 0/7 | -2.86M [-4.73M, -0.90M], wins 2/8 (s4, s6) | -2.21M [-4.00M, -0.32M], wins 2/7 (s4, s6) |
| sea-all-in minus staged | -1.92M [-2.82M, -0.94M], wins 1/8 (s1) | -2.39M [-3.01M, -1.74M], wins 0/7 | -1.62M [-2.23M, -1.03M], wins 1/8 (s1) | -1.86M [-2.44M, -1.38M], wins 0/7 |
| sea-all-in-defend minus us-all-in | +2.50M [+0.63M, +4.57M], wins 5/8 (s1, s5, s6, s7, s8) | +1.60M [+0.14M, +3.28M], wins 4/7 (s5, s6, s7, s8) | +3.33M [+1.64M, +5.21M], wins 8/8 | +2.54M [+1.17M, +4.12M], wins 7/7 |
| sea-all-in-defend minus split | -2.61M [-3.26M, -2.00M], wins 0/8 | -2.41M [-3.06M, -1.83M], wins 0/7 | -2.27M [-2.94M, -1.64M], wins 0/8 | -2.03M [-2.66M, -1.44M], wins 0/7 |
| sea-all-in-defend minus staged | -0.43M [-2.14M, +1.36M], wins 3/8 (s1, s5, s8) | -1.28M [-2.60M, -0.01M], wins 2/7 (s5, s8) | -1.03M [-2.65M, +0.60M], wins 3/8 (s1, s3, s8) | -1.68M [-3.15M, -0.23M], wins 2/7 (s3, s8) |
| us-all-in minus split | -5.11M [-7.47M, -3.05M], wins 0/8 | -4.01M [-5.71M, -2.56M], wins 0/7 | -5.60M [-7.86M, -3.61M], wins 0/8 | -4.58M [-6.29M, -3.13M], wins 0/7 |
| us-all-in minus staged | -2.93M [-4.03M, -1.87M], wins 0/8 | -2.88M [-4.12M, -1.67M], wins 0/7 | -4.36M [-5.81M, -2.91M], wins 0/8 | -4.23M [-5.93M, -2.59M], wins 0/7 |
| split minus staged | +2.18M [+0.28M, +4.31M], wins 5/8 (s1, s3, s5, s7, s8) | +1.13M [-0.27M, +2.51M], wins 4/7 (s3, s5, s7, s8) | +1.24M [-0.68M, +3.23M], wins 5/8 (s1, s3, s5, s7, s8) | +0.35M [-1.29M, +1.91M], wins 4/7 (s3, s5, s7, s8) |

## Harbor Ridge and the sales org, per seed

Final `hr_effort_index` level (100 = today; data bound 89.9 to 110.1), the waterfall euros of Harbor Ridge's effort line, the sales org's `us_win_rate_pct` line, and the final US pump duty.

| Move | Quantity | s1 | s2 | s3 | s4 | s5 | s6 | s7 | s8 |
|---|---|---|---|---|---|---|---|---|---|
| hold | HR effort level | 90.0 | 89.9 | 89.9 | 94.0 | 90.0 | 89.9 | 95.0 | 89.9 |
| hold | HR effort EUR | -1.85M | -1.90M | -1.95M | -1.13M | -1.93M | -1.81M | -1.01M | -1.95M |
| hold | sales org US win-rate EUR | +0.18M | +0.00M | +0.00M | +0.45M | +0.00M | +0.00M | +0.00M | +0.97M |
| hold | final spend SEA / US (EUR M) | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| hold | US pump duty % | 15.0 | 15.0 | 15.0 | 15.0 | 15.0 | 15.0 | 15.0 | 15.0 |
| sea-all-in | HR effort level | 90.0 | 110.0 | 90.0 | 102.0 | 90.0 | 110.0 | 95.0 | 110.0 |
| sea-all-in | HR effort EUR | -1.93M | +1.80M | -1.93M | +0.70M | -1.90M | +1.80M | -1.13M | +1.61M |
| sea-all-in | sales org US win-rate EUR | +1.27M | +0.00M | +0.00M | +0.00M | +0.90M | +0.00M | +0.00M | +0.00M |
| sea-all-in | final spend SEA / US (EUR M) | 4 / 2 | 4 / 2 | 4 / 2 | 0 / 6 | 1 / 5 | 3.5 / 2.5 | 4.5 / 1.5 | 4 / 2 |
| sea-all-in | US pump duty % | 15.0 | 15.0 | 15.0 | 15.0 | 15.0 | 15.0 | 15.0 | 15.0 |
| sea-all-in-defend | HR effort level | 110.1 | 110.1 | 95.0 | 89.9 | 108.0 | 102.5 | 107.5 | 110.0 |
| sea-all-in-defend | HR effort EUR | +1.81M | +1.81M | -0.89M | -1.70M | +1.45M | +0.73M | +1.43M | +1.60M |
| sea-all-in-defend | sales org US win-rate EUR | +0.94M | +0.39M | +1.42M | +0.46M | +0.48M | +0.48M | +0.75M | +1.27M |
| sea-all-in-defend | final spend SEA / US (EUR M) | 6 / 0 | 4 / 2 | 4 / 2 | 4 / 2 | 6 / 0 | 6 / 0 | 6 / 0 | 4 / 2 |
| sea-all-in-defend | US pump duty % | 15.0 | 15.0 | 15.0 | 15.0 | 15.0 | 15.0 | 15.0 | 15.0 |
| us-all-in | HR effort level | 90.0 | 110.1 | 110.0 | 90.0 | 90.0 | 104.0 | 110.0 | 95.0 |
| us-all-in | HR effort EUR | -1.55M | +2.04M | +1.90M | -2.09M | -2.02M | +0.86M | +1.73M | -0.99M |
| us-all-in | sales org US win-rate EUR | +0.00M | +0.00M | +0.00M | +0.44M | +0.00M | +0.64M | +0.31M | +0.00M |
| us-all-in | final spend SEA / US (EUR M) | 0 / 6 | 4 / 2 | 4 / 2 | 3 / 3 | 2.5 / 3.5 | 2 / 4 | 2 / 4 | 2 / 4 |
| us-all-in | US pump duty % | 15.0 | 15.0 | 15.0 | 15.0 | 15.0 | 15.0 | 15.0 | 15.0 |
| split | HR effort level | 105.0 | 110.1 | 110.0 | 95.0 | 110.0 | 110.1 | 110.0 | 110.1 |
| split | HR effort EUR | +1.03M | +1.68M | +1.88M | -0.54M | +1.88M | +1.78M | +1.88M | +1.90M |
| split | sales org US win-rate EUR | +0.92M | +0.84M | +0.68M | +0.41M | +0.73M | +0.79M | +0.85M | +0.63M |
| split | final spend SEA / US (EUR M) | 4 / 2 | 3.5 / 2.5 | 3.5 / 2.5 | 2.5 / 3.5 | 3.5 / 2.5 | 4.5 / 1.5 | 3.5 / 2.5 | 3.5 / 2.5 |
| split | US pump duty % | 10.0 | 15.0 | 15.0 | 15.0 | 15.0 | 15.0 | 15.0 | 15.0 |
| staged | HR effort level | 89.9 | 110.0 | 90.0 | 100.0 | 100.0 | 110.1 | 100.0 | 100.0 |
| staged | HR effort EUR | -1.95M | +1.80M | -1.83M | +0.00M | +0.00M | +1.81M | +0.00M | +0.00M |
| staged | sales org US win-rate EUR | +0.28M | +0.00M | +0.18M | +1.04M | +0.00M | +0.52M | +0.53M | +0.84M |
| staged | final spend SEA / US (EUR M) | 6 / 0 | 2.5 / 0 | 2.5 / 0 | 6 / 0 | 6 / 0 | 6 / 0 | 2.5 / 0 | 2.5 / 0 |
| staged | US pump duty % | 15.0 | 15.0 | 15.0 | 15.0 | 15.0 | 15.0 | 15.0 | 15.0 |

Failed plays: none.
