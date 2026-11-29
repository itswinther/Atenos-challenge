# Proven Play debrief: Stage the 2027 spearhead budget: EUR 2.5M to Southeast Asia now, EUR 3.5M held to a February 2027 checkpoint

Run `cmp-staged-s7-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 7.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** The EUR 3.5M default routes to SEA sales expansion, but SEA hiring and quotas are frozen until February, and new SEA hires earn no commission for six months. Routed money cannot be spent as written.  
  Actors: sales_org, sea_customers. Data: `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`
- **F2 [interaction, high, round 1]** Incentives pull effort toward the US. The sales director's bonus is weighted 60% on US bookings through Harbor Ridge, and the 1.5x accelerator applies only to North America, against the stated SEA spearhead.  
  Actors: sales_org. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`
- **F3 [weakness, high, round 1]** US duty exposure is material. Margin on the open US separator orders falls from LEDGER:us_separators_at_5pct to LEDGER:us_separators_at_15pct, and Vireon is importer of record, so it absorbs the duty.  
  Actors: trade_policy, us_customers, harbor_ridge. Data: `LEDGER:us_separators_at_5pct`, `LEDGER:us_separators_at_15pct`, `company_profile.csv#Harbor Ridge commercial model`, `us_separator_orders_open.csv#US-SEP-2604`
- **F4 [weakness, high, round 1]** Brno US assembly hours are below the 400 tripwire in the latest week and the tripwire has fired, yet the decision still reads holding from an October reading. Juniper Reach and Hazelwick ship dates are at risk.  
  Actors: operations, us_customers. Data: `brno_assembly_hours_weekly.csv`, `instrument_readings.csv#brno-assembly-hours-4`, `decisions.csv#brno-assembly`, `us_separator_orders_open.csv#US-SEP-2608`, `LEDGER:brno`, `LEDGER:instrument_drift`
- **F5 [weakness, medium, round 1]** Lost-on-price share is far above the 25% threshold. Price protection on four accounts removes only part of the gap, and lead time and local plants become the main loss drivers.  
  Actors: harbor_ridge, us_competitor. Data: `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-10-22-26`, `LEDGER:lost_on_price_share_pct_monthly`
- **F6 [opportunity, medium, round 1]** Harbor Ridge is insulated from duty because its commission is on list value. It holds effort at 100 and asks for no added surcharge, which keeps contested-account time in Vireon's favour.  
  Actors: harbor_ridge. Data: `company_profile.csv#Harbor Ridge commercial model`, `spearhead_market_comparison.csv#Price position against local competitors`
- **F7 [opportunity, high, round 1]** SEA tariffs on EU-made pumps are 0% under trade agreements against 15% for the US, so SEA pricing at par can win on delivered price. The Ho Chi Minh City rival already has a service centre, so Vireon must name local coverage quickly.  
  Actors: sea_customers, sea_competitor, trade_policy. Data: `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `events_log.csv#2026-02-01-11`
- **F8 [weakness, low, round 1]** The move's duty threshold does not match the decision record's threshold. The rule needs one number before the February checkpoint.  
  Actors: trade_policy. Data: `decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`
- **F9 [interaction, medium, round 3]** SEA award deferrals run to the same February 2027 checkpoint that reviews the held budget. If named distributors, service coverage and references are not shown by then, the SEA case and the rule's evidence weaken together.  
  Actors: sea_customers, trade_policy. Data: `events_log.csv#2026-02-01-11`, `instruments.csv#tariff-rate`
- **F10 [interaction, medium, round 3]** Price is the largest loss reason. Sales concessions and Tallgrass price pressure act on the same lever, so concessions may be matched with no net gain in win rate.  
  Actors: us_competitor, sales_org. Data: `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`
- **F11 [weakness, medium, round 2]** Two SEA levers act on the same volume metric, so the SEA volume loss may be counted twice in the model.  
  Actors: sea_competitor, sea_customers. Data: `spearhead_market_comparison.csv#Price position against local competitors`
- **F12 [weakness, low, round 2]** Data conflict: orders 2608 and 2609 show price protection not requested, yet their buyers say they demand it in writing. Exposure on those two orders is uncertain.  
  Actors: us_customers. Data: `us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2609`

## Decision points

- **Restore Brno US assembly hours to 400 per week and correct the brno-assembly status from holding to fired.** by Now, before the December 2026 price-protection decisions, on signal: Weekly Brno US hours below 400 (latest 376) and the stale October 410 reading
- **Whether to grant written price protection on Hazelwick and Mistlewick.** by Mid-December 2026, on signal: Harbor Ridge and US buyers' written requests; Juniper Reach firm ship date
- **Unfreeze SEA hiring or quotas, or change the SEA spend route, so the held or routed EUR 2.5M can be deployed.** by Mid-January 2027, before SEA distributor renewals close, on signal: SEA hiring freeze still in place and new-hire commission terms unchanged
- **Release the EUR 3.5M to the US or to SEA sales expansion, using one duty threshold.** by End of February 2027 checkpoint, on signal: The three tripwires: US duty, tariff-end probability, lost-on-price share
- **Rebalance the sales director's bonus and the accelerator toward SEA bookings.** by Q1 2027, on signal: Share of bookings from US versus SEA in the incentive plan

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| Is the effective US duty rate on EU dosing-pump imports below the single agreed threshold? | instruments.csv#tariff-rate and decisions.csv#spearhead-southeast-asia | Below the agreed threshold (decision record uses 5%) | Above threshold but with a credible path down | 15.1% on 2026-11-04, the current reading | Each 31-day tariff bulletin and the February 2027 checkpoint |
| Is the probability that US tariffs end within 12 months at or above the move's 70% threshold? | LEDGER:tariffs_end_probability_pct | 70% or more | Rising but below 70% | 27% at 2026-11-23 and 31% at 2026-11-15, both below 70% | February 2027 checkpoint |
| Is the share of lost US deals lost on price below 25%? | LEDGER:lost_on_price_share_pct_monthly and us_pipeline_deals.csv#summary | Below 25% | Falling but still above 25% | 42.9% at 2026-11-23 and 30% in October, both above 25% | February 2027 checkpoint |
| Are Brno US assembly hours at or above the 400 per week tripwire? | brno_assembly_hours_weekly.csv and instrument_readings.csv#brno-assembly-hours-4 | 400 or more per week, sustained for four weeks | Below 400 but rising week on week | 376 in the latest week and three of the last four weeks | Weekly, starting now, not at the checkpoint |

## How to strengthen the move

- Fix the routing rule first: make SEA money spendable by changing the hiring freeze and the new-hire commission terms, or route the money to named SEA distributor and service spend.
- Restore Brno hours to 400 per week now, with Juniper Reach first and Hazelwick second, and correct the stale brno-assembly status in the decision record.
- Name SEA distributors, service coverage and references before the February checkpoint so deferred awards can move and the SEA evidence holds.
- Change the sales director's bonus weighting so SEA bookings count, and avoid new US surcharges that would push Harbor Ridge time to competing lines.
- Assumption: the 6% duty threshold in the move is not in the facts; the decision record uses 5%. Pick one before the checkpoint. The February 2027 checkpoint date is taken from the move.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 384,918,843 | +0.36M | +0.36M |
| After round 1 | 383,280,420 | -1.64M | -1.28M |
| After round 2 | 381,636,397 | -1.64M | -2.92M |
| After round 3 | 381,341,186 | -0.30M | -3.22M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +358,322 |
| 1 | us_competitor | `us_win_rate_pct` | -919,728 |
| 1 | sea_competitor | `sea_volume_change_pct` | -501,478 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -129,387 |
| 1 | sea_customers | `sea_volume_change_pct` | -872,117 |
| 1 | sales_org | `us_win_rate_pct` | +919,728 |
| 1 | sales_org | `sales_effort_sea_index` | -262,972 |
| 1 | operations | `brno_us_hours_week` | +127,531 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | us_competitor | `us_win_rate_pct` | -385,882 |
| 2 | sea_competitor | `sea_volume_change_pct` | -307,364 |
| 2 | sea_customers | `sea_volume_change_pct` | -307,364 |
| 2 | sales_org | `us_win_rate_pct` | -393,326 |
| 2 | sales_org | `sales_effort_sea_index` | -250,087 |
| 2 | operations | `brno_us_hours_week` | +0 |
| 3 | us_competitor | `us_win_rate_pct` | +0 |
| 3 | sales_org | `us_win_rate_pct` | +0 |
| 3 | sales_org | `sales_effort_sea_index` | -242,831 |
| 3 | operations | `brno_us_hours_week` | -52,379 |
| | **Total** | | **-3,219,335** |

By actor: us_competitor -1.31M; sea_customers -1.18M; sea_competitor -0.81M; sales_org -0.23M; us_customers -0.13M; vireon +0.00M; operations +0.08M; vireon_move +0.36M

Lever effects: 26 valid, 0 invalid (100.0% valid); control tried 0 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 6 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: none.

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,571,255; Southeast Asia EUR 1,066,519.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps US selling effort at 100 and does not cut Vireon pipeline coverage. In December 2026 it sends Vireon a written request to release price protection to the four accounts that asked on 2026-10-22, and asks that the held EUR 3.5M be reviewed against the US tripwires at the February 2027 checkpoint. (`harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `decisions.csv#spearhead-southeast-asia`)
- **Tallgrass Pump Works and other US local makers**: Hold US list prices flat through Q1 2027 (no new increase after the 2% in March 2026), and push our 8-week lead time and second US plant into Vireon-contested accounts, led by our US sales team starting December 2026. (`events_log.csv#2026-11-16-34`, `events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Regional pump makers in Southeast Asia**: Over Dec 2026 to Feb 2027, my Singapore, Jakarta and Ho Chi Minh City teams lock in top distributors with renewals and volume rebates by mid-January 2027, and put application engineers on utility accounts before Vireon's EUR 0.8M engineering spend lands. I hold list price at par. (`spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-02-01-11`)
- **Vireon's US customers (water utilities, food processors)**: Over Dec 2026 to Feb 2027, as Hazelwick (US-SEP-2608) and Mistlewick (US-SEP-2609) buyers, we demand written price protection on both open orders before Vireon's February checkpoint, and we renew no US service contract without a discount. (`us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2609`, `us_separator_orders_open.csv#US-SEP-2604`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Over Dec 2026 to Feb 2027, we keep Vireon on the shortlist for SEA dosing and process-pump tenders but defer large award decisions until it names local distributor and service coverage and provides SEA references. We also run parallel evaluation with the regional pump maker that has a Ho Chi Minh City service centre. (`spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `company_profile.csv#Southeast Asia`, `events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Trade policy holds: no change to the US duty on EU process equipment or EU pumps (both 15%) through the February 2027 checkpoint, and no new EU-US or ASEAN preference announced. Announcement timing stays unchanged. (`decisions.csv#spearhead-southeast-asia`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `instruments.csv#tariff-rate`, `us_tariffs_end_probability_daily.csv#monthly`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales director redirects Q1 2027 selling time from Southeast Asia to US deals through Harbor Ridge, and offers targeted US price concessions to win pending deals. SEA hiring stays frozen and SEA quotas stay flat until the February checkpoint. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia new hires`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations protects the three open US separator orders by restoring Brno US assembly hours toward the 400/week tripwire, starting with backfilling the two fitters leaving in November and prioritising Juniper Reach (US-SEP-2604, 780 hours, ship 2027-01-15). Tampere is not asked to absorb US assembly. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `us_separator_orders_open.csv#US-SEP-2611`, `us_separator_orders_open.csv#US-SEP-2610`)

*World update:* At the 2026-11-23 check, all three held-budget tripwires are unmet: US duty 15.1%, tariff-end probability 27%, lost-on-price share 42.9%. Under the stated rule the EUR 3.5M goes to Southeast Asia sales expansion, not the US. The Brno hours tripwire has fired in data (376 vs 400) while the decision still reads holding.
- Chain trade_policy -> us_customers -> sales_org: Duty held at 15% cuts open-order margin from 31.0% to 18.0%, so US buyers demand price protection and sales offers concessions. That lifts win rate but cuts margin on the deals it wins.
- Chain sales_org -> sea_customers -> sea_competitor: The bonus weighted 60% to US bookings and frozen SEA hiring cut SEA effort. Customers defer awards without local service proof, and the competitor locks distributors, so SEA volume slips on two fronts.
- Chain us_competitor -> harbor_ridge -> sales_org: Tallgrass holds price and pushes 8-week lead times into contested deals. Harbor Ridge sees pipeline loss and asks for the held EUR 3.5M to be reviewed at the checkpoint, pulling sales effort back to the US.
- Chain operations -> us_customers -> harbor_ridge: Brno hours below 400 threaten the Jan-Mar 2027 ship dates on the open US orders. Late shipments would hit buyers' protection requests and Harbor Ridge's US pipeline.

*Surprise for next round:* Harbor Ridge's written price-protection request is accepted for the four accounts on 2026-10-22, and Juniper Reach's Brno build slips past its 2027-01-15 ship date. (plausible because: Harbor Ridge already asked for price protection in writing, Juniper Reach has requested it, and Brno hours are below 400 with fitters leaving.)

*Vireon responds:* Keep EUR 2.5M in SEA and hold EUR 3.5M. Grant price protection to the four US accounts, and restore Brno hours toward 400 per week.. Change course if: Brno hours stay below 400 for two more weeks, or tariff-end probability reaches 70%, or US duty falls below 6%. Any of these triggers a checkpoint review.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge holds US selling effort at 100 from December 2026 and does not cut pipeline coverage. It asks Vireon in writing to keep list price on the four price-protection accounts and to hold the US pump surcharge at 12% through the February 2027 checkpoint. If Vireon adds surcharges, Harbor Ridge shifts contested-account time toward competing lines. (`events_log.csv#2026-10-22-26`, `harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass Pump Works holds US list prices flat through Q1 2027, with no price cuts. From December 2026, our US sales team targets Vireon-contested open deals led by 8-week lead time and our second US plant, prioritising the accounts where Vireon has just granted price protection. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `events_log.csv#2025-07-01-5`, `events_log.csv#2026-03-01-12`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Regional pump makers in Southeast Asia**: Dec 2026 to Jan 2027: renew top SEA distributors with volume rebates by mid-January 2027, and move application engineers onto utility accounts before Vireon's EUR 0.8M engineering spend lands. Hold list price at par. (`events_log.csv#2026-02-01-11`, `events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Price position against local competitors`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: Accept Vireon's price protection in writing for Hazelwick (US-SEP-2608) and Mistlewick (US-SEP-2609) by mid-December. Hold the service renewal discount condition, keep the existing -1.5 renewal effect, and press Vireon for a firm Juniper Reach (US-SEP-2604) ship date. No volume or win-rate moves. (`us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2609`, `us_separator_orders_open.csv#US-SEP-2604`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`)
- **Water utilities and food processors in Southeast Asia**: Our water utility and food processor buyers defer large SEA dosing and process-pump award decisions from December 2026 to the February 2027 checkpoint. We keep Vireon shortlisted but require named local distributor and service coverage and SEA references before any award. We run the parallel evaluation with the regional maker that has a Ho Chi Minh City service centre. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold the US duty on EU process equipment and EU pumps at 15% and make no new EU-US or ASEAN preference announcement through the February 2027 checkpoint. Announcement timing stays unchanged. (`spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `instruments.csv#tariff-rate`, `us_tariffs_end_probability_daily.csv#monthly`, `events_log.csv#2026-11-16-34`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org redirects Q1 2027 selling time from Southeast Asia to US deals run through Harbor Ridge. It offers targeted US price concessions on pending deals, and SEA hiring and quotas stay flat. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations backfills the two Brno separator fitters who left in November, then raises US assembly hours from 388 to 400 per week by March 2027. Juniper Reach (US-SEP-2604, 780 hours) gets first call on those hours to protect its 2027-01-15 ship date, and Tampere stays off US assembly. (`decisions.csv#brno-assembly`, `headcount_monthly.csv#Brno`, `instrument_readings.csv#brno-assembly-hours-4`, `us_separator_orders_open.csv#US-SEP-2604`, `meetings.csv#brno-capacity`)

*World update:* At the 2026-11-23 check, all three held-budget tripwires are unmet: US duty 15.1%, tariff-end probability 27%, lost-on-price 42.9%, so the EUR 3.5M routes to Southeast Asia. Brno US hours are 376 against a 400 tripwire, which is not a routing rule but is armed and fired in the data.
- Chain operations -> us_customers -> harbor_ridge -> us_competitor: Brno hours below 400 slip Juniper Reach, which strains US customer patience. Price protection and list-price holds keep Harbor Ridge steady, so Tallgrass pushes lead time into the protected accounts, where Vireon's remaining edge is thin.
- Chain trade_policy -> tripwires -> sales_org -> sea_customers -> sea_competitor: Unchanged 15% duty keeps the US tripwire unmet, so EUR 3.5M routes to SEA. The sales org freezes SEA hiring and quotas, so SEA buyers defer awards to February while the regional maker locks distributors, compounding SEA volume losses.
- Chain sales_org -> us_customers -> harbor_ridge: The 60% US-weighted bonus pushes effort and price concessions into US pending deals. Concessions cut price realisation while Harbor Ridge asks to hold the 12% surcharge, so the two requests pull Vireon's price stance in opposite directions.
- Chain us_customers -> us_service -> operations: Service renewals stay conditional on discounts and Rookmere lapsed after a discount request. A Juniper Reach slip adds to that pressure, so the renewal base is exposed while Brno capacity is still being rebuilt.

*Surprise for next round:* Hazelwick (US-SEP-2608, 810 hours, planned ship 2027-02-26) slips past its ship date because Brno hours stay below 400, so a second US order misses its date at the February checkpoint. (plausible because: Brno hours have been below 400 for three weeks, headcount fell to 373, and Juniper Reach already holds first call on capacity.)

*Vireon responds:* Stay the course: EUR 2.5M to Southeast Asia now, EUR 3.5M held, four price-protection accounts kept, Brno hours restored toward 400.. Change course if: Brno hours stay below 400 into February, or lost-on-price falls below 25%, or tariff-end probability reaches 70%, or the US duty falls below 6%.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge holds US selling effort at 100 from December 2026 and keeps pipeline coverage. It asks Vireon in writing to keep list price on the four price-protection accounts and hold the 12% US pump surcharge through the February 2027 checkpoint. No new lever effect. (`harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `events_log.csv#2026-10-22-26`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass Pump Works holds US list prices flat through Q1 2027 with no cuts. From December 2026 our US sales team targets Vireon-contested open deals, starting with the accounts where Vireon has just granted price protection. We lead with our 8-week lead time and second US plant. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: Hold SEA list price at par and keep the Singapore, Jakarta and Ho Chi Minh City teams on renewals and volume rebates with top distributors. Move application engineers onto utility accounts June–August 2027, before Vireon's EUR 0.8M engineering spend lands. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: Purchasing (US water utility and food processor buyers): by mid-December 2026, accept Vireon's price protection in writing for Hazelwick (US-SEP-2608) and Mistlewick (US-SEP-2609) only if issued as written commitments. In January, press Vireon for a firm Juniper Reach (US-SEP-2604) ship date. Keep service renewals conditional on a discount. No volume or win-rate moves. (`us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2609`, `us_separator_orders_open.csv#US-SEP-2604`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Our SEA water utility and food processor buyers keep Vireon shortlisted but defer large dosing and process-pump awards from Dec 2026 to the February 2027 checkpoint. We will not award until Vireon names local distributor and service coverage and provides SEA references. We continue the parallel evaluation with the regional maker that has a Ho Chi Minh City service centre. (`decisions.csv#spearhead-southeast-asia`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Trade policy holds: keep the US duty on EU process equipment and EU pumps at 15% and make no new EU-US or ASEAN preference announcement through the February 2027 checkpoint. Announcement timing stays unchanged. (`decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `instruments.csv#tariffs-end-probability`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `events_log.csv#2026-11-16-34`)
- **Vireon's sales organisation (sales director and regional teams)**: Shift Q1 2027 selling time from Southeast Asia to US deals run through Harbor Ridge. Offer targeted US price concessions on pending deals only, with no new US surcharges. Keep SEA hiring frozen and SEA quotas flat until the February 2027 checkpoint. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `company_profile.csv#Spearhead market budget 2027`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations backfills the two Brno separator fitters who left in November and restores US assembly hours from 376 to 400 per week by March 2027. Juniper Reach (US-SEP-2604, 780 hours) gets first call, then Hazelwick. Tampere stays off US assembly. Operations reopens the brno-assembly tripwire review now, not at the checkpoint. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`)

*World update:* At 2026-11-23 all three held-budget tripwires are unmet (duty 15.1%, tariff-end 27%, lost-on-price 42.9%), so the EUR 3.5M routes to Southeast Asia. Brno US hours of 376 against the 400 tripwire have fired in data while the decision still reads holding. Ledger margin falls from 31.0% to 18.0% at 15% duty.
- Chain sales_org -> harbor_ridge -> us_competitor -> us_customers: Targeted concessions and accepted price protection cut margin on contested accounts. Tallgrass then targets those same accounts with flat prices and lead time. Harbor Ridge threatens to shift effort if surcharges are added, so Vireon has little room to respond with price.
- Chain trade_policy -> us_customers -> us_competitor: The 15% duty hold keeps Vireon's US price gap in place. Buyers respond by demanding written price protection, and Tallgrass exploits the gap with flat list prices.
- Chain sales_org -> sea_customers -> sea_competitor: Frozen SEA hiring and flat quotas leave no visible coverage or references. Utility buyers defer awards to February 2027, and the rival with a Ho Chi Minh City centre locks distributors and engineering first.
- Chain operations -> us_customers -> harbor_ridge: Brno hours below 400 put Juniper Reach and Hazelwick ship dates at risk. Late delivery strengthens buyers' price-protection and discount-conditioned renewal demands, and weakens Harbor Ridge's US pipeline.

*Vireon responds:* Stay the course: EUR 2.5M to SEA now, EUR 3.5M held to the February 2027 checkpoint, four price-protection accounts kept, Brno hours restored toward 400 per week.. Change course if: At the February 2027 checkpoint, any tripwire is met: US duty below 6%, tariff-end probability at or above 70%, or lost-on-price share below 25%; or Brno stays below 400 by March 2027, which would also block Juniper Reach and Hazelwick.
