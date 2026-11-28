# Counterplay debrief: Split the 2027 spearhead budget: EUR 3.5M Southeast Asia, EUR 2.5M defending the US

Run `cmp-split-s3-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 3.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** Brno US assembly is below the 400 h/week tripwire at 376 h. The 410 reading is stale, so the revisit trigger has effectively fired. Only restoring hours fixes it.  
  Actors: operations, us_customers. Data: `decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `instrument_readings.csv#brno-assembly-hours-4`
- **F2 [weakness, high, round 1]** The US defence has no secured gate. Written price protection depends on Brno reaching 400 h/week, which is unmet. Brindlemoor (2603) is in assembly with a 2026-12-18 ship date, and its protection condition is open.  
  Actors: operations, us_customers, harbor_ridge. Data: `us_separator_orders_open.csv#US-SEP-2603`, `brno_assembly_hours_weekly.csv#since-2026-09`, `events_log.csv#2026-10-22-26`
- **F3 [weakness, high, round 1]** The 15% duty cuts US separator margin from 31.4% to 18.4% on Brindlemoor (2603). Hazelwick (2608) and Juniper Reach (2604) show the same pattern. Price protection widens the gap further.  
  Actors: us_customers, harbor_ridge, trade_policy. Data: `us_separator_orders_open.csv#US-SEP-2603`, `us_separator_orders_open.csv#US-SEP-2604`, `us_separator_orders_open.csv#US-SEP-2608`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`
- **F4 [weakness, high, round 1]** Discount-requesting US service contracts have lapsed, so list-price renewal has already failed. Renewing only at a discount keeps eroding service revenue. The renewal goal needs a different mechanism.  
  Actors: us_customers. Data: `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`
- **F5 [weakness, high, round 2]** Tallgrass has offered 8-week lead times since May 2026, and Hazelwick is already asking for a re-quote. Vireon's price protection does not start until month 3, so the four open separator accounts are exposed until then.  
  Actors: us_competitor, harbor_ridge, us_customers. Data: `events_log.csv#2026-05-14-13`, `events_log.csv#2026-10-22-26`, `us_separator_orders_open.csv#US-SEP-2608`
- **F6 [interaction, medium, round 1]** Incentives run against the SEA spend. The sales bonus is weighted toward US Harbor Ridge bookings, the accelerator pays only in North America, and SEA hires earn no commission for six months. The SEA budget is under-staffed in its first months.  
  Actors: sales_org, sea_customers. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Southeast Asia quotas`
- **F7 [interaction, medium, round 1]** Harbor Ridge's 3% rebate is paid from the international growth budget that funds the split. Tying it to the defence plan binds the distributor, but it could draw on the same EUR 6M if US growth recovers.  
  Actors: harbor_ridge, sales_org. Data: `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`
- **F8 [interaction, medium, round 2]** Joint Harbor Ridge selling is claimed by both the sales org and Harbor Ridge. The expected win-rate gain from the US defence is therefore double-counted in the plan.  
  Actors: sales_org, harbor_ridge. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`
- **F9 [opportunity, medium, round 1]** SEA is a window. Shortlisting is conditional on written service-response commitments and two named references, which Vireon can supply before the rival's Ho Chi Minh City centre matures. EU-made pumps carry 0% duty in Singapore and Vietnam.  
  Actors: sea_customers, sea_competitor, trade_policy. Data: `events_log.csv#2026-02-01-11`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`
- **F10 [interaction, medium, round 1]** The US tariff-rate instrument reads not_holding at 15.1%, while trade policy says hold. The end-probability reads 27%, below the holding threshold. A cut below 15% would change US win rates and the SEA logic.  
  Actors: trade_policy. Data: `instruments.csv#tariff-rate`, `instruments.csv#tariffs-end-probability`, `decisions.csv#spearhead-southeast-asia`, `us_tariffs_end_probability_daily.csv#monthly`

## Decision points

- **Grant or refuse Brindlemoor's written price-protection condition for 2603, given the margin cost.** by 2026-12-18 (planned ship date), on signal: Brno US assembly hours at or above 400 h/week, and 2603 status in assembly
- **Trigger the reversible Tampere fallback for US-SEP-2604 (780 planned hours).** by 2027-01-15 (planned ship date), on signal: Brno US assembly hours still below 400 h/week
- **Re-quote Hazelwick (2608) to Tallgrass's 8-week offer, or grant written protection.** by 2027-02-26 (planned ship date), on signal: Written protection status and Tallgrass's 8-week quote
- **Bring price protection forward from month 3 for the four open separator accounts, or hold the gate.** by Start of month 3 (March 2027), on signal: Brno hours trend and Tallgrass wins on the open accounts
- **Tie the 3% Harbor Ridge rebate to the defence plan, and decide whether the SEA references and service terms are ready.** by End of Feb 2027 (SEA tender window), on signal: Harbor Ridge US growth and SEA shortlist status

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| Is Brno US separator assembly back at or above 400 h/week? | brno_assembly_hours_weekly.csv (weekly Brno hours for US orders) | At or above 400 h/week | Below 400 h/week but rising week on week | Below 400 h/week after month 1, which triggers escalation | Any week below 400 h/week, and before 2027-01-15 (2604 ship) |
| What US tariff applies to EU process equipment? | The US trade bulletin | Below 10% | 10% to 15% | 15% or more (currently 15.1%) | Tariff reaches 10% |
| Probability that US tariffs on EU goods end within 12 months? | Prediction market price, public | Below 40% | 40% to 70% | 70% or more | Above 70% |

## How to strengthen the move

- Lock Brno hours before any price-protection offer: backfill the two November fitter departures and set a dated recovery target to 400 h/week.
- Start price protection on the four open accounts now, not at month 3, so Tallgrass's 8-week offers are matched.
- Make the Harbor Ridge rebate conditional on written protection and joint price-lost selling, and remove double-counting of joint wins.
- Pay SEA hires and the accelerator on SEA bookings, so the EUR 3.5M SEA spend has internal pull.
- Use the SEA window now: supply written service-response terms and two named references before the Ho Chi Minh City rival matures.
- Put the 2604 Tampere fallback on a reversible trigger at 400 h/week rather than month 2.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 383,679,517 | -0.88M | -0.88M |
| After round 1 | 384,106,391 | +0.43M | -0.45M |
| After round 2 | 383,017,433 | -1.09M | -1.54M |
| After round 3 | 382,356,103 | -0.66M | -2.20M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +501,650 |
| 0 | vireon_move | `us_spend_eur_m` | -1,382,654 |
| 1 | harbor_ridge | `hr_effort_index` | +1,880,280 |
| 1 | harbor_ridge | `us_win_rate_pct` | +447,523 |
| 1 | us_competitor | `us_win_rate_pct` | -1,499,639 |
| 1 | sea_competitor | `sea_volume_change_pct` | -335,783 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -690,064 |
| 1 | sea_customers | `sea_volume_change_pct` | +323,030 |
| 1 | sales_org | `sales_effort_sea_index` | -400,114 |
| 1 | sales_org | `us_win_rate_pct` | +467,797 |
| 1 | operations | `brno_us_hours_week` | +233,843 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | harbor_ridge | `us_win_rate_pct` | +0 |
| 2 | us_competitor | `us_win_rate_pct` | -426,690 |
| 2 | sea_competitor | `sea_volume_change_pct` | -163,913 |
| 2 | us_customers | `us_volume_change_pct` | -510,796 |
| 2 | sales_org | `sales_effort_sea_index` | -196,918 |
| 2 | sales_org | `us_win_rate_pct` | +209,359 |
| 2 | operations | `brno_us_hours_week` | +0 |
| 3 | harbor_ridge | `us_win_rate_pct` | +0 |
| 3 | us_competitor | `us_win_rate_pct` | -707,731 |
| 3 | sea_competitor | `sea_volume_change_pct` | -142,897 |
| 3 | sales_org | `sales_effort_sea_index` | +189,298 |
| 3 | sales_org | `us_win_rate_pct` | +0 |
| | **Total** | | **-2,204,418** |

By actor: us_competitor -2.63M; us_customers -1.20M; vireon_move -0.88M; sea_competitor -0.64M; vireon +0.00M; operations +0.23M; sales_org +0.27M; sea_customers +0.32M; harbor_ridge +2.33M

Lever effects: 34 valid, 0 invalid (100.0% valid); control tried 0 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 0 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: none.

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,640,593; Southeast Asia EUR 1,268,447.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge accepts Vireon's US defense budget and commits sales effort to the four accounts asking for price protection (Juniper Reach Poultry, Brindlemoor Water, Juniper Reach Wastewater, Rushholt Produce) and to joint selling on price-lost deals. Starting December 2026, we lift selling effort and pair each at-risk quote with a Vireon price-protection offer. We also ask Vireon to tie the 3% growth rebate to the defense plan. (`spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-10-22-26`, `company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices and does not match any Vireon price-protection offer. From December 2026 to February 2027, our sales team targets Harbor Ridge price-led deals with 8-week lead-time quotes, prioritising the open separator accounts, and keeps the existing 8-week lead-time commitment. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-03-01-12`, `spearhead_market_comparison.csv#Price position against local competitors`)
- **Regional pump makers in Southeast Asia**: Within three months, I hold list prices at par and push distributor-led service-contract bundles in Jakarta and Ho Chi Minh City before Vireon's new Singapore and Jakarta sales hires ramp. I also lock in distributor renewals in the same cities. (`events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Southeast Asia quotas`, `spearhead_market_comparison.csv#Price position against local competitors`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: US purchasing and operations (Dec 2026 to Feb 2027): stop renewing service contracts at list price. Offer renewals only with a discount, and make Brindlemoor's price protection (in assembly, ship 2026-12-18) a written condition before its shipment. Hold Hazelwick's order terms open until the same protection is offered. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `us_separator_orders_open.csv#US-SEP-2603`, `us_separator_orders_open.csv#US-SEP-2608`)
- **Water utilities and food processors in Southeast Asia**: Over Dec 2026 to Feb 2027, our Singapore, Jakarta and Ho Chi Minh City procurement teams shortlist Vireon for upcoming dosing-pump and separator tenders, conditional on written local service-response commitments and two named SEA references. We hold Vireon out of any award until those terms are in writing. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_budget.csv#Application engineering for local water utilities`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold current policy: keep US duties on EU process equipment and pumps at 15% through Q1 2027, with no relief announced. Keep Singapore and Vietnam EU-made pump and separator tariffs at 0% under the trade agreements. Re-check the US trade bulletin in early January 2027 and again at the next 31-day cadence. (`instruments.csv#tariff-rate`, `decisions.csv#spearhead-southeast-asia`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `us_tariffs_end_probability_daily.csv#monthly`, `instruments.csv#tariffs-end-probability`)
- **Vireon's sales organisation (sales director and regional teams)**: From December 2026, the sales org shifts about 10% of senior selling time from Southeast Asia to joint US deals with Harbor Ridge on price-loss accounts, and prioritises the four open separator accounts for price-protection follow-up. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations keeps US separator assembly in Brno and restores Brno US assembly hours to at least 400 a week by month 1. We backfill the two November fitter departures through transfers and overtime, and prioritise US-SEP-2604 (780 planned hours, ship 2027-01-15). If 400 h/week is not reached by month 2, we escalate to revisit the Brno decision. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `assumptions.csv#brno-hours`, `instrument_readings.csv#brno-assembly-hours-4`)

*World update:* Vireon splits the EUR 6M spearhead budget: EUR 3.5M Southeast Asia, EUR 2.5M US defence. US margin is squeezed by 15% duty and price-protection demands, Brno hours sit below 400, and five discount-led service contracts have lapsed. SEA stays conditional on service and references.
- Chain us_customers -> harbor_ridge -> us_competitor: Price-protection demands push Harbor Ridge to pair quotes with Vireon offers, while Tallgrass holds list and attacks price-led deals with 8-week lead times. Vireon's price concession is met by a competitor lead-time response.
- Chain us_customers -> operations -> harbor_ridge: Brindlemoor makes price protection a written condition before its 2026-12-18 shipment. Brno hours below 400 threaten that shipment and the 780-hour US-SEP-2604, so Harbor Ridge's protection offers depend on fixing assembly.
- Chain sales_org -> sea_competitor -> sea_customers: The sales director moves about 10% of senior time from SEA to US deals. Local rivals lock distributors before Vireon's new hires ramp, so SEA customers hold Vireon out until service and reference terms are met.

*Surprise for next round:* Brno US assembly hours stay below 400 for a third straight week, and US-SEP-2603 slips past its 2026-12-18 ship date, which Brindlemoor cites as a reason to withdraw its price-protection condition. (plausible because: Hours fell to 376 with 10 fitters against 400 needed, and the tripwire still reads armed on the stale 410 reading.)

*Vireon responds:* Gated defence: price protection for the four open separator accounts from month 3, split unchanged, Brno recovery as the gate.. Change course if: Brno stays below 400 h/week by month 2 (escalate Brno decision), or lost-on-price share stays near 42.9% after Harbor Ridge joint selling, shifting to option 2.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge lifts selling effort on the four open separator accounts from December 2026 and pairs each at-risk quote with a Vireon price-protection offer. We join Vireon on price-lost deals. We also ask Vireon to tie the 3% growth rebate to the defence plan, and we hold price-led quotes until the protection is written. (`spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-10-22-26`, `company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices and does not match Vireon's price-protection offers. From month 3 (March 2027), our sales team targets Harbor Ridge price-led deals in the four open separator accounts, quoting 8-week lead times from our second US plant. We keep the existing 8-week commitment. (`us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-05-14-13`, `events_log.csv#2025-07-01-5`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: Hold list prices at par in Singapore, Jakarta and Ho Chi Minh City. Push distributor-led service-contract bundles in Jakarta and HCMC during Dec 2026 to Feb 2027, lock in distributor renewals in the same cities, and hold Vireon out of awards until written local service commitments and two named SEA references are provided. (`spearhead_market_comparison.csv#Price position against local competitors`, `incentive_plan_2027.csv#Southeast Asia new hires`, `events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: Dec 2026 to Feb 2027: keep renewing US service contracts only with a discount, and do not accept list-price renewals. Hold Hazelwick (US-SEP-2608) order terms open until Vireon offers written price protection. Rebid Brindlemoor (US-SEP-2603) volume to alternatives, including Tallgrass, if Vireon offers no protection. (`us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2603`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Over Dec 2026 to Feb 2027, our Singapore, Jakarta and Ho Chi Minh City procurement teams keep Vireon on the shortlist for upcoming dosing-pump and separator tenders. We hold Vireon out of any award until it provides written local service-response commitments and two named SEA references. Our existing +2% volume effect stays as set and is not raised. (`company_profile.csv#Southeast Asia`, `events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`, `assumptions.csv#sea-demand`, `spearhead_market_comparison.csv#Market growth for dosing pumps`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold current US duties at 15% on EU process equipment and pumps through Q1 2027, announce no relief, and re-check the US trade bulletin in early January 2027 and at each 31-day cadence. Keep Singapore and Vietnam EU-made pump and separator tariffs at 0%. (`tariff-rate`, `tariffs-end-probability`, `us_tariffs_end_probability_daily.csv#monthly`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-16-34`)
- **Vireon's sales organisation (sales director and regional teams)**: From month 3 the sales org moves senior selling time further from Southeast Asia to US deals run jointly with Harbor Ridge, prioritising the four open separator accounts. Price-led quotes are paired with the price-protection offer, and SEA tender follow-up drops to maintenance. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi) backfills the two November fitter departures by transfers and overtime to lift Brno US assembly hours back to at least 400 h/week by month 1. Operations prioritises US-SEP-2604 (780 planned hours, ship 2027-01-15). The Brno tripwire is escalated now, not at month 2, and a Tampere fallback for 2604 is prepared, reversible if hours stay below 400. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `assumptions.csv#brno-hours`, `meetings.csv#brno-capacity`)

*World update:* Vireon splits the EUR 6M budget: EUR 3.5M Southeast Asia, EUR 2.5M US defence. US margin falls from about 31% to 18% at 15% duty. Brno hours sit at 376, below the 400 tripwire. Five discount-led service contracts have lapsed. SEA volume stays conditional on written service terms and references.
- Chain us_competitor -> harbor_ridge -> us_customers: Tallgrass's 8-week lead times and list-price stance compete for price-led deals. Harbor Ridge holds quotes until protection is written, and customers hold open orders, so the defence depends on a gate that has not yet opened.
- Chain sales_org -> sea_customers -> sea_competitor: The 60% US bonus weighting and the 1.5x North America accelerator pull senior selling time from SEA. Hires earn nothing for six months, so SEA tenders lose follow-up while local makers lock in distributors and hold Vireon out until references arrive.
- Chain operations -> us_customers -> harbor_ridge: Brno assembly below 400 h/week delays US-SEP-2603 and 2604, so Brindlemoor withdraws its protection condition. Harbor Ridge then holds price-led quotes, and the defence loses its delivery proof point.
- Chain trade_policy -> us_customers -> harbor_ridge: With the 15% duty held, margin stays near 18%, so protection costs more and discounts keep lapsing renewals. The 3% growth rebate Harbor asks for is paid from the international budget, which links the rebate to the SEA split.

*Surprise for next round:* Hazelwick Municipal Water District (US-SEP-2608) asks Harbor Ridge to re-quote its 2027-02-26 order to Tallgrass's 8-week lead-time offer, citing no written price protection. (plausible because: Hazelwick's order terms are held open until protection is written, price protection starts only at month 3, and Tallgrass is already quoting 8-week lead times.)

*Vireon responds:* Stay the course on the 3.5/2.5 split, with gated price protection for the four open separator accounts from month 3 and Brno hours as the gate.. Change course if: Brno US hours stay below 400 for a second week (brno_assembly_hours_weekly.csv), or Hazelwick is lost to Tallgrass, or SEA references are not delivered by Feb 2027; then cut US protection or revisit Brno.

### Round 3
- **Harbor Ridge (US distributor)**: From month 6, Harbor Ridge keeps selling effort at 110 on the four open separator accounts, pairs every at-risk quote with Vireon's written price-protection offer, and joins Vireon on price-lost deals. Price-led quotes, including Hazelwick re-quotes, are held until protection is in writing. (`spearhead_market_comparison.csv#Lost deals with price as the reason`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices and bids 8-week lead-time quotes from its second US plant against the four open separator accounts, including Hazelwick (US-SEP-2608, re-quote to 8-week offer) and Brindlemoor (US-SEP-2603, rebid). Quoting starts now and runs to Feb 2027, with no price-protection match. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: Singapore, Jakarta and HCMC teams hold list prices at par and push distributor-led service-contract bundles in Jakarta and HCMC through Dec 2026 to Feb 2027. They lock in distributor renewals in the same cities and hold Vireon out of awards until written local service commitments and two named SEA references are provided. (`incentive_plan_2027.csv#Southeast Asia new hires`, `decisions.csv#spearhead-southeast-asia`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `events_log.csv#2026-02-01-11`, `dosing_pump_market_annual.csv#2024-0`)
- **Vireon's US customers (water utilities, food processors)**: Dec 2026 to Feb 2027: our US purchasing and operations teams keep the Hazelwick (US-SEP-2608) order terms open and re-quote it to Tallgrass's 8-week offer unless Vireon provides written price protection. We renew service contracts only with a discount, never at list. Brindlemoor (US-SEP-2603) is rebid to alternatives if protection is withdrawn. (`us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2603`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`)
- **Water utilities and food processors in Southeast Asia**: Over Dec 2026 to Feb 2027, our Singapore, Jakarta and HCMC procurement teams keep Vireon on the shortlist for dosing-pump and separator tenders. We hold Vireon out of any award until it provides written local service-response commitments and two named SEA references. Our existing +2% volume effect stays as set and is not raised. (`company_profile.csv#Southeast Asia`, `events_log.csv#2026-02-01-11`, `spearhead_budget.csv#Application engineering for local water utilities`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold the US duty on EU process equipment and pumps at 15% through Q1 2027, announce no relief, and keep Singapore and Vietnam EU-made pump and separator tariffs at 0%. Re-check the US trade bulletin in early January 2027 and at each 31-day cadence. (`instruments.csv#tariff-rate`, `instruments.csv#tariffs-end-probability`, `us_tariffs_end_probability_daily.csv#monthly`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-16-34`)
- **Vireon's sales organisation (sales director and regional teams)**: Over months 6-8, the sales org moves a further 10% of senior selling time from Southeast Asia to joint US price-loss deals with Harbor Ridge, prioritising the four open separator accounts. SEA tender follow-up stays at maintenance, and SEA hires are staffed without new-market accelerator quotas. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi) keeps Brno as the US separator site and escalates the tripwire now. Backfill the two November fitter departures by transfers and overtime, targeting 400 h/week by month 1. Prepare a reversible Tampere fallback for US-SEP-2604 (780 h, ship 2027-01-15), triggered if Brno stays below 400 h/week. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `assumptions.csv#brno-hours`, `meetings.csv#brno-capacity`)

*World update:* Vireon's EUR 3.5M SEA / EUR 2.5M US split holds. US separator margin falls from 31.0% to 18.0% at 15% duty. Brno reads 376 h/week against the 400 tripwire. Price protection is gated to month 3, and Hazelwick and Brindlemoor are open to rebid.
- Chain operations -> us_customers -> us_competitor -> harbor_ridge: Brno hours at 376 keep the price-protection gate unmet. Hazelwick and Brindlemoor stay open to rebid, Tallgrass quotes 8-week offers into them, and Harbor Ridge holds price-led quotes.
- Chain sales_org -> sea_customers -> sea_competitor: The 60% US bonus weight and the US-only accelerator move senior time to US deals. SEA tender follow-up drops, customers hold awards, and local makers lock distributors, so SEA volume slips.
- Chain trade_policy -> us_customers -> harbor_ridge -> harbor_ridge: Held 15% duty keeps US margin near 18%. Customers push for price protection and Harbor Ridge pairs quotes with protection, while its 3% rebate depends on US growth that has been negative.

*Vireon responds:* Stay the course on the EUR 3.5M SEA / EUR 2.5M US split, with gated price protection from month 3 and Brno at 400 h/week as the gate.. Change course if: Brno stays below 400 h/week at month 2 or Hazelwick and Brindlemoor are lost on price; then revisit the split toward Option 3.
