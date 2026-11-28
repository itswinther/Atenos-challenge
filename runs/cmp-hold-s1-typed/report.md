# Counterplay debrief: Hold: no spearhead market in 2027, the EUR 6M spearhead budget not spent

Run `cmp-hold-s1-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 1.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** Brno US assembly hours (LEDGER:brno) sit below the 400 tripwire, yet the decision still reads Armed from the stale 410 reading. The Brno review before 2026-12-15 must formally revisit assembly location and backfill.  
  Actors: operations. Data: `decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `brno_assembly_hours_weekly.csv`, `LEDGER:brno`
- **F2 [weakness, high, round 1]** The 12% US surcharge cuts separator margin (LEDGER:us_separators_at_5pct versus LEDGER:us_separators_at_15pct). Price protection covers only four of eleven open separator orders, leaving seven exposed under Hold.  
  Actors: us_customers, harbor_ridge. Data: `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Price position against local competitors`, `us_separator_orders_open.csv`, `LEDGER:us_separators_at_5pct`, `LEDGER:us_separators_at_15pct`
- **F3 [weakness, high, round 1]** Harbor Ridge cuts its selling effort on Vireon separators and withholds its Q1 2027 forecast. It demands price protection on all separators in writing, and Hold does not answer that demand.  
  Actors: harbor_ridge. Data: `events_log.csv#2026-10-22-26`, `us_separator_orders_open.csv`
- **F4 [weakness, high, round 1]** Lost deals on price are 40-45% in the Harbor Ridge pipeline. Tallgrass holds list prices and quotes an 8-week lead time on contested bids, so the US gap is widening.  
  Actors: us_customers, harbor_ridge. Data: `spearhead_market_comparison.csv#Lost deals with price as the reason`, `LEDGER:lost_on_price_share_pct_monthly`
- **F5 [interaction, medium, round 1]** The sales-director bonus is weighted toward US bookings via Harbor Ridge, and the 1.5x accelerator applies only in North America. The proposer of the SEA spearhead gains from the US shift. Harbor Ridge rebate shows zero in every month, so its cost is unclear.  
  Actors: sales_org, harbor_ridge. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `decisions.csv#spearhead-southeast-asia`
- **F6 [weakness, medium, round 1]** A rival opened a Ho Chi Minh City service centre, and Hold funds no local SEA coverage. The RFQ stalls and new SEA prospecting is cut, so Vireon has no funded answer in a market growing 8-11% a year.  
  Actors: sea_customers, sea_competitor. Data: `events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Market growth for dosing pumps`, `decisions.csv#spearhead-southeast-asia`
- **F7 [opportunity, medium, round 1]** SEA is the only market with a 0% tariff under trade agreements. Vireon can answer the Dec 2026 to Feb 2027 RFQ with named Singapore, Jakarta and HCMC commitments from the existing team, without spearhead spend.  
  Actors: sea_customers. Data: `tariff_schedule.csv#Vietnam-7`, `company_profile.csv#Southeast Asia`, `events_log.csv#2026-02-01-11`
- **F8 [opportunity, medium, round 1]** The US duty is at 15.1%, above the 5% spearhead tripwire, and tariff-end probability has fallen. Holding the spearhead budget is cheap to reverse, and a tariff cut is a live option that Hold cannot use.  
  Actors: trade_policy. Data: `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-04-31`, `instruments.csv#tariff-rate`, `LEDGER:tariffs_end_probability_pct`
- **F9 [opportunity, high, round 3]** A targeted price-protection answer covering all open separator orders, plus a Brno backfill, could keep Harbor Ridge effort and Brno hours on plan without any spearhead spend.  
  Actors: harbor_ridge, operations. Data: `events_log.csv#2026-10-22-26`, `headcount_monthly.csv#Brno`, `decisions.csv#brno-assembly`

## Decision points

- **Formally revisit Brno US separator assembly, including backfill and any move to Tampere** by Before the 2026-12-15 Brno capacity review, on signal: Weekly Brno US hours below the 400 tripwire in brno_assembly_hours_weekly.csv
- **Answer Harbor Ridge's written price-protection demand for all US separators, or keep four-account protection** by Before Q1 2027 orders are released, on signal: Harbor Ridge still withholds its Q1 2027 forecast and keeps effort below normal
- **Name Singapore, Jakarta and HCMC service commitments in the SEA RFQ, or defer the award** by End of the Dec 2026 to Feb 2027 RFQ window, on signal: Rival HCMC service gains and RFQ award status
- **Reopen the spearhead market choice if the US duty falls toward the tripwire** by Next US trade bulletin reading on its 31-day cadence, on signal: US duty rate and tariff-end probability readings

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| Are Brno US separator assembly hours holding at the 400 tripwire? | brno_assembly_hours_weekly.csv | At or above 400 hours a week | Below 400 hours a week, with backfill under way | Below 400 hours a week with no backfill result | Any weekly reading below 400 hours, before 2026-12-15 |
| What tariff does the US charge on EU process equipment? | The US trade bulletin | below 10 | 10 to 15 | 15 or more | Tariff reaches 10% |
| Is the effective US duty rate on EU dosing-pump imports below the spearhead tripwire? | decisions.csv#spearhead-southeast-asia | At or above 5% | Between 5% and the current 15.1% | Below 5% | Effective US duty rate falls below 5% |

## How to strengthen the move

- Hold the Brno review before 2026-12-15 and reset the Armed tripwire on the 376 reading in brno_assembly_hours_weekly.csv, not the stale 410.
- Answer Harbor Ridge's written demand for price protection on all eleven open separator orders, not just four, to recover effort and forecast.
- Use the existing Singapore, Jakarta and HCMC teams to name local service commitments in the SEA RFQ, with no spearhead spend.
- Review the sales bonus and accelerator so US push reaches Harbor Ridge pursuits, and separate the proposer from the spearhead decision.
- Keep the spearhead budget reversible and tie it to the 5% tripwire and the next trade bulletin reading.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 384,560,521 | +0.00M | +0.00M |
| After round 1 | 380,826,582 | -3.73M | -3.73M |
| After round 2 | 379,280,476 | -1.55M | -5.28M |
| After round 3 | 377,880,282 | -1.40M | -6.68M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 1 | harbor_ridge | `hr_effort_index` | -942,807 |
| 1 | us_competitor | `us_win_rate_pct` | -1,430,105 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -198,393 |
| 1 | us_customers | `us_volume_change_pct` | -494,967 |
| 1 | sea_customers | `sea_volume_change_pct` | -667,668 |
| 1 | sales_org | `sales_effort_sea_index` | +0 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | harbor_ridge | `hr_effort_index` | -905,580 |
| 2 | us_competitor | `us_win_rate_pct` | +0 |
| 2 | sea_competitor | `sea_volume_change_pct` | -256,210 |
| 2 | us_customers | `us_volume_change_pct` | +0 |
| 2 | us_customers | `us_service_renewal_rate_pct` | +0 |
| 2 | sea_customers | `sea_volume_change_pct` | -384,316 |
| 2 | sales_org | `sales_effort_sea_index` | +0 |
| 3 | harbor_ridge | `hr_effort_index` | +0 |
| 3 | us_competitor | `us_win_rate_pct` | -755,133 |
| 3 | sea_competitor | `sea_volume_change_pct` | -110,060 |
| 3 | us_customers | `us_volume_change_pct` | -348,523 |
| 3 | us_customers | `us_service_renewal_rate_pct` | -122,918 |
| 3 | sea_customers | `sea_volume_change_pct` | -247,504 |
| 3 | sales_org | `sales_effort_sea_index` | +0 |
| 3 | sales_org | `us_win_rate_pct` | +183,943 |
| 3 | sales_org | `sea_volume_change_pct` | +0 |
| 3 | operations | `brno_us_hours_week` | +0 |
| | **Total** | | **-6,680,239** |

By actor: us_competitor -2.19M; harbor_ridge -1.85M; sea_customers -1.30M; us_customers -1.16M; sea_competitor -0.37M; vireon +0.00M; operations +0.00M; sales_org +0.18M

Lever effects: 29 valid, 0 invalid (100.0% valid); control tried 0 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 4 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: `sea_volume_change_pct` at [-13.2488, 13.2488] (revenue_margin_monthly.csv: largest |yoy| of SEA equipment revenue (complete quarters), 13.2%).

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,359,967; Southeast Asia EUR 924,180.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Over Dec 2026 to Feb 2027, Harbor Ridge will press Vireon in writing for price protection on the four separator accounts that asked for it, and cut its selling effort on Vireon separators by about 10 points until Vireon answers. Effort moves to competitor lines with no US surcharge. (`harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds its US list prices for the next three months (Dec 2026 to Feb 2027) and quotes its 8-week lead time on every open Vireon-contested US pump and separator bid. Sales targets accounts where Vireon's 12% pump surcharge is the likely price gap. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-03-01-12`, `events_log.csv#2025-07-01-5`)
- **Regional pump makers in Southeast Asia**: Hold SEA prices at par and do not cut. From December 2026, the service team adds coverage in Ho Chi Minh City to answer the new regional service centre, and the sales team keeps the Singapore, Jakarta and Ho Chi Minh City quotas focused on existing accounts. (`events_log.csv#2026-02-01-11`, `events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Price position against local competitors`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: In Dec 2026 and Jan 2027, US accounts hold new separator POs and renew lifecycle contracts only at a discount or with price protection. We ask Vireon for price protection on the 12% pump surcharge before Q1 2027 orders are released. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`)
- **Water utilities and food processors in Southeast Asia**: Within Dec 2026 to Feb 2027, we issue a competitive RFQ for new dosing and separator packages to Vireon, the regional pump maker with the Ho Chi Minh City service centre, and one more local supplier. We require local service and application-engineering commitments in Singapore, Jakarta and Ho Chi Minh City, and defer new Vireon framework awards until Vireon confirms local coverage. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Market growth for dosing pumps`)
- **Trade policy and regulators (US, EU, ASEAN)**: No new trade action in the next three months. Keep US duties at 15% on EU process equipment and pumps, and keep Southeast Asia tariffs at 0% under trade agreements. Watch the US trade bulletin at its 31-day cadence and make no announcement. (`decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-04-31`, `events_log.csv#2026-11-15-33`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`)
- **Vireon's sales organisation (sales director and regional teams)**: Within the next three months (Dec 2026 to Feb 2027), the sales org shifts selling time from Southeast Asia to North American deals. SEA teams keep serving existing accounts, but new SEA prospecting is cut. Effort goes to US pipeline and Harbor Ridge joint pursuits, where the 1.5x accelerator applies. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Sales leadership bonus`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi, Brno plant lead, with Oskari Laine) will run a Brno capacity review before 2026-12-15. It will check whether backfilling the two fitters who leave in November is feasible and whether US separator assembly should move to Tampere. Operations will not spend spearhead budget. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `meetings.csv#brno-capacity`)

*World update:* Hold leaves SEA on the Singapore team while Tallgrass's second plant and HCMC service centre sharpen competition. US volume fell 27% in Nov. Brno hours (376) sit below the 400 tripwire, and four separator accounts seek price protection. Margins: 31% at 5% vs 18% at 15%.
- Chain us_competitor -> harbor_ridge -> us_customers -> operations: Tallgrass holds price and offers 8-week lead times. Harbor Ridge cuts separator effort and presses for price protection. US customers hold POs and let contracts lapse. Lower US volume and Brno's post-November fitter loss compound.
- Chain sales_org -> sea_customers -> sea_competitor: Sales effort shifts from SEA to US because of the 1.5x accelerator. SEA customers run an RFQ requiring local service commitments, and the HCMC competitor centre is already in place. Vireon's SEA share erodes on two fronts.
- Chain harbor_ridge -> sales_org: Harbor Ridge cuts Vireon separator effort while the sales org pushes joint US pursuits with Harbor Ridge. The two efforts partly offset, so net US selling effort falls less than either alone.

*Surprise for next round:* Harbor Ridge withholds its Q1 2027 US order forecast and formally demands price protection on all US separators, not just the four accounts. (plausible because: Harbor Ridge already cut effort and is pressing in writing, its commission rides on list value, and US volume fell 27% in Nov.)

*Vireon responds:* Grant price protection to the four requesting separator accounts only; keep list prices, the 12% pump surcharge, and the Brno plan.. Change course if: Harbor Ridge formalizes its all-separator price protection demand in writing, or Brno hours stay below 400 for another month, or tariffs-end probability rises above 27%.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps its selling effort on Vireon separators about 10 points below normal, moving pursuits to competitor lines with no US surcharge. It withholds its Q1 2027 US forecast and sends a written demand for price protection on all US separators, to be answered before it restores effort. (`company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices through Feb 2027 and keeps quoting its 8-week lead time on every open Vireon-contested US pump and separator bid. Sales targets accounts where Vireon's 12% pump surcharge is the likely price gap, and works the Harbor Ridge accounts Vireon is losing on price. (`events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Regional pump makers in Southeast Asia**: From December 2026, hold SEA prices at par with no cut. Add service and application-engineering coverage in Ho Chi Minh City, matching the new regional service centre. Keep the Singapore, Jakarta and HCMC quotas on existing accounts and bid to retain the water-utility and food-processor RFQ packages. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: Hold new separator POs and Q1 2027 releases until Vireon extends price protection beyond the four accounts. Renew lifecycle contracts only at a discount, and test Tallgrass quotes on open US bids from March 2027. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`)
- **Water utilities and food processors in Southeast Asia**: We keep the Dec 2026 to Feb 2027 RFQ open but defer any new Vireon framework award until Vireon confirms named local service and application-engineering coverage in Singapore, Jakarta and Ho Chi Minh City. We shortlist the second local supplier in parallel as a fallback. (`decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `incentive_plan_2027.csv#Southeast Asia quotas`, `spearhead_market_comparison.csv#Market growth for dosing pumps`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold. Keep US duties at 15% on EU process equipment and pumps, take no new trade action in Dec 2026 to Feb 2027, and make no announcement. Keep Southeast Asia tariffs at 0% under trade agreements. Watch the US trade bulletin on its 31-day cadence. (`events_log.csv#2026-11-04-31`, `instruments.csv#tariff-rate`, `decisions.csv#spearhead-southeast-asia`, `tariff_schedule.csv#Vietnam-7`, `tariff_schedule.csv#Singapore-6`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org moves selling time from Southeast Asia to US pipeline and Harbor Ridge joint pursuits over Dec 2026 to Feb 2027. New SEA prospecting is cut to about 85% of normal effort (from 90), while Singapore, Jakarta and HCMC keep serving existing accounts and the HCMC RFQ is handled as existing-account work. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Distributor rebate`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations runs the Brno capacity review before 2026-12-15 and starts backfilling the two fitters who leave in November. Brno keeps assembling US separator orders. No spearhead budget is spent. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `meetings.csv#brno-capacity`, `headcount_monthly.csv#US field service (remote)`)

*World update:* Hold leaves US price protection unresolved for 11 open separator orders. Harbor Ridge cuts effort and withholds its forecast. Brno hours sit at 376 against the 400 tripwire. SEA loses ground to HCMC service and the RFQ stalls.
- Chain vireon_hold -> harbor_ridge -> us_competitor -> us_volume: Keeping the 12% surcharge and refusing broad protection prompts Harbor Ridge to cut effort and demand protection. Tallgrass then holds price and quotes 8-week lead times on the same bids.
- Chain us_customers -> operations -> brno -> vireon_hold: Accounts withhold separator POs until protection is extended, but Brno is already below the 400-hour tripwire after two fitters resign. The 2026-12-15 review could move US assembly to Tampere.
- Chain sales_org -> sea_customers -> sea_competitor: Sales effort moves to US deals where the 1.5x accelerator applies, while SEA stays flat-quota. SEA RFQ awards are deferred without confirmed local coverage, and the second local supplier becomes the fallback.
- Chain sea_competitor -> sea_customers -> vireon_hold: Matching HCMC coverage is required by the RFQ, but Hold funds no local sales or application engineering. Vireon cannot confirm named staff, so the RFQ stays deferred.
- Chain harbor_ridge -> us_customers -> operations: A withheld Q1 2027 forecast removes the planning input for Brno load, while accounts also hold POs, so Brno staffing and US orders go unmatched.

*Surprise for next round:* The 2026-12-15 Brno review recommends moving US separator assembly to Tampere, and Harbor Ridge uses that delay to demand protection on all separator orders in writing. (plausible because: The review is set to test Tampere, and Brno is below the 400-hour tripwire with two fitters gone.)

*Vireon responds:* Stay the course: four accounts get price protection, list prices and the 12% pump surcharge hold, Brno plan stays, no spearhead spend, and Harbor Ridge gets a written answer.. Change course if: Brno hours stay below 400 for another reporting week after the 2026-12-15 review, or Harbor Ridge still withholds its forecast after the written answer, pointing to option 2.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps selling effort on Vireon separators 10 points below normal from June 2027 (month 6). It sends no Q1 forecast and restores effort only after Vireon answers the written demand for price protection on all US separator orders. Pursuits stay on no-surcharge competitor lines. (`harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices through Feb 2027 with no cut, keeps the 8-week lead time on every open Vireon-contested bid, and from March 2027 prices the US customers who test Tallgrass quotes. Sales works the Harbor Ridge accounts Vireon is losing on price. (`events_log.csv#2026-05-14-13`, `events_log.csv#2025-07-01-5`, `events_log.csv#2026-03-01-12`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Regional pump makers in Southeast Asia**: Hold SEA prices at par with no cut from December 2026. Add HCMC service and application-engineering coverage, and bid for the Dec 2026 to Feb 2027 water-utility and food-processor RFQ packages, with named Singapore, Jakarta and HCMC coverage commitments. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2025-11-12-10`)
- **Vireon's US customers (water utilities, food processors)**: Hold new US separator POs and Q1 2027 releases until Vireon extends price protection beyond the four accounts. Renew lifecycle contracts only at a discount. Test Tallgrass quotes on open US bids from March 2027. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `events_log.csv#2026-11-16-34`)
- **Water utilities and food processors in Southeast Asia**: Keep the Dec 2026 to Feb 2027 SEA RFQ open but award no new Vireon framework until Vireon names local service and application-engineering coverage in Singapore, Jakarta and Ho Chi Minh City. Activate the second local supplier as a parallel fallback and move dosing and separator package volume there where it can be sourced. (`events_log.csv#2026-02-01-11`, `events_log.csv#2026-11-16-34`, `spearhead_market_comparison.csv#Market growth for dosing pumps`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold. No new trade action, no duty change, and no announcement from Dec 2026 to Feb 2027. Keep the US duty at 15% on EU process equipment and pumps, keep Southeast Asia tariffs at 0% under trade agreements, and watch the US trade bulletin on its 31-day cadence. (`events_log.csv#2026-11-04-31`, `instruments.csv#tariff-rate`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org keeps the SEA shift: new SEA prospecting at about 85% of normal, with Singapore, Jakarta and HCMC serving existing accounts. Freed time goes to direct US pipeline and Harbor Ridge joint pursuits, and we press Harbor Ridge for the written answer before the Q1 2027 forecast. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `company_profile.csv#Spearhead market budget 2027`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations keeps US separator assembly in Brno and starts backfilling the two fitters who left in November, targeting the 400 hours/week tripwire. It does not move assembly to Tampere before the 2026-12-15 Brno review. No spearhead spend. (`decisions.csv#brno-assembly`, `events_log.csv#2026-09-25-21`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `meetings.csv#brno-capacity`, `company_profile.csv#Spearhead market budget 2027`)

*World update:* Hold keeps the 12% pump surcharge, list prices and the Brno plan. Four separator accounts get price protection, but Harbor Ridge demands it on all separators and eleven orders stay open. Brno US hours (376) sit below the 400 tripwire. Tallgrass and the HCMC rival gain ground, and the SEA RFQ stalls.
- Chain harbor_ridge -> us_competitor -> us_customers -> sales_org: The four-account answer leaves the Harbor Ridge demand unmet, so Harbor Ridge cuts effort and withholds its forecast. Tallgrass prices the 12% surcharge gap, and US customers hold POs. Sales shifts time toward Harbor Ridge pursuits that are already losing on price.
- Chain us_customers -> operations -> harbor_ridge: Held US separator POs and releases cut Brno US assembly hours, which already sit at 376 against the 400 tripwire. The Brno review may move assembly to Tampere, and Harbor Ridge can use that delay to press its demand further.
- Chain sales_org -> sea_customers -> sea_competitor: Sales cuts new SEA prospecting. SEA customers defer Vireon frameworks until local HCMC and Singapore coverage is named and shift volume to a second supplier. The rival matches HCMC coverage and holds par.

*Vireon responds:* Stay the course: four accounts keep price protection, list prices and 12% pump surcharge hold, Brno plan stays, no spearhead spend, written answer to Harbor Ridge.. Change course if: Brno weekly hours stay below 400 after the fitter backfill, or Harbor Ridge still withholds its Q1 2027 forecast by Feb 2027; then switch to option 2 for the US separator accounts.
