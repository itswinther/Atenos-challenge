# Proven Play debrief: Southeast Asia as the 2027 spearhead market (the sales director's proposal)

Run `cmp-sea-all-in-s7-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 7.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** The sales pay design pulls effort toward North America. The sales director's bonus is 60% weighted on US bookings, SEA quotas have no accelerator, and SEA new hires earn no commission for six months. The proposal does not fix this, so the EUR 2.5M sales line has no payoff.  
  Actors: sales_org. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#New-market accelerator`
- **F2 [weakness, high, round 2]** SEA buyers withhold new awards until Vireon names local service references and a regional service plan. A local rival already runs a Ho Chi Minh City service centre. No budget line delivers proof before 2027 awards, and the demand growth assumption is unverified.  
  Actors: sea_customers, sea_competitor. Data: `events_log.csv#2026-02-01-11`, `assumptions.csv#sea-demand`, `decisions.csv#spearhead-southeast-asia`, `company_profile.csv#Southeast Asia`
- **F3 [weakness, high, round 1]** US losses are mainly on price. Price drives the largest share of lost US deals, and the 12% surcharge plus 15% duty widen the gap. Tallgrass and Bramwell compete on price. Seven open separator accounts lack price protection, and the monthly lost-on-price share is high.  
  Actors: us_customers, us_competitor, harbor_ridge. Data: `us_pipeline_deals.csv#summary`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Price position against local competitors`, `LEDGER:lost_on_price_share_pct_monthly`
- **F4 [interaction, high, round 1]** The revisit tripwire is armed. The US rate is 15.1% against a 5% threshold, so staying in SEA is the default while US losses continue. Ledger margins at 5% versus 15% on the open separator book show the cost of waiting.  
  Actors: trade_policy, us_customers. Data: `decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `us_separator_orders_open.csv`, `LEDGER:us_separators_at_5pct`, `LEDGER:us_separators_at_15pct`
- **F5 [interaction, medium, round 1]** The Harbor Ridge 3% rebate on US growth is paid from the international growth budget that funds SEA. Any US price-protection or rebate payout draws on the same pool, so the EUR 6M spearhead budget can shrink without a SEA decision.  
  Actors: harbor_ridge. Data: `incentive_plan_2027.csv#Distributor rebate`, `decisions.csv#spearhead-southeast-asia`
- **F6 [weakness, medium, round 1]** The Brno tripwire has already fired. The armed reading of 410 h dates from October, but weekly data show 376 h against the 400 h requirement. Headcount fell as leavers exceeded hires, leaving little buffer.  
  Actors: operations. Data: `brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `LEDGER:brno`
- **F7 [opportunity, medium, round 1]** Bounded US price protection, offered to four accounts, is the cheapest way to restore Harbor Ridge effort. This limits the chance that the US loss compounds into SEA.  
  Actors: harbor_ridge, us_customers. Data: `events_log.csv#2026-10-22-26`, `us_separator_orders_open.csv`
- **F8 [opportunity, medium, round 2]** Brno's 8-week lead time is the main counter to Tallgrass's second US plant. That advantage holds only if US assembly stays at or above 400 h a week.  
  Actors: operations, us_competitor. Data: `events_log.csv#2026-05-14-13`, `decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`
- **F9 [opportunity, medium, round 2]** SEA's tariff advantage is real. Singapore and Vietnam pay 0% on EU-made pumps and separators, while the US pays 15%. Local price is already at par, so SEA's case depends on funding service proof first.  
  Actors: trade_policy, sea_customers. Data: `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Price position against local competitors`
- **F10 [weakness, low, round 2]** Tariff readings have drifted. The recorded end-probability for US tariffs differs from the current data, so decisions should use the data value, not the recorded one.  
  Actors: trade_policy. Data: `events_log.csv#2026-11-15-33`, `LEDGER:tariffs_end_probability_pct`, `LEDGER:instrument_drift`

## Decision points

- **Whether to keep the SEA spearhead at EUR 4.5M or move more budget to US price protection and a US plan** by 2026-12-01, on signal: US tariff reading against the 5% revisit threshold, and whether Harbor Ridge restores effort
- **Whether to release SEA service and engineering spend that gates awards** by Before the first 2027 SEA award is expected, on signal: Named local service references and a written regional service plan in place
- **Whether to change SEA sales pay (accelerator and new-hire commission) so the sales line has an incentive** by Before the 2027 bonus plan is fixed, on signal: Share of selling time still moving from SEA pipelines to North America
- **Whether to fund price protection for the seven remaining US separator accounts** by March 2027, on signal: Harbor Ridge effort index and lost-on-price trend in US deals

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| What tariff does the US charge on EU process equipment? | The US trade bulletin (31-day cadence) | Below 10% | 10% to 15% | 15% or more | Tariff reaches 10%, or falls below the 5% decision threshold |
| Is Brno US separator assembly at or above 400 hours a week? | brno_assembly_hours_weekly.csv weekly readings | At or above 400 h a week | Below 400 h in a single week, recovered the next | Below 400 h for consecutive weeks | Any week below 400 h, reported to Aino Niemi |
| Is Harbor Ridge restoring its Vireon selling effort? | Harbor Ridge reports (events_log.csv#2026-10-22-26) | Effort restored in step with price protection granted | Effort partly restored, with further restoration pending | Further cut in effort | Each price-protection decision and each monthly Harbor Ridge report |
| Are SEA buyers awarding new dosing-pump and separator contracts? | assumptions.csv#sea-demand and SEA award log | Awards flowing after named references and a service plan | Some awards, with tenders still split with the local rival | No new awards while the local rival holds service coverage | Before each SEA budget tranche is released |

## How to strengthen the move

- Fix the sales pay design before the spend starts: add an SEA accelerator and remove the six-month zero-commission gap for SEA hires.
- Fund the service proof first: name local references and a Singapore, Jakarta and HCMC service plan, before buying more sales headcount.
- Set the 400 h Brno tripwire to the weekly data (376 h) and add fitter hiring to cover leavers.
- Offer price protection to the four accounts as a bounded concession tied to Harbor Ridge restoring effort, and keep the rebate off the SEA budget.
- Use the 0% SEA tariff against 15% US as the core message, and re-check the bulletin each cycle against the 5% threshold.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 385,420,493 | +0.86M | +0.86M |
| After round 1 | 377,331,855 | -8.09M | -7.23M |
| After round 2 | 376,718,621 | -0.61M | -7.84M |
| After round 3 | 377,100,982 | +0.38M | -7.46M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +859,972 |
| 1 | harbor_ridge | `hr_effort_index` | -1,930,344 |
| 1 | us_competitor | `us_win_rate_pct` | -1,497,426 |
| 1 | sea_competitor | `sea_price_vs_local` | -798,018 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -431,290 |
| 1 | us_customers | `us_volume_change_pct` | -944,725 |
| 1 | sea_customers | `sea_volume_change_pct` | -995,827 |
| 1 | sales_org | `sales_effort_sea_index` | -939,847 |
| 1 | operations | `brno_us_hours_week` | +6,188 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 1 | vireon | `sea_spend_eur_m` | +398,027 |
| 1 | vireon | `us_spend_eur_m` | -955,375 |
| 2 | sea_competitor | `sea_volume_change_pct` | -669,143 |
| 2 | us_customers | `us_volume_change_pct` | +528,406 |
| 2 | sales_org | `sales_effort_sea_index` | -472,497 |
| 2 | operations | `brno_us_hours_week` | +0 |
| 3 | harbor_ridge | `hr_effort_index` | +796,329 |
| 3 | sea_competitor | `sea_price_vs_local` | +0 |
| 3 | sea_competitor | `sea_volume_change_pct` | +0 |
| 3 | us_customers | `us_win_rate_pct` | -796,329 |
| 3 | sea_customers | `sea_volume_change_pct` | -286,800 |
| 3 | sales_org | `sales_effort_sea_index` | +669,161 |
| 3 | operations | `brno_us_hours_week` | +0 |
| 3 | vireon | `us_price_protection_accounts` | +0 |
| | **Total** | | **-7,459,539** |

By actor: us_customers -1.64M; us_competitor -1.50M; sea_competitor -1.47M; sea_customers -1.28M; harbor_ridge -1.13M; sales_org -0.74M; vireon -0.56M; operations +0.01M; vireon_move +0.86M

Lever effects: 33 valid, 0 invalid (100.0% valid); control tried 1 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 0 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: none.

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,465,184; Southeast Asia EUR 1,216,249.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge cuts its selling effort on Vireon US equipment by about 10% from December 2026, moving that time to non-Vireon lines, and tells Vireon in writing that it will restore effort only if Vireon funds US price protection or a US spearhead plan. (`incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-10-22-26`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds current list prices (no further increase after the 2% March 2026 rise) and targets open US pump deals where Vireon's 12% pump surcharge applies. Our sales team prioritises those bids in Dec 2026 to Feb 2027 and keeps the 8-week lead time as a selling point. (`events_log.csv#2026-11-16-34`, `spearhead_market_comparison.csv#Price position against local competitors`, `us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: Within 3 months (Dec 2026 to Feb 2027), I cut list prices by about 4% on dosing pumps in Singapore, Jakarta and Ho Chi Minh City, and lock distributor renewals early with service-response guarantees for water-treatment and food-processing accounts. (`company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: From December 2026, US purchasing and operations hold open separator orders and renewals of lapsed service contracts until Vireon offers price protection and discounts. We will tell peer US utilities and processors about the lapses and the tariff gap. (`decisions.csv#spearhead-southeast-asia`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `events_log.csv#2026-10-22-26`)
- **Water utilities and food processors in Southeast Asia**: Over the next three months, our Singapore, Jakarta and Ho Chi Minh City procurement teams keep Vireon on shortlists but require named local service references and a regional service plan before awarding any new dosing-pump or separator contract. We also split new tenders with a local competitor that opened a Ho Chi Minh City service centre. (`company_profile.csv#Southeast Asia`, `events_log.csv#2026-02-01-11`, `assumptions.csv#sea-demand`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: No change to US duties on EU process equipment or dosing pumps. Hold both at 15% through the next three months and re-check the US trade bulletin at its 31-day cadence, with no announcement of relief. (`instruments.csv#tariff-rate`, `instruments.csv#tariffs-end-probability`, `events_log.csv#2026-11-15-33`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's sales organisation (sales director and regional teams)**: Over the next three months, regional sales teams shift part of their selling time from Singapore, Jakarta and Ho Chi Minh City pipelines to North American deals, and the sales director builds the 2027 US sales-office case to trigger the entry bonus. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#US entry bonus`, `incentive_plan_2027.csv#Southeast Asia new hires`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations restores Brno US-order assembly to at least 400 h/week from December 2026 by shifting about 30 h/week of fitter time from non-US work, with Aino Niemi approving the reallocation before 2026-12-01. Tampere stays on European orders. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `decisions.csv#spearhead-southeast-asia`)

*World update:* Harbor Ridge cuts US effort 10% from December; US customers hold open separator orders and lapsed service contracts; SEA buyers demand local references; sales effort shifts to North America. Brno hours are 376, below the 400 tripwire. Assumption: ledger figures are as computed in the case data.
- Chain sales_org -> sea_volume_change_pct -> sea_customers: SEA quotas carry no accelerator and new hires earn nothing for six months, so effort moves to North America. Fewer SEA pipeline touches compound buyers' demand for local references, lengthening cycles.
- Chain sea_competitor -> sea_price_vs_local -> sea_customers: The competitor's roughly 4% cut and locked distributors raise Vireon's relative SEA price while buyers split tenders with a local service-centre rival.
- Chain us_customers -> us_service_renewal_rate_pct -> harbor_ridge -> us_competitor: Discount-driven lapses and held orders feed Harbor Ridge's price-protection reports, while Tallgrass targets surcharge-exposed US bids, lowering US win rates.
- Chain harbor_ridge -> operations -> sales_org: Harbor Ridge demands US support while Operations reallocates Brno fitters to US assembly. Sales bonus weighting on US bookings pulls effort towards the US, so the SEA plan loses both sales time and fitter capacity.

*Surprise for next round:* Harbor Ridge's US volume growth turns positive in December, triggering the 3% rebate, which is paid from the international growth budget that is the source of the EUR 6M SEA spearhead. (plausible because: The rebate is paid from the international growth budget, and Harbor Ridge's October volume growth was +10.8% yoy.)

*Vireon responds:* Hybrid: 4 US price-protection accounts, EUR 1.5M moved from SEA to a US spearhead plan, SEA kept at EUR 4.5M, and Brno restored to 400 h/week by 2026-12-01.. Change course if: Brno stays below 400 h for two weeks after 2026-12-01; the effective US duty falls below 5% (the revisit trigger); Harbor Ridge does not restore effort; or SEA orders do not recover after the 4% price cut.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge restores half of its 10% effort cut from month 3 (Mar 2027), keeping Vireon at 95 instead of 90. Effort is not restored further until Vireon funds price protection for the other open separator accounts. Non-Vireon lines keep their priority. (`events_log.csv#2026-10-22-26`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `decisions.csv#spearhead-southeast-asia`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds current US list prices (no change after the 2% March 2026 rise) and, from December 2026 to February 2027, prioritises open US pump bids where Vireon's 12% pump surcharge applies, keeping the 8-week lead time as the pitch. No new price cut. (`events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `spearhead_market_comparison.csv#Price position against local competitors`)
- **Regional pump makers in Southeast Asia**: Singapore, Jakarta and HCMC teams cut dosing-pump list prices about 4% in Dec 2026 to Feb 2027, then lock distributor renewals early with written service-response guarantees for water-treatment and food-processing accounts. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_market_comparison.csv#Existing presence`, `company_profile.csv#Southeast Asia`)
- **Vireon's US customers (water utilities, food processors)**: Keep holding open separator orders and lapsed-contract renewals for the seven accounts that have not received price protection. Accept the four price-protection accounts from Vireon's hybrid response, and release their orders and renewals from month 3 (March 2027). (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `events_log.csv#2026-10-22-26`, `decisions.csv#spearhead-southeast-asia`)
- **Water utilities and food processors in Southeast Asia**: Our Singapore, Jakarta and Ho Chi Minh City procurement teams keep Vireon shortlisted but award no new dosing-pump or separator contract until Vireon names local service references and delivers a regional service plan. We keep splitting new tenders with the Ho Chi Minh City service-centre competitor. (`company_profile.csv#Southeast Asia`, `events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duties on EU process equipment and dosing pumps at 15% through the next three months, with no relief announced. Keep the 31-day trade bulletin cadence and make no pre-announcement of relief or change in the US duty rate. (`instruments.csv#tariff-rate`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `events_log.csv#2026-11-15-33`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`)
- **Vireon's sales organisation (sales director and regional teams)**: From December 2026 to February 2027, regional sales teams move a further share of selling time from the Singapore, Jakarta and Ho Chi Minh City pipelines to North American deals, and the sales director builds the 2027 US sales-office case for the entry bonus. SEA coverage is kept at flat quotas with no accelerator. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#US entry bonus`, `events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Aino Niemi approves the reallocation of about 30 h/week of Brno fitter time from non-US work before 2026-12-01. Brno keeps US separator assembly at 400 h/week or more from December, with weekly hours reported against the 400 tripwire. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `instrument_readings.csv#brno-assembly-hours-4`)

*World update:* Vireon's hybrid is partly accepted: 4 price-protection accounts and EUR 1.5M moved to a US plan. Harbor Ridge restores half its cut from March, SEA buyers still withhold awards, and Brno hours sit at 376 against the 400 tripwire.
- Chain operations -> sea_customers -> sales_org: Brno hours shift 30 h from non-US work. Missing SEA references and service plan keep awards on hold, and sales time moves to North America, which has the 1.5x accelerator.
- Chain us_customers -> harbor_ridge -> sales_org: Seven accounts keep holding open separator orders and lapsed renewals. Harbor Ridge restores only part of its effort, so the sales director's 60% US-linked bonus keeps pulling effort toward the US.
- Chain harbor_ridge -> trade_policy -> us_competitor: Harbor Ridge's partial restore and the 15% duty keep the US price gap. Tallgrass prioritises surcharge bids, so Vireon's US win rate stays under pressure.
- Chain harbor_ridge -> trade_policy: Harbor Ridge's US growth rebate is paid from the international growth budget that funds the SEA spearhead. Any rebate reduces SEA funding.

*Surprise for next round:* Brno US assembly hours fall back below 400 in early December, because fitter attrition continues on top of the 30 h shift. (plausible because: Headcount fell to 373 in November with 5 leavers, and US hours already dipped to 368 and 372 in recent weeks.)

*Vireon responds:* Stay the course with the hybrid, fix Brno to 400 h/week, and hold SEA spend at EUR 4.5M until local references are named.. Change course if: Change course if the effective US duty falls below 5% (the revisit trigger), if Brno stays below 400 h/week for two consecutive weeks, or if SEA buyers name a reference and award a contract.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps its Vireon selling effort at 95 (half of the 10% cut) from March 2027. It will not restore further until Vireon funds price protection for the other seven open separator accounts. Non-Vireon lines keep priority. (`harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`)
- **Tallgrass Pump Works and other US local makers**: Hold current US list prices with no new cut. Keep prioritising open US pump bids in Dec 2026 to Feb 2027 where Vireon's 12% pump surcharge applies, and keep the 8-week lead time as the pitch. Continue the existing -3 point win-rate effect. (`events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`, `spearhead_market_comparison.csv#Price position against local competitors`, `us_pipeline_deals.csv#summary`)
- **Regional pump makers in Southeast Asia**: Singapore, Jakarta and HCMC teams hold the ~4% dosing-pump list price cut through Dec 2026 to Feb 2027. Between Dec 2026 and Feb 2027 they lock distributor renewals early with written service-response guarantees for water-treatment and food-processing accounts, and keep splitting tenders with the HCMC service-centre competitor. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Existing presence`, `spearhead_market_comparison.csv#Price position against local competitors`, `company_profile.csv#Southeast Asia`)
- **Vireon's US customers (water utilities, food processors)**: From December 2026 to February 2027, US purchasing and operations keep holding open separator orders and lapsed-contract renewals for the seven accounts without price protection. We tell peer US utilities and processors about the lapses and the tariff gap. Orders for the four protected accounts are released from March 2027. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `events_log.csv#2026-10-22-26`, `decisions.csv#spearhead-southeast-asia`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Jakarta and HCMC procurement hold all new dosing-pump and separator awards until Vireon names local service references and delivers a regional service plan. We keep Vireon shortlisted for existing work and keep splitting new tenders with the HCMC service-centre competitor. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `assumptions.csv#sea-demand`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duties on EU process equipment and dosing pumps at 15% through the next three months. Make no pre-announcement of relief, keep the 31-day trade bulletin cadence, and keep Singapore, Jakarta and Ho Chi Minh City at 0% under the existing trade agreements. (`instruments.csv#tariff-rate`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-15-33`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org moves a further 10 index points of selling time from the Singapore, Jakarta and HCMC pipelines to North American deals from month 6, keeping SEA at flat quotas and building the 2027 US sales-office case for the entry bonus. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#US entry bonus`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Executive long-term incentive`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi, with Oskari Laine) approves an additional 30 h/week of fitter time from non-US work, on top of the existing 30 h/week shift, effective from December 2026. Brno US separator assembly is targeted at 430 h/week, with weekly hours reported against the 400 tripwire. (`brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `meetings.csv#brno-capacity`)

*World update:* Final round, no surprise. Harbor Ridge effort is at 95 from March, the US hold covers seven accounts, SEA buyers withhold awards, and Brno is at 376 h against the 400 tripwire. The SEA budget is EUR 4.5M after the EUR 1.5M US shift.
- Chain sales_org -> sea_customers -> sea_volume_change_pct: NA-only accelerator and no SEA commission for six months shift effort away from SEA. Buyers already withhold awards pending local references, so less effort compounds the SEA volume loss.
- Chain sea_competitor -> sea_customers -> sea_price_vs_local: The local 4% list cut and early distributor locks take tenders Vireon would win. Vireon's SEA price index rises against locals while SEA buyers split tenders to the HCMC service centre rival.
- Chain harbor_ridge -> us_customers -> us_volume_change_pct: Harbor Ridge cuts effort, and US buyers hold separator orders and lapsed renewals until price protection is funded. Both channels cut US volume and reinforce each other.
- Chain trade_policy -> us_competitor -> us_customers -> us_win_rate_pct: The 15% duty holds, so the 12% surcharge keeps Vireon priced above Tallgrass, which holds list and offers 8-week lead times. Peer warnings about lapses add pressure on win rate.
- Chain incentive_plan_2027.csv#Distributor rebate -> harbor_ridge: The 3% Harbor Ridge rebate is paid from the same international growth budget as the EUR 6M SEA spend. US growth is negative in 4 of the last 6 months, so the rebate draws on the SEA budget.

*Vireon responds:* Fund price protection for the seven remaining US separator accounts, keep SEA at 4.5M and US at 1.5M, and hold Brno at 400+ h/week.. Change course if: Effective US duty on EU dosing pumps falls below 5% (the trigger), or Brno hours stay under 400 after the 430 target, or SEA buyers name references and award contracts.
