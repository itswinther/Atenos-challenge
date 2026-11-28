# Counterplay debrief: Split the 2027 spearhead budget: EUR 3.5M Southeast Asia, EUR 2.5M defending the US

Run `cmp-split-s4-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 4.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 2]** Price protection stays at 0 while US separator margin falls to 18.0% at 15% duty. Price drives 40-45% of lost US deals, so the split budget leaves the main loss driver unaddressed.  
  Actors: us_customers, harbor_ridge. Data: `LEDGER:us_separators_at_15pct`, `spearhead_market_comparison.csv#Lost deals with price as the reason`
- **F2 [interaction, high, round 2]** Harbor Ridge conditions joint selling on the four price-protection accounts on written price protection or duty sharing. Brindlemoor has already moved to Tallgrass, so the US defence plan is losing deals.  
  Actors: harbor_ridge, us_customers. Data: `events_log.csv#2026-10-22-26`, `us_separator_orders_open.csv#US-SEP-2603`
- **F3 [weakness, high, round 3]** Price protection starts only in month 6, after Hazelwick's 2027-02-26 ship. Hazelwick is likely to move to Tallgrass unless written protection is issued now.  
  Actors: us_customers, operations. Data: `us_separator_orders_open.csv#US-SEP-2608`
- **F4 [weakness, high, round 1]** Brno US assembly hours are 376 a week against the 400 tripwire, with fitters down from 12 to 10. The decision still reads Armed on a 410 reading from 2026-10-19, so governance is stale and Juniper's 2027-01-15 ship is at risk.  
  Actors: operations. Data: `brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `headcount_monthly.csv#Brno`, `LEDGER:brno`
- **F5 [weakness, high, round 1]** SEA spend depends on a sales org shifting selling time to the US. SEA quotas have no accelerator, new hires earn nothing for six months, and the sales director's bonus is weighted 60% to US bookings, so SEA effort stays low.  
  Actors: sales_org, sea_customers. Data: `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Sales leadership bonus`
- **F6 [weakness, high, round 3]** SEA awards are deferred until local service coverage and named references are shown by Feb 2027. SEA spend is not timed to that deadline, which leaves the 2024 SEA revenue base exposed.  
  Actors: sea_customers, sea_competitor. Data: `dosing_pump_market_annual.csv#2024-0`, `spearhead_budget.csv#Application engineering for local water utilities`, `events_log.csv#2026-02-01-11`
- **F7 [interaction, medium, round 1]** Harbor Ridge's 3% rebate and commission are paid from the international growth budget, so the EUR 6M split partly funds the US channel. US volume is falling month to month, so the rebate cost is uncertain.  
  Actors: harbor_ridge, sales_org. Data: `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`
- **F8 [opportunity, medium, round 2]** Singapore and Vietnam keep 0% duty on EU-made pumps and separators, and SEA prices are at par. The SEA offer is strongest where proof is missing, so hiring and service spend should be gated on named references.  
  Actors: sea_customers, trade_policy. Data: `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Price position against local competitors`
- **F9 [opportunity, medium, round 2]** A bounded, account-specific price or duty-sharing offer on the four open separator accounts would reopen Harbor Ridge joint selling without a general surcharge change.  
  Actors: harbor_ridge, us_customers. Data: `events_log.csv#2026-10-22-26`, `us_separator_orders_open.csv#US-SEP-2603`
- **F10 [opportunity, medium, round 3]** Tariff end probability is 27%, below the 31 recorded in the instrument. If duty relief came, the split could tilt back to the US without a plan change, but the instrument reading must be corrected first.  
  Actors: trade_policy. Data: `us_tariffs_end_probability_daily.csv#monthly`, `LEDGER:tariffs_end_probability_pct`, `LEDGER:instrument_drift`

## Decision points

- **Issue written price protection or duty sharing on the four open separator accounts now, not in month 6.** by Before the Hazelwick 2027-02-26 ship and the December 2026 joint-selling start, on signal: Harbor Ridge joint-selling status and Hazelwick US-SEP-2608 hold status
- **Restore Brno US assembly to 400 hours a week and correct the tripwire status from Armed.** by Now, and before the Juniper 2027-01-15 ship, on signal: Weekly Brno assembly hours against 400
- **Release SEA hiring and service spend in tranches tied to named references and coverage.** by February 2027, on signal: Singapore, Jakarta and HCMC shortlist status for Vireon
- **Decide the Brindlemoor in-assembly unit: cancel or hold.** by 2026-12-18 planned ship, on signal: Whether Brindlemoor has moved its order to Tallgrass
- **Move the month-9 EUR 1.0M from SEA to US defence only if the tariff signal and Harbor Ridge effort support it.** by Month 9, on signal: Tariff end probability and Harbor Ridge effort index

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| What tariff does the US charge on EU process equipment? | The US trade bulletin | below 10 | 10 to 15 | 15 or more | Tariff reaches 10% |
| Are Brno US assembly hours at or above 400 a week? | brno_assembly_hours_weekly.csv#since-2026-09 | 400 or more a week | Below 400 for one week, with restoration under way | Below 400 for consecutive weeks, with Juniper 2027-01-15 ship at risk | Any week below 400 hours |
| Has Harbor Ridge restored joint selling on the four price-protection accounts? | events_log.csv#2026-10-22-26 | Joint selling live on the four accounts | Joint selling conditional on written price protection | Harbor Ridge steers deals to Tallgrass | December 2026 start date passes |
| Is Hazelwick US-SEP-2608 still on hold ahead of its 2027-02-26 ship? | us_separator_orders_open.csv#US-SEP-2608 | Released as scheduled | Held pending written price protection | Moved to Tallgrass RFQ | Any purchasing response on written protection |

## How to strengthen the move

- Issue written price protection or duty sharing on the four open separator accounts now, then hold the month-6 timing only for accounts that do not need it.
- Time SEA service and reference spend to February 2027 and tie hiring releases to named references, so spend matches the buyer deadline.
- Add an SEA accelerator and remove the six-month new-hire commission gap, so the sales org's incentives match the SEA plan.
- Restore Brno to 400 hours a week and update the tripwire status from the weekly data, not the stale 410 reading.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 383,679,517 | -0.88M | -0.88M |
| After round 1 | 382,440,291 | -1.24M | -2.12M |
| After round 2 | 377,963,481 | -4.48M | -6.60M |
| After round 3 | 376,860,342 | -1.10M | -7.70M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +501,650 |
| 0 | vireon_move | `us_spend_eur_m` | -1,382,654 |
| 1 | harbor_ridge | `hr_effort_index` | +1,880,280 |
| 1 | harbor_ridge | `us_win_rate_pct` | +447,523 |
| 1 | us_competitor | `us_win_rate_pct` | -999,759 |
| 1 | us_competitor | `us_service_renewal_rate_pct` | -172,516 |
| 1 | sea_competitor | `sea_volume_change_pct` | -346,912 |
| 1 | us_customers | `us_volume_change_pct` | -579,810 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -345,032 |
| 1 | sea_customers | `sea_volume_change_pct` | -929,283 |
| 1 | sales_org | `sales_effort_sea_index` | -744,344 |
| 1 | operations | `brno_us_hours_week` | +234,391 |
| 1 | vireon | `us_spend_eur_m` | +626,553 |
| 1 | vireon | `sea_spend_eur_m` | -310,317 |
| 2 | harbor_ridge | `hr_effort_index` | -2,420,977 |
| 2 | us_competitor | `us_win_rate_pct` | -951,804 |
| 2 | us_competitor | `us_service_renewal_rate_pct` | +0 |
| 2 | sea_competitor | `sea_volume_change_pct` | +0 |
| 2 | us_customers | `us_volume_change_pct` | -578,069 |
| 2 | us_customers | `us_service_renewal_rate_pct` | -265,675 |
| 2 | operations | `brno_us_hours_week` | -215 |
| 2 | vireon | `us_spend_eur_m` | -673,753 |
| 2 | vireon | `sea_spend_eur_m` | +413,681 |
| 2 | vireon | `us_price_protection_accounts` | +0 |
| 3 | harbor_ridge | `us_win_rate_pct` | +0 |
| 3 | us_competitor | `us_win_rate_pct` | -816,752 |
| 3 | us_competitor | `us_service_renewal_rate_pct` | -25,877 |
| 3 | sea_competitor | `sea_volume_change_pct` | -142,020 |
| 3 | sea_customers | `sea_volume_change_pct` | +0 |
| 3 | sales_org | `us_win_rate_pct` | +411,066 |
| 3 | operations | `brno_us_hours_week` | +0 |
| 3 | vireon | `sea_spend_eur_m` | +247,740 |
| 3 | vireon | `us_spend_eur_m` | -777,295 |
| | **Total** | | **-7,700,179** |

By actor: us_competitor -2.97M; us_customers -1.77M; sea_customers -0.93M; vireon_move -0.88M; sea_competitor -0.49M; vireon -0.47M; sales_org -0.33M; harbor_ridge -0.09M; operations +0.23M

Lever effects: 38 valid, 1 invalid (97.4% valid); control tried 1 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 0 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: `us_service_renewal_rate_pct` at [73.6737, 94.7263] (us_service_renewals_quarterly.csv: largest 4-quarter change, 10.5 pp).

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,489,363; Southeast Asia EUR 1,143,568.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge accepts Vireon's US defence plan and commits to joint selling on the four price-protection accounts (Juniper Reach Poultry, Brindlemoor Water, Juniper Reach Wastewater, Rushholt Produce) starting December 2026. We push to keep list price on US separators, and we renew US service contracts at list, not discounted. (`events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Over the next three months, Tallgrass holds US list prices flat (no further increase) and sells the 8-week lead time from the second plant. Sales targets Harbor Ridge deals lost on price or lead time, and offers renewal quotes on Vireon-installed lifecycle contracts before Vireon's list-price renewals come due. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2025-07-01-5`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: Hold list prices at par. Within 30 days, my Singapore and Jakarta account managers lock multi-year renewal and service terms with top water-utility accounts, and my HCMC service team publishes faster response commitments to distributors before Vireon's 2027 hires ramp. (`events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia new hires`, `spearhead_market_comparison.csv#Price position against local competitors`)
- **Vireon's US customers (water utilities, food processors)**: Within three months, purchasing holds the Hazelwick PO (US-SEP-2608) at scheduled status and asks Vireon for written price protection or duty sharing before release. Renewal requests keep coming with discount asks, and we won't renew at list. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2603`)
- **Water utilities and food processors in Southeast Asia**: Over Dec 2026 to Feb 2027, our three procurement teams (Singapore, Jakarta, Ho Chi Minh City) will shortlist Vireon only for pumps and separators where it can show local service coverage and named regional references. We will defer awards until those are provided, and we will RFQ the regional pump maker that opened an HCMC service centre alongside it. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_budget.csv#Application engineering for local water utilities`)
- **Trade policy and regulators (US, EU, ASEAN)**: No change to US duties in the next three months. The US keeps 15% on EU process equipment and pumps, and I publish the next trade bulletin on its normal 31-day cadence. Singapore and Vietnam keep their 0% schedules for EU-made pumps and separators. (`instruments.csv#tariff-rate`, `decisions.csv#spearhead-southeast-asia`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `us_tariffs_end_probability_daily.csv#monthly`)
- **Vireon's sales organisation (sales director and regional teams)**: From December 2026 for three months, I shift about 20% of regional selling time from Southeast Asia to US pursuits, prioritising Harbor Ridge joint deals and the four open separator accounts. I slow the Singapore and Jakarta hiring pace until the US pipeline is covered. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations trips the Brno tripwire now. Brno staff restore at least 400 US assembly hours a week by month 1 through overtime and reassigning fitters from other Brno lines, plus recruiting replacements for the two November leavers. Juniper Reach (US-SEP-2604) keeps its Brno assembly, with the 2027-01-15 ship date watched weekly. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `assumptions.csv#brno-hours`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `meetings.csv#brno-capacity`)

*World update:* Vireon's split budget leaves US margin exposed: US separators fall from 31.0% to 18.0% at 15% duty (ledger). Brno US hours fell to 376, breaching the 400 tripwire, which puts Juniper's 2027-01-15 ship at risk. SEA awards are deferred until local proof arrives. Assumption: the spearhead budget is the international growth budget.
- Chain operations -> us_customers -> harbor_ridge: Brno hours below 400 threaten Juniper's date. Hazelwick holds its PO pending price protection, and lapsed renewals push Harbor Ridge to defend list price more firmly.
- Chain sales_org -> sea_competitor -> sea_customers: Cutting SEA selling time 20% and freezing hires slows pipeline. The SEA competitor locks accounts, and buyers defer awards until Vireon proves local service, compounding SEA volume loss.
- Chain us_competitor -> harbor_ridge -> us_customers: Tallgrass wins on price and lead time and offers renewal quotes. Harbor Ridge joint selling counters this, but renewal discounts still draw lapses at the customer level.
- Chain trade_policy -> us_customers -> harbor_ridge: Status quo 15% duty keeps the price gap wide, which keeps customers asking for protection and keeps Harbor Ridge's price-lost pipeline exposed.

*Surprise for next round:* Two more Brno fitters leave in December, dropping US assembly hours below 380 and pushing the Juniper Reach Wastewater ship date past 2027-01-15. (plausible because: Fitters fell from 12 to 10 while hours fell to 376. Headcount shows 5 leavers in November.)

*Vireon responds:* Cut US defence spend by 1.0M to 1.5M, and move it to Southeast Asia service network and references (SEA spend 4.5M). Hold US price protection at 0 and US separator surcharge at 0 for now.. Change course if: Brno US assembly hours are still below 400 at month 1, or the 2027-01-15 Juniper Reach ship date slips, or tariff end probability moves materially from 27% (data as of 2026-11-23).

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge conditions its December joint selling on the four price-protection accounts on Vireon issuing written price protection or duty sharing. Until then it cuts Vireon separator effort and steers price-sensitive US deals to Tallgrass, which holds list and offers 8-week lead time. (`events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass keeps US list prices flat and holds its 8-week lead time from the second plant. From month 3, it targets the four open separator accounts and Harbor Ridge deals lost on price or lead time, and offers renewal quotes on Vireon-installed lifecycle contracts before Vireon's list-price renewals fall due. Output is limited to the stated sales targets. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Regional pump makers in Southeast Asia**: Within 30 days, our Singapore and Jakarta account managers lock multi-year renewal and service terms with top water-utility accounts. Our HCMC service team publishes faster response commitments to distributors and utilities, and we hold list prices at par. We do not match Vireon's new hires with price cuts. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-11-16-34`, `dosing_pump_market_annual.csv#2024-0`)
- **Vireon's US customers (water utilities, food processors)**: Purchasing keeps Hazelwick PO US-SEP-2608 on hold past the 3-month window and issues a written RFQ to Tallgrass for Q1 2027 separator volume. We will not renew lapsed or expiring US service contracts at list and will offer only discounted renewals. (`us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2603`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`)
- **Water utilities and food processors in Southeast Asia**: Our Singapore, Jakarta and HCMC procurement teams keep Vireon on the shortlist only if it shows local service coverage and named regional references by Feb 2027. Until then we defer awards and run an RFQ that includes the regional pump maker with the HCMC service centre. (`company_profile.csv#Southeast Asia`, `events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Market growth for dosing pumps`, `assumptions.csv#sea-demand`)
- **Trade policy and regulators (US, EU, ASEAN)**: No change to US duties in the next three months. Hold 15% on EU process equipment and pumps, and publish the next trade bulletin on its normal 31-day cadence with no new relief announced. (`instruments.csv#tariff-rate`, `us_tariffs_end_probability_daily.csv#monthly`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's sales organisation (sales director and regional teams)**: Hold my US-first selling shift for the next three months: keep about 20% of regional selling time moved from Southeast Asia to US pursuits from December, prioritise Harbor Ridge joint deals on the four open separator accounts, and keep the Singapore and Jakarta hiring pace slowed. I do not add effort to SEA. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Distributor rebate`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations holds the Brno tripwire at 400 US assembly hours/week: overtime and fitter reassignment restore the gap now, and replacements for the two November and two December leavers are recruited. The Juniper Reach Wastewater (US-SEP-2604) ship date is re-baselined weekly, with the customer told early if 2027-01-15 slips. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `assumptions.csv#brno-hours`)

*World update:* The split budget funds US defence while price protection stays at 0. Harbor Ridge cuts effort and Hazelwick is held for Tallgrass. Brno US hours are 376, breaching the 400 tripwire; the armed reading still shows 410. SEA awards are deferred until local proof arrives. US separator margin falls from 31.0% to 18.0% at 15% duty.
- Chain us_customers -> harbor_ridge -> us_competitor: Withheld price protection makes Harbor Ridge cut separator effort and steer price-sensitive deals to Tallgrass, which holds list and offers 8-week lead time. Price losses then move to a competitor.
- Chain us_competitor -> us_customers: Tallgrass renewal quotes on Vireon-installed contracts arrive before list-price renewals. Discount-seeking customers lapse rather than renew at list, as already seen on two contracts.
- Chain sales_org -> sea_customers -> sea_competitor: Selling time moves to the US and SEA hiring slows, so Vireon cannot show local references by Feb 2027. Buyers defer awards and the regional pump maker locks renewals and HCMC service terms first.
- Chain operations -> us_customers -> us_competitor: Brno hours below 400 put the Juniper Reach Wastewater 2027-01-15 ship at risk. Delivery doubt on open US orders, with Hazelwick already held, pushes buyers toward Tallgrass lead time.
- Chain trade_policy -> us_customers -> harbor_ridge: Duty holds at 15% with no bulletin relief, so the 12% surcharge and price pressure stay. Buyers push for price protection and Harbor Ridge keeps conditioning joint selling on it.

*Surprise for next round:* Brindlemoor Regional Water Utility, with a planned 2026-12-18 ship and an unanswered price-protection request, moves its order to Tallgrass and asks Vireon to cancel or hold the in-assembly unit. (plausible because: Brindlemoor is in assembly with price protection requested and no written offer. Harbor Ridge has conditioned joint selling on it, and Tallgrass targets open separator accounts.)

*Vireon responds:* Rebalance to 2.5M US / 3.5M SEA and offer price protection on the four open separator accounts, starting month 6.. Change course if: Harbor Ridge still refuses joint selling after price protection is offered, Brno US hours stay below 400 for several weeks, or tariff end probability (27%) moves materially.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge restores joint selling on the four price-protection accounts from month 6, once Vireon's written price protection is issued. Until then it keeps effort at the reduced level and steers only the most price-sensitive deals to Tallgrass. (`events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: From month 3, Tallgrass holds US list flat and keeps the 8-week lead time from its second plant. It targets the four open separator accounts and Harbor Ridge deals lost on price or lead time. From month 6, it offers renewal quotes on Vireon-installed lifecycle contracts ahead of Vireon's list-price renewals. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Regional pump makers in Southeast Asia**: Singapore and Jakarta account managers lock multi-year renewal and service terms with top water-utility accounts within 30 days. HCMC publishes faster response commitments to distributors and utilities. We hold list prices at par and do not match Vireon's new hires with price cuts. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `incentive_plan_2027.csv#Southeast Asia new hires`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `dosing_pump_market_annual.csv#2024-0`)
- **Vireon's US customers (water utilities, food processors)**: Purchasing holds Hazelwick US-SEP-2608 on Tallgrass RFQ and does not accept Vireon's month-6 price-protection offer as written. We will reconsider only if Vireon issues written price protection or duty sharing covering Hazelwick now, before its 2027-02-26 ship. Lifecycle renewals stay discount-only. (`us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2603`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Jakarta and HCMC procurement keep Vireon deferred and off the shortlist until it shows local service coverage and named regional references by Feb 2027. From month 6, we weight the RFQ toward the regional pump maker with the HCMC service centre. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `spearhead_budget.csv#Application engineering for local water utilities`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duties at 15% on EU process equipment and pumps for the next three months. Publish the next trade bulletin on its normal 31-day cadence with no new relief, and keep the 0% schedules for EU-made pumps and separators in Singapore and Vietnam. (`instruments.csv#tariff-rate`, `decisions.csv#spearhead-southeast-asia`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `us_tariffs_end_probability_daily.csv#monthly`)
- **Vireon's sales organisation (sales director and regional teams)**: Keep the US-first selling shift (about 20% of regional time from Southeast Asia) through month 3. From month 6, when Vireon's price protection on the four open separator accounts starts, put the sales team behind joint Harbor Ridge deals on those accounts. Keep SEA effort at 80 and hiring slowed. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations keeps the Brno tripwire at 400 US assembly hours/week. Overtime and fitter reassignment lift hours now, and replacements are recruited for the two November and two December leavers. Juniper Reach Wastewater (US-SEP-2604) ship date is re-baselined weekly, and the customer is told early if 2027-01-15 slips. The in-assembly Brindlemoor unit is held in Brno, not released, until its cancel-or-hold status is settled. (`decisions.csv#brno-assembly`, `assumptions.csv#brno-hours`, `brno_assembly_hours_weekly.csv#since-2026-09`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `meetings.csv#brno-capacity`)

*World update:* Split budget funds US defence, but price protection starts only in month 6. Harbor Ridge and Tallgrass have already moved Brindlemoor and Hazelwick. Brno is at 376 hours against the 400 requirement, and the armed 410 reading is stale. SEA awards stay deferred until Feb 2027. US separator margin is 18.0% at 15% duty.
- Chain trade_policy -> us_separator_margin -> us_customers -> us_competitor: 15% duty holds US separator margin at 18.0%. Buyers chase price, so Hazelwick and Brindlemoor move to Tallgrass's flat list and 8-week lead time.
- Chain us_customers -> harbor_ridge -> us_competitor: Discount-only renewals and the Hazelwick hold push Harbor Ridge to cut effort and steer price-sensitive deals to Tallgrass until written protection arrives.
- Chain operations -> us_separator_orders_open.csv -> us_customers: Brno hours at 376 threaten Juniper Reach 2027-01-15 ship. A slip would add to buyer distrust and to the Hazelwick hold.
- Chain sea_customers -> sea_competitor -> sales_org: Shortlists deferred until local proof arrives, and the RFQ favours the HCMC regional maker. Slowed SEA hiring and quotas with no accelerator leave SEA effort at 80.

*Vireon responds:* Shift EUR 1.0M from SEA to US defence from month 9 (SEA 2.5M, US 3.5M).. Change course if: Change course if Brno US hours stay below 400 after month 3, or if SEA procurement names Vireon with local references by Feb 2027, or if the tariffs-end probability (27%) moves materially.
