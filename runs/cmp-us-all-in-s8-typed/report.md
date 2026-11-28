# Counterplay debrief: The US as the 2027 spearhead market

Run `cmp-us-all-in-s8-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 8.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** The US channel is weakening. Harbor Ridge volume fell 27.0% yoy in November, and it cuts 5 effort points from January unless price protection is granted by mid-December. Four accounts seek protection.  
  Actors: harbor_ridge, us_customers. Data: `events_log.csv#2026-10-22-26`, `harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`
- **F2 [weakness, high, round 1]** Separator margin falls from 31% to 18% on the EUR 6.2M list at the 15% duty. The US-SEP-2609 order shows the same drop, so price protection on four accounts decides the margin case.  
  Actors: trade_policy, us_customers. Data: `LEDGER:us_separators_at_5pct`, `LEDGER:us_separators_at_15pct`, `us_separator_orders_open.csv#US-SEP-2609`, `instruments.csv#tariff-rate`
- **F3 [weakness, high, round 3]** Price is the core US problem, not only lead time. Lost-on-price share is 42.9% month to date, and Tallgrass has 52 joint-pipeline losses. Tallgrass's January cut would widen this gap.  
  Actors: us_competitor. Data: `LEDGER:lost_on_price_share_pct_monthly`, `us_lost_deals_price_share_monthly.csv#last8`, `us_pipeline_deals.csv#summary`
- **F4 [opportunity, high, round 1]** Trade relief is the largest single lever on the margin gap. The tariff-end probability is 27%, below the 40 holding threshold, and the duty stays at 15%. The US push must work at a 12% surcharge.  
  Actors: trade_policy. Data: `LEDGER:tariffs_end_probability_pct`, `instruments.csv#tariffs-end-probability`, `spearhead_market_comparison.csv#Price position against local competitors`, `us_tariffs_end_probability_daily.csv#monthly`
- **F5 [weakness, high, round 2]** Incentives pull effort toward a shrinking channel. The sales bonus is 60% weighted on US bookings through Harbor Ridge, and the 1.5x accelerator covers North America only. The Harbor Ridge rebate has paid EUR 0 every month, so it has no growth reason to push Vireon separators.  
  Actors: sales_org, harbor_ridge. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`
- **F6 [interaction, medium, round 1]** SEA is exposed. Singapore is alone against a rival with a Ho Chi Minh City service centre, and buyers shortlist that rival for dosing-pump volume. Vireon needs local service references and response times before new awards.  
  Actors: sea_competitor, sea_customers, sales_org. Data: `events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`, `tariff_schedule.csv#Singapore-6`, `spearhead_budget.csv#Application engineering for local water utilities`
- **F7 [weakness, medium, round 1]** The Brno tripwire is breached. Weekly US assembly is 376 hours against the 400 floor. The October reading of 410 hid the drift, and the decision record still reads armed.  
  Actors: operations. Data: `brno_assembly_hours_weekly.csv#since-2026-09`, `instrument_readings.csv#brno-assembly-hours-4`, `decisions.csv#brno-assembly`, `LEDGER:brno`, `LEDGER:instrument_drift`
- **F8 [weakness, medium, round 3]** Price protection takes effect from month 3, so held separator orders stay frozen until then. Service renewals stay discount-only, so none can go out at list.  
  Actors: us_customers, harbor_ridge. Data: `events_log.csv#2026-10-22-26`, `LEDGER:service_renewals`
- **F9 [opportunity, medium, round 1]** Harbor Ridge's 23% commission on list survives only if price protection holds. Granting protection on the four accounts keeps the channel aligned with the US spearhead.  
  Actors: harbor_ridge. Data: `company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`

## Decision points

- **Grant or refuse written price protection on the four Harbor Ridge accounts, which decides whether held separator orders release.** by Mid-December 2026, on signal: Harbor Ridge's written request and the four accounts' order holds
- **Whether to move part of the EUR 2M SEA budget into local service references and Ho Chi Minh City support, or hold the current Singapore plan.** by End of December 2026, on signal: Whether the HCMC rival stays shortlisted in the second-source tender
- **Whether Brno has restored 400+ US assembly hours, or whether US assembly must move.** by January 2027, on signal: Weekly Brno hours against the 400 floor
- **Whether to revisit the 4/2 split if the US duty reaches the 10% trigger.** by Each 31-day trade bulletin reading, on signal: US duty rate in the trade bulletin
- **Whether to respond to Tallgrass's January cut with a price move.** by January 2027, on signal: Confirmed Tallgrass US list price cut

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| What tariff does the US charge on EU process equipment? | The US trade bulletin | Below 10% | 10% to 15% | 15% or more | Tariff reaches 10% |
| Are Brno weekly US assembly hours back at the floor? | brno_assembly_hours_weekly.csv weekly reports | At or above 400 hours a week | Below 400 hours in any week, with recovery under way | Still below 400 hours by January 2027 | Any week below the 400 floor in January 2027 |
| Is Harbor Ridge US volume recovering? | harbor_ridge_monthly.csv monthly volume growth yoy | Volume growth yoy recovers from November's -27.0% | Volume growth stays negative with no clear recovery | Harbor Ridge cuts effort from January as signalled | Harbor Ridge's January 2027 effort cut |
| Is lost-on-price share easing? | us_lost_deals_price_share_monthly.csv | Below the trailing 43.0% | Near 43.0% | Above 43.0% for two consecutive months | Month-end lost-on-price reading |
| Is Vireon still in the SEA second-source tender? | SEA procurement shortlist status | Vireon submits local references and response times and stays shortlisted | Shortlist open but Vireon not yet submitted | HCMC rival takes the new dosing-pump awards | Each procurement shortlist update |

## How to strengthen the move

- Answer Harbor Ridge in writing before mid-December and release the four frozen accounts as early as possible, not only from month 3.
- Fix the Brno tripwire record: re-read weekly hours against the 400 floor and retire the stale October 410 reading.
- Rebalance the sales bonus and accelerator so SEA and Harbor Ridge margin, not only US bookings, count toward pay.
- Put a service-references plan in place for SEA, using the EUR 0.8M application engineering line, before the tender closes.
- Assumption: SEA demand growth is unverified, so the case for cutting SEA effort rests on unproven demand.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 381,207,990 | -3.35M | -3.35M |
| After round 1 | 377,942,343 | -3.27M | -6.62M |
| After round 2 | 377,551,742 | -0.39M | -7.01M |
| After round 3 | 378,009,642 | +0.46M | -6.55M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `us_spend_eur_m` | -3,352,531 |
| 1 | harbor_ridge | `hr_effort_index` | -985,028 |
| 1 | us_competitor | `us_win_rate_pct` | -973,121 |
| 1 | sea_competitor | `sea_volume_change_pct` | -437,520 |
| 1 | us_customers | `us_volume_change_pct` | -947,481 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -258,774 |
| 1 | sea_customers | `sea_volume_change_pct` | -667,668 |
| 1 | sales_org | `sales_effort_sea_index` | +0 |
| 1 | operations | `brno_us_hours_week` | +217,899 |
| 1 | vireon | `us_spend_eur_m` | +1,365,777 |
| 1 | vireon | `sea_spend_eur_m` | -579,732 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | sea_competitor | `sea_volume_change_pct` | +0 |
| 2 | sea_customers | `sea_volume_change_pct` | -287,086 |
| 2 | operations | `brno_us_hours_week` | -103,516 |
| 3 | harbor_ridge | `hr_effort_index` | +0 |
| 3 | sea_competitor | `sea_volume_change_pct` | -125,376 |
| 3 | us_customers | `us_volume_change_pct` | +550,913 |
| 3 | operations | `brno_us_hours_week` | +32,364 |
| | **Total** | | **-6,550,879** |

By actor: vireon_move -3.35M; harbor_ridge -0.99M; us_competitor -0.97M; sea_customers -0.95M; us_customers -0.66M; sea_competitor -0.56M; sales_org +0.00M; operations +0.15M; vireon +0.79M

Lever effects: 29 valid, 0 invalid (100.0% valid); control tried 2 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 0 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: none.

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,644,347; Southeast Asia EUR 1,070,911.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps effort on the four price-protection accounts at 100 and asks Vireon in writing, by mid-December 2026, to grant price protection there. It offers no discounts itself. From January 2027 it moves 5 effort points from Vireon separators on price-lost US deals to non-Vireon lines. (`events_log.csv#2026-10-22-26`, `company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `us_separator_orders_open.csv#US-SEP-2609`, `decisions.csv#spearhead-southeast-asia`)
- **Tallgrass Pump Works and other US local makers**: Hold our US list prices through Q1 2027 with no new cuts. Sales leads with our 8-week lead time from the second plant on Harbor Ridge-contested bids, starting December 2026, and targets accounts where Vireon's surcharge leaves it most exposed. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Price position against local competitors`, `us_lost_deals_price_share_monthly.csv#last8`)
- **Regional pump makers in Southeast Asia**: Over the next three months (Dec 2026 to Feb 2027), our sales director leads a defence of our Southeast Asia accounts. We hold list prices at par, extend service visits and distributor support in Singapore, Jakarta and Ho Chi Minh City, and prioritise renewals with our largest SEA customers before Vireon's Singapore team can expand. (`spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-16-34`)
- **Vireon's US customers (water utilities, food processors)**: Purchasing at the four Harbor Ridge price-protection accounts (Juniper Reach Poultry Processing, Brindlemoor Regional Water Utility, Juniper Reach Wastewater Commission, Rushholt Produce Packers) asks Harbor Ridge in Dec 2026 for written price protection before releasing open separator orders. Service renewals go out only with discount terms. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Within months 0-2, SEA procurement teams in Singapore, Jakarta and Ho Chi Minh City open a second-source tender for new dosing-pump volume, shortlisting the regional pump maker that opened an HCMC service centre. Vireon must show local service references and response times before it gets new awards. (`decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `assumptions.csv#sea-demand`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold the US duty on EU process equipment and pumps at 15% through the next three months. No relief announced in Dec 2026 to Feb 2027. Revisit when the duty-rate reading reaches 10%. (`instruments.csv#tariff-rate`, `events_log.csv#2026-11-15-33`, `instruments.csv#tariffs-end-probability`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `events_log.csv#2026-11-04-31`)
- **Vireon's sales organisation (sales director and regional teams)**: Over Dec 2026 to Feb 2027, the sales org shifts selling time from Southeast Asia to US pursuit: Harbor Ridge joint pipeline reviews, and Vireon's own US office set-up so the entry bonus triggers in 2027. SEA stays on flat quotas with reduced effort. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#US entry bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi, Brno plant) treats the Brno tripwire as breached now: weekly US assembly hours are 376 against a 400 floor. From December 2026, Brno backfills the two fitters who leave in November by moving existing Brno hires onto separator lines and adding overtime, targeting 400+ hours a week by January 2027. Tampere keeps European orders. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `assumptions.csv#brno-hours`, `events_log.csv#2026-09-25-21`, `headcount_monthly.csv#Brno`, `events_log.csv#2025-10-01-9`)

*World update:* The US-first move lands on a weaker US channel: Harbor Ridge cuts effort, four accounts seek price protection, and the 15% duty holds. Separator margin falls from 31% to 18% on EUR 6.2M list (ledger). SEA is left to Singapore while rivals push. Assumption: SEA demand growth is unverified. Brno tripwire is breached in data (376 vs 410 recorded).
- Chain us_customers -> harbor_ridge -> us_competitor: Four price-protection requests trigger Harbor Ridge's written demand and hold orders. Harbor Ridge moves 5 effort points off Vireon separators, and the competitor presses lead time and held prices on the same deals.
- Chain sales_org -> sea_competitor -> sea_customers: Incentives shift effort to the US, leaving SEA flat-quota. The rival defends accounts on service, and SEA buyers open a second-source tender, compounding SEA volume loss.
- Chain trade_policy -> us_customers -> us_volume: The 15% duty persists with no trigger for relief, keeping EU pumps priced above local rivals and reinforcing price-driven losses that drive the protection requests.
- Chain operations -> sales_org: Brno hours (376, below 400) cap US delivery regardless of sales push; backfill via overtime and reassignment takes time, so US order delivery slips while sales effort rises.

*Surprise for next round:* Tallgrass Pump Works, already the source of 52 joint-pipeline losses, cuts its US list prices by about 10% in January 2027 and offers the same 8-week lead time to Harbor Ridge accounts. (plausible because: Tallgrass has 8-week lead times and 52 losses to Vireon through Harbor Ridge, and price is the top loss reason (89), so a price move would hit the price-protection accounts first.)

*Vireon responds:* Split: EUR 4M US, EUR 2M SEA, and price protection for the four Harbor Ridge accounts from month 3.. Change course if: Revert to US-first if the duty-rate reading reaches 10% (duty currently 15%). Pull back further if tariffs-end probability exceeds 40% (now 27%) or Brno stays below 400 hours in January 2027.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge asks Vireon in writing, by mid-December 2026, to grant price protection on the four accounts (Juniper Reach Poultry Processing, Brindlemoor Regional Water Utility, Juniper Reach Wastewater Commission, Rushholt Produce Packers). We keep effort at 100 on those four, offer no discounts ourselves, and from January 2027 move 5 effort points off Vireon separators on price-lost US deals to non-Vireon lines. (`company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `harbor_ridge_monthly.csv#last6`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds current US list prices through Q1 2027 with no further cuts, and our sales team leads with our 8-week lead time on Harbor Ridge-contested bids from December 2026. We keep the existing -2 win-rate effect and add no new lever effect. (`us_pipeline_deals.csv#summary`, `us_lost_deals_price_share_monthly.csv#last8`, `events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Price position against local competitors`, `decisions.csv#spearhead-southeast-asia`)
- **Regional pump makers in Southeast Asia**: Over Dec 2026 to Feb 2027, hold list prices at par in Singapore, Jakarta and Ho Chi Minh City; add service visits and distributor support there; and prioritise renewals with our largest SEA customers before Vireon's Singapore team expands. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: Purchasing at the four Harbor Ridge price-protection accounts holds open separator orders until Harbor Ridge gives written price protection, requested by mid-December 2026. Service renewals go out only with discount terms, as the lapsed contracts show. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: SEA procurement teams in Singapore, Jakarta and Ho Chi Minh City keep the second-source tender open for new dosing-pump volume. The regional pump maker with the HCMC service centre stays shortlisted. No new awards go to Vireon until it shows local service references and response times. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold the US duty on EU process equipment and pumps at 15% through Feb 2027. Announce no relief in Dec 2026 to Feb 2027. Re-read the US trade bulletin every 31 days and revisit only when the rate reaches 10%. (`instruments.csv#tariff-rate`, `events_log.csv#2026-11-15-33`, `instrument_readings.csv#tariffs-end-probability-9`, `events_log.csv#2026-11-04-31`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org shifts selling time from SEA to US pursuit from Dec 2026: joint pipeline reviews with Harbor Ridge, and set-up of Vireon's own US office in 2027. SEA stays on flat quotas at the existing reduced effort (-15 from month 0), with no added cut. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#US entry bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Executive long-term incentive`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Brno (Aino Niemi) backfills the two fitters leaving in November by moving existing Brno hires onto separator lines and adding overtime from December 2026, targeting 400+ US assembly hours a week by January 2027. Weekly hours are reported against the 400 floor. Tampere keeps European orders. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `assumptions.csv#brno-hours`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `instrument_readings.csv#brno-assembly-hours-4`)

*World update:* Vireon's US-first split meets a weaker channel: Harbor Ridge volume fell 27% yoy in November, four accounts seek price protection, and the 15% duty holds. Separator margin falls from 31% to 18% on EUR 6.2M list. Brno US hours are 376 against a 400 floor. Tallgrass's January cut is still a surprise, not yet a fact.
- Chain harbor_ridge -> us_customers -> sales_org: Price-protection requests make Harbor Ridge move 5 effort points off Vireon separators from January, while customers hold open orders. US volume falls just as the sales org shifts selling time to US pursuit.
- Chain tradepolicy -> us_competitor -> harbor_ridge: The 15% duty holds, so Vireon stays 12% surcharged against locals. Tallgrass's lead-time push on Harbor Ridge bids compounds price losses, which already run at 42.9% of lost deals.
- Chain sales_org -> sea_customers -> sea_competitor: Sales effort leaves SEA because the accelerator pays only North America. SEA buyers open a second-source tender, and the rival's HCMC centre and renewal push take the gap.
- Chain harbor_ridge -> decisions.csv#spearhead-southeast-asia: The 3% growth rebate to Harbor Ridge is paid from the same EUR 6M international budget. Rebate spend rises as US volume falls, leaving less for the spearhead itself.
- Chain operations -> us_customers: Brno hours below 400 risk US separator delivery, which feeds customer order release. Backfill from existing hires is the only fix, and leavers still exceed hires.

*Surprise for next round:* Brno weekly US assembly hours fall below 350 in December as the two November leavers are not backfilled in time. US separator orders are delayed, and the team proposes moving US assembly to Tampere. (plausible because: Brno headcount shows 5 leavers against 2 hires in November, and hours already fell from 406 to 372 in one week. The Tampere alternative is documented as the fallback.)

*Vireon responds:* Stay the course on the 4/2 split. Hold price protection at four accounts. Backfill Brno to 400+ hours by January and report weekly against the floor.. Change course if: Tallgrass's January cut is confirmed and Harbor Ridge volume falls further, or the duty-rate reading reaches 10%, or Brno stays below 400 hours in January.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps effort at 100 on the four price-protection accounts and asks Vireon in writing, by mid-December 2026, to grant price protection there. Harbor Ridge offers no discounts itself. From January 2027, it moves 5 effort points off Vireon separators on price-lost US deals to non-Vireon lines. (`events_log.csv#2026-10-22-26`, `harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds current US list prices through Q1 2027 with no new cuts. From December 2026, our sales team leads Harbor Ridge-contested bids with our 8-week lead time from the second plant, and keeps the existing -2 win-rate effect with no new lever effect. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `us_lost_deals_price_share_monthly.csv#last8`)
- **Regional pump makers in Southeast Asia**: Hold our SEA list prices at par in Singapore, Jakarta and Ho Chi Minh City from Dec 2026 to Feb 2027. Add service visits and distributor support there, and prioritise renewals with our largest SEA customers before Vireon's Singapore team expands. (`spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: Purchasing at the four Harbor Ridge price-protection accounts releases held separator orders from month 3, once Vireon's written price protection is in place. Service renewals stay discount-only, so no renewal goes out at list. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`)
- **Water utilities and food processors in Southeast Asia**: SEA procurement teams in Singapore, Jakarta and Ho Chi Minh City keep the second-source tender open for new dosing-pump volume and keep the regional pump maker with the HCMC service centre shortlisted. No new dosing-pump awards go to Vireon until it submits local service references and response times. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `decisions.csv#spearhead-southeast-asia`, `spearhead_budget.csv#Application engineering for local water utilities`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold the US duty on EU process equipment and pumps at 15% through February 2027, announce no relief in December 2026 to February 2027, and re-read the US trade bulletin every 31 days, revisiting only if the rate reaches 10%. (`instruments.csv#tariff-rate`, `events_log.csv#2026-11-04-31`, `instrument_readings.csv#tariffs-end-probability-9`, `us_tariffs_end_probability_daily.csv#monthly`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org holds SEA at the existing -15 effort with flat quotas and no further cut, while putting new pursuit time into Harbor Ridge joint pipeline reviews and Vireon's own US office set-up for 2027. No new SEA concessions beyond the current list-price hold. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Brno (Aino Niemi) moves existing Brno hires onto separator lines and adds overtime from December 2026 to restore 400+ US assembly hours a week by January 2027. We report weekly against the 400 floor and keep US assembly in Brno rather than moving it to Tampere. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `assumptions.csv#brno-hours`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`)

*World update:* Harbor Ridge volume fell 27% yoy in November. Four accounts seek price protection, the US duty holds at 15.1%, and separator margin is 18% on EUR 6.2M list, against 31% at 5%. Brno US hours are 376 against a 400 floor. Tallgrass holds prices.
- Chain us_customers -> harbor_ridge -> sales_org: Four accounts hold open separator orders until written price protection. Harbor Ridge then moves 5 effort points off price-lost deals, while sales time shifts to Harbor Ridge pipeline reviews.
- Chain sales_org -> sea_customers -> sea_competitor: Flat SEA quotas with no accelerator and reduced effort leave the HCMC second-source tender open. The rival defends renewals with service and distributor support.
- Chain operations -> us_customers: Brno hours below 400 delay separator orders. Delayed orders push customers toward price protection and discount-only renewals.
- Chain trade_policy -> us_competitor -> harbor_ridge: The 15% duty and 12% surcharge keep Vireon above Tallgrass on price, so price-lost deals persist. Harbor Ridge's commission falls, so it moves effort away.

*Vireon responds:* Stay the course on the 4/2 split, four price-protection accounts, and weekly Brno reporting against the 400-hour floor.. Change course if: Tariff reading reaches 10%, or Brno weekly hours stay below 400 in January 2027; then move toward the full-US option.
