# Proven Play debrief: Southeast Asia as the 2027 spearhead market (the sales director's proposal)

Run `cmp-sea-all-in-s8-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 8.

## Findings (ranked by euro impact)

- **F1 [opportunity, high, round 1]** Price, not tariff, drives US losses: 40-45% of Harbor Ridge lost deals cite price, and the 12% surcharge leaves Vireon uncompetitive. Repricing through the US review is a stronger lever than defending SEA.  
  Actors: harbor_ridge, us_competitor. Data: `spearhead_market_comparison.csv#Lost deals with price as the reason`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-10-22-26`
- **F2 [weakness, high, round 1]** Incentives reward North America: the 1.5x accelerator covers only North American bookings, SEA quotas have no accelerator, new SEA hires earn no commission for six months, and the director's bonus is 60% US. The SEA team line has no selling capacity.  
  Actors: sales_org, sea_customers. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`
- **F3 [weakness, high, round 2]** The spearhead rests on the 15% duty. At 15% the US separator margin is 18%, against 31% at 5%. The 5% revisit point is far from the current 15.1%, so the SEA case rests on current pricing, not on the trigger.  
  Actors: trade_policy. Data: `LEDGER:us_separators_at_15pct`, `LEDGER:us_separators_at_5pct`, `decisions.csv#spearhead-southeast-asia`
- **F4 [weakness, high, round 3]** A regional rival opened a Ho Chi Minh City service centre, and rivals are locking HCMC and Jakarta distributor renewals before Q1 2027. The distributor line has no channel to deploy into.  
  Actors: sea_competitor, sea_customers. Data: `events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Existing presence`
- **F5 [opportunity, high, round 3]** Buyers require a named HCMC and Jakarta service plan and two local references before awarding. Application engineering and the service network are the earliest proof points for the deferred awards.  
  Actors: sea_customers, operations. Data: `company_profile.csv#Southeast Asia`, `events_log.csv#2026-02-01-11`
- **F6 [interaction, medium, round 1]** Harbor Ridge earns a 23% commission plus a 3% growth rebate paid from the international growth budget. It pulls effort toward the US, and any US recovery could draw on the same spearhead pool.  
  Actors: harbor_ridge, sales_org. Data: `incentive_plan_2027.csv#Distributor rebate`, `company_profile.csv#Harbor Ridge commercial model`, `decisions.csv#spearhead-southeast-asia`
- **F7 [weakness, medium, round 1]** Brno US separator hours fell below the 400 h tripwire: 376 h in the latest week with 10 fitters, and under 400 for three weeks. The decision log still reads 410 from 2026-10-19 as holding, masking the breach.  
  Actors: operations. Data: `brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `events_log.csv#2026-09-25-21`
- **F8 [opportunity, medium, round 2]** Tallgrass holds list price with an 8-week lead time and targets Vireon incumbents. Restoring Brno to 400 h a week keeps US orders in Brno and protects Vireon's lead-time position.  
  Actors: us_competitor, operations. Data: `us_pipeline_deals.csv#summary`, `decisions.csv#brno-assembly`
- **F9 [interaction, medium, round 2]** The North American push may not convert: US deliveries are capped by Brno hours and held orders, and four price-protection requests are open.  
  Actors: sales_org, harbor_ridge, us_customers. Data: `incentive_plan_2027.csv#New-market accelerator`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`
- **F10 [interaction, medium, round 1]** The spearhead tripwire is armed at 15.1% duty. Tariff-end probability fell from 31% to 27%, the two instruments disagree, and the 5% trigger sits far below the 10% revisit point, so the reaction uses the wrong instrument.  
  Actors: trade_policy. Data: `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-15-33`, `us_tariffs_end_probability_daily.csv#summary`, `instruments.csv#tariff-rate`, `instruments.csv#tariffs-end-probability`
- **F11 [opportunity, medium, round 1]** SEA dosing-pump demand grows 8-11% a year against 5-6% in the US. Price is at par and the 0% tariff under existing agreements means SEA's edge is not tariff-driven. Rivals are locking distributors.  
  Actors: sea_competitor, sea_customers. Data: `spearhead_market_comparison.csv#Market growth for dosing pumps`, `tariff_schedule.csv#Singapore-6`, `events_log.csv#2026-11-16-34`

## Decision points

- **Confirm the SEA sales allocation and align incentives (SEA accelerator, new-hire commission) before funding the team line, or cut or stage that line.** by End January 2027, on signal: Incentive plan unchanged and SEA selling time still cut to minimum
- **Grant, time-limit, or refuse price protection for the four named US accounts and reprice the US list.** by End February 2027, on signal: Harbor Ridge written request stands and the three-month US hold nears expiry
- **Release SEA spend in tranches: service network and application engineering first, team build-out gated on awards.** by 31 March 2027, on signal: Named HCMC and Jakarta service plan and two local references delivered
- **Keep US separator assembly in Brno or route new US orders to Tampere.** by Now (December 2026), on signal: Brno US separator hours under 400 for two weeks, already met on the data
- **Re-open the spearhead budget decision on the US duty reading.** by Next 31-day US trade bulletin, on signal: Tariff-rate reading moves out of the not-holding band

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| What tariff does the US charge on EU process equipment? | The US trade bulletin | Below 10% | 10% to 15% | 15% or more (current reading 15.1%) | Tariff reaches 10% |
| Probability that US tariffs on EU goods end within 12 months | Prediction market price, public | Below 40% | 40% to 70% | 70% or more | Above 70% (proposal) |
| Are Brno US separator assembly hours at least 400 h a week? | brno_assembly_hours_weekly.csv, weekly | 400 h or more a week | Any single week under 400 h (assumed band) | Under 400 h for two consecutive weeks: route new US separator orders to Tampere | Weekly, and immediately on a two-week breach |
| Are a named HCMC and Jakarta service plan and two local references in hand? | Written requirement, due 31 March 2027 | Plan and both references received by 31 March 2027 | One of the two received | Neither received by 31 March 2027 | 31 March 2027 |

## How to strengthen the move

- Make SEA funding conditional: release service network and application engineering first, since they meet the buyer entry gate.
- Fix the incentive plan (SEA accelerator, new-hire commission) before funding the team line, or stage hires.
- Restore Brno to 400 h a week now and report weekly; the Tampere routing rule is already triggered.
- Use the US review to decide price protection with a fixed end date, rather than an open-ended hold.
- Set the duty revisit at the 10% instrument point, not 5%, so the trigger can fire on realistic moves.
- Pre-agree a channel plan for HCMC and Jakarta with competitive distributor terms before rivals lock renewals.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 385,420,493 | +0.86M | +0.86M |
| After round 1 | 379,735,450 | -5.69M | -4.83M |
| After round 2 | 377,495,595 | -2.24M | -7.06M |
| After round 3 | 377,080,373 | -0.42M | -7.48M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +859,972 |
| 1 | harbor_ridge | `hr_effort_index` | +913,837 |
| 1 | us_competitor | `us_win_rate_pct` | -1,418,139 |
| 1 | sea_competitor | `sea_price_vs_local` | -287,758 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -345,032 |
| 1 | us_customers | `us_volume_change_pct` | -2,068,595 |
| 1 | sea_customers | `sea_volume_change_pct` | -773,732 |
| 1 | sales_org | `sales_effort_sea_index` | -973,683 |
| 1 | operations | `brno_us_hours_week` | +3,131 |
| 1 | vireon | `sea_spend_eur_m` | +467,424 |
| 1 | vireon | `us_spend_eur_m` | -1,202,496 |
| 2 | harbor_ridge | `hr_effort_index` | +0 |
| 2 | us_competitor | `us_win_rate_pct` | -962,252 |
| 2 | sea_competitor | `sea_volume_change_pct` | -334,776 |
| 2 | sales_org | `sales_effort_sea_index` | -455,191 |
| 2 | sales_org | `sea_volume_change_pct` | -487,636 |
| 2 | operations | `brno_us_hours_week` | +0 |
| 3 | harbor_ridge | `hr_effort_index` | +697,818 |
| 3 | us_competitor | `us_win_rate_pct` | -1,285,363 |
| 3 | sea_competitor | `sea_volume_change_pct` | -143,410 |
| 3 | us_customers | `us_volume_change_pct` | +553,300 |
| 3 | us_customers | `us_service_renewal_rate_pct` | -98,334 |
| 3 | sea_customers | `sea_volume_change_pct` | +0 |
| 3 | sales_org | `sales_effort_sea_index` | -209,773 |
| 3 | sales_org | `sea_volume_change_pct` | +70,540 |
| 3 | operations | `brno_us_hours_week` | +0 |
| | **Total** | | **-7,480,148** |

By actor: us_competitor -3.67M; sales_org -2.06M; us_customers -1.96M; sea_customers -0.77M; sea_competitor -0.77M; vireon -0.74M; operations +0.00M; vireon_move +0.86M; harbor_ridge +1.61M

Lever effects: 34 valid, 0 invalid (100.0% valid); control tried 0 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 0 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: `sales_effort_sea_index` at [70.0, 130.0] (ASSUMPTION SALES_EFFORT_BOUND (no data row)).

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,490,913; Southeast Asia EUR 1,157,028.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Over Dec 2026 to Feb 2027, Harbor Ridge raises selling effort on the 11 open US separator deals by about 10%, and asks Vireon in writing to grant price protection to the four accounts that requested it. We also ask for a US spearhead review before the EUR 6M is locked. (`company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-10-22-26`, `decisions.csv#spearhead-southeast-asia`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds its current US list prices (no cut) and offers its 8-week lead time to Vireon-held US accounts from December 2026, with Tallgrass sales targeting accounts where Vireon has the incumbent position. (`events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Price position against local competitors`, `us_pipeline_deals.csv#summary`, `decisions.csv#spearhead-southeast-asia`)
- **Regional pump makers in Southeast Asia**: Within 90 days, hold our SEA list prices at par (no cut) and move our distributor and service-contract renewals in Ho Chi Minh City and Jakarta to multi-year terms, so Vireon's price gap widens and our channel is locked before its EUR 2.5M team build-out lands. (`events_log.csv#2026-11-16-34`, `spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_market_comparison.csv#Existing presence`, `company_profile.csv#Southeast Asia`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: Within three months, US purchasing holds open separator orders and renewals until Vireon grants price protection to the four accounts Harbor Ridge named, and signals that further lapsed contracts will not be renewed at list. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `events_log.csv#2026-10-22-26`, `decisions.csv#spearhead-southeast-asia`)
- **Water utilities and food processors in Southeast Asia**: Keep Vireon on the shortlist but defer any award decision for about one quarter. Require a named local service plan with Ho Chi Minh City and Jakarta coverage, and two local utility or food-processor references, before we commit to new Vireon orders. (`company_profile.csv#Southeast Asia`, `events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Market growth for dosing pumps`)
- **Trade policy and regulators (US, EU, ASEAN)**: No change this quarter. Trade policy keeps the US duty on EU pumps and separators at 15% and makes no new announcement. Southeast Asia stays at 0% under existing trade agreements. Revisit at the next 31-day US trade bulletin. (`decisions.csv#spearhead-southeast-asia`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `events_log.csv#2026-11-15-33`)
- **Vireon's sales organisation (sales director and regional teams)**: Over the next three months, the regional sales teams keep prioritising North American pursuits, where the 1.5x accelerator applies, and cut Singapore, Jakarta and Ho Chi Minh City selling time to the minimum needed to hold existing accounts. Management is asked to confirm this allocation by end of January 2027. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Sales leadership bonus`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Brno plant lead, with Aino Niemi) restores US separator assembly to at least 400 h/week from December: backfill the two November fitter exits and move trained crew from other Brno lines. If the weekly figure stays under 400 for two weeks, route new US separator orders to Tampere. (`brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `events_log.csv#2026-09-25-21`, `headcount_monthly.csv#Brno`, `meetings.csv#brno-capacity`)

*World update:* US separator demand is pressured by price protection requests, tariffs stay at 15.1%, and Brno assembly sits below 400 h/week. SEA spend is proposed while sales incentives favour North America, and SEA rivals plan to lock distributors.
- Chain sales_org -> sea_customers -> sea_competitor: Flat SEA quotas and no accelerator cut selling time, so Vireon's SEA pipeline is thin when buyers defer and the rival locks channel terms. Effects compound.
- Chain us_customers -> harbor_ridge -> operations: Order holds and non-renewals push Harbor Ridge to request price protection and a US review. Brno assembly is short, so higher effort may not convert into deliveries.
- Chain us_competitor -> us_customers -> us_volume: Tallgrass lead-time and price offers hit Vireon's surcharged US position, lifting holds and lapses, and reducing renewal rates.

*Surprise for next round:* Brno US separator hours stay under 400 for a fourth week, so the two-week rule routes new US separator orders to Tampere in December, adding capacity strain there. (plausible because: Weekly Brno hours were below 400 for 2026-11-09, 11-16 and 11-23, with 10 fitters, and the operations rule already triggers Tampere routing.)

*Vireon responds:* Hedge: SEA EUR 4M, US EUR 2M, no price protection; keep the SEA team build-out staged.. Change course if: Revert to SEA EUR 6M if Brno holds at least 400 h/week for two weeks and SEA utilities issue awards; move more to the US if effective US duty falls below 5% (the proposal's own revisit trigger).

### Round 2
- **Harbor Ridge (US distributor)**: From December 2026 through February 2027, Harbor Ridge lifts selling effort on Vireon separators to index 110, prioritises the 11 open US separator deals, and sends Vireon a written request for price protection on the four named accounts plus a US spearhead review before the EUR 6M is locked. (`company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `decisions.csv#spearhead-southeast-asia`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds current US list prices and keeps its 8-week lead time. From December 2026, Tallgrass sales target US accounts where Vireon holds the incumbent position, prioritising those hit by Vireon's Brno hours shortfall and price-protection pressure. Tallgrass does not match any Vireon price protection. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `assumptions.csv#us-tariffs-stay-high`)
- **Regional pump makers in Southeast Asia**: Within 90 days, hold our SEA list prices at par and convert our Ho Chi Minh City and Jakarta distributor and service-contract renewals to multi-year terms, so Vireon's distributor access narrows before its SEA team build-out lands. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `company_profile.csv#Southeast Asia`, `events_log.csv#2026-11-16-34`)
- **Vireon's US customers (water utilities, food processors)**: US purchasing holds open separator orders and renewals for three months, until Vireon grants price protection to the four named accounts. We will not renew lapsed contracts at list, and we will request quotes from Tallgrass (8-week lead time) for accounts where it is an option. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Keep Vireon on the Southeast Asia shortlist but defer any new Vireon order award for about one quarter (to roughly end-Q1 2027). Require a named local service plan covering Ho Chi Minh City and Jakarta, plus two local utility or food-processor references, before committing. No separate new volume cut beyond the existing -4. (`events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`, `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Existing presence`)
- **Trade policy and regulators (US, EU, ASEAN)**: No change to US duties this quarter. Trade policy keeps the US duty on EU pumps and separators at 15%, makes no new announcement, and holds SEA at 0%. Next review is the 31-day US trade bulletin. (`decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-15-33`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `instruments.csv#tariff-rate`, `instruments.csv#tariffs-end-probability`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org keeps prioritising North American pursuits and cuts Singapore, Jakarta and Ho Chi Minh City selling time to the minimum needed to hold existing accounts, from month 3. No SEA new-hire push while the team build-out is staged. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Sales leadership bonus`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Brno plant lead with Aino Niemi) restores US separator assembly to at least 400 h/week from December: backfill the two November fitter exits and move trained crew from other Brno lines. Monitor weekly; keep the two-week Tampere routing rule as backstop. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `events_log.csv#2026-09-25-21`, `headcount_monthly.csv#Brno`, `instrument_readings.csv#brno-assembly-hours-4`)

*World update:* Brno US separator hours have been under 400 for three weeks (latest 376 h, 10 fitters). Four price-protection requests are open, and US customers are holding orders. Tallgrass holds price on an 8-week lead time. Sales incentives favour North America, and SEA rivals are locking distributors. US duty is 15.1%, so the spearhead tripwire is armed but not fired.
- Chain us_customers -> harbor_ridge -> sales_org -> sea_customers: Holding open orders and refusing list renewals cuts Harbor Ridge's US volume. The 60% US bonus weighting and 1.5x NA accelerator pull selling time from SEA. SEA buyers then see thin coverage and defer awards.
- Chain operations -> us_competitor -> us_customers: Brno hours below 400 force routing toward Tampere and longer lead times. Tallgrass's 8-week offer then targets incumbent accounts, and US customers move renewals to Tallgrass.
- Chain sea_competitor -> sea_customers -> sales_org: Rival locks HCMC and Jakarta channel and holds price at par. SEA buyers defer for a quarter, and sales org cuts SEA time, so the rival's lock-in widens unopposed.

*Surprise for next round:* The SEA rival locks the HCMC and Jakarta distributor and service renewals to multi-year terms before Q1 2027. Two referable local accounts go to the rival, leaving the EUR 1.5M distributor budget with no channel to deploy into. (plausible because: The regional rival already plans multi-year locks within 90 days, and it opened an HCMC service centre earlier.)

*Vireon responds:* Stay the course with the hedge (SEA EUR 4M, US EUR 2M), no price protection, staged SEA build-out, and Brno recovery to 400 h/week.. Change course if: Effective US duty on EU pumps falls below 5%, or SEA buyers award Vireon orders with a named local service plan by end-Q1 2027, or Brno stays under 400 h/week after Tampere routing.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge lifts selling effort on Vireon separators to index 110 from December, prioritises the 11 open US separator deals, and formally asks Vireon to grant price protection to the four named accounts before quotes are lost to Tallgrass. (`harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-10-22-26`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass sales target US accounts where Vireon is incumbent, starting with those hit by Vireon's Brno hours shortfall and open price-protection requests. Tallgrass holds list prices and its 8-week lead time, and matches no Vireon price protection. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2025-07-01-5`)
- **Regional pump makers in Southeast Asia**: Lock Ho Chi Minh City and Jakarta distributor and service-contract renewals on multi-year terms, keep SEA list prices at par, and add referable local utility and food-processor accounts before Vireon's staged build-out lands. (`events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`, `spearhead_market_comparison.csv#Existing presence`, `spearhead_market_comparison.csv#Price position against local competitors`, `company_profile.csv#Southeast Asia`)
- **Vireon's US customers (water utilities, food processors)**: US purchasing lets the price-protection hold lapse after three months. From month 6, it moves accounts with a Tallgrass option to Tallgrass quotes, and does not renew lapsed contracts at list unless price protection is granted. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`)
- **Water utilities and food processors in Southeast Asia**: Keep Vireon on the SEA shortlist but place no new orders until an end-Q1 2027 award gate. Issue a written requirement now for a named HCMC and Jakarta service plan and two local utility or food-processor references, due by 31 March 2027. Hold the existing -4% volume cut, with no further cut, and run parallel quotes from regional pump makers. (`company_profile.csv#Southeast Asia`, `events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duty on EU pumps and separators at 15% with no new announcement this quarter. Keep SEA at 0% under existing agreements. Next decision point is the 31-day US trade bulletin. (`decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `instruments.csv#tariffs-end-probability`, `events_log.csv#2026-11-15-33`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `assumptions.csv#us-tariffs-stay-high`)
- **Vireon's sales organisation (sales director and regional teams)**: Regional teams hold Singapore, Jakarta and HCMC to existing-account upkeep with no new SEA hires, and move pursuit time to North American deals (1.5x accelerator). Sales director prioritises US bookings through Harbor Ridge. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Brno plant lead with Aino Niemi) keeps the 400 h/week recovery: backfill the two November fitter exits, move trained crew from other Brno lines, and report US separator hours weekly. Hold the Tampere routing rule as backstop. (`brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`)

*World update:* Brno US separator hours have been below 400 for three weeks (376 h, 10 fitters). Four price-protection requests are open, Tallgrass targets Vireon incumbents, and the SEA rival is locking distributors. Incentives favour North America. Duty is 15.1%, tripwire armed. Assumption: 'smaller' effects are set at half the named size.
- Chain operations -> us_competitor -> us_customers -> harbor_ridge: Brno hours below 400 and open price-protection requests give Tallgrass incumbent-account openings. Customers hold orders, then move Tallgrass-option accounts from month 6. Harbor Ridge pushes effort on the 11 open deals to offset.
- Chain us_customers -> us_service_renewals -> harbor_ridge: Refusing price protection makes discount-seeking customers lapse. Lapsed contracts are not renewed at list, so renewal rates fall while Harbor Ridge's rebate stays at zero.
- Chain sales_org -> sea_competitor -> sea_customers: Sales org cuts SEA selling time for NA accelerator. The rival locks channel and references while Vireon's build-out is staged. SEA customers defer orders to end-Q1 2027, so the EUR 1.5M and 2.5M lines lack a channel and orders.
- Chain sales_org -> harbor_ridge -> us_customers: The director's 60% US bookings bonus and the 1.5x NA accelerator pull effort to US deals. The spearhead case then competes for the same sales capacity it needs.

*Vireon responds:* Stay the course: SEA EUR 4M, US EUR 2M, no price protection, staged SEA build-out, Brno recovery to 400 h/week with weekly reporting.. Change course if: Shift toward SEA EUR 6M if the SEA gate is met by 31 March 2027, or if the US duty falls below 5%. Grant price protection if Tallgrass takes the open US deals. Route orders to Tampere if Brno stays under 400 h/week for two weeks.
