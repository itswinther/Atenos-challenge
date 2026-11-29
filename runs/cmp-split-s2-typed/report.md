# Proven Play debrief: Split the 2027 spearhead budget: EUR 3.5M Southeast Asia, EUR 2.5M defending the US

Run `cmp-split-s2-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 2.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 3]** Price protection with 15% duty locks in margin loss. US-SEP-2603 falls from about 31% to 18% margin, and the EUR 2.5M defence budget does not address duty. Ledger gap on the 11 open separators.  
  Actors: trade_policy, harbor_ridge, us_customers. Data: `us_separator_orders_open.csv#US-SEP-2603`, `LEDGER:us_separators_at_15pct`, `decisions.csv#spearhead-southeast-asia`
- **F2 [weakness, high, round 1]** Brno is below the 400 h/week threshold and falling with fitter count. Brindlemoor and Juniper Reach Wastewater (2604) are now on Tallgrass 8-week quotes, so US defence wins may ship late.  
  Actors: operations, us_customers. Data: `brno_assembly_hours_weekly.csv#since-2026-09`, `us_separator_orders_open.csv#US-SEP-2604`, `headcount_monthly.csv#Brno`, `LEDGER:brno`
- **F3 [weakness, high, round 2]** Brno readings are stale in the record. The 410 reading (2026-10-19) says holding, but weekly data shows 376 and the tripwire fired. The brno-hours assumption still reads holding, so the breach is not acted on in the decision record.  
  Actors: operations, trade_policy. Data: `instrument_readings.csv#brno-assembly-hours-4`, `brno_assembly_hours_weekly.csv#since-2026-09`, `assumptions.csv#brno-hours`, `decisions.csv#brno-assembly`, `LEDGER:instrument_drift`
- **F4 [weakness, high, round 1]** Sales incentives pay on US bookings (60% weight), and SEA new hires earn no commission for six months. The stated SEA focus is unlikely to hold, so the EUR 3.5M SEA budget may go unspent.  
  Actors: sales_org, sea_customers. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`
- **F5 [opportunity, high, round 3]** The EUR 1.5M distributor and service line is the fastest route to the multi-year service terms SEA customers want. Singapore and Vietnam 0% agreement rates keep Vireon at price parity there.  
  Actors: sea_customers, sea_competitor, trade_policy. Data: `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `events_log.csv#2026-02-01-11`
- **F6 [interaction, medium, round 1]** Price is the top loss reason in the joint Harbor Ridge pipeline, and Tallgrass competes on lead time. Holding list price against 8-week quotes is a price-versus-lead-time contest on the same accounts.  
  Actors: harbor_ridge, us_competitor, us_customers. Data: `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-05-14-13`
- **F7 [interaction, medium, round 1]** The 3% rebate is funded from the international budget in the plan, but Harbor Ridge wants the US budget to pay it. The split has no rebate line, and US volume growth has been negative in most recent months.  
  Actors: harbor_ridge, sales_org. Data: `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`
- **F8 [opportunity, medium, round 2]** Price-defence calls with Harbor Ridge are the clearest near-term lever. Its commission on list value aligns it with protecting list price, but it declines a Brindlemoor cut unless Vireon funds it.  
  Actors: harbor_ridge, us_competitor. Data: `company_profile.csv#Harbor Ridge commercial model`, `us_pipeline_deals.csv#summary`, `events_log.csv#2026-10-22-26`
- **F9 [weakness, medium, round 2]** SEA application engineering is small and no local service provider is named. The rival already has an HCMC service centre, and the sales allocation in the move differs from the budget record, so SEA budget may not turn into awards.  
  Actors: sea_customers, sea_competitor, sales_org. Data: `spearhead_budget.csv#Application engineering for local water utilities`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`
- **F10 [opportunity, medium, round 1]** Part of the EUR 2.5M US defence budget could fund Brno fitter hiring or overtime. That would protect the two large ship dates, but only if spent before mid-January.  
  Actors: operations. Data: `assumptions.csv#brno-hours`, `headcount_monthly.csv#Brno`
- **F11 [opportunity, medium, round 1]** Tariff end probability is 27%. If tariffs end, the 15% duty gap and the 12% US surcharge shrink, the price-protection case weakens, and the SEA case regains weight.  
  Actors: trade_policy. Data: `us_tariffs_end_probability_daily.csv#monthly`, `spearhead_market_comparison.csv#Price position against local competitors`, `LEDGER:tariffs_end_probability_pct`
- **F12 [interaction, medium, round 3]** A loop: US price pressure narrows margins while SEA awards go to HCMC rivals. Vireon loses both its SEA growth and its US price position at the same time.  
  Actors: sales_org, sea_customers, us_competitor. Data: `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-05-14-13`

## Decision points

- **Restore Brno to at least 400 h/week or cost the Tampere fallback for US-SEP-2604 (780 h).** by 2026-12-07, on signal: Brno weekly hours for US orders against 400 h/week, and fitter count after the two November leavers.
- **Whether to fund the 3% rebate from the US budget or the international budget, and whether to fund any Brindlemoor price cut.** by 2026-12-07, on signal: Harbor Ridge US volume growth in the latest months and the rebate line in the plan.
- **Whether to keep the 3.5M/2.5M split or move the SEA distributor and service line ahead of sales expansion.** by Next 31-day tariff check, on signal: Whether SEA customers sign multi-year service terms and whether SEA new-hire commissions are changed.
- **Whether to hold or cut duty-protected price on the open separator accounts, given the margin gap.** by Next 31-day tariff check, on signal: Effective US duty rate on EU separators and the status of the US price-protected accounts.

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| Is Brno assembly for US separator orders at or above the 400 h/week threshold? | brno_assembly_hours_weekly.csv weekly hours and headcount_monthly.csv Brno | At least 400 assembly hours a week for US orders by mid-January 2027 | Below 400 h/week but rising for consecutive weeks, with fitter hiring confirmed | Below 400 h/week in mid-January 2027 with fitter count still falling | Mid-January 2027 or any week below 400 h after the 2026-12-07 decision |
| What tariff does the US charge on EU process equipment? | The US trade bulletin | Below 10 percent | 10 to 15 percent | 15 percent or more | Tariff reaches 10 percent |

## How to strengthen the move

- Reconcile the spearhead_budget.csv SEA sales line with the move before any spend, and name the local service provider and dated Singapore/Jakarta contacts first.
- Add an SEA-linked commission or accelerator for new hires, since the current plan pays SEA reps nothing for six months.
- Fund the Brno fitter gap from the US EUR 2.5M line now, and correct the brno-hours assumption to reflect the 376 reading.
- Set a rebate line with a named budget owner before Harbor Ridge is promised the 3%.
- Assumption (not in facts): the EUR 1.5M service line can be contracted within the Dec 2026 to Feb 2027 window.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 383,679,517 | -0.88M | -0.88M |
| After round 1 | 382,344,829 | -1.33M | -2.22M |
| After round 2 | 381,054,654 | -1.29M | -3.51M |
| After round 3 | 381,593,467 | +0.54M | -2.97M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +501,650 |
| 0 | vireon_move | `us_spend_eur_m` | -1,382,654 |
| 1 | harbor_ridge | `hr_effort_index` | +948,686 |
| 1 | us_competitor | `us_win_rate_pct` | -911,100 |
| 1 | sea_competitor | `sea_price_vs_local` | -260,276 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -431,290 |
| 1 | sea_customers | `sea_volume_change_pct` | -916,269 |
| 1 | sales_org | `sales_effort_sea_index` | -374,594 |
| 1 | sales_org | `us_win_rate_pct` | +489,168 |
| 1 | operations | `brno_us_hours_week` | +120,986 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | harbor_ridge | `hr_effort_index` | +467,439 |
| 2 | us_competitor | `us_win_rate_pct` | -419,750 |
| 2 | sea_competitor | `sea_volume_change_pct` | -323,020 |
| 2 | us_customers | `us_service_renewal_rate_pct` | -132,837 |
| 2 | us_customers | `us_volume_change_pct` | -512,428 |
| 2 | sea_customers | `sea_volume_change_pct` | -484,530 |
| 2 | sales_org | `sales_effort_sea_index` | +0 |
| 2 | operations | `brno_us_hours_week` | +114,952 |
| 3 | harbor_ridge | `hr_effort_index` | +264,460 |
| 3 | us_competitor | `us_win_rate_pct` | +355,519 |
| 3 | sales_org | `sales_effort_sea_index` | -342,599 |
| 3 | sales_org | `us_win_rate_pct` | +355,519 |
| 3 | operations | `brno_us_hours_week` | -94,087 |
| | **Total** | | **-2,967,054** |

By actor: sea_customers -1.40M; us_customers -1.08M; us_competitor -0.98M; vireon_move -0.88M; sea_competitor -0.58M; vireon +0.00M; sales_org +0.13M; operations +0.14M; harbor_ridge +1.68M

Lever effects: 31 valid, 0 invalid (100.0% valid); control tried 0 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 0 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: `hr_effort_index` at [89.9, 110.1] (as US volume (hr_effort_index scales US volume 1:1): harbor_ridge_monthly.csv, 10.1 points).

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,725,383; Southeast Asia EUR 1,152,512.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Over Dec 2026 to Feb 2027, Harbor Ridge (Vireon's US distributor) accepts the price-protection offer for the four open separator accounts (Juniper Reach Poultry, Brindlemoor Water, Juniper Reach Wastewater, Rushholt Produce). We run joint price-defence calls on deals lost on price, starting December, and we raise our US separator selling effort. We also tell Vireon that our 3% rebate must be funded from the US budget, not the international growth budget. (`company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `decisions.csv#spearhead-southeast-asia`)
- **Tallgrass Pump Works and other US local makers**: Hold our US list prices through Q1 2027 and target the four open separator accounts and Harbor Ridge price-lost deals with 8-week lead-time quotes from our second plant. Brief reps in December, start outreach in January. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`, `spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Regional pump makers in Southeast Asia**: Cut our SEA list prices about 2% on dosing and process pumps in Singapore, Jakarta and Ho Chi Minh City from January 2027. Our Ho Chi Minh City service team visits Vireon's target utilities and distributors in the same window to lock in multi-year service agreements. (`events_log.csv#2026-02-01-11`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `spearhead_market_comparison.csv#Price position against local competitors`, `decisions.csv#spearhead-southeast-asia`, `incentive_plan_2027.csv#Southeast Asia new hires`)
- **Vireon's US customers (water utilities, food processors)**: Over the next three months, the US purchasing team will hold renewals hostage to discounts: for each lapsing SC-US contract, we will demand a discount before renewing, and we will press Brindlemoor (price protection requested) to lock in its list price before its 2026-12-18 ship date. We will also ask Harbor Ridge for a written price-match offer on open separator orders. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `us_separator_orders_open.csv#US-SEP-2603`, `us_separator_orders_open.csv#US-SEP-2608`)
- **Water utilities and food processors in Southeast Asia**: In Dec 2026 to Feb 2027, I keep Vireon on our SEA pump and separator shortlists but defer new award volume until Vireon names a local service provider and a Singapore/Jakarta contact with dated commitments. I ask for regional references and a service response time in writing before the next tender round. (`spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`, `company_profile.csv#Southeast Asia`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: No change to US duties in the next three months. Hold the 15% rate on EU process equipment and pumps, keep the Singapore and Vietnam 0% agreement rates in force, and review the US tariff rate at its next 31-day check. (`instruments.csv#tariff-rate`, `decisions.csv#spearhead-southeast-asia`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `us_tariffs_end_probability_daily.csv#monthly`)
- **Vireon's sales organisation (sales director and regional teams)**: From December 2026, the regional sales teams shift selling time from Southeast Asia to closing US deals, prioritising the four open separator accounts with price-protection requests and joint Harbor Ridge pursuits on price-lost deals. SEA effort drops about 10%, with Singapore and Jakarta keeping coverage of existing customers. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia new hires`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Treat the Brno tripwire as breached and escalate now. Aino Niemi reviews the 400 h/week threshold by 2026-12-07. Until Brno shows 400 h/week, no new US separator orders are scheduled at Brno, and Juniper Reach US-SEP-2604 (780 h) is costed for a Tampere fallback. Add fitter capacity and overtime to close the gap. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `assumptions.csv#brno-hours`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `meetings.csv#brno-capacity`)

*World update:* Split budget (SEA EUR 3.5M, US EUR 2.5M) shifts selling effort to US deals from December. Price protection for four separator accounts is accepted, but Brno is below 400 h/week with 10 fitters, and Tallgrass and Bramwell-type price pressure continues. Brno tripwire is breached and the 15% duty leaves a EUR 620,000 margin gap on the 11 open separators (ledger).
- Chain sales_org -> sea_customers -> sea_competitor: Sales shifts effort out of SEA (60% US bonus weight, no SEA accelerator). Buyers defer award volume until Vireon shows local service, and the rival cuts price and locks in service deals, widening the gap.
- Chain harbor_ridge -> us_customers -> us_service_renewal: Price protection and joint pricing on the four accounts invite other US buyers to demand discounts. Lapses after discount requests are already observed, so renewal rate falls.
- Chain operations -> us_customers -> us_competitor: Brno shortfall threatens Brindlemoor's 2026-12-18 ship date. Brindlemoor pushes for list-price lock-in while Tallgrass offers 8-week lead times, so a delivery miss could hand the order to a rival.

*Surprise for next round:* Brindlemoor (US-SEP-2603) moves to the Tallgrass 8-week quote, citing Brno delay risk, and asks Harbor Ridge for a price cut. (plausible because: Brindlemoor has requested price protection and is due to ship 2026-12-18, Brno hours are 376 a week with 10 fitters, and Tallgrass is offering 8-week lead times.)

*Vireon responds:* Keep the EUR 3.5M / 2.5M split and give price protection to the three open separator accounts other than Brindlemoor. Hold Brno output at the current rate.. Change course if: Brno stays below 400 h/week after the 2026-12-07 review, or the tariff end probability falls below 20%. Then move to option 2.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps price-defence calls and effort on the three price-protected separator accounts and on joint price-lost pursuits from December. We decline a Brindlemoor price cut unless Vireon funds it outside our commission base. We also ask Vireon to fund the 3% rebate from the US budget. (`company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: From January 2027, Tallgrass uses its 8-week second-plant lead time to quote Vireon's open US separator accounts and Harbor Ridge price-lost deals. Hold US list prices through Q1 2027 and keep Brindlemoor on the 8-week quote. Reps brief in December; outreach starts January. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Regional pump makers in Southeast Asia**: Keep the 2% SEA list-price cut in Singapore, Jakarta and Ho Chi Minh City from January 2027 with no further cut. Our Ho Chi Minh City service team signs multi-year service agreements with Vireon's target utilities and distributors in Dec 2026 to Feb 2027, and we offer Jakarta accounts the same terms. (`spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-11-16-34`, `events_log.csv#2026-02-01-11`, `dosing_pump_market_annual.csv#2024-0`)
- **Vireon's US customers (water utilities, food processors)**: Brindlemoor (purchasing) moves US-SEP-2603 to the Tallgrass 8-week quote and asks Harbor Ridge for a price cut. We keep the lapsing SC-US renewals (Rookmere, Fenmoor, Garnetholt, Kettlewick, Pellmoor) on hold until Vireon offers a discount, and use the Tallgrass quote as leverage. (`us_separator_orders_open.csv#US-SEP-2603`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`)
- **Water utilities and food processors in Southeast Asia**: Keep Vireon on our SEA shortlists but widen the deferral: from March 2027, we move the next SEA tender awards to regional pump makers that already have Ho Chi Minh City service coverage, and we hold Vireon awards until it names a local service provider and dated Singapore/Jakarta contacts. (`decisions.csv#spearhead-southeast-asia`, `spearhead_budget.csv#Application engineering for local water utilities`, `events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duties on EU process equipment and pumps at 15% through the next three months, with no new duty change. Keep Singapore and Vietnam 0% agreement rates in force. Review the US tariff rate at the next 31-day check. (`instruments.csv#tariff-rate`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org shifts further effort from SEA to US separator and renewal deals from month 3. Singapore and Jakarta keep existing-customer coverage only. Reps prioritise the three price-protected open separator accounts and joint Harbor Ridge price-defence calls, and drop new SEA pursuits. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Restore Brno US assembly to at least 400 h/week by Jan 2027: add overtime now and redeploy or hire fitters to replace the two November leavers (Aino Niemi owns, decision by 2026-12-07). Keep US-SEP-2604 (780 h) costed for a Tampere fallback if Brno is not at 400 h/week by mid-January. (`brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `assumptions.csv#brno-hours`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `instrument_readings.csv#brno-assembly-hours-4`)

*World update:* Split budget shifts selling effort to US deals from December. Brindlemoor moved to Tallgrass's 8-week quote. Brno runs at 376 h/week with 10 fitters, below the 400 h tripwire. Harbor Ridge declines a Brindlemoor cut and asks Vireon to fund the rebate. SEA customers are deferring awards.
- Chain operations -> us_customers -> us_competitor -> harbor_ridge: Brno hours below 400 delay US separator ship dates. Brindlemoor moves to Tallgrass's 8-week quote and asks for a price cut. Harbor Ridge refuses the cut, so the price pressure stays on Vireon.
- Chain sales_org -> sea_customers -> sea_competitor: The 60% US bonus and the North America-only accelerator pull rep time from SEA. SEA customers defer awards, and the Ho Chi Minh City rival locks in service terms with the same accounts.
- Chain us_customers -> us_competitor -> us_customers: Lapsing SC-US renewals are held for discounts and Tallgrass's quote is used as leverage. Renewal rates fall while Tallgrass pressure grows.
- Chain trade_policy -> us_competitor -> harbor_ridge: The unchanged 15% duty keeps Vireon's US price position weak. Price is 40-45% of US losses, so Tallgrass and Harbor Ridge price-lost deals stay the battleground.

*Surprise for next round:* Juniper Reach Wastewater (US-SEP-2604, 780 h, ship 2027-01-15) moves to Tallgrass's 8-week quote because Brno is still below 400 h/week in mid-January. (plausible because: Brno has been below 400 h since 2026-11-09 with 10 fitters, the Tampere fallback is costed but not chosen, and Brindlemoor has already moved on the same delay risk.)

*Vireon responds:* Stay the course on the split; direct Aino Niemi's Brno recovery and keep the Tampere fallback costed.. Change course if: Brno is still below 400 h/week in mid-January, or the tariff review or the 2027 lost-on-price share moves materially; then shift budget toward US defence.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps price-defence calls and effort on the three price-protected separator accounts and joint price-lost pursuits from December, raising selling effort. We decline any Brindlemoor price cut unless Vireon funds it outside our commission base, and we ask Vireon to fund the 3% rebate from the US budget. (`company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-10-22-26`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass keeps US list prices flat through Q1 2027 and pursues Vireon's three price-protected separator accounts and Harbor Ridge price-lost deals with 8-week second-plant quotes from January. Brindlemoor and Juniper Reach Wastewater stay on our quotes. We review list prices in April 2027 against Brno's delivery record. (`us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: Hold the 2% SEA list-price cut with no further cut. Ho Chi Minh City service team signs multi-year service agreements with target utilities and distributors through Dec 2026 to Feb 2027, and extends the same terms to Jakarta accounts. Pursue SEA tenders Vireon has deferred. (`events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `incentive_plan_2027.csv#Southeast Asia quotas`, `spearhead_market_comparison.csv#Price position against local competitors`)
- **Vireon's US customers (water utilities, food processors)**: Hold the lapsed SC-US renewals (Rookmere, Fenmoor, Garnetholt, Kettlewick, Pellmoor) until Vireon offers a discount, and use the Tallgrass 8-week quote as leverage. Keep Brindlemoor and Juniper Reach Wastewater on Tallgrass quotes. Re-test Vireon's price offer at each renewal date. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `us_separator_orders_open.csv#US-SEP-2603`, `world_update#round2-brno-376`)
- **Water utilities and food processors in Southeast Asia**: Keep Vireon on our SEA shortlists but hold all new award volume. From March 2027, move the next SEA tender awards to regional pump makers that already have Ho Chi Minh City service coverage. Vireon regains awards only after it names a local service provider and dated Singapore/Jakarta contacts. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `events_log.csv#2026-11-16-34`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Trade policy and regulators (US, EU, ASEAN)**: No change to US duties in the next three months: hold 15% on EU process equipment and pumps, keep the Singapore and Vietnam 0% agreement rates in force, and review the US tariff rate at the next 31-day check. (`instruments.csv#tariff-rate`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `decisions.csv#spearhead-southeast-asia`, `us_tariffs_end_probability_daily.csv#monthly`)
- **Vireon's sales organisation (sales director and regional teams)**: Regional sales teams move the remaining SEA effort to US separator and renewal deals from month 6. Singapore and Jakarta keep existing-customer coverage only. Reps work the three price-protected open separator accounts and joint Harbor Ridge price-defence calls on price-lost deals. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Aino Niemi decides by 2026-12-07 to restore Brno US assembly to at least 400 h/week by mid-January 2027: add overtime now, redeploy or hire fitters to replace the two November leavers, and keep the Tampere fallback for US-SEP-2604 (780 h) costed. Keep the EUR 3.5M / 2.5M split unchanged. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `assumptions.csv#brno-hours`, `meetings.csv#brno-capacity`)

*World update:* Split (SEA EUR 3.5M, US EUR 2.5M) shifts US selling effort from December. Brindlemoor and Juniper Reach Wastewater are on Tallgrass 8-week quotes. Brno runs at 376 h/week on 10 fitters, below 400. Harbor Ridge refuses a Brindlemoor cut. SEA awards are deferred.
- Chain sales_org -> sea_customers -> sea_competitor: Flat SEA quotas with no accelerator push reps to US deals from month 6. SEA customers hold awards and move them to HCMC-covered rivals, which sign multi-year service terms.
- Chain operations -> us_competitor -> us_customers: Brno below 400 h/week moves US-SEP-2603 and US-SEP-2604 to Tallgrass's 8-week quote. Customers use that quote as leverage to hold the lapsed SC-US renewals until a discount is offered.
- Chain harbor_ridge -> sales_org -> us_customers: Harbor Ridge earns 23% on list value, so it backs list-price defence and joint price-lost pursuits. This pulls sales effort to US deals, but customers still demand discounts before renewing.

*Vireon responds:* Stay the course on the split and direct the Brno recovery to 400 h/week, with no lever changes yet.. Change course if: Brno is still below 400 h/week at the mid-January 2027 review, or the tariff end probability moves materially from 27% at the next 31-day check, then rebalance spend or revisit surcharge.
