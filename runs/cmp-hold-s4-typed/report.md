# Counterplay debrief: Hold: no spearhead market in 2027, the EUR 6M spearhead budget not spent

Run `cmp-hold-s4-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 4.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** Holding the 12% US surcharge and list prices leaves US price position weak. Lost deals are price-driven at 40-45% in the Harbor Ridge pipeline, and Tallgrass holds list prices and an 8-week lead time. Win rate keeps eroding.  
  Actors: harbor_ridge, us_competitor, us_customers. Data: `spearhead_market_comparison.csv#Lost deals with price as the reason`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-10-22-26`, `LEDGER:lost_on_price_share_pct_monthly`
- **F2 [weakness, high, round 1]** Price protection is costly: the ledger shows a EUR 620,000 margin gap on the 11 open US separator orders between 5% and 15% pricing. Harbor Ridge's move of the four open quotes to Tallgrass is the live exposure.  
  Actors: us_customers, harbor_ridge, us_competitor. Data: `us_separator_orders_open.csv`, `LEDGER:us_separators_at_15pct`, `LEDGER:us_separators_at_5pct`, `events_log.csv#2026-10-22-26`
- **F3 [weakness, high, round 1]** The hold leaves no funded Vireon answer to the regional maker's Ho Chi Minh City service centre. SEA tenders are held pending a local service proposal Vireon does not make, so SEA awards are at risk.  
  Actors: sea_customers, sea_competitor, sales_org. Data: `events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-16-34`
- **F4 [interaction, high, round 2]** Incentives push effort the wrong way. The sales director's bonus is 60% weighted on US bookings through Harbor Ridge. SEA quotas carry no accelerator, and the new-market accelerator applies only to North America, so SEA has no owner.  
  Actors: sales_org, sea_customers. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#New-market accelerator`, `decisions.csv#spearhead-southeast-asia`
- **F5 [weakness, high, round 2]** Harbor Ridge's effort cut is rational, not temporary. It earns a 23% commission on list value and no growth rebate in recent months, so it has little reason to defend Vireon's lines.  
  Actors: harbor_ridge. Data: `company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`
- **F6 [weakness, high, round 1]** Brno is in breach. The decision still reads Armed on a recorded 410, but the weekly reading is 376, below the 400 tripwire. Headcount shrinks as hires roughly match leavers, so restoration to 400 is not secure.  
  Actors: operations, us_customers. Data: `instrument_readings.csv#brno-assembly-hours-4`, `decisions.csv#brno-assembly`, `headcount_monthly.csv#Brno`, `brno_assembly_hours_weekly.csv`
- **F7 [opportunity, high, round 2]** Targeted price protection on the four accounts is a separate lever from the list policy. It could keep separator orders while the 12% surcharge holds on the rest of the book.  
  Actors: us_customers, harbor_ridge. Data: `events_log.csv#2026-10-22-26`, `us_separator_orders_open.csv`
- **F8 [opportunity, medium, round 1]** The tariff-end probability drifted from 31% to 27%, toward the 10% revisit point. A fall would cut the need for the US surcharge, but the duty stays at 15% through the hold window.  
  Actors: trade_policy, us_competitor. Data: `instruments.csv#tariff-rate`, `events_log.csv#2026-11-15-33`, `us_tariffs_end_probability_daily.csv`
- **F9 [opportunity, medium, round 2]** SEA tenders open Dec to Feb while the EUR 6M stays unspent. A low-cost local service and application-support proposal could hold some awards, but the move does not include one.  
  Actors: sea_customers, sea_competitor. Data: `events_log.csv#2026-02-01-11`, `spearhead_budget.csv#Application engineering for local water utilities`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`
- **F10 [opportunity, medium, round 3]** Restoring Brno to 400+ hours a week would shorten US lead time against Tallgrass's 8-week offer. This is a lever Vireon controls, and the move does not yet commit it.  
  Actors: operations, us_competitor. Data: `events_log.csv#2026-05-14-13`, `decisions.csv#brno-assembly`

## Decision points

- **Brno: confirm the backfill and reassignment to hold 400+ US separator hours a week, or shift US assembly to Tampere** by Mid-December 2026 Brno review, on signal: Brno US hours reading below 400 a week and the November fitter departures not backfilled
- **US price stance: keep targeted price protection on the four accounts and decide whether the 12% surcharge is still needed** by January 2027 Harbor Ridge pipeline review, on signal: Harbor Ridge's written price-relief request, lost-on-price share, and tariff probability approaching 10%
- **Whether to reopen the 2027 spearhead choice and fund an SEA local service proposal** by End of February 2027, before SEA renewals close, on signal: SEA awards lost to the HCMC-centre competitor during the Dec 2026 to Feb 2027 hold
- **Realign sales incentives so SEA has an owner alongside US bookings** by Q1 2027, on signal: SEA pipeline gap against US bookings in the weekly reviews
- **Re-read the US duty and resize the US surcharge** by Next 31-day trade bulletin reading, on signal: US duty on EU process equipment and pumps falling from 15%

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| Is Brno US separator assembly at or above 400 hours a week? | brno_assembly_hours_weekly.csv and the Brno hours instrument reading | 400 or more hours a week | Below 400 but rising across two weekly readings | Below 400 at the December reading (currently 376) | Brno US hours fall below 400 a week |
| What tariff does the US charge on EU process equipment? | The US trade bulletin | Below 10% | 10% to 15% | 15% or more | Tariff reaches 10% |
| Is the effective US duty rate on EU dosing-pump imports below 5%? | US trade bulletin and the spearhead decision tripwire | Duty at or above 5% | Duty between 5% and 10% | Duty below 5% (decision tripwire currently 15.1%) | Effective US duty falls below 5% |
| Is Vireon losing SEA tenders to the regional maker with an HCMC service centre? | SEA tender outcomes and events_log.csv#2026-02-01-11 competitor activity | No SEA award lost on local service | One SEA award lost on local service | Repeated SEA awards lost on local service before February 2027 | A second SEA award is lost on local service |

## How to strengthen the move

- Fix Brno hours first: fund the backfill and European reassignment now, because 400+ hours is the lead-time answer to Tallgrass's 8-week offer.
- Grant price protection only on the four named accounts, and keep the 12% surcharge on the rest of the book.
- Put a funded local service and application-support proposal on the SEA tenders in Dec to Feb, using part of the EUR 6M.
- Make the sales director's bonus cover SEA as well as US bookings, and add an SEA accelerator.
- Set a monthly review of tariff probability and the 10% trigger so the surcharge can be cut as soon as the duty moves.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 384,560,521 | +0.00M | +0.00M |
| After round 1 | 380,913,179 | -3.65M | -3.65M |
| After round 2 | 380,727,355 | -0.19M | -3.83M |
| After round 3 | 379,695,120 | -1.03M | -4.87M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 1 | harbor_ridge | `hr_effort_index` | -1,132,057 |
| 1 | us_competitor | `us_win_rate_pct` | -1,449,714 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -215,645 |
| 1 | us_customers | `us_volume_change_pct` | -295,535 |
| 1 | sea_customers | `sea_volume_change_pct` | -554,391 |
| 1 | sales_org | `sales_effort_sea_index` | +0 |
| 2 | us_competitor | `us_win_rate_pct` | +0 |
| 2 | sea_competitor | `sea_volume_change_pct` | -128,105 |
| 2 | us_customers | `us_volume_change_pct` | +0 |
| 2 | sea_customers | `sea_volume_change_pct` | -512,421 |
| 2 | sales_org | `us_win_rate_pct` | +449,396 |
| 2 | operations | `brno_us_hours_week` | +5,306 |
| 2 | vireon | `us_price_protection_accounts` | +0 |
| 3 | us_competitor | `us_win_rate_pct` | -775,790 |
| 3 | sea_competitor | `sea_volume_change_pct` | -220,120 |
| 3 | us_customers | `us_volume_change_pct` | +183,795 |
| 3 | sea_customers | `sea_volume_change_pct` | -220,120 |
| 3 | operations | `brno_us_hours_week` | +0 |
| | **Total** | | **-4,865,401** |

By actor: us_competitor -2.23M; sea_customers -1.29M; harbor_ridge -1.13M; sea_competitor -0.35M; us_customers -0.33M; vireon +0.00M; operations +0.01M; sales_org +0.45M

Lever effects: 23 valid, 0 invalid (100.0% valid); control tried 0 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 4 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: none.

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,457,802; Southeast Asia EUR 925,857.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge asks Vireon in writing for price protection on the four separator accounts that requested it (Juniper Reach Poultry Processing, Brindlemoor Regional Water Utility, Juniper Reach Wastewater Commission, Rushholt Produce Packers). From December 2026 it cuts selling effort on Vireon separators and pumps by about 10% and shifts that time to competing lines with better price position. (`company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds its US list prices through Q1 2027 and leads Harbor Ridge-pipeline bids with its 8-week lead time, targeting accounts where Vireon would compete on price or lead time. Sales reps start these bids in December 2026. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `decisions.csv#spearhead-southeast-asia`)
- **Regional pump makers in Southeast Asia**: Hold list prices at par and keep the current Singapore team on existing SEA accounts. Renew distributor and key-account terms in Q1 2027, and track any Vireon SEA hiring or Jakarta/HCMC activity. (`events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Price position against local competitors`)
- **Vireon's US customers (water utilities, food processors)**: Within three months, we withhold renewals at list on remaining US service contracts and request a discount on each. We also tell peer utilities and food processors that discount requests get results, and we ask Vireon for price protection before placing new separator orders. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `company_profile.csv#Spearhead market budget 2027`)
- **Water utilities and food processors in Southeast Asia**: From Dec 2026 to Feb 2027, Singapore, Indonesia and Vietnam buying teams hold new Vireon awards pending a local service and application-support proposal. We shortlist a regional pump maker with a Ho Chi Minh City service centre for new dosing and separator tenders, and keep Vireon on existing contracts only. (`decisions.csv#spearhead-southeast-asia`, `spearhead_budget.csv#Application engineering for local water utilities`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: No change. I keep the US duty on EU process equipment and EU pumps at 15% and announce no tariff relief, exemption, or procurement change in the next three months. I check the US trade bulletin at its next 31-day reading. (`events_log.csv#2026-11-04-31`, `events_log.csv#2026-11-15-33`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `instruments.csv#tariff-rate`)
- **Vireon's sales organisation (sales director and regional teams)**: Within Dec 2026 to Feb 2027, I shift the sales director's own selling time from Southeast Asia to the US through Harbor Ridge: weekly pipeline reviews with Harbor Ridge on US bookings, and the Singapore, Jakarta and Ho Chi Minh City teams keep existing accounts but stop pursuing new SEA pursuits. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Keep the Brno plan for US separator orders as decided, but treat the tripwire as breached. Brno assembly hours (376/week, per the lever reading) are below the 400 threshold. Aino Niemi and Oskari Laine review Brno US hours and the two November fitter departures by mid-December and report whether to reassign European or other work, or to shift US assembly to Tampere. No new Brno hours are committed until that review. (`decisions.csv#brno-assembly`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `meetings.csv#brno-capacity`, `instrument_readings.csv#brno-assembly-hours-4`)

*World update:* Vireon holds the 2027 spearhead budget, so no SEA or US spearhead is funded. Harbor Ridge cuts Vireon selling effort about 10% from December, and four price-protection requests are open. Tallgrass holds price and lead time. SEA buyers hold new awards, and Brno US hours sit below the 400 tripwire.
- Chain sea_customers -> sales_org -> sea_competitor: The spearhead hold removes SEA application and sales expansion. Buyers hold awards, the sales director moves time to US deals, and the competitor with local service keeps winning SEA tenders.
- Chain harbor_ridge -> us_customers -> us_competitor: Harbor Ridge's effort cut and price-protection asks signal weakness. Customers push for discounts and withhold renewals, while Tallgrass wins bids on price and lead time.
- Chain operations -> us_competitor -> us_customers: Brno hours below 400 and fitter departures lengthen US lead times. Tallgrass already offers 8-week lead times, so Vireon's lead-time gap widens and customers gain more reason to demand concessions.
- Chain trade_policy -> us_customers -> harbor_ridge: No tariff relief keeps the 12% US surcharge in place. Price stays the main loss reason, which strengthens customers' push for protection and Harbor Ridge's margin defence.

*Surprise for next round:* Harbor Ridge moves the four open price-protection accounts' quotes to Tallgrass and reports the move in its pipeline. (plausible because: Tallgrass has the most pipeline losses (52) and Harbor Ridge is cutting Vireon effort and requesting price protection.)

*Vireon responds:* Stay the course: no spearhead spend in 2027, keep the 12% US pump surcharge and separator list prices, keep the Brno plan, and report Brno US hours at the December review.. Change course if: Brno US hours stay below 400 at the mid-December review, or tariffs-end probability moves sharply from its 27% reading, or further Harbor Ridge quote moves occur.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge holds its effort cut at the -6 index it already set from December 2026. It does not cut further, and it moves no price-protection quotes back to Vireon. It asks Vireon in writing for US price relief before the January pipeline review, and it keeps pushing commission-rich lines where Vireon's price position is weaker. (`harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices through Q1 2027 and starts Harbor Ridge-pipeline bids in December 2026. We put our 8-week lead time forward on the four price-protection accounts Harbor Ridge moved to us and on other pipeline deals where Vireon competes on price or lead time. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Regional pump makers in Southeast Asia**: Within Dec 2026 to Feb 2027, our Singapore, Jakarta and Ho Chi Minh City teams hold list prices at par, submit local service and application-support proposals on the pending SEA dosing and separator tenders, and prioritise Vireon's existing SEA accounts. We renew distributor and key-account terms in Q1 2027. (`decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-02-01-11`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`)
- **Vireon's US customers (water utilities, food processors)**: Hold new US separator orders until Vireon grants price protection on the four open accounts; ask Tallgrass for quotes on those pending orders. Keep withholding list-price renewals and requesting discounts on remaining US service contracts. (`us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`)
- **Water utilities and food processors in Southeast Asia**: From Dec 2026 to Feb 2027, Singapore, Indonesia and Vietnam buying teams hold new Vireon awards and wait for a local service and application-support proposal. We shortlist a regional pump maker with an HCMC service centre for new dosing and separator tenders, and keep Vireon on existing contracts only. (`events_log.csv#2026-02-01-11`, `events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`, `company_profile.csv#Southeast Asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold. Keep the US duty on EU process equipment and EU pumps at 15%, announce no tariff relief, exemption or procurement change in the next three months, and leave the ASEAN 0% trade-agreement terms unchanged. Check the US trade bulletin at its next 31-day reading. (`events_log.csv#2026-11-04-31`, `instruments.csv#tariff-rate`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `events_log.csv#2026-11-15-33`)
- **Vireon's sales organisation (sales director and regional teams)**: Over Dec 2026 to Feb 2027 the sales director moves selling time from SEA to the US, running weekly Harbor Ridge pipeline reviews and targeting open US pursuits where Tallgrass has bid. SEA teams keep existing accounts and stop new pursuits. I do not grant price protection, since that is a company lever. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#New-market accelerator`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi, Oskari Laine) completes the Brno US hours review by mid-December 2026. Brno will reassign enough European assembly work and backfill the two November fitter departures to lift US separator assembly from 376 to at least 400 hours/week. Tampere shift is held as fallback only. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`)

*World update:* Vireon holds 2027 spearhead spend and keeps the 12% US surcharge, held separator list prices and the Brno plan. Harbor Ridge holds its effort cut at -6 and asks for US price relief. Tallgrass bids from December. SEA buyers hold new awards. Brno US hours read 376, below the 400 tripwire.
- Chain harbor_ridge -> us_competitor -> us_customers: Harbor Ridge's price-protection moves to Tallgrass hand the four open accounts to a rival holding price. Customers then withhold separator orders and renewals, so US volume falls further.
- Chain trade_policy -> harbor_ridge -> us_competitor: The 15% duty holds, so Vireon's US price position stays weak. Harbor Ridge pushes commission-rich lines where price is weaker, and Tallgrass wins price-sensitive bids.
- Chain sales_org -> sea_customers -> sea_competitor: Sales director bonus favours US bookings, so SEA pursuits stop. SEA buyers hold awards for a local service proposal, and a regional maker with HCMC service takes the open tenders.
- Chain us_customers -> operations -> harbor_ridge: Customers delaying US separator orders lowers assembly load, yet Brno restores hours to 400. Hours rise while orders fall, and Harbor Ridge keeps effort cut.

*Surprise for next round:* Brno US assembly hours fall back below 400 in the December reading as the Brno headcount stays at 373 after the November departures. (plausible because: Brno hours were 406, then 376, and headcount fell to 373 with leavers exceeding hires in November.)

*Vireon responds:* Grant price protection on the four open US separator accounts; keep spearhead spend at zero and the Brno plan under review.. Change course if: Brno US hours stay below 400 after the mid-December review, or Harbor Ridge cuts effort further; then move to option 3.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge holds selling effort at the -6 index set from December 2026 and makes no further cut. It sends Vireon a written US price-relief request before the January pipeline review. Until relief is granted, it keeps pushing commission-rich competing lines where Vireon's price position is weaker, and it does not return the four moved price-protection quotes. (`harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass runs Harbor Ridge-pipeline bids from December 2026 and holds US list prices through Q1 2027. Sales reps push the 8-week lead time on the four Harbor Ridge price-protection accounts and on open pursuits where Vireon competes on price or lead time. We do not cut list prices. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Regional pump makers in Southeast Asia**: Singapore, Jakarta and HCMC teams hold list prices at par from Dec 2026 to Feb 2027, submit local service and application-support proposals on the pending SEA dosing and separator tenders, prioritise existing SEA accounts, and shortlist our own HCMC service centre. Renew distributor and key-account terms in Q1 2027. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `decisions.csv#spearhead-southeast-asia`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: Resume new US separator orders with Vireon from January 2027, since four price-protection accounts are granted. Keep the withheld list-price renewals and discount requests on remaining US service contracts. Ask Vireon for a written Brno delivery date at the December review. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Indonesia and Vietnam buying teams keep holding new Vireon awards from Dec 2026 to Feb 2027. We shortlist a regional pump maker with an HCMC service centre for new dosing and separator tenders and keep Vireon on existing contracts only. (`decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-02-01-11`, `events_log.csv#2026-11-16-34`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold for the next three months (Dec 2026 to Feb 2027). Keep the US duty on EU process equipment and EU pumps at 15%, announce no tariff relief, exemption or procurement change, leave ASEAN 0% terms unchanged, and check the US trade bulletin at its next 31-day reading. (`events_log.csv#2026-11-04-31`, `events_log.csv#2026-11-15-33`, `instruments.csv#tariff-rate`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's sales organisation (sales director and regional teams)**: Over Dec 2026 to Feb 2027, the sales director keeps moving selling time to US pursuits through Harbor Ridge, running weekly pipeline reviews and targeting open deals where Tallgrass has bid. Singapore, Jakarta and HCMC teams keep existing SEA accounts only and take no new pursuits. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations commits to lifting Brno US separator assembly to at least 400 hours/week by backfilling the two November fitter departures and reassigning European assembly work to Brno. Tampere final assembly stays a fallback only. Aino Niemi and Oskari Laine report the hiring and reassignment plan at the mid-December review. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `meetings.csv#brno-capacity`)

*World update:* Hold stands: no 2027 spearhead, 12% US surcharge and list prices kept, Brno plan kept. Harbor Ridge stays at -6 and asks for price relief. Tallgrass bids from December. SEA buyers hold awards. Brno US hours are 376, below the 400 tripwire.
- Chain harbor_ridge -> us_competitor -> us_customers: Harbor Ridge's effort cut and moved quotes let Tallgrass win the four accounts on lead time. Vireon's price-protection grant then reopens separator orders, but Harbor Ridge keeps pushing weaker-priced lines.
- Chain trade_policy -> us_competitor -> harbor_ridge: The unchanged 15% duty keeps Vireon's EU-made price gap, so Tallgrass keeps winning on price and Harbor Ridge's commission-rich competing lines look better.
- Chain sales_org -> sea_customers -> sea_competitor: The sales bonus and 1.5x accelerator pull effort to the US. SEA teams stop new pursuits, so buyers hold awards and the regional HCMC maker takes tenders and renewals.
- Chain us_customers -> operations -> us_volume: Vireon's price-protection grant restores US separator orders, which needs Brno hours at 400 or more. Headcount is 373 after the November departures, so the restored volume depends on backfill.

*Vireon responds:* Stay the course: spearhead spend stays at zero for 2027, the US surcharge and list prices hold, and the Brno plan stays under review until the mid-December hours report.. Change course if: Brno US hours stay below 400 at the mid-December review, or the tariff end probability rises clearly above 27%, or Harbor Ridge's price-relief request is granted and the US price gap closes.
