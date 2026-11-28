# Counterplay debrief: Southeast Asia as the 2027 spearhead market (the sales director's proposal)

Run `cmp-sea-all-in-s5-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 5.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** The SEA plan works against its own incentives. SEA quotas are flat with no accelerator, new SEA hires earn no commission for six months, and the sales director's bonus is weighted toward US bookings. The SEA build-out has no internal owner.  
  Actors: sales_org, sea_customers. Data: `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#New-market accelerator`, `decisions.csv#spearhead-southeast-asia`
- **F2 [weakness, high, round 1]** US price exposure is the largest near-term cash risk. Four open accounts want price protection, and price is the main reason for lost US deals. US separator margin falls sharply when the duty stays at 15% instead of 5%.  
  Actors: us_customers, harbor_ridge. Data: `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `LEDGER:us_separators_at_5pct`, `LEDGER:us_separators_at_15pct`
- **F3 [interaction, high, round 2]** Harbor Ridge's incentive falls as US spend is cut. Its 3% rebate is paid from the international budget, which the plan does not fund, and recent US volume growth is negative. Competitors are winning its accounts, as Juniper Reach and Brindlemoor moved orders to Tallgrass.  
  Actors: harbor_ridge, us_competitor, sales_org. Data: `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `us_pipeline_deals.csv#summary`
- **F4 [opportunity, high, round 1]** The real SEA gap is local service, not price or duty. Singapore and Vietnam carry 0% duty and Vireon is at par on price. A regional rival opened an HCMC service centre, and utilities are splitting awards until Vireon names local coverage. Naming Jakarta and HCMC coverage is the lever, using the application engineering line.  
  Actors: sea_competitor, sea_customers. Data: `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`
- **F5 [weakness, high, round 1]** Brno is below the 400 h/week tripwire at 376 h, with fitter losses. The decision log still shows the 410 reading from October, so the trigger was not acted on in time. Hiring also risks adding cost if US order flow keeps falling.  
  Actors: operations, us_customers. Data: `brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `LEDGER:brno`
- **F6 [interaction, medium, round 2]** US service contracts are lapsing after discount requests, and three have lapsed. Renewals remain at risk until price terms are decided by end Q1 2027, so further lapses are likely if no terms are granted.  
  Actors: us_customers, harbor_ridge. Data: `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `events_log.csv#2026-10-22-26`, `LEDGER:service_renewals`
- **F7 [weakness, medium, round 1]** The plan's only revisit trigger is a US duty below 5%, but the duty is 15.1%. A tariff-end market odds reading exists, yet nothing ties it to a review before the 2027 budget locks. The SEA-first case rests on tariffs staying high.  
  Actors: trade_policy, sales_org. Data: `decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `events_log.csv#2026-11-15-33`, `LEDGER:tariffs_end_probability_pct`, `assumptions.csv#us-tariffs-stay-high`
- **F8 [opportunity, medium, round 2]** SEA demand supports the spend. Dosing-pump market growth is 8-11% a year in SEA against 5-6% in the US, and the 0% ASEAN duty applies to Singapore and Vietnam. The SEA demand assumption is load-bearing and must be tracked.  
  Actors: sea_customers, sea_competitor. Data: `spearhead_market_comparison.csv#Market growth for dosing pumps`, `assumptions.csv#sea-demand`, `tariff_schedule.csv#Vietnam-7`

## Decision points

- **Grant or refuse price protection and renewal discounts for the four open US accounts and at-risk service contracts.** by End Q1 2027, on signal: Open separator orders still on hold and further service contract lapses after the 2026-Q4 lapse.
- **Release SEA sales and service spend in tranches, gated on named Jakarta and HCMC service coverage and references in writing.** by Feb 2027, before the 2027 budget locks, on signal: Vireon names Jakarta and HCMC service staff and references, and utilities stop splitting awards.
- **Fix SEA incentives (accelerator or new-hire commission) so the SEA build-out has an internal owner.** by Before the 2027 budget locks, on signal: Incentive plan terms set for SEA quotas and new hires.
- **Fund the Harbor Ridge 3% rebate outside the cut US budget, or set its cost explicitly.** by Before the 2027 budget locks, on signal: Harbor Ridge's written request and monthly US volume growth.
- **Rebalance the SEA/US split and confirm Brno as the US assembly site.** by Feb 2027 review, on signal: Brno weekly hours against 400 h/week, and the duty and tariff-end readings.

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| What tariff does the US charge on EU process equipment? | The US trade bulletin | below 10 | 10 to 15 | 15 or more | Tariff reaches 10% |
| Probability that US tariffs on EU goods end within 12 months | Prediction market price, public | below 40 | 40 to 70 | 70 or more | Above 70% (proposal) |
| Brno assembly hours for US orders per week | brno_assembly_hours_weekly.csv, read weekly from December (live reading, not the decision log) | at or above 400 h/week | assumption: 380 to 399 h/week | assumption: below 380 h/week | Hours fall below 400 a week (decisions.csv#brno-assembly) |

## How to strengthen the move

- Pair the SEA spend with a SEA accelerator or new-hire commission so the sales org has a reason to sell there.
- Name Jakarta and HCMC service staff and references in writing early, so split SEA awards can be won back.
- Add a US trigger to the Feb 2027 review, tied to the duty reading and the tariff-end odds.
- Set Brno hiring against live US order flow, and treat the 410 reading in the decision log as stale.
- Put the Harbor Ridge rebate into the budget line so the plan carries its cost.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 385,420,493 | +0.86M | +0.86M |
| After round 1 | 381,294,734 | -4.13M | -3.27M |
| After round 2 | 377,982,709 | -3.31M | -6.58M |
| After round 3 | 376,927,767 | -1.05M | -7.63M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +859,972 |
| 1 | us_competitor | `us_win_rate_pct` | -869,518 |
| 1 | sea_competitor | `sea_volume_change_pct` | -414,291 |
| 1 | us_customers | `us_volume_change_pct` | -977,196 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -431,290 |
| 1 | sea_customers | `sea_volume_change_pct` | -785,242 |
| 1 | sales_org | `sales_effort_sea_index` | -967,508 |
| 1 | sales_org | `us_win_rate_pct` | +903,562 |
| 1 | operations | `brno_us_hours_week` | +162,624 |
| 1 | vireon | `sea_spend_eur_m` | +477,033 |
| 1 | vireon | `us_spend_eur_m` | -1,223,933 |
| 2 | harbor_ridge | `hr_effort_index` | -1,897,504 |
| 2 | us_competitor | `us_win_rate_pct` | +0 |
| 2 | sea_competitor | `sea_volume_change_pct` | -339,756 |
| 2 | sea_customers | `sea_volume_change_pct` | +0 |
| 2 | operations | `brno_us_hours_week` | +0 |
| 2 | vireon | `sea_spend_eur_m` | +368,929 |
| 2 | vireon | `us_spend_eur_m` | -1,443,693 |
| 2 | vireon | `us_price_protection_accounts` | +0 |
| 3 | us_competitor | `us_win_rate_pct` | -381,241 |
| 3 | sea_competitor | `sea_volume_change_pct` | +137,978 |
| 3 | sales_org | `us_win_rate_pct` | +0 |
| 3 | operations | `brno_us_hours_week` | +0 |
| 3 | vireon | `sea_spend_eur_m` | +0 |
| 3 | vireon | `us_spend_eur_m` | -811,679 |
| 3 | vireon | `us_price_protection_accounts` | +0 |
| | **Total** | | **-7,632,754** |

By actor: vireon -2.63M; harbor_ridge -1.90M; us_customers -1.41M; us_competitor -1.25M; sea_customers -0.79M; sea_competitor -0.62M; sales_org -0.06M; operations +0.16M; vireon_move +0.86M

Lever effects: 31 valid, 0 invalid (100.0% valid); control tried 0 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 0 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: none.

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,605,119; Southeast Asia EUR 1,138,155.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps selling Vireon at current effort (no lever change). Within 3 months (Dec 2026 to Feb 2027), we press Vireon in writing to fund price protection for the four accounts that asked for it and to reopen the US spearhead question before 2027 budgets lock. We also ask that the 3% growth rebate be paid from a budget that does not cut US spend. (`decisions.csv#spearhead-southeast-asia`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds its US list prices through Feb 2027 and runs a targeted win-back campaign in Dec 2026 to Feb 2027 on accounts where Vireon's 12% US pump surcharge is in play. Sales reps lead with our 8-week lead time and no tariff surcharge. Vireon's US pursuit may thin as its budget shifts to Southeast Asia, so we focus on open US pipeline deals. (`decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Price position against local competitors`, `us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`)
- **Regional pump makers in Southeast Asia**: Hold list price at par and do not match any Vireon discount. In Dec 2026 to Feb 2027, the Singapore team, with Jakarta and HCMC staff, signs multi-year service and distributor renewals with water-treatment and food-processing accounts, and moves field service engineers into HCMC accounts before Vireon's team expands. (`spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: Hold open separator orders and renew service contracts only with discount or price protection. Purchasing asks Vireon for price protection for the four Harbor Ridge accounts and a discount for renewals, decided by end of Q1 2027. (`decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Keep Vireon shortlisted but stop awarding new 2027 SEA tenders on the strength of the Singapore team alone. Ask Vireon for named local service coverage and references in Jakarta and Ho Chi Minh City. Split new awards with the regional pump maker that opened an HCMC service centre until Vireon proves local service. (`events_log.csv#2026-02-01-11`, `events_log.csv#2026-11-16-34`, `company_profile.csv#Southeast Asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: No change to US duty settings in the next three months. Keep the 15% duty on EU process equipment and pumps, and keep the 0% ASEAN treatment for Singapore and Vietnam under the trade agreements. Publish the next US trade bulletin on its 31-day cycle with no relief signal. (`decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-15-33`, `instruments.csv#tariffs-end-probability`, `instruments.csv#tariff-rate`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`)
- **Vireon's sales organisation (sales director and regional teams)**: Over the next three months, the regional sales teams shift selling time from Southeast Asia to North American deals, where the 1.5x accelerator applies. Singapore, Jakarta and Ho Chi Minh City keep serving existing SEA accounts at flat standard commission, with no new prospecting push. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Sales leadership bonus`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi, with Brno plant management) restores Brno US separator assembly to at least 400 h/week by February 2027: open requisitions for the two November fitter vacancies plus the 10th-to-12th fitter gap, and approve overtime. Brno assembly is reviewed weekly from December. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `instrument_readings.csv#brno-assembly-hours-4`, `meetings.csv#brno-capacity`)

*World update:* Vireon moves about EUR 6M to Southeast Asia and gives the US no spearhead spend. Sales pay pulls effort to North America, four open US accounts want price protection, and three service contracts have lapsed. Brno hours (376) sit below the 400 tripwire. The US duty is 15.1%, far from the 5% revisit point.
- Chain sales_org -> sea_customers -> sea_competitor: The 1.5x accelerator and 60% US bonus weight move selling time to North America. SEA prospecting stalls, customers split awards with a rival that has HCMC service, and the rival locks in multi-year service deals.
- Chain us_customers -> harbor_ridge -> us_competitor: Zero US spend and open price-protection requests make US buyers hold orders. Harbor Ridge presses Vireon in writing, while Tallgrass runs a win-back on the surcharge accounts, compounding US volume and win-rate loss.
- Chain trade_policy -> us_competitor -> us_customers: No duty relief keeps the 12% surcharge in play. Price is the top loss reason, so Tallgrass targets those deals and buyers push for price protection and renewal discounts.
- Chain us_customers -> operations: Held US orders lower separator demand, yet Operations plans to restore Brno hours to 400 with overtime and hires. If orders stay soft, the hiring spend buys little output.

*Surprise for next round:* Two more Brno separator fitters resign in Q1 2027 after overtime is approved, so US assembly hours fall back below 380 a week. (plausible because: Two fitters already left in November and the team fell from 12 to 10. Headcount shows 5 leavers in November, and the Brno roster is already down from 12 to 10 fitters.)

*Vireon responds:* Split 4M SEA / 2M US; restore Brno to 400h/week; keep SEA build-out gated on named local service in Jakarta and HCMC.. Change course if: Effective US duty falls below 5% (the revisit trigger), or Brno sustains at least 400h for four weeks, or SEA wins show named local service coverage in Jakarta and HCMC.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge cuts its selling effort on Vireon by 10 points from Dec 2026, moving that time to non-Vireon lines and to open US pipeline deals. It presses Vireon in writing for price protection on the four accounts and for the 3% rebate to be funded outside the cut US budget. (`incentive_plan_2027.csv#Distributor rebate`, `decisions.csv#spearhead-southeast-asia`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `company_profile.csv#Harbor Ridge commercial model`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass keeps list prices flat through Feb 2027 and extends its Dec 2026 to Feb 2027 win-back campaign to open US pipeline deals where Vireon's 12% pump surcharge is in play. Reps lead with 8-week lead time and no tariff surcharge. (`us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-05-14-13`)
- **Regional pump makers in Southeast Asia**: Hold list price at par and match no Vireon discount. Singapore, Jakarta and HCMC teams sign multi-year service and distributor renewals with water-treatment and food-processing accounts in Dec 2026 to Feb 2027, and move field service engineers into HCMC accounts before Vireon's team expands. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Existing presence`, `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Price position against local competitors`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: Purchasing keeps the four Harbor Ridge accounts' open separator orders on hold and renews US service contracts only with a discount or price protection. Decision due by end Q1 2027. Renewals proceed only if Vireon grants one of these terms. (`events_log.csv#2026-10-22-26`, `decisions.csv#spearhead-southeast-asia`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Keep Vireon shortlisted but award no new 2027 SEA tenders on Singapore-team coverage alone. Split new awards with the HCMC-service regional pump maker until Vireon names Jakarta and HCMC service coverage and references in writing. Review awards after Vireon delivers them. (`events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`, `assumptions.csv#sea-demand`, `spearhead_market_comparison.csv#Market growth for dosing pumps`, `incentive_plan_2027.csv#Southeast Asia quotas`, `company_profile.csv#Southeast Asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duty settings at 15% on EU process equipment and pumps for the next three months. Keep 0% ASEAN treatment for Singapore and Vietnam. Publish the next US trade bulletin on its 31-day cycle with no relief signal. (`tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `instruments.csv#tariff-rate`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-15-33`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales holds SEA selling effort at the current reduced level (sales_effort_sea_index 85) with no new SEA prospecting push. Singapore, Jakarta and HCMC serve existing accounts and renewals at flat commission. US reps concentrate on open North American pipeline to earn the 1.5x accelerator, with Harbor Ridge deals first. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia new hires`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi, Brno plant management) opens requisitions for the two November fitter vacancies and the 10th-to-12th fitter gap, approves overtime, and backfills the two Q1 2027 resignations. Brno US hours go back to at least 400 h/week by February 2027, reviewed weekly from December. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `events_log.csv#2026-09-25-21`, `headcount_monthly.csv#Brno`, `instrument_readings.csv#brno-assembly-hours-4`, `meetings.csv#brno-capacity`)

*World update:* Vireon moves EUR 6M to Southeast Asia with no US spearhead spend. Sales pay pulls effort to North America, four US accounts want price protection, and three service contracts have lapsed. Brno hours (376) sit below the 400 tripwire. The US duty is 15.1%, far from the 5% revisit point.
- Chain sales_org -> harbor_ridge -> us_customers -> us_competitor: The rebate is paid from the international budget that SEA spend draws down, and the 1.5x accelerator pays only in North America. Harbor Ridge cuts effort, US customers hold orders, and Tallgrass gains price-led wins.
- Chain sea_competitor -> sea_customers -> sales_org: The HCMC-service rival locks renewals and utilities split new awards until Vireon names local service. Flat SEA quotas and no prospecting leave no sales push to close the gap.
- Chain operations -> us_customers: Brno hours below 400 with fitter attrition raise US delivery risk, which keeps customers waiting on separator orders and reinforces their price-protection demands.
- Chain trade_policy -> us_competitor -> us_customers: The 15% duty keeps Vireon priced above local makers. Price is the leading loss reason, so Tallgrass pressure and customer price-protection demands compound.

*Surprise for next round:* Juniper Reach and Brindlemoor move their open separator orders to Tallgrass in Jan 2027, citing price and 8-week lead time, and Harbor Ridge reports the loss to Vireon. (plausible because: Price is the top loss reason, Tallgrass offers 8-week lead times, and four accounts are already waiting on price protection with Brno below tripwire.)

*Vireon responds:* Rebalance to SEA 2M / US 4M, grant price protection to the four Harbor Ridge accounts, and gate US spend on Brno returning to 400 h/week.. Change course if: Change course if the US duty falls below 5% (revisit point), or Brno holds at 400 h/week or more for four consecutive weeks, or SEA named-service coverage is awarded and wins tenders.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge holds its Vireon selling effort at the -10 cut already in place (no further cut in Dec 2026 to Feb 2027). It concentrates that effort on the four price-protected accounts and open pipeline deals, and presses Vireon in writing for the 3% rebate to be funded outside the cut US budget. (`company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `incentive_plan_2027.csv#Distributor rebate`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices flat through Feb 2027, keeps the 8-week lead-time and no-tariff-surcharge pitch, and extends the win-back campaign from Dec 2026 to open US pipeline deals where Vireon's 12% pump surcharge is in play. Reps lead with Juniper Reach and Brindlemoor-type accounts. (`us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`, `assumptions.csv#us-tariffs-stay-high`)
- **Regional pump makers in Southeast Asia**: Hold list price at par and match no Vireon discount. In Dec 2026 to Feb 2027, Singapore, Jakarta and HCMC teams sign multi-year service and distributor renewals with water-treatment and food-processing accounts, and move field service engineers into HCMC accounts. (`sales_effort_sea_index`, `incentive_plan_2027.csv#Southeast Asia quotas`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `company_profile.csv#Southeast Asia`)
- **Vireon's US customers (water utilities, food processors)**: Purchasing keeps the four Harbor Ridge accounts' open separator orders on hold and renews US service contracts only with a discount or price protection. No new lever change. Decision due end Q1 2027. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `decisions.csv#spearhead-southeast-asia`)
- **Water utilities and food processors in Southeast Asia**: Keep Vireon shortlisted, but award no new 2027 SEA tenders on Singapore-team coverage alone. Split new awards with the HCMC-service regional pump maker, and review them only after Vireon names Jakarta and HCMC service coverage and references in writing. (`decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-02-01-11`, `events_log.csv#2026-11-16-34`, `incentive_plan_2027.csv#Southeast Asia quotas`, `company_profile.csv#Southeast Asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Trade policy holds US duty on EU process equipment and pumps at 15% for the next three months, with no relief signal. ASEAN 0% treatment for Singapore and Vietnam stays in place, and the next US trade bulletin is published on its 31-day cycle. (`instruments.csv#tariff-rate`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `events_log.csv#2026-11-15-33`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales keeps SEA effort at index 85 with no new prospecting. From Dec 2026, US reps concentrate on open North American pipeline with Harbor Ridge deals first, lifting our US win rate by a further 2 points from month 6. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi with Brno plant management) keeps the 400 h/week Brno US assembly restoration: opens requisitions for the two November fitter vacancies, the 10th-to-12th fitter gap and the two Q1 2027 resignations, keeps overtime approved, and reviews Brno hours weekly from December. Brno stays the US assembly site. (`brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `meetings.csv#brno-capacity`)

*World update:* Vireon's EUR 6M SEA-first plan is in force with US spend cut to EUR 4M. Brno sits at 376 h against the 400 h tripwire. Harbor Ridge holds its -10 effort cut, and Tallgrass runs a win-back. The US duty is 15.1%, far from the 5% revisit point.
- Chain harbor_ridge -> us_competitor -> us_customers: Harbor Ridge's effort cut and Tallgrass's flat-price win-back on open US deals leave four price-protection accounts on hold, so US orders and service renewals keep slipping.
- Chain operations -> us_competitor -> harbor_ridge: Brno assembly below 400 h gives Tallgrass a lead-time pitch against Vireon's 8-week lead time. Harbor Ridge deepens its cut if Brno stays below 400, which feeds back into US volume.
- Chain trade_policy -> us_competitor -> sales_org: A held 15% duty keeps Vireon's EU-made pumps above local US prices. Tallgrass exploits the surcharge, and reps are pulled to North America by the 1.5x accelerator, which partly offsets the loss.
- Chain sales_org -> sea_competitor -> sea_customers: Flat SEA quotas, no prospecting push and no commission for new hires let the regional rival lock renewals. Customers then split new awards until Vireon names Jakarta and HCMC service coverage.
- Chain harbor_ridge -> us_customers -> sales_org: Harbor Ridge's price-protection demands and the 3% rebate, which is funded from the international growth budget, tie US concessions to the SEA budget. The sales director's bonus is 60% weighted on Harbor Ridge bookings, so Vireon's own pay depends on a shrinking partner.

*Vireon responds:* Rebalance to SEA 1M / US 5M; gate SEA awards on named Jakarta and HCMC service; add price protection for 2 more Harbor Ridge accounts; fund Brno backfill to 400 h/week.. Change course if: Brno holds at 400 h/week for two months and the US duty falls below 5%, or named Jakarta and HCMC service coverage is delivered and SEA award wins are proven.
