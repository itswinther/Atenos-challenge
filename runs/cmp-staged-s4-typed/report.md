# Proven Play debrief: Stage the 2027 spearhead budget: EUR 2.5M to Southeast Asia now, EUR 3.5M held to a February 2027 checkpoint

Run `cmp-staged-s4-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 4.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 3]** No trigger is close to firing, so the held budget defaults to Southeast Asia and the February checkpoint is largely a formality. Assumption: the 6% gate governs over the 5% decision tripwire.  
  Actors: trade_policy, sales_org. Data: `decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `instruments.csv#tariffs-end-probability`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `LEDGER:tariffs_end_probability_pct`, `LEDGER:lost_on_price_share_pct_monthly`
- **F2 [weakness, high, round 1]** The SEA default rests on demand that needs sales capacity. The 2027 plan pays bonus on US growth, gives the accelerator only in North America, and gives SEA hires no commission for six months, while SEA effort is cut to 85.  
  Actors: sales_org, sea_customers, sea_competitor. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Southeast Asia quotas`, `assumptions.csv#sea-demand`
- **F3 [weakness, high, round 1]** SEA buyers will shortlist Vireon only with a shown local service path and named references, and want a written local service plan by end-February 2027. A regional rival already opened an HCMC service centre.  
  Actors: sea_customers, sea_competitor. Data: `events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`, `spearhead_budget.csv#Application engineering for local water utilities`
- **F4 [interaction, high, round 1]** The 15% duty against 5% cuts the margin on the four price-protection accounts sharply (about 31% to about 18% in the ledger). Price protection moves that cost to Vireon and needs a decision before February.  
  Actors: harbor_ridge, us_customers. Data: `LEDGER:us_separators_at_5pct`, `LEDGER:us_separators_at_15pct`, `events_log.csv#2026-10-22-26`, `us_separator_orders_open.csv#US-SEP-2604`
- **F5 [weakness, high, round 1]** Tallgrass offers 8-week lead times and flat prices. Juniper Reach moved US-SEP-2604 to Tallgrass after the planned ship date slipped, so Vireon loses a large order and competitor pressure on delivery grows.  
  Actors: us_competitor, us_customers. Data: `events_log.csv#2026-05-14-13`, `us_separator_orders_open.csv#US-SEP-2604`, `us_pipeline_deals.csv#summary`
- **F6 [weakness, medium, round 1]** Brno US separator hours read 376 against the 400 tripwire, which has fired in data. The decision record still shows the stale 410 reading as holding, a governance gap.  
  Actors: operations. Data: `instrument_readings.csv#brno-assembly-hours-4`, `decisions.csv#brno-assembly`, `headcount_monthly.csv#Brno`, `LEDGER:brno`, `LEDGER:instrument_drift`
- **F7 [interaction, medium, round 1]** Lost-on-price share has risen to 42.9% monthly from 30% in October, moving away from the 25% gate. Price protection may not reverse it, because Tallgrass also wins on lead time.  
  Actors: us_competitor, sales_org. Data: `us_lost_deals_price_share_monthly.csv`, `us_pipeline_deals.csv#summary`, `LEDGER:lost_on_price_share_pct_monthly`
- **F8 [interaction, medium, round 1]** Targeted US concessions and the Singapore time shift can lift US win rate, but cutting SEA effort and redirecting selling time may leave the SEA allocation without selling capacity.  
  Actors: sales_org. Data: `decisions.csv#spearhead-southeast-asia`, `incentive_plan_2027.csv#Sales leadership bonus`
- **F9 [weakness, medium, round 1]** Harbor Ridge's US volume growth has been negative in most recent months and its rebate is zero. It asks for price protection on Juniper Reach accounts and a surcharge review, and will steer deals to Tallgrass if unanswered by end-January.  
  Actors: harbor_ridge, us_competitor. Data: `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`
- **F10 [opportunity, medium, round 2]** Hold-price answers on US-SEP-2608 and US-SEP-2609 keep two orders, but their ship dates sit near the checkpoint. US-SEP-2611 ship timing is at risk if Brno hours stay below the tripwire.  
  Actors: us_customers, operations. Data: `us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2609`, `us_separator_orders_open.csv#US-SEP-2611`
- **F11 [weakness, medium, round 3]** Lapsed US service contracts are paused until discounts are offered, so renewal discount asks add to the price-protection cost. Assumption: the 6% gate governs, so the 5% tripwire needs a fix.  
  Actors: us_customers. Data: `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`
- **F12 [weakness, low, round 2]** Gate thresholds differ: the decision tripwire uses 5% duty, while the gate uses 6%. Align them before the checkpoint so the release rule is unambiguous.  
  Actors: trade_policy. Data: `decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`

## Decision points

- **Answer Harbor Ridge's written price-protection and surcharge request on the Juniper Reach accounts** by 2027-01-31, on signal: Harbor Ridge's end-January deadline and any further slip of US-SEP-2604
- **Require and approve the written SEA local service response plan, with named HCMC coverage, before releasing SEA volume** by 2027-02-28, on signal: SEA buyers' shortlist requirement and the regional rival's HCMC service centre
- **Release the held budget at the February checkpoint: default to SEA, or switch to the US if a trigger fires** by 2027-02-28, on signal: Duty, tariff-end probability and lost-on-price readings against the gate
- **Fix the stale Brno tripwire record and confirm the hours are back above 400 per week** by 2026-12-31, on signal: Weekly Brno US separator hours versus the 400 tripwire
- **Align the 2027 incentive plan with the SEA default, including an SEA accelerator or new-hire commission path** by 2026-12-31, on signal: SEA quotas carry no accelerator and new hires earn nothing for six months

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| What tariff does the US charge on EU process equipment? | The US trade bulletin | below 10 | 10 to 15 | 15 or more | Tariff reaches 10% (gate uses 6%; align with the 5% decision tripwire) |
| Probability that US tariffs on EU goods end within 12 months | Prediction market price, public | below 40 | 40 to 70 | 70 or more | Above 70% (proposal) |
| Share of lost US deals lost on price | US pipeline lost-deal reasons, monthly | below 25 (gate threshold) | 25 to 30 (assumption: band set by the October reading) | 30 or more | Each monthly pipeline read before the February checkpoint |
| Brno US separator assembly hours per week | brno_assembly_hours_weekly.csv, read weekly to Aino Niemi | 400 or more per week | below 400 with a funded backfill in place | below 400 at a checkpoint or ship date | Each weekly read; replace the stale 410 record now |

## How to strengthen the move

- Write the SEA local service response plan now, with named HCMC coverage, so it is ready before the end-February deadline.
- Pair the SEA default with an SEA accelerator or new-hire commission path, so selling capacity exists to use the funds.
- Answer Harbor Ridge's price-protection and surcharge request before end-January to keep its effort at 100 and slow the Tallgrass shift.
- Fix the Brno tripwire record and re-read hours weekly, so the gate uses current data.
- Cost the price-protection exposure on the four open accounts before granting it, and set one duty threshold across the decision and the gate.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 384,918,843 | +0.36M | +0.36M |
| After round 1 | 381,397,933 | -3.52M | -3.16M |
| After round 2 | 380,997,284 | -0.40M | -3.56M |
| After round 3 | 379,130,438 | -1.87M | -5.43M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +358,322 |
| 1 | us_competitor | `us_win_rate_pct` | -1,874,360 |
| 1 | sea_competitor | `sea_volume_change_pct` | -334,319 |
| 1 | us_customers | `us_win_rate_pct` | -1,057,937 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -181,861 |
| 1 | sea_customers | `sea_volume_change_pct` | -782,621 |
| 1 | sales_org | `us_win_rate_pct` | +1,108,147 |
| 1 | sales_org | `sales_effort_sea_index` | -398,866 |
| 1 | operations | `brno_us_hours_week` | +906 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | us_competitor | `us_win_rate_pct` | +0 |
| 2 | sea_competitor | `sea_volume_change_pct` | -304,523 |
| 2 | us_customers | `us_service_renewal_rate_pct` | +83,023 |
| 2 | sea_customers | `sea_volume_change_pct` | +304,523 |
| 2 | sales_org | `us_win_rate_pct` | -483,564 |
| 2 | operations | `brno_us_hours_week` | -109 |
| 3 | us_customers | `us_win_rate_pct` | +0 |
| 3 | sea_customers | `sea_volume_change_pct` | -267,031 |
| 3 | sales_org | `us_win_rate_pct` | +414,068 |
| 3 | operations | `brno_us_hours_week` | +3,698 |
| 3 | vireon | `sea_spend_eur_m` | -2,017,580 |
| | **Total** | | **-5,430,083** |

By actor: vireon -2.02M; us_competitor -1.87M; us_customers -1.16M; sea_customers -0.75M; sea_competitor -0.64M; operations +0.00M; vireon_move +0.36M; sales_org +0.64M

Lever effects: 29 valid, 0 invalid (100.0% valid); control tried 2 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 8 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: none.

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,523,452; Southeast Asia EUR 1,350,805.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps its current US selling effort (no cut, no expansion) and formally asks Vireon to grant price protection on the four open separator accounts flagged on 2026-10-22, with a decision requested before the February 2027 checkpoint. It shifts its own pitch toward US lifecycle service contracts and pumps. (`harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-11-16-34`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices flat through Q1 2027 (no further increase after the 2% rise) and offers 8-week lead-time commitments to Vireon's open US accounts, starting December 2026. Sales leads with the two-plant capacity and 8-week delivery. (`us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: Within Dec 2026 to Feb 2027, our Singapore, Jakarta and HCMC teams lock in multi-year distributor renewals and offer utilities bundled service-contract pricing. We hold list price at par and add application-support visits for named utility accounts. (`events_log.csv#2026-11-16-34`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2025-11-12-10`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: Within three months, our US purchasing team (Hazelwick and Mistlewick) formally requests price protection on open separator orders US-SEP-2608 and US-SEP-2609 before the Feb-March 2027 ship dates, and conditions acceptance on a duty-sharing or hold-price answer. Renewal talks on lapsed service contracts restart only with discounts. (`us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2609`, `us_separator_orders_open.csv#US-SEP-2604`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Over the next three months, our procurement teams in Singapore, Jakarta and Ho Chi Minh City will shortlist Vireon only where it can show a local service path and named local references. We will ask Vireon for a written local service response plan by end-February 2027, and we will keep at least one regional competitor with a Ho Chi Minh City service centre in every active tender. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `decisions.csv#spearhead-southeast-asia`, `incentive_plan_2027.csv#Southeast Asia new hires`)
- **Trade policy and regulators (US, EU, ASEAN)**: No change to US duties on EU process equipment or pumps in Dec 2026 to Feb 2027. Keep the 15% rate and publish no new US duty measure. Continue monthly trade-bulletin readings and keep SEA trade-agreement tariffs at current levels. (`tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `instruments.csv#tariff-rate`, `us_tariffs_end_probability_daily.csv#monthly`)
- **Vireon's sales organisation (sales director and regional teams)**: Shift the Singapore-led selling time toward US deals and approve targeted US price concessions, starting month 0 (Dec 2026). Cut SEA selling effort to 85 from month 0 and fund US discounts on competitive deals. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations keeps the Brno US separator line above its 400 hours/week tripwire. From December, Brno backfills the two November fitter departures, sequences US-SEP-2604 (780 hours, ship 2027-01-15) first, and reports weekly hours to Aino Niemi. No price-protection or surcharge changes are made in this round. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`)

*World update:* Checkpoint gate reads 2026-11-23: duty 15.1% (need <6%), tariff-end probability 27% (need ≥70%), lost-on-price 42.9% (need <25%). No trigger fires, so the EUR 3.5M goes to Southeast Asia by default. Brno US hours are 376, below the 400 tripwire. Assumption: the 6% gate threshold differs from the 5% decision tripwire.
- Chain trade_policy -> us_customers -> us_competitor -> harbor_ridge: Holding 15% duty keeps the 12% surcharge and margin gap. Customers demand price protection, and Tallgrass uses lead time to win contested deals. Harbor Ridge's commission falls, so it pushes harder for price protection.
- Chain sales_org -> sea_customers -> sea_competitor: Commission on US bookings pulls selling effort from SEA (index -15). SEA buyers already want local service proof, and the competitor defends with contracts. SEA volume is squeezed from both sides.
- Chain operations -> us_customers -> sales_org: Brno hours below 400 put the 2027-01-15 ship of US-SEP-2604 at risk. Late ship dates strengthen the customers' price-protection and alternative-quote push, which feeds the discount-led US effort.

*Surprise for next round:* Brno hours stay below 400 through December and US-SEP-2604 slips past its 2027-01-15 ship date, prompting Juniper Reach to join price-protection talks. (plausible because: Brno was 376 in the latest week with three of the last four weeks below 400, and two fitters leave in November; backfill starts in December.)

*Vireon responds:* Grant price protection on the four open US separator accounts, keep EUR 2.5M in Southeast Asia, and hold EUR 3.5M to the February 2027 checkpoint.. Change course if: At the February checkpoint any gate trigger fires (duty below 6%, tariff-end probability 70% or more, or lost-on-price below 25%), or Brno hours stay below 400 in January, moving the EUR 3.5M to Harbor Ridge.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge holds US selling effort at index 100 from December through February. It moves its pitch to lifecycle service contracts and pumps. It asks Vireon in writing to extend price protection to the Juniper Reach accounts and to review the 12% pump surcharge before the February checkpoint. (`company_profile.csv#Harbor Ridge commercial model`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-10-22-26`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `decisions.csv#spearhead-southeast-asia`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass keeps US list prices flat through Q1 2027 and offers 8-week lead-time commitments to open US accounts from December 2026. Its sales team targets Vireon's US accounts with delayed separator orders, including US-SEP-2604, using two-plant capacity and 8-week delivery. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: From Dec 2026 to Feb 2027, our Singapore, Jakarta and HCMC teams lock multi-year distributor renewals, offer bundled utility service-contract pricing, hold list price at par, and run application-support visits at named utility accounts. We keep our HCMC service centre in every active tender. (`events_log.csv#2026-02-01-11`, `events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Price position against local competitors`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: Hazelwick (US-SEP-2608) and Mistlewick (US-SEP-2609) accept Vireon's price protection and keep their orders with Vireon. Juniper Reach (US-SEP-2604) joins the price-protection talks and asks for a written revised ship date. Renewals stay paused until Vireon offers discounts. Tallgrass 8-week lead-time quotes are kept as a fallback for new deals. (`us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2609`, `us_separator_orders_open.csv#US-SEP-2604`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Our Singapore, Jakarta and HCMC procurement teams keep Vireon on tender shortlists only if it shows a local service path and named local references. We will require a written local service response plan by end-February 2027 and keep one regional competitor with an HCMC service centre in every active tender. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `decisions.csv#spearhead-southeast-asia`, `assumptions.csv#sea-demand`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold policy unchanged through Dec 2026 to Feb 2027: keep US duty at 15% on EU process equipment and pumps, publish no new US duty measure, keep Singapore and Vietnam EU-made pump tariffs at 0.0% under trade agreements, and keep monthly trade-bulletin readings running. (`events_log.csv#2026-11-16-34`, `instruments.csv#tariff-rate`, `instruments.csv#tariffs-end-probability`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `decisions.csv#spearhead-southeast-asia`, `us_tariffs_end_probability_daily.csv#monthly`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales director keeps SEA selling effort at 85 and redirects the Singapore-led time toward US competitive deals from December. Targeted US concessions go only to deals where a price loss is likely, and Harbor Ridge is asked for a lifecycle-service pitch. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations backfills the two November Brno fitter departures in December, adds overtime and sequencing to lift US separator assembly hours back above the 400/week tripwire by January, sequences US-SEP-2604 (780 hours) first, and reports weekly hours to Aino Niemi. No new surcharge or price-protection change from operations. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `meetings.csv#brno-capacity`)

*World update:* Gate at 2026-11-23: duty 15.1% (need <6%), tariff-end 27% (need ≥70%), lost-on-price 42.9% (need <25%). No trigger fires, so EUR 3.5M defaults to SEA. Brno US hours are 376, below 400 for three weeks. The Brno instrument still reads 410 (2026-10-19) and is stale. Assumption: start_month 3 means March 2027.
- Chain operations -> us_competitor -> us_customers -> harbor_ridge: Brno hours below 400 and the US-SEP-2604 slip let Tallgrass target delayed orders with 8-week offers. Juniper Reach joins price-protection talks, and Harbor Ridge asks to extend protection.
- Chain sales_org -> sea_customers -> sea_competitor: SEA effort cut to 85 while Singapore time moves to US deals. SEA buyers drop Vireon without service proof, and competitors lock distributors and bundled service into the gap.
- Chain trade_policy -> us_competitor -> sales_org -> us_customers: Holding the 15% duty keeps Vireon's US price gap open. Tallgrass holds list flat, so Vireon's concessions and price protection shift margin: 31.0% at 5% duty versus 18.0% at 15%.
- Chain sales_org -> harbor_ridge -> sales_org: The sales director's bonus is 60% weighted on Harbor Ridge US bookings, and the 3% rebate on US growth is paid from the international budget. Growth in the US draws down the SEA spearhead budget.

*Surprise for next round:* Juniper Reach moves US-SEP-2604 (EUR 496,000 list) to Tallgrass's 8-week offer after the slip past 2027-01-15, removing EUR 381,920 net revenue from Vireon's US book. (plausible because: The 2604 slip is already past its ship date, Juniper Reach has joined price-protection talks, and Tallgrass targets delayed orders with 8-week offers.)

*Vireon responds:* Stay the course: hold EUR 3.5M to the Feb 2027 checkpoint, default to SEA, no lever changes now.. Change course if: Any gate fires at the February checkpoint (duty below 6%, tariff-end at 70% or more, or lost-on-price below 25%), or confirmed Brno hours stay below 400 with the backfill failing.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge holds US selling effort at index 100 from December through February and keeps pitching lifecycle service contracts and pumps. Before the February checkpoint it asks Vireon in writing to extend price protection to the Juniper Reach accounts and to review the 12% pump surcharge. If neither is answered by end-January, it cuts effort and steers new US deals toward Tallgrass. (`harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices flat through Q1 2027 and keeps 8-week lead-time commitments open from December 2026. Our sales team keeps targeting Vireon's delayed US separator accounts, starting with US-SEP-2604, using two-plant capacity. We make no new price move in the next three months. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `events_log.csv#2025-07-01-5`)
- **Regional pump makers in Southeast Asia**: Our Singapore, Jakarta and HCMC teams lock multi-year distributor renewals and bundled utility service-contract pricing from Dec 2026 to Feb 2027. We hold list at par, run application-support visits at named utility accounts, and keep our HCMC service centre in every active tender. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: Vireon's US customers hold their renewals paused until Vireon offers discounts. Purchasing (Hazelwick, Mistlewick, Juniper Reach) keeps US-SEP-2608 and US-SEP-2609 with Vireon. New US deals with late Vireon delivery move to Tallgrass's 8-week quotes from December. (`us_separator_orders_open.csv#US-SEP-2604`, `us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2609`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Jakarta and HCMC procurement keep Vireon on shortlists only with a shown local service path and named local references. We require a written local service response plan by end-February 2027, keep one HCMC-service-centre competitor in every active tender, and hold back new SEA volume until the plan arrives. Total SEA volume effect moves from -3 to -5 from March 2027. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_budget.csv#Application engineering for local water utilities`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US trade policy unchanged through Feb 2027: keep the 15% duty on EU process equipment and pumps, publish no new US duty measure, keep Singapore and Vietnam EU-made pump tariffs at 0.0%, and keep monthly trade-bulletin readings running. (`tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `instruments.csv#tariff-rate`, `instruments.csv#tariffs-end-probability`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales director keeps SEA effort at 85 and moves Singapore-led selling time to US competitive deals from December 2026. Targeted US concessions go only to deals with likely price loss, with Harbor Ridge asked for a lifecycle-service pitch. No broad discounting. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations backfills the two November Brno fitter departures and adds overtime and sequencing to lift US separator assembly hours above 400/week by January. US-SEP-2604 (780 hours) stays first in sequence. Weekly hours go to Aino Niemi, and Brno hours are re-read for the tripwire. (`decisions.csv#brno-assembly`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `us_separator_orders_open.csv#US-SEP-2610`, `us_separator_orders_open.csv#US-SEP-2611`, `instrument_readings.csv#brno-assembly-hours-4`, `meetings.csv#brno-capacity`)

*World update:* Gate at 2026-11-23 misses all three triggers: duty 15.1% (need <6%), tariff-end 27% (need ≥70%), lost-on-price 42.9% (need <25%). EUR 3.5M defaults to Southeast Asia. Brno US hours are 376, below the 400 tripwire, which has fired in data while the decision record still reads holding.
- Chain operations -> us_customers -> sea_customers: Brno hours below 400 delayed US-SEP-2604 and cost the Juniper Reach account. Vireon's US delivery credibility is weak, so buyers move new work to Tallgrass and sales effort is pulled toward US concessions.
- Chain harbor_ridge -> us_customers -> sales_org: Price-protection requests on four accounts spread to Juniper Reach and into a request to review the 12% surcharge. Harbor Ridge ties effort to these answers, and sales concessions widen margin cost.
- Chain sales_org -> sea_customers -> sea_competitor: The sales director cuts SEA effort to 85 and moves Singapore time to the US. SEA buyers need a local service plan by end-February, while the regional rival locks distributors and bundles service. SEA shortlisting weakens from both sides.
- Chain trade_policy -> us_customers -> tallgrass: Holding the 15% duty keeps the US price gap, so lost-on-price persists. Tallgrass's flat prices and 8-week quotes take the delayed orders that buyers were willing to move.

*Vireon responds:* Stay the course: hold EUR 3.5M to the Feb 2027 checkpoint and default to SEA. Fix the stale Brno tripwire record now.. Change course if: Brno US hours stay below 400 after January re-read, or any gate trigger fires at the Feb checkpoint (duty below 6%, tariff-end 70%+, or lost-on-price below 25%).
