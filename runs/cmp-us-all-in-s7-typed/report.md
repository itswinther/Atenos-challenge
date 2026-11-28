# Counterplay debrief: The US as the 2027 spearhead market

Run `cmp-us-all-in-s7-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 7.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** Brno US assembly is at 376 hours against the armed 400 tripwire, with 10 fitters. The US move is not executable until hours recover. Reallocating European fitters shifts the constraint to Tampere work.  
  Actors: operations, sales_org. Data: `brno_assembly_hours_weekly.csv#since-2026-09`, `assumptions.csv#brno-hours`, `decisions.csv#brno-assembly`, `headcount_monthly.csv#Brno`
- **F2 [interaction, high, round 1]** Granting price protection to the four accounts cuts Vireon's US margin from 31.0% to 18.0%. It protects Harbor Ridge commission and recovers price losses, so the grant has a real cost.  
  Actors: harbor_ridge, us_customers, trade_policy. Data: `LEDGER:us_separators_at_5pct`, `LEDGER:us_separators_at_15pct`, `events_log.csv#2026-10-22-26`, `harbor_ridge_monthly.csv#last6`
- **F3 [weakness, high, round 2]** Price drives 89 of 235 lost US deals and 42.9% of monthly losses. The 15% duty keeps the 12% surcharge, so price protection for four accounts does not close the core price gap.  
  Actors: trade_policy, harbor_ridge, us_competitor. Data: `us_pipeline_deals.csv#summary`, `instruments.csv#lost-on-price`, `spearhead_market_comparison.csv#Price position against local competitors`, `harbor_ridge_monthly.csv#last6`
- **F4 [weakness, high, round 1]** Moving the budget and selling time to the US leaves SEA on flat quotas with no accelerator, while a rival adds HCMC service. SEA is at price parity with a 0% Singapore tariff, so Vireon gives up its cheapest market.  
  Actors: sales_org, sea_customers, sea_competitor. Data: `decisions.csv#spearhead-southeast-asia`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-02-01-11`, `tariff_schedule.csv#Singapore-6`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`
- **F5 [weakness, high, round 3]** Withholding price protection keeps the four accounts' open separator orders on hold. Harbor Ridge's 10-point effort lift stays conditional on the grant, so the delay costs US volume.  
  Actors: harbor_ridge, us_customers. Data: `events_log.csv#2026-10-22-26`, `harbor_ridge_monthly.csv#last6`
- **F6 [weakness, medium, round 1]** The spearhead case rests on tariffs ending. The duty is 15.1% and tariff-end odds fell to 27%, above the 10% review trigger. The US may stay price-disadvantaged.  
  Actors: trade_policy. Data: `instruments.csv#tariffs-end-probability`, `instrument_readings.csv#tariffs-end-probability-9`, `events_log.csv#2026-11-04-31`, `LEDGER:tariffs_end_probability_pct`
- **F7 [interaction, medium, round 3]** The sales bonus is weighted 60% on US bookings and the executive LTI ignores SEA revenue. Incentives pull effort to the US, so the SEA shift will be hard to reverse.  
  Actors: sales_org. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Executive long-term incentive`
- **F8 [opportunity, medium, round 2]** Restoring Brno to 400+ hours removes Tallgrass's 8-week lead-time pitch. Lead time caused 39 lost US deals, so restoring capacity is the cheapest counter to lost lead-time bids.  
  Actors: operations, us_competitor. Data: `us_pipeline_deals.csv#summary`, `brno_assembly_hours_weekly.csv#since-2026-09`
- **F9 [opportunity, medium, round 2]** Granting price protection is the cheapest fast US win. Harbor Ridge's 10-point effort lift and the four accounts' order release both depend on it.  
  Actors: harbor_ridge, us_customers. Data: `events_log.csv#2026-10-22-26`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`
- **F10 [opportunity, medium, round 3]** Preventing SEA loss may be cheaper than US recovery. Buyers require a named local service plan and references, so a small SEA service commitment could keep the HCMC shortlist.  
  Actors: sea_customers, sea_competitor. Data: `events_log.csv#2026-11-16-34`, `company_profile.csv#Southeast Asia`
- **F11 [weakness, medium, round 3]** Two evidence readings are stale. The Brno tripwire was recorded as holding at 410 in October, but the weekly data shows 376 and the tripwire fired. The tariff reading is also stale.  
  Actors: operations. Data: `instrument_readings.csv#brno-assembly-hours-4`, `decisions.csv#brno-assembly`, `LEDGER:instrument_drift`

## Decision points

- **Grant price protection to the four pending accounts now, or hold until Brno holds 400+ hours.** by December 2026, when Harbor Ridge's written request is due, on signal: Weekly Brno US assembly hours against the 400 tripwire
- **Commit any further US spearhead spend, or keep SEA funded.** by About 2026-12-23, the next tariff bulletin reading, on signal: Published duty rate against the 10% review trigger
- **Offer a named local service plan and references in SEA before renewal talks.** by February 2027, before Vireon's renewal talks, on signal: Whether Singapore, Jakarta or HCMC distributors sign early renewals with the HCMC regional pump maker
- **Confirm the two fitter backfills and overtime at Brno.** by Before the next weekly review, on signal: Brno US assembly hours at 400 or more for consecutive weeks

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| Is Brno US assembly at 400 hours a week or more? | brno_assembly_hours_weekly.csv#since-2026-09 | 400 or more hours a week | Below 400 hours a week | Below 376 hours a week | Any weekly reading below 400 hours |
| Has the US duty on EU process equipment fallen to 10%? | instruments.csv#tariff-rate | Below 10% | 10% to 15% | 15% or more | Tariff reaches 10% |
| Are tariffs on EU goods likely to end within 12 months? | instruments.csv#tariffs-end-probability | Below 40% | 40% to 70% | 70% or more | Above 70% |
| Is price still the main reason for lost US deals? | instruments.csv#lost-on-price | 35% or more of lost deals | 25% to 35% | Below 25% | Below 20% |

## How to strengthen the move

- Restore Brno to 400+ hours with a buffer before any US push, and backfill the two fitter leavers.
- Replace European fitters reallocated to US lines so Tampere work is not squeezed.
- Pair the price-protection grant with a Brno recovery plan and track it weekly.
- Fund a small SEA service commitment (named local service plan and references) before February 2027 renewals.
- Add an SEA accelerator or quota so the incentive plan stops pulling effort away from SEA.
- Correct the stale Brno and tariff readings in the decision log before the next review.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 381,207,990 | -3.35M | -3.35M |
| After round 1 | 378,683,293 | -2.52M | -5.88M |
| After round 2 | 380,157,166 | +1.47M | -4.40M |
| After round 3 | 380,470,783 | +0.31M | -4.09M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `us_spend_eur_m` | -3,352,531 |
| 1 | harbor_ridge | `hr_effort_index` | +951,585 |
| 1 | us_competitor | `us_win_rate_pct` | -1,566,882 |
| 1 | us_customers | `us_volume_change_pct` | -1,281,879 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -362,283 |
| 1 | sea_customers | `sea_volume_change_pct` | -512,421 |
| 1 | sales_org | `sales_effort_sea_index` | +0 |
| 1 | operations | `brno_us_hours_week` | +247,183 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | harbor_ridge | `hr_effort_index` | +781,912 |
| 2 | us_competitor | `us_win_rate_pct` | +0 |
| 2 | sea_competitor | `sea_volume_change_pct` | -256,210 |
| 2 | us_customers | `us_volume_change_pct` | +560,104 |
| 2 | us_customers | `us_service_renewal_rate_pct` | +0 |
| 2 | sales_org | `sales_effort_sea_index` | +0 |
| 2 | operations | `brno_us_hours_week` | +0 |
| 2 | vireon | `us_spend_eur_m` | +1,374,768 |
| 2 | vireon | `sea_spend_eur_m` | -986,701 |
| 3 | sea_competitor | `sea_volume_change_pct` | -241,679 |
| 3 | sea_customers | `sea_volume_change_pct` | +241,679 |
| 3 | sales_org | `us_win_rate_pct` | +313,617 |
| 3 | operations | `brno_us_hours_week` | +0 |
| | **Total** | | **-4,089,738** |

By actor: vireon_move -3.35M; us_competitor -1.57M; us_customers -1.08M; sea_competitor -0.50M; sea_customers -0.27M; operations +0.25M; sales_org +0.31M; vireon +0.39M; harbor_ridge +1.73M

Lever effects: 26 valid, 0 invalid (100.0% valid); control tried 0 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 1 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: none.

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,754,861; Southeast Asia EUR 1,100,193.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge will (1) in December 2026, formally ask Vireon to grant price protection to the four accounts that asked for it, and (2) raise US selling effort on Vireon separators by 10 points from month 0, conditional on that protection being granted. Until then, effort on unprotected separator bids stays at 100. (`incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Hold Tallgrass list prices with no cut. From December 2026, our sales team targets Harbor Ridge-contested US bids where Vireon's lead time is the weak point, selling our 8-week lead time from the second plant. We do not match any Vireon surcharge. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `events_log.csv#2026-03-01-12`, `decisions.csv#spearhead-southeast-asia`)
- **Regional pump makers in Southeast Asia**: Over Dec 2026 to Feb 2027, hold list price at par, renew key Singapore, Jakarta and Ho Chi Minh City distributor agreements early, and add service-engineer coverage in Ho Chi Minh City to match the new regional service centre. We do not cut price. (`decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-16-34`, `incentive_plan_2027.csv#Southeast Asia quotas`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-02-01-11`)
- **Vireon's US customers (water utilities, food processors)**: Over Dec 2026 to Feb 2027, the purchasing managers at the four price-protection accounts (Juniper Reach Poultry, Brindlemoor, Juniper Reach Wastewater, Rushholt) hold open separator orders until Vireon grants price protection. Renewals in the same accounts go to discount-only terms. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: From Dec 2026 to Feb 2027, our Singapore, Jakarta and HCMC buyers shortlist the HCMC-based regional pump maker alongside Vireon for new dosing-pump tenders. We require a named local service plan and local references before awarding Vireon any new SEA orders. (`decisions.csv#spearhead-southeast-asia`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_budget.csv#Application engineering for local water utilities`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold the US duty on EU process equipment and EU pumps at 15%. No new relief or concession in the next three months. Publish the review trigger at 10% on the US trade bulletin each month (next reading about 2026-12-23). (`instruments.csv#tariff-rate`, `events_log.csv#2026-11-04-31`, `instruments.csv#tariffs-end-probability`, `instrument_readings.csv#tariffs-end-probability-9`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`)
- **Vireon's sales organisation (sales director and regional teams)**: From December 2026, Vireon's regional sales teams shift most selling time from Southeast Asia to US deals, prioritising North American pipeline that qualifies for the 1.5x accelerator and the US entry bonus. Singapore, Jakarta and Ho Chi Minh City keep covering existing SEA accounts at reduced effort. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#US entry bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi, Brno) restores US assembly hours to at least 400 a week from December 2026 through overtime and reallocating fitters to the two US separator lines. Brno backfills the two November leavers before the next weekly review, and the tripwire is re-read on current weekly data. (`brno_assembly_hours_weekly.csv#since-2026-09`, `assumptions.csv#brno-hours`, `decisions.csv#brno-assembly`, `events_log.csv#2026-09-25-21`, `headcount_monthly.csv#Brno`)

*World update:* The US spearhead lands with the 15.1% duty still holding and tariff-end odds down to 27%. Four price-protection requests are pending, and Brno US hours are at 376, below the 400 tripwire. Tallgrass sells lead time, while SEA effort is cut and rivals move in.
- Chain trade_policy -> us_customers -> harbor_ridge -> us_customers: The 15% duty holds, so price-driven losses stay high. Four accounts hold orders until price protection is granted, and renewals move to discount-only terms.
- Chain sales_org -> sea_customers -> sea_competitor: Selling time shifts to US accelerator deals. SEA buyers shortlist the HCMC rival, which locks in distributors. SEA volume falls, starting in month 3.
- Chain harbor_ridge -> operations -> us_competitor: Harbor Ridge's extra US effort depends on protection. Brno must return to 400 hours to deliver it. Tallgrass uses 8-week lead time on the same contested bids.

*Surprise for next round:* Brno US assembly hours fall below 376 again after the November leavers are not backfilled, pushing US separator deliveries late in December. (plausible because: Hours have been below 400 for three weeks, fitters are at 10, and backfill is only planned before the next review.)

*Vireon responds:* Grant price protection to the four pending accounts when Harbor Ridge asks, keep the EUR 6M US spend, and restore Brno to 400 or more hours weekly.. Change course if: Brno hours stay below 400 for two more weekly reads, or tariff-end odds fall below 20% or the 10% review trigger is hit, shifting toward option 3.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge supports Vireon's grant of price protection to the four pending accounts (Juniper Reach Poultry, Brindlemoor, Juniper Reach Wastewater, Rushholt) and, once granted, lifts Vireon separator selling effort by 10 points from March 2027. We keep quoting Vireon separators at list and prioritise those four accounts' renewals. (`company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds list prices with no cut and no surcharge match. From December 2026 our sales team leads with our 8-week second-plant lead time on Harbor Ridge-contested US bids where Vireon's late deliveries are the weak point. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `instruments.csv#lost-on-price`)
- **Regional pump makers in Southeast Asia**: Over Dec 2026 to Feb 2027, hold list price at par, renew key Singapore, Jakarta and HCMC distributor agreements early, and add service-engineer coverage in HCMC. Our buyers shortlist us alongside Vireon on new dosing-pump tenders and require a named local service plan and local references. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: Purchasing managers at the four price-protection accounts (Juniper Reach Poultry, Brindlemoor, Juniper Reach Wastewater, Rushholt) hold open separator orders from Dec 2026 to Feb 2027 until Vireon grants protection. Their renewals move to discount-only terms. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`)
- **Water utilities and food processors in Southeast Asia**: From Dec 2026 to Feb 2027, our Singapore, Jakarta and HCMC buyers shortlist the HCMC-based regional pump maker alongside Vireon for new dosing-pump tenders. We award no new SEA orders to Vireon until it provides a named local service plan and local references. (`events_log.csv#2026-02-01-11`, `events_log.csv#2026-11-16-34`, `company_profile.csv#Southeast Asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold the US duty on EU process equipment and EU pumps at 15%. Grant no new relief or concession through the next three months (to about 2027-02). Publish the 10% review trigger on the US trade bulletin monthly, next reading about 2026-12-23. (`instruments.csv#tariff-rate`, `events_log.csv#2026-11-04-31`, `instrument_readings.csv#tariffs-end-probability-9`, `us_tariffs_end_probability_daily.csv#monthly`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`)
- **Vireon's sales organisation (sales director and regional teams)**: From month 0, shift most regional selling time from Singapore, Jakarta and HCMC to qualifying North American pipeline. Keep existing SEA accounts covered at a reduced effort. Deepen the SEA effort cut from month 3 to about 80 (index). (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#US entry bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi) backfills the two November fitter leavers and adds overtime at Brno so US separator assembly reaches at least 400 hours a week before the next weekly review. Until backfill lands, Brno reallocates fitters from European work to the two US lines. (`brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `assumptions.csv#brno-hours`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `instrument_readings.csv#brno-assembly-hours-4`, `company_profile.csv#Plants`)

*World update:* Tariff holds at 15.1% and end-odds are 27%. Four price-protection requests are pending. Brno US hours are 376, below the 400 tripwire, and the tripwire is armed. Tallgrass is selling 8-week lead time. SEA effort is being cut while a rival shortlists alongside Vireon.
- Chain operations -> us_competitor -> harbor_ridge: Brno hours below 400 cause late deliveries, which Tallgrass pitches as lead-time weakness on Harbor Ridge bids. Lost bids cut Harbor Ridge's commission base, which keeps its effort conditional.
- Chain harbor_ridge -> us_customers: Vireon's price-protection grant releases Harbor Ridge's +10 effort, and the four accounts release held separator orders. Without the grant, the hold and discount-only renewals persist.
- Chain trade_policy -> us_competitor: Holding the 15% duty leaves the 12% US surcharge in place and price drives losses, which Tallgrass's no-surcharge-match stance exploits.
- Chain sales_org -> sea_customers -> sea_competitor: The accelerator moves selling time to North America, SEA effort falls, and SEA buyers shortlist the HCMC rival, which then takes share through service and distributors.

*Surprise for next round:* A Singapore or Jakarta distributor signs an early renewal with the HCMC regional pump maker before Vireon's February 2027 renewal talks, and a second SEA tender is lost to the local service plan. (plausible because: Vireon's SEA effort is cut to 90 then about 80, and the sales org is shifting to North America. The rival opened an HCMC service centre and is already shortlisted alongside Vireon.)

*Vireon responds:* Move EUR 2M from US to HCMC service and references. Grant price protection to the four accounts only once Brno is at 400+ hours.. Change course if: Brno stays below 400 hours for two weeks, or the US trade bulletin reading crosses the 10% review trigger, which would favour restoring US spend.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge formally asks Vireon in writing, in December 2026, to grant price protection to the four pending accounts now, not after Brno reaches 400 hours. Our 10-point effort lift stays conditional on that grant. We keep quoting separators at list and prioritise those four accounts' renewals. (`harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `incentive_plan_2027.csv#Sales leadership bonus`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass keeps list prices unchanged with no surcharge match. From December 2026, our sales team leads with our 8-week second-plant lead time on Harbor Ridge-contested US bids where Vireon's late deliveries are the weak point. We do not change our existing effects. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `us_lost_deals_price_share_monthly.csv#last8`, `decisions.csv#spearhead-southeast-asia`)
- **Regional pump makers in Southeast Asia**: Singapore, Jakarta and HCMC teams hold list price at par and renew key distributor agreements early, before Vireon's February 2027 renewal talks. HCMC adds service engineers and a named local service plan, and buyers keep shortlisting us alongside Vireon on new dosing-pump tenders. (`events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-11-16-34`)
- **Vireon's US customers (water utilities, food processors)**: Purchasing managers at the four price-protection accounts hold open separator orders until Vireon grants protection. Renewals in those accounts move to discount-only terms. No new commitments before Brno reaches 400+ hours. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Jakarta and HCMC buyers keep the HCMC regional pump maker on the shortlist for new dosing-pump tenders from Dec 2026 to Feb 2027. We award no new SEA orders to Vireon until it delivers a named local service plan and local references, and we review once those are in hand. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `assumptions.csv#sea-demand`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold the US duty on EU process equipment and EU pumps at 15%. Grant no new relief or concession through about 2027-02. Publish the 10% review trigger on the US trade bulletin monthly, next reading about 2026-12-23. (`instruments.csv#tariff-rate`, `events_log.csv#2026-11-04-31`, `us_tariffs_end_probability_daily.csv#monthly`, `instrument_readings.csv#tariffs-end-probability-9`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `events_log.csv#2026-11-15-33`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org keeps selling time on qualifying North American pipeline, prioritising Harbor Ridge-contested bids, and keeps SEA on reduced-effort coverage of existing accounts at index 80. No SEA price cut, no new SEA hires, no discretionary SEA renewal push. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Executive long-term incentive`, `events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi) restores Brno US assembly to at least 400 hours a week: backfill the two November fitter leavers, add overtime, and keep fitters reallocated from European work to the two US lines until backfill lands. Track the weekly reading against the 400 tripwire, and recommend Vireon hold the price-protection grant until Brno holds 400+. (`brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `assumptions.csv#brno-hours`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `instrument_readings.csv#brno-assembly-hours-4`)

*World update:* Tariff holds at 15.1% with end-odds at 27%. Four price-protection requests are pending. Brno US hours are 376 against the armed 400 tripwire. SEA effort is cut to index 80 while a rival shortlists alongside Vireon. Tallgrass sells an 8-week lead time.
- Chain harbor_ridge -> us_customers -> operations -> us_competitor: Harbor Ridge's protection request holds four accounts' orders. Brno at 376 hours keeps deliveries late, and Tallgrass pitches that gap on contested bids. Protection and Brno recovery are linked, so a slip in either compounds the other.
- Chain sales_org -> sea_customers -> sea_competitor: The 1.5x accelerator covers only North America, and SEA quotas carry none. Selling time moves to the US, and SEA buyers withhold awards until a local service plan exists. The HCMC rival locks distributors and shortlist slots.
- Chain trade_policy -> us_customers -> us_competitor: The 15% duty is held with no relief to about 2027-02, so the US price gap persists. Price drives about 43% of lost deals. Customers push for discounts and let service contracts lapse.
- Chain operations -> sales_org -> harbor_ridge: Reallocating European fitters to US lines is the only route to 400 hours. If the US sales push outruns Brno capacity, late deliveries erode the win rate, and Harbor Ridge's conditional effort lift goes unearned.

*Vireon responds:* Hold the price-protection grant until Brno holds 400+ hours. Keep US EUR 4M / SEA EUR 2M and restore fitters and overtime.. Change course if: Brno holds at least 400 hours for two consecutive weeks: grant protection. If a US account lapses or Harbor Ridge withdraws the lift, reopen option 1 or 2.
