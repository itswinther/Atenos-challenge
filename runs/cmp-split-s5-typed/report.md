# Proven Play debrief: Split the 2027 spearhead budget: EUR 3.5M Southeast Asia, EUR 2.5M defending the US

Run `cmp-split-s5-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 5.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** Brno US separator hours sit at 376 a week, below the 400 needed. The tripwire reads 'armed' from a stale 410 reading, hiding the drift. Fitters fell from 12 to 10. The EUR 2.5M defence depends on recovery.  
  Actors: operations, harbor_ridge. Data: `brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `headcount_monthly.csv#Brno`, `assumptions.csv#brno-hours`
- **F2 [weakness, high, round 1]** Price protection on open US separator orders cuts margin from about 31% to about 18% at 15% duty. The EUR 2.5M US budget is not tied to margin protection.  
  Actors: us_customers, harbor_ridge. Data: `us_separator_orders_open.csv#US-SEP-2603`, `LEDGER:us_separators_at_15pct`
- **F3 [weakness, high, round 1]** Sales incentives conflict with the split. The director's bonus is weighted 60% to US bookings through Harbor Ridge. SEA new hires earn no commission for six months, and SEA quotas have no accelerator. SEA effort is likely to run below plan.  
  Actors: sales_org, sea_customers. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia new hires`
- **F4 [opportunity, high, round 1]** SEA dosing-pump demand grows faster than the US and SEA is at price par. The service and engineering spend targets the right gap, but only if sales effort and hiring are not cut.  
  Actors: sea_customers, sales_org. Data: `spearhead_market_comparison.csv#Market growth for dosing pumps`, `spearhead_market_comparison.csv#Price position against local competitors`
- **F5 [opportunity, high, round 3]** Margin lost to the US duty gap on open separator orders is large relative to the price-protection cost. Defending these orders is worth it only if Brno ships them on time.  
  Actors: harbor_ridge, sales_org. Data: `us_separator_orders_open.csv#summary`, `assumptions.csv#brno-hours`
- **F6 [opportunity, medium, round 1]** Price is the top US loss reason in the joint pipeline, 89 of 235 losses. Joint pricing with Harbor Ridge targets the right gap. Tallgrass's shorter lead time is a second front the package does not address.  
  Actors: harbor_ridge, us_competitor. Data: `spearhead_market_comparison.csv#Lost deals with price as the reason`, `us_pipeline_deals.csv#summary`
- **F7 [weakness, medium, round 2]** US service contracts lapse when customers ask for discounts, and Tallgrass is positioned to take them. The defence covers only the separator accounts, not the service base.  
  Actors: us_customers, us_competitor. Data: `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`
- **F8 [interaction, medium, round 2]** Harbor Ridge's US volume fell sharply in November and it asked to extend protection to seven more accounts. Protection at list keeps its 23% commission intact, while Vireon absorbs the discount.  
  Actors: harbor_ridge. Data: `company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`
- **F9 [opportunity, medium, round 2]** SEA shortlists depend on a written service plan, named contacts and references by end-January 2027. Effort is cut with no hires while a rival opened an HCMC service centre. A miss hands the shortlist to rivals.  
  Actors: sea_customers, sea_competitor, sales_org. Data: `events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `incentive_plan_2027.csv#Southeast Asia quotas`
- **F10 [interaction, medium, round 1]** Trade measures are unchanged through the period: US duty stays at 15% and the Singapore rate at 0%. The US spend is a hedge against tariff relief, which the prediction market puts at 27%. SEA price advantage holds regardless.  
  Actors: trade_policy, harbor_ridge. Data: `us_tariffs_end_probability_daily.csv#monthly`, `tariff_schedule.csv#Singapore-6`, `decisions.csv#spearhead-southeast-asia`

## Decision points

- **Whether to accept US-SEP-2608 and extend price protection beyond the four named accounts.** by Before US-SEP-2603 ships on 2026-12-18, on signal: Brno US separator hours reach at least 400 a week for consecutive weeks.
- **Whether to commit the SEA service plan, named contacts and references to unlock shortlists.** by End-January 2027, on signal: Singapore and Jakarta procurement confirm the shortlist conditions are met, or a rival locks a tender.
- **Whether to add an SEA accelerator or hiring commission to fix the incentive conflict.** by Q1 2027, on signal: SEA effort and bookings fall behind plan while US bookings rise through Harbor Ridge.
- **Whether to offer discounts or protection on expiring US service contracts.** by Next renewal cycle, Dec 2026 to Feb 2027, on signal: Another contract lapses on a discount request.

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| Is Brno US separator assembly back at 400 hours a week? | brno_assembly_hours_weekly.csv#since-2026-09 and the decisions.csv#brno-assembly tripwire status | At least 400 hours for consecutive weeks, with the tripwire read from current data. | Hours rise but stay under 400, or leavers are not backfilled on schedule. | Hours stay below 400 after the overtime and cross-training plan, or the tripwire keeps reading a stale value. | Brno reaches 400 hours, or before US-SEP-2603 ships on 2026-12-18. |
| Is the effective US duty on EU dosing-pump imports still above the decision tripwire? | decisions.csv#spearhead-southeast-asia tripwire and the US trade bulletin at the 31-day cadence | The effective rate stays at 15%. | The rate drifts toward the 5% line. | The effective rate falls below 5%, reopening the US spearhead case. | Each 31-day trade bulletin. |
| Does Vireon submit the SEA service plan, named contacts and references on time? | events_log.csv#2026-02-01-11 and Singapore and Jakarta procurement shortlist status | Plan, contacts and two references submitted by end-January 2027. | Submission is late or partial. | Deadline missed and a regional competitor locks the tender pipeline. | End-January 2027. |
| Is the US price-loss share falling as joint pricing with Harbor Ridge starts? | LEDGER:lost_on_price_share_pct_monthly | Price-loss share falls month on month. | Share is flat while volume keeps falling. | Share rises, or Tallgrass keeps winning on lead time. | Each month-end while joint pricing runs. |
| Are US service contracts renewing without discount-driven lapses? | us_service_contract_renewals.csv renewal status by contract | Renewals close at list or with pre-agreed terms. | One further discount-driven lapse. | Repeated lapses to Tallgrass. | Each renewal cycle. |

## How to strengthen the move

- Tie the EUR 2.5M US defence to a margin floor on protected orders, so price concessions cannot exceed the duty gap.
- Gate protected orders and renewals on a shipping-capacity check so bookings do not outrun Brno.
- Fix the Brno tripwire so it reads current weekly hours, not the stale 410 reading.
- Add an SEA accelerator and commission for new hires to match the 3.5M SEA budget.
- Extend the defence to the service base, since renewals lapse on discount requests.
- Plan a lead-time response to Tallgrass, since joint pricing alone does not address it.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 383,679,517 | -0.88M | -0.88M |
| After round 1 | 383,192,694 | -0.49M | -1.37M |
| After round 2 | 382,317,141 | -0.88M | -2.24M |
| After round 3 | 382,757,349 | +0.44M | -1.80M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +501,650 |
| 0 | vireon_move | `us_spend_eur_m` | -1,382,654 |
| 1 | harbor_ridge | `hr_effort_index` | +1,880,280 |
| 1 | harbor_ridge | `us_volume_change_pct` | +178,118 |
| 1 | us_competitor | `us_win_rate_pct` | -903,580 |
| 1 | sea_competitor | `sea_volume_change_pct` | -346,912 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -396,787 |
| 1 | sea_customers | `sea_volume_change_pct` | +251,838 |
| 1 | sales_org | `sales_effort_sea_index` | -596,768 |
| 1 | sales_org | `sea_volume_change_pct` | -669,871 |
| 1 | operations | `brno_us_hours_week` | +116,860 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | harbor_ridge | `hr_effort_index` | +0 |
| 2 | harbor_ridge | `us_win_rate_pct` | +430,957 |
| 2 | us_competitor | `us_win_rate_pct` | -430,957 |
| 2 | sea_competitor | `sea_volume_change_pct` | -161,924 |
| 2 | sea_customers | `sea_volume_change_pct` | -155,585 |
| 2 | sales_org | `sales_effort_sea_index` | -558,044 |
| 2 | operations | `brno_us_hours_week` | +0 |
| 3 | us_competitor | `us_win_rate_pct` | +0 |
| 3 | sea_competitor | `sea_volume_change_pct` | -274,205 |
| 3 | us_customers | `us_service_renewal_rate_pct` | +0 |
| 3 | sea_customers | `sea_volume_change_pct` | -41,131 |
| 3 | sales_org | `us_win_rate_pct` | +732,355 |
| 3 | operations | `brno_us_hours_week` | +23,188 |
| | **Total** | | **-1,803,173** |

By actor: us_competitor -1.33M; sales_org -1.09M; vireon_move -0.88M; sea_competitor -0.78M; us_customers -0.40M; vireon +0.00M; sea_customers +0.06M; operations +0.14M; harbor_ridge +2.49M

Lever effects: 34 valid, 0 invalid (100.0% valid); control tried 0 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 0 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: none.

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,778,833; Southeast Asia EUR 1,148,473.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge accepts the US defense package. Within 30 days it puts its US sales team on the four price-protection accounts and runs joint pricing on the 40-45% of lost deals lost on price, with Vireon's price-protection terms kept on list value. (`events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Within 3 months, hold our US list prices (no new increase) and have sales lead with our 8-week lead time on every deal Harbor Ridge quotes against Vireon, targeting the four open separator accounts that asked Vireon for price protection. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: Hold list prices at par and redeploy our Singapore, Jakarta and HCMC teams in Dec 2026 to Feb 2027: renew existing SEA service contracts early, offer HCMC service coverage to current customers, and lock distributor and utility accounts before Vireon's new sales hires ramp up. (`spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Southeast Asia quotas`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-02-01-11`)
- **Vireon's US customers (water utilities, food processors)**: Within 3 months (Dec 2026 to Feb 2027), our US purchasing team asks Vireon in writing for list-price protection on open orders US-SEP-2603 (ship 2026-12-18) and US-SEP-2608 (ship 2027-02-26). We will not renew expiring service contracts at list; we will request discounts first and let contracts lapse if refused. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2603`)
- **Water utilities and food processors in Southeast Asia**: Within three months (Dec 2026 to Feb 2027), our Singapore and Jakarta procurement teams shortlist Vireon for the next dosing and separator tenders, on condition that Vireon commits in writing to a local service response plan, named Singapore/Jakarta/Vietnam service contacts, and two local utility or food-processing references. (`spearhead_market_comparison.csv#Market growth for dosing pumps`, `company_profile.csv#Southeast Asia`, `events_log.csv#2026-02-01-11`)
- **Trade policy and regulators (US, EU, ASEAN)**: No change to US or SEA trade measures in Dec 2026 to Feb 2027. US duties on EU process equipment and pumps stay at 15%, and the Singapore and Vietnam 0% agreement rates stay in force. Re-check the US trade bulletin at the next 31-day cadence. (`instruments.csv#tariff-rate`, `decisions.csv#spearhead-southeast-asia`, `tariff_schedule.csv#Singapore-6`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `us_tariffs_end_probability_daily.csv#monthly`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org reallocates Singapore and Jakarta selling time from Q1 2027 toward joint pursuit with Harbor Ridge on US deals lost on price, and holds SEA expansion hires to the existing Singapore, Jakarta and Ho Chi Minh City teams. SEA effort is cut to 85 of normal. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Southeast Asia quotas`, `company_profile.csv#Spearhead market budget 2027`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations restores Brno US separator assembly to at least 400 hours a week before the two November fitter exits take effect. Aino Niemi reassigns fitters across the 10-fitter line, cross-trains staff, and approves overtime, starting this week. Brno backfills the leavers from its hiring pipeline. (`brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `assumptions.csv#brno-hours`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`)

*World update:* Vireon splits the EUR 6M budget: EUR 3.5M to Southeast Asia, EUR 2.5M to defend US separator and service accounts through Harbor Ridge. Brno US hours sit at 376 a week, below the 400 tripwire. Lapsed US service contracts are already asking for discounts. Lever effects are applied below, with SEA volume net negative because sales effort is cut to 85%.
- Chain us_customers -> harbor_ridge -> us_competitor: Price-protection demands on open US orders push Harbor Ridge into joint pricing on lost deals, which prompts the competitor to hold list and sell on 8-week lead time. Vireon's defence becomes a price contest it may not win.
- Chain sales_org -> sea_customers -> sea_competitor: Sales cuts SEA effort and defers hires. Customers need named service contacts and references before shortlisting, which Vireon can deliver only slowly. The SEA competitor locks accounts in the gap.
- Chain us_customers -> us_service_renewal_rate_pct -> harbor_ridge: Discount-first renewal behaviour lapses contracts. Five lapsed contracts total about EUR 511k a year, which weakens the service base the EUR 2.5M defence is meant to protect.
- Chain operations -> us_customers -> harbor_ridge: Brno assembly below 400 hours threatens planned ship dates. Late shipment on US-SEP-2603 (due 2026-12-18) would trigger more price-protection demands and deal losses.

*Surprise for next round:* Brno's November fitter leavers are not fully backfilled. US assembly stays under 400 hours for a third and fourth week, the formal tripwire review is forced, and the planned Juniper Reach (US-SEP-2604) January ship date slips. (plausible because: Hours fell from 406 to 372 to 368 to 376 while hires trailed leavers, and the November exits are already in the data.)

*Vireon responds:* Keep the EUR 3.5M SEA / 2.5M US split. Grant list-price protection to the 4 open separator accounts. Gate any extra US spend on Brno recovering to at least 400 hours a week.. Change course if: Brno stays below 400 hours for another full week after overtime and reassignment, or tariffs-end probability moves materially from 27%, then shift the US spend lever.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge puts its US sales team on the four price-protection accounts (Juniper Reach Poultry, Brindlemoor Water, Juniper Reach Wastewater, Rushholt Produce) and runs joint pricing on lost-on-price deals within 30 days, quoting at list with Vireon's price protection. It will not offer discounts beyond the protected list terms. (`incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Hold US list prices with no new increase from Dec 2026. Sales leads with our 8-week lead time on every deal Harbor Ridge quotes against Vireon, and targets the four open separator accounts that asked Vireon for price protection, within 3 months. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `events_log.csv#2025-07-01-5`, `events_log.csv#2026-03-01-12`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Regional pump makers in Southeast Asia**: In Dec 2026 to Feb 2027, our Singapore, Jakarta and HCMC teams renew existing SEA service contracts early, offer HCMC service coverage to current customers, and lock distributor and utility accounts before Vireon's new hires ramp. We hold list prices at par. (`events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Southeast Asia quotas`, `spearhead_market_comparison.csv#Price position against local competitors`)
- **Vireon's US customers (water utilities, food processors)**: US purchasing, Dec 2026 to Feb 2027: send Vireon a written list-price protection request on US-SEP-2603 (ship 2026-12-18) and US-SEP-2608 (ship 2027-02-26). Renewals: ask for discounts first and let contracts lapse if refused. Hold 2608 acceptance until Brno hours recover. (`us_separator_orders_open.csv#US-SEP-2603`, `us_separator_orders_open.csv#US-SEP-2608`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Our Singapore and Jakarta procurement teams will shortlist Vireon for the next dosing and separator tenders only after Vireon submits, by end-January 2027, a written local service response plan, named Singapore/Jakarta/Vietnam service contacts, and two local utility or food-processing references. Until then we keep regional competitors in the tender pipeline. (`events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Market growth for dosing pumps`, `company_profile.csv#Southeast Asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: No change to US or SEA trade measures in Dec 2026 to Feb 2027. Keep US duties at 15% on EU process equipment and pumps, and keep the Singapore and Vietnam 0% agreement rates. Re-check the US trade bulletin at the 31-day cadence. (`instruments.csv#tariff-rate`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `decisions.csv#spearhead-southeast-asia`, `us_tariffs_end_probability_daily.csv#monthly`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales director and regional teams cut Singapore, Jakarta and HCMC selling time from 85 to 70 of normal from Dec 2026, and redirect the freed capacity to joint pursuit with Harbor Ridge on US deals lost on price. SEA hires stay frozen at existing teams. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Distributor rebate`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi) runs the formal Brno tripwire review now. Reassign fitters across the 10-fitter line, cross-train staff, approve overtime to lift US separator hours from 376 to at least 400 a week, and fast-track backfill of the two November leavers. Juniper Reach (US-SEP-2604) gets a recovery schedule. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `headcount_monthly.csv#Brno`, `assumptions.csv#brno-hours`, `us_separator_orders_open.csv#US-SEP-2604`, `meetings.csv#brno-capacity`)

*World update:* Split budget holds: EUR 3.5M SEA, EUR 2.5M US defense. Brno US hours are 376, below the 400 tripwire, and the Brno assumption is holding only on paper. Four open separator accounts request price protection. US service renewals lapse on discount requests. SEA effort is cut to 70 of normal.
- Chain sales_org -> harbor_ridge -> us_competitor -> us_customers: Sales bonus is 60% weighted on Harbor Ridge US bookings, so selling time moves to joint pricing. Harbor Ridge holds list for the four accounts. Tallgrass answers with held prices and 8-week lead times on the same deals, and customers may push for discounts.
- Chain sales_org -> sea_competitor -> sea_customers -> operations: SEA selling time is cut and new hires carry no commission for six months. The rival locks distributors and utilities early. SEA customers gate shortlists on Vireon's service plan, which needs SEA effort and HCMC coverage. The EUR 1.5M distributor line buys fewer wins.
- Chain operations -> us_competitor -> harbor_ridge -> us_customers: Brno hours below 400 and Juniper Reach slips lengthen Vireon's lead times. Tallgrass sells on its 8-week lead time, which erodes the win-rate gain from joint pricing. Customers holding 2608 acceptance add volume risk.

*Surprise for next round:* Harbor Ridge asks Vireon to extend price protection to its remaining seven separator customers after US volume falls 27% yoy in November, pressing the EUR 2.5M defense beyond the four named accounts. (plausible because: Four of eleven open customers already asked, and Harbor Ridge volume growth is negative in most months.)

*Vireon responds:* Stay the course on the 3.5/2.5 split and 4 protected accounts. Refuse the seven-account extension until Brno is back at 400 hours a week.. Change course if: Brno hours reach at least 400 for two consecutive weeks, or lost-on-price share and US renewals show Harbor Ridge pricing recovering, or tariff end probability moves materially from 27%.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps joint pricing on the four named accounts and declines the seven-account extension for now. It offers the seven accounts protected list terms only deal by deal, once Vireon confirms a Brno ship date, and keeps effort at the current level rather than adding more. (`events_log.csv#2026-10-22-26`, `harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass sales leads with our 8-week lead time and list-price hold on every deal Harbor Ridge quotes against Vireon, starting Dec 2026. We target the four open separator accounts within 3 months, and add the seven accounts Vireon has refused to protect. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `events_log.csv#2025-07-01-5`)
- **Regional pump makers in Southeast Asia**: Hold SEA list prices at par and keep the Singapore, Jakarta and HCMC teams on early renewals of existing service contracts, HCMC coverage for current customers, and locking distributor and utility accounts. Keep regional competitors in the tender pipeline until Vireon submits its service plan and references. (`events_log.csv#2026-02-01-11`, `events_log.csv#2026-11-16-34`, `incentive_plan_2027.csv#Southeast Asia new hires`, `dosing_pump_market_annual.csv#2024-0`)
- **Vireon's US customers (water utilities, food processors)**: Purchasing (US-SEP team) sends Vireon written list-price protection requests on US-SEP-2603 and US-SEP-2608 in Dec 2026. Renewals: we request discounts first and let contracts lapse if refused. We hold acceptance of US-SEP-2608 until Brno hours reach 400/week. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `us_separator_orders_open.csv#US-SEP-2603`, `us_separator_orders_open.csv#US-SEP-2608`)
- **Water utilities and food processors in Southeast Asia**: Singapore and Jakarta procurement keep regional competitors in the tender pipeline through Dec 2026 to Feb 2027. Vireon is shortlisted for the next dosing and separator tenders only if it submits, by end-January 2027, a written local service response plan, named Singapore/Jakarta/Vietnam service contacts, and two local utility or food-processing references. (`decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold current trade measures unchanged through Dec 2026 to Feb 2027: keep US duties at 15% on EU process equipment and pumps, keep Singapore and Vietnam 0% agreement rates, and re-check the US trade bulletin at the 31-day cadence. (`instruments.csv#tariff-rate`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `decisions.csv#spearhead-southeast-asia`, `us_tariffs_end_probability_daily.csv#monthly`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales director redirects selling time toward US deals lost on price, working jointly with Harbor Ridge on the four protected accounts at list with price protection. Singapore, Jakarta and HCMC effort stays at 70 with no SEA hires, and the seven-account extension waits until Brno reaches 400 hours. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi) holds the 7-account extension and 2608 acceptance until Brno is at 400 h/week. It runs overtime, cross-training and fast-track backfill now, prioritises 2603 (ship 2026-12-18) and 2604 recovery, and names SEA service contacts for the end-January plan. (`brno_assembly_hours_weekly.csv#since-2026-09`, `assumptions.csv#brno-hours`, `decisions.csv#brno-assembly`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`)

*World update:* Final round, no surprise. Split budget holds at EUR 3.5M SEA and EUR 2.5M US defence. Brno US hours sit at 376, below the 400 tripwire, with 10 fitters. Four price-protection requests are open. Three service contracts have lapsed on discount requests. Harbor Ridge declines the seven-account extension.
- Chain us_customers -> us_service_renewal_rate_pct -> us_competitor -> sales_org: Discount-seeking renewals lapse, opening service contracts to Tallgrass list-price offers. Tallgrass then targets the same accounts with 8-week lead times, while Vireon's sales effort shifts to lost-on-price deals.
- Chain sales_org -> operations -> us_customers: Redirected selling time lifts US bookings, but Brno cannot yet ship at 400 hours. Holding US-SEP-2608 and refusing the seven-account extension limit shipments, which pushes the ship date and risks further lapses.
- Chain trade_policy -> us_competitor -> harbor_ridge -> us_customers: Duties stay at 15%, widening the price gap that drives losses. Harbor Ridge's protection, offered deal by deal, absorbs part of this gap, while Tallgrass pressures the same accounts.
- Chain sea_competitor -> sea_customers -> sales_org -> sea_customers: Locked distributor and utility accounts and tender gating stack on SEA effort cut to 70 with no hires. Vireon's SEA share recovers only if it meets the end-January plan, references and contacts.

*Vireon responds:* Stay the course on the EUR 3.5M / 2.5M split and the 4 protected accounts, with the Brno gate in place.. Change course if: If Brno stays below 400 h/week for another review cycle after overtime and backfill, shift money from US defense to SEA. If Brno reaches 400 for consecutive weeks, release 2608 and the seven-account extension.
