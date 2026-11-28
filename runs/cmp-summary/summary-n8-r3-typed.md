# Alternatives compared in euros, paired by seed against hold

Typed plays, seeds 1, 2, 3, 4, 5, 6, 7, 8, 3 rounds, `anthropic/claude-haiku-5.5`, same 8 actors; only the move changes. Each move is compared with the `hold` reference move (the EUR 6M not spent) on the same seed, so reactions that happen anyway cancel. Euros: 24-month gross margin from `sim/world.py`, re-simulated at summary time from each run's final lever state (`sim/engine.vs_hold`). REV_PER_EUR (revenue per spearhead euro) is an ungrounded constant (3 by default), so the ranking is also shown under 1..5.

## Move minus hold, 24-month gross margin (EUR)

| Move | Seeds | Mean | Min | Max | Bootstrap 90% of the mean | Seeds beating hold | Month-23 run-rate vs hold, mean EUR/month [min, max] |
|---|---|---|---|---|---|---|---|
| sea-all-in | 8 | -1.31M | -3.96M | +1.90M | [-2.52M, +0.01M] | 3 of 8 | +373,541 [+213,163, +508,043] |
| us-all-in | 8 | -2.32M | -6.30M | +0.07M | [-3.59M, -1.14M] | 1 of 8 | +296,032 [+56,118, +453,893] |
| split | 8 | +2.80M | -2.83M | +8.45M | [+1.13M, +4.46M] | 7 of 8 | +528,229 [+249,273, +803,236] |
| staged | 8 | +0.61M | -1.10M | +4.24M | [-0.27M, +1.63M] | 4 of 8 | +368,695 [+161,841, +589,945] |

Per seed (move minus hold, EUR M):

| Move | s1 | s2 | s3 | s4 | s5 | s6 | s7 | s8 |
|---|---|---|---|---|---|---|---|---|
| sea-all-in | +0.23M | +1.73M | -2.72M | -3.28M | -2.29M | +1.90M | -3.96M | -2.09M |
| us-all-in | -4.38M | +0.07M | -0.58M | -3.71M | -6.30M | -1.89M | -0.59M | -1.16M |
| split | +8.45M | +3.07M | +3.63M | -2.83M | +3.54M | +2.12M | +1.56M | +2.85M |
| staged | -1.10M | +4.24M | -0.33M | -0.56M | -0.07M | +2.13M | +0.28M | +0.33M |

## Ranking under the revenue-per-euro sweep (mean of move minus hold)

| REV_PER_EUR | sea-all-in | us-all-in | split | staged | Ranking |
|---|---|---|---|---|---|
| 1 | -4.14M (0/8 > 0) | -4.44M (0/8 > 0) | -0.00M (5/8 > 0) | -1.31M (1/8 > 0) | hold > split > staged > sea-all-in > us-all-in |
| 2 | -2.72M (2/8 > 0) | -3.37M (0/8 > 0) | +1.41M (7/8 > 0) | -0.35M (2/8 > 0) | split > hold > staged > sea-all-in > us-all-in |
| 3 | -1.31M (3/8 > 0) | -2.32M (1/8 > 0) | +2.80M (7/8 > 0) | +0.61M (4/8 > 0) | split > staged > hold > sea-all-in > us-all-in |
| 4 | +0.10M (3/8 > 0) | -1.28M (3/8 > 0) | +4.19M (7/8 > 0) | +1.58M (8/8 > 0) | split > staged > sea-all-in > hold > us-all-in |
| 5 | +1.50M (6/8 > 0) | -0.25M (4/8 > 0) | +5.58M (7/8 > 0) | +2.54M (8/8 > 0) | split > staged > sea-all-in > hold > us-all-in |

Same full ranking at every value 1..5: **False**. Same top move at every value: **False**. Same order among the moves (hold left out): **True**. Values where the mean beats hold: sea-all-in 4, 5; us-all-in none; split 2, 3, 4, 5; staged 3, 4, 5.

## Each move vs the SEA proposal (sea-all-in), same seed

| Move | Mean difference | Min | Max | Bootstrap 90% | Seeds where it beats the proposal |
|---|---|---|---|---|---|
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

Runs under 90% traced: 7 of 40.

Failed plays: none.
