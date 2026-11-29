# Proven Play debrief: Southeast Asia as the 2027 spearhead market (the sales director's proposal)

Run `cmp-sea-all-in-s1-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 1.

## Findings (ranked by euro impact)

- **F1 [interaction, high, round 2]** The EUR 6M spearhead proposal is SEA-only, but the response splits it EUR 4M SEA and EUR 2M US. The 3% Harbor Ridge rebate is paid from the international growth budget, so US spend draws on the same pool.  
  Actors: sales_org, harbor_ridge. Data: `decisions.csv#spearhead-southeast-asia`, `incentive_plan_2027.csv#Distributor rebate`
- **F2 [weakness, high, round 1]** The sales bonus is 60% weighted on US bookings through Harbor Ridge, and the 1.5x accelerator applies only to North America. SEA quotas are flat, so the EUR 2.5M sales expansion has little incentive to buy new SEA pursuit.  
  Actors: sales_org, harbor_ridge. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-11-16-34`
- **F3 [interaction, high, round 2]** US duty is 15.1%, above the 5% tripwire. US margin is 18% at 15% duty against 31% at 5%. SEA duty is 0% under the agreements, so the tariff case favours SEA, but SEA has no price edge at par.  
  Actors: trade_policy, us_competitor. Data: `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`, `decisions.csv#spearhead-southeast-asia`, `LEDGER:us_separators_at_15pct`, `LEDGER:us_separators_at_5pct`
- **F4 [weakness, high, round 1]** SEA entry lacks local references and committed service response times, which utilities require before award. Only the EUR 0.8M application engineering line targets this, while a regional rival opened a Ho Chi Minh City service centre.  
  Actors: sea_customers, sea_competitor. Data: `events_log.csv#2026-02-01-11`, `spearhead_budget.csv#Application engineering for local water utilities`
- **F5 [weakness, high, round 2]** Price is the top loss reason in the joint US pipeline, with Tallgrass winning 52 deals. Tallgrass now also offers 8-week lead times, so Vireon's lead-time edge is gone and the 12% surcharge remains the exposure.  
  Actors: us_competitor, sales_org. Data: `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-05-14-13`, `LEDGER:lost_on_price_share_pct_monthly`
- **F6 [weakness, high, round 1]** Harbor Ridge cuts US effort to 90 and four accounts hold orders for price protection. Brindlemoor, one of the four, has signed a surcharged Tallgrass quote while Vireon's call-offs remain on hold.  
  Actors: harbor_ridge, us_customers, us_competitor. Data: `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `LEDGER:us_separators_at_15pct`
- **F7 [interaction, medium, round 1]** Brno US assembly is 376 h with 10 fitters, below the 400 h tripwire since 2026-11-09. The 410 h reading used to justify 'holding' is stale. Overtime to restore 400 h assumes US call-offs hold, and two fitters left in November.  
  Actors: operations, us_customers. Data: `brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `headcount_monthly.csv#Brno`, `instrument_readings.csv#brno-assembly-hours-4`, `LEDGER:brno`
- **F8 [opportunity, medium, round 2]** Tariff-end odds fell in the prediction market, so relief may come, but the EUR 6M SEA commitment is largely spent before any tariff move. A reversal would be slow despite the reversible tag.  
  Actors: trade_policy, us_customers. Data: `events_log.csv#2026-11-15-33`, `LEDGER:tariffs_end_probability_pct`, `decisions.csv#spearhead-southeast-asia`
- **F9 [opportunity, medium, round 1]** Committed SEA reference sites and Singapore or Ho Chi Minh City response times could convert shortlisted utility pilots while the rival locks renewals. This uses the EUR 1.5M service network line.  
  Actors: sea_competitor, sea_customers. Data: `spearhead_market_comparison.csv#Existing presence`, `company_profile.csv#Southeast Asia`, `events_log.csv#2026-02-01-11`
- **F10 [weakness, medium, round 1]** The 5% tripwire sits far below the instrument's 10% revisit point, and 15% is in the not-holding band. The plan has no near-term trigger to reconsider.  
  Actors: trade_policy. Data: `decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`
- **F11 [weakness, medium, round 3]** Discount-only service renewals are lapsing. Two US contracts, worth EUR 97000 and EUR 59000 a year, lapsed in 2026-Q3 after discount requests, so the hold and discount rule costs recurring service revenue.  
  Actors: us_customers. Data: `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `LEDGER:service_renewals`

## Decision points

- **Confirm whether the EUR 6M is SEA-only or split, and whether the 3% Harbor Ridge rebate is funded from it.** by Before the 2027 plan is locked, on signal: Harbor Ridge rebate acceptance and the sales director's split proposal
- **Change the sales incentive so SEA pursuit earns the accelerator, or drop the SEA spend.** by Before December 2026 field-effort shift takes effect, on signal: Bonus is 60% US-weighted and SEA quotas carry no accelerator
- **Restore Brno US assembly to 400 h/week or accept the delivery gap.** by 2026-12-31, on signal: Weekly Brno assembly hours and fitter count versus 400 h
- **Review the split and the US price-protection decision at month 3.** by End of Feb 2027 (month 3 review), on signal: US duty, US win rate on price losses, SEA renewal lock-in and SEA reference-site wins
- **Trigger a re-plan if the US duty falls below the tripwire.** by Each US trade bulletin, every 31 days, on signal: Effective US duty on EU pumps versus 5%

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| Is the effective US duty on EU dosing-pump imports below 5%? | The US trade bulletin (instruments.csv#tariff-rate) | below 10 | 10 to 15 | 15 or more (current 15.1%) | Tariff reaches 10% |
| Are Brno assembly hours for US orders at or above 400 h per week? | brno_assembly_hours_weekly.csv#since-2026-09 | at or above 400 h per week | below 400 h with backfill hiring under way | below 400 h with no backfill (current 376 h since 2026-11-09) | Brno hours fall below 400 a week |

## How to strengthen the move


## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 385,420,493 | +0.86M | +0.86M |
| After round 1 | 378,081,233 | -7.34M | -6.48M |
| After round 2 | 377,653,956 | -0.43M | -6.91M |
| After round 3 | 378,110,302 | +0.46M | -6.45M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +859,972 |
| 1 | harbor_ridge | `hr_effort_index` | -1,930,344 |
| 1 | us_competitor | `us_win_rate_pct` | -1,429,643 |
| 1 | us_customers | `us_volume_change_pct` | -1,605,093 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -431,290 |
| 1 | sales_org | `sales_effort_sea_index` | -1,028,996 |
| 1 | operations | `brno_us_hours_week` | +4,794 |
| 1 | vireon | `sea_spend_eur_m` | +379,822 |
| 1 | vireon | `us_spend_eur_m` | -1,298,511 |
| 2 | us_competitor | `us_win_rate_pct` | -844,227 |
| 2 | sea_competitor | `sea_volume_change_pct` | -339,756 |
| 2 | sea_customers | `sea_volume_change_pct` | -509,634 |
| 2 | sales_org | `us_win_rate_pct` | +1,266,340 |
| 2 | operations | `brno_us_hours_week` | +0 |
| 2 | vireon | `us_price_protection_accounts` | +0 |
| 3 | us_competitor | `us_win_rate_pct` | +0 |
| 3 | sea_competitor | `sea_volume_change_pct` | -150,272 |
| 3 | us_customers | `us_volume_change_pct` | +907,163 |
| 3 | sea_customers | `sea_volume_change_pct` | -300,545 |
| 3 | operations | `brno_us_hours_week` | +0 |
| | **Total** | | **-6,450,219** |

By actor: us_competitor -2.27M; harbor_ridge -1.93M; us_customers -1.13M; vireon -0.92M; sea_customers -0.81M; sea_competitor -0.49M; operations +0.00M; sales_org +0.24M; vireon_move +0.86M

Lever effects: 29 valid, 0 invalid (100.0% valid); control tried 2 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 0 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: none.

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,506,576; Southeast Asia EUR 1,231,575.

### Against holding the budget (`eng-hold-s1`, same seed 1)

The hold play faces the same tariff and competitors with the EUR 6M unspent, so reactions the move did not cause cancel out. This is the number to compare moves by.

| | move - hold (EUR) |
|---|---:|
| after round 1 | -2,745,349 |
| after round 2 | -1,626,520 |
| after round 3 | +230,020 |
| by market: Nordics | +0 |
| by market: Rest of Europe | +0 |
| by market: United States | -346,329 |
| by market: Southeast Asia | +576,348 |
| month-23 run-rate (per month) | +454,004 |

Spearhead revenue per euro (`SEA_REV_PER_EUR` = `US_REV_PER_EUR`, no data row) swept: 1: -2.85M; 2: -1.31M; 3: +0.23M; 4: +1.77M; 5: +3.31M. The sign flips inside 1..5: the conclusion rests on that assumption.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps full effort only on the four accounts asking for price protection and cuts generic US selling effort to 90 for the next three months. We formally demand price protection for those four accounts and a rebate or commission guarantee on US volume before the 2027 plan is locked. (`harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `decisions.csv#spearhead-southeast-asia`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds its US list prices and does not match any Vireon surcharge cut. Over the next three months, our US sales team targets Vireon-quoted accounts where the 12% pump surcharge applies, leading with our 8-week lead time and no tariff add-on. Brno-style capacity is not moved; we sell into the open US pipeline. (`spearhead_market_comparison.csv#Price position against local competitors`, `us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `decisions.csv#spearhead-southeast-asia`)
- **Regional pump makers in Southeast Asia**: Hold SEA list prices at par and lock in Singapore, Jakarta and Ho Chi Minh City distributor and service renewals by end-Feb 2027. Sales leads prioritise the water-treatment and food-processing accounts Vireon would target first. (`events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Existing presence`, `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Price position against local competitors`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: Over Dec 2026 to Feb 2027, our US purchasing team holds new separator call-offs and renewals on open orders until Vireon grants price protection. We renew service contracts only with discounts and will not renew at list. We ask Harbor Ridge to pass on our request to the four accounts already asking. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `decisions.csv#spearhead-southeast-asia`)
- **Water utilities and food processors in Southeast Asia**: Over the next three months I shortlist Vireon for SEA pilot evaluations but place no new volume. I will ask for named local reference sites and a committed Singapore or Ho Chi Minh City service response time before any award. (`decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-02-01-11`, `spearhead_budget.csv#Application engineering for local water utilities`, `company_profile.csv#Southeast Asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: No new trade measure in the next three months. Keep the US duty on EU process equipment and pumps at 15%, leave SEA rules at 0% under the agreements, and publish no change while the tariff bulletin is monitored. (`decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-15-33`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `instruments.csv#tariff-rate`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org shifts field effort from Southeast Asia toward North American deals, starting December 2026. Singapore, Jakarta and Ho Chi Minh City keep serving existing accounts, but new SEA pursuit time drops and the sales director's US-focused pipeline review replaces the SEA quota push. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations restores Brno US-separator assembly to at least 400 h/week by 2026-12-31, using reallocated and overtime fitter hours while the two November leavers are backfilled. Aino Niemi and Oskari Laine own this. Brno's US assembly stays in Brno. (`brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `instrument_readings.csv#brno-assembly-hours-4`)

*World update:* US duty stays at 15.1%, far above the 5% tripwire. Harbor Ridge cuts US effort and four accounts hold orders for price protection. Brno US assembly is 376 h with 10 fitters, below 400 since 2026-11-09. US margin is 18% at 15% duty versus 31% at 5%. Assumption: lever sizes are low confidence.
- Chain harbor_ridge -> us_customers -> us_competitor: Harbor Ridge cuts generic US effort and demands price protection. Customers hold call-offs and renewals. Tallgrass presses on price and lead time into the gap.
- Chain sea_competitor -> sea_customers -> sales_org: Rival locks SEA renewals and holds par pricing. SEA customers only shortlist Vireon. Sales org shifts effort to North America, so SEA pursuit falls before the EUR 6M lands.
- Chain trade_policy -> us_competitor -> harbor_ridge: No duty change keeps the 15% surcharge gap alive. Tallgrass exploits it, and Harbor Ridge's pipeline keeps losing on price (40-45% of lost deals).
- Chain us_customers -> operations: Call-off holds reduce US volume while operations plans overtime to lift Brno to 400 h. The overtime may be spent on orders that are on hold.

*Surprise for next round:* Harbor Ridge's price-protection and rebate-guarantee demand is accepted into the 2027 plan, with the 3% rebate charged to the spearhead budget. (plausible because: The incentive plan already pays a 3% rebate on US growth from the international growth budget, and Harbor Ridge has formally demanded a rebate guarantee.)

*Vireon responds:* Split the budget: EUR 4M SEA, EUR 2M US, reviewed at month 3.. Change course if: Effective US duty falls below 5%, the proposal's tripwire, so move remaining SEA budget to the US; or Brno holds at least 400 h for two weeks.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge restores part of its US selling effort from month 3, moving from 90 to 95, and concentrates it on the four price-protection accounts and Vireon-quoted pipeline where the 3% growth rebate can be earned. (`incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `company_profile.csv#Harbor Ridge commercial model`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass Pump Works holds US list prices and keeps the 12% pump-surcharge gap. Over months 0-3 our US sales team targets Vireon-quoted accounts where the surcharge applies, leading with our 8-week lead time and no tariff add-on. We do not match any Vireon surcharge cut and do not move Brno-style capacity. (`us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-05-14-13`, `assumptions.csv#us-tariffs-stay-high`)
- **Regional pump makers in Southeast Asia**: Hold our SEA list prices at par and lock Singapore, Jakarta and Ho Chi Minh City distributor and service renewals by end-February 2027. Sales leads prioritise the water-treatment and food-processing accounts Vireon would target first, with named local reference sites and service response times offered before any pilot award. (`spearhead_market_comparison.csv#Price position against local competitors`, `company_profile.csv#Southeast Asia`, `events_log.csv#2026-02-01-11`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`)
- **Vireon's US customers (water utilities, food processors)**: US purchasing holds new separator call-offs and renewals on open orders from Dec 2026 to Feb 2027 until Vireon grants price protection. Service contracts renew only with discounts, never at list. We ask Harbor Ridge to pass the request to the four accounts. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `decisions.csv#spearhead-southeast-asia`)
- **Water utilities and food processors in Southeast Asia**: Over the next three months, our utilities and food-processing buyers shortlist Vireon for pilot evaluations only. We place no new volume, and we require named local reference sites plus a committed Singapore or Ho Chi Minh City service response time before any award. (`company_profile.csv#Southeast Asia`, `events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold the status quo: no new US trade measure and no change to the 15% duty on EU process equipment and pumps. Keep SEA duty at 0% under the agreements. Monitor the US trade bulletin monthly and publish nothing until the tariff moves. (`decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-15-33`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org concentrates Dec 2026 to Feb 2027 effort on North American deals: our US teams work the open pipeline on Vireon-quoted accounts where the 12% pump surcharge applies, leading with the 8-week lead time and no tariff add-on. SEA keeps serving existing accounts only, with no new pursuit push. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations restores Brno US-separator assembly to at least 400 h/week by 2026-12-31 using reallocated and overtime fitter hours while the two November leavers are backfilled (Aino Niemi and Oskari Laine own it). US assembly stays in Brno; no move to Tampere. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `headcount_monthly.csv#Brno`, `instrument_readings.csv#brno-assembly-hours-4`, `events_log.csv#2026-09-25-21`)

*World update:* US duty stays at 15.1%, far above the 5% tripwire. Brno US assembly is 376 h with 10 fitters, below 400 since 2026-11-09. Harbor Ridge's rebate demand is accepted into the 2027 plan. Four accounts hold for price protection. US margin is 18% at 15% duty versus 31% at 5%.
- Chain us_customers -> harbor_ridge -> us_competitor: Held US call-offs and discount-linked renewals keep the price-protection issue live. Harbor Ridge partly restores effort only if orders release. Tallgrass meanwhile takes surcharged Vireon quotes, so delay and price loss compound.
- Chain sales_org -> sea_customers -> sea_competitor: The 1.5x accelerator and 60% US-weighted bonus pull effort off SEA. SEA buyers then withhold volume and the rival locks renewals at par, so the EUR 2.5M SEA sales expansion has weak pipeline to convert.
- Chain trade_policy -> us_competitor -> sales_org: Unchanged 15% duty keeps the 12% surcharge and 18% margin. Tallgrass targets surcharged quotes and sales org leads with no-tariff lead time in response, so the US fight is won on price and delivery.
- Chain operations -> us_customers -> harbor_ridge: Brno hours restoration to 400 h supports the delivery promises needed to unlock held US orders and to earn the rebate, but only if the backfill holds.

*Surprise for next round:* Brindlemoor Regional Water Utility, one of the four price-protection accounts, signs a surcharged Tallgrass quote on 8-week lead time while Vireon's call-offs are still held. (plausible because: Tallgrass holds list prices and targets surcharged Vireon quotes, price is the top loss reason, and US customers are holding call-offs until price protection is granted.)

*Vireon responds:* Keep the 4M SEA / 2M US split and grant price protection to the three remaining accounts from month 6. Restore Brno to 400 h/week by 2026-12-31.. Change course if: Shift spend to the US if the effective US duty falls below 5%. Scale SEA if pilots award with named references and a committed service response time.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge holds US selling effort at 90 for months 0-2 (Dec 2026 to Feb 2027), then restores it to 95 from month 3. Effort goes to the four price-protection accounts and Vireon-quoted pipeline where the 3% growth rebate can be earned. (`harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices and keeps the 12% pump-surcharge gap. From month 6, our US sales team targets the Vireon-quoted accounts without price protection, leading with our 8-week lead time and no tariff add-on. We do not match any Vireon surcharge cut and do not move Brno-style capacity. (`events_log.csv#2026-05-14-13`, `events_log.csv#2025-07-01-5`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `spearhead_market_comparison.csv#Price position against local competitors`, `assumptions.csv#us-tariffs-stay-high`)
- **Regional pump makers in Southeast Asia**: Hold SEA list prices at par. Lock Singapore, Jakarta and Ho Chi Minh City distributor and service renewals by end-Feb 2027. Lead with water-treatment and food-processing accounts, offering named local reference sites and committed Singapore or HCMC service response times before any pilot award. (`company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Existing presence`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-02-01-11`, `events_log.csv#2025-11-12-10`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: Purchasing keeps the Dec 2026 to Feb 2027 hold on new separator call-offs and renewals for the three accounts still awaiting protection. From month 6, if Vireon grants that protection, we release call-offs for those three and keep renewals discount-only. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `decisions.csv#spearhead-southeast-asia`)
- **Water utilities and food processors in Southeast Asia**: Singapore and HCMC utilities and food processors keep shortlisting Vireon for pilots only, place no new SEA volume from month 6, and award to regional pump makers that offer named local references and committed service times. (`events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`, `assumptions.csv#sea-demand`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold the status quo for months 0-3: no new US trade measure, 15% duty on EU process equipment and pumps unchanged, SEA duty kept at 0% under the agreements. Monitor the US trade bulletin monthly and publish nothing until the tariff moves. (`decisions.csv#spearhead-southeast-asia`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `events_log.csv#2026-11-15-33`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org keeps the Dec 2026 to Feb 2027 shift: US teams work the open Vireon-quoted pipeline where the 12% pump surcharge applies, leading with the 8-week lead time and no tariff add-on. SEA keeps existing accounts only, with no new pursuit push. Existing effort levers are unchanged. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Sales leadership bonus`, `events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi, Oskari Laine) restores Brno US-separator assembly to at least 400 h/week by 2026-12-31 using reallocated and overtime fitter hours while the two November leavers are backfilled. US assembly stays in Brno; no move to Tampere. Tripwire breach is logged and reported. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `instrument_readings.csv#brno-assembly-hours-4`)

*World update:* Final state: US duty 15.1% vs 5% tripwire, US margin 18% vs 31%. Brno 376 h with 10 fitters, below 400 since 2026-11-09. Brindlemoor has signed a surcharged Tallgrass quote. Assumption: all lever sizes are low confidence.
- Chain us_customers -> us_competitor -> harbor_ridge: Holding Brindlemoor's call-offs pushed it to a surcharged Tallgrass quote. Tallgrass now targets the other surcharged Vireon accounts, and Harbor Ridge effort, tied to those accounts, weakens further.
- Chain sales_org -> sea_customers -> sea_competitor: Sales org removes SEA pursuit push, with no accelerator. Buyers shortlist for pilots only and award to regional makers offering local references and service times, which Vireon has not committed.
- Chain harbor_ridge -> sales_org -> us_customers: Sales director's 60% US bonus and the Harbor Ridge channel pull effort toward US deals, while Harbor Ridge effort limits how much can be added. US call-off holds and discount-only renewals then cap the US volume gain.
- Chain us_customers -> operations: Released call-offs from month 6 need Brno US assembly hours. Brno at 376 h is below the 400 h tripwire, so the release depends on the hours restoration.

*Vireon responds:* Stay the course: keep EUR 4M SEA / 2M US, review at month 3, and fix Brno to 400 h/week by 2026-12-31.. Change course if: Effective US duty falls below 5%, SEA pilots convert to named volume by the month 3 review, or Brno stays below 400 h/week at 2026-12-31 (then escalate to operations).
