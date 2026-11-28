# Counterplay debrief: Southeast Asia as the 2027 spearhead market, plus a no-budget defence of the US base through Harbor Ridge

Run `cmp-sea-all-in-defend-s7-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 7.

## Findings (ranked by euro impact)

- **F1 [interaction, high, round 1]** Price protection at the 5% cap holds US separator margin near 31% versus 18% at the 15% case, so the cap protects margin. Vireon still funds the discount, while Harbor Ridge's commission on list value is unaffected.  
  Actors: us_customers, harbor_ridge, vireon. Data: `us_separator_orders_open.csv`, `events_log.csv#2026-10-22-26`, `company_profile.csv#Harbor Ridge commercial model`
- **F2 [weakness, high, round 1]** The spearhead has no sales lever. Sales org runs no SEA push, SEA quotas are flat, and new SEA hires earn no commission for six months, so the sales expansion is unlikely to book in 2027.  
  Actors: sales_org, vireon. Data: `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-11-16-34`
- **F3 [weakness, high, round 1]** Pay plans reward US bookings only. The sales director bonus is 60% US-weighted and the 1.5x accelerator applies only in North America, so the spearhead has no incentivised owner.  
  Actors: sales_org, vireon. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`
- **F4 [weakness, high, round 1]** The US tariff reads 15.1%, which the instrument marks not holding. The decision's 5% tripwire sits far from the instrument's 10% revisit point, and trade policy's 'no change' reading conflicts with the armed signal.  
  Actors: trade_policy, vireon. Data: `instruments.csv#tariff-rate`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-15-33`
- **F5 [interaction, high, round 2]** SEA awards stay deferred until Vireon names Indonesia and Vietnam service partners and references. Procurement is also inviting the HCMC rival to bid. The distributor and service line is the only budget line aimed at this, and its timing is unclear.  
  Actors: sea_customers, sales_org. Data: `events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Existing presence`
- **F6 [interaction, medium, round 1]** The Harbor Ridge rebate claim is unfunded and draws on the same international growth pool as SEA. Harbor Ridge's effort lift to 115 is conditional on settlement, and its rebate was zero in every month despite growth, so the trigger is unclear.  
  Actors: harbor_ridge, sales_org. Data: `incentive_plan_2027.csv#Distributor rebate`, `decisions.csv#spearhead-southeast-asia`, `harbor_ridge_monthly.csv#last6`
- **F7 [opportunity, medium, round 1]** Price-lost deals are 42.9% of monthly US losses, above the 35% holding line. Joint selling targets the largest loss driver, but without a price concession it lacks the lever that matters most.  
  Actors: harbor_ridge, sales_org. Data: `us_pipeline_deals.csv#summary`, `instruments.csv#lost-on-price`
- **F8 [opportunity, medium, round 1]** Tallgrass has a flat price and an 8-week lead time from its second US plant, and is pitching Harbor Ridge incumbent deals. Vireon can counter on lead time, but Tallgrass is also targeting the joint-pricing deals.  
  Actors: us_competitor, harbor_ridge. Data: `events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`
- **F9 [weakness, medium, round 1]** The Brno tripwire has fired: US separator assembly is at 376 hours a week against the 400 trigger. The decision record still shows 410 as holding, and Tampere is the fallback if the backfill slips. The 388 figure in Operations' reaction is unsourced.  
  Actors: operations. Data: `decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `brno_assembly_hours_weekly.csv`
- **F10 [weakness, medium, round 2]** Rookmere and Fenmoor lapsed after asking for a discount, and service renewals are at 84.2%. No lever covers renewals, so renewing at list is not secured.  
  Actors: us_customers, sales_org. Data: `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`

## Decision points

- **Whether to keep the SEA spearhead at its current budget with no sales push, or re-scope it to fund service partners and an owner.** by 2026-12 (before the December sales shift), on signal: Named Indonesia and Vietnam service partners and references, and a change to SEA pay plans (F2, F3, F5).
- **Whether to settle the Harbor Ridge rebate claim, and on what trigger definition, before joint selling starts.** by 2026-12, on signal: Harbor Ridge's effort index stays at today's level while the claim is open (F6).
- **Whether to hold the 5% price-protection cap or pull back if margin or win rates slip.** by 2027-02-23, on signal: Written price protection signed by the four open separator accounts, and the price-lost share against the 35% line (F1, F7).
- **Whether to keep the Brno backfill or move US separator assembly to Tampere full time.** by 2026-12 (backfill start) and each week after, on signal: Weekly Brno hours against the 400 trigger, with Tampere cover in place for any short week (F9).
- **Whether to revisit the SEA spearhead on tariff grounds.** by Next 31-day trade bulletin reading, on signal: US duty reading moving to 10% or below, or to 5% or below per the decision's own tripwire (F4).

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| What tariff does the US charge on EU process equipment? | The US trade bulletin | below 10 | 10 to 15 | 15 or more | Tariff reaches 10% |
| Share of lost US deals with price as the loss reason | Joint pipeline with Harbor Ridge, internal | 35 or more | 25 to 35 | below 25 | Below 20% (proposal) |
| Brno assembly hours for US separator orders per week | brno_assembly_hours_weekly.csv | 400 or more a week (assumption: the trigger level) | below 400 with backfill hires in progress (assumption) | below 400 with no backfill and Tampere fallback active (assumption) | Below 400 a week |

## How to strengthen the move

- Make the SEA spend contingent on named Indonesia and Vietnam service partners by a set date, and pay SEA reps commission from the first booking (F2, F5).
- Create a single SEA sales owner with a regional accelerator, and remove the North America-only 1.5x rule (F3).
- Tie price protection to renewal terms so the 5% cap comes with service-contract commitments from Rookmere and Fenmoor (F1, F10).
- Settle or contest the Harbor Ridge rebate with a written trigger definition, and keep it out of the SEA pool (F6).
- Use the second-plant 8-week lead time as the counter to Tallgrass in joint pricing calls (F8).
- Correct the Brno decision record from 410 to the 376 reading and set the Tampere fallback as a named action (F9).
- Align the tariff tripwire with the instrument's 10% revisit point and log the 15.1% reading as not holding (F4).

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 385,420,493 | +0.86M | +0.86M |
| After round 1 | 383,277,993 | -2.14M | -1.28M |
| After round 2 | 382,395,634 | -0.88M | -2.16M |
| After round 3 | 380,954,905 | -1.44M | -3.61M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +859,972 |
| 1 | harbor_ridge | `hr_effort_index` | +1,799,002 |
| 1 | us_competitor | `us_win_rate_pct` | -1,439,933 |
| 1 | sea_competitor | `sea_price_vs_local` | -513,543 |
| 1 | us_customers | `us_volume_change_pct` | -796,565 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -258,774 |
| 1 | sea_customers | `sea_volume_change_pct` | -765,225 |
| 1 | sales_org | `sales_effort_sea_index` | -641,977 |
| 1 | sales_org | `sea_volume_change_pct` | -607,856 |
| 1 | sales_org | `us_win_rate_pct` | +957,446 |
| 1 | operations | `brno_us_hours_week` | +124,925 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | harbor_ridge | `hr_effort_index` | -366,248 |
| 2 | us_competitor | `us_win_rate_pct` | -799,244 |
| 2 | us_customers | `us_volume_change_pct` | +488,690 |
| 2 | sales_org | `us_win_rate_pct` | -205,556 |
| 2 | operations | `brno_us_hours_week` | +0 |
| 3 | harbor_ridge | `hr_effort_index` | +0 |
| 3 | us_competitor | `us_win_rate_pct` | -779,362 |
| 3 | sea_competitor | `sea_volume_change_pct` | -330,683 |
| 3 | us_customers | `us_volume_change_pct` | +0 |
| 3 | sea_customers | `sea_volume_change_pct` | -330,683 |
| 3 | sales_org | `us_win_rate_pct` | +0 |
| 3 | sales_org | `sales_effort_sea_index` | +0 |
| 3 | sales_org | `sea_volume_change_pct` | +0 |
| 3 | operations | `brno_us_hours_week` | +0 |
| | **Total** | | **-3,605,616** |

By actor: us_competitor -3.02M; sea_customers -1.10M; sea_competitor -0.84M; us_customers -0.57M; sales_org -0.50M; vireon +0.00M; operations +0.12M; vireon_move +0.86M; harbor_ridge +1.43M

Lever effects: 33 valid, 0 invalid (100.0% valid); control tried 0 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 3 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: none.

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,530,197; Southeast Asia EUR 1,330,257.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge will (1) ask Vireon to grant price protection to the four open separator accounts (Juniper Reach Poultry, Brindlemoor, Juniper Reach Wastewater, Rushholt) and (2) run joint selling on price-lost separator deals from December, with a dedicated US separator push. It will also keep service renewals at list. (`harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `decisions.csv#spearhead-southeast-asia`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices flat through Q1 2027 and no further 2% increase. Regional sales reps target open deals where Harbor Ridge is the incumbent, pitching our 8-week lead time from the second US plant, starting December 2026. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`, `spearhead_market_comparison.csv#Price position against local competitors`, `decisions.csv#spearhead-southeast-asia`)
- **Regional pump makers in Southeast Asia**: Within three months, my Singapore, Jakarta and Ho Chi Minh City teams cut quoted prices about 3% on contested utility tenders and offer extended warranties to lock in distributor renewals before Vireon's 2027 push. (`spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: Within three months (by 2027-02-23), the four open separator accounts (Juniper Reach Poultry, Brindlemoor, Juniper Reach Wastewater, Rushholt) hold separator orders and demand written price protection. Rookmere and Fenmoor purchasing ask for renewal at a discount. Without it, we move volume to local competitors. (`events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `decisions.csv#spearhead-southeast-asia`)
- **Water utilities and food processors in Southeast Asia**: Singapore and Jakarta procurement teams will keep Vireon on 2027 dosing-pump shortlists but defer awards until Vireon names local service partners and references for Indonesia and Vietnam. We will also invite the new Ho Chi Minh City pump service centre's rival to bid. (`company_profile.csv#Southeast Asia`, `events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Existing presence`, `events_log.csv#2026-11-16-34`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold current US duties (15% on EU process equipment and pumps) and the 0-5% SEA trade-agreement tariffs. No new tariff, procurement, or local-content change in the next three months; re-check the US trade bulletin tariff reading at its next 31-day cadence. (`decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `events_log.csv#2026-11-15-33`)
- **Vireon's sales organisation (sales director and regional teams)**: Over the next three months the sales org concentrates selling time on US separator and pump deals through Harbor Ridge, including joint pricing calls on deals lost on price. SEA stays at normal quotas with no extra push, and SEA hiring pace is not accelerated. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations will treat the Brno tripwire as breached. Brno US assembly hours are at 376/week against the 400 trigger, and two fitters leave in November. From December, Aino Niemi backfills to restore 400 hours/week for US separators, with Tampere as fallback if backfill slips. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `meetings.csv#brno-capacity`)

*World update:* Vireon's move leaves SEA with no sales accelerator, a 3% price cut from a local rival, and deferred awards. US separator volume and renewals face price-driven stalling. Brno sits at 376 hours against the 400 tripwire. Harbor Ridge gets joint selling but no price concession, so its incentive weakens.
- Chain vireon -> us_customers -> harbor_ridge -> us_volume: No price protection stalls four separator orders. Harbor Ridge cannot close price-lost deals without a concession, so its effort weakens and US volume falls.
- Chain sea_competitor -> vireon -> sea_customers -> sea_volume: The rival's ~3% cut makes Vireon the pricier option in tenders. Customers defer awards pending local service references, compounding SEA volume loss from month 3.
- Chain sales_org -> sea_volume -> us_win_rate: Sales bonus is 60% US-Harbor Ridge weighted and SEA has no accelerator, so effort diverts from SEA. Joint US selling recovers some deals, but without a price concession the gain is limited.
- Chain sales_org -> us_volume -> brno-assembly -> operations: A US push raises separator orders while Brno is already below its 400 hours trigger (376). Backfill from December adds cost and delivery risk.
- Chain us_customers -> us_service_renewals -> harbor_ridge: Customers seeking discounts let contracts lapse (EUR 231k a year combined), and Harbor Ridge's list-price renewal stance cannot hold them.

*Surprise for next round:* Harbor Ridge files a claim for the 3% growth rebate on its Oct 2026 volume growth (+10.8% yoy), to be paid from the international growth budget. (plausible because: Oct growth was positive, the rebate was EUR 0 every month, and the rebate is paid from the international budget that the SEA plan fully allocates.)

*Vireon responds:* Give price protection to the four open separator accounts capped at the 5% level, keep SEA at EUR 6M, hold service renewals at list, and contest the Harbor Ridge rebate claim.. Change course if: Revisit the SEA plan if the effective US duty on EU dosing-pump imports falls below 5%. Revisit the price protection if further accounts request more than 5%.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge will commit to joint selling from December on the four open separator accounts and price-lost separator deals, raising its effort to 115 from month 3. It will make this conditional on written price protection and on settlement of its Oct 2026 growth rebate claim. (`company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `decisions.csv#spearhead-southeast-asia`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass Pump Works (as US local maker) holds US list prices flat through Q1 2027 and makes no further 2% increase. From December 2026, regional reps target open Harbor Ridge-incumbent deals, pitching our 8-week lead time from the second US plant. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `events_log.csv#2025-07-01-5`, `events_log.csv#2026-03-01-12`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Regional pump makers in Southeast Asia**: Hold the 3% SEA price cut already in place (no further cut) through Q1 2027. Singapore, Jakarta and HCMC teams offer extended warranties only to distributors who renew, and push local references and service-partner news in Indonesia and Vietnam before Vireon's SEA push. (`events_log.csv#2026-02-01-11`, `events_log.csv#2025-11-12-10`, `spearhead_market_comparison.csv#Price position against local competitors`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: As the four open separator accounts, we keep our orders with Vireon, conditional on written price protection at the 5% cap. Rookmere and Fenmoor purchasing keep their renewal discount requests open, and we will not renew at list before a discount is agreed. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `company_profile.csv#United States`)
- **Water utilities and food processors in Southeast Asia**: Singapore and Jakarta procurement keep Vireon on 2027 dosing-pump shortlists but defer awards until Vireon names local service partners and references for Indonesia and Vietnam. We invite the new Ho Chi Minh City pump service centre's operator to bid alongside Vireon on open tenders. (`spearhead_market_comparison.csv#Existing presence`, `company_profile.csv#Southeast Asia`, `events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Trade policy and regulators (US, EU, ASEAN)**: Trade policy holds current settings for the next three months: US duties stay at 15% on EU process equipment and pumps, and SEA trade-agreement tariffs stay at 0-5%. No new tariff, procurement or local-content change. The US trade bulletin tariff reading is re-checked at its 31-day cadence. (`instruments.csv#tariff-rate`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-15-33`)
- **Vireon's sales organisation (sales director and regional teams)**: From December, the sales org shifts selling time to US separator and pump deals through Harbor Ridge, joining Harbor Ridge on joint pricing calls for price-lost deals. SEA stays at normal quotas with no extra push and no accelerated hiring. Price protection for the four accounts stays within the 5% cap. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi) backfills the two Brno separator fitters leaving in November from December, restoring US separator assembly to 400 hours/week. Tampere is the fallback if backfill slips. Operations does not change SEA or US price levers. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`)

*World update:* Vireon keeps SEA at EUR 6M on paper, but sales org runs no SEA push. US separators get capped price protection and joint calls with Harbor Ridge. Tallgrass pitches 8-week lead times on Harbor Ridge deals. Brno is at 376 hours against 400, and the rebate claim is open.
- Chain harbor_ridge -> sales_org -> us_customers: Harbor Ridge makes its joint-selling effort conditional on price protection and the rebate settlement. Sales org joins its pricing calls because its bonus is 60% on Harbor Ridge bookings. The four accounts keep orders only with written protection.
- Chain us_competitor -> harbor_ridge -> us_customers: Tallgrass's flat list prices and 8-week lead time hit Harbor Ridge incumbent deals. Harbor Ridge's commission weakens, so it pushes harder on price protection and the rebate, which feeds the cost chain back to Vireon.
- Chain sea_competitor -> sea_customers -> sales_org: The held 3% SEA cut and warranties keep distributors and shortlists with rivals. Customers defer awards until service partners are named. Sales org adds no push and no accelerated hiring, so SEA slips further.
- Chain trade_policy -> us_competitor -> us_customers: The 15% US duty persists and Vireon's US price sits above local makers. Tallgrass uses that gap, so the four accounts' price protection becomes the main retention tool.
- Chain operations -> us_competitor: Brno backfill is the fix for delivery risk. If it slips, Tallgrass's 8-week lead-time pitch gains weight on Harbor Ridge deals, so the delivery and price weaknesses compound.

*Surprise for next round:* Brno backfill slips in December: hires keep trailing leavers, and Operations moves US separator assembly to the Tampere fallback. (plausible because: November showed 2 hires against 5 leavers, and the fallback is already named if backfill slips.)

*Vireon responds:* Stay the course: keep SEA at EUR 6M with no extra push, cap US separator price protection at 5% through Harbor Ridge, and fund Brno backfill, with Tampere as fallback.. Change course if: US effective duty rate on EU dosing-pump imports falls below 5% (revisit trigger), or Brno US separator hours stay below 400 after the Tampere fallback.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge lifts selling effort on US separators and pumps to index 115 from month 3 (Mar 2027), with joint price-lost calls, but only while the Oct 2026 growth rebate claim is open or settled on our terms. If the claim stays contested, effort holds at today's level. (`company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass keeps list prices flat through Q1 2027 with no further 2% rise. From December 2026, regional reps target open Harbor Ridge-incumbent US separator and pump deals, pitching our 8-week lead time from the second US plant. We will press this hardest on deals where Harbor Ridge joint pricing is being used to hold price. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `instruments.csv#lost-on-price`, `spearhead_market_comparison.csv#Price position against local competitors`)
- **Regional pump makers in Southeast Asia**: Hold the 3% SEA price cut with no further cut through Q1 2027. Singapore, Jakarta and HCMC teams offer extended warranties only to distributors who renew, and publish local references and service-partner news for Indonesia and Vietnam ahead of Vireon's SEA push. (`decisions.csv#spearhead-southeast-asia`, `incentive_plan_2027.csv#Southeast Asia quotas`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-02-01-11`, `events_log.csv#2025-11-12-10`)
- **Vireon's US customers (water utilities, food processors)**: As US purchasers, we keep the four open separator orders with Vireon only on written price protection capped at 5%. Rookmere and Fenmoor keep renewal discounts open and do not renew at list. If Brno delays slip, we pilot Tallgrass's 8-week lead time on new separator deals from December. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `company_profile.csv#United States`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Water utilities and food processors in Southeast Asia**: Singapore and Jakarta procurement keep Vireon on 2027 dosing-pump shortlists but defer all awards until Vireon names local service partners and references for Indonesia and Vietnam. We run the HCMC rival alongside Vireon on open tenders and hold our current volumes with Vireon, not moving more volume until those names exist. (`incentive_plan_2027.csv#Southeast Asia quotas`, `spearhead_budget.csv#Application engineering for local water utilities`, `spearhead_market_comparison.csv#Existing presence`, `events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-16-34`)
- **Trade policy and regulators (US, EU, ASEAN)**: Trade policy holds current settings for the next three months: US duty stays at 15% on EU process equipment and pumps, SEA trade-agreement tariffs stay at 0-5%, and no new procurement or local-content rule is issued. The US trade bulletin tariff reading is re-checked at its 31-day cadence. (`spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `instruments.csv#tariff-rate`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-15-33`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org keeps the Round 2 stance: from December, reps and the sales director put selling time on US separator and pump deals through Harbor Ridge, joining price-lost calls. Price protection stays within the 5% cap for the four accounts. SEA stays at normal quota with no extra push. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `company_profile.csv#Harbor Ridge commercial model`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Aino Niemi runs the Brno backfill from December, hiring to replace the two November separator fitters and holding US separator assembly at 400 hours/week. Tampere takes US separator assembly as fallback for any week Brno falls short. Operations leaves SEA and US price levers unchanged. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `meetings.csv#brno-capacity`)

*World update:* Vireon keeps SEA at EUR 6M on paper with no push, and SEA awards stay deferred. US separators get capped price protection and Harbor Ridge joint calls. Tallgrass targets Harbor Ridge deals. Brno is at 376 hours against 400 and the rebate claim is open.
- Chain harbor_ridge -> us_customers -> sales_org: Harbor Ridge ties its 115 effort to a settled rebate and written price protection. Customers hold orders only at the 5% cap. Sales director bonus is 60% on US Harbor Ridge bookings, so the sales org follows the US push.
- Chain us_competitor -> us_customers -> us_volume: Tallgrass's 8-week lead-time pitch on Harbor Ridge deals combines with Brno's shortfall. If Brno slips, customers pilot Tallgrass lead times, so delivery risk turns into volume loss.
- Chain sea_competitor -> sea_customers -> sales_org: The rival's warranties and references and the HCMC bid push SEA awards toward local makers. Vireon's flat quotas and no accelerator mean it cannot counter, so deferred awards persist.
- Chain harbor_ridge -> international_growth_budget -> spearhead_sea: The 3% rebate is paid from the international growth budget. If settled on Harbor Ridge's terms, that cost draws on the same pool that funds the SEA spearhead.

*Vireon responds:* Stay the course: SEA at EUR 6M with no push, US separators on 5%-capped price protection via Harbor Ridge, Brno backfill with Tampere fallback.. Change course if: Brno stays below 400 hours for two weeks after December backfill, or price-lost share rises above 42.9%, or SEA awards are named. Then move to option 3.
