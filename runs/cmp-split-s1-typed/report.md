# Proven Play debrief: Split the 2027 spearhead budget: EUR 3.5M Southeast Asia, EUR 2.5M defending the US

Run `cmp-split-s1-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 1.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** Brno US separator hours are 376 a week with 10 fitters, under the 400 needed, and have been below 400 for three straight weeks. Overtime alone is unlikely to restore 400 by December. A Tampere fallback for US-SEP-2604 is a live need.  
  Actors: operations, us_customers, us_competitor. Data: `brno_assembly_hours_weekly.csv#since-2026-09`, `assumptions.csv#brno-hours`, `us_separator_orders_open.csv#US-SEP-2604`, `headcount_monthly.csv#Brno`
- **F2 [weakness, high, round 1]** Price protection is worth a large margin swing. US separator margin is about 31% at 5% duty and about 18% at 15%, so a tariff reversal erodes the defence. Protecting price on the four accounts absorbs margin if duty rises.  
  Actors: harbor_ridge, us_customers, trade_policy. Data: `us_separator_orders_open.csv#US-SEP-2603`, `us_separator_orders_open.csv#US-SEP-2604`, `LEDGER:us_separators_at_5pct`, `LEDGER:us_separators_at_15pct`
- **F3 [weakness, high, round 2]** The SEA sales expansion is funded but cannot deliver. Q1 has no SEA hiring, and new SEA hires earn no commission for six months. SEA buyers need named local service staff before their hold lapses, so the spend does not release held orders.  
  Actors: sea_customers, sales_org. Data: `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `incentive_plan_2027.csv#Southeast Asia new hires`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-16-34`
- **F4 [weakness, high, round 3]** Price protection covers only four accounts, but US customers want it on all held orders. Hazelwick (US-SEP-2608) stays held with no price protection requested. Holding it past its scheduled ship date keeps US volume unplaced.  
  Actors: us_customers, harbor_ridge. Data: `us_separator_orders_open.csv#US-SEP-2608`, `events_log.csv#2026-10-22-26`
- **F5 [opportunity, high, round 3]** Price-lost deals are 40-45% of US losses, so price is the main US battleground. The current 10% duty partly cushions that price exposure, which makes joint pricing with Harbor Ridge worth testing.  
  Actors: trade_policy, harbor_ridge. Data: `spearhead_market_comparison.csv#Lost deals with price as the reason`, `us_separator_orders_open.csv#US-SEP-2603`, `instruments.csv#tariff-rate`
- **F6 [opportunity, high, round 2]** The rationale for the SEA spearhead rests on a 15% US tariff, but the US-EU deal cut the duty to 10%, now operative. Tariff-end probability is 27%. The SEA-vs-US choice should be re-tested, with the 5% tripwire still far off.  
  Actors: trade_policy, sales_org. Data: `decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `LEDGER:tariffs_end_probability_pct`
- **F7 [interaction, medium, round 1]** Harbor Ridge gates its joint-selling effort on written price protection and release of held US orders. It warned that the US-to-SEA shift weakens joint selling and it will fall back to baseline if US spend or price protection slips. Its US volume growth is falling.  
  Actors: harbor_ridge, trade_policy. Data: `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`
- **F8 [weakness, medium, round 2]** US service renewals keep lapsing after discount requests. Price protection on separators excludes service pricing, yet Harbor Ridge's support is conditioned on service-renewal support. The US defence is incomplete without a service-pricing answer.  
  Actors: harbor_ridge, us_customers. Data: `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `LEDGER:service_renewals`
- **F9 [interaction, medium, round 1]** Harbor Ridge's 3% rebate is paid from the international growth budget. If US volume growth returns, the US defence draws on the SEA budget. Without a separate US line the rebate and defence costs blur into SEA spend.  
  Actors: harbor_ridge, sales_org. Data: `incentive_plan_2027.csv#Distributor rebate`, `decisions.csv#spearhead-southeast-asia`
- **F10 [weakness, medium, round 1]** Incentives push the sales team toward US deals. The sales bonus is 60% weighted on US bookings growth through Harbor Ridge. SEA quotas carry no accelerator, and the 1.5x accelerator applies only in North America.  
  Actors: sales_org. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#New-market accelerator`
- **F11 [opportunity, medium, round 1]** SEA has an opening. EU-made pumps and separators carry 0% duty in Singapore and Vietnam under the trade agreement. A regional rival opened an HCMC service centre, so local service staff and references are the lever to hold SEA orders.  
  Actors: sea_customers, sea_competitor. Data: `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `events_log.csv#2026-02-01-11`
- **F12 [weakness, medium, round 2]** Instrument drift: the Brno decision still reads armed on a 410-hour reading from 2026-10-19, while weekly data show 376 and the tripwire has fired. The revisit before 2026-12-07 is right, but the ledger and decision record need correcting.  
  Actors: operations. Data: `decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `LEDGER:instrument_drift`

## Decision points

- **Whether to trigger the Tampere fallback for US-SEP-2604 or keep Brno recovery with overtime and cross-training** by 2026-12-07 revisit, and before the 2027-01-15 ship date, on signal: Brno weekly US separator hours below 400 into January
- **Whether to release held US separator orders (including Hazelwick) and confirm price protection in writing for all of them** by Before the 2027-01-15 ship date for US-SEP-2604, on signal: Written price protection confirmed for every held order and Brno at 400 h/week
- **Whether to fund named local service staff and references per SEA country, and whether to extend the accelerator to SEA hires** by Before the SEA hold window closes in Feb 2027, on signal: SEA buyers still holding orders with no named local staff
- **Whether to re-test the SEA-vs-US spearhead choice now that the duty is 10% and the decision is still proposed** by Q1 2027 review, at the next 31-day trade bulletin check, on signal: Effective US duty on EU dosing-pump imports, and tariff-end probability

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| Has Brno restored US separator assembly to 400 hours a week? | brno_assembly_hours_weekly.csv#since-2026-09 | 400 or more hours a week | Under 400 in one or more weeks | Under 400 for three straight weeks, as in November | Hours stay under 400 into January; triggers Tampere fallback for US-SEP-2604 |
| Has the US duty on EU process equipment and pumps fallen below the decision tripwire of 5%? | instruments.csv#tariff-rate | Duty at or above 5% | Duty at 10%, the current operative rate | Duty below 5%; revisit the spearhead choice | Duty reaches 10% or moves on the 31-day trade bulletin |
| Is price protection confirmed in writing for all held US separator orders? | us_separator_orders_open.csv#US-SEP-2608 | Written confirmation for all held orders and release of Hazelwick | Confirmed for the four accounts only | Hazelwick still held past its scheduled ship date | Before the 2027-01-15 ship date |
| Are local service staff and references named for each SEA country? | decisions.csv#spearhead-southeast-asia | Named staff and references per country before the hold window closes | Named for one country only | None named; SEA buyers shift held volume to the regional rival | Before the SEA hold window closes in Feb 2027 |
| Are US service renewals renewing at list or lapsing on discount requests? | us_service_contract_renewals.csv#SC-US-001-2026-Q4 | Renewals at list price | Renewals only on discount | Renewals lapse after discount requests | Each quarterly renewal cycle |

## How to strengthen the move

- Ring-fence the US defence line and the Harbor Ridge rebate in a separate ledger so they cannot draw on the SEA budget.
- Make the 1.5x accelerator or a launch bonus apply to SEA hires for the first six months, so the SEA expansion can be used as planned.
- Name local SEA service staff and references per country before the hold lapses, using existing staff if the no-hiring rule stands.
- Set the Brno recovery plan against a fixed hours threshold with a dated Tampere fallback, and correct the decision record first.
- Offer price protection on service renewals as well as separators, so Harbor Ridge's support condition is met.
- Re-test the 3.5/2.5 split at the next trade bulletin check, since the 10% duty weakens the rationale for SEA.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 383,679,517 | -0.88M | -0.88M |
| After round 1 | 383,711,081 | +0.03M | -0.85M |
| After round 2 | 390,206,435 | +6.50M | +5.65M |
| After round 3 | 386,334,920 | -3.87M | +1.77M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +501,650 |
| 0 | vireon_move | `us_spend_eur_m` | -1,382,654 |
| 1 | harbor_ridge | `hr_effort_index` | +1,898,912 |
| 1 | us_competitor | `us_win_rate_pct` | -936,444 |
| 1 | sea_competitor | `sea_price_vs_local` | -471,831 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -345,032 |
| 1 | us_customers | `us_volume_change_pct` | -576,673 |
| 1 | sea_customers | `sea_volume_change_pct` | -348,106 |
| 1 | sales_org | `us_win_rate_pct` | +918,689 |
| 1 | sales_org | `us_service_renewal_rate_pct` | +79,357 |
| 1 | sales_org | `sales_effort_sea_index` | -382,179 |
| 1 | operations | `brno_us_hours_week` | +194,870 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | harbor_ridge | `hr_effort_index` | -15,427 |
| 2 | us_competitor | `us_win_rate_pct` | -831,574 |
| 2 | us_customers | `us_volume_change_pct` | +512,239 |
| 2 | sea_customers | `sea_volume_change_pct` | -479,203 |
| 2 | trade_policy | `us_duty_process_pct` | +1,539,602 |
| 2 | trade_policy | `us_duty_pumps_pct` | +5,613,074 |
| 2 | sales_org | `us_win_rate_pct` | +0 |
| 2 | operations | `brno_us_hours_week` | +52,523 |
| 2 | vireon | `sea_spend_eur_m` | -179,769 |
| 2 | vireon | `us_spend_eur_m` | +283,890 |
| 3 | harbor_ridge | `hr_effort_index` | -853,262 |
| 3 | us_competitor | `us_win_rate_pct` | -950,877 |
| 3 | us_customers | `us_volume_change_pct` | -912,584 |
| 3 | sea_customers | `sea_volume_change_pct` | -1,011,570 |
| 3 | sales_org | `us_win_rate_pct` | +0 |
| 3 | operations | `brno_us_hours_week` | -143,223 |
| | **Total** | | **+1,774,399** |

By actor: us_competitor -2.72M; sea_customers -1.84M; us_customers -1.32M; vireon_move -0.88M; sea_competitor -0.47M; vireon +0.10M; operations +0.10M; sales_org +0.62M; harbor_ridge +1.03M; trade_policy +7.15M

Lever effects: 35 valid, 0 invalid (100.0% valid); control tried 2 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 0 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: `hr_effort_index` at [89.9, 110.1] (as US volume (hr_effort_index scales US volume 1:1): harbor_ridge_monthly.csv, 10.1 points).

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,902,350; Southeast Asia EUR 1,185,034.

### Against holding the budget (`eng-hold-s1`, same seed 1)

The hold play faces the same tariff and competitors with the EUR 6M unspent, so reactions the move did not cause cancel out. This is the number to compare moves by.

| | move - hold (EUR) |
|---|---:|
| after round 1 | +2,884,499 |
| after round 2 | +10,925,959 |
| after round 3 | +8,454,638 |
| by market: Nordics | +0 |
| by market: Rest of Europe | +0 |
| by market: United States | +9,159,888 |
| by market: Southeast Asia | -705,251 |
| month-23 run-rate (per month) | +803,236 |

Spearhead revenue per euro (`SEA_REV_PER_EUR` = `US_REV_PER_EUR`, no data row) swept: 1: +5.30M; 2: +6.91M; 3: +8.45M; 4: +9.99M; 5: +11.53M. The sign holds across 1..5.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Over Dec 2026 to Feb 2027, Harbor Ridge puts a dedicated US push behind the four at-risk separator accounts, joint-quoting with Vireon on price-lost deals, and conditions our effort on Vireon committing the US EUR 2.5M to price-protection and service-renewal support. (`events_log.csv#2026-10-22-26`, `harbor_ridge_monthly.csv#last6`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Hold US list prices through Q1 2027 with no further raise. Within 30 days, quote 8-week lead times on every open US bid where Harbor Ridge is competing, and have our sales lead call the four open separator customers to present lead-time and service terms. (`events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`, `us_pipeline_deals.csv#summary`, `decisions.csv#spearhead-southeast-asia`)
- **Regional pump makers in Southeast Asia**: Within 30 days, cut our Southeast Asia list prices about 3% on dosing and process pumps in Singapore, Jakarta and Ho Chi Minh City, and push distributors to match with rebates on existing accounts. Pair it with a service-centre visit plan for HCMC accounts. (`spearhead_market_comparison.csv#Price position against local competitors`, `dosing_pump_market_annual.csv#2024-0`, `events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: Within three months (Dec 2026 to Feb 2027), we tell Harbor Ridge we renew US service contracts only with a discount, and we hold Hazelwick (US-SEP-2608) and other unplaced US separator orders until price protection is confirmed in writing. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2603`)
- **Water utilities and food processors in Southeast Asia**: Buyers in Singapore, Indonesia and Vietnam hold their 2027 Vireon pump and separator orders for a local service test. We shortlist the regional pump maker with a Ho Chi Minh City service centre alongside Vireon, and ask Vireon to name local service staff and references per country before we commit. Hold runs Dec 2026 to Feb 2027. (`events_log.csv#2026-02-01-11`, `spearhead_budget.csv#Application engineering for local water utilities`, `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Market growth for dosing pumps`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duties at 15% on EU process equipment and pumps through Q1 2027. No new US tariff or deal announcement. Re-check the US trade bulletin at each 31-day cadence. (`decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `us_tariffs_end_probability_daily.csv#monthly`)
- **Vireon's sales organisation (sales director and regional teams)**: Within three months (Dec 2026 to Feb 2027), the regional sales teams shift selling time toward US deals: we run joint pursuits with Harbor Ridge on price-threatened separator bids and contact the four open customers. SEA stays staffed at current levels, with no new SEA hiring push in Q1. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#New-market accelerator`, `company_profile.csv#Spearhead market budget 2027`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations will (1) treat the Brno tripwire as crossed and formally revisit decision brno-assembly before 2026-12-07; (2) restore US separator assembly hours to at least 400/week by December through overtime and cross-training of remaining fitters; (3) prepare a Tampere fallback for US-SEP-2604 if hours stay under 400 into January. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `assumptions.csv#brno-hours`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `instrument_readings.csv#brno-assembly-hours-4`)

*World update:* Vireon's split budget (EUR 3.5M SEA, EUR 2.5M US defence) meets a US base that is shrinking and a Brno plant below its 400-hour tripwire. Harbor Ridge conditions its effort on the US commitment, while SEA customers and a local rival act within 30 days. Brno hours (376) and fitter attrition limit how far the US defence can deliver.
- Chain harbor_ridge -> us_customers -> sales_org: Harbor Ridge's price-protection condition is met by the EUR 2.5M, but US customers still tie renewals and holds to discounts. Sales effort shifts toward US renewals at list, a partial offset that cannot fully close the gap.
- Chain operations -> us_customers -> us_competitor: Brno hours below 400 threaten the 2027-01-15 ship date on US-SEP-2604, while US customers hold orders and Tallgrass offers 8-week lead times. Delivery slippage gives rivals an opening on lead time and volume.
- Chain sea_competitor -> sea_customers -> sales_org: The local SEA price cut and customer service-test holds compound with Vireon's shift of selling time to the US and flat SEA staffing. SEA volume is squeezed from three sides at once.
- Chain trade_policy -> us_competitor -> harbor_ridge: Holding 15% US duty keeps Vireon priced above local rivals, so price-driven losses continue. Harbor Ridge's joint pricing must absorb that gap.

*Surprise for next round:* A US-EU tariff deal is announced that cuts the duty on EU pumps and separators to 10%, moving the tariff instrument out of the 15% zone. (plausible because: Tariff-end probability sits at 27% and the instrument reads 15.1% against a holding threshold below 10%, so a bulletin move would reshape the US margin case.)

*Vireon responds:* Offer price protection to the four open US separator accounts at list price, keep the 3.5/2.5 split, and do not raise US spend.. Change course if: Brno hours stay under 400 into January, or the US-EU duty cut to 10% is confirmed and US price losses rise, then shift part of US spend to SEA.

### Round 2
- **Harbor Ridge (US distributor)**: From March 2027, Harbor Ridge puts dedicated effort behind the four at-risk separator accounts and joint-quotes price-lost bids with Vireon. This starts only once Vireon confirms price protection for those four accounts in writing, with Hazelwick and other held orders released. (`spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-10-22-26`, `company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices through Q1 2027 with no raise. Our sales lead calls the four open Vireon separator accounts in Dec 2026 to present our 8-week lead times and service terms. We quote 8-week lead times on every open bid where Harbor Ridge competes. (`us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-05-14-13`, `events_log.csv#2025-07-01-5`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: Within 30 days, our Singapore, Jakarta and HCMC teams shortlist against Vireon on the 2027 orders held for local service tests. We keep the 3% dosing/process price cut, offer distributor rebates on existing accounts, and run the HCMC service-centre visit plan for Vietnamese accounts. We also name local service staff and references per country. (`events_log.csv#2026-02-01-11`, `dosing_pump_market_annual.csv#2024-0`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: From March 2027, release the holds on Hazelwick (US-SEP-2608) and other unplaced US separator orders once Vireon confirms price protection in writing for the four accounts. Keep US service renewals conditional on a discount and do not renew at list. (`us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2603`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Indonesia and Vietnam buyers keep 2027 Vireon pump and separator orders on hold through Feb 2027. We shortlist the regional pump maker with the HCMC service centre alongside Vireon, and require Vireon to name local service staff and references per country before we commit any volume. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_budget.csv#Application engineering for local water utilities`)
- **Trade policy and regulators (US, EU, ASEAN)**: Implement the announced US-EU deal by cutting the US duty on EU process equipment and pumps from 15% to 10% from month 3, then hold it there with no further cut in Q1 2027 while watching the 31-day trade bulletin. (`instruments.csv#tariff-rate`, `decisions.csv#spearhead-southeast-asia`, `spearhead_budget.csv#Marketing and regional trade fairs`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org shifts selling time to US deals from December: regional teams run joint pursuits with Harbor Ridge on price-threatened separator bids and call the four open accounts. SEA stays at the current reduced effort, with no new SEA hiring in Q1. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi) treats the Brno tripwire as crossed and revisits brno-assembly before 2026-12-07. Brno restores US separator hours to at least 400/week by December through overtime and cross-training. Tampere prepares a fallback for US-SEP-2604 if hours stay under 400 into January. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `headcount_monthly.csv#Brno`, `assumptions.csv#brno-hours`, `us_separator_orders_open.csv#US-SEP-2604`)

*World update:* Vireon's 3.5/2.5 split meets a shrinking US base and Brno at 376 h/week against a 400 h need. Harbor Ridge and Sales gate effort on written price protection. SEA buyers hold orders pending named local service staff, which the no-hiring plan may not supply. The 10% US-EU duty cut is now operative.
- Chain operations -> harbor_ridge -> us_customers: Brno hours below 400 threaten US-SEP-2604 (780 planned hours, ship 2027-01-15). Harbor Ridge's effort and US customers' hold releases both depend on written price protection and on-time delivery, so a slip hits both.
- Chain trade_policy -> us_competitor -> harbor_ridge: A 10% duty removes Tallgrass's cost edge, so it competes on 8-week lead time and price hold. Harbor Ridge's joint quoting must beat both, and the duty cut eases Vireon's own pricing.
- Chain us_competitor -> sales_org -> harbor_ridge: Vireon's price protection removes its price weapon on the four accounts. Sales is paid 60% on US bookings via Harbor Ridge, so the sales org's pull is tied to the same gated Harbor Ridge effort.
- Chain sea_competitor -> sea_customers -> sales_org: The rival's HCMC centre and 3% cut lead SEA buyers to hold orders. Vireon's flat SEA effort (no Q1 hiring, no accelerator) leaves it unable to name local staff to end the hold.

*Surprise for next round:* Brno's fitter count drops to 9 and weekly US separator hours fall below 370 for a third straight week, forcing a Tampere fallback on US-SEP-2604 and pushing its ship date past 2027-01-15. (plausible because: Fitters have fallen from 12 to 10 since September, with 2 more separator fitters leaving in November. Hours have been below 400 for three weeks.)

*Vireon responds:* Move EUR 0.5M from US to SEA for named local service staff and references, keep US price protection at four accounts, and keep Brno recovery on track.. Change course if: Brno hours stay below 370 for a third straight week (Tampere fallback proves insufficient), or the tariffs-end probability falls below 20% so US duty risk changes the mix. Watch us_tariffs_end_probability_daily.csv and brno_assembly_hours_weekly.csv.

### Round 3
- **Harbor Ridge (US distributor)**: From March 2027, Harbor Ridge keeps its effort at 110 on the four at-risk separator accounts and joint-quotes price-lost bids with Vireon. This starts only after Vireon confirms price protection for the four accounts in writing and releases the held US separator orders, including Hazelwick (US-SEP-2608). Harbor Ridge also tells Vireon that the EUR 0.5M cut from US to SEA weakens the joint-selling support, and that it will drop effort back toward baseline if US spend or price protection slips. (`spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-10-22-26`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices through Q1 2027 and keeps 8-week lead times on every open bid where Harbor Ridge competes. Our sales lead calls the four open Vireon separator accounts in Dec 2026 with lead-time and service terms. We do not match Vireon's price protection with new discounts, and we press the lead-time gap while Brno hours sit below 400. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Regional pump makers in Southeast Asia**: Over the next three months we hold the 3% dosing/process price cut and distributor rebates in Singapore, Jakarta and HCMC. We staff the HCMC service-centre visit plan and name local service staff and references per country to win the held SEA orders. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `dosing_pump_market_annual.csv#2024-0`)
- **Vireon's US customers (water utilities, food processors)**: From month 6, we keep the unplaced US separator orders (incl. Hazelwick US-SEP-2608) on hold unless Vireon confirms price protection in writing for all of them and Brno hours hold at 400/week. Pending that, we route new US separator needs to Tallgrass or other US makers with 8-week lead times. We keep service renewals discount-only. (`us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2603`, `events_log.csv#2026-05-14-13`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Indonesia and Vietnam buyers keep 2027 Vireon orders on hold past Feb 2027 unless Vireon names local service staff and references per country. Buyers shift the held volume to the regional pump maker with the HCMC service centre if none are named by then. (`events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`, `assumptions.csv#sea-demand`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold the US duty on EU process equipment and pumps at 10% through Q1 2027, with no further cut and no new US tariff or deal announcement. Re-check the trade bulletin at each 31-day cadence. (`instruments.csv#tariff-rate`, `us_tariffs_end_probability_daily.csv#monthly`, `decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `events_log.csv#2026-11-16-34`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org moves selling time to US deals from month 6: regional teams run joint pursuits with Harbor Ridge on price-threatened separator bids and call the four open accounts. SEA stays at reduced effort with no Q1 hiring; no SEA hiring or local service-staff push is funded. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi) keeps the Brno recovery to 400 h/week through overtime and cross-training, and prepares a Tampere fallback for US-SEP-2604 now, to be triggered if hours stay under 400 into January. (`brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `assumptions.csv#brno-hours`, `us_separator_orders_open.csv#US-SEP-2604`, `headcount_monthly.csv#Brno`, `meetings.csv#brno-capacity`)

*World update:* Vireon's 3.5/2.5 split meets a shrinking US base, Brno at 376 h/week (10 fitters), and SEA buyers holding orders pending named local service staff. Harbor Ridge gates effort on written price protection. The 10% US duty is operative.
- Chain operations -> us_competitor -> us_customers: Brno hours below 400 make Tallgrass's 8-week lead time the bid winner. US customers hold Vireon orders and route new needs to Tallgrass, compounding the volume loss.
- Chain sales_org -> sea_customers -> sea_competitor: A 60% US-weighted bonus and no SEA accelerator leave SEA unstaffed. Buyers hold orders pending named local staff, and the rival's HCMC centre and 3% cut win the held volume.
- Chain sales_org -> harbor_ridge -> us_customers: Sales shifts to US joint pursuits, but Harbor Ridge's effort depends on price protection and released holds. Protection for only four accounts keeps Harbor Ridge and US customers gated.
- Chain operations -> harbor_ridge -> us_customers: Brno hours and price protection are linked: Harbor Ridge and customers condition release on both, so a Brno shortfall keeps holds in place even if price protection is confirmed.
- Chain trade_policy -> us_competitor -> harbor_ridge: The 10% duty narrows the US price gap and eases price-lost bids. It weakens the SEA-over-US tariff rationale, so the split's SEA case is harder to defend.
- Chain us_customers -> sea_customers -> sales_org: Service-renewal discounting and held orders on both sides drain near-term revenue, while the sales org's US-only focus leaves no SEA effort to recover it.

*Vireon responds:* Stay the course at 4 SEA / 2 US, keep four price-protection accounts, and hold the Brno recovery plan.. Change course if: Brno hours stay under 400 into January (trigger Tampere fallback), or Harbor Ridge cuts effort below 110, or the US-EU duty moves from 10%, or tariffs-end probability rises above the 31% recorded.
