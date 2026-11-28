# Counterplay debrief: The US as the 2027 spearhead market

Run `cmp-us-all-in-s4-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 4.

## Findings (ranked by euro impact)

- **F1 [opportunity, high, round 1]** Four price-protection accounts moved open separator orders to Tallgrass, citing its 8-week lead time, before Vireon answered. Written protection is the cheapest unlock: it releases held orders, restarts Harbor Ridge quoting and blocks further capture.  
  Actors: us_customers, harbor_ridge, us_competitor. Data: `events_log.csv#2026-10-22-26`, `us_lost_deals_price_share_monthly.csv#last8`, `LEDGER:lost_on_price_share_pct_monthly`
- **F2 [weakness, high, round 1]** The US channel lever is missing. Harbor Ridge is holding separator effort at 90, quotes no separator prices and receives no rebate, so the 'win back share through Harbor Ridge' premise has no working channel until protection is confirmed.  
  Actors: harbor_ridge, sales_org. Data: `harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`
- **F3 [weakness, high, round 1]** Brno is the hard gate. US separator assembly is at 376 h/week against the 400 assumption, with fitters down to 10. The decision record still reads the tripwire as armed at 410, a stale reading. Tallgrass gains the delivery argument while the gap stays open.  
  Actors: operations, us_competitor. Data: `brno_assembly_hours_weekly.csv#since-2026-09`, `assumptions.csv#brno-hours`, `decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `LEDGER:brno`, `LEDGER:instrument_drift`, `events_log.csv#2026-05-14-13`
- **F4 [interaction, high, round 1]** The sales bonus is weighted 60% on US bookings through Harbor Ridge, so the push may book US orders that Brno cannot assemble on time, and Harbor Ridge is cutting the same effort.  
  Actors: sales_org, operations, harbor_ridge. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `brno_assembly_hours_weekly.csv#since-2026-09`, `harbor_ridge_monthly.csv#last6`
- **F5 [weakness, high, round 2]** Budget does not fix the price gap. The US carries a 15.1% duty and a 12% surcharge on the price list, while SEA is at price parity. Market presence alone does not remove the duty.  
  Actors: trade_policy, harbor_ridge. Data: `instruments.csv#tariff-rate`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-11-04-31`
- **F6 [interaction, high, round 1]** Price discipline defends margin. Holding 5% against 15% pricing on the open US separator book is worth a material margin gap, so protection and price discipline matter more than spend.  
  Actors: us_customers, us_competitor. Data: `us_separator_orders_open.csv`, `events_log.csv#2026-10-22-26`, `LEDGER:us_separators_at_5pct`, `LEDGER:us_separators_at_15pct`
- **F7 [weakness, medium, round 1]** SEA tender exposure is unfunded. The January 2027 local-coverage rule blocks new Vireon dosing-pump awards until Jakarta and Ho Chi Minh City coverage exists, while SEA quotas are flat and no SEA budget is committed yet.  
  Actors: sea_customers, sea_competitor, sales_org. Data: `events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`, `company_profile.csv#Southeast Asia`, `decisions.csv#spearhead-southeast-asia`, `tariff_schedule.csv#Singapore-6`
- **F8 [weakness, medium, round 3]** Discount-led service lapses are a retention leak. Several US service contracts lapsed after discount requests. Holding renewals at list avoids further losses but needs a retention answer, and service renewals are at 84.2% for 2026-Q3.  
  Actors: us_customers, harbor_ridge. Data: `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `service_renewals.csv#2026-Q3`
- **F9 [interaction, medium, round 2]** The tariff is not moving in the window. Tariff-end probability sits in the holding band at 31%, so no duty relief should be assumed for the US spearhead.  
  Actors: trade_policy. Data: `instruments.csv#tariffs-end-probability`, `instrument_readings.csv#tariffs-end-probability-9`, `events_log.csv#2026-11-15-33`, `LEDGER:tariffs_end_probability_pct`
- **F10 [opportunity, medium, round 2]** The 3/3 split keeps SEA's price-parity advantage and Singapore's zero tariff, but the SEA team stays on maintenance with no new hires, so the advantage is only partly used.  
  Actors: sea_competitor, sales_org. Data: `decisions.csv#spearhead-southeast-asia`, `tariff_schedule.csv#Singapore-6`, `spearhead_market_comparison.csv#Price position against local competitors`

## Decision points

- **Release the US spearhead tranche beyond the Brno-independent portion only if Brno holds the 400 h/week gate; otherwise keep US volume capped.** by 2026-12-15, on signal: Weekly Brno US separator hours vs the 400 h/week gate
- **Grant price protection in writing to the remaining open price-protection accounts, and restart Harbor Ridge separator quoting only after that.** by Before further held orders are cancelled to Tallgrass (no date set in facts), on signal: Written protection status for the four accounts; Harbor Ridge quoting status
- **Commit the EUR 3M SEA split with a dated Jakarta and Ho Chi Minh City coverage plan, then review the SEA award rule.** by Before the January 2027 SEA local-coverage rule bites, on signal: Dated SEA coverage plan committed; SEA tender award status
- **Move to Tampere fallback for part of US separator assembly, or keep Brno.** by 2027-01-15, on signal: Brno hours still below the 400 gate at that date
- **Re-weight the US spearhead toward an all-US move only if the tariff falls into the weakened or holding band.** by Next trade bulletin release (31-day cadence), on signal: US trade bulletin tariff reading

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| Does Brno hold at least 400 US separator assembly hours a week? | brno_assembly_hours_weekly.csv#since-2026-09 | At least 400 h/week at each weekly checkpoint | Below 400 h/week at a checkpoint, with recovery in progress | Below 400 h/week at 2027-01-15, triggering the Tampere fallback | Any weekly reading below 400 h/week |
| Has the US duty on EU process equipment and pumps fallen below 10%? | The US trade bulletin (31-day cadence) | Below 10 | 10 to 15 | 15 or more | Tariff reaches 10% |
| Is the probability that US tariffs on EU goods end within 12 months falling? | Prediction market price, public (daily) | Below 40 | 40 to 70 | 70 or more | Above 70% (proposal) |
| Is the share of lost US deals lost on price falling? | us_lost_deals_price_share_monthly.csv#last8 | At or below the trailing 12-month level (no threshold set in facts) | Above the trailing 12-month level for one month | Above the trailing 12-month level for two consecutive months | Monthly close |

## How to strengthen the move

- Gate the US spend on Brno's 400 h/week and written price protection; release the second tranche only when both hold.
- Grant written price protection to the four open accounts now, before further cancellations to Tallgrass.
- Keep Harbor Ridge separator effort at 90 and direct its effort to pumps and service contracts until protection is confirmed.
- Fund the Jakarta and Ho Chi Minh City local-coverage plan from the SEA share so new dosing-pump tenders can be won.
- Replace discount-led service renewals with a list-price retention offer and a service-uptime guarantee for lapsed US accounts.
- Correct the Brno tripwire reading in the decision record to 376 h/week so the gate reads the current data.
- Adjust the sales bonus so US bookings count only once Brno assembly capacity is confirmed.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 381,207,990 | -3.35M | -3.35M |
| After round 1 | 376,044,104 | -5.16M | -8.52M |
| After round 2 | 376,243,319 | +0.20M | -8.32M |
| After round 3 | 375,986,817 | -0.26M | -8.57M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `us_spend_eur_m` | -3,352,531 |
| 1 | harbor_ridge | `hr_effort_index` | -2,091,697 |
| 1 | us_competitor | `us_win_rate_pct` | -932,897 |
| 1 | us_customers | `us_volume_change_pct` | -1,553,970 |
| 1 | sea_customers | `sea_volume_change_pct` | -640,526 |
| 1 | sales_org | `sales_effort_sea_index` | +0 |
| 1 | operations | `brno_us_hours_week` | +55,205 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | us_competitor | `us_win_rate_pct` | -444,959 |
| 2 | sea_competitor | `sea_volume_change_pct` | -256,210 |
| 2 | us_customers | `us_volume_change_pct` | +376,776 |
| 2 | us_customers | `us_service_renewal_rate_pct` | -332,093 |
| 2 | sales_org | `sea_volume_change_pct` | -256,210 |
| 2 | sales_org | `us_win_rate_pct` | +441,446 |
| 2 | operations | `brno_us_hours_week` | +47,101 |
| 2 | vireon | `us_spend_eur_m` | +1,967,997 |
| 2 | vireon | `sea_spend_eur_m` | -1,344,631 |
| 3 | sea_competitor | `sea_volume_change_pct` | -256,502 |
| 3 | sales_org | `us_win_rate_pct` | +0 |
| 3 | operations | `brno_us_hours_week` | +0 |
| | **Total** | | **-8,573,704** |

By actor: vireon_move -3.35M; harbor_ridge -2.09M; us_customers -1.51M; us_competitor -1.38M; sea_customers -0.64M; sea_competitor -0.51M; operations +0.10M; sales_org +0.19M; vireon +0.62M

Lever effects: 24 valid, 0 invalid (100.0% valid); control tried 0 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 1 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: none.

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,508,553; Southeast Asia EUR 1,142,503.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: From December 2026, Harbor Ridge cuts selling effort on Vireon separators by 15% and shifts it to pumps and service contracts. It tells the four accounts that asked for price protection that the request is under review and quotes no new separator prices until Vireon answers. (`harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `decisions.csv#spearhead-southeast-asia`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds current list prices through Q1 2027 and does not follow Vireon's US spend with a price cut. Sales targets Harbor Ridge pipeline accounts where price is the loss reason, leading with the 8-week lead time from our second US plant. (`events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`, `us_lost_deals_price_share_monthly.csv#last8`, `spearhead_market_comparison.csv#Price position against local competitors`, `decisions.csv#spearhead-southeast-asia`)
- **Regional pump makers in Southeast Asia**: Over Dec 2026 to Feb 2027, hold list prices at par with local rivals, and do not cut prices in SEA. Put senior account managers on the Singapore-served accounts Vireon is leaving unfocused, and offer service-renewal and uptime guarantees through our own regional service network. (`spearhead_market_comparison.csv#Price position against local competitors`, `decisions.csv#spearhead-southeast-asia`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-02-01-11`)
- **Vireon's US customers (water utilities, food processors)**: Within three months (Dec 2026 to Feb 2027), the four accounts that asked for price protection hold their open separator orders until Vireon grants protection in writing. We also stop pursuing discount-led service renewals. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`)
- **Water utilities and food processors in Southeast Asia**: From January 2027, our procurement teams in Singapore, Jakarta and Ho Chi Minh City will require local service coverage and references in Jakarta and Ho Chi Minh City before awarding new Vireon dosing-pump orders. We will shortlist a local competitor alongside Vireon for all new tenders. (`decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: No change to the US duty. Hold US duty on EU process equipment and pumps at 15% through the next three months, and monitor the US trade bulletin at its 31-day cadence. (`instruments.csv#tariff-rate`, `events_log.csv#2026-11-15-33`, `us_tariffs_end_probability_daily.csv#monthly`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `events_log.csv#2026-11-04-31`)
- **Vireon's sales organisation (sales director and regional teams)**: Over Dec 2026 to Feb 2027, the sales org moves senior rep time and pipeline reviews from Southeast Asia to North American deals, with Harbor Ridge joint account plans. SEA stays at Singapore, Jakarta and Ho Chi Minh City on maintenance coverage, with no new SEA hiring. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Distributor rebate`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi) acts now: by 2026-12-15, Brno hires or retains enough fitters and adds overtime to restore at least 400 US assembly hours a week before the two November leavers' gap widens. If that is not secured by 2027-01-15, shift part of US separator assembly to Tampere. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `assumptions.csv#brno-hours`, `events_log.csv#2026-09-25-21`, `headcount_monthly.csv#Brno`, `instrument_readings.csv#brno-assembly-hours-4`)

*World update:* Vireon's US push triggers price-protection holds, a Harbor Ridge effort cut, and SEA service losses, while Brno US assembly sits at 376 h/week, below the 400 tripwire. Ledger: US separators at 5% margin give EUR 1.48M vs EUR 0.86M at 15%. Assumption: ledger reflects open orders only, and the spearhead budget is unallocated.
- Chain trade_policy -> us_customers -> harbor_ridge -> sales_org: The 15% duty persists, so price pressure drives price-protection requests. Harbor Ridge cuts separator effort and holds quotes, while sales_org plans joint Harbor Ridge account work that conflicts with that cut.
- Chain us_competitor -> harbor_ridge -> us_customers: Tallgrass targets the price-loss accounts that Harbor Ridge is withdrawing effort from, so the lost-on-price share keeps pressure on Vireon.
- Chain sales_org -> sea_customers -> sea_competitor: The accelerator moves rep time out of SEA. Customers then require local service in Jakarta and HCMC, and the rival with an HCMC centre gains shortlist places.
- Chain sales_org -> operations -> us_customers: The accelerator rewards more US bookings while Brno capacity is falling (10 fitters). Selling into a constrained line raises late-delivery risk for the accounts that are already holding orders.

*Surprise for next round:* Four price-protection accounts cancel their open separator orders and move them to Tallgrass, citing its 8-week lead time, before Vireon answers in writing. (plausible because: Harbor Ridge has quoted no new prices, and Tallgrass is targeting price-loss accounts with an 8-week lead time while Brno hours are below 400.)

*Vireon responds:* Grant price protection in writing to the remaining price-protection accounts; keep the EUR 6M US spearhead; restore Brno to 400+ US assembly hours by 2026-12-15.. Change course if: If Brno stays below 400 hours by 2027-01-15 or Harbor Ridge keeps cutting effort after protection, move to option 3 and shift US separator assembly to Tampere.

### Round 2
- **Harbor Ridge (US distributor)**: Hold Harbor Ridge selling effort on Vireon separators at the 90 level set for December 2026. Put pump and service-contract effort first. Quote no new separator prices until Vireon confirms price protection in writing for the remaining accounts. (`company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds list prices through Q1 2027 and points Harbor Ridge pipeline sales at accounts where Vireon loses on price, leading with the 8-week lead time from our second US plant. Sales reps work the four price-protection accounts that are still open with Vireon. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `us_lost_deals_price_share_monthly.csv#last8`, `instruments.csv#lost-on-price`)
- **Regional pump makers in Southeast Asia**: From January 2027, our Singapore, Jakarta and Ho Chi Minh City account managers take over the Singapore-served accounts Vireon is leaving unfocused. We hold list prices at par, offer uptime guarantees and service renewals from our regional service network, and bid for the new dosing-pump tenders where Vireon must show local coverage. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`)
- **Vireon's US customers (water utilities, food processors)**: Remaining price-protection accounts hold open separator orders until Vireon grants price protection in writing. Discount-led service renewals stop; we renew only at list once protection is granted. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Jakarta and Ho Chi Minh City procurement hold their January 2027 rule: no new Vireon dosing-pump award without local service coverage and references in Jakarta and Ho Chi Minh City, and a local competitor shortlisted beside Vireon on every new tender. No new Vireon award is made in SEA before those conditions are met. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Existing presence`, `events_log.csv#2026-11-16-34`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold the US duty on EU process equipment and pumps at 15% for the next three months (Dec 2026 to Feb 2027). No duty cut or relief is announced. Re-read the US trade bulletin at its 31-day cadence and report the reading to Vireon's trade team after each release. (`instruments.csv#tariff-rate`, `events_log.csv#2026-11-04-31`, `instruments.csv#tariffs-end-probability`, `events_log.csv#2026-11-15-33`, `tariff_schedule.csv#Singapore-6`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org keeps senior rep time on North American deals and Harbor Ridge joint plans from March 2027. Singapore, Jakarta and Ho Chi Minh City keep maintenance coverage only, with no new SEA hires and no SEA price cuts. Senior reps prioritise the remaining price-protection accounts. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Distributor rebate`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: By 2026-12-15, Aino Niemi has Brno hire or retain enough fitters and add overtime to lift US separator assembly from 376 h/week (2026-11-23) to at least 400 h/week. If that is not secured by 2027-01-15, part of US separator assembly moves to Tampere. (`brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `assumptions.csv#brno-hours`, `instrument_readings.csv#brno-assembly-hours-4`)

*World update:* US spearhead starts weak: four price-protection accounts moved to Tallgrass, Harbor Ridge effort is down, and Brno sits at 376 h/week, below the 400 tripwire. Ledger: EUR 1.48M margin at 5% vs EUR 0.86M at 15%. Assumption: budget unallocated; ledger covers open orders only.
- Chain trade_policy -> us_customers -> harbor_ridge -> us_competitor: 15.1% duty plus a 12% US price surcharge drives price-protection requests. Harbor Ridge freezes quotes, and Tallgrass holds price and targets the frozen pipeline. Price is the loss reason in 42.9% of lost deals.
- Chain operations -> us_competitor -> us_customers: Brno assembly below 400 h/week threatens US delivery. Tallgrass's 8-week lead time from its second plant turns that gap into a sales argument, which pushes price-protection accounts to cancel.
- Chain sales_org -> sea_customers -> sea_competitor: The 1.5x US accelerator and 60% US-weighted bonus pull rep time from SEA. With no SEA hires, local-coverage tender rules let a regional rival take SEA awards.
- Chain harbor_ridge -> sales_org: Harbor Ridge's commission falls with volume and its rebate is zero, so it holds effort back. Vireon's sales org must carry US deals directly, raising cost and pulling more rep time from SEA.

*Surprise for next round:* Brno misses the 2026-12-15 checkpoint below 400 h/week, and the 2027-01-15 Tampere fallback is triggered, delaying US separator shipments. (plausible because: Assembly is at 376 h with 10 fitters, and November saw 2 hires against 5 leavers.)

*Vireon responds:* Split the spearhead: EUR 3M to the US, EUR 3M to Southeast Asia, with the Brno fix kept as a hard gate.. Change course if: Brno is still below 400 h/week by 2027-01-15 (Tampere shift), or tariffs-end-probability falls below its recorded 31 level, which would shift the case back to US spend.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge holds separator selling effort at 90 and keeps pump and service-contract effort first. It quotes no new separator prices until Vireon confirms price protection in writing for the remaining accounts. It does not add separator effort to the US spearhead until that confirmation and the Brno gate are met. (`company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices through Q1 2027 with no cut and no added surcharge. Reps in Dec 2026 to Feb 2027 work the Harbor Ridge pipeline accounts where Vireon loses on price, and the four open price-protection accounts, offering the 8-week lead time from our second US plant. (`us_lost_deals_price_share_monthly.csv#last8`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`, `decisions.csv#spearhead-southeast-asia`)
- **Regional pump makers in Southeast Asia**: From Jan 2027, our Singapore, Jakarta and Ho Chi Minh City account managers take the Singapore-served accounts Vireon leaves unfocused. We hold list at par, offer uptime guarantees and service renewals through our regional network, and bid on every new dosing-pump tender where Vireon must show local coverage. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: Hold open separator orders at the four price-protection accounts until Vireon grants protection in writing. Renew service contracts only at list, with no discount-led renewals, from month 6 through month 8 (Dec 2026 to Feb 2027). (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Procurement teams in Singapore, Jakarta and Ho Chi Minh City keep the January 2027 rule: no new Vireon dosing-pump award until local service coverage and Jakarta and Ho Chi Minh City references are shown. A local competitor stays shortlisted beside Vireon on every tender. We will review the rule once Vireon's EUR 3M SEA split is committed with a dated coverage plan. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold the US duty on EU process equipment and pumps at 15% through Feb 2027 (Dec 2026 to Feb 2027). Announce no duty cut or relief. Re-read the US trade bulletin on its 31-day cadence and report each reading to Vireon's trade team. (`instruments.csv#tariff-rate`, `events_log.csv#2026-11-04-31`, `instruments.csv#tariffs-end-probability`, `instrument_readings.csv#tariffs-end-probability-9`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org keeps senior rep time and pipeline reviews on North American deals and Harbor Ridge joint plans through Q1 2027, prioritising the remaining price-protection accounts. Singapore, Jakarta and Ho Chi Minh City stay on maintenance coverage with no SEA hires and no SEA price cuts. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Aino Niemi (Brno) raises US separator assembly to at least 416 h/week by 2026-12-15: hire and retain fitters to replace the two November leavers, add overtime, and set weekly checkpoints. Tampere fallback is pre-staged but not executed unless the 400 h/week gate is missed again by 2027-01-15. (`brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `headcount_monthly.csv#Brno`, `assumptions.csv#brno-hours`, `events_log.csv#2026-09-25-21`)

*World update:* Reactions answer the EUR 3M/3M split, not the all-US move. US channel is weak: Harbor Ridge holds effort at 90 with no separator quotes, four price-protection accounts are held, and Brno sits at 376 h/week. Ledger: 5% pricing yields EUR 620k more margin than 15% on 11 open orders.
- Chain us_customers -> harbor_ridge -> us_competitor: Price-protection holds stop separator releases while Harbor Ridge withholds quotes; Tallgrass works the same open accounts and Harbor Ridge price-loss pipeline with its 8-week lead time.
- Chain operations -> trade_policy -> us_competitor: Brno at 376 h/week is below the 400 gate and the Tampere fallback can delay US shipments, while the 15% duty holds and Tallgrass keeps list prices, so Vireon's US price and delivery gap persists.
- Chain sales_org -> sea_customers -> sea_competitor: Maintenance-only SEA coverage and no SEA hires leave the local-coverage rule unmet; procurement keeps a local rival shortlisted and the regional rival bids on every tender.
- Chain us_customers -> sales_org: Discount-led renewals stop, lapsing contracts; the sales-leadership bonus (60% US-weighted) pulls senior reps to North America, deepening the SEA gap.

*Vireon responds:* Stay the course: 3/3 split, Brno gate at 416 h/week by 2026-12-15, price protection granted in writing, 5% pricing held.. Change course if: Brno is still below 400 h/week by 2027-01-15 (shift to Tampere), or Harbor Ridge confirms protection and Brno holds 416 for two checkpoints, then move more budget to the US.
