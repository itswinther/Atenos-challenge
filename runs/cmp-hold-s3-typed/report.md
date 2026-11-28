# Counterplay debrief: Hold: no spearhead market in 2027, the EUR 6M spearhead budget not spent

Run `cmp-hold-s3-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 3.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** Holding the EUR 6M unspent leaves US lost-on-price deals unaddressed (40-45% of US losses). The 12% pump surcharge has no investment behind it.  
  Actors: us_customers, us_competitor, trade_policy. Data: `spearhead_market_comparison.csv#Lost deals with price as the reason`, `company_profile.csv#Spearhead market budget 2027`
- **F2 [interaction, high, round 1]** Harbor Ridge earns its 23% commission on list value with no rebate, so it is indifferent to Vireon's price. It deprioritises Vireon separators and features Tallgrass.  
  Actors: harbor_ridge, us_competitor. Data: `harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`
- **F3 [weakness, high, round 2]** The SEA hold leaves no local service or sales expansion. Buyers shortlist in-country service rivals, and a rival already runs a Ho Chi Minh City centre.  
  Actors: sea_customers, sea_competitor, sales_org. Data: `spearhead_budget.csv#Application engineering for local water utilities`, `events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`
- **F4 [weakness, high, round 3]** Five lapsed US service contracts are discount-request lapses that Tallgrass can target. Renewal at list is refused, so these accounts are exposed.  
  Actors: us_customers, us_competitor. Data: `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`
- **F5 [weakness, high, round 2]** Price protection on four accounts is a margin cost. Price concessions cut ledger margin sharply, while Tallgrass holds list and price is the top loss reason.  
  Actors: harbor_ridge, us_customers, us_competitor. Data: `events_log.csv#2026-10-22-26`, `us_pipeline_deals.csv#summary`, `LEDGER:us_separators_at_15pct`
- **F6 [weakness, high, round 1]** The Brno decision record still reads Armed on the stale 410 reading, while the 376 reading is below the 400 tripwire. Leadership sees a false all-clear.  
  Actors: operations. Data: `decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `LEDGER:brno`
- **F7 [opportunity, high, round 3]** Lifting Brno US hours to 400+ for four weeks reopens Harbor Ridge separator slots and limits January re-tender losses. It is the cheapest US recovery available.  
  Actors: operations, harbor_ridge. Data: `decisions.csv#brno-assembly`, `events_log.csv#2026-09-25-21`
- **F8 [interaction, medium, round 1]** Incentives pull sales effort to North America (1.5x accelerator, 60% US-weighted bonus) while Harbor Ridge cuts separator effort. The push may not reach US orders.  
  Actors: sales_org, harbor_ridge. Data: `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`
- **F9 [weakness, medium, round 2]** The fitter reassignment is fragile. Headcount is low after two November leavers, and reassigned fitters were pulled back in January. Ring-fencing is needed.  
  Actors: operations. Data: `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`
- **F10 [opportunity, medium, round 2]** The US duty is above the 10% band, so the hold keeps the 12% surcharge with no tariff relief. A tariff drop would be a real chance to revisit pricing.  
  Actors: trade_policy, us_competitor. Data: `instruments.csv#tariff-rate`, `events_log.csv#2026-11-04-31`
- **F11 [opportunity, medium, round 2]** SEA duty is 0% under trade agreements, so the SEA gap is service and effort, not tariffs. Part of the hold could fund in-country service in Singapore, Jakarta and Ho Chi Minh City.  
  Actors: sea_customers. Data: `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`
- **F12 [interaction, medium, round 3]** The SEA hold and sales shift compound. SEA quotas are flat with no accelerator, and the spearhead proposal stays unfunded, so no SEA recovery path exists.  
  Actors: sales_org, sea_customers, sea_competitor. Data: `decisions.csv#spearhead-southeast-asia`, `incentive_plan_2027.csv#Southeast Asia quotas`, `company_profile.csv#Southeast Asia`

## Decision points

- **Release or keep held the EUR 6M spearhead budget, and name a 2027 market if released.** by Early December 2026, before the spearhead-southeast-asia decision is finalised., on signal: Early-December tariff reading and Brno hours reading; compare SEA service options against the US price gap.
- **Whether to keep price protection for the four requesting US accounts from month 3.** by End January 2027 (written Harbor Ridge request outstanding)., on signal: Harbor Ridge written confirmation and whether Brno hours are at 400+ for four weeks.
- **Whether to tender pending separator orders to rivals.** by End January 2027., on signal: Whether Vireon has made a written offer to each lapsed or pending US customer.
- **Whether to invite Vireon to SEA tenders by naming local service references.** by February 2027 (end of the SEA shortlist rule window)., on signal: Delivery of local service references and a timeline covering Singapore, Jakarta and Ho Chi Minh City.
- **Whether to revisit the 12% US pump surcharge.** by Next 31-day tariff reading (early December 2026)., on signal: US duty rate on EU process equipment and pumps.

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| Has Brno US separator assembly hours returned to 400 or more a week? | instrument_readings.csv#brno-assembly-hours-4 and decisions.csv#brno-assembly tripwire | 400 or more a week, sustained for four weeks. | Not defined in the record; treat as not holding. | Below 400 a week. | Below 400 a week, or at the early-December fresh reading. |
| Has the US duty on EU process equipment and pumps fallen below 10%? | instruments.csv#tariff-rate, US trade bulletin, every 31 days | Below 10. | 10 to 15. | 15 or more. | Tariff reaches 10%. |
| Has the effective US duty rate on EU dosing-pump imports fallen below 5%? | decisions.csv#spearhead-southeast-asia tripwire | 5% or above. | Not defined in the record. | Below 5%. | US duty falls below 5%, which would make the US a viable spearhead alternative. |

## How to strengthen the move

- Correct the Brno decision record to show the 376 reading as tripped, not Armed on the stale 410 reading.
- Ring-fence the reassigned Brno fitters and backfill the two departed fitters now.
- Make a dated Brno lead-time commitment to Harbor Ridge to reopen separator slots.
- Offer written renewal terms to the five lapsed US service customers before Tallgrass does.
- Redirect part of the hold to in-country SEA service in Singapore, Jakarta and Ho Chi Minh City.
- Tie price protection to a margin floor, so concessions are limited to the four requesting accounts.
- Revisit the 12% surcharge if the US duty falls below 10%.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 384,560,521 | +0.00M | +0.00M |
| After round 1 | 380,069,249 | -4.49M | -4.49M |
| After round 2 | 378,943,838 | -1.13M | -5.62M |
| After round 3 | 378,723,718 | -0.22M | -5.84M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 1 | harbor_ridge | `hr_effort_index` | -1,930,344 |
| 1 | us_competitor | `us_win_rate_pct` | -996,506 |
| 1 | us_customers | `us_win_rate_pct` | -751,381 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -172,516 |
| 1 | sea_customers | `sea_volume_change_pct` | -640,526 |
| 1 | sales_org | `sales_effort_sea_index` | +0 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | harbor_ridge | `hr_effort_index` | -18,312 |
| 2 | harbor_ridge | `us_volume_change_pct` | -336,289 |
| 2 | us_competitor | `us_win_rate_pct` | +0 |
| 2 | us_competitor | `us_service_renewal_rate_pct` | -132,837 |
| 2 | sea_competitor | `sea_volume_change_pct` | -256,210 |
| 2 | sea_customers | `sea_volume_change_pct` | -384,316 |
| 2 | sales_org | `sales_effort_sea_index` | +0 |
| 2 | operations | `brno_us_hours_week` | +2,554 |
| 3 | sea_competitor | `sea_volume_change_pct` | -220,120 |
| 3 | sea_customers | `sea_volume_change_pct` | +0 |
| 3 | sales_org | `sales_effort_sea_index` | +0 |
| 3 | operations | `brno_us_hours_week` | +0 |
| | **Total** | | **-5,836,803** |

By actor: harbor_ridge -2.28M; us_competitor -1.13M; sea_customers -1.02M; us_customers -0.92M; sea_competitor -0.48M; sales_org +0.00M; vireon +0.00M; operations +0.00M

Lever effects: 25 valid, 0 invalid (100.0% valid); control tried 1 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 3 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: `hr_effort_index` at [89.9, 110.1] (as US volume (hr_effort_index scales US volume 1:1): harbor_ridge_monthly.csv, 10.1 points).

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,408,530; Southeast Asia EUR 932,596.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps the 23% commission and growth rebate as its own priority. Over the next three months it will press Vireon in writing for price protection on the four accounts that asked (Juniper Reach Poultry Processing, Brindlemoor Regional Water Utility, Juniper Reach Wastewater Commission, Rushholt Produce Packers). It will also cut selling effort on Vireon separators and shift effort toward competitor lines it carries. (`incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass keeps its US list prices unchanged and pushes its 8-week lead time in Harbor Ridge pipeline deals where Vireon's 12% pump surcharge and Brno-based separator lead times are likely to be lost. Sales reps prioritise lead-time-sensitive US accounts from January 2027. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `decisions.csv#spearhead-southeast-asia`)
- **Regional pump makers in Southeast Asia**: Hold SEA list price at par and do not cut prices against Vireon, which is not spending in SEA. Redirect our Singapore, Jakarta and Ho Chi Minh City sales effort to renew key accounts early and lock in service contracts before Vireon's SEA plan is clear, starting December 2026. (`decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`)
- **Vireon's US customers (water utilities, food processors)**: Over Dec 2026 to Feb 2027, US procurement tells each lapsed or expiring service customer that renewal at list is refused. We request a written discount, and we tender pending separator orders to rival suppliers if no offer arrives by end January 2027. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `company_profile.csv#Spearhead market budget 2027`)
- **Water utilities and food processors in Southeast Asia**: In Dec 2026–Feb 2027, we will shortlist only suppliers that commit to in-country service coverage for Singapore, Jakarta and Ho Chi Minh City. We will ask Vireon to name local service references and a service timeline before we invite it to tender. Meanwhile we will open talks with the regional pump maker that opened a Ho Chi Minh City service centre, and we will slow decisions on Vireon-led projects by one quarter. (`events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`, `company_profile.csv#Southeast Asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold current US duties at 15% on EU process equipment and pumps through the next three months. No tariff relief or new US trade measure is announced. Re-read the US trade bulletin tariff rate at the next 31-day reading (about early December 2026). (`instruments.csv#tariff-rate`, `events_log.csv#2026-11-04-31`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's sales organisation (sales director and regional teams)**: Shift Singapore, Jakarta and Ho Chi Minh City selling time toward North American pipeline and Harbor Ridge joint account plans from December 2026. Hold SEA effort at reduced level through Q1 2027 while keeping existing key accounts covered. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `company_profile.csv#Spearhead market budget 2027`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi) takes a fresh Brno US-hours reading in early December and, if hours are under 400 a week, reassigns fitters from other Brno lines to US separator assembly while keeping the adopted plan. No spearhead spend is requested. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `events_log.csv#2026-09-25-21`, `headcount_monthly.csv#Brno`, `meetings.csv#brno-capacity`)

*World update:* Vireon holds the EUR 6M spearhead budget and names no 2027 market. US service renewals lapse after discount requests, and Harbor Ridge pushes price protection on four accounts. Brno US hours read 376, below the 400 tripwire. SEA buyers shortlist local-service rivals, and sales effort shifts to North America.
- Chain sales_org -> sea_customers -> sea_competitor: Unfunded SEA with flat quotas pulls selling time away. Buyers shortlist rivals with local service, and the regional rival opening a HCMC centre gains ground.
- Chain us_customers -> harbor_ridge -> us_competitor: Discount-seeking customers and price-protection demands make US pipeline deals price-led; Harbor Ridge cuts effort, and Tallgrass wins lead-time-sensitive deals.
- Chain harbor_ridge -> us_customers -> operations: Zero rebate and price losses lead Harbor Ridge to push written price protection; customers tender pending separators to rivals, so Brno US assembly hours matter for delivery timing.
- Chain trade_policy -> us_competitor -> us_customers: Duty holds at 15%, sustaining the tariff gap and the 12% surcharge, so Tallgrass keeps the price and lead-time edge and customers push for discounts.

*Surprise for next round:* Harbor Ridge tells Vireon it will stop prioritising Vireon separators in its Q1 2027 pipeline and feature Tallgrass on joint US accounts. (plausible because: Harbor Ridge earns zero rebate and carries competitor lines, and its effort is already falling.)

*Vireon responds:* Grant price protection to the four requesting US accounts from month 3. Keep the 12% pump surcharge and the hold on all spearhead spend. Keep Brno plan and fitter reassignment as set.. Change course if: If the early-December US tariff reading shows end probability rising sharply, or if Harbor Ridge price-protection requests grow beyond these four accounts, revisit the surcharge and protection count.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps its 23% commission as the priority and moves selling effort to competitor lines. From month 3 (Q1 2027) it deprioritises Vireon separators, features Tallgrass on joint US accounts, and presses Vireon in writing for price protection on the four requesting accounts. (`harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: From January 2027, Tallgrass sales reps target the US accounts Vireon is losing: pending separator orders tendered to rivals after end-January, and lapsed or expiring service customers. We offer 8-week lead times and hold list prices, and we make no price cut against Vireon's surcharge. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: Hold SEA list price at par. Redirect Singapore, Jakarta and Ho Chi Minh City sales effort from December 2026 to renew key accounts early and lock in multi-year service contracts. Shortlist only suppliers that commit to in-country service coverage, and open talks with the regional pump maker that opened the Ho Chi Minh City service centre. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2025-11-12-10`)
- **Vireon's US customers (water utilities, food processors)**: Hold current US positions for months 0-3. Keep existing renewal and win-rate effects. Accounts given price protection (the four requesters) pause their service-lapse push. Other lapsed customers with discount requests stay on hold pending a written Vireon offer. Tender to rivals only if no offer by end January. (`events_log.csv#2026-11-16-34`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`)
- **Water utilities and food processors in Southeast Asia**: Procurement leads in Singapore, Jakarta and Ho Chi Minh City, from December 2026 to February 2027: shortlist only suppliers that commit to in-country service coverage in all three cities. Ask Vireon in writing for local service references and a service timeline before inviting it to tender. Open talks with the regional pump maker that opened the Ho Chi Minh City service centre. Slow Vireon-led projects by one quarter. (`spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `spearhead_budget.csv#Application engineering for local water utilities`, `events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`, `company_profile.csv#Southeast Asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duties on EU process equipment and pumps at 15% through the next three months with no relief or new measure announced. Re-read the US trade bulletin tariff rate at the early-December 31-day reading. Separately, from Dec 2026 to Feb 2027, our SEA utilities shortlist only suppliers committing to in-country service coverage in Singapore, Jakarta and Ho Chi Minh City, and slow Vireon-led decisions by one quarter. (`events_log.csv#2026-11-04-31`, `instruments.csv#tariff-rate`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`)
- **Vireon's sales organisation (sales director and regional teams)**: From December 2026, shift Singapore, Jakarta and Ho Chi Minh City selling time to North American pipeline and joint Harbor Ridge account plans. Keep existing SEA key accounts covered at a reduced level through Q1 2027, and cut SEA effort further from March 2027. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi) takes the early-December Brno US-hours reading. Because the 376 reading is already below the 400 tripwire, reassign fitters from other Brno lines to US separator assembly to restore hours to at least 400 a week. The adopted Brno plan stays in place. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`)

*World update:* Vireon holds the EUR 6M spearhead budget and names no 2027 market. Harbor Ridge stops prioritising Vireon separators from Q1 2027 and features Tallgrass. Four US accounts get price protection from month 3. SEA buyers shortlist local-service rivals. Brno US hours read 376, below the 400 tripwire.
- Chain harbor_ridge -> us_customers -> operations: Harbor Ridge's price-protection demands trigger Vireon's grant, which pauses the four accounts' lapse push. Brno reassignment then holds lead times, keeping the tender option open for the rest.
- Chain us_competitor -> harbor_ridge -> us_customers: Tallgrass's 8-week lead time and list-price hold win Harbor Ridge joint-account pipeline. Harbor Ridge then features Tallgrass, which pushes lapsed service customers toward rivals.
- Chain sales_org -> sea_customers -> sea_competitor: Reduced SEA selling time and no spearhead spend leave service gaps. SEA buyers shortlist local-service rivals, which then open talks with the regional pump maker and lock in renewals.

*Surprise for next round:* In January 2027, Brno US hours fall below 400 again as the reassigned fitters are pulled back to other lines. Tallgrass wins the re-tendered US separator orders on lead time. (plausible because: Brno headcount is 373 after two November resignations, and the reassignment uses the 376 reading. The reassignment lever is modest at +24 hours, and Tallgrass is already pushing 8-week lead times.)

*Vireon responds:* Stay the course: hold spearhead spend, keep the 12% pump surcharge and 4 price-protection accounts, and keep the Brno plan with fitter reassignment.. Change course if: Brno US hours stay under 400 in the early-December reading despite reassignment, or tariff end probability moves away from 27%, shifting the case for US spend or a separator surcharge.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps the 23% commission and pump pipeline active, holds separator effort at the current cut (-25 from month 0), and gives no new separator slots to Vireon until Brno hours are at 400+ for four weeks. It asks Vireon in writing to confirm price protection for the four requesting accounts from month 3 and a dated Brno lead-time commitment. (`company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass keeps US list prices unchanged and makes no price cut against Vireon's 12% pump surcharge. From January 2027, sales reps target Vireon's lapsed service customers and the pending separator orders tendered after end-January, offering 8-week lead times from the second plant. Lead-time-sensitive accounts get priority. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2025-07-01-5`)
- **Regional pump makers in Southeast Asia**: Singapore, Jakarta and Ho Chi Minh City sales teams, from month 6 (June 2027): hold SEA list price at par, renew key accounts early, and lock in multi-year service contracts with in-country coverage in all three cities. Vireon gets no price cut. (`decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-02-01-11`)
- **Vireon's US customers (water utilities, food processors)**: Hold our current US positions through month 3. Keep the lapse-or-discount stance for non-requesting accounts, pause the service-lapse push for the four price-protected accounts, and tender pending separator orders to rivals only if Vireon makes no written offer by end-January 2027. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`)
- **Water utilities and food processors in Southeast Asia**: Keep the Dec 2026 SEA shortlist rule past February: we will not invite Vireon to tender until it names local service references and a timeline covering Singapore, Jakarta and Ho Chi Minh City. We continue talks with the regional pump maker that opened the Ho Chi Minh City service centre. (`company_profile.csv#Southeast Asia`, `events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold: keep US duties on EU process equipment and pumps at 15% through the next three months, with no relief or new trade measure announced. Keep the SEA utilities procurement rule (Singapore, Jakarta, HCMC in-country service coverage, Dec 2026–Feb 2027) and the one-quarter slowdown on Vireon-led decisions. Re-read the US tariff bulletin at the early-December 31-day reading. (`instruments.csv#tariff-rate`, `events_log.csv#2026-11-04-31`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org moves Singapore, Jakarta and Ho Chi Minh City selling time to direct North American pipeline and joint Harbor Ridge account plans from December 2026. SEA keeps only existing key-account coverage, with no new SEA hires until the spend decision is clear. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi) ring-fences the reassigned Brno fitters to the US separator line through Q1 2027, so they are not pulled back to other lines. Backfill the two departed fitters now. Hold the spearhead spend at zero and keep the adopted Brno plan. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `events_log.csv#2026-09-25-21`, `headcount_monthly.csv#Brno`, `spearhead_budget.csv#Total`)

*World update:* Hold keeps the EUR 6M unspent and no 2027 market is named. Brno US hours read 376, below the 400 tripwire. Harbor Ridge gives no new separator slots until hours reach 400+. Tallgrass targets pending orders and lapsed service accounts from January. SEA buyers shortlist local-service rivals.
- Chain operations -> harbor_ridge -> us_competitor: Brno hours below 400 lead Harbor Ridge to withhold separator slots, and Tallgrass wins lead-time-sensitive deals. Ring-fencing Brno fitters is the only lever that breaks this chain.
- Chain us_competitor -> us_customers -> sea_competitor: Tallgrass offers 8-week lead times and holds list prices, so US customers tender to rivals after end-January. Price-protected accounts pause the lapse push, but others stay on hold.
- Chain sales_org -> sea_customers -> trade_policy: The spearhead hold moves Singapore, Jakarta and HCMC selling time to North America. SEA buyers then shortlist local-service rivals, and Vireon-led decisions slow by a quarter. The SEA loss is not offset by any tariff relief.
- Chain harbor_ridge -> sales_org -> us_competitor: Harbor Ridge deprioritises Vireon separators, and the 60% US bonus and 1.5x NA accelerator push Vireon's own reps into the same pipeline. Pipeline is contested with Tallgrass and little is won on price.

*Vireon responds:* Stay the course: hold spearhead spend at zero, keep the 12% pump surcharge and 4 price-protection accounts, and keep the Brno ring-fence.. Change course if: Brno US hours stay below 400 for four straight weeks despite the ring-fence, or the tariff end probability rises materially above its 27% reading.
