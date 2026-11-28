# Counterplay debrief: The US as the 2027 spearhead market

Run `cmp-us-all-in-s2-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 2.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** Brno is breached: US assembly hours fell below the 400-hour need from 2026-11-09 and read 376 in the week of 2026-11-23. The instrument still shows 410 from 2026-10-19, so leadership is deciding on stale data.  
  Actors: operations, vireon. Data: `brno_assembly_hours_weekly.csv#since-2026-09`, `instrument_readings.csv#brno-assembly-hours-4`, `assumptions.csv#brno-hours`, `LEDGER:brno`
- **F2 [weakness, high, round 1]** The US margin depends on the duty. On the 11 open separator orders, moving from 5% to 15% duty cuts margin sharply (ledger). Mistlewick falls from 30.0% to 17.0%. Tariff-end odds are well short of relief.  
  Actors: trade_policy, vireon. Data: `us_separator_orders_open.csv#US-SEP-2609`, `us_tariffs_end_probability_daily.csv#monthly`, `LEDGER:us_separators_at_5pct`, `LEDGER:us_separators_at_15pct`
- **F3 [opportunity, high, round 1]** Price protection for four accounts is the cheapest unlock. It releases Harbor Ridge quoting and held customer orders, so Vireon should decide it in writing before January closes.  
  Actors: harbor_ridge, us_customers, vireon. Data: `events_log.csv#2026-10-22-26`, `us_separator_orders_open.csv#US-SEP-2609`
- **F4 [weakness, high, round 3]** Brno hours cap the US push. At current weekly hours, Mistlewick's 830 planned hours cannot ship by 2027-03-12, so added sales effort cannot convert to shipped volume on time.  
  Actors: operations, sales_org, harbor_ridge. Data: `brno_assembly_hours_weekly.csv#since-2026-09`, `us_separator_orders_open.csv#US-SEP-2609`, `decisions.csv#brno-assembly`
- **F5 [weakness, high, round 2]** The spearhead tripwire is armed for SEA, not the US. The US duty reads 15.1%, far above the 5% trigger, and the case for a US push rests on a duty cut that trade policy has ruled out.  
  Actors: trade_policy, sales_org. Data: `decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `events_log.csv#2026-11-04-31`
- **F6 [interaction, medium, round 2]** Tampere overflow for US separators would take capacity that European orders need, so the Brno fix pushes EU deliveries back while US hours stay short.  
  Actors: operations. Data: `decisions.csv#brno-assembly`, `events_log.csv#2026-09-25-21`
- **F7 [interaction, medium, round 2]** Sales pay rewards US bookings (1.5x accelerator, 60% of the director's bonus) while orders are held until January. This pushes reps toward discounting instead of shippable volume.  
  Actors: sales_org, harbor_ridge, us_customers. Data: `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `events_log.csv#2026-10-22-26`
- **F8 [interaction, medium, round 1]** Cutting SEA effort compounds two losses. SEA is at price parity with no accelerator, and a rival already runs an HCMC service centre. Buyers are holding awards for a written service commitment on the same accounts.  
  Actors: sea_customers, sea_competitor, sales_org. Data: `decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`
- **F9 [weakness, medium, round 1]** Harbor Ridge's 3% rebate has paid EUR 0 in every recent month, and volume growth has been negative in most of them. The distributor has little reason to push hard unless price protection lands.  
  Actors: harbor_ridge. Data: `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`
- **F10 [interaction, medium, round 3]** Harbor Ridge's 23% commission on list value plus price protection erodes margin on the 11 open orders. The rebate is paid from the international budget, not the US spearhead budget.  
  Actors: harbor_ridge, sales_org. Data: `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`
- **F11 [weakness, medium, round 1]** Service renewals are already lapsing after discount requests (SC-US-066 and SC-US-001). Holding US customers and renewing only at a discount risks a wider renewal loss.  
  Actors: us_customers. Data: `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`
- **F12 [opportunity, medium, round 2]** Tallgrass's second plant and 8-week lead time threaten the 11 open deals. Price protection plus a written Brno recovery plan can win them back before Tallgrass's pitch takes hold.  
  Actors: harbor_ridge, us_competitor, operations. Data: `events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `us_separator_orders_open.csv#US-SEP-2609`

## Decision points

- **Grant or refuse price protection for the four requesting accounts, in writing.** by January 2027 (before January closes), on signal: Harbor Ridge will not quote new US separators at 15% duty until the decision is made, and the four accounts hold orders.
- **Tampere overflow fallback for US separators, starting with Mistlewick (830 h).** by 2026-12-31, on signal: Brno weekly US assembly hours stay below the 400-hour need after the 30-day recovery, and EU deliveries are at risk from Tampere capacity.
- **Whether to keep the EUR 6M move to the US or return it to SEA as the spearhead.** by Before Vireon commits the EUR 2M US spend hold review, no later than 2026-12-31, on signal: Brno hours recovered to 400 or more for consecutive weeks, and the US duty reading has not moved below 10%.
- **Whether to fund the SEA service centre and written service commitment to win back held 2027 SEA awards.** by March 2027, on signal: SEA buyers keep held awards pending a written service commitment, and the rival's HCMC centre keeps winning SEA tenders.

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| What tariff does the US charge on EU process equipment? | The US trade bulletin, read monthly (instruments.csv#tariff-rate). | below 10 | 10 to 15 | 15 or more | Tariff reaches 10% |
| Are Brno weekly US assembly hours at or above the 400-hour need? | Brno weekly US assembly hours (brno_assembly_hours_weekly.csv#since-2026-09), not the stale instrument reading. | at or above 400 for consecutive weeks | below 400 but rising after the 30-day recovery | below 400 and still falling after the 30-day recovery | Brno weekly hours fall below 400 for a week, or Mistlewick's ship date is at risk |

## How to strengthen the move

- Decide price protection for the four accounts in writing before January closes. This is the cheapest unlock for quoting and held orders.
- Refresh the Brno instrument from weekly data. Stop reading the stale 410 figure in the decision record before any US spend is committed.
- Tie the 1.5x US accelerator to shipped or confirmed volume, not held bookings, to limit discounting pressure.
- Move the Mistlewick order to the Tampere fallback only if EU delivery slips are costed first, since Tampere capacity serves European orders.
- Keep the SEA service centre on the shortlist and offer it to tenders Vireon no longer covers, so SEA awards are not lost while US hours recover.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 381,207,990 | -3.35M | -3.35M |
| After round 1 | 379,530,145 | -1.68M | -5.03M |
| After round 2 | 378,312,563 | -1.22M | -6.25M |
| After round 3 | 378,601,798 | +0.29M | -5.96M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `us_spend_eur_m` | -3,352,531 |
| 1 | harbor_ridge | `hr_effort_index` | +2,039,055 |
| 1 | harbor_ridge | `us_volume_change_pct` | +205,161 |
| 1 | us_competitor | `us_win_rate_pct` | -1,091,915 |
| 1 | sea_competitor | `sea_price_vs_local` | -212,483 |
| 1 | us_customers | `us_volume_change_pct` | -2,099,223 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -664,186 |
| 1 | sea_customers | `sea_volume_change_pct` | -526,338 |
| 1 | sales_org | `sales_effort_sea_index` | +0 |
| 1 | sales_org | `sea_volume_change_pct` | -431,146 |
| 1 | operations | `brno_us_hours_week` | +247,183 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 1 | vireon | `us_spend_eur_m` | +1,316,569 |
| 1 | vireon | `sea_spend_eur_m` | -460,523 |
| 2 | us_competitor | `us_win_rate_pct` | -421,113 |
| 2 | sea_competitor | `sea_volume_change_pct` | -285,561 |
| 2 | sea_customers | `sea_volume_change_pct` | -285,561 |
| 2 | sales_org | `sales_effort_sea_index` | -119,454 |
| 2 | operations | `brno_us_hours_week` | -116,215 |
| 2 | vireon | `us_spend_eur_m` | +987,373 |
| 2 | vireon | `sea_spend_eur_m` | -977,051 |
| 3 | harbor_ridge | `hr_effort_index` | +0 |
| 3 | us_competitor | `us_win_rate_pct` | +0 |
| 3 | sea_competitor | `sea_volume_change_pct` | -135,033 |
| 3 | us_customers | `us_volume_change_pct` | +999,895 |
| 3 | sales_org | `sales_effort_sea_index` | -412,855 |
| 3 | sales_org | `sea_volume_change_pct` | -162,772 |
| 3 | operations | `brno_us_hours_week` | +0 |
| | **Total** | | **-5,958,723** |

By actor: vireon_move -3.35M; us_customers -1.76M; us_competitor -1.51M; sales_org -1.13M; sea_customers -0.81M; sea_competitor -0.63M; operations +0.13M; vireon +0.87M; harbor_ridge +2.24M

Lever effects: 33 valid, 0 invalid (100.0% valid); control tried 0 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 1 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: `hr_effort_index` at [89.9, 110.1] (as US volume (hr_effort_index scales US volume 1:1): harbor_ridge_monthly.csv, 10.1 points), `sea_volume_change_pct` at [-13.2488, 13.2488] (revenue_margin_monthly.csv: largest |yoy| of SEA equipment revenue (complete quarters), 13.2%).

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,650,911; Southeast Asia EUR 1,122,201.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge will concentrate its US effort on the 11 open separator deals, starting in December. We will raise our selling effort to 115 and push Mistlewick (US-SEP-2609) and the other open orders. We will ask Vireon to decide price protection for the four accounts before January closes, and will not quote new separator deals at 15% duty without that decision. (`company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `us_separator_orders_open.csv#US-SEP-2609`)
- **Tallgrass Pump Works and other US local makers**: Hold Tallgrass list prices flat through Q1 2027 and have my sales team target Harbor Ridge-pipeline US deals where Vireon is priced against us, selling the 8-week lead time from our second plant. Start in December 2026 and review monthly. (`events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`, `us_lost_deals_price_share_monthly.csv#last8`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `us_pipeline_deals.csv#summary`)
- **Regional pump makers in Southeast Asia**: From December 2026, my team holds distributor and key-account contracts in Singapore, Jakarta and Ho Chi Minh City. We cut list prices by about 2% on contested SEA bids and add a service-response guarantee in the same accounts. (`decisions.csv#spearhead-southeast-asia`, `incentive_plan_2027.csv#Southeast Asia quotas`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-02-01-11`)
- **Vireon's US customers (water utilities, food processors)**: Our US plant group pushes peers to hold open separator orders until Vireon grants price protection, and renews service contracts only with a discount. Purchasing leads this from Q1 2027 (Jan), with the first contract decisions in Jan 2027. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Our Singapore, Jakarta and Ho Chi Minh City procurement teams will shortlist the regional pump maker with a Ho Chi Minh City service centre for new dosing-pump tenders, and will hold Vireon's 2027 SEA awards until Vireon commits in writing to local service and application engineering. (`decisions.csv#spearhead-southeast-asia`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-02-01-11`, `spearhead_budget.csv#Application engineering for local water utilities`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold the US duty at 15% on EU process equipment and EU pumps. No new US trade deal or duty cut is announced in the next three months. Review the next monthly US trade bulletin reading in December 2026. (`instruments.csv#tariff-rate`, `events_log.csv#2026-11-04-31`, `us_tariffs_end_probability_daily.csv#monthly`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `instrument_readings.csv#tariffs-end-probability-9`, `tariff_schedule.csv#Singapore-6`)
- **Vireon's sales organisation (sales director and regional teams)**: Regional teams shift selling time from Southeast Asia to North America within Q1 2027: the sales director's team targets US bookings through Harbor Ridge and prepares the US office opening, while SEA teams keep only maintenance coverage. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#US entry bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Within 30 days, Aino Niemi declares the Brno tripwire breached (weekly hours below 400 since 2026-11-09) and restores at least 400 US assembly hours a week by moving fitters internally and adding overtime, with a Tampere overflow fallback for US separator orders decided by 2026-12-31. (`brno_assembly_hours_weekly.csv#since-2026-09`, `instrument_readings.csv#brno-assembly-hours-4`, `assumptions.csv#brno-hours`, `decisions.csv#brno-assembly`, `events_log.csv#2026-09-25-21`, `headcount_monthly.csv#Brno`)

*World update:* Vireon moves EUR 6M to the US, and Harbor Ridge and US customers hold quoting and orders until a January price-protection decision. SEA loses effort and budget while a rival cuts prices. Brno is below the 400-hour need, the 15% duty stays, and the 11 open US separator orders carry a computed EUR 620k margin gap (31% vs 18%).
- Chain vireon -> harbor_ridge -> us_customers: Harbor Ridge will not quote new 15%-duty separators without a Vireon price-protection decision. US customers then hold open orders and renewals, so volume and renewal rate fall before the US spend can convert.
- Chain vireon -> sales_org -> sea_competitor -> sea_customers: Moving budget and selling time away from SEA removes its flat-quota effort. The SEA rival cuts prices and offers service guarantees, and SEA buyers hold 2027 awards until Vireon commits to local service.
- Chain trade_policy -> us_competitor: With the 15% duty held, Vireon's US price stays surcharged, so Tallgrass can hold price and win price-driven deals. Price-driven losses are already 42.9% month-to-date.
- Chain operations -> us_customers: Brno hours sit at 376 against 400 with fitters down from 12 to 10. Delivery slips on US orders, reinforcing the lead-time gap with Tallgrass's 8-week offer and pushing customers to hold.

*Surprise for next round:* Two more Brno separator fitters give notice in December. Weekly US assembly hours drop well below 400, and Mistlewick's 830 planned hours slip past its 2027-03-12 ship date. (plausible because: Two fitters already left in November, headcount shows 5 leavers in November, and hours have been below 400 for three weeks.)

*Vireon responds:* Fix Brno and protect margin first: price protection for 4 accounts, EUR 2M of US spend held until hours recover, EUR 2M to a SEA service centre.. Change course if: If Brno is not back at 400+ hours by 2026-12-31 or tariff end probability falls below 20%, move the held EUR 2M back to the US and revisit the 15% duty plan.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge holds new separator quotes at 15% duty until Vireon decides price protection, then works the 11 open deals from December. We prioritise the four price-protection accounts and tell Vireon in writing that Mistlewick (US-SEP-2609) ship timing is at risk from Brno hours. (`events_log.csv#2026-10-22-26`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `us_separator_orders_open.csv#US-SEP-2609`, `decisions.csv#spearhead-southeast-asia`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds list prices flat through Q1 2027 and has its US sales team, starting December 2026, target Harbor Ridge-pipeline deals where Vireon is priced against us. We sell our 8-week lead time from the second plant, aimed first at accounts where Vireon's Brno delays threaten delivery dates. Monthly review. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `us_lost_deals_price_share_monthly.csv#last8`)
- **Regional pump makers in Southeast Asia**: From Jan 2027, my Singapore, Jakarta and Ho Chi Minh City teams hold distributor and key-account contracts and keep the ~2% list-price cut on contested SEA bids. From Mar 2027 we add a written service-response guarantee and offer the HCMC service centre to SEA tenders Vireon is no longer covering. (`decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`)
- **Vireon's US customers (water utilities, food processors)**: Through Q1 2027 our US plant group keeps the 11 open separator orders on hold until Vireon decides price protection for the four requesting accounts in January. Purchasing renews service contracts only with a discount, starting with the first contract decisions in January 2027. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Procurement teams in Singapore, Jakarta and Ho Chi Minh City shortlist the regional pump maker with a Ho Chi Minh City service centre for new dosing-pump tenders from December 2026. We hold Vireon's 2027 SEA awards until Vireon commits in writing to local service and application engineering. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_budget.csv#Application engineering for local water utilities`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold the US duty at 15% on EU process equipment and EU pumps. Announce no new US trade deal or duty cut in the next three months, and review the December 2026 US trade bulletin reading. (`instruments.csv#tariff-rate`, `events_log.csv#2026-11-04-31`, `instruments.csv#tariffs-end-probability`, `events_log.csv#2026-11-15-33`, `us_tariffs_end_probability_daily.csv#monthly`)
- **Vireon's sales organisation (sales director and regional teams)**: From January 2027 (month 1), the sales director's team puts selling time into the Harbor Ridge US pipeline and the 11 open separator deals. SEA teams in Singapore, Jakarta and Ho Chi Minh City drop to maintenance coverage, with no new SEA bids or contract pushes. New US separator quotes wait for the January price-protection decision. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Distributor rebate`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Aino Niemi, within 30 days: move fitters internally and add overtime to restore at least 400 Brno US assembly hours a week. By 2026-12-31 decide the Tampere overflow fallback for US separator orders, starting with Mistlewick (830 h, ship 2027-03-12). (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `assumptions.csv#brno-hours`, `events_log.csv#2026-09-25-21`, `headcount_monthly.csv#Brno`)

*World update:* Vireon moves EUR 6M to the US. Harbor Ridge and US customers hold quotes and orders until a January price-protection decision. SEA loses effort and budget while a rival cuts prices. Brno is at 376 hours, below the 400-hour need, and two more fitters give notice. The 15.1% duty stays, and the 11 open US separator orders carry a EUR 620k margin gap (31% vs 18%).
- Chain trade_policy -> harbor_ridge -> us_customers -> us_competitor: The 15% duty holds, so Harbor Ridge quotes nothing at 15% until price protection is decided. US customers hold the 11 orders. Tallgrass presses lead time, since Brno shortfalls weaken Vireon's delivery credibility.
- Chain operations -> us_separator_orders_open.csv -> us_customers -> harbor_ridge: Brno hours below 400 put Mistlewick's 830 planned hours at risk of slipping past 2027-03-12. Harbor Ridge has already flagged this in writing, so the Tampere fallback decision now gates a US delivery.
- Chain sales_org -> sea_customers -> sea_competitor: Sales moves SEA teams to maintenance coverage. Buyers hold 2027 awards until Vireon commits to local service. The rival with an HCMC centre and a service guarantee takes the open tenders.
- Chain us_customers -> us_service_contract_renewals.csv -> operations: Discount-led renewals already produced three lapses worth about EUR 237k a year. Renewals stay discount-led until January, so further lapses compound the Brno delivery risk on the same accounts.

*Surprise for next round:* Tampere overflow for US separator orders is decided by 2026-12-31, but Tampere capacity is needed for European orders, so EU deliveries slip while US hours stay short. (plausible because: Tampere is kept for European orders and was the rejected alternative for US assembly, so moving US work there creates a capacity conflict.)

*Vireon responds:* Fix Brno and protect margin first: hold EUR 2M of US spend, fund a SEA service centre with EUR 2M, keep price protection for the 4 accounts.. Change course if: Brno weekly US hours are back at or above 400 for consecutive weeks AND the tariff-end probability rises well above 27%; then shift the held EUR 2M back to US (threshold is my assumption).

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps quoting new US separators at 15% duty on hold until Vireon decides price protection. Once it does, Harbor Ridge lifts selling effort to about 120 from January 2027 and works the 11 open deals, prioritising the four price-protection accounts and Mistlewick (US-SEP-2609), with written notice that Brno hours put its ship date at risk. (`company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `us_separator_orders_open.csv#US-SEP-2609`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices flat through Q1 2027. From December 2026, its US sales team targets Harbor Ridge-pipeline deals where Vireon is priced against us, starting with accounts whose Brno-driven delivery dates are at risk. We sell our 8-week lead time from the second plant. Monthly review. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `us_lost_deals_price_share_monthly.csv#last8`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: Hold the ~2% list-price cut on contested SEA bids and run Singapore, Jakarta and HCMC key-account contracts from Jan 2027. From Mar 2027, offer the HCMC service centre and a written service-response guarantee to SEA tenders Vireon no longer covers. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `decisions.csv#spearhead-southeast-asia`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: From Jan 2027, Purchasing releases the 11 open US separator orders for the four price-protection accounts once Vireon confirms the grant in writing. The other seven stay on hold. Service renewals remain discount-only. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`)
- **Water utilities and food processors in Southeast Asia**: Procurement teams in Singapore, Jakarta and Ho Chi Minh City keep the regional pump maker with an HCMC service centre on the shortlist for new dosing-pump tenders. We hold Vireon's 2027 SEA awards until Vireon commits in writing to local service and application engineering. (`events_log.csv#2026-02-01-11`, `spearhead_budget.csv#Application engineering for local water utilities`, `events_log.csv#2026-11-16-34`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold the US duty at 15% on EU process equipment and EU pumps through the next three months. Announce no new US trade deal or duty cut. Review the December 2026 US trade bulletin reading. (`instruments.csv#tariff-rate`, `events_log.csv#2026-11-04-31`, `instrument_readings.csv#tariffs-end-probability-9`, `us_tariffs_end_probability_daily.csv#monthly`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales director's team concentrates selling time on the Harbor Ridge US pipeline and the 11 open separator deals from January 2027. SEA teams in Singapore, Jakarta and Ho Chi Minh City stay at maintenance coverage, with no new SEA bids or contract pushes, and no effort is put into new SEA hires. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#US entry bonus`, `events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Aino Niemi, within 30 days: move fitters internally and add overtime to restore at least 400 Brno US assembly hours a week (from 376 in the 2026-11-23 week). Decide the Tampere overflow fallback for US separator orders by 2026-12-31, protecting the Mistlewick 830 h order against the 2027-03-12 ship date. (`decisions.csv#brno-assembly`, `assumptions.csv#brno-hours`, `brno_assembly_hours_weekly.csv#since-2026-09`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`)

*World update:* Vireon moves EUR 6M to the US and leaves SEA on the Singapore team. Brno is at 376 US assembly hours against a 400 need, with two more fitters resigning. Harbor Ridge and US customers hold quotes and orders until January's price-protection decision. The 15.1% duty stays. The 11 open separators carry a EUR 620k margin gap (31% vs 18%).
- Chain operations -> harbor_ridge -> us_customers -> us_competitor: Brno hours below 400 keep Harbor Ridge quotes on hold and the seven non-price-protection orders held. Tallgrass then targets the delayed accounts with flat prices and its 8-week lead time.
- Chain sales_org -> sea_customers -> sea_competitor: Shifting selling time to the US through the pay plan cuts SEA to maintenance. SEA buyers hold 2027 awards and shortlist the HCMC-service regional maker, which then wins the uncovered tenders.
- Chain trade_policy -> us_competitor -> harbor_ridge: The 15% duty holds, keeping Vireon's price gap versus Tallgrass. Price-driven losses stay high, so Harbor Ridge's upside depends on the price-protection decision.

*Vireon responds:* Stay the course: fix Brno hours to 400+, hold US spend at EUR 2M, fund the SEA service centre, keep price protection at 4 accounts.. Change course if: Brno holds at or above 400 hours for 4 consecutive weeks and tariff end probability rises above 31%, then move spend toward the US.
