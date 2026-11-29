# Proven Play debrief: Southeast Asia as the 2027 spearhead market (the sales director's proposal)

Run `cmp-sea-all-in-s3-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 3.

## Findings (ranked by euro impact)

- **F1 [interaction, high, round 1]** US book compounds: Harbor Ridge cuts effort to 90, Tallgrass holds flat list prices, customers defer open separator orders, and the US margin is 18% at 15% duty versus 31% at 5%.  
  Actors: harbor_ridge, us_customers, us_competitor. Data: `us_separator_orders_open.csv`, `events_log.csv#2026-10-22-26`, `harbor_ridge_monthly.csv#last6`
- **F2 [weakness, high, round 1]** Incentives conflict with the plan. The sales director's bonus is weighted 60% on US bookings through Harbor Ridge. SEA quotas are flat, new hires get no commission for six months, and the accelerator applies only in North America.  
  Actors: sales_org. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `decisions.csv#spearhead-southeast-asia`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#New-market accelerator`
- **F3 [weakness, high, round 1]** SEA entry is thin. The plan rests on one Singapore team, while a regional rival already runs an HCMC service centre and plans rebates and service lock-ins. Vireon lacks the local service commitments that tender buyers need.  
  Actors: sea_competitor, sea_customers. Data: `company_profile.csv#Southeast Asia`, `events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`
- **F4 [weakness, high, round 3]** The full EUR 6M is committed to SEA before demand is secured. SEA buyers are running a dual-source tender and deferring orders, and competitor rebates reduce the advantage of a team build with no commission support.  
  Actors: sea_customers, sea_competitor, sales_org. Data: `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia new hires`
- **F5 [weakness, medium, round 1]** Three US service contracts have lapsed after discount requests, and renewal pressure is already visible. A discount-led reaction would add cost.  
  Actors: us_customers. Data: `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `LEDGER:service_renewals`
- **F6 [weakness, medium, round 1]** Brno is below the tripwire. US separator hours sit at 376 against the 400 target, the recorded 410 reading is stale, and the backfill has not restored hours, so the tripwire should be treated as fired.  
  Actors: operations. Data: `brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `LEDGER:brno`, `LEDGER:instrument_drift`
- **F7 [opportunity, medium, round 1]** SEA has a cost advantage. Singapore and Vietnam enter at 0% duty under trade agreements while the US pays 15%, and SEA price is at par, so a scaled local service presence could convert it.  
  Actors: sea_customers, trade_policy. Data: `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Price position against local competitors`
- **F8 [opportunity, medium, round 1]** Price protection on the four accounts that asked is a low-cost lever against the US margin gap and the deferral pressure. It is the cheapest move available on the US side.  
  Actors: harbor_ridge, us_customers. Data: `events_log.csv#2026-10-22-26`, `us_separator_orders_open.csv`
- **F9 [interaction, medium, round 2]** The trigger thresholds do not match. The decision revisits at a US duty below 5%, but the tariff instrument revisits at 10%, so the switch could fire late.  
  Actors: trade_policy. Data: `decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`
- **F10 [interaction, medium, round 2]** The Harbor Ridge 3% growth rebate is paid from the international growth budget. If US growth recovers, part of the EUR 6M funds the US, so the budget split is not clean.  
  Actors: harbor_ridge, sales_org. Data: `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`
- **F11 [opportunity, low, round 3]** The US spearhead case is not near triggering. The duty reading is 15.1%, far from the 5% tripwire, and the tariff-end probability sits below the weakened threshold.  
  Actors: trade_policy. Data: `instruments.csv#tariffs-end-probability`, `decisions.csv#spearhead-southeast-asia`, `LEDGER:tariffs_end_probability_pct`
- **F12 [opportunity, high, round 2]** The US duty gap is the largest recoverable US item. It is worth more than the defence spend, so policy watch should stay tied to the bulletin rather than to the SEA budget.  
  Actors: us_customers, trade_policy. Data: `us_separator_orders_open.csv#us_separators_at_5pct`, `us_separator_orders_open.csv#us_separators_at_15pct`, `instruments.csv#tariffs-end-probability`

## Decision points

- **Fund SEA in gated tranches, not the full EUR 6M, with local HCMC service commitments and an accelerator fix before the rest is released.** by Dec 2026 review, on signal: Harbor Ridge effort and SEA tender shortlist status in the dual-source tender window
- **Approve price protection on the four accounts and a US-specific spend line to restore Harbor Ridge effort.** by Dec 2026 review, on signal: Harbor Ridge selling effort and open separator order releases
- **Confirm Brno restoration or escalate the backfill.** by Dec 2026 review, on signal: Weekly Brno US assembly hours against the 400 target
- **Decide whether to re-arm the US spearhead switch on the duty trigger.** by Next tariff bulletin cycle, on signal: US effective duty on EU process equipment and pumps

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| What tariff does the US charge on EU process equipment? | The US trade bulletin | below 10 | 10 to 15 | 15 or more | Tariff reaches 10% |
| Are Brno US separator assembly hours at the 400 h/week target? | Brno weekly assembly hours for US orders (Oskari Laine report) | 400 or more for two consecutive weekly readings | below 400 with a rising trend | below 400 on any reading (already breached at 376) | Dec 2026 review |
| Probability that US tariffs on EU goods end within 12 months | Prediction market price, public | below 40 | 40 to 70 | 70 or more | Above 70% (proposal) |
| Is Harbor Ridge restoring selling effort on Vireon? | Harbor Ridge written effort reports | effort at 100 | effort held at 90 | any further cut or further accounts moved to Tallgrass | Price protection decision |

## How to strengthen the move

- Pair the SEA build with a commission fix: a new-market accelerator for SEA regional teams, so SEA bookings pay as North American bookings do.
- Close the HCMC service gap first, with local service commitments in writing for the tender window.
- Ring-fence the Harbor Ridge rebate from the spearhead budget so SEA money cannot fund the US.
- Approve price protection on the four accounts now, to slow the Tallgrass shift and stop further deferrals.
- Align the spearhead trigger to the 10% instrument threshold so the switch is not late.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 385,420,493 | +0.86M | +0.86M |
| After round 1 | 376,999,450 | -8.42M | -7.56M |
| After round 2 | 375,585,502 | -1.41M | -8.98M |
| After round 3 | 376,006,287 | +0.42M | -8.55M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +859,972 |
| 1 | harbor_ridge | `hr_effort_index` | -1,930,344 |
| 1 | us_competitor | `us_win_rate_pct` | -1,497,426 |
| 1 | sea_competitor | `sea_volume_change_pct` | -605,917 |
| 1 | us_customers | `us_volume_change_pct` | -1,599,670 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -431,290 |
| 1 | sea_customers | `sea_volume_change_pct` | -828,583 |
| 1 | sales_org | `sales_effort_sea_index` | -638,046 |
| 1 | operations | `brno_us_hours_week` | +2,397 |
| 1 | vireon | `sea_spend_eur_m` | +404,602 |
| 1 | vireon | `us_spend_eur_m` | -1,296,765 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | harbor_ridge | `hr_effort_index` | +0 |
| 2 | us_competitor | `us_win_rate_pct` | -845,670 |
| 2 | sea_competitor | `sea_volume_change_pct` | -344,670 |
| 2 | sea_customers | `sea_volume_change_pct` | +0 |
| 2 | sales_org | `sales_effort_sea_index` | -223,607 |
| 2 | operations | `brno_us_hours_week` | +0 |
| 3 | sea_competitor | `sea_volume_change_pct` | +300,545 |
| 3 | us_customers | `us_volume_change_pct` | +420,785 |
| 3 | us_customers | `us_service_renewal_rate_pct` | +0 |
| 3 | sea_customers | `sea_volume_change_pct` | -300,545 |
| 3 | sales_org | `sales_effort_sea_index` | +0 |
| 3 | operations | `brno_us_hours_week` | +0 |
| | **Total** | | **-8,554,234** |

By actor: us_competitor -2.34M; harbor_ridge -1.93M; us_customers -1.61M; sea_customers -1.13M; vireon -0.89M; sales_org -0.86M; sea_competitor -0.65M; operations +0.00M; vireon_move +0.86M

Lever effects: 34 valid, 0 invalid (100.0% valid); control tried 0 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 0 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: none.

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,410,001; Southeast Asia EUR 1,221,879.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge tells Vireon in writing that it will cut selling effort on Vireon US separators and pumps to 90 from December 2026, and will push price-competitive alternatives, until Vireon approves price protection for the four accounts and a US-specific spend line in the 2027 plan. (`decisions.csv#spearhead-southeast-asia`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices through Q1 2027 and sells directly against Vireon's 12% pump surcharge. Our US sales team targets Vireon-quoted accounts in Harbor Ridge and other pipelines from December 2026, leading with our 8-week lead time from the second plant. We make no SEA move. (`spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `decisions.csv#spearhead-southeast-asia`)
- **Regional pump makers in Southeast Asia**: Within three months, my Singapore, Jakarta and HCMC teams offer key water-treatment and food-processing distributors a volume-linked rebate and a free service-visit bundle, keeping list price at par. We also lock multi-year service renewals in our existing accounts. (`decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_market_comparison.csv#Existing presence`, `company_profile.csv#Southeast Asia`, `events_log.csv#2026-02-01-11`)
- **Vireon's US customers (water utilities, food processors)**: Our US purchasing team will hold renewals and defer open separator orders for the next three months. We will ask for renewal discounts and price protection on the four accounts that raised it before any order is released. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `events_log.csv#2026-10-22-26`, `decisions.csv#spearhead-southeast-asia`)
- **Water utilities and food processors in Southeast Asia**: Over Dec 2026 to Feb 2027, our procurement teams in Singapore, Jakarta and Ho Chi Minh City run a dual-source tender. We shortlist Vireon alongside the regional pump maker with the Ho Chi Minh City service centre, and we defer non-urgent 2027 Vireon orders until local service commitments are confirmed. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `events_log.csv#2026-11-16-34`)
- **Trade policy and regulators (US, EU, ASEAN)**: No change to US duties or SEA procurement rules in the next three months. Hold the US duty at 15% on EU separators and pumps, keep the Singapore, Vietnam and trade-agreement treatment as is, and watch the tariff bulletin and prediction market for any move. (`decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `events_log.csv#2026-11-15-33`, `events_log.csv#2026-11-16-34`)
- **Vireon's sales organisation (sales director and regional teams)**: Regional sales teams shift selling time from Southeast Asia to North American deals from Dec 2026, where the 1.5x accelerator applies. SEA effort index falls about 10 points from month 0; SEA hires are deprioritised while they sit in the no-commission period. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Sales leadership bonus`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations triggers the Brno-assembly tripwire review now. Aino Niemi restores US separator assembly to 400 h/week by Dec 2026 through overtime and reassigning fitters, and opens requisitions to backfill the two fitters who left in November. Oskari Laine reports weekly hours to the Dec 2026 review. (`brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`)

*World update:* The EUR 6M SEA spearhead is proposed while the US stays at a 15.1% duty, 18% margin versus 31% at 5%, and Brno hours at 376 against a 400 target. Harbor Ridge, US customers, SEA customers and sales staff all react negatively within the next quarter.
- Chain decisions.csv -> sales_org -> sea_customers -> sea_competitor: The SEA-only decision leaves SEA quotas flat and new hires unpaid, so sales effort shifts. SEA customers run a tender and the competitor bundles rebates, compounding the SEA volume drop.
- Chain trade_policy -> us_customers -> harbor_ridge -> us_competitor: The held 15% duty keeps the US price gap. Customers defer orders and ask for price protection, Harbor Ridge cuts effort, and Tallgrass targets the same accounts.
- Chain us_customers -> harbor_ridge -> sales_org: Lower US volume cuts Harbor Ridge commission, and the 1.5x accelerator pushes sales staff to North America, so the US book loses both channel and internal effort at once.
- Chain operations -> us_competitor -> us_customers: Brno hours below 400 raise US lead times while Tallgrass offers 8-week lead times, so lead time becomes a further reason for customers to switch.

*Surprise for next round:* Harbor Ridge signs a distribution agreement with Tallgrass Pump Works for the open US separator accounts, moving the four price-protection customers to a competitor. (plausible because: Harbor Ridge has said it will push price-competitive alternatives, and Tallgrass already wins 52 losses in the joint pipeline.)

*Vireon responds:* Staged hybrid: EUR 4M SEA, EUR 2M US defence, price protection on four accounts, Brno back to 400 h/week.. Change course if: Effective US duty falls below 5%, or Brno sustains at least 400 h/week for four weeks, or Harbor Ridge is not protected and losses continue; then move more budget back to the US or SEA as warranted.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps Vireon selling effort at 90 through Feb 2027 and does not restore it until Vireon approves price protection for the four accounts and a US-specific spend line in the 2027 plan. Harbor Ridge pushes Tallgrass and other price-competitive lines on accounts already moved. (`harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `events_log.csv#2026-10-22-26`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass keeps US list prices flat through Q1 2027 and sells directly against Vireon's 12% pump surcharge. From December 2026 the US sales team targets Vireon-quoted accounts in the Harbor Ridge and other pipelines, leading with the 8-week lead time from the second plant. We make no Southeast Asia move. (`events_log.csv#2026-05-14-13`, `events_log.csv#2025-07-01-5`, `events_log.csv#2026-03-01-12`, `spearhead_market_comparison.csv#Price position against local competitors`, `us_pipeline_deals.csv#summary`, `decisions.csv#spearhead-southeast-asia`)
- **Regional pump makers in Southeast Asia**: Within three months, our Singapore, Jakarta and HCMC teams offer key water-treatment and food-processing distributors a volume-linked rebate and a free service-visit bundle, keeping list price at par. We lock multi-year service renewals in existing accounts and contest the Dec 2026 to Feb 2027 dual-source tender with HCMC service commitments. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Price position against local competitors`, `assumptions.csv#sea-demand`)
- **Vireon's US customers (water utilities, food processors)**: US purchasing holds renewals and defers open separator orders for three months from December 2026. No order is released until Vireon grants renewal discounts and price protection on the four accounts that asked. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `events_log.csv#2026-10-22-26`, `decisions.csv#spearhead-southeast-asia`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Jakarta and HCMC procurement run a dual-source tender from Dec 2026 to Feb 2027. Vireon is shortlisted alongside the regional pump maker with the HCMC service centre. Non-urgent 2027 Vireon orders are deferred until local service commitments are confirmed. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Market growth for dosing pumps`, `assumptions.csv#sea-demand`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold current trade policy for the next three months: keep the US duty at 15% on EU process equipment and pumps, and keep Singapore and Vietnam at 0% under the trade agreements. No change to ASEAN procurement rules. Watch the US tariff bulletin and the prediction market. (`decisions.csv#spearhead-southeast-asia`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `instruments.csv#tariff-rate`, `instruments.csv#tariffs-end-probability`, `events_log.csv#2026-11-15-33`, `assumptions.csv#us-tariffs-stay-high`)
- **Vireon's sales organisation (sales director and regional teams)**: Regional sales teams keep Southeast Asia effort below normal, moving the freed selling time to North American deals in Vireon-quoted accounts from December 2026. SEA hires stay deprioritised. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations restores Brno US separator assembly to 400 h/week by Dec 2026 via overtime and reassigning fitters (Aino Niemi), and opens backfill requisitions for the two November leavers. Oskari Laine reports weekly hours to the Dec 2026 review. (`brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `instrument_readings.csv#brno-assembly-hours-4`)

*World update:* EUR 6M SEA spearhead proposed while US duty stays 15.1% (margin 18% vs 31% at 5%) and Brno US hours sit at 376 vs 400. Harbor Ridge is cutting effort to 90 and has a Tallgrass deal. US and SEA customers defer orders. Sales staff shift to North America.
- Chain harbor_ridge -> us_customers -> us_competitor: Harbor Ridge holds effort at 90 until price protection is approved. US customers hold renewals and defer orders. Four accounts go to Tallgrass, which then pitches lead time against Vireon-quoted deals.
- Chain operations -> harbor_ridge -> us_competitor: Brno hours below 400 slow US separator delivery. Vireon cannot offer lead time against Tallgrass's 8-week lead, which strengthens Tallgrass's pitch and weakens Harbor Ridge's case for restoring effort.
- Chain sales_org -> sea_competitor -> sea_customers: Sales shifts SEA effort to North America. The rival's rebate and HCMC service centre fill the gap, and SEA buyers defer 2027 orders and run a dual-source tender that excludes Vireon's missing local service.
- Chain trade_policy -> us_competitor -> harbor_ridge: Holding the 15% duty keeps EU pumps priced above local US makers. Tallgrass exploits that gap, and Harbor Ridge pushes price-competitive lines, compounding US share loss.
- Chain harbor_ridge -> incentive_plan_2027: The 3% Harbor Ridge rebate is paid from the international growth budget, so US retention pressure would draw on the SEA spearhead money.

*Surprise for next round:* Brno backfill fails: hours fall again to about 360 in the next weekly reading, and US separator orders slip, pushing Harbor Ridge to move more accounts to Tallgrass. (plausible because: Hours fell from 406 to 372 when two fitters left, headcount is 373 and the fitter count is 10. Requisitions are open but not filled.)

*Vireon responds:* Staged hybrid: EUR 4M SEA, EUR 2M US defence, price protection on four accounts, Brno restored to 400 h/week with verified weekly readings.. Change course if: US effective duty falls below 5% (per sales proposal trigger), or Brno hours hold at or above 400 for consecutive verified weeks, or the SEA tender is lost in Feb 2027.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge holds selling effort on Vireon at 90 through Feb 2027. Effort returns to 100 only after Vireon grants price protection on the four accounts and a US-specific spend line. Until then we push Tallgrass and other price-competitive lines on accounts already moved, and we do not lead Vireon quotes. (`harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `decisions.csv#spearhead-southeast-asia`)
- **Tallgrass Pump Works and other US local makers**: From December 2026, Tallgrass's US sales team targets Vireon-quoted accounts in Harbor Ridge and other pipelines, leading with our 8-week lead time from the second plant. We hold US list prices flat through Q1 2027 and quote directly against Vireon's 12% pump surcharge. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: From Dec 2026, our Singapore, Jakarta and HCMC teams offer key water-treatment and food-processing distributors a volume-linked rebate and a free service-visit bundle at list price parity. We lock multi-year service renewals in existing accounts and contest the Dec 2026 to Feb 2027 dual-source tender with HCMC service commitments. (`company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Existing presence`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: US purchasing holds the four price-protection accounts' open separator orders and all lifecycle renewals for three months from December 2026. No order or renewal is released until Vireon grants renewal discounts and price protection on the four accounts that asked. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `decisions.csv#spearhead-southeast-asia`)
- **Water utilities and food processors in Southeast Asia**: Run the Dec 2026 to Feb 2027 dual-source tender across Singapore, Jakarta and HCMC. Shortlist Vireon with the regional pump maker that has an HCMC service centre. Defer non-urgent 2027 Vireon orders until Vireon confirms local service commitments in writing. (`events_log.csv#2026-02-01-11`, `assumptions.csv#sea-demand`, `spearhead_market_comparison.csv#Market growth for dosing pumps`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold current trade policy for the next three months. Keep the US duty at 15% on EU process equipment and pumps, keep Singapore and Vietnam at 0% under the trade agreements, and make no change to ASEAN procurement rules. Monitor the US tariff bulletin and the prediction market. (`tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `instruments.csv#tariff-rate`, `instruments.csv#tariffs-end-probability`, `events_log.csv#2026-11-15-33`)
- **Vireon's sales organisation (sales director and regional teams)**: Hold SEA selling effort at 85 (below normal) from December 2026. Redirect the freed time to North American deals on Vireon-quoted accounts, where the 1.5x accelerator applies. Defer SEA hires while they sit in the no-commission period. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Sales leadership bonus`, `events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations restores Brno US separator assembly to 400 h/week (from the 376 reading on 2026-11-23) through overtime and reassigning fitters, led by Aino Niemi, starting this week. Backfill requisitions for the two November leavers stay open. Oskari Laine reports weekly hours to the Dec 2026 review, and the tripwire is treated as breached. (`brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `events_log.csv#2026-09-25-21`, `headcount_monthly.csv#Brno`, `instrument_readings.csv#brno-assembly-hours-4`)

*World update:* The EUR 6M SEA spearhead proposal is in play while the US duty stays at 15.1% (margin 18% vs 31% at 5%) and Brno US hours sit at 376 vs 400. Harbor Ridge holds effort at 90, US customers defer orders, and SEA buyers run a tender.
- Chain harbor_ridge -> us_competitor -> us_customers: Harbor Ridge pushes Tallgrass lines on moved accounts, Tallgrass targets remaining Vireon-quoted deals on price and lead time, and US customers hold orders until price protection is granted.
- Chain sea_competitor -> sea_customers -> sales_org: The regional pump maker's rebates and HCMC service bundle shortlist Vireon in the dual-source tender, SEA buyers defer 2027 orders, and sales cuts SEA effort, which weakens the spearhead before it starts.
- Chain sales_org -> harbor_ridge: The 1.5x accelerator pulls selling time to North America, but the sales director's 60% bonus on Harbor Ridge bookings gives him a direct stake in restoring Harbor Ridge effort, which requires price protection.
- Chain operations -> us_customers: Brno hours restored toward 400 h/week make US separator orders deliverable, which is the supply condition US customers need before they release orders.
- Chain trade_policy -> us_competitor -> sea_customers: The hold on 15% US duty keeps Vireon priced 12% above Tallgrass, while stable 0% SEA treatment keeps SEA price at par, so the case for SEA is intact but the US price gap persists.

*Vireon responds:* Stay the course with the staged hybrid for now; hold levers until Brno and Harbor Ridge signals are verified.. Change course if: Verified weekly Brno hours at or above 400 for three consecutive weeks and Harbor Ridge restores effort to 100 (shift toward SEA); or the effective US duty falls below 5% (shift toward US, as the sales director's trigger implies).
