# Counterplay debrief: Split the 2027 spearhead budget: EUR 3.5M Southeast Asia, EUR 2.5M defending the US

Run `cmp-split-s8-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 8.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** Brno runs at 376 h/week against 400 needed, and the tripwire is armed. Planned hours of 780 (US-SEP-2604, ship 2027-01-15) and 810 (US-SEP-2608, ship 2027-02-26) depend on hours not yet restored, so the US defence spend rests on an unproven delivery base.  
  Actors: operations, us_customers. Data: `brno_assembly_hours_weekly.csv#since-2026-09`, `assumptions.csv#brno-hours`, `us_separator_orders_open.csv#US-SEP-2604`, `us_separator_orders_open.csv#US-SEP-2608`, `decisions.csv#brno-assembly`
- **F2 [opportunity, high, round 1]** Price protection on the four requesting accounts protects the largest US value. Margin on the 11 separator orders is far higher at 5% duty than at 15%, so the price-protection gap is the main US stake.  
  Actors: us_customers, harbor_ridge. Data: `LEDGER:us_separators_at_5pct`, `LEDGER:us_separators_at_15pct`, `us_separator_orders_open.csv#US-SEP-2603`, `events_log.csv#2026-10-22-26`
- **F3 [interaction, high, round 1]** Harbor Ridge's joint selling and 3% rebate are paid from the international growth budget, and the funding source is unconfirmed. Harbor Ridge withdraws its extra effort from Jan 2027 without written confirmation by end-Dec 2026.  
  Actors: harbor_ridge, sales_org. Data: `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`
- **F4 [interaction, high, round 1]** The SEA sales expansion conflicts with incentives. New hires earn no commission for six months, quotas are flat, and the accelerator applies only to North America. Sales time is moving from SEA to the US, so the expansion produces little near-term SEA effort.  
  Actors: sales_org, sea_customers. Data: `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#New-market accelerator`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`
- **F5 [weakness, medium, round 2]** Price is the largest loss reason in the joint pipeline. The written-quote-only offer addresses only part of the gap, and Tallgrass targets the same four accounts with its own lead-time and service offer.  
  Actors: us_competitor, sales_org. Data: `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`
- **F6 [opportunity, medium, round 1]** Holding renewals at list is costing renewals. Discount-requesting service contracts have lapsed, and a structured renewal offer could hold the renewal rate without broad discounting.  
  Actors: us_customers, sales_org. Data: `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `LEDGER:service_renewals`
- **F7 [weakness, high, round 3]** Refusing price protection on US-SEP-2608 defers its ship date and stalls renewals. Written protection terms could instead be traded for a renewal or an hours commitment.  
  Actors: us_customers, operations. Data: `us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2603`, `events_log.csv#2026-10-22-26`, `LEDGER:service_renewals`
- **F8 [weakness, medium, round 1]** SEA tenders are gated on a local service contact and two local references. The regional maker's HCMC service centre is already open, and the spend lines that could meet the gate land only by Feb 2027.  
  Actors: sea_customers, sea_competitor. Data: `events_log.csv#2026-02-01-11`, `spearhead_budget.csv#Application engineering for local water utilities`, `events_log.csv#2026-11-16-34`
- **F9 [interaction, medium, round 2]** The US defence is a price-and-service play, not a tariff hedge. Duty is at 15.1% and end-probability is 27%, below the 40% holding band. Recovery is possible, so price protection should stay short-dated.  
  Actors: trade_policy, us_competitor. Data: `instruments.csv#tariffs-end-probability`, `instruments.csv#tariff-rate`, `us_tariffs_end_probability_daily.csv#monthly`, `decisions.csv#spearhead-southeast-asia`
- **F10 [weakness, low, round 1]** The decision register shows Brno as 'holding' at 410, but the weekly data show 376 with the tripwire fired. The register is stale and should not be used for the Brno gate.  
  Actors: operations. Data: `decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `LEDGER:instrument_drift`
- **F11 [weakness, medium, round 2]** Brno capacity is split between Brindlemoor 2603 (first, ship 2026-12-18) and Juniper 2604 (ship 2027-01-15). Juniper's date slips while hours go to 2603 first.  
  Actors: operations, us_customers. Data: `us_separator_orders_open.csv#US-SEP-2603`, `us_separator_orders_open.csv#US-SEP-2604`, `brno_assembly_hours_weekly.csv#since-2026-09`
- **F12 [weakness, high, round 3]** Brno's +15 h recovery takes 376 to about 391, still below 400. The US spend and the SEA envelope are gated on hours the plan does not reach by Feb 2027.  
  Actors: operations. Data: `assumptions.csv#brno-hours`, `brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`

## Decision points

- **Whether to commission the Tampere fallback for US assembly if Brno does not reach 400 h/week** by mid-Dec 2026, on signal: Brno weekly hours below 400 after the backfill and cross-training
- **Whether to keep Harbor Ridge's extra effort and joint selling, and who funds the 3% rebate** by end-Dec 2026, on signal: Written confirmation of the rebate funding source from Vireon
- **Whether to offer price protection on US-SEP-2603 and US-SEP-2608, or defer US-SEP-2608 from 2027-02-26** by end-Feb 2027, on signal: Written protection terms accepted or refused by the customers
- **Whether to change the EUR 3.5M / EUR 2.5M split before any further US spend** by Feb 2027, on signal: Brno at 400+ h/week and Harbor Ridge rebate status confirmed
- **Whether SEA tender entry (local service contact and two references) is in place before the 2027 cycle** by Feb 2027, on signal: SEA shortlists include or exclude Vireon for dosing and separator tenders

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| Is Brno assembly for US orders at or above 400 hours a week? | brno_assembly_hours_weekly.csv#since-2026-09 | At or above 400 h/week | Below 400 h/week but rising | Still below 400 h/week at Feb 2027 | Below 400 h/week (decisions.csv#brno-assembly tripwire) |
| Is the Harbor Ridge rebate funding source confirmed outside the SEA envelope? | incentive_plan_2027.csv#Distributor rebate | Written confirmation of funding source by end-Dec 2026 | Source unconfirmed at end-Dec 2026 | Harbor Ridge withdraws extra effort from Jan 2027 | End-Dec 2026 |
| What tariff does the US charge on EU process equipment? | The US trade bulletin | Below 10 | 10 to 15 | 15 or more | Tariff reaches 10% |
| Probability that US tariffs on EU goods end within 12 months | Prediction market price, public | Below 40 | 40 to 70 | 70 or more | Above 70% |

## How to strengthen the move

- Make the Brno tripwire (400 h/week) a gate on any further US spend, and use the verified weekly data rather than the stale register.
- Get written rebate funding confirmation from Harbor Ridge by end-Dec 2026, and keep joint selling conditional on it.
- Trade written price protection on US-SEP-2608 for a renewal or hours commitment before deferring its ship date.
- Align SEA incentives with the expansion: the new-hire commission delay and flat quotas undercut the sales line.
- Name a local service contact and two local references in SEA by Feb 2027, before the regional maker locks 2027 renewals.
- Keep price protection short-dated so the margin can recover if duty falls.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 383,679,517 | -0.88M | -0.88M |
| After round 1 | 382,765,423 | -0.91M | -1.80M |
| After round 2 | 382,725,742 | -0.04M | -1.83M |
| After round 3 | 382,020,501 | -0.71M | -2.54M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +501,650 |
| 0 | vireon_move | `us_spend_eur_m` | -1,382,654 |
| 1 | harbor_ridge | `hr_effort_index` | +1,898,912 |
| 1 | us_competitor | `us_win_rate_pct` | -936,444 |
| 1 | sea_competitor | `sea_volume_change_pct` | -346,912 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -258,774 |
| 1 | us_customers | `us_volume_change_pct` | -365,029 |
| 1 | sea_customers | `sea_volume_change_pct` | +161,515 |
| 1 | sales_org | `sales_effort_sea_index` | -1,188,401 |
| 1 | operations | `brno_us_hours_week` | +121,038 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | us_competitor | `us_win_rate_pct` | +0 |
| 2 | sea_competitor | `sea_volume_change_pct` | -155,956 |
| 2 | sea_customers | `sea_volume_change_pct` | -305,612 |
| 2 | sales_org | `us_win_rate_pct` | +629,611 |
| 2 | sales_org | `sea_volume_change_pct` | -233,934 |
| 2 | operations | `brno_us_hours_week` | +26,209 |
| 3 | sea_competitor | `sea_volume_change_pct` | -137,103 |
| 3 | us_customers | `us_volume_change_pct` | -293,934 |
| 3 | sea_customers | `sea_volume_change_pct` | -274,205 |
| 3 | operations | `brno_us_hours_week` | +0 |
| | **Total** | | **-2,540,020** |

By actor: us_competitor -0.94M; us_customers -0.92M; vireon_move -0.88M; sales_org -0.79M; sea_competitor -0.64M; sea_customers -0.42M; vireon +0.00M; operations +0.15M; harbor_ridge +1.90M

Lever effects: 27 valid, 0 invalid (100.0% valid); control tried 0 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 0 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: `hr_effort_index` at [89.9, 110.1] (as US volume (hr_effort_index scales US volume 1:1): harbor_ridge_monthly.csv, 10.1 points).

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,731,428; Southeast Asia EUR 1,151,134.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Over Dec 2026 to Feb 2027, I assign two senior reps to the four price-protection accounts, file joint-selling requests with Vireon for open US deals at risk on price, and raise my selling effort on Vireon separators. I will also ask Vireon to confirm the rebate funding source. (`harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Hold US list prices through Q1 2027 and do not match Vireon's price protection broadly. Instead, my sales team targets the four open separator accounts with an 8-week lead-time commitment and a named service contact, and offers price only where a deal is lost on price with a written quote. (`us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: In Dec 2026 to Feb 2027, hold our SEA price at list parity and lock 2027 renewals with our distributors in Singapore, Jakarta and Ho Chi Minh City. Add a service technician and an application engineer in HCMC and Jakarta by February, and pre-empt Vireon's utility references with our own. (`events_log.csv#2026-02-01-11`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `spearhead_market_comparison.csv#Price position against local competitors`, `dosing_pump_market_annual.csv#2024-0`, `incentive_plan_2027.csv#Southeast Asia new hires`)
- **Vireon's US customers (water utilities, food processors)**: Within 3 months (by end Feb 2027), we ask Vireon in writing for price protection on open separator orders US-SEP-2608 and US-SEP-2603. We will not renew lapsed or expiring service contracts at list price; renewals wait for written discount or protection terms. If protection is refused, we ask to defer US-SEP-2608's planned ship date. (`us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2603`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`)
- **Water utilities and food processors in Southeast Asia**: Over Dec 2026 to Feb 2027, our Singapore, Jakarta and Ho Chi Minh City procurement teams shortlist Vireon for SEA dosing and separator tenders only if it names a local service contact and supplies two local references. We also benchmark Vireon against the regional pump maker's Ho Chi Minh City service centre before the 2027 tender cycle. (`spearhead_budget.csv#Application engineering for local water utilities`, `events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Market growth for dosing pumps`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold current trade settings: keep US duty at 15% on EU process equipment and pumps, and make no tariff or procurement announcement in Dec 2026 to Feb 2027. Re-check the US trade bulletin at the next 31-day cadence. (`decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `us_tariffs_end_probability_daily.csv#monthly`)
- **Vireon's sales organisation (sales director and regional teams)**: From December 2026 through February 2027, I shift my selling time from Singapore, Jakarta and Ho Chi Minh City toward US accounts worked jointly with Harbor Ridge. I prioritise the four open separator customers and deals being lost on price, and push US lifecycle renewals at list. SEA coverage is kept, but reduced. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Executive long-term incentive`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Armed tripwire is breached: Brno US hours fell to 368-376/week since 2026-11-09 against a 400 threshold. Operations will (1) restore hours to 400+ by Feb 2027 by backfilling the two departing fitters from Brno's 373 headcount and cross-training, (2) prioritize Juniper US-SEP-2604 assembly (780 h, ship 2027-01-15), and (3) open a formal review of the brno-assembly decision with a Tampere fallback costing by mid-Dec 2026. (`brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `assumptions.csv#brno-hours`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `instrument_readings.csv#brno-assembly-hours-4`)

*World update:* Vireon's split budget (EUR 3.5M SEA, EUR 2.5M US defence) meets a US book where 11 separator orders (EUR 6.2M list) fall from 31.0% to 18.0% margin at 15% duty. Brno hours are 376 against 400 needed. Assumption: the US spend's effect on rebates and renewals is unquantified.
- Chain us_customers -> harbor_ridge -> us_competitor: Price-protection requests from four accounts trigger Harbor Ridge joint selling, which prompts the competitor to target the same accounts with lead-time and written-quote offers.
- Chain sales_org -> sea_customers -> sea_competitor: Sales effort shifts from SEA to US, so SEA gains depend on the new hires, who earn nothing for six months, while the rival locks distributors and adds local service.
- Chain operations -> us_customers -> us_service_renewal_rate: Brno hour shortfall threatens Juniper's January ship date; if Vireon refuses protection, customers may defer orders and withhold renewals.

*Surprise for next round:* Harbor Ridge makes joint selling and its 3% rebate conditional on Vireon paying from the international budget, cutting the SEA envelope. (plausible because: The rebate is paid from the international growth budget, and US volume fell 27% year on year in November.)

*Vireon responds:* Keep the EUR 3.5M / EUR 2.5M split, offer price protection to the four open separator accounts only against written quotes for deals lost on price, and fix Brno hours first.. Change course if: Brno weekly hours stay below 400 after Feb 2027, or the tariffs-end probability moves materially (currently 27.0%, recorded at 31.0%), or Harbor Ridge makes its rebate funding conditional on the SEA envelope.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge holds its current US selling effort (already +15 on Vireon separators) and assigns two senior reps to the four price-protection accounts from Dec 2026. It files joint-selling requests only for deals lost on price, backed by written quotes. It also asks Vireon to confirm the rebate funding source by end-Dec 2026; if Vireon keeps the rebate tied to the international budget, Harbor Ridge will withdraw the extra effort. (`incentive_plan_2027.csv#Distributor rebate`, `company_profile.csv#Harbor Ridge commercial model`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-10-22-26`, `harbor_ridge_monthly.csv#last6`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list through Q1 2027 and does not match Vireon's price protection broadly. Our sales team targets the four open separator accounts with an 8-week lead-time commitment and a named service contact. We offer price only on written quotes for deals lost on price. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: Singapore, Jakarta and HCMC teams hold SEA price at list parity and lock 2027 renewals with our Singapore, Jakarta and HCMC distributors by February. We add a service technician and application engineer in HCMC and Jakarta by February, and pre-empt Vireon's utility references with our own. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: Dec 2026 to Feb 2027: I, as Vireon's US purchasing lead, send written price-protection requests on US-SEP-2603 (already flagged) and US-SEP-2608 by end Feb 2027. Lapsed or expiring service contracts stay unrenewed at list. If protection is refused, I ask to defer US-SEP-2608 from its 2027-02-26 ship date. (`us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2603`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`)
- **Water utilities and food processors in Southeast Asia**: Dec 2026 to Feb 2027: our Singapore, Jakarta and Ho Chi Minh City procurement teams shortlist Vireon for SEA dosing and separator tenders only if it names a local service contact and supplies two local references. We benchmark Vireon against the regional pump maker's HCMC service centre before the 2027 tender cycle. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Market growth for dosing pumps`, `assumptions.csv#sea-demand`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold current trade settings: keep US duty at 15% on EU process equipment and pumps, and make no tariff or procurement announcement in Dec 2026 to Feb 2027. Re-check the US trade bulletin at the 31-day cadence. (`instruments.csv#tariff-rate`, `decisions.csv#spearhead-southeast-asia`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `us_tariffs_end_probability_daily.csv#monthly`)
- **Vireon's sales organisation (sales director and regional teams)**: From Dec 2026 to Feb 2027, I move selling time from Singapore, Jakarta and HCMC to US deals worked jointly with Harbor Ridge. I take the four open separator accounts, offer price only on written quotes for deals lost on price, and hold SEA coverage at a reduced level. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Distributor rebate`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi) backfills the two departing Brno fitters from the 373-person headcount and cross-trains them for separator lines, restoring US assembly hours to 400+ per week by Feb 2027. Juniper US-SEP-2604 (780 h, ship 2027-01-15) gets first call on hours. A formal brno-assembly review with a Tampere fallback costing is due by mid-Dec 2026. (`decisions.csv#brno-assembly`, `assumptions.csv#brno-hours`, `brno_assembly_hours_weekly.csv#since-2026-09`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `instrument_readings.csv#brno-assembly-hours-4`, `meetings.csv#brno-capacity`)

*World update:* Split budget (EUR 3.5M SEA, EUR 2.5M US defence) meets 11 US separator orders falling from 31.0% to 18.0% margin at 15% duty. Brno is at 376 h/week against 400 needed, and Harbor Ridge's extra effort depends on a rebate funded from the international budget. Assumption: the US spend's effect on rebates and renewals is unquantified.
- Chain operations -> us_customers -> sales_org: Brno hours shortfall delays US-SEP-2608 and Juniper 2604 shipping; customers use the delay to demand written price protection, while the sales director's 60% US bonus pushes deals to close.
- Chain sea_competitor -> sea_customers -> sales_org: Rival locks distributors and HCMC service; customers shortlist only with a named local contact and two references; the cut in SEA selling time removes Vireon's ability to supply them.
- Chain harbor_ridge -> sales_org -> us_competitor: Harbor Ridge ties joint selling to a funded rebate; if Vireon's budget split keeps it international, effort is withdrawn and the price-lost deals go to Tallgrass.
- Chain us_customers -> us_service_renewals: Discount-seeking customers let contracts lapse; Vireon's list-price renewal push loses the renewal share it needs.

*Surprise for next round:* Brno capacity is split between Brindlemoor 2603 (620 h, ship 2026-12-18) and Juniper 2604 (780 h, ship 2027-01-15); Juniper's 2027-01-15 ship date slips because hours go to 2603 first. (plausible because: Brno has run at 368-376 h/week with 10 fitters, and two departing fitters have not been backfilled.)

*Vireon responds:* Stay the course on the EUR 3.5M / EUR 2.5M split. Protect the four open separator accounts on written quotes only. Fix Brno hours to 400+ by Feb 2027 before any spend change.. Change course if: Brno weekly hours stay below 400 after Feb 2027, or Harbor Ridge withdraws its extra effort, or tariff end probability moves sharply from 27%. Any of these would trigger the Tampere fallback and a re-split.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge holds its current selling effort (+15 on Vireon separators) and does not add more. It requires written confirmation of the rebate funding source by end-Dec 2026. Without it, it withdraws the extra effort from Jan 2027. Joint-selling requests go only on deals lost on price, backed by written quotes. (`incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list through Q1 2027 and does not match Vireon's price protection broadly. Our sales team works the four open separator accounts with an 8-week lead-time commitment and a named service contact. We offer price only on written quotes for deals lost on price. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `events_log.csv#2025-07-01-5`, `events_log.csv#2026-03-01-12`, `spearhead_market_comparison.csv#Price position against local competitors`, `assumptions.csv#us-tariffs-stay-high`)
- **Regional pump makers in Southeast Asia**: Hold SEA price at list parity and lock 2027 renewals with our Singapore, Jakarta and HCMC distributors by February. Add a service technician and an application engineer in HCMC and Jakarta by February. Pre-empt Vireon's utility references with our own, and keep the HCMC service centre as the benchmark in tenders. (`events_log.csv#2026-02-01-11`, `events_log.csv#2026-11-16-34`, `dosing_pump_market_annual.csv#2024-0`)
- **Vireon's US customers (water utilities, food processors)**: From month 6 (Dec 2026), I hold renewals of the seven lapsed or expiring US service contracts until Vireon gives written discount or protection terms. I send written price-protection requests on US-SEP-2603 and US-SEP-2608 by end-Feb 2027. If protection is refused, I defer US-SEP-2608 from its 2027-02-26 ship date. (`us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2603`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Jakarta and HCMC procurement teams hold Vireon off the 2027 SEA dosing and separator shortlists until it names a local service contact and supplies two local references. We benchmark it against the regional maker's HCMC service centre from Dec 2026 to Feb 2027, and prioritise the regional maker for 2027 renewals. (`events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`, `assumptions.csv#sea-demand`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold current trade settings: keep US duty at 15% on EU process equipment and pumps, and issue no tariff or procurement announcement in Dec 2026 to Feb 2027. Re-check the US trade bulletin on the 31-day cadence. (`instruments.csv#tariff-rate`, `us_tariffs_end_probability_daily.csv#monthly`, `instruments.csv#tariffs-end-probability`, `tariff_schedule.csv#Singapore-6`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org keeps its shift of selling time from Singapore, Jakarta and HCMC to US deals worked with Harbor Ridge, focused on the four open separator accounts. Price is offered only on written quotes for deals lost on price. SEA coverage stays at the reduced level and is not expanded. No new lever change this round. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Distributor rebate`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi) backfills the two departing Brno fitters from the 373-person headcount and cross-trains staff for separator lines, restoring US assembly hours to 400+/week by Feb 2027. Juniper US-SEP-2604 (780 h, ship 2027-01-15) gets first call on hours. The brno-assembly review and Tampere fallback costing are due by mid-Dec 2026. No further US spend until hours reach 400+. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `assumptions.csv#brno-hours`, `meetings.csv#brno-capacity`, `instrument_readings.csv#brno-assembly-hours-4`)

*World update:* Split EUR 3.5M SEA / EUR 2.5M US defence meets 11 separator orders (EUR 6.2M list) falling from 31.0% to 18.0% margin at 15% duty. Brno runs 376 h/week against 400 needed. Harbor Ridge's effort depends on rebate funding. Assumption: the US spend's effect on renewals and rebates is unquantified.
- Chain harbor_ridge -> sales_org -> us_competitor: Rebate tied to the international budget leads Harbor Ridge to withdraw its extra effort from Jan 2027, shrinking the sales org's US lift. Tallgrass works the same four open accounts with 8-week lead times, so the lost volume is more likely to go to Tallgrass.
- Chain operations -> us_customers: Brno at 376 h against 400 delays US assembly. If price protection is refused, US-SEP-2608 (810 h) is deferred from 2027-02-26, so hours and volume fall together and the Brno gap is not closed by the split.
- Chain sales_org -> sea_customers -> sea_competitor: Shifting selling time out of Singapore, Jakarta and HCMC thins Vireon's local contacts. Customers then exclude Vireon from shortlists without a named service contact and references, and the regional maker locks 2027 distributor renewals.
- Chain us_customers -> us_competitor: Holding service renewals at list while the four accounts ask for protection opens a gap that Tallgrass can use with its 8-week lead-time offer, widening US lost-deal exposure on price.

*Vireon responds:* Stay the course on the EUR 3.5M / EUR 2.5M split with no lever change; protect the four open separator accounts on written quotes only.. Change course if: Brno is not at 400+ h/week by Feb 2027, Harbor Ridge withdraws effort, or US separator margin falls further below 18.0%.
