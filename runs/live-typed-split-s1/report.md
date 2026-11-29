# Proven Play debrief: Split the 2027 spearhead budget: EUR 3.5M Southeast Asia, EUR 2.5M defending the US

Run `live-typed-split-s1`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 1.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** Brno US separator hours are 376 a week against the 400 needed, with fitters down from 12 to 10. The tripwire is crossed, yet the Brno decision still reads armed. Price protection and lead-time selling are not credible until assembly recovers.  
  Actors: operations, us_customers, us_competitor. Data: `brno_assembly_hours_weekly.csv#since-2026-09`, `assumptions.csv#brno-hours`, `decisions.csv#brno-assembly`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`
- **F2 [opportunity, high, round 1]** Price protection holds the four open US separator accounts near 31% margin at 5% duty versus about 18% at 15%. The duty now sits at 10%, so the protection is worth most if that rate holds. A tariff reversal would erase the gain.  
  Actors: harbor_ridge, us_customers, trade_policy. Data: `us_separator_orders_open.csv#US-SEP-2604`, `us_separator_orders_open.csv#US-SEP-2603`, `instruments.csv#tariff-rate`
- **F3 [interaction, high, round 2]** SEA buyers hold 2027 orders until named local service staff and references are shown per country. The regional rival's Ho Chi Minh City service centre is the differentiator, since price is at par. The plan does not yet fund or name that staff, and the application engineering line is the fastest fix.  
  Actors: sea_competitor, sea_customers, vireon. Data: `events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_budget.csv#Application engineering for local water utilities`
- **F4 [weakness, high, round 1]** The SEA budget conflicts with the sales plan. Sales expansion is funded while Q1 hiring is frozen, new SEA hires earn no commission for six months, and SEA quotas have no accelerator. The bonus is 60% US-weighted, and the accelerator applies only to North America.  
  Actors: sales_org, sea_customers. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia new hires`
- **F5 [weakness, medium, round 2]** Service renewals are conditioned on discounts, which contradicts renewing at list price. Three US contracts lapsed after discount requests, and the discount-only stance risks further lapses.  
  Actors: us_customers, harbor_ridge. Data: `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`
- **F6 [interaction, medium, round 1]** Harbor Ridge's rebate is paid from the international growth budget and is zero while US growth is negative. If US volume returns, the rebate draws on the pool that funds SEA. Harbor Ridge's commission rises with list protection, so it is cheap for Vireon to grant.  
  Actors: harbor_ridge, sales_org. Data: `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`
- **F7 [opportunity, medium, round 2]** Price is the top US loss reason, but lead time and Tallgrass are also material. Responding on lead time as well as price widens the defence beyond the four accounts.  
  Actors: vireon, us_competitor. Data: `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`
- **F8 [weakness, medium, round 3]** Instrument readings are stale. The SEA tripwire was logged at 15.1% on 2026-11-04 while the duty is now 10%, and the Brno decision still reads armed at a 410 reading. Decisions are being judged on old data.  
  Actors: operations, trade_policy. Data: `decisions.csv#spearhead-southeast-asia`, `decisions.csv#brno-assembly`, `instruments.csv#tariff-rate`, `LEDGER:instrument_drift`

## Decision points

- **Whether Brno is formally revisited and US hours are restored to at least 400 a week** by 2026-12-07, on signal: Brno weekly US separator hours below 400 for a fourth week, or a further fitter leaves
- **Whether Tampere starts the US-SEP-2604 fallback now and protects the 2027-01-15 ship date** by 2026-12-07, on signal: Brno hours still under 400 into January
- **Whether to confirm written price protection for the four open accounts and release Brindlemoor (US-SEP-2603) and Hazelwick (US-SEP-2608)** by Early Jan 2027, on signal: Harbor Ridge effort stays conditional on written protection; Brno capacity can support the orders
- **Whether to name per-country local service staff and references, redirecting application engineering to meet the SEA buyer condition** by Feb 2027 (hold expiry; March if not named), on signal: SEA buyers keep 2027 orders on hold without named staff
- **Whether to drop the discount-only service-renewal stance and renew at list** by Before the next US service renewal cycle, on signal: Further lapses after discount requests

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| Is Brno delivering the hours the US separator orders need? | brno_assembly_hours_weekly.csv#since-2026-09 | At least 400 assembly hours a week for US orders | Below 400 for US orders, with fitter headcount still falling | Below 400 into January, so the Tampere fallback for US-SEP-2604 is active | Weekly US separator hours fall below 400 (tripwire in decisions.csv#brno-assembly) |
| Does the US duty on EU pumps and separators still support price protection? | instruments.csv#tariff-rate | Below 10 percent | 10 to 15 percent | 15 percent or more | Tariff reaches 10 percent, per the instrument revisit rule; check the bulletin every 31 days |

## How to strengthen the move

- Make price protection on the four open accounts conditional on Brno restoring hours; tie release of Brindlemoor and Hazelwick to a delivery date.
- Redirect application engineering to named per-country SEA service staff and references before the Feb 2027 hold expiry.
- Amend the sales incentive so SEA bookings earn an accelerator and the sales director's bonus is not 60% US-weighted.
- Replace the discount-only service-renewal stance with renewal at list, with a price-protection option for lapsed-discount accounts.
- Correct the Brno and SEA decision readings so the tripwire status reflects current hours and the 10% duty before the 2026-12-07 revisit.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 383,679,517 | -0.88M | -0.88M |
| After round 1 | 383,711,081 | +0.03M | -0.85M |
| After round 2 | 383,326,675 | -0.38M | -1.23M |
| After round 3 | 382,864,611 | -0.46M | -1.70M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +501,650 |
| 0 | vireon_move | `us_spend_eur_m` | -1,382,654 |
| 1 | harbor_ridge | `hr_effort_index` | +1,898,912 |
| 1 | us_competitor | `us_win_rate_pct` | -936,444 |
| 1 | sea_competitor | `sea_price_vs_local` | -471,831 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -345,032 |
| 1 | us_customers | `us_volume_change_pct` | -576,673 |
| 1 | sea_customers | `sea_volume_change_pct` | -348,106 |
| 1 | sales_org | `us_win_rate_pct` | +918,689 |
| 1 | sales_org | `us_service_renewal_rate_pct` | +79,357 |
| 1 | sales_org | `sales_effort_sea_index` | -382,179 |
| 1 | operations | `brno_us_hours_week` | +194,870 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | harbor_ridge | `hr_effort_index` | +0 |
| 2 | harbor_ridge | `us_win_rate_pct` | +828,531 |
| 2 | us_competitor | `us_win_rate_pct` | -414,266 |
| 2 | sea_competitor | `sea_volume_change_pct` | -319,468 |
| 2 | sea_customers | `sea_volume_change_pct` | -479,203 |
| 2 | sales_org | `us_win_rate_pct` | +0 |
| 2 | operations | `brno_us_hours_week` | +0 |
| 3 | us_competitor | `us_win_rate_pct` | +0 |
| 3 | sea_competitor | `sea_volume_change_pct` | +0 |
| 3 | us_customers | `us_service_renewal_rate_pct` | +0 |
| 3 | sea_customers | `sea_volume_change_pct` | -423,418 |
| 3 | sales_org | `us_win_rate_pct` | +0 |
| 3 | operations | `brno_us_hours_week` | -38,647 |
| | **Total** | | **-1,695,910** |

By actor: us_competitor -1.35M; sea_customers -1.25M; us_customers -0.92M; vireon_move -0.88M; sea_competitor -0.79M; vireon +0.00M; operations +0.16M; sales_org +0.62M; harbor_ridge +2.73M

Lever effects: 39 valid, 0 invalid (100.0% valid); control tried 4 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 0 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: `hr_effort_index` at [89.9, 110.1] (as US volume (hr_effort_index scales US volume 1:1): harbor_ridge_monthly.csv, 10.1 points).

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,775,744; Southeast Asia EUR 1,169,965.

### Against holding the budget (`eng-hold-s1`, same seed 1)

The hold play faces the same tariff and competitors with the EUR 6M unspent, so reactions the move did not cause cancel out. This is the number to compare moves by.

| | move - hold (EUR) |
|---|---:|
| after round 1 | +2,884,499 |
| after round 2 | +4,046,199 |
| after round 3 | +4,984,329 |
| by market: Nordics | +0 |
| by market: Rest of Europe | +0 |
| by market: United States | +5,241,126 |
| by market: Southeast Asia | -256,797 |
| month-23 run-rate (per month) | +661,562 |

Spearhead revenue per euro (`SEA_REV_PER_EUR` = `US_REV_PER_EUR`, no data row) swept: 1: +2.09M; 2: +3.53M; 3: +4.98M; 4: +6.43M; 5: +7.88M. The sign holds across 1..5.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Over Dec 2026 to Feb 2027, Harbor Ridge puts a dedicated US push behind the four at-risk separator accounts, joint-quoting with Vireon on price-lost deals, and conditions our effort on Vireon committing the US EUR 2.5M to price-protection and service-renewal support. (`events_log.csv#2026-10-22-26`, `harbor_ridge_monthly.csv#last6`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Hold US list prices through Q1 2027 with no further raise. Within 30 days, quote 8-week lead times on every open US bid where Harbor Ridge is competing, and have our sales lead call the four open separator customers to present lead-time and service terms. (`events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`, `us_pipeline_deals.csv#summary`, `decisions.csv#spearhead-southeast-asia`)
- **Regional pump makers in Southeast Asia**: Within 30 days, cut our Southeast Asia list prices about 3% on dosing and process pumps in Singapore, Jakarta and Ho Chi Minh City, and push distributors to match with rebates on existing accounts. Pair it with a service-centre visit plan for HCMC accounts. (`spearhead_market_comparison.csv#Price position against local competitors`, `dosing_pump_market_annual.csv#2024-0`, `events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: Within three months (Dec 2026 to Feb 2027), we tell Harbor Ridge we renew US service contracts only with a discount, and we hold Hazelwick (US-SEP-2608) and other unplaced US separator orders until price protection is confirmed in writing. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2603`)
- **Water utilities and food processors in Southeast Asia**: Buyers in Singapore, Indonesia and Vietnam hold their 2027 Vireon pump and separator orders for a local service test. We shortlist the regional pump maker with a Ho Chi Minh City service centre alongside Vireon, and ask Vireon to name local service staff and references per country before we commit. Hold runs Dec 2026 to Feb 2027. (`events_log.csv#2026-02-01-11`, `spearhead_budget.csv#Application engineering for local water utilities`, `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Market growth for dosing pumps`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duties at 15% on EU process equipment and pumps through Q1 2027. No new US tariff or deal announcement. Re-check the US trade bulletin at each 31-day cadence. (`decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `us_tariffs_end_probability_daily.csv#monthly`)
- **Vireon's sales organisation (sales director and regional teams)**: Within three months (Dec 2026 to Feb 2027), the regional sales teams shift selling time toward US deals: we run joint pursuits with Harbor Ridge on price-threatened separator bids and contact the four open customers. SEA stays staffed at current levels, with no new SEA hiring push in Q1. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#New-market accelerator`, `company_profile.csv#Spearhead market budget 2027`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations will (1) treat the Brno tripwire as crossed and formally revisit decision brno-assembly before 2026-12-07; (2) restore US separator assembly hours to at least 400/week by December through overtime and cross-training of remaining fitters; (3) prepare a Tampere fallback for US-SEP-2604 if hours stay under 400 into January. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `assumptions.csv#brno-hours`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `instrument_readings.csv#brno-assembly-hours-4`)

*World update:* Vireon's split budget (EUR 3.5M SEA, EUR 2.5M US defence) meets a US base that is shrinking and a Brno plant below its 400-hour tripwire. Harbor Ridge conditions its effort on the US commitment, while SEA customers and a local rival act within 30 days. Brno hours (376) and fitter attrition limit how far the US defence can deliver.
- Chain harbor_ridge -> us_customers -> sales_org: Harbor Ridge's price-protection condition is met by the EUR 2.5M, but US customers still tie renewals and holds to discounts. Sales effort shifts toward US renewals at list, a partial offset that cannot fully close the gap.
- Chain operations -> us_customers -> us_competitor: Brno hours below 400 threaten the 2027-01-15 ship date on US-SEP-2604, while US customers hold orders and Tallgrass offers 8-week lead times. Delivery slippage gives rivals an opening on lead time and volume.
- Chain sea_competitor -> sea_customers -> sales_org: The local SEA price cut and customer service-test holds compound with Vireon's shift of selling time to the US and flat SEA staffing. SEA volume is squeezed from three sides at once.
- Chain trade_policy -> us_competitor -> harbor_ridge: Holding 15% US duty keeps Vireon priced above local rivals, so price-driven losses continue. Harbor Ridge's joint pricing must absorb that gap.

*Surprise for next round:* A US-EU tariff deal is announced that cuts the duty on EU pumps and separators to 10%, moving the tariff instrument out of the 15% zone. (plausible because: Tariff-end probability sits at 27% and the instrument reads 15.1% against a holding threshold below 10%, so a bulletin move would reshape the US margin case.)

*Vireon responds:* Targeted price protection for the four open US separator accounts, keeping list price, with the spend split unchanged.. Change course if: The risk in this option shows up: Concession costs margin: 5% pricing gives 1.48M margin versus 0.86M at 15% on the same 11 orders. Benefit depends on Brno output.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge accepts the US EUR 2.5M defence and runs a dedicated push on the four at-risk separator accounts from Dec 2026 to Feb 2027, with joint quoting on price-lost deals. Our effort is conditional on written price protection for those four accounts. (`spearhead_market_comparison.csv#Lost deals with price as the reason`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices through Q1 2027 with no raise. From March 2027, every open US bid where Harbor Ridge competes gets an 8-week lead-time quote. Our sales lead calls the four open separator customers to present lead-time and service terms, and we target the same accounts Vireon is protecting on price. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Regional pump makers in Southeast Asia**: Hold the ~3% Singapore/Jakarta/HCMC list cut from month 0 and do not add rebates beyond existing accounts. Within 30 days, our HCMC service centre team meets Vireon-shortlisted buyers in Singapore, Indonesia and Vietnam with named local service staff and references, and targets Vireon's 2027 holds. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `dosing_pump_market_annual.csv#2024-0`)
- **Vireon's US customers (water utilities, food processors)**: Accept Vireon's price protection for the four open separator accounts once it is confirmed in writing (target early Jan 2027). Release the held Brindlemoor and Hazelwick orders on that basis. Keep the service-renewal discount ask in place for lapsed-discount accounts. (`us_separator_orders_open.csv#US-SEP-2603`, `us_separator_orders_open.csv#US-SEP-2608`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Jakarta and HCMC buying teams keep 2027 Vireon pump and separator orders on hold through Feb 2027. We shortlist the regional pump maker with the HCMC service centre alongside Vireon and require Vireon to name local service staff and references per country before committing. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Trade policy holds the US duty at the new 10% on EU pumps and separators from the US-EU deal, with no further cut or raise announced through Q1 2027. The bulletin is rechecked every 31 days. (`instruments.csv#tariff-rate`, `instruments.csv#tariffs-end-probability`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's sales organisation (sales director and regional teams)**: Regional sales teams shift selling time toward US deals in Dec 2026 to Feb 2027: joint pursuits with Harbor Ridge on price-threatened separator bids, and direct calls to the four open US separator customers. SEA stays at current staffing with no new hiring in Q1. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Distributor rebate`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations holds Brno US separator hours at or above 400/week from December by overtime and cross-training of remaining fitters, and formally revisits decision brno-assembly before 2026-12-07. If hours stay under 400 into January, Tampere prepares a fallback for US-SEP-2604. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `headcount_monthly.csv#Brno`, `assumptions.csv#brno-hours`, `us_separator_orders_open.csv#US-SEP-2604`)

*World update:* The split budget meets a shrinking US base, a Brno plant at 376 h/week below its 400 h tripwire, and a US duty now at 10% on EU pumps. Harbor Ridge conditions effort on written price protection. SEA buyers hold 2027 orders for a local HCMC service test.
- Chain vireon -> us_customers -> harbor_ridge -> us_competitor: Written price protection releases Hazelwick and Brindlemoor and unlocks Harbor Ridge's push. Tallgrass then targets the same four accounts with 8-week lead times from March, so the protected base is contested on lead time.
- Chain trade_policy -> harbor_ridge -> sales_org: The 10% duty narrows the price gap and strengthens the joint-quote case. The sales bonus (60% US) and the 1.5x North America accelerator then pull selling time toward US pursuits, amplifying US win-rate gains.
- Chain sea_competitor -> sea_customers -> sales_org: The HCMC service shortlist triggers SEA holds. Flat SEA quotas and no Q1 hiring leave no sales response, so held orders are less likely to convert back before February.
- Chain operations -> us_customers -> vireon: Brno hours of 376 with 10 fitters constrain shipments. Releasing held orders such as Hazelwick (810 planned hours) and US-SEP-2604 both depend on Brno capacity, and a Tampere fallback would delay ship dates.

*Surprise for next round:* Brno logs a fourth consecutive week under 400 h after a further fitter leaves in January, and Tampere must start the US-SEP-2604 fallback, risking its 2027-01-15 ship date. (plausible because: Hours fell from 406 to 372-376 with fitters down from 12 to 10 and five leavers in November; fitter attrition is ongoing.)

*Vireon responds:* Stay the course: keep the EUR 3.5M SEA / EUR 2.5M US split and price protection for the four open separator accounts.. Change course if: The risk in this option shows up: Brno at 376 h/week and 42.9% of US deals lost on price leave the US defence exposed.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge runs its dedicated Dec 2026 to Feb 2027 push on the four at-risk separator accounts, with joint quoting on price-lost bids. Effort stays conditional on Vireon's written price protection for those four accounts, and Harbor Ridge will not accept a surcharge that moves list price. (`harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices through Q1 2027 with no raise, quotes 8-week lead times on every open US bid where Harbor Ridge competes, and its sales lead keeps direct calls on the four open separator accounts Vireon is protecting on price, presenting lead-time and service terms. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Regional pump makers in Southeast Asia**: Hold the ~3% Singapore/Jakarta/HCMC list cut from month 0 with no new rebates beyond existing accounts. Within 30 days, our HCMC service-centre team meets the Vireon-shortlisted buyers in Singapore, Indonesia and Vietnam with named local service staff and references, and targets the accounts holding 2027 Vireon orders through Feb 2027. (`events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia new hires`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: Confirm acceptance of Vireon's price protection for the four open separator accounts in writing by early Jan 2027. Release held Brindlemoor (US-SEP-2603) and Hazelwick (US-SEP-2608) on that basis. Keep the service-renewal discount ask for lapsed-discount accounts. (`us_separator_orders_open.csv#US-SEP-2603`, `us_separator_orders_open.csv#US-SEP-2608`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Jakarta and HCMC buyers keep 2027 Vireon pump and separator orders on hold through Feb 2027 and extend the hold to March if Vireon has not named local service staff and references per country. We keep the regional pump maker with the HCMC service centre on the shortlist. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_budget.csv#Application engineering for local water utilities`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Trade policy holds the US duty at 10% on EU pumps and separators through Q1 2027, with no further cut or raise. The US trade bulletin is rechecked every 31 days, and no new tariff or deal is announced in the window. (`instruments.csv#tariff-rate`, `decisions.csv#spearhead-southeast-asia`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `us_tariffs_end_probability_daily.csv#monthly`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org keeps the Q1 2027 shift: regional teams run joint pursuits with Harbor Ridge on price-threatened US separator bids and call the four open accounts. No new SEA hiring; SEA effort stays at the -10 level already set. Bookings focus stays on US deals. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi) formally revisits decision brno-assembly before 2026-12-07, since weekly hours have stayed under 400 for four weeks. Brno restores US separator hours to at least 400/week by December through overtime and cross-training of the 10 remaining fitters. Tampere starts the fallback for US-SEP-2604 now, not only if hours stay under 400 into January. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `assumptions.csv#brno-hours`)

*World update:* Split budget is set: EUR 3.5M SEA, EUR 2.5M US defence. Brno is at 376 h/week with 10 fitters, below the 400 h tripwire. The US-EU duty sits at 10%. Four US separator accounts await written price protection. SEA buyers hold 2027 orders pending named local service staff.
- Chain operations -> harbor_ridge -> us_customers -> us_volume: Brno hours drive US delivery. Harbor Ridge's push and released Brindlemoor and Hazelwick orders need assembly capacity, so Brno hours cap the whole US defence.
- Chain sea_customers -> sea_competitor -> sea_volume: SEA buyers hold orders pending local service proof. The HCMC rival meets the same buyers with named staff, so held volume moves to the competitor.
- Chain sales_org -> sea_customers -> sea_volume: Sales shifts effort to the US and keeps SEA staffing flat. That leaves buyers without named service staff, extending the hold to March.
- Chain us_competitor -> harbor_ridge -> us_service_renewal_rate_pct: Tallgrass offers 8-week lead times and direct calls to the same four accounts Vireon protects on price. Renewals weaken as buyers gain alternatives.
- Chain trade_policy -> harbor_ridge -> us_win_rate_pct: Holding the 10% duty narrows the price gap with local makers. That supports joint quoting on price-lost bids.

*Vireon responds:* Stay the course: keep the EUR 3.5M SEA / EUR 2.5M US split and price protection for the four open separator accounts.. Change course if: The risk in this option shows up: Brno is at 376 h/week against the 400 h tripwire, and 42.9% of lost deals are on price. US defence may not deliver with 10 fitters.
