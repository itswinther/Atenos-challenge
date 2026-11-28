# Counterplay debrief: Southeast Asia as the 2027 spearhead market (the sales director's proposal)

Run `eng-sea-all-in-s1`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 1.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** The SEA proposal has no US retention line, yet price is the top loss reason and 40-45% of US pipeline is lost on price. Budget shift, holds and tender effects hit US and SEA volume at once.  
  Actors: sales_org, us_customers, us_competitor. Data: `spearhead_market_comparison.csv#Lost deals with price as the reason`, `us_pipeline_deals.csv#summary`, `decisions.csv#spearhead-southeast-asia`
- **F2 [weakness, high, round 2]** The SEA budget depends on sales effort the same plan cuts. The 20% selling-time shift and paused SEA hires leave tenders without the local service and references buyers require.  
  Actors: sales_org, sea_customers, sea_competitor. Data: `decisions.csv#spearhead-southeast-asia`, `incentive_plan_2027.csv#Southeast Asia new hires`, `events_log.csv#2026-02-01-11`
- **F3 [weakness, high, round 1]** Brno is at 376 hours against the 400-hour tripwire, which has already fired. The proposal does not name it, and the 410 reading in the board data is stale, understating the breach.  
  Actors: operations, us_customers. Data: `decisions.csv#brno-assembly`, `LEDGER:instrument_drift`, `brno_assembly_hours_weekly.csv#since-2026-09`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`
- **F4 [interaction, high, round 2]** Price protection on the 11 open separator orders moves margin more than the SEA budget does. Two accounts already went to Tallgrass on lead time, so price protection alone does not recover those orders.  
  Actors: harbor_ridge, us_customers, us_competitor. Data: `us_separator_orders_open.csv`, `events_log.csv#2026-10-22-26`, `LEDGER:us_separators_at_15pct`
- **F5 [opportunity, high, round 1]** SEA price is at par, and Singapore and Vietnam keep 0% duty on EU pumps. The distributor/service and application-engineering lines answer the local-service and reference tender gates.  
  Actors: sea_customers, sea_competitor, trade_policy. Data: `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2025-11-12-10`, `LEDGER:us_separators_at_15pct`, `LEDGER:us_separators_at_5pct`
- **F6 [weakness, high, round 3]** The SEA case rests on 8-11% market growth, which is load-bearing. The reduced SEA coverage risks the volume the budget is meant to capture.  
  Actors: sales_org, sea_customers. Data: `assumptions.csv#sea-demand`, `spearhead_market_comparison.csv#Market growth for dosing pumps`
- **F7 [weakness, medium, round 3]** Three lapsed US service contracts are renewing only with a discount. This renewal leakage compounds the separator hold.  
  Actors: us_customers. Data: `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`
- **F8 [interaction, medium, round 2]** The 3% Harbor Ridge rebate on US growth is paid from the international growth budget. US growth therefore draws on the same spend as the SEA spearhead.  
  Actors: harbor_ridge, sales_org. Data: `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`
- **F9 [weakness, medium, round 1]** The sales director's 60% US-bonus weighting and the absence of an SEA accelerator give the proposal's owner a reason to favour reduced SEA effort. Resolve this before approval.  
  Actors: sales_org. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`

## Decision points

- **Grant price protection to the two remaining requesting accounts, or not.** by 2026-12-31, on signal: Harbor Ridge's written price-protection request and the ledger margin gap on the 11 open separator orders.
- **Whether to release SEA budget beyond tender-critical items.** by Q1 2027, on signal: Jakarta and HCMC tender outcomes and whether Vireon shows a local service centre and named references.
- **Whether to keep the January 2027 shift of 20% selling time from SEA to US pursuit.** by 2027-01-31, on signal: SEA tender status and SEA renewal coverage at minimum levels.
- **Whether to approve the SEA proposal only after the sales director's incentive conflict is resolved.** by Before board approval, on signal: A revised incentive plan that adds an SEA accelerator or reweights the US bonus.

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| Is Brno US assembly back at the 400-hour tripwire? | brno_assembly_hours_weekly.csv#since-2026-09 | At least 400 hours a week for consecutive weeks after the backfilled fitters join. | Hours are rising but still below 400. | Hours stay at or near the current 376 with 10 fitters. | Hours hold at 400 or more for consecutive weeks, or stay below 400 at the Q1 2027 review. |
| Has the US duty fallen below the 5% revisit line? | decisions.csv#spearhead-southeast-asia | US duty on EU pumps and process equipment stays at 15%. | Tariff-end probability keeps falling from its current level. | US duty falls below 5%. | US duty falls below 5%. |
| Are SEA tenders awarding on local service and references? | events_log.csv#2026-02-01-11 | Jakarta and HCMC tenders accept Vireon with a local service centre and named regional references by Q1 2027. | Tenders close with no local service centre or references shown. | Procurement awards to regional pump makers in Jakarta or HCMC. | Q1 2027 PO decisions, or any tender award to a competitor. |
| Are US separator orders and renewals holding after price protection? | us_separator_orders_open.csv | Remaining open separator orders stay with Vireon after price protection is granted. | Further orders move to Tallgrass on lead time. | Price protection is granted and orders still move to Tallgrass. | The price-protection decision by 2026-12-31 and the first renewal decisions after it. |

## How to strengthen the move

- Add a US retention line to the SEA proposal so price and lead-time losses are funded, not left to the SEA budget.
- Fund SEA tender-critical items first: the HCMC service point and named references within the distributor/service and marketing lines.
- Restore Brno to 400 hours and report the weekly actuals to the board, replacing the stale 410 reading.
- Grant price protection to the two remaining accounts only with a lead-time commitment, since price alone did not hold the first two.
- Tie the sales director's bonus to a balanced US and SEA scorecard before board approval.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 385,420,493 | +0.86M | +0.86M |
| After round 1 | 379,061,962 | -6.36M | -5.50M |
| After round 2 | 374,675,009 | -4.39M | -9.89M |
| After round 3 | 371,030,010 | -3.64M | -13.53M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +859,972 |
| 1 | harbor_ridge | `hr_effort_index` | +857,180 |
| 1 | us_competitor | `us_win_rate_pct` | -878,579 |
| 1 | us_competitor | `us_volume_change_pct` | -172,544 |
| 1 | sea_competitor | `sea_volume_change_pct` | -415,793 |
| 1 | us_customers | `us_volume_change_pct` | -1,944,334 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -396,787 |
| 1 | us_customers | `us_win_rate_pct` | -1,484,646 |
| 1 | sea_customers | `sea_volume_change_pct` | -554,391 |
| 1 | sales_org | `sales_effort_sea_index` | -1,370,956 |
| 1 | operations | `brno_us_hours_week` | +2,319 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | harbor_ridge | `hr_effort_index` | +782,288 |
| 2 | harbor_ridge | `us_volume_change_pct` | +196,845 |
| 2 | us_competitor | `us_win_rate_pct` | -1,936,308 |
| 2 | us_competitor | `us_volume_change_pct` | -356,485 |
| 2 | us_competitor | `us_service_renewal_rate_pct` | -66,419 |
| 2 | sea_competitor | `sea_volume_change_pct` | -384,316 |
| 2 | us_customers | `us_volume_change_pct` | -534,728 |
| 2 | us_customers | `us_service_renewal_rate_pct` | -132,837 |
| 2 | sea_customers | `sea_volume_change_pct` | -512,421 |
| 2 | sales_org | `sales_effort_sea_index` | -1,091,287 |
| 2 | operations | `brno_us_hours_week` | +0 |
| 2 | vireon | `us_price_protection_accounts` | +0 |
| 2 | vireon | `sea_spend_eur_m` | +705,621 |
| 2 | vireon | `us_spend_eur_m` | -1,056,907 |
| 3 | us_competitor | `us_win_rate_pct` | -1,248,461 |
| 3 | us_competitor | `us_volume_change_pct` | -411,773 |
| 3 | sea_competitor | `sea_volume_change_pct` | -220,120 |
| 3 | us_customers | `us_volume_change_pct` | -686,289 |
| 3 | us_customers | `us_service_renewal_rate_pct` | -147,501 |
| 3 | sea_customers | `sea_volume_change_pct` | -440,240 |
| 3 | sales_org | `sales_effort_sea_index` | -699,589 |
| 3 | operations | `brno_us_hours_week` | +0 |
| 3 | vireon | `us_price_protection_accounts` | +0 |
| 3 | vireon | `sea_spend_eur_m` | +208,974 |
| | **Total** | | **-13,530,511** |

By actor: us_customers -5.33M; us_competitor -5.07M; sales_org -3.16M; sea_customers -1.51M; sea_competitor -1.02M; vireon -0.14M; operations +0.00M; vireon_move +0.86M; harbor_ridge +1.84M

Lever effects: 42 valid, 0 invalid (100.0% valid); control tried 0 effect(s) no actor named or larger than named (rejected or capped).

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge (US distributor) will, by 2026-12-31, formally ask Vireon to grant price protection to the four accounts that requested it (Juniper Reach Poultry Processing, Brindlemoor Regional Water Utility, Juniper Reach Wastewater Commission, Rushholt Produce Packers). In Dec–Feb, we will raise US separator selling effort to about 110 and focus it on those accounts and open pipeline. We will also state in writing that the SEA proposal reduces US investment. (`harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass keeps US list prices flat, holds 8-week lead times from the second plant, and targets US pumps and separators where Vireon carries the 12% pump surcharge. Sales focuses on Harbor Ridge pipeline accounts and renewals, while Vireon shifts budget to Southeast Asia. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Price position against local competitors`, `decisions.csv#spearhead-southeast-asia`, `assumptions.csv#us-tariffs-stay-high`)
- **Regional pump makers in Southeast Asia**: Dec 2026 to Feb 2027: the Singapore, Jakarta and HCMC sales leads lock in multi-year distributor and utility-account renewals and open a Ho Chi Minh City service point. Our list price stays at par, with no cut. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_market_comparison.csv#Existing presence`, `company_profile.csv#Southeast Asia`)
- **Vireon's US customers (water utilities, food processors)**: As US buyers, we hold separator orders and service renewals until Vireon grants price protection on our open separator orders. In December 2026 we ask Harbor Ridge in writing for price protection; through February 2027 we place no new separator orders and do not renew lapsed service contracts without a discount. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `decisions.csv#spearhead-southeast-asia`)
- **Water utilities and food processors in Southeast Asia**: Procurement keeps Vireon on the shortlist but runs a competitive tender in Jakarta and Ho Chi Minh City. We set a local service-response requirement and a reference-site requirement, and hold PO decisions until Q1 2027 unless Vireon shows a local service centre and named regional references. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Existing presence`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: No change. Hold US duty on EU process equipment and pumps at 15% for the next three months (Dec 2026 to Feb 2027). Keep Singapore and Vietnam EU-made pumps and separators at 0% under the trade agreements. (`decisions.csv#spearhead-southeast-asia`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `events_log.csv#2026-11-15-33`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org shifts about 20% of selling time from Southeast Asia accounts to US pipeline pursuit through Harbor Ridge from January 2027. We pause new SEA hires until the spearhead decision is confirmed. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations restores Brno US assembly hours to at least 400 a week by backfilling the two departed separator fitters and approving overtime, starting December 2026. We also send the sales director a written tripwire breach notice and ask the board to hold the SEA budget until US capacity and duty are reviewed. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `events_log.csv#2026-09-25-21`, `headcount_monthly.csv#Brno`, `headcount_monthly.csv#US field service (remote)`, `decisions.csv#spearhead-southeast-asia`)

*World update:* Vireon's SEA-first move cuts SEA selling time 20% from January, while US buyers hold orders and renewals and Tallgrass exploits the 12% surcharge. Brno US hours (376, 10 fitters) already breach the 400-hour tripwire. Assumption: no US price-protection decision yet; ledger margin gap 5% vs 15% duty is EUR 620,000 on the 11 open separator orders.
- Chain sales_org -> sea_customers -> sea_competitor: Sales org moves selling time out of SEA and pauses hires; buyers then run tenders needing local service, while the HCMC rival locks in renewals. SEA volume falls from two sides.
- Chain us_customers -> harbor_ridge -> operations: US buyers hold separator orders pending price protection, Harbor Ridge escalates requests, and Brno's weakened assembly capacity makes delivery promises harder to keep when orders release.
- Chain us_competitor -> us_customers -> harbor_ridge: Tallgrass's 8-week lead time and flat list price win contested deals, adding loss pressure that reinforces buyers' hold and pushes Harbor Ridge toward price protection.

*Surprise for next round:* Brindlemoor Regional Water Utility, one of the four price-protection accounts, awards its open separator order to Tallgrass, citing 8-week lead time. (plausible because: Tallgrass wins 52 deals and offers 8-week lead times; Brindlemoor asked for price protection, and US buyers are already holding orders.)

*Vireon responds:* Defend US first: keep the SEA budget at EUR 6M, grant price protection to the four requesting accounts, and restore Brno hours to 400 a week or more.. Change course if: If the US effective duty falls below 5% or Brno stays under 400 hours for another month, move SEA budget to the US or re-open the SEA plan.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge raises Vireon US separator selling effort from 105 to about 110 from December 2026, aimed at the three remaining price-protection accounts and open pipeline. We formally request price protection for those accounts by 2026-12-31 and tell Vireon in writing that the SEA proposal lowers US investment. (`incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `decisions.csv#spearhead-southeast-asia`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices flat and keeps 8-week lead times from its second plant. From Dec 2026 to Feb 2027, sales targets Harbor Ridge pipeline accounts and renewals, pursuing US pumps and separators where Vireon carries its 12% pump surcharge. (`events_log.csv#2026-05-14-13`, `events_log.csv#2025-07-01-5`, `events_log.csv#2026-03-01-12`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `spearhead_market_comparison.csv#Price position against local competitors`)
- **Regional pump makers in Southeast Asia**: Keep list price at par and lock multi-year distributor and utility renewals in Jakarta and HCMC before Vireon's tenders close. Open the HCMC service point now and offer named regional references to tender panels, starting Dec 2026 to Feb 2027. (`spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_market_comparison.csv#Existing presence`, `company_profile.csv#Southeast Asia`, `events_log.csv#2026-02-01-11`, `events_log.csv#2025-11-12-10`)
- **Vireon's US customers (water utilities, food processors)**: Dec 2026: our purchasing sends Harbor Ridge a written price-protection request for our open separator orders. Through Feb 2027 we place no new separator orders, and lapsed service contracts stay lapsed unless a discount is granted. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Procurement keeps Vireon shortlisted but runs competitive tenders in Jakarta and Ho Chi Minh City. We hold PO decisions to Q1 2027 unless Vireon shows a local service centre and named regional references. We set a local service-response requirement in the tender documents. (`events_log.csv#2026-02-01-11`, `assumptions.csv#sea-demand`, `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Market growth for dosing pumps`)
- **Trade policy and regulators (US, EU, ASEAN)**: Regulators hold US duty on EU process equipment and pumps at 15% from Dec 2026 to Feb 2027, with no relief announced. Singapore and Vietnam keep 0% on EU-made pumps and separators under the trade agreements. (`events_log.csv#2026-11-15-33`, `decisions.csv#spearhead-southeast-asia`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`)
- **Vireon's sales organisation (sales director and regional teams)**: From January 2027, the sales org moves about 20% of selling time from Southeast Asia accounts to US pipeline pursuit through Harbor Ridge. Regional leads pause SEA hires and push North America bookings. SEA renewals and tender responses keep only minimum coverage. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi, Brno plant) backfills the two departed separator fitters and approves overtime from December 2026 to restore Brno US assembly to at least 400 hours a week. Operations also sends the sales director a written tripwire breach notice and asks the board to hold the SEA budget until US capacity and duty are reviewed. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `headcount_monthly.csv#Brno`, `instrument_readings.csv#brno-assembly-hours-4`, `events_log.csv#2026-09-25-21`, `meetings.csv#brno-capacity`)

*World update:* Brno US hours are 376 with 10 fitters, breaching the 400-hour tripwire. Brindlemoor awarded its open order to Tallgrass. SEA-first cuts SEA selling time 20% from January while US buyers hold orders and renewals. Assumption: no price-protection decision yet.
- Chain us_customers -> harbor_ridge -> us_competitor: US buyers hold separator orders pending price protection. Harbor Ridge pushes the request, and Tallgrass wins held accounts on lead time, as Brindlemoor shows.
- Chain sales_org -> sea_customers -> sea_competitor: The 20% SEA selling-time cut and paused hires leave tender requirements unmet. Buyers hold POs to Q1 2027, and the local maker with an HCMC service centre locks renewals.
- Chain operations -> us_customers -> harbor_ridge: Brno hours below 400 threaten delivery on 11 open orders. That weakens the price-protection case and raises the chance buyers exit to Tallgrass.
- Chain sales_org -> harbor_ridge -> us_competitor: The sales director's 60% US bookings bonus and 1.5x US-only accelerator pull effort to US pursuit, amplifying the US-first drift against the SEA spearhead.

*Surprise for next round:* Juniper Reach Wastewater Commission, one of the price-protection accounts, awards its open separator order to Tallgrass citing 8-week lead time. (plausible because: Tallgrass already took Brindlemoor on lead time, Harbor Ridge reports four accounts asking for price protection, and Brno hours breach the tripwire.)

*Vireon responds:* Hybrid: price protection for the two remaining accounts, Brno backfill to 400 hours, SEA budget cut EUR 1.5M to tender-critical spend.. Change course if: Revisit the full SEA-first move if the effective US duty falls below 5%, or if Brno sustains 400+ hours for two weeks and US losses stop.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge holds US separator selling effort at 110 from December 2026 through February 2027, with no further increase. It makes the three remaining price-protection accounts the priority and presses Vireon in writing for a decision by 2026-12-31. It will not add effort to the open pipeline until Vireon answers. (`company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-10-22-26`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass, Dec 2026 to Feb 2027: hold US list prices flat, keep 8-week lead times from the second plant, and have US sales target Harbor Ridge pipeline accounts and renewals where Vireon carries the 12% pump surcharge. Pitch lead time to Vireon's remaining price-protection accounts. No Southeast Asia moves. (`events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `us_pipeline_deals.csv#summary`)
- **Regional pump makers in Southeast Asia**: Hold list price at par. Sales leads in Singapore, Jakarta and HCMC lock multi-year distributor and utility renewals before Vireon's tenders close (Dec 2026 to Feb 2027). Open the HCMC service point and offer named regional references to tender panels. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Existing presence`)
- **Vireon's US customers (water utilities, food processors)**: Purchasing keeps holding new separator orders through Feb 2027 and renews no lapsed service contract without a discount. We send Harbor Ridge the written price-protection request by 2026-12-31 and renew only after Vireon grants protection and a discount. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `decisions.csv#spearhead-southeast-asia`)
- **Water utilities and food processors in Southeast Asia**: Keep Vireon shortlisted in the Jakarta and Ho Chi Minh City tenders. Hold all PO decisions to Q1 2027, and award only if Vireon shows a local service centre and named regional references, with a local service-response clause in the tender documents. (`assumptions.csv#sea-demand`, `events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Market growth for dosing pumps`)
- **Trade policy and regulators (US, EU, ASEAN)**: Trade policy holds US duty on EU process equipment and pumps at 15% from Dec 2026 to Feb 2027, announces no relief, and keeps Singapore and Vietnam EU-made pumps and separators at 0% under the trade agreements. (`decisions.csv#spearhead-southeast-asia`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `instruments.csv#tariff-rate`, `events_log.csv#2026-11-15-33`)
- **Vireon's sales organisation (sales director and regional teams)**: From January 2027 the sales org moves about 20% of selling time from Southeast Asia accounts to US pipeline pursuit through Harbor Ridge. Regional leads pause SEA hires and push North America bookings. SEA renewals and tender responses keep only minimum coverage. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi, Brno) backfills the two departed separator fitters and approves overtime from December 2026, restoring Brno US assembly to at least 400 hours a week. Operations keeps the written tripwire breach notice to the sales director and asks the board to review US capacity and duty before the SEA budget is released. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `instrument_readings.csv#brno-assembly-hours-4`)

*World update:* Final round. Vireon's SEA-first move cuts SEA selling time 20% from January. Brno US hours are 376 against the 400 tripwire, and Brindlemoor and Juniper Reach Wastewater have gone to Tallgrass. Four price-protection requests are open. Ledger gap on 11 separator orders: EUR 620,000 between 5% and 15% duty.
- Chain sales_org -> sea_customers -> sea_competitor: The 20% selling-time shift and paused SEA hires leave tenders under-covered. SEA buyers hold POs to Q1 2027 pending local service and references, and the regional rival locks renewals and opens HCMC references.
- Chain trade_policy -> us_competitor -> harbor_ridge -> us_customers: The 15% duty holds, so Vireon's 12% surcharge persists. Tallgrass uses 8-week lead times to win accounts. Harbor Ridge refuses extra effort without a price answer, and US buyers hold orders and renewals.
- Chain operations -> us_customers -> us_competitor: Brno hours below 400 lengthen US lead time, which is Tallgrass's win basis. Backfill and overtime are the only lever on lead time, and they depend on onboarding fitters.
- Chain sales_org -> harbor_ridge -> us_competitor: Incentives (1.5x NA accelerator, 60% sales-director bonus on US via Harbor Ridge) push effort to the US, but Harbor Ridge holds at 110 without a price answer, so added pursuit feeds Tallgrass.

*Vireon responds:* Hybrid: grant price protection to the two remaining accounts, restore Brno to 400 hours a week, and cut SEA spend by EUR 1.5M to tender-critical items.. Change course if: Effective US duty on EU dosing-pump imports falls below 5%, or Brno stays under 400 hours for two more weeks, or SEA tenders are lost on local-service/reference criteria.
