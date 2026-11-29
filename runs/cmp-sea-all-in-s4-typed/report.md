# Proven Play debrief: Southeast Asia as the 2027 spearhead market (the sales director's proposal)

Run `cmp-sea-all-in-s4-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 4.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** The SEA plan has no sales-org support. The bonus and 1.5x accelerator pay only for North American bookings. SEA new hires earn no commission for six months, and SEA quotas carry no accelerator. Hiring and expansion lines cannot be spent as proposed.  
  Actors: sales_org, decisions, sea_customers. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`
- **F2 [opportunity, high, round 1]** US margin is 31% at 5% duty versus 18% at 15%. The price lever is worth more near-term US revenue than the SEA plan. The US carries a 12% surcharge against at-par SEA pricing, so a surcharge cut is the nearer win.  
  Actors: us_customers, harbor_ridge, us_competitor. Data: `LEDGER:us_separators_at_5pct`, `LEDGER:us_separators_at_15pct`, `spearhead_market_comparison.csv#Price position against local competitors`
- **F3 [opportunity, high, round 1]** SEA buyers gate orders on a documented local service centre and named references. A regional rival already runs a Ho Chi Minh City service centre. Service network and application engineering spend is what addresses this gap.  
  Actors: sea_customers, sea_competitor. Data: `events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Existing presence`, `decisions.csv#spearhead-southeast-asia`
- **F4 [weakness, high, round 2]** Brno US separator hours are 376 a week, below the 400 h tripwire. The decision record still reads holding from a 410 h reading of 2026-10-19. Stale status risks a late Tampere move, so the fallback should be prepared now.  
  Actors: operations, us_customers. Data: `brno_assembly_hours_weekly.csv#since-2026-09`, `instrument_readings.csv#brno-assembly-hours-4`, `decisions.csv#brno-assembly`
- **F5 [interaction, high, round 1]** US duty is 15.1% against the 5% revisit tripwire, so the SEA-first trigger is far off. Tariff-end probability fell from 31% to 27%. A tariff end would erase the US advantage that the SEA-first case relies on.  
  Actors: trade_policy, decisions, sales_org. Data: `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-15-33`, `instruments.csv#tariffs-end-probability`, `LEDGER:tariffs_end_probability_pct`
- **F6 [opportunity, high, round 3]** Harbor Ridge holds separator bookings on four accounts that ask for price protection, until Vireon answers in writing. A written answer is the fastest US recovery lever. Pump and service at list stay commissionable meanwhile.  
  Actors: harbor_ridge, us_customers. Data: `events_log.csv#2026-10-22-26`, `company_profile.csv#Harbor Ridge commercial model`
- **F7 [interaction, medium, round 2]** Price drives US losses: 89 of 235 lost deals cite price. Tallgrass accounts for 52 losses on lead time and no-surcharge quotes, and it will not match the surcharge. A surcharge cut helps but does not close the gap.  
  Actors: us_competitor, harbor_ridge. Data: `us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `LEDGER:lost_on_price_share_pct_monthly`
- **F8 [weakness, medium, round 3]** Three US service contracts lapsed after discount requests. The renewal hold extends this loss, and Tallgrass targets the same held accounts, compounding it.  
  Actors: us_customers, us_competitor. Data: `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`
- **F9 [interaction, low, round 2]** The 3% distributor rebate is paid from the international growth budget. Harbor Ridge's US volume swings therefore shift cost onto the SEA budget.  
  Actors: harbor_ridge, decisions. Data: `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`

## Decision points

- **Issue a written price-protection decision on the four requesting US accounts.** by Within 30 days of the December 2026 request (about January 2027), on signal: Harbor Ridge resumes separator bookings, or the four accounts stay on hold.
- **Move next US separator orders from Brno to Tampere.** by Mid-January 2027, on signal: Brno US separator hours stay below 400 h/week.
- **Whether to fund the SEA budget as proposed, or reshape it toward service and references first.** by Mid-January 2027, at the Brno checkpoint, on signal: Sales incentives are revised for SEA, and local service coverage and SEA references are documented.
- **Whether to move part of the SEA budget to US bookings under the hybrid response.** by Mid-January 2027, on signal: The written price-protection answer is given and the Brno outcome is known.
- **Whether to revisit the US spearhead option.** by At each tariff reading, on signal: The duty reaches the 10% revisit band, or tariff-end probability rises above 70%.

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| What tariff does the US charge on EU process equipment? | The US trade bulletin | below 10 | 10 to 15 | 15 or more | Tariff reaches 10% |
| Probability that US tariffs on EU goods end within 12 months | Prediction market price, public | below 40 | 40 to 70 | 70 or more | Above 70% |
| Brno assembly hours per week for US separator orders | brno_assembly_hours_weekly.csv | at least 400 h/week | below 400 h/week for one reporting week (assumed band) | below 400 h/week at the mid-January checkpoint | Mid-January 2027, or any week below 400 h |

## How to strengthen the move

- Align the SEA incentive plan so new hires and quotas carry commission and the accelerator before the hiring budget is spent.
- Fund service centre and application engineering first, since documented service and references are the buyer gate in SEA.
- Give the written price-protection answer within the 30-day window so Harbor Ridge can resume separator bookings.
- Replace the stale Brno status with current weekly hours, and prepare the Tampere move now so it can trigger in mid-January.
- Keep the US option open rather than discarding it, and recheck the tariff and tariff-end probability monthly.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 385,420,493 | +0.86M | +0.86M |
| After round 1 | 381,674,705 | -3.75M | -2.89M |
| After round 2 | 378,244,078 | -3.43M | -6.32M |
| After round 3 | 376,419,492 | -1.82M | -8.14M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +859,972 |
| 1 | harbor_ridge | `hr_effort_index` | +1,799,002 |
| 1 | us_competitor | `us_win_rate_pct` | -951,737 |
| 1 | us_customers | `us_volume_change_pct` | -1,006,311 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -431,290 |
| 1 | sea_customers | `sea_volume_change_pct` | -643,320 |
| 1 | sales_org | `sales_effort_sea_index` | -1,330,835 |
| 1 | operations | `brno_us_hours_week` | +254,802 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 1 | vireon | `sea_spend_eur_m` | +520,873 |
| 1 | vireon | `us_spend_eur_m` | -1,307,527 |
| 1 | vireon | `us_pump_surcharge_pct` | -649,445 |
| 2 | harbor_ridge | `hr_effort_index` | -1,099,958 |
| 2 | us_competitor | `us_win_rate_pct` | -367,217 |
| 2 | sea_competitor | `sea_volume_change_pct` | -167,421 |
| 2 | sea_customers | `sea_volume_change_pct` | -669,683 |
| 2 | operations | `brno_us_hours_week` | -10,028 |
| 2 | vireon | `sea_spend_eur_m` | +435,462 |
| 2 | vireon | `us_spend_eur_m` | -1,551,782 |
| 3 | us_competitor | `us_win_rate_pct` | +0 |
| 3 | sea_competitor | `sea_volume_change_pct` | -136,336 |
| 3 | vireon | `sea_spend_eur_m` | +0 |
| 3 | vireon | `us_spend_eur_m` | -1,688,250 |
| | **Total** | | **-8,141,030** |

By actor: vireon -4.24M; us_customers -1.44M; sales_org -1.33M; us_competitor -1.32M; sea_customers -1.31M; sea_competitor -0.30M; operations +0.24M; harbor_ridge +0.70M; vireon_move +0.86M

Lever effects: 30 valid, 0 invalid (100.0% valid); control tried 0 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 0 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: none.

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,674,647; Southeast Asia EUR 1,111,088.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Over Dec 2026 to Feb 2027, Harbor Ridge reallocates selling effort to the 11 open separator deals, starting with the four accounts asking for price protection. We will ask Vireon in writing for a decision on price protection for those accounts and will not absorb price ourselves. (`harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `events_log.csv#2026-10-22-26`, `decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices (no matching of Vireon's surcharge) and pushes its 8-week lead time directly to US accounts that Vireon's 12% pump surcharge has made price-sensitive. Sales targets these in Dec 2026 to Feb 2027 with a lead-time and no-surcharge quote. (`events_log.csv#2026-05-14-13`, `events_log.csv#2026-11-16-34`, `spearhead_market_comparison.csv#Price position against local competitors`, `us_pipeline_deals.csv#summary`, `decisions.csv#spearhead-southeast-asia`)
- **Regional pump makers in Southeast Asia**: Hold SEA list prices at par and do not cut. Within the next three months, my Singapore and Ho Chi Minh City sales leads lock multi-year service and renewal agreements with our top water-treatment and food-processing accounts, and renew our key distributor agreements. (`spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_market_comparison.csv#Existing presence`, `company_profile.csv#Southeast Asia`, `events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: From December 2026, our US team pauses new separator call-offs and holds service renewals until Vireon answers our discount and price-protection requests. We will ask Harbor Ridge to press for price protection on the four requesting accounts within 30 days. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `events_log.csv#2026-10-22-26`, `decisions.csv#spearhead-southeast-asia`)
- **Water utilities and food processors in Southeast Asia**: Over the next three months, our Singapore and Jakarta procurement teams will shortlist only suppliers that can show a local service centre and named Southeast Asian utility references. We will defer new Vireon dosing-pump orders until Vireon documents local service coverage and references. (`events_log.csv#2026-02-01-11`, `events_log.csv#2026-11-16-34`, `company_profile.csv#Southeast Asia`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: No change: USTR keeps the 15% duty on EU process equipment and pumps through Feb 2027, and Singapore and Vietnam keep 0% duty on EU-made pumps and separators under their trade agreements. (`decisions.csv#spearhead-southeast-asia`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `events_log.csv#2026-11-15-33`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org shifts selling time from Southeast Asia to US bookings in the next three months: Singapore, Jakarta and Ho Chi Minh City teams hold flat SEA effort, and US-focused selling gets priority. The SEA budget proposal is not supported in its current form. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations restores Brno US separator assembly to at least 400 h/week by early January: Aino Niemi reassigns fitters from other Brno lines, and we add overtime if needed. If 400 h is not reached by mid-January, we move the next US separator orders to Tampere and reopen the brno-assembly decision. (`brno_assembly_hours_weekly.csv#since-2026-09`, `headcount_monthly.csv#Brno`, `decisions.csv#brno-assembly`, `events_log.csv#2026-09-25-21`, `instrument_readings.csv#brno-assembly-hours-4`)

*World update:* Vireon's SEA-first proposal leaves the US on 15% duty. Four open US separator accounts want price protection, and the 376 h Brno week is below the 400 h tripwire. SEA customers defer orders while the sales org shifts effort to US bookings. US margin at 18% trails 31% at 5% duty.
- Chain decisions -> sales_org -> sea_customers -> sea_competitor: The proposal's SEA-first budget conflicts with incentives that pay SEA selling less. Sales effort shifts to the US, while SEA customers defer orders and the SEA competitor locks in service renewals, shrinking the SEA pipeline the EUR 6M plan needs.
- Chain us_competitor -> us_customers -> harbor_ridge -> us_customers: Tallgrass targets price-sensitive US accounts with no surcharge and an 8-week lead time. US customers pause call-offs and hold renewals, and Harbor Ridge is asked to press for price protection, which compounds the margin gap.
- Chain operations -> harbor_ridge: Brno hours below 400 h trigger a restore plan or a Tampere move. Delivery reliability then becomes a factor in Harbor Ridge's US effort and in customer pauses.

*Surprise for next round:* Brno assembly stays below 400 h in mid-January, so US separator orders move to Tampere, and Harbor Ridge pauses separator bookings for the four price-protection accounts. (plausible because: Brno hours have been below 400 since 2026-11-09 with 10 fitters, and the restore plan is due by mid-January.)

*Vireon responds:* Choose the hybrid: price protection for the four accounts, EUR 2M moved from SEA to US, and the US pump surcharge cut to 6%, with the remaining SEA budget kept.. Change course if: If Brno reaches at least 400 h for two consecutive weeks, or the US duty falls below 5%, return the shifted money to the SEA plan. If Brno stays below 400 h in mid-January, move US orders to Tampere.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge holds separator bookings on the four price-protection accounts until Vireon answers in writing. We keep selling Vireon pumps and service at list, reduce separator effort to a maintenance level, and move freed selling time to pump and service deals. We do not absorb price. (`company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices with no surcharge matching. From Dec 2026, its sales team targets price-sensitive US separator and pump accounts with 8-week lead-time, no-surcharge quotes. From March 2027, after Vireon's 6% pump surcharge cut, it keeps list prices and pushes lead time, not price, to accounts Vireon is trying to win back. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: Singapore and Ho Chi Minh City leads lock multi-year service and renewal agreements with our top water-treatment and food-processing accounts within three months, renew key distributor agreements, and hold SEA list prices at par with no cuts. (`company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Existing presence`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-02-01-11`)
- **Vireon's US customers (water utilities, food processors)**: Keep the pause in place: no new separator call-offs and no service renewals from December 2026 until Vireon answers the price-protection and discount requests. Re-check the position in mid-January, when the Brno hours outcome is known. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `events_log.csv#2026-10-22-26`, `decisions.csv#spearhead-southeast-asia`)
- **Water utilities and food processors in Southeast Asia**: Singapore and Jakarta procurement will shortlist only suppliers with a documented local service centre and named SEA utility references. New Vireon dosing-pump orders are deferred until Vireon documents local service coverage and references. Shortlisting moves toward regional pump makers in the meantime. (`company_profile.csv#Southeast Asia`, `events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: No change to trade policy. USTR keeps the 15% duty on EU process equipment and pumps through the Feb 2027 window, and I make no new duty or procurement moves in the next three months. (`events_log.csv#2026-11-16-34`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `instruments.csv#tariff-rate`, `instruments.csv#tariffs-end-probability`, `events_log.csv#2026-11-15-33`)
- **Vireon's sales organisation (sales director and regional teams)**: Singapore, Jakarta and Ho Chi Minh City teams hold SEA selling effort at the current 80 index (no restoration) for the next three months. Sales prioritises US-focused bookings, and no new SEA hires are made in this window. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Aino Niemi reassigns fitters from other Brno lines to the US separator line from December and adds overtime. Target is at least 400 h/week by early January, reported weekly. If still below 400 h in mid-January, the next US separator orders move to Tampere. (`brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `world_update#surprise`)

*World update:* Vireon's SEA-first move leaves the US at 15% duty and 18% margin. Brno is at 376 h, below the 400 h tripwire. Four price-protection requests are open, and SEA buyers are deferring. Sales effort shifts to US bookings, so the SEA budget lacks sales support.
- Chain operations -> brno -> harbor_ridge -> us_customers -> us_volume: Brno hours below 400 h delay US separators and trigger a Tampere move. Harbor Ridge holds bookings on the four price-protection accounts, and US customers keep call-offs paused.
- Chain sales_org -> sea_customers -> sea_competitor -> sea_volume: Flat SEA quotas and no SEA accelerator keep effort at index 80. Buyers shortlist without Vireon, and regional makers lock accounts, compounding SEA deferrals.
- Chain trade_policy -> us_competitor -> us_win_rate -> harbor_ridge: The 15% duty holds, so Vireon's 12% surcharge persists. Tallgrass wins price-sensitive deals with 8-week lead times, cutting win rate and Harbor Ridge's separator effort.
- Chain us_customers -> service_renewals -> harbor_ridge: Discount requests lead to lapsed service contracts while renewals are held. Harbor Ridge's rebate depends on US volume growth, which falls with the pause.

*Surprise for next round:* Two more Brno separator fitters resign in January, dropping US assembly hours below 400 h again and forcing the next US separator orders to Tampere. (plausible because: Two fitters already left in November and Brno headcount fell to 373 with hires below leavers. Reassignment alone may not hold capacity at 400 h.)

*Vireon responds:* Hybrid: grant price protection to the four accounts, move EUR 2M from SEA to US, keep the remaining SEA budget, hold the pump surcharge at 6%, and keep the Brno 400 h recovery and Tampere fallback.. Change course if: Effective US duty on EU dosing-pump imports falls below 5%, or Brno holds at least 400 h for consecutive weeks, prompting a larger US shift; or SEA renewals lapse, prompting restored SEA effort.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps the separator-booking hold on the four price-protection accounts until Vireon answers in writing. We cut separator effort to maintenance and move the freed time to Vireon pump and service deals at list. We do not absorb price. Total effort stays at the current index. (`company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `events_log.csv#2026-10-22-26`, `decisions.csv#spearhead-southeast-asia`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass keeps US list prices with no surcharge matching. From Dec 2026 to Feb 2027, its sales team targets Vireon's held US separator accounts, including the four price-protection accounts and paused service renewals, with 8-week lead-time, no-surcharge quotes. From March 2027, it holds list price and sells lead time, not price, to accounts Vireon is trying to win back. (`us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-05-14-13`, `events_log.csv#2025-07-01-5`)
- **Regional pump makers in Southeast Asia**: Singapore and Ho Chi Minh City leads lock multi-year service and renewal agreements with our top water-treatment and food-processing accounts within three months. Key distributor agreements are renewed. SEA list prices stay at par with no cuts. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Existing presence`, `spearhead_market_comparison.csv#Price position against local competitors`)
- **Vireon's US customers (water utilities, food processors)**: Hold the December pause: no new separator call-offs and no service renewals until Vireon answers our price-protection and discount requests in writing. Re-check in mid-January after the Brno hours outcome, and ask Harbor Ridge to press for a decision within 30 days. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `events_log.csv#2026-10-22-26`, `decisions.csv#spearhead-southeast-asia`)
- **Water utilities and food processors in Southeast Asia**: Singapore and Jakarta procurement keep the deferral of new Vireon dosing-pump orders through Feb 2027 and shortlist regional pump makers that show local service centres. We reopen Vireon only after it documents local service coverage and named SEA utility references, with a checkpoint in mid-January. (`decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`, `company_profile.csv#Southeast Asia`, `events_log.csv#2026-11-16-34`)
- **Trade policy and regulators (US, EU, ASEAN)**: No change to trade policy in the next three months. USTR keeps the 15% duty on EU process equipment and pumps through the Feb 2027 window, Singapore and Vietnam keep 0% on EU-made pumps and separators, and no new procurement or local-content rules are announced. (`decisions.csv#spearhead-southeast-asia`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `events_log.csv#2026-11-15-33`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales holds SEA effort at the 80 index with no new SEA hires for three months. Singapore, Jakarta and Ho Chi Minh City teams prioritise US-focused bookings, and sales pushes for a written price-protection decision so Harbor Ridge can resume separator bookings on the four accounts. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#New-market accelerator`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations keeps Aino Niemi's Brno recovery running: reassign fitters from other Brno lines to the US separator line from December, add overtime, and report hours weekly to reach at least 400 h/week by early January. Prepare the Tampere move of next US separator orders now, to trigger in mid-January if Brno stays below 400 h. (`brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `events_log.csv#2026-09-25-21`, `headcount_monthly.csv#Brno`, `instrument_readings.csv#brno-assembly-hours-4`)

*World update:* Final round, no surprise. SEA-first proposal keeps US duty at 15.1% and US margin at 18%, versus 31% at 5%. Brno is at 376 h and below the 400 h tripwire. Four price-protection requests and three discount-driven service lapses are open. SEA buyers defer and sales effort stays at index 80.
- Chain trade_policy -> us_customers -> harbor_ridge -> us_competitor: 15% duty keeps US margin at 18%. Price-protection requests stay unanswered, so Harbor Ridge holds separator bookings and US customers pause call-offs. Tallgrass targets the held accounts with 8-week, no-surcharge quotes.
- Chain operations -> harbor_ridge -> us_competitor: Brno under 400 h pushes separator orders toward Tampere fallback. Longer, less reliable lead times weaken Vireon's answer to Tallgrass's 8-week quotes.
- Chain sales_org -> sea_customers -> sea_competitor: Sales holds SEA effort at index 80 with no hires, so Singapore and Jakarta buyers defer and shortlist regional makers. Regional pump makers lock multi-year deals while holding par pricing.
- Chain incentive_plan_2027.csv -> sales_org -> harbor_ridge: Sales pay is 60% US-weighted and SEA quotas carry no accelerator, so effort moves to US deals. The rebate, paid from the international budget, has been EUR 0 since June.

*Vireon responds:* Hybrid: grant the four price-protection accounts, move EUR 2M from SEA to US, keep the rest of SEA, hold pump surcharge at 6%, and run the Brno and Tampere plan.. Change course if: Brno stays below 400 h in mid-January with Tampere move, or the US duty stays at 15% with no written price-protection decision, or SEA service lock-ins are not signed within three months.
