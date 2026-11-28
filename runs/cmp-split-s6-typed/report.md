# Counterplay debrief: Split the 2027 spearhead budget: EUR 3.5M Southeast Asia, EUR 2.5M defending the US

Run `cmp-split-s6-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 6.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** Brno US assembly hours are below the 400 h/week assumption and the tripwire has fired. Recovery relies on overtime and backfill, and the 376 h reading is the latest weekly figure. US defence spend depends on this capacity.  
  Actors: operations, us_customers. Data: `brno_assembly_hours_weekly.csv#since-2026-09`, `assumptions.csv#brno-hours`, `decisions.csv#brno-assembly`, `LEDGER:brno`
- ** [weakness, high, round 1]** Price protection on the four accounts keeps list value but moves duty risk onto Vireon. The 15% duty cuts separator margin sharply versus 5%, so the defence budget protects margin rather than buying free volume.  
  Actors: harbor_ridge, us_customers. Data: `us_separator_orders_open.csv#US-SEP-2603`, `us_separator_orders_open.csv#US-SEP-2604`, `LEDGER:us_separators_at_5pct`, `LEDGER:us_separators_at_15pct`
- ** [opportunity, high, round 1]** Five lapsed US service contracts each followed a discount request. Holding renewals at list price is worth more than the open separator gains the defence budget buys.  
  Actors: us_customers, harbor_ridge. Data: `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `LEDGER:service_renewals`
- ** [weakness, high, round 2]** The SEA EUR 3.5M has no named Singapore, Jakarta or Ho Chi Minh City partners, while the RFI closes at end-February. Without partners by then, the spend cannot win 2027 shortlists, and a regional maker already has an HCMC centre.  
  Actors: sea_customers, sea_competitor, sales_org. Data: `spearhead_budget.csv#Application engineering for local water utilities`, `events_log.csv#2026-02-01-11`
- ** [interaction, high, round 1]** Sales pay is 60% on US bookings, SEA quotas are flat with no accelerator, and new SEA hires earn nothing for six months. SEA effort cut is structural, so the SEA budget can be spent without selling effort moving.  
  Actors: sales_org, sea_customers. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#New-market accelerator`
- ** [opportunity, medium, round 2]** Lost-on-price deals are a large share of US losses, so joint selling with Harbor Ridge on those bids is the lever to watch. The stake is the margin gap between 5% and 15% duty.  
  Actors: trade_policy, harbor_ridge. Data: `spearhead_market_comparison.csv#Lost deals with price as the reason`, `LEDGER:lost_on_price_share_pct_monthly`
- ** [interaction, medium, round 2]** Harbor Ridge's commission on list value aligns its incentive with Vireon's price protection, but only if Vireon does not discount. Any discount breaks that alignment.  
  Actors: harbor_ridge, us_customers. Data: `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`
- ** [opportunity, medium, round 3]** EU-made pumps carry 0% duty in Singapore and Vietnam but 15% in the US. SEA is at price parity, while the US carries a 12% surcharge, which is the main US price gap.  
  Actors: trade_policy, sea_competitor. Data: `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Price position against local competitors`
- ** [weakness, medium, round 3]** The decision record still shows the Brno tripwire as armed at 410 hours, but current data shows 376 and the tripwire has fired. Governance is stale and the defence decision is not being reviewed on current data.  
  Actors: operations. Data: `decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`
- ** [weakness, medium, round 2]** The US tariff stays at the 15% level and no relief is expected. Tariffs-ending probability is below the holding threshold, so margin protection rests on price and delivery, not policy.  
  Actors: trade_policy. Data: `instruments.csv#tariff-rate`, `instruments.csv#tariffs-end-probability`, `us_tariffs_end_probability_daily.csv#monthly`, `LEDGER:tariffs_end_probability_pct`
- ** [interaction, medium, round 3]** Harbor Ridge's 3% rebate is paid from the international growth budget while US volume is falling and no rebate has been paid. It buys little retention.  
  Actors: harbor_ridge, sales_org. Data: `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`

## Decision points

- **Release US defence spend only in step with Brno hours recovering; hold the EUR 1.5M US line otherwise** by Each weekly Brno review from 2026-11-30, on signal: Brno US assembly hours at or above 400 for consecutive weeks
- **Confirm or refuse price protection on the four open separator accounts** by Before the February 2027 deadline set by the US customers, on signal: Brno hours recovered and Harbor Ridge holding all four at list without discount
- **Contract named Singapore, Jakarta and Ho Chi Minh City distributor/service partners and application engineering** by Before the end-February 2027 RFI close, on signal: SEA buyers' RFI shortlist conditions still in force and no partners named
- **Realign SEA sales incentives or accept that the SEA budget buys no selling effort** by Before the end-February 2027 RFI close, on signal: SEA effort held at about 85 with flat quotas and no accelerator
- **Correct the Brno tripwire record and re-arm it on current data** by Next weekly Brno hours review, on signal: Decision record still shows armed at 410 while data shows 376

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| Is Brno US assembly at or above the 400 h/week assumption? | brno_assembly_hours_weekly.csv#since-2026-09 and instrument_readings.csv#brno-assembly-hours-4 | At least 400 hours a week | Below 400 hours in any week | Below 376 hours for two weeks running | Below 400 in any weekly reading |
| Are Singapore, Jakarta and Ho Chi Minh City partners named before the RFI close? | events_log.csv#2026-02-01-11 and spearhead_budget.csv#Application engineering for local water utilities | All three cities have named partners with application engineering | Partners named in some but not all cities | No partners named by the end-February RFI close | The RFI shortlist conditions are restated or a regional rival signs local coverage |
| Is the share of US deals lost on price falling? | spearhead_market_comparison.csv#Lost deals with price as the reason and LEDGER:lost_on_price_share_pct_monthly | Share falls from the current band | Share stays in the current band | Share rises further | Monthly Harbor Ridge pipeline review shows a change in the price-loss share |
| Is the probability that US tariffs on EU goods end within 12 months still below the holding threshold? | instruments.csv#tariffs-end-probability | Below 40 | 40 to 70 | 70 or more | Above 70% (proposal) |
| Does the US tariff on EU process equipment remain above the holding level? | instruments.csv#tariff-rate and the US trade bulletin | Below 10 | 10 to 15 | 15 or more | Tariff reaches 10% |

## How to strengthen the move

- Make US price protection conditional on Brno hours, and tell the four accounts so in writing before February 2027.
- Name Singapore, Jakarta and Ho Chi Minh City partners now and contract the EUR 1.5M distributor line and EUR 0.8M engineering line first.
- Hold list price on the five lapsed service renewals; do not trade them for open separator gains.
- Re-arm the Brno tripwire on current data and make the weekly review the gate for releasing US spend.
- Add a new-market accelerator and SEA first-six-month commission so the SEA budget comes with selling effort.
- Keep Juniper Reach Wastewater first in the Brno queue and watch the 2027-01-15 ship date weekly.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 383,679,517 | -0.88M | -0.88M |
| After round 1 | 381,616,806 | -2.06M | -2.94M |
| After round 2 | 381,622,225 | +0.01M | -2.94M |
| After round 3 | 381,293,123 | -0.33M | -3.27M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +501,650 |
| 0 | vireon_move | `us_spend_eur_m` | -1,382,654 |
| 1 | harbor_ridge | `hr_effort_index` | +1,760,698 |
| 1 | harbor_ridge | `us_win_rate_pct` | +447,523 |
| 1 | us_competitor | `us_win_rate_pct` | -1,403,390 |
| 1 | sea_competitor | `sea_volume_change_pct` | -357,168 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -690,064 |
| 1 | us_customers | `us_volume_change_pct` | -867,446 |
| 1 | sea_customers | `sea_volume_change_pct` | +242,272 |
| 1 | sales_org | `sales_effort_sea_index` | -597,146 |
| 1 | sales_org | `sea_volume_change_pct` | -719,417 |
| 1 | operations | `brno_us_hours_week` | +121,426 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | harbor_ridge | `hr_effort_index` | +14,724 |
| 2 | harbor_ridge | `us_win_rate_pct` | +0 |
| 2 | us_competitor | `us_win_rate_pct` | -415,675 |
| 2 | sea_competitor | `sea_volume_change_pct` | -161,924 |
| 2 | sea_customers | `sea_volume_change_pct` | -395,302 |
| 2 | sales_org | `us_win_rate_pct` | +623,512 |
| 2 | operations | `brno_us_hours_week` | +72,559 |
| 2 | vireon | `us_spend_eur_m` | +673,827 |
| 2 | vireon | `sea_spend_eur_m` | -406,303 |
| 3 | harbor_ridge | `hr_effort_index` | +0 |
| 3 | us_competitor | `us_win_rate_pct` | +0 |
| 3 | sea_competitor | `sea_volume_change_pct` | -298,701 |
| 3 | us_customers | `us_volume_change_pct` | +0 |
| 3 | us_customers | `us_service_renewal_rate_pct` | +98,334 |
| 3 | sea_customers | `sea_volume_change_pct` | -298,701 |
| 3 | sales_org | `us_win_rate_pct` | +169,966 |
| 3 | operations | `brno_us_hours_week` | +0 |
| | **Total** | | **-3,267,398** |

By actor: us_competitor -1.82M; us_customers -1.46M; vireon_move -0.88M; sea_competitor -0.82M; sales_org -0.52M; sea_customers -0.45M; operations +0.19M; vireon +0.27M; harbor_ridge +2.22M

Lever effects: 36 valid, 0 invalid (100.0% valid); control tried 0 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 0 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: `hr_effort_index` at [89.9, 110.1] (as US volume (hr_effort_index scales US volume 1:1): harbor_ridge_monthly.csv, 10.1 points).

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,653,042; Southeast Asia EUR 1,225,314.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: By 2026-12-15, Harbor Ridge offers Vireon a joint plan: price protection for the four accounts (Juniper Reach Poultry, Brindlemoor Water, Juniper Reach Wastewater, Rushholt Produce) with list price kept, plus a joint-selling squad for the price-lost pipeline. Harbor Ridge sets selling effort up in Q1 2027 and keeps commission on list value. (`harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `company_profile.csv#Harbor Ridge commercial model`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices flat through Q1 2027 and makes direct offers to the four open separator accounts asking for price protection, leading with 8-week lead times. Sales leads contact each account in December 2026 and January 2027. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `assumptions.csv#us-tariffs-stay-high`)
- **Regional pump makers in Southeast Asia**: Over Dec 2026 to Feb 2027, hold SEA list prices at par, lock multi-year distributor renewals in Singapore and Jakarta, and extend service-contract terms for existing utility accounts. Do not cut price. (`events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia new hires`, `dosing_pump_market_annual.csv#2024-0`)
- **Vireon's US customers (water utilities, food processors)**: Procurement holds the five service contracts that lapsed after discount requests (SC-US-001, -066, -067, -073, -036) off list-price renewal until Vireon confirms price protection. We defer the scheduled Hazelwick order (US-SEP-2608) from Feb 2027 pending the same answer. Brindlemoor (US-SEP-2603) stays in assembly. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2603`)
- **Water utilities and food processors in Southeast Asia**: As SEA water utility and food processing buyers, we will shortlist Vireon for 2027 tenders only if it names a local distributor or service partner in Singapore, Jakarta and Ho Chi Minh City, with application engineering support, before our Q1 2027 RFI cycle closes (by end-February 2027). (`spearhead_budget.csv#Application engineering for local water utilities`, `events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Market growth for dosing pumps`)
- **Trade policy and regulators (US, EU, ASEAN)**: No change to US duties or SEA trade-agreement rates in Dec 2026 to Feb 2027. I keep the 15% US duty on EU process equipment and pumps and the 0% Singapore and Vietnam rates under existing agreements, and I publish no new tariff measures in this window. (`decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `instruments.csv#tariff-rate`, `us_tariffs_end_probability_daily.csv#monthly`)
- **Vireon's sales organisation (sales director and regional teams)**: Over the next three months, the sales org shifts selling time from Southeast Asia to US deals: Singapore and Jakarta reps prioritise existing SEA accounts and stop new-logo prospecting, while US pipeline reviews with Harbor Ridge focus on the four open separator accounts and price-loss deals. SEA effort is cut to about 85 of normal. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `decisions.csv#spearhead-southeast-asia`, `company_profile.csv#Spearhead market budget 2027`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations restores Brno US assembly to at least 400 hours a week by December 2026: Aino Niemi approves overtime for the 10 remaining fitters and starts backfill hiring for the two November leavers, with the Juniper Reach order (US-SEP-2604) first in the queue. Review weekly from 2026-11-30. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `assumptions.csv#brno-hours`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`)

*World update:* Vireon splits the EUR 6M budget: EUR 3.5M Southeast Asia, EUR 2.5M US defence via Harbor Ridge. US separator margin is 31.0% at 5% duty and 18.0% at 15%. Brno US hours (376) have breached the 400 tripwire. Tallgrass targets the four price-protection accounts, SEA selling effort drops about 15%, and Hazelwick is deferred.
- Chain harbor_ridge -> us_customers -> us_competitor: Price protection makes the four accounts a live defence target. Customers hold renewals and Hazelwick pending the answer, while Tallgrass offers flat prices and 8-week lead times to the same accounts.
- Chain sales_org -> sea_competitor -> sea_customers: The 60% US-bookings bonus moves selling time from SEA to US. SEA rivals lock distributors while the regional maker holds HCMC service, so SEA volume falls before the new hires earn commission.
- Chain operations -> harbor_ridge -> us_customers: Brno overtime and backfill must restore 400 h/week so Juniper (780 h, ship 2027-01-15) lands on time. A late ship would undercut Harbor Ridge's price-protection pitch to the same accounts.
- Chain trade_policy -> us_competitor -> harbor_ridge: The unchanged 15% EU duty keeps Vireon's US price about 12% above local makers. Tallgrass's flat-price pressure therefore persists for the whole Harbor Ridge defence window.

*Surprise for next round:* Two more Brno separator fitters leave in December. Hours fall below 350 and Juniper Reach Wastewater (US-SEP-2604) slips past its 2027-01-15 ship date, and Juniper's price-protection request goes to Tallgrass. (plausible because: Fitters have fallen from 12 to 10 since September and two left in November. Hours are already at 376, and backfill is only starting.)

*Vireon responds:* Keep the EUR 3.5M/2.5M split. Offer price protection to the four open separator accounts from month 3, with list price kept. Release US spend only as Brno hours recover.. Change course if: Brno hours stay below 400 after the 2026-11-30 weekly review and backfill fails to lift them, or the tariff-end probability (27%) falls further, shifting the case toward option 3.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge commits a joint-selling squad to the price-lost separator pipeline from Q1 2027 and keeps its list-price commission model. It holds the four price-protection accounts at list and does not discount. (`company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices flat through Q1 2027 and keeps its 8-week lead-time offer. In December 2026 and January 2027, sales leads target Juniper Reach Wastewater, Brindlemoor Water, Juniper Reach Poultry and Rushholt Produce, plus the price-lost pipeline. We do not cut list price. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Regional pump makers in Southeast Asia**: Hold SEA list prices at par and do not cut. Lock multi-year distributor renewals in Singapore and Jakarta, extend service-contract terms for existing utility accounts, and name a Ho Chi Minh City service partner before the Q1 2027 RFI cycle closes in late February. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `dosing_pump_market_annual.csv#2024-0`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: Procurement keeps the five lapsed service contracts (SC-US-001, -066, -067, -073, -036) off list-price renewal and keeps Hazelwick (US-SEP-2608) deferred from Feb 2027. Brindlemoor (US-SEP-2603) stays in assembly. We tell Harbor Ridge and Vireon sales that we will move open orders to Tallgrass unless price protection is confirmed before February 2027. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2603`)
- **Water utilities and food processors in Southeast Asia**: We, the SEA buyers, will shortlist Vireon for 2027 tenders only if it names a local distributor or service partner in Singapore, Jakarta and Ho Chi Minh City, with application engineering support, before our Q1 2027 RFI closes at end-February 2027. Without that, we shortlist regional pump makers that already have local coverage. (`spearhead_budget.csv#Application engineering for local water utilities`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Trade policy and regulators (US, EU, ASEAN)**: No change: I keep the 15% US duty on EU process equipment and pumps, keep the 0% Singapore and Vietnam rates, and publish no new US tariff measures from Dec 2026 to Feb 2027. (`instruments.csv#tariff-rate`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `us_tariffs_end_probability_daily.csv#monthly`, `instruments.csv#tariffs-end-probability`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org keeps SEA at about 85 effort and holds new-logo prospecting paused. From month 3, US reps and Harbor Ridge run joint pipeline reviews on the four open separator accounts and price-loss deals, with a joint-selling squad on those bids. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations restores Brno US assembly hours: Aino Niemi keeps overtime for the 10 remaining fitters and starts backfill hiring for the four Brno fitters lost in November and December. Juniper Reach Wastewater (US-SEP-2604) stays first in the queue. Weekly review from 2026-11-30. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `assumptions.csv#brno-hours`)

*World update:* Vireon splits the EUR 6M budget: EUR 3.5M Southeast Asia, EUR 2.5M US defence via Harbor Ridge. US separator margin is 31.0% at 5% duty and 18.0% at 15%. Brno US hours (376) have breached the 400 tripwire. Tallgrass targets the four price-protection accounts, SEA selling effort drops about 15%, and Hazelwick is deferred.
- Chain operations -> us_customers -> us_competitor -> harbor_ridge: Brno hours below 400 put the Juniper Reach ship date at risk. Customers already threaten to move open orders to Tallgrass, which offers flat list and 8-week lead times. Harbor Ridge's price protection only holds if delivery holds.
- Chain sales_org -> sea_customers -> sea_competitor: Sales shifts time to the US and pauses SEA new-logo prospecting. SEA buyers will shortlist only firms that name local partners before the end-February RFI close. Competitors lock distributors meanwhile, so the SEA budget may arrive too late.
- Chain trade_policy -> us_competitor -> us_customers: The 15% US duty holds, keeping EU-made pumps priced above local makers. Price drives the largest loss share, and price-protection demands from customers and Tallgrass's direct offers follow.
- Chain sales_org -> harbor_ridge -> us_customers: Joint selling on price-lost deals and the list-price commission model align Harbor Ridge with Vireon. Renewals of the five lapsed contracts stay off list until price protection is confirmed.

*Surprise for next round:* Hazelwick Municipal Water District (US-SEP-2608) moves its EUR 674k list order to Tallgrass in February 2027 after price protection is not confirmed before the deadline. (plausible because: Procurement says it will move open orders to Tallgrass unless price protection is confirmed before February 2027, and Hazelwick has not asked for protection and is deferred.)

*Vireon responds:* Move EUR 1.0M from US to SEA (US 1.5M, SEA 4.5M). Keep price protection on the four accounts only as Brno hours allow. Fund SEA partners before the late-February RFI close.. Change course if: Brno US hours hold at or above 400 for consecutive weeks, or tariff end probability moves to 5% or below, then restore US spend and extend price protection.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge raises its selling effort on Vireon separators to about 125 from month 6. The extra effort goes to the four price-protection accounts and the price-lost pipeline, with the joint-selling squad on those bids. Harbor Ridge holds all four accounts at list and does not discount. (`company_profile.csv#Harbor Ridge commercial model`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-10-22-26`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices flat through Q1 2027 and keeps the 8-week lead-time offer. Sales leads target the remaining open separator accounts (Juniper Reach Wastewater, Brindlemoor, Juniper Reach Poultry, Rushholt) and Vireon's price-lost pipeline in Dec 2026 to Feb 2027. We add a second pass on open Vireon-quoted bids once Brno hours stay below 400. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `decisions.csv#spearhead-southeast-asia`)
- **Regional pump makers in Southeast Asia**: Hold SEA list prices at par and do not cut. Before the late-February 2027 RFI close, lock multi-year distributor renewals in Singapore and Jakarta, extend service-contract terms for existing utility accounts, and name a Ho Chi Minh City service partner with application engineering support to buyers. (`decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-16-34`, `incentive_plan_2027.csv#Southeast Asia quotas`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-02-01-11`, `dosing_pump_market_annual.csv#2024-0`)
- **Vireon's US customers (water utilities, food processors)**: Procurement keeps the five lapsed service contracts off list-price renewal and moves open US separator orders not yet in assembly to Tallgrass from month 6 unless Vireon confirms price protection in writing. Brindlemoor (US-SEP-2603) stays in assembly. (`us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2603`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`)
- **Water utilities and food processors in Southeast Asia**: Our Q1 2027 RFI shortlist excludes Vireon unless it names local distributor or service partners in Singapore, Jakarta and Ho Chi Minh City, with application engineering, before the end-February 2027 close. Until then we shortlist regional pump makers with local coverage and move tender volume to them. (`events_log.csv#2026-02-01-11`, `spearhead_budget.csv#Application engineering for local water utilities`, `company_profile.csv#Southeast Asia`, `assumptions.csv#sea-demand`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold the 15% US duty on EU process equipment and pumps, keep the 0% Singapore and Vietnam rates, and publish no new US tariff measures in the next three months. No lever change. (`instruments.csv#tariff-rate`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariffs-end-probability`, `us_tariffs_end_probability_daily.csv#monthly`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org keeps SEA effort at about 85 and new-logo prospecting paused. Remaining selling time moves to joint US pipeline reviews with Harbor Ridge from month 3, prioritising Brindlemoor, Juniper Reach Wastewater and the price-lost deals. No list-price cuts; price protection only as Brno hours allow. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations keeps overtime for the 10 remaining Brno fitters and starts backfill hiring for the four fitters lost in November and December. Juniper Reach Wastewater (US-SEP-2604) stays first in the queue. Weekly Brno hours review runs from 2026-11-30, with the 400-hour tripwire enforced. (`brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `assumptions.csv#brno-hours`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `instrument_readings.csv#brno-assembly-hours-4`)

*World update:* Vireon splits the EUR 6M budget: EUR 3.5M SEA, EUR 2.5M US defence via Harbor Ridge. US separator margin is 31.0% at 5% duty and 18.0% at 15%. Brno US hours (376) breach the 400 tripwire. Hazelwick (US-SEP-2608) has already moved to Tallgrass.
- Chain operations -> us_customers -> us_competitor: Brno hours stay below 400, so Vireon can offer price protection only conditionally. Procurement threatens open orders and holds lapsed contracts, and Tallgrass adds a second pass on open bids.
- Chain us_competitor -> harbor_ridge -> sales_org: Tallgrass holds list and leads on lead time, taking price-lost deals (40-45% of losses). Harbor Ridge raises effort to hold list, and the sales org shifts time to joint reviews, partly offsetting the loss.
- Chain sales_org -> sea_customers -> sea_competitor: The 60% US bonus weighting and no SEA accelerator keep SEA effort at about 85 and new-logo prospecting paused. Buyers exclude Vireon without local partners by end-February, and regional makers with local coverage gain.

*Vireon responds:* Stay the course: SEA 4.5 / US 1.5, no lever changes now.. Change course if: Brno hours are at least 400 for 4 consecutive weeks: move EUR 1.0M to the US (option 2). Or the SEA RFI closes without a shortlist.
