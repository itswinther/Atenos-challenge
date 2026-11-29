# Proven Play debrief: Stage the 2027 spearhead budget: EUR 2.5M to Southeast Asia now, EUR 3.5M held to a February 2027 checkpoint

Run `cmp-staged-s6-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 6.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** The routing rule sends the held pool to SEA by default, but SEA buyers defer tenders about a quarter and keep Vireon off shortlists without local service references and a named partner. The EUR 2.5M push may land on closed shortlists.  
  Actors: sea_customers, sea_competitor. Data: `events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `company_profile.csv#Southeast Asia`
- **F2 [interaction, high, round 1]** Sales bonus is weighted 60% on US bookings through Harbor Ridge, while SEA quotas are flat with no accelerator. Pay pulls selling time to the US, undercutting the SEA spend the move assumes.  
  Actors: sales_org, sea_customers. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`
- **F3 [weakness, high, round 1]** Price protection recovers part of the US margin gap but commits margin at 15% duty, where US separator margin is 18.0% against 31.0% at 5%. Juniper Reach falls from 31.3% to 18.4%, Hazelwick from 31.6% to 18.6%. Protection costs are not in the facts.  
  Actors: us_customers, harbor_ridge, vireon. Data: `us_separator_orders_open.csv#US-SEP-2604`, `us_separator_orders_open.csv#US-SEP-2608`, `world_update#2026-11-23`, `events_log.csv#2026-10-22-26`, `LEDGER:us_separators_at_15pct`
- **F4 [interaction, high, round 1]** Harbor Ridge conditions its extra effort on a written ring-fence and price protection, and neither has arrived. No trigger fires, so the held pool routes to SEA anyway, sending money away from a channel that is withholding effort.  
  Actors: harbor_ridge, vireon. Data: `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariffs-end-probability`, `LEDGER:tariffs_end_probability_pct`
- **F5 [weakness, medium, round 1]** The Brno tripwire fired: US assembly is at 376 hours/week against a 400 trigger. The October reading of 410 was recorded as holding, so the instrument status is stale. Restoring hours depends on the fitter backfill landing by 2026-12-04.  
  Actors: operations. Data: `instrument_readings.csv#brno-assembly-hours-4`, `decisions.csv#brno-assembly`, `world_update#2026-11-23`, `LEDGER:brno`, `LEDGER:instrument_drift`
- **F6 [weakness, medium, round 1]** Tripwire values disagree across sources. The move uses a 6% duty trigger, decisions use 5%, and tariff-end is cited at 31% against a current 27%. Lost-on-price is cited at 30% in October against 42.9% now. Fix before the checkpoint.  
  Actors: trade_policy, vireon. Data: `decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `instruments.csv#tariffs-end-probability`, `LEDGER:instrument_drift`, `LEDGER:tariffs_end_probability_pct`, `LEDGER:lost_on_price_share_pct_monthly`
- **F7 [interaction, medium, round 2]** Tallgrass's win-rate loss and the sales org's win-rate gain cancel, so the US win rate stays flat. Price protection and lead time, not sales effort, decide outcomes. Price is the top loss reason in the joint pipeline.  
  Actors: us_competitor, sales_org. Data: `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `spearhead_market_comparison.csv#Price position against local competitors`
- **F8 [weakness, medium, round 1]** Surprise risk: Juniper Reach (ship 2027-01-15) may lapse after its price-protection refusal, and Hazelwick (ship 2027-02-26) may hold release past the checkpoint. Both sit on accounts already in dispute.  
  Actors: us_customers, harbor_ridge. Data: `us_separator_orders_open.csv#US-SEP-2604`, `us_separator_orders_open.csv#US-SEP-2608`, `events_log.csv#2026-10-22-26`
- **F9 [opportunity, medium, round 2]** Opportunity: documenting local SEA service references and a named partner before month 3 answers the buyer shortlist rule. Application engineering is the cheapest first step to counter the rival's Ho Chi Minh City service centre.  
  Actors: sea_customers, sea_competitor. Data: `events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`
- **F10 [interaction, low, round 2]** The 3% Harbor Ridge rebate is paid from the international growth budget. Round 2 says it draws on the spearhead pool; round 3 says it does not. US volume growth is negative in most recent months, so the rebate is unlikely to pay. The conflict is unresolved.  
  Actors: harbor_ridge. Data: `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`

## Decision points

- **Grant or refuse price protection on Juniper Reach (US-SEP-2604), Hazelwick (US-SEP-2608) and Mistlewick (US-SEP-2609), with the duty step-up priced in.** by Before the 2027-01-15 ship date for US-SEP-2604, on signal: Written price-protection requests from US purchasing and the margin at 15% duty (18.0% group, 18.4% for US-SEP-2604)
- **Ring-fence US funding in the held pool, or release the held pool to SEA on the current rule.** by Leadership checkpoint, end of February 2027, on signal: Harbor Ridge's written ring-fence request and whether any routing trigger fires
- **Confirm the Brno fitter backfill and overtime that restore US assembly hours.** by 2026-12-04, on signal: Weekly Brno US assembly hours against the 400 trigger
- **Fund SEA application engineering and document local service references and a named partner before shortlists close.** by Within 3 months of the move, on signal: Documented local references and named partner accepted by Singapore, Jakarta and Ho Chi Minh City procurement
- **Fix one set of tripwire thresholds and current readings before the checkpoint.** by Before the end-February 2027 checkpoint, on signal: Mismatch between the move, decisions.csv and the instrument readings

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| Effective US duty rate on EU dosing-pump imports (the move's trigger and decisions.csv trigger differ). | The US trade bulletin, every 31 days | Below 10 | 10 to 15 | 15 or more | Tariff reaches 10% |
| Probability that US tariffs on EU goods end within 12 months. | Prediction market price, public, daily | Below 40 | 40 to 70 | 70 or more | Above 70% (proposal) |
| Share of lost US deals lost on price (move trigger: below 25 routes funds to US). | Joint US pipeline with Harbor Ridge | 25 or more (no US trigger; SEA routing stands) | Not set in facts; assumption needed | Below 25 (US trigger fires) | Each pipeline review before the checkpoint |
| Brno US separator assembly hours per week. | Brno weekly hours (brno_assembly_hours_weekly.csv) | 400 or more per week | Not set in facts; assumption needed | Below 400 per week | 2026-12-04 backfill date |
| Harbor Ridge written ring-fence of US funding in the held pool. | Harbor Ridge correspondence to Vireon sales director | Written ring-fence received before checkpoint | Verbal or conditional request only | No written ring-fence by checkpoint | End-February 2027 checkpoint |

## How to strengthen the move

- Make the routing rule check the US channel condition, so funds do not go to SEA while Harbor Ridge effort is withheld.
- Price the duty step-up into any price-protection grant, and show the margin cost per account before granting it.
- Start the SEA application-engineering line first to document local service references and a named partner before the shortlist deferral ends.
- Add a SEA new-market accelerator to the sales bonus so selling time follows the spearhead split.
- Correct the Brno instrument reading and the tariff and lost-on-price thresholds in decisions.csv before the checkpoint.
- Set a written deadline for Juniper Reach and Hazelwick release, so the 2027 ship dates are not lost to dispute.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 384,918,843 | +0.36M | +0.36M |
| After round 1 | 383,821,835 | -1.10M | -0.74M |
| After round 2 | 381,931,658 | -1.89M | -2.63M |
| After round 3 | 381,301,326 | -0.63M | -3.26M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +358,322 |
| 1 | harbor_ridge | `hr_effort_index` | +1,799,002 |
| 1 | us_competitor | `us_win_rate_pct` | -951,737 |
| 1 | sea_competitor | `sea_volume_change_pct` | -469,572 |
| 1 | us_customers | `us_volume_change_pct` | -464,494 |
| 1 | sea_customers | `sea_volume_change_pct` | -872,117 |
| 1 | sales_org | `sales_effort_sea_index` | -263,015 |
| 1 | operations | `brno_us_hours_week` | +124,925 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | harbor_ridge | `hr_effort_index` | +14,507 |
| 2 | us_competitor | `us_win_rate_pct` | -409,540 |
| 2 | sea_competitor | `sea_volume_change_pct` | -307,364 |
| 2 | us_customers | `us_volume_change_pct` | +0 |
| 2 | us_customers | `us_service_renewal_rate_pct` | -132,837 |
| 2 | sea_customers | `sea_volume_change_pct` | -499,284 |
| 2 | sales_org | `sales_effort_sea_index` | -123,269 |
| 2 | sales_org | `us_win_rate_pct` | +1,209,367 |
| 2 | vireon | `sea_spend_eur_m` | -1,641,756 |
| 2 | vireon | `us_price_protection_accounts` | +0 |
| 3 | harbor_ridge | `hr_effort_index` | +0 |
| 3 | us_competitor | `us_win_rate_pct` | -333,148 |
| 3 | sea_competitor | `sea_volume_change_pct` | +0 |
| 3 | us_customers | `us_volume_change_pct` | +273,352 |
| 3 | us_customers | `us_service_renewal_rate_pct` | +122,918 |
| 3 | sales_org | `us_win_rate_pct` | -693,454 |
| 3 | operations | `brno_us_hours_week` | +0 |
| | **Total** | | **-3,259,195** |

By actor: us_competitor -1.69M; vireon -1.64M; sea_customers -1.37M; sea_competitor -0.78M; us_customers -0.20M; operations +0.12M; sales_org +0.13M; vireon_move +0.36M; harbor_ridge +1.81M

Lever effects: 33 valid, 0 invalid (100.0% valid); control tried 0 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 8 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: `hr_effort_index` at [89.9, 110.1] (as US volume (hr_effort_index scales US volume 1:1): harbor_ridge_monthly.csv, 10.1 points), `sea_volume_change_pct` at [-13.2488, 13.2488] (revenue_margin_monthly.csv: largest |yoy| of SEA equipment revenue (complete quarters), 13.2%).

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,637,147; Southeast Asia EUR 1,308,931.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge (Dec 2026 to Feb 2027): (1) Before the Feb 2027 checkpoint, our leadership asks Vireon's sales director in writing to ring-fence US funding within the EUR 3.5M held pool. (2) We put our reps on the four price-protection accounts and the open US pipeline, and raise our Vireon selling effort. (3) We ask Vireon for price protection on those accounts. (`decisions.csv#spearhead-southeast-asia`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds its US list prices flat through the February 2027 checkpoint, skips any mid-cycle increase, and keeps the 8-week lead time as its main pitch to Harbor Ridge and US utility and food-processor buyers. No Southeast Asia response. (`us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`, `events_log.csv#2026-11-16-34`)
- **Regional pump makers in Southeast Asia**: Within 3 months, our Singapore, Jakarta and Ho Chi Minh City managers lock in distributor renewals and service-contract extensions, and we hold SEA list prices at par while adding local application support for water utilities. (`spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-02-01-11`, `events_log.csv#2025-11-12-10`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: Within 3 months, US purchasing holds release of open separator orders US-SEP-2608 (Hazelwick) and US-SEP-2609 (Mistlewick) until Vireon grants price protection, and asks for it in writing before the 2027 ship dates. Service renewals stay conditional on the same terms. (`us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2609`, `us_separator_orders_open.csv#US-SEP-2604`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Jakarta and Ho Chi Minh City procurement teams keep Vireon on the shortlist only if it documents local service references and a named service partner. Until then we defer new dosing-pump and separator tenders by about one quarter and favour the regional pump maker that has a Ho Chi Minh City service centre. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: No change in Dec 2026 to Feb 2027. Keep the US duty at 15% on EU process equipment and pumps, keep SEA rates at 0% under existing agreements, and make no announcement that shifts timing or terms. (`instruments.csv#tariff-rate`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`)
- **Vireon's sales organisation (sales director and regional teams)**: Over the next three months, the sales org shifts selling time from Southeast Asia toward US pursuits through Harbor Ridge, prioritising US deal pipeline reviews and Harbor Ridge joint calls in Dec 2026 to Feb 2027. SEA quota coverage is maintained but not expanded. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Executive long-term incentive`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations treats the Brno tripwire as hit (376 hours/week vs 400 trigger). Aino Niemi and Oskari Laine, by 2026-12-04, reassign two trained fitters from Brno's existing staff and add overtime to restore about 400 US assembly hours/week before the two November fitter departures compound. Juniper Reach (US-SEP-2604, ship 2027-01-15) keeps its Brno slot. (`decisions.csv#brno-assembly`, `headcount_monthly.csv#Brno`, `instrument_readings.csv#brno-assembly-hours-4`, `us_separator_orders_open.csv#US-SEP-2604`, `us_separator_orders_open.csv#US-SEP-2611`, `us_separator_orders_open.csv#US-SEP-2610`, `meetings.csv#brno-capacity`)

*World update:* Ledger (2026-11-23): 11 US separator orders, EUR 6.2M list, EUR 4.774M net. Margin is 31.0% at 5% duty and 18.0% at 15%, a EUR 620k gap. Brno latest 376 hours, below 400. Tariff-end probability 27%, lost-on-price share 42.9%. No Harbor Ridge trigger fires, so the EUR 3.5M routes to Southeast Asia.
- Chain sales_org -> harbor_ridge -> us_customers: The bonus shift raises US effort, and Harbor Ridge asks for price protection on the four flagged accounts. Customers hold releases until Vireon grants protection, which delays US shipments.
- Chain us_competitor -> us_customers -> operations: Tallgrass holds price and 8-week lead time. Buyers hold orders while margins fall to about 18%, and Brno hours at 376 threaten delivery. Delivery slippage then compounds the price pressure.
- Chain sea_customers -> sea_competitor -> sales_org: Buyers defer tenders without local service references, and the SEA competitor holds price and locks distributors. Flat SEA quotas and lower SEA effort then compound the loss of near-term SEA volume.
- Chain harbor_ridge -> trade_policy: Harbor Ridge's 3% rebate is paid from the international growth budget, so US growth draws on the same pool as SEA. No trade-policy move is expected to shift this.

*Surprise for next round:* Juniper Reach Wastewater (US-SEP-2604, ship 2027-01-15) lapses or cancels after its price-protection request is refused, before the February checkpoint. (plausible because: The order ships before the checkpoint, has price protection requested, and the customer was among the four flagged accounts.)

*Vireon responds:* Grant price protection to the 4 requesting US accounts now. Hold EUR 3.5M to the Feb 2027 checkpoint. Restore Brno hours to 400 by 2026-12-04.. Change course if: Juniper Reach lapses, or Brno stays below 400 hours after Dec 2026, or any trigger fires at the checkpoint: duty below 6%, tariff-end at or above 70%, or lost-on-price below 25%.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge reps concentrate Dec 2026 to Feb 2027 on the four price-protection accounts and the open US pipeline, with joint calls and pipeline reviews. Harbor Ridge conditions this extra effort on Vireon granting price protection and asks in writing that US funding be ring-fenced in the EUR 3.5M held pool before the February checkpoint. (`company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-11-16-34`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices flat through the Feb 2027 checkpoint, skips any mid-cycle increase, and makes the 8-week lead time its lead pitch to Harbor Ridge and US utility and food-processor buyers, targeting accounts where Vireon has held orders or price-protection disputes. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2025-07-01-5`)
- **Regional pump makers in Southeast Asia**: Within 3 months, our Singapore, Jakarta and Ho Chi Minh City managers lock in distributor renewals and service-contract extensions before Vireon's EUR 2.5M SEA push lands. We hold SEA list prices at par and add named local service references and application support for water utilities. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2025-11-12-10`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: US purchasing submits written price-protection requests for US-SEP-2608 and US-SEP-2609 now, keeps their release on hold until Vireon confirms in writing before the 2027 ship dates, and makes service renewals conditional on the same terms. (`us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2609`, `us_separator_orders_open.csv#US-SEP-2604`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: From month 3, Singapore, Jakarta and Ho Chi Minh City procurement teams defer new dosing-pump and separator tenders by about one quarter. They keep Vireon on the shortlist only once it documents local service references and a named service partner, and they favour the regional pump maker with a Ho Chi Minh City service centre. (`company_profile.csv#Southeast Asia`, `events_log.csv#2026-02-01-11`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold current settings: keep the US duty at 15% on EU process equipment and pumps, keep SEA rates at 0% under existing agreements, and make no timing or terms announcement from Dec 2026 to Feb 2027. (`world_update#2026-11-23`, `instruments.csv#tariff-rate`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's sales organisation (sales director and regional teams)**: Shift selling time from Southeast Asia to US pursuits through Harbor Ridge from Dec 2026. Run US deal pipeline reviews and Harbor Ridge joint calls, prioritising the four price-protection accounts and the open US pipeline. Keep SEA quota coverage but do not expand it. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations restores Brno US assembly to 400 hours/week by 2026-12-04 by reassigning two trained fitters from existing Brno staff and adding overtime (Aino Niemi, Oskari Laine). No new lever change; the existing +12 hours from month 1 stands. Juniper Reach keeps its Brno slot until Vireon decides otherwise. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `us_separator_orders_open.csv#US-SEP-2611`, `us_separator_orders_open.csv#US-SEP-2610`)

*World update:* Ledger 2026-11-23: no Harbor Ridge trigger fires (duty 15.1%, tariff-end 27%, lost-on-price 42.9%), so the EUR 3.5M routes to Southeast Asia. Brno is at 376 hours, below 400 in 3 of the last 4 weeks. US separator margin is 31.0% at 5% duty and 18.0% at 15%, a EUR 620k gap.
- Chain sales_org -> sea_customers -> sea_competitor: Sales org shifts effort to US pursuits (60% bonus on Harbor Ridge US bookings, 1.5x accelerator NA-only). SEA buyers defer tenders and favour the HCMC competitor, which locks in renewals first. The EUR 2.5M SEA spend lands without selling capacity behind it.
- Chain us_customers -> harbor_ridge -> us_competitor: US buyers hold releases of 2608 and 2609 pending written price protection. Harbor Ridge conditions its effort on protection and a ring-fence. Tallgrass holds flat prices and targets the held accounts, so the delay hands volume to local makers.
- Chain us_customers -> operations: Brno assembly below 400 hours/week threatens the planned ship dates of 2608, 2610 and 2611. Any slip gives US buyers a reason to keep holding and to lapse service renewals on discount requests.

*Surprise for next round:* Harbor Ridge withholds joint-call effort after no written ring-fence arrives, and Hazelwick (US-SEP-2608, ship 2027-02-26) holds its release past the checkpoint without price-protection terms. (plausible because: Harbor Ridge asks in writing for a ring-fence before the checkpoint and earns a EUR 0 rebate. Hazelwick has no price-protection request on file and its ship date falls at the checkpoint.)

*Vireon responds:* Stay on the pre-agreed rule and grant price protection to Hazelwick and Mistlewick now, to release held US orders.. Change course if: Tariff-end probability reaches 70% or more, the effective US duty falls below 6%, or the lost-on-price share falls below 25% at the Feb 2027 checkpoint. Then route the EUR 3.5M to the US through Harbor Ridge.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge restores its US selling effort to +15 from month 6 (Jun 2027 under the lever timing), but only after Vireon confirms price protection for Hazelwick (US-SEP-2608) and Mistlewick (US-SEP-2609) in writing. Our reps and joint calls concentrate on the four price-protection accounts and the open US pipeline. We keep asking for the written US ring-fence in the EUR 3.5M held pool. (`company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices flat through the Feb 2027 checkpoint and skips any mid-cycle increase. Its sales team targets Vireon's disputed US accounts (Hazelwick, Mistlewick, Juniper Reach) with the 8-week lead time as the lead pitch to Harbor Ridge and buyers. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `events_log.csv#2025-07-01-5`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Regional pump makers in Southeast Asia**: Singapore, Jakarta and Ho Chi Minh City managers lock in distributor renewals and service-contract extensions within 3 months, hold SEA list prices at par, and add named local service references and water-utility application support, targeting accounts where Vireon's SEA tenders are being deferred. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: Release held orders US-SEP-2608 (Hazelwick) and US-SEP-2609 (Mistlewick) now that Vireon grants price protection, and confirm in writing. Renew service contracts at list only where the same protection applies, without asking for discounts. (`us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2609`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Jakarta and Ho Chi Minh City procurement teams keep the one-quarter tender deferral in place. Vireon stays off new dosing-pump and separator shortlists until it documents named local service references and a named service partner. We keep favouring the regional pump maker with a Ho Chi Minh City service centre. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold current trade settings: keep US duty at 15% on EU process equipment and pumps, keep SEA rates at 0%, and make no timing or terms announcement. Re-check the US trade bulletin every 31 days against the 10% revisit point. (`instruments.csv#tariff-rate`, `instruments.csv#tariffs-end-probability`, `us_tariffs_end_probability_daily.csv#monthly`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org keeps selling time on US pursuits through Harbor Ridge. Reviews the open US pipeline and the six price-protection accounts weekly, and pushes Harbor Ridge for joint calls. SEA quota coverage is held, not expanded. No new SEA effort is added. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Distributor rebate`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations restores Brno US assembly to 400 hours/week by 2026-12-04 by reassigning two trained fitters from existing Brno staff (Aino Niemi, Oskari Laine) and adding overtime. Juniper Reach (US-SEP-2604) keeps its Brno slot until Vireon decides otherwise, and the freed hours go to the open US separator orders. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `us_separator_orders_open.csv#US-SEP-2611`, `us_separator_orders_open.csv#US-SEP-2610`)

*World update:* Ledger 2026-11-23: no Harbor Ridge trigger fires. Duty is 15.1% (trigger below 6%), tariff-end probability 27% (trigger 70%+), lost-on-price 42.9% (trigger below 25%), so the EUR 3.5M routes to Southeast Asia. US separator margin is 31.0% at 5% duty and 18.0% at 15%. Brno is at 376 hours, below 400.
- Chain vireon -> us_customers -> us_competitor -> harbor_ridge: Price-protection grants release Hazelwick and Mistlewick. Tallgrass then targets those disputed accounts with its 8-week lead time. Harbor Ridge restores effort only after written confirmation, so the grant is both the unlock and the exposure.
- Chain harbor_ridge -> sales_org -> vireon: Harbor Ridge ties joint-call effort to a written ring-fence in the EUR 3.5M pool. The sales org's US bonus depends on Harbor Ridge bookings, so the US push stalls without that ring-fence, while the routing rule still sends the money to SEA.
- Chain sea_competitor -> sea_customers -> sales_org -> vireon: Rivals lock distributors and service extensions before the EUR 2.5M push. Buyers defer tenders and keep Vireon off shortlists until local service references are shown. Sales effort is held flat, so SEA spend meets closed doors.
- Chain trade_policy -> us_customers -> vireon: Holding the 15% duty keeps the margin gap at EUR 620k. Every price-protection grant on US separators is paid out of that gap, so the protection cost rises with the duty.

*Vireon responds:* Stay the course: EUR 2.5M to SEA now; EUR 3.5M held to Feb 2027 and routed to SEA under the current rule; restore Brno to 400 hours/week by 2026-12-04.. Change course if: Any trigger fires at the Feb 2027 checkpoint (duty below 6%, tariff-end at 70%+, lost-on-price below 25%), or Brno is not back at 400 hours/week by 2026-12-04.
