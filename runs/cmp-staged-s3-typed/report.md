# Counterplay debrief: Stage the 2027 spearhead budget: EUR 2.5M to Southeast Asia now, EUR 3.5M held to a February 2027 checkpoint

Run `cmp-staged-s3-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 3.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** At 15% duty, Hazelwick's margin falls to 18.6% from 31.6% at 5%. Mistlewick falls to 17.0%. Four price-protection requests and two held orders concentrate this exposure in the US.  
  Actors: harbor_ridge, us_customers. Data: `us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2609`, `events_log.csv#2026-10-22-26`
- **F2 [weakness, high, round 1]** SEA investment is not tied to sales incentives. Flat quotas and a new-market accelerator that pays only on North American bookings mean the distributor and service spend may not be worked by the SEA teams.  
  Actors: sales_org, sea_customers. Data: `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#New-market accelerator`, `decisions.csv#spearhead-southeast-asia`
- **F3 [opportunity, high, round 1]** SEA trade terms are 0% under the agreements against the US duty of 15%, so SEA is the cheaper route. A service and distributor move answers buyers' stated condition.  
  Actors: sea_customers, trade_policy. Data: `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `company_profile.csv#Southeast Asia`
- **F4 [interaction, high, round 3]** Two-front squeeze: Vireon's SEA effort falls to 80 while Harbor Ridge holds at 90 and Tallgrass pushes into the same US accounts. Effort falls in both markets at once.  
  Actors: sales_org, harbor_ridge, us_competitor. Data: `incentive_plan_2027.csv#Southeast Asia quotas`, `harbor_ridge_monthly.csv#last6`
- **F5 [weakness, high, round 2]** Harbor Ridge's price-protection rebate is paid from the same international growth pool as SEA spend. Any concession shrinks the pool before the SEA and US split is tested, and the rebate value is not in the facts.  
  Actors: harbor_ridge, sales_org. Data: `incentive_plan_2027.csv#Distributor rebate`, `company_profile.csv#Spearhead market budget 2027`
- **F6 [interaction, high, round 2]** Sales shifts effort to North America through Harbor Ridge while Harbor Ridge cuts effort on Vireon. The sales bonus is weighted toward US bookings growth through that same channel, which is pulling back.  
  Actors: sales_org, harbor_ridge. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `harbor_ridge.reaction`
- **F7 [weakness, high, round 2]** Brno US assembly is 376 hours a week against the 400 tripwire, with three of the last four weeks below it. The recorded 410 is stale, so the tripwire has fired in the data but not in the recorded readings. Juniper's 780-hour order ships 2027-01-15 and is at risk.  
  Actors: operations. Data: `decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `LEDGER:brno`
- **F8 [weakness, high, round 3]** Lost-on-price is 42.9% against a trigger below 25%, and it has risen from the October reading. The checkpoint's default outcome is the SEA path, yet SEA is losing deferred orders while buyers wait for named service coverage.  
  Actors: us_customers, sea_customers. Data: `spearhead_market_comparison.csv#Lost deals with price as the reason`, `LEDGER:lost_on_price_share_pct_monthly`
- **F9 [opportunity, high, round 2]** A written, named SEA service-coverage commitment, backed by the distributor/service and engineering lines, could meet buyers' end-January condition. The 0% Singapore and Vietnam rates keep the price advantage. A competitor opened a Ho Chi Minh City service centre earlier.  
  Actors: sea_customers, sea_competitor. Data: `company_profile.csv#Southeast Asia`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `events_log.csv#2026-02-01-11`
- **F10 [weakness, high, round 1]** The decision tripwire reads 5% in decisions.csv but the move uses 6%. The routing rule is inconsistent, so the February checkpoint could read the same duty data two ways.  
  Actors: trade_policy. Data: `decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`
- **F11 [opportunity, high, round 3]** Answering the price-protection ask on Hazelwick and Mistlewick unlocks held US orders. Their planned ship dates fall after the checkpoint. The rebate cost is not in the facts and is unquantified.  
  Actors: us_customers, harbor_ridge. Data: `us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2609`
- **F12 [weakness, medium, round 2]** The February checkpoint may read stale values. The trade bulletin is on a 31-day cycle, and the lost-on-price and tariff readings are older than the trigger status assumed.  
  Actors: sales_org. Data: `instruments.csv#tariff-rate`, `decisions.csv#spearhead-southeast-asia`, `us_lost_deals_price_share_monthly.csv`

## Decision points

- **Fix one duty threshold (5% or 6%) and write it into the checkpoint rule before the held tranche is reviewed.** by Before the February 2027 checkpoint, on signal: decisions.csv tripwire conflicts with the move's 6% threshold
- **Commit in writing to named local service coverage outside Singapore and local references, using the distributor/service and engineering lines.** by End of January 2027, on signal: Buyers' written condition on SEA shortlists and deferred pump orders
- **Approve or reject the Harbor Ridge price-protection rebate and its funding from the growth pool.** by December 2026 price-protection talks, on signal: Written rebate value and whether Hazelwick and Mistlewick orders reopen
- **Revisit the Brno assembly decision if hours stay below 400 after the backfill.** by Month 1, before the 2027-01-15 Juniper ship date, on signal: Weekly Brno US separator hours below 400
- **Decide whether SEA sales quotas or an accelerator are changed so that SEA effort is worked on the new spend.** by February 2027 checkpoint, on signal: SEA effort index held at 80 with flat quotas and no SEA accelerator

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| What tariff does the US charge on EU process equipment? | The US trade bulletin | below 10 | 10 to 15 | 15 or more | Tariff reaches 10% |
| Is lost-on-price share below the 25% trigger? | Monthly lost-on-price share of US deals | below 25 | 25 to 35 | 35 or more | Lost-on-price falls below 25% |
| Are Brno US separator assembly hours at or above 400 a week? | brno_assembly_hours_weekly.csv against instrument_readings.csv | 400 or more in every recent week | below 400 in one or more recent weeks | below 400 for three or more of the last four weeks | Month 1 after the backfill, or any week below 400 |

## How to strengthen the move

- Tie the SEA distributor and service spend to the SEA accelerator or quota so the teams work the new coverage.
- Put the written service-coverage commitment in place before end-January, so the deferred SEA orders can ship.
- Correct the Brno recorded reading to the weekly data and arm the tripwire on the weekly figure.
- Make the US price-protection rebate conditional on the Hazelwick and Mistlewick orders reopening, and quantify its cost before the checkpoint.
- Show the rebate cost against the growth pool before the February checkpoint, so the split is tested on the net amount.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 384,918,843 | +0.36M | +0.36M |
| After round 1 | 381,143,611 | -3.78M | -3.42M |
| After round 2 | 379,075,517 | -2.07M | -5.49M |
| After round 3 | 378,391,553 | -0.68M | -6.17M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +358,322 |
| 1 | harbor_ridge | `hr_effort_index` | -1,827,413 |
| 1 | us_customers | `us_volume_change_pct` | -1,011,138 |
| 1 | sea_customers | `sea_volume_change_pct` | -523,270 |
| 1 | sales_org | `sales_effort_sea_index` | -415,886 |
| 1 | operations | `brno_us_hours_week` | +2,475 |
| 2 | us_competitor | `us_win_rate_pct` | -1,260,482 |
| 2 | sea_competitor | `sea_volume_change_pct` | -152,261 |
| 2 | us_customers | `us_service_renewal_rate_pct` | -66,419 |
| 2 | sea_customers | `sea_volume_change_pct` | -456,784 |
| 2 | sales_org | `sales_effort_sea_index` | -132,148 |
| 2 | operations | `brno_us_hours_week` | +0 |
| 3 | us_competitor | `us_win_rate_pct` | -735,770 |
| 3 | sea_competitor | `sea_volume_change_pct` | -132,136 |
| 3 | sales_org | `us_win_rate_pct` | +183,943 |
| 3 | operations | `brno_us_hours_week` | +0 |
| | **Total** | | **-6,168,968** |

By actor: us_competitor -2.00M; harbor_ridge -1.83M; us_customers -1.08M; sea_customers -0.98M; sales_org -0.36M; sea_competitor -0.28M; operations +0.00M; vireon_move +0.36M

Lever effects: 22 valid, 0 invalid (100.0% valid); control tried 0 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 5 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: none.

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,383,401; Southeast Asia EUR 1,119,567.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge will press Vireon in December 2026 to grant price protection to the four accounts that asked for it (Juniper Reach Poultry, Brindlemoor Regional Water, Juniper Reach Wastewater, Rushholt Produce). Until a decision, we hold selling effort on Vireon at 100 and direct new pump leads to alternative suppliers. We will also argue at the February 2027 checkpoint for the EUR 3.5M to go to the US. (`harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Hold US list prices through Q1 2027 with no new increase, keep the 8-week lead time as the main offer, and aim our US sales team at accounts where Harbor Ridge and Vireon are still in pipeline. No lever changes proposed this round. (`events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`, `us_pipeline_deals.csv#summary`, `decisions.csv#spearhead-southeast-asia`)
- **Regional pump makers in Southeast Asia**: Hold my SEA price at par and do not raise it. Within three months, have the Singapore, Jakarta and HCMC teams contest Vireon-influenced tenders, prioritising distributor and service-centre references in HCMC where the rival already operates. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2025-11-12-10`)
- **Vireon's US customers (water utilities, food processors)**: In December 2026, Hazelwick (US-SEP-2608) and Mistlewick (US-SEP-2609) purchasing asks Vireon for price protection at the 15% duty and holds new US separator orders until Vireon answers, targeting a decision before the February 2027 checkpoint. (`us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2609`, `events_log.csv#2026-11-16-34`)
- **Water utilities and food processors in Southeast Asia**: Over Dec 2026 to Feb 2027, I will keep Vireon on the shortlist only if it commits to named local service coverage outside Singapore and supplies local references. I will also delay new SEA pump orders until Vireon confirms that commitment. (`company_profile.csv#Southeast Asia`, `events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: No change to US duty rates or SEA trade terms in Dec 2026 to Feb 2027. Keep the US duty at 15% on EU process equipment and pumps, keep the 0% SEA rates under the trade agreements, and publish the next US trade bulletin reading on its 31-day cycle. (`instruments.csv#tariff-rate`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `us_tariffs_end_probability_daily.csv#monthly`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's sales organisation (sales director and regional teams)**: Over Dec 2026 to Feb 2027, the regional sales teams shift about 15% of selling time from Southeast Asia to North American pipeline, prioritising deals that feed Harbor Ridge and Vireon's own US accounts. The sales director prepares a US-office case for the February 2027 checkpoint. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#US entry bonus`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi, Brno) restores US separator assembly hours to at least 400 a week by month 1 through overtime and a backfill requisition for the two fitters leaving in November. Juniper US-SEP-2604 (780 hours, ship 2027-01-15) is scheduled first. Tampere is not moved. (`decisions.csv#brno-assembly`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `us_separator_orders_open.csv#US-SEP-2611`, `us_separator_orders_open.csv#US-SEP-2610`)

*World update:* No EUR 3.5M trigger is met on 2026-11-23: US duty is 15.1% (not below 6%), tariff-end probability is 27% (not 70% or more), and lost-on-price is 42.9% (not below 25%). The money stays on the Southeast Asia path. US margin is 18.0% at 15% duty versus 31.0% at 5%. Assumption: the February checkpoint uses these current values.
- Chain us_competitor -> harbor_ridge -> us_customers -> sales_org: The competitor holds price and its 8-week lead time. Price drives 42.9% of lost deals, so Harbor Ridge withholds effort and two US customers defer orders. Sales shifts time toward a North American pipeline that may shrink.
- Chain sea_competitor -> sea_customers -> sales_org: The rival's HCMC service centre raises buyers' demand for local service. Buyers delay orders, and flat SEA quotas with no accelerator give sales no reason to counter, so SEA volume slows further.
- Chain harbor_ridge -> sales_org -> us_customers: A price-protection concession to Harbor Ridge could be paid as a rebate from the international growth budget, which is the same EUR 6M pool. That cuts SEA funds and adds cost to US accounts.
- Chain operations -> us_customers: Restoring Brno hours protects the January Juniper ship date. Deferral of Hazelwick and Mistlewick reduces load, so the hours gain is partly offset.

*Surprise for next round:* Harbor Ridge is granted price protection on the four accounts, with the cost paid as a rebate from the international growth budget, reducing the EUR 6M pool. (plausible because: The distributor rebate is paid from the international growth budget, and four protection requests are open.)

*Vireon responds:* Stay the course: EUR 2.5M to Southeast Asia now, EUR 3.5M held for February 2027, no lever changes. Fix Brno hours to 400 or more.. Change course if: US duty falls below 6%, tariff-end probability reaches 70% or more, or lost-on-price falls below 25% at the February checkpoint; or Brno stays below 400 hours for another week after month 1.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps selling effort on Vireon at 90 (the existing -10 hold) through the December 2026 price-protection talks. New pump leads stay with alternative suppliers. We argue at the February 2027 checkpoint for the US share of the EUR 3.5M, and we ask Vireon to confirm the rebate funding in writing. (`events_log.csv#2026-10-22-26`, `incentive_plan_2027.csv#Distributor rebate`, `company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `company_profile.csv#Spearhead market budget 2027`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass sales team (US) concentrates on accounts in the Harbor Ridge and Vireon pipeline from month 0 to 3, pitching 8-week lead time and a US plant. Hold US list prices through Q1 2027 with no increase. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Regional pump makers in Southeast Asia**: Starting December 2026, Singapore, Jakarta and HCMC teams contest Vireon-influenced SEA tenders, prioritising HCMC distributor and service-centre references. We hold SEA list price at par and do not raise it. We offer local service coverage commitments to utilities to keep them off Vireon's shortlist. (`events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2025-11-12-10`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: Hazelwick (US-SEP-2608) and Mistlewick (US-SEP-2609) purchasing hold new US separator orders in December 2026 until Vireon answers the price-protection ask at 15% duty. Rookmere, Fenmoor and Garnetholt keep their lapsed service contracts off-renewal until discounts are offered. (`us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2609`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `world_update#duty-15-margin`)
- **Water utilities and food processors in Southeast Asia**: Southeast Asia buyers keep Vireon on shortlists only if it commits, in writing, to named local service coverage outside Singapore and supplies local references. New SEA pump orders are deferred from month 3 until that commitment is confirmed. (`company_profile.csv#Southeast Asia`, `events_log.csv#2026-02-01-11`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold current trade terms through Dec 2026 to Feb 2027: keep the US duty at 15% on EU process equipment and pumps, keep the 0% SEA rates under the trade agreements, and publish the next US trade bulletin reading on its 31-day cycle. (`tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `instruments.csv#tariff-rate`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`)
- **Vireon's sales organisation (sales director and regional teams)**: Shift a further 5 points of regional selling time from Southeast Asia to North American pipeline over Dec 2026 to Feb 2027, for a total SEA effort index of 80. Prioritise deals that feed Harbor Ridge and Vireon's own US accounts, and hold SEA effort on the Singapore, Jakarta and HCMC teams at their flat quotas. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi, Brno) keeps the +12 hour uplift from month 1 to hold US separator assembly at 400 hours a week. It schedules US-SEP-2604 (780 hours, ship 2027-01-15) first, and files the backfill requisition for the two November fitter leavers. Tampere stays unchanged. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `world_update#2026-11-23`)

*World update:* No EUR 3.5M trigger is met on 2026-11-23: duty 15.1%, tariff-end probability 27%, lost-on-price 42.9%. US margin is 18.0% at 15% duty versus 31.0% at 5%. Brno hours are 376, below the 400 tripwire, while the recorded reading was 410.
- Chain harbor_ridge -> us_competitor -> sales_org -> us_customers: Harbor Ridge cuts Vireon effort to 90 and routes leads away. Tallgrass targets the same pipeline. Sales shifts effort toward Harbor Ridge-fed deals, which depend on Harbor Ridge effort that is falling.
- Chain us_customers -> harbor_ridge -> operations -> sea_customers: Price-protection asks hold US orders and drive a rebate paid from the EUR 6M pool. Less budget is left for SEA service commitments that SEA buyers require before ordering.
- Chain sea_customers -> sales_org -> sea_competitor: SEA buyers defer orders without named service coverage. Sales cuts SEA effort to an index of 80, while the rival contests tenders, compounding SEA volume loss.
- Chain operations -> us_customers -> harbor_ridge: Brno hours below 400 threaten the Juniper 2027-01-15 ship date. Late delivery feeds buyer hold and Harbor Ridge's argument against Vireon.

*Surprise for next round:* Brno US assembly hours stay below 400 through January, delaying the Juniper US-SEP-2604 780-hour order past its 2027-01-15 ship date and giving Harbor Ridge a basis to argue against Vireon at the checkpoint. (plausible because: Brno hours were 376 in the latest week, three of the last four weeks were below 400, and the two fitters left in November with the backfill not yet filled.)

*Vireon responds:* Stay the course: EUR 2.5M to Southeast Asia, EUR 3.5M held to February 2027, no lever changes, Brno restored to 400+ hours.. Change course if: Change course if at the February checkpoint the US duty falls below 6%, tariff-end probability reaches 70% or more, or lost-on-price share falls below 25%. Also change if Brno stays below 400 hours after month 1.

### Round 3
- **Harbor Ridge (US distributor)**: Hold selling effort on Vireon at 90 through the December 2026 price-protection talks. Route new pump leads to alternative suppliers. Make restoring effort to 100 conditional on written rebate funding and price protection for Hazelwick and Mistlewick. Argue the US share of the EUR 3.5M at the February 2027 checkpoint. (`harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-10-22-26`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass sales team (US) targets the Hazelwick (US-SEP-2608) and Mistlewick (US-SEP-2609) separator RFQs and Vireon-pipeline accounts from month 0 to 6, pitching 8-week lead time and the US plant. List prices stay flat through Q1 2027. No price increase. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2025-07-01-5`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: From month 0 (Dec 2026) to month 2, Singapore, Jakarta and HCMC teams contest Vireon-influenced SEA tenders, prioritising HCMC distributor and service-centre references. We hold SEA list price at par and offer written named local service coverage outside Singapore to utilities. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: Hazelwick (US-SEP-2608) and Mistlewick (US-SEP-2609) keep new separator orders on hold through December 2026 and January 2027 until Vireon answers the price-protection ask at 15% duty. Rookmere, Fenmoor and Garnetholt keep their lapsed service contracts off-renewal until discounts are offered. (`us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2609`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Jakarta and HCMC procurement keep the SEA deferral: no new Vireon pump orders from month 3 until Vireon commits in writing to named service coverage outside Singapore and supplies local references. Vireon stays off shortlists if this is not met by the February 2027 review. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-16-34`)
- **Trade policy and regulators (US, EU, ASEAN)**: No change to US duty rates or SEA trade terms from Dec 2026 to Feb 2027. Keep US duty at 15% on EU process equipment and pumps, keep 0% SEA rates, and publish the next trade bulletin reading on its 31-day cycle. (`instruments.csv#tariff-rate`, `instruments.csv#tariffs-end-probability`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `us_tariffs_end_probability_daily.csv#monthly`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales holds SEA effort at index 80 and keeps the 15% shift to North American pipeline through Dec 2026 to Feb 2027. Regional teams prioritise US deals that feed Harbor Ridge and Vireon's own accounts, and we push the US-office case for the February checkpoint. We do not discount SEA or US list prices on our own authority. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi, Brno) restores US separator assembly to at least 400 hours a week from month 1 through overtime, and files the backfill requisition for the two November fitter leavers. US-SEP-2604 (780 hours, ship 2027-01-15) is scheduled first. Tampere is not moved. If Brno is still below 400 at month 1, operations revisits the brno-assembly decision. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`)

*World update:* No EUR 3.5M trigger met on 2026-11-23: duty 15.1% (needs below 6%), tariff-end probability 27% (needs 70%+), lost-on-price 42.9% (needs below 25%). Brno US hours 376, below the 400 tripwire. US margin 18.0% at 15% duty vs 31.0% at 5%. Money stays on the SEA path.
- Chain us_customers -> us_competitor -> harbor_ridge: Hazelwick and Mistlewick hold orders pending price protection. Tallgrass targets those RFQs with 8-week lead time and a US plant. Harbor Ridge holds effort at 90 and routes leads away, so Vireon loses demand and channel together.
- Chain sales_org -> harbor_ridge: Sales bonus is 60% weighted on Harbor Ridge bookings and the accelerator pays only in North America, so sales effort is tied to a partner that is withholding leads and effort.
- Chain sea_customers -> sea_competitor -> sales_org: SEA buyers defer orders until written service coverage is committed. The rival contests tenders on local coverage at par price, while Vireon's SEA effort is cut to 80 and no SEA commitment is made.
- Chain operations -> us_customers -> harbor_ridge: Brno below 400 hours threatens US-SEP-2604 ship date 2027-01-15. A late order gives Harbor Ridge its argument against Vireon at the checkpoint and strengthens the price-protection pressure.
- Chain trade_policy -> us_customers -> harbor_ridge: Holding 15% duty keeps US margin at 18%, driving the price-protection ask. Harbor Ridge's rebate is paid from the international growth budget, shrinking the EUR 6M pool.

*Vireon responds:* Stay the course: EUR 2.5M to Southeast Asia now, EUR 3.5M held to February 2027, Brno restored to 400+ hours, no lever changes.. Change course if: Brno stays below 400 hours at month 1, or any trigger fires: duty below 6%, tariff-end probability 70% or more, or lost-on-price below 25%.
