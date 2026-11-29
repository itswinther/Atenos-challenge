# Proven Play debrief: Stage the 2027 spearhead budget: EUR 2.5M to Southeast Asia now, EUR 3.5M held to a February 2027 checkpoint

Run `cmp-staged-s1-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 1.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** All three gate tests fail on current data: duty 15.1%, tariff-end probability 27%, price-loss share 42.9%. The EUR 3.5M defaults to Southeast Asia by rule, and the price-loss share has risen since October.  
  Actors: sales_org, trade_policy. Data: `instruments.csv#tariff-rate`, `LEDGER:tariffs_end_probability_pct`, `LEDGER:lost_on_price_share_pct_monthly`, `decisions.csv#spearhead-southeast-asia`
- **F2 [weakness, high, round 1]** US margin is exposed. The Juniper separator order falls from 31.3% margin at 5% duty to 18.4% at 15%. Four accounts with price-protection requests are in the open book.  
  Actors: us_customers, harbor_ridge. Data: `us_separator_orders_open.csv#US-SEP-2604`, `events_log.csv#2026-10-22-26`, `LEDGER:us_separators_at_5pct`, `LEDGER:us_separators_at_15pct`
- **F3 [weakness, high, round 1]** The SEA spend has no shown Vireon service centre in Ho Chi Minh City, while a regional competitor opened one in February. Local service and reference installs are needed before utilities will shortlist Vireon.  
  Actors: sea_customers, sea_competitor. Data: `events_log.csv#2026-02-01-11`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`
- **F4 [weakness, high, round 2]** The default SEA money has no sales incentive behind it. Quotas are flat, the accelerator applies only in North America, the bonus is weighted to US bookings, and SEA hiring waits for February.  
  Actors: sales_org. Data: `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Sales leadership bonus`
- **F5 [weakness, high, round 1]** Brno is at 376 hours against the 400 tripwire while two fitters leave. The recorded 410 reading is stale, so the tripwire has already fired.  
  Actors: operations. Data: `LEDGER:brno`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `decisions.csv#brno-assembly`
- **F6 [interaction, high, round 2]** The US route is effectively closed at the checkpoint. Duty is 15.1% against a decision tripwire of 5%, and trade policy holds 15% through February with no relief published.  
  Actors: trade_policy, us_customers. Data: `instruments.csv#tariff-rate`, `decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Lost deals with price as the reason`
- **F7 [interaction, medium, round 1]** Price protection is the common unlock. Harbor Ridge effort, the Mistlewick PO release and the Hazelwick reinstatement all depend on written price terms. Answering early is the cheapest route to recover US volume.  
  Actors: harbor_ridge, us_customers, sales_org. Data: `us_separator_orders_open.csv#US-SEP-2609`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`
- **F8 [interaction, medium, round 1]** The sales move cuts SEA effort and pays discounts on US losses, while Harbor Ridge cuts its own US effort. The discount may pay for selling time that is not there.  
  Actors: sales_org, harbor_ridge. Data: `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#New-market accelerator`
- **F9 [interaction, medium, round 2]** Harbor Ridge earns a rebate of EUR 0 while US volume falls. Its effort returns only after price protection and the pipeline review are agreed, so its incentive is currently unpaid.  
  Actors: harbor_ridge. Data: `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`
- **F10 [opportunity, medium, round 1]** Singapore and Vietnam pumps and separators are at 0% under trade agreement, so SEA pricing faces no tariff gap versus the US route.  
  Actors: sea_competitor, trade_policy. Data: `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`
- **F11 [weakness, medium, round 1]** US volume is moving to local makers. Tallgrass has the most losses in the joint pipeline and now offers a price hold and 8-week lead times. Juniper has moved its PO to a Tallgrass quote.  
  Actors: us_competitor, us_customers. Data: `us_pipeline_deals.csv#summary`, `us_separator_orders_open.csv#US-SEP-2604`
- **F12 [interaction, medium, round 3]** Restoring Brno to 400 hours frees capacity for Hollinwick and Kestrelmere, but dropping the Juniper order removes its net revenue from the book.  
  Actors: operations, us_customers. Data: `us_separator_orders_open.csv#US-SEP-2604`, `us_separator_orders_open.csv#US-SEP-2611`, `us_separator_orders_open.csv#US-SEP-2610`

## Decision points

- **Give written price protection to the four requesting US accounts, and release or hold the open US POs on those terms.** by Before any further US PO release, and before the February 2027 checkpoint, on signal: Mistlewick PO hold and Hazelwick reinstatement request still open
- **Commit a dated Ho Chi Minh City service plan and local reference installs, and fund it from the EUR 1.5M distributor and service line.** by Before the Q1 2027 SEA shortlist review, on signal: Deferral of new Vireon SEA orders still in place
- **Restore Brno US assembly to at least 400 hours a week, using overtime and retained fitters.** by February 2027 checkpoint, on signal: Weekly Brno hours below 400 after the two November departures
- **Release the EUR 3.5M to the US or SEA on the three gate tests, and re-cut SEA incentives if SEA is the default.** by End of February 2027 leadership checkpoint, on signal: Gate readings: duty, tariff-end probability, price-loss share
- **Agree price terms and the pipeline review with Harbor Ridge to restore its effort.** by Before the February 2027 checkpoint, on signal: Harbor Ridge effort still at the cut level

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| What tariff does the US charge on EU process equipment? | The US trade bulletin | Below 10 | 10 to 15 | 15 or more | Tariff reaches 10% |
| Is Brno US assembly at or above 400 hours a week? | Brno weekly assembly hours (instrument_readings.csv#brno-assembly-hours-4) | At least 400 hours a week | Below 400 with overtime and retained fitters in place | Below 400 with no cover for the November departures | Weekly hours fall below 400 |
| Is the US price-loss share of lost deals improving? | US lost-on-price share, monthly (LEDGER:lost_on_price_share_pct_monthly) | Below the October reading | Flat at the October reading | Above the 42.9% level | Monthly reading moves up at the checkpoint |

## How to strengthen the move

- Answer price protection in writing this month, starting with the four requesting accounts, to unlock Harbor Ridge effort and the stalled POs.
- Put a dated Ho Chi Minh City service-centre plan in the SEA spend before the Q1 shortlist review.
- Re-cut the sales incentive so SEA quotas carry an accelerator, and hire ahead of February if SEA is the default.
- Replace the stale Brno 410 reading with the current weekly series before the checkpoint.
- Price the margin cost of each US concession against the 15% duty margin gap before approving discounts.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 384,918,843 | +0.36M | +0.36M |
| After round 1 | 380,036,819 | -4.88M | -4.52M |
| After round 2 | 378,791,469 | -1.25M | -5.77M |
| After round 3 | 376,777,560 | -2.01M | -7.78M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +358,322 |
| 1 | harbor_ridge | `hr_effort_index` | -1,953,297 |
| 1 | us_competitor | `us_win_rate_pct` | -995,259 |
| 1 | sea_competitor | `sea_volume_change_pct` | -469,572 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -215,645 |
| 1 | us_customers | `us_volume_change_pct` | -967,605 |
| 1 | sea_customers | `sea_volume_change_pct` | -697,693 |
| 1 | sales_org | `sales_effort_sea_index` | -265,873 |
| 1 | sales_org | `us_win_rate_pct` | +680,858 |
| 1 | operations | `brno_us_hours_week` | +2,063 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | us_competitor | `us_win_rate_pct` | -417,049 |
| 2 | us_customers | `us_service_renewal_rate_pct` | +99,628 |
| 2 | sea_customers | `sea_volume_change_pct` | -614,729 |
| 2 | sales_org | `us_win_rate_pct` | -312,787 |
| 2 | operations | `brno_us_hours_week` | -413 |
| 2 | vireon | `us_price_protection_accounts` | +0 |
| 3 | us_competitor | `us_win_rate_pct` | +0 |
| 3 | sea_competitor | `sea_volume_change_pct` | -134,895 |
| 3 | us_customers | `us_volume_change_pct` | +218,301 |
| 3 | us_customers | `us_service_renewal_rate_pct` | -24,584 |
| 3 | sales_org | `us_win_rate_pct` | -90,607 |
| 3 | operations | `brno_us_hours_week` | +0 |
| 3 | vireon | `sea_spend_eur_m` | -1,982,125 |
| | **Total** | | **-7,782,962** |

By actor: vireon -1.98M; harbor_ridge -1.95M; us_competitor -1.41M; sea_customers -1.31M; us_customers -0.89M; sea_competitor -0.60M; operations +0.00M; sales_org +0.01M; vireon_move +0.36M

Lever effects: 29 valid, 0 invalid (100.0% valid); control tried 1 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 10 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: `hr_effort_index` at [89.9, 110.1] (as US volume (hr_effort_index scales US volume 1:1): harbor_ridge_monthly.csv, 10.1 points).

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,432,513; Southeast Asia EUR 1,340,105.

### Against holding the budget (`eng-hold-s1`, same seed 1)

The hold play faces the same tariff and competitors with the EUR 6M unspent, so reactions the move did not cause cancel out. This is the number to compare moves by.

| | move - hold (EUR) |
|---|---:|
| after round 1 | -789,763 |
| after round 2 | -489,008 |
| after round 3 | -1,102,723 |
| by market: Nordics | +0 |
| by market: Rest of Europe | +0 |
| by market: United States | +1,038,086 |
| by market: Southeast Asia | -2,140,809 |
| month-23 run-rate (per month) | +488,471 |

Spearhead revenue per euro (`SEA_REV_PER_EUR` = `US_REV_PER_EUR`, no data row) swept: 1: -3.63M; 2: -2.36M; 3: -1.10M; 4: +0.16M; 5: +1.42M. The sign flips inside 1..5: the conclusion rests on that assumption.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge cuts its selling effort on Vireon by about 15 index points from December 2026 and moves that effort to other lines. It asks Vireon in writing to grant price protection to the four accounts that requested it, and it asks for a US deal-pipeline review before the February 2027 checkpoint. (`harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-11-16-34`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices through Q1 2027 (no new increase) and targets Vireon-quoted US bids with 8-week lead-time offers. Sales lead: US regional sales. Start: December 2026. Brno-style capacity held for US orders. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: Hold list prices at par and do not cut them. Within 90 days, sign multi-year renewal terms with our top SEA distributors and add local service cover in Ho Chi Minh City, matching the regional competitor's service-centre move. Target Vireon's SEA utility accounts with local reference installs. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: Hazelwick (MO) and Mistlewick (IL) purchasing will formally request price protection on their open separator orders before any further PO release, and will hold the Hazelwick ship release until Vireon answers in writing. (`us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2609`, `us_separator_orders_open.csv#US-SEP-2604`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: From December 2026, we add a local service-reference requirement to our Southeast Asia pump RFQs and shortlist the regional pump maker with a Ho Chi Minh City service centre first. We defer new Vireon orders until Vireon shows local service coverage, with a shortlist review in Q1 2027. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duties on EU process equipment and pumps at 15% through February 2027. Publish no tariff relief or new EU-US concession in the Dec 2026 to Feb 2027 window, and let the monthly trade bulletin confirm the unchanged rate. (`instruments.csv#tariff-rate`, `us_tariffs_end_probability_daily.csv#monthly`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's sales organisation (sales director and regional teams)**: Shift Q1 2027 selling effort from Southeast Asia to US deals: cut SEA effort index to 90 and direct a targeted discount to US deals lost on price, starting December 2026. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations will restore Brno US assembly hours to at least 400 a week from December 2026 using overtime and retained fitters, and will schedule US-SEP-2604 first, since it has price protection and a 2027-01-15 ship date. Tampere engineers stay on European orders. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `meetings.csv#brno-capacity`)

*World update:* On 2026-11-23 no tripwire is met: US duty 15.1%, tariff-end probability 27%, price-loss share 42.9%, so the EUR 3.5M defaults to Southeast Asia. US separator margin is 18% at 15% duty versus 31% at 5%. Brno is at 376 hours, below the 400 tripwire.
- Chain sales_org -> us_customers -> us_competitor: Sales org's targeted US discounting and the price-protection requests both push price down while Tallgrass holds list and undercuts on lead time, so US win rate gains are partly offset.
- Chain harbor_ridge -> us_customers -> operations: Harbor Ridge's effort cut and unanswered price protection make Hazelwick hold its ship release, while Brno's hours shortfall threatens the January and February 2027 ship dates.
- Chain sea_competitor -> sea_customers -> sales_org: A competitor's Ho Chi Minh City service centre and buyer local-service requirements compound with sales org cutting SEA effort, so the SEA allocation buys volume only after local service exists.
- Chain us_customers -> us_service_contract_renewals: Discount-seeking customers let service contracts lapse, and Rookmere's pending renewal would add to the EUR 290k of lapsed annual service value already seen.

*Surprise for next round:* Hazelwick Municipal Water District cancels US-SEP-2608 (EUR 674k list) citing price, after Vireon holds its release without answering price protection. (plausible because: Hazelwick has not requested price protection yet is holding release, its margin falls to 18.6% at 15% duty, and its ship date is 2027-02-26.)

*Vireon responds:* Grant written price protection to the four requesting US accounts now, release the Hazelwick order, keep EUR 2.5M in SEA, and hold EUR 3.5M to the checkpoint.. Change course if: Any tripwire fires at the February 2027 checkpoint (duty below 6%, tariff-end probability at or above 70%, or price-loss share below 25%), or Brno hours stay below 400 for further weeks; then the EUR 3.5M goes to the US through Harbor Ridge.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps its 15-point effort cut on Vireon from December 2026 through February 2027. It restores effort only after Vireon confirms written price protection for the open US accounts that request it and agrees to the US deal-pipeline review before the checkpoint. (`incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices through Q1 2027, keeps 8-week lead-time offers on Vireon-quoted US bids, and holds Brno-style capacity for US orders. Regional US sales lead the bid targeting, starting March 2027, when the price hold ends and the lead-time edge is still in force. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2025-07-01-5`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: Within 90 days, sign multi-year renewal terms with our top SEA distributors and add local service cover in Ho Chi Minh City. Hold list prices at par. Target Vireon's SEA utility accounts with local reference installs and offer local service-reference shortlisting. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: Mistlewick Wastewater Commission purchasing (IL) formally requests written price protection on US-SEP-2609 and places no further PO release until Vireon confirms it. Hazelwick's purchasing will not reinstate US-SEP-2608 without the same terms. Renewals of lapsed service contracts stay on hold until list-price terms are reset. (`us_separator_orders_open.csv#US-SEP-2609`, `us_separator_orders_open.csv#US-SEP-2608`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: From month 3 (March 2027), we keep the December 2026 deferral of new Vireon SEA orders and deepen it to -8 index points unless Vireon shows Ho Chi Minh City service coverage at the Q1 2027 shortlist review. We shortlist the regional pump maker with an HCMC service centre first. (`events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`, `company_profile.csv#Southeast Asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Trade policy holds US duties on EU process equipment and pumps at 15% through February 2027, publishes no tariff relief or new EU-US concession in Dec 2026 to Feb 2027, and lets the monthly trade bulletin confirm the unchanged rate. (`instruments.csv#tariff-rate`, `us_tariffs_end_probability_daily.csv#monthly`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org keeps SEA effort at index 90 and moves Q1 2027 selling time to US deals. US closers cover Hazelwick, Mistlewick and the four price-protection accounts. A targeted discount applies only to US deals lost on price, with written approval, from month 3. SEA hiring waits for the February checkpoint. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi, Brno) raises Brno US assembly hours from 386 to at least 400 a week from the February 2027 checkpoint, using overtime and retained fitters to cover the two November fitter departures. US-SEP-2604 stays first in the schedule for its 2027-01-15 ship date. Tampere keeps European orders. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `meetings.csv#brno-capacity`, `trade_policy.csv#us-duty-15-hold`)

*World update:* On 2026-11-23 all three gate tests fail: duty 15.1% (instruments.csv#tariff-rate), tariff-end probability 27%, price-loss share 42.9%. The EUR 3.5M defaults to Southeast Asia. Brno is at 376 hours against the 400 tripwire (instrument_readings.csv#brno-assembly-hours-4).
- Chain us_customers -> harbor_ridge -> us_competitor: Vireon's unanswered price protection led to the Hazelwick cancellation and Mistlewick's request. Harbor Ridge keeps its 15-point effort cut, and Tallgrass holds prices and lead times to win the lost bids.
- Chain trade_policy -> us_customers -> sales_org: The 15% hold keeps US margin at 18% instead of 31%. Buyers demand price protection, and the sales org answers with targeted discounts on price-lost deals only.
- Chain sea_competitor -> sea_customers -> sales_org: The HCMC service centre sets the local-service RFQ requirement. SEA customers defer Vireon orders, and the sales org holds SEA effort at index 90 with hiring waiting for February.
- Chain sales_org -> harbor_ridge -> us_competitor: The US-weighted bonus pushes discounts into US deals, but Harbor Ridge gates its effort on price protection and a pipeline review. Discounts without restored effort add little pipeline.
- Chain operations -> us_customers: Brno hours below 400 put the 2027-01-15 and 2027-02-26 US ship dates at risk. Late delivery would add to the price-protection and cancellation pressure already on Hazelwick and Mistlewick.

*Surprise for next round:* Juniper Reach Wastewater Commission (US-SEP-2604, EUR 496k list, 2027-01-15 ship date) moves its PO to a Tallgrass quote after the Harbor Ridge pipeline review stalls. (plausible because: Juniper Reach is one of the four price-protection requesters, Hazelwick already cancelled on price, and Harbor Ridge's effort cut continues until the review.)

*Vireon responds:* Hold EUR 2.5M in SEA and EUR 3.5M to the checkpoint. Grant price protection to Mistlewick and Hazelwick. Restore Brno to 400 hours a week before February.. Change course if: At the February checkpoint, any gate passes (duty below 6%, tariff-end probability 70% or more, or price-loss share below 25%), so the EUR 3.5M goes to the US through Harbor Ridge.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps its 15-point effort cut on Vireon (effort index 89.9) from December 2026 through February 2027. It moves the freed selling time to other lines. It restores effort only after Vireon confirms written price protection for the open US accounts that request it and agrees to the US deal-pipeline review before the checkpoint. (`harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices through Q1 2027 and keeps 8-week lead-time offers on Vireon-quoted US bids, with Brno-style capacity held for US orders. From March 2027, when the price hold ends, US regional sales start targeting Vireon-quoted bids while the lead-time edge is still in force. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2025-07-01-5`)
- **Regional pump makers in Southeast Asia**: Over months 6-8, hold SEA list prices at par and sign multi-year renewal terms with our top SEA distributors. Open Ho Chi Minh City service cover within 90 days. Offer local service-reference shortlisting to SEA utilities and place reference installs at Vireon's SEA utility accounts. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: Hold all US PO releases (Mistlewick US-SEP-2609, Hazelwick reinstatement) until Vireon confirms written price protection. Keep service renewals for Rookmere, Fenmoor and Garnetholt on hold until list-price terms reset. Move the Juniper-style open orders to Tallgrass quotes where the price hold and 8-week lead time beat Vireon. (`us_separator_orders_open.csv#US-SEP-2609`, `us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2604`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `instruments.csv#tariff-rate`)
- **Water utilities and food processors in Southeast Asia**: Keep the SEA deferral of new Vireon orders at -8 index points and shortlist the regional pump maker with an HCMC service centre first. Lift the deferral only when Vireon shows written HCMC service coverage and local service references. (`events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Trade policy holds US duties on EU process equipment and pumps at 15% through February 2027, publishes no tariff relief or new EU-US concession in Dec 2026 to Feb 2027, and lets the monthly trade bulletin confirm the unchanged rate. ASEAN keeps its 0% tariff treatment for EU-made pumps and separators in Singapore and Vietnam. (`instruments.csv#tariff-rate`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org keeps SEA effort at index 90 and holds SEA hiring until the February 2027 checkpoint. From month 3, US closers concentrate on Hazelwick, Mistlewick and the four price-protection accounts, and a targeted discount applies to US deals lost on price, with written approval. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `instruments.csv#tariff-rate`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi, Brno) restores Brno US assembly to at least 400 hours a week before the February 2027 checkpoint, using overtime and retained fitters. US-SEP-2604 leaves the schedule because Juniper Reach moved its PO to Tallgrass, and freed hours go to Hollinwick (US-SEP-2611) and Kestrelmere (US-SEP-2610). Tampere keeps European orders. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `us_separator_orders_open.csv#US-SEP-2611`, `us_separator_orders_open.csv#US-SEP-2610`)

*World update:* On 2026-11-23 no gate passes: duty 15.1%, tariff-end probability 27%, price-loss share 42.9% (up from 30%). The EUR 3.5M defaults to Southeast Asia. Brno is at 376 hours, below the 400 tripwire, and the recorded 410 reading is stale.
- Chain operations -> us_customers -> us_competitor -> harbor_ridge: Brno shortfall and unanswered price protection held US POs. Juniper moved to Tallgrass, and Tallgrass will target Vireon bids from March. Harbor Ridge keeps its effort cut until the pipeline review is agreed.
- Chain us_customers -> us_competitor -> sales_org: Hazelwick's cancellation after the held release shows the cost of delay. Price protection now competes with a discount on price-lost deals, which has to be approved in writing.
- Chain sea_customers -> sea_competitor -> sales_org: The HCMC service gap leads SEA buyers to defer Vireon orders (-8 index points from March) while the rival adds HCMC service and reference installs. SEA hiring is frozen until the checkpoint, so the EUR 2.5M is spent without the sales capacity to win the deferred orders.
- Chain trade_policy -> us_customers -> us_competitor: The 15% US duty persists through February with no relief. Duty-driven margin falls from 31% to 18%, which keeps the price gap and the price-loss pressure, and Tallgrass holds prices and lead time.

*Vireon responds:* Hold EUR 2.5M in SEA. Default the EUR 3.5M to SEA at the February 2027 checkpoint, per the gate rule.. Change course if: Duty falls below 6%, tariff-end probability reaches 70% or more, or price-loss share falls below 25%, at the February 2027 checkpoint. Then move the EUR 3.5M to the US through Harbor Ridge.
