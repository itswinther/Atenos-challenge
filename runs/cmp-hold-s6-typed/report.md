# Proven Play debrief: Hold: no spearhead market in 2027, the EUR 6M spearhead budget not spent

Run `cmp-hold-s6-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 6.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 2]** Harbor Ridge cut Vireon effort to index 85 (-15 points) and is asking for a written rebate. Sales director's bonus is 60% weighted on Harbor Ridge US bookings, so the push targets a channel that is cutting effort.  
  Actors: harbor_ridge, sales_org. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `events_log.csv#2026-10-22-26`
- **F2 [weakness, high, round 2]** Two US service contracts lapsed after discount requests (SC-US-001, SC-US-036). The cut to a 5% surcharge gives partial relief only, and renewals still wait on a written discount.  
  Actors: us_customers, harbor_ridge. Data: `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `events_log.csv#2026-10-22-26`
- **F3 [weakness, high, round 1]** Price is the top loss reason in the joint US pipeline, and the 12% surcharge is Vireon's main US weakness. Losses are 89 of 235 on price.  
  Actors: us_customers, us_competitor. Data: `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Price position against local competitors`
- **F4 [interaction, high, round 1]** Price protection for four separator accounts is a direct margin decision: moving from 5% to 15% pricing cuts separator margin on open orders by a material amount.  
  Actors: harbor_ridge, us_customers. Data: `us_separator_orders_open.csv`, `events_log.csv#2026-10-22-26`
- **F5 [weakness, high, round 1]** The hold leaves SEA without expansion while a rival with a Ho Chi Minh City service centre wins tenders and locks key distributors for three years. SEA growth is 8-11% a year and Vireon has no written service-response offer.  
  Actors: sea_customers, sea_competitor, sales_org. Data: `spearhead_market_comparison.csv#Market growth for dosing pumps`, `events_log.csv#2026-02-01-11`, `events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`
- **F6 [weakness, high, round 1]** Brno US hours are at 376 a week, below the 400 tripwire, and two fitters leave in November. The hold was set on a stale 410 reading, so US separator volume cannot grow until the capacity review reports.  
  Actors: operations, us_customers. Data: `decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`
- **F7 [interaction, medium, round 2]** Tallgrass holds an 8-week lead time and offers lead-time terms on the open Harbor Ridge pipeline. Lead time caused 39 losses, and surcharge relief does not address these.  
  Actors: us_competitor, us_customers. Data: `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`
- **F8 [interaction, medium, round 2]** Harbor Ridge's 3% rebate request is not met by the incentive plan, which pays nothing while US volume growth stays negative in recent months.  
  Actors: harbor_ridge. Data: `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`
- **F9 [opportunity, medium, round 2]** A written HCMC service-response commitment is the buyer condition for new SEA orders. Offering it could reopen tenders without a spearhead spend, and the unspent budget could fund it.  
  Actors: sea_customers, sea_competitor. Data: `events_log.csv#2026-11-16-34`, `company_profile.csv#Southeast Asia`
- **F10 [opportunity, medium, round 1]** The spearhead decision is reversible and its tripwire (duty below 5%) is armed at a 15.1% duty. Tariff-end probability is 29%, so the US option stays open.  
  Actors: trade_policy. Data: `decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `events_log.csv#2026-11-04-31`
- **F11 [interaction, low, round 2]** SEA customer and SEA competitor effects both act on SEA volume from March, so they overlap and may double-count the SEA loss.  
  Actors: sea_customers, sea_competitor. Data: `events_log.csv#2026-02-01-11`

## Decision points

- **Whether to restore Harbor Ridge effort by offering a written rebate or discount that offsets the remaining 5% surcharge.** by Before December US separator orders are committed, on signal: Harbor Ridge effort still at index 85 and Harbor Ridge's written rebate request unanswered
- **Whether to release Brno US separator orders, add hours, or accept the current 376 level.** by Before any December US separator order is committed, on signal: Brno capacity review quantifies hours options against the 400 tripwire
- **Whether to offer a further surcharge cut or price protection to US accounts.** by End of February 2027, on signal: Further US service contracts lapse after discount requests, or price-driven losses stay high
- **Whether to fund written HCMC service-response commitments and reopen SEA tenders, and whether to keep the EUR 6M unspent.** by Before the March 2027 SEA tender shortlists, on signal: SEA buyers require written service-response commitments before any new order
- **Whether to revisit the 2027 spearhead choice (SEA or US).** by When the US duty tripwire is reached, on signal: US duty falls below 10% or below 5%

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| Has the US duty on EU process equipment fallen far enough to revisit the spearhead? | The US trade bulletin (instruments.csv#tariff-rate) | below 10 percent | 10 to 15 percent | 15 percent or more | Tariff reaches 10 percent |
| Is Brno US separator assembly hours back at the tripwire level? | Brno weekly assembly hours (brno_assembly_hours_weekly.csv) | at or above 400 a week | below 400 (current 376) with capacity review under way | below 400 with no capacity review decision | Brno hours fall below 400 a week |
| Is Harbor Ridge effort being restored? | Harbor Ridge effort index (events_log.csv#2026-10-22-26) | restored after a written rebate or discount | held at index 85 | cut further | Harbor Ridge receives a written rebate or discount offset |
| Is price still the main reason for lost US deals? | LEDGER:lost_on_price_share_pct_monthly | below 30 percent | 30 to 40 percent | 40 percent or more | Monthly lost-on-price share reading exceeds 30 percent |

## How to strengthen the move

- Fix the Brno instrument reading before the hold is reviewed, since the 410 reading is stale against 376.
- Answer Harbor Ridge's rebate request in writing with a clear condition on effort restoration.
- Offer written HCMC service-response commitments to SEA buyers, since this is their stated condition for new orders.
- Address lead time as well as price in US deals, since lead time drives a share of losses.
- Align the sales director's bonus with group and SEA bookings, not only Harbor Ridge US bookings.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 384,560,521 | +0.00M | +0.00M |
| After round 1 | 382,224,261 | -2.34M | -2.34M |
| After round 2 | 379,062,115 | -3.16M | -5.50M |
| After round 3 | 379,172,175 | +0.11M | -5.39M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 1 | us_competitor | `us_win_rate_pct` | -919,728 |
| 1 | sea_competitor | `sea_volume_change_pct` | -291,680 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -215,645 |
| 1 | us_customers | `us_volume_change_pct` | -354,816 |
| 1 | sea_customers | `sea_volume_change_pct` | -554,391 |
| 1 | sales_org | `sales_effort_sea_index` | +0 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | harbor_ridge | `hr_effort_index` | -1,805,705 |
| 2 | us_competitor | `us_win_rate_pct` | +0 |
| 2 | sea_competitor | `sea_volume_change_pct` | -256,210 |
| 2 | us_customers | `us_service_renewal_rate_pct` | -99,628 |
| 2 | sea_customers | `sea_volume_change_pct` | -512,421 |
| 2 | vireon | `us_pump_surcharge_pct` | -488,182 |
| 3 | sea_competitor | `sea_volume_change_pct` | +110,060 |
| 3 | sea_customers | `sea_volume_change_pct` | +0 |
| | **Total** | | **-5,388,347** |

By actor: harbor_ridge -1.81M; sea_customers -1.07M; us_competitor -0.92M; us_customers -0.67M; vireon -0.49M; sea_competitor -0.44M; sales_org +0.00M

Lever effects: 20 valid, 0 invalid (100.0% valid); control tried 1 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 2 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: `hr_effort_index` at [89.9, 110.1] (as US volume (hr_effort_index scales US volume 1:1): harbor_ridge_monthly.csv, 10.1 points).

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,416,797; Southeast Asia EUR 939,336.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge asks Vireon to grant price protection to the four separator accounts that requested it (Juniper Reach Poultry Processing, Brindlemoor Regional Water Utility, Juniper Reach Wastewater Commission, Rushholt Produce Packers) before year-end. Harbor Ridge keeps selling effort at current levels and keeps working the open separator pipeline. (`harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `company_profile.csv#Harbor Ridge commercial model`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds its US list prices and 8-week lead time through Q1 2027. Sales targets US utility and food-processor accounts where Vireon's 12% pump surcharge and 15% duty-driven gap are most visible, with a focus on Harbor Ridge-sourced deals. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-03-01-12`, `decisions.csv#spearhead-southeast-asia`)
- **Regional pump makers in Southeast Asia**: Hold SEA prices at par and keep the Singapore, Jakarta and Ho Chi Minh City teams on existing accounts. Lock multi-year service and renewal terms with key SEA distributors and end-users in Dec 2026 to Feb 2027, before Vireon's SEA push (now paused) could resume. (`events_log.csv#2026-02-01-11`, `events_log.csv#2026-11-16-34`, `incentive_plan_2027.csv#Southeast Asia quotas`, `spearhead_market_comparison.csv#Price position against local competitors`)
- **Vireon's US customers (water utilities, food processors)**: Over Dec 2026 to Feb 2027, US accounts (purchasing and operations) hold service renewals at list and delay new separator orders until Vireon grants price protection or a discount on the 12% US pump surcharge. Renewals proceed only with a written discount. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `company_profile.csv#Spearhead market budget 2027`)
- **Water utilities and food processors in Southeast Asia**: Over Dec 2026 to Feb 2027, I keep existing Vireon contracts but move new dosing-pump and separator tenders to shortlists that include a regional supplier with a Ho Chi Minh City service centre. I require written local service-response commitments from Vireon before any new order. (`events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`, `spearhead_budget.csv#Application engineering for local water utilities`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold current settings. No change to US duties on EU process equipment or pumps (15%) and no new trade announcement in the next three months. Southeast Asia stays under the existing 0% trade-agreement tariffs for Singapore and Vietnam. (`instruments.csv#tariff-rate`, `events_log.csv#2026-11-04-31`, `events_log.csv#2026-11-15-33`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's sales organisation (sales director and regional teams)**: From December to February, the SEA teams move prospecting time to maintenance accounts, and the sales director shifts pipeline reviews toward US pump and separator deals through Harbor Ridge. (`incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `decisions.csv#spearhead-southeast-asia`, `company_profile.csv#Spearhead market budget 2027`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Hold the EUR 6M spearhead budget and keep the Brno US separator plan running for now. Flag the tripwire breach (376 hours/week vs. 400 threshold) to Aino Niemi and schedule a Brno capacity review before December orders are committed. No lever change until the review quantifies options. (`company_profile.csv#Spearhead market budget 2027`, `decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`)

*World update:* Vireon holds: no SEA spearhead, EUR 6M unspent, US pump surcharge and Brno plan unchanged. SEA effort drops and SEA customers shift to a rival with an HCMC service centre. US accounts hold renewals and orders pending price relief. Brno hours sit below the 400 tripwire.
- Chain operations -> sales_org -> us_customers -> harbor_ridge: Holding the US surcharge pushes accounts to hold renewals and orders. Sales shifts selling time to US deals via Harbor Ridge, which raises the pressure for price protection. Harbor Ridge then presses Vireon for relief on the four accounts.
- Chain operations -> sales_org -> us_customers: More US selling pushes order volume toward Brno, which is already below the 400-hour tripwire. Delivery slippage could then add to the account pressure.
- Chain sea_competitor -> sea_customers -> sales_org: Vireon's SEA pause leaves a gap that competitors lock in through renewals. SEA customers move new tenders to a shortlist with a local service centre, while sales effort falls because SEA quotas carry no accelerator.
- Chain us_competitor -> us_customers: Tallgrass's 8-week lead time and price advantage keep US price-driven losses high. That raises the value to accounts of Vireon's surcharge relief, reinforcing the hold-out.

*Surprise for next round:* Juniper Reach accounts cancel open separator orders in December while Tallgrass offers a lead-time deal on Harbor Ridge's US pipeline, cutting Brno's US orders. (plausible because: Four accounts already asked for price protection, and Tallgrass targets Harbor Ridge-sourced deals. Brno hours are already 376, below the tripwire.)

*Vireon responds:* Grant price protection to the four requesting separator accounts before year-end, keeping list prices and the 12% pump surcharge.. Change course if: Brno hours recover to 400 or above for two consecutive weeks, or more than four accounts request protection, or tariffs-end probability passes 40%.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge cuts selling effort on Vireon pump and separator deals by 15 points (to index 85) from December to February. It redirects that time to its other manufacturer lines and keeps working the four price-protected separator accounts. It also asks Vireon in writing for a rebate or discount to offset the 12% pump surcharge. (`harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `events_log.csv#2026-10-22-26`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass keeps US list prices and its 8-week lead time through Q1 2027 (Dec 2026 to Feb 2027). Sales targets Harbor Ridge-sourced US utility and food-processor deals where Vireon's 12% pump surcharge and 15% duty gap are most visible, and offers lead-time terms on the open Harbor Ridge pipeline. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Regional pump makers in Southeast Asia**: Dec 2026 to Feb 2027: hold SEA prices at par, lock multi-year service and renewal terms with key SEA distributors and end-users, and keep the Singapore, Jakarta and HCMC teams on existing accounts. Add an HCMC service-response commitment to every renewal offer. (`events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-16-34`, `spearhead_market_comparison.csv#Price position against local competitors`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: Hold US service renewals at list and keep new separator orders on hold from Dec 2026 to Feb 2027. Renewals proceed only with a written discount on the 12% pump surcharge. Price protection for four accounts is not enough, so I keep pressing for pump-surcharge relief. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `events_log.csv#2026-11-16-34`)
- **Water utilities and food processors in Southeast Asia**: From March to May 2027, I keep existing Vireon contracts but move new dosing-pump and separator tenders to shortlists that include the regional supplier with an HCMC service centre. I place no new Vireon orders until Vireon gives written local service-response commitments. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Market growth for dosing pumps`, `company_profile.csv#Southeast Asia`, `events_log.csv#2026-11-16-34`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold current trade settings through February 2027: keep the US duty on EU process equipment and pumps at 15%, make no new trade announcement, and keep Singapore and Vietnam at 0% under trade agreements. (`tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `events_log.csv#2026-11-04-31`, `events_log.csv#2026-11-15-33`, `instruments.csv#tariff-rate`)
- **Vireon's sales organisation (sales director and regional teams)**: From December to February, I move prospecting time from Southeast Asia to US pump and separator deals routed through Harbor Ridge, and I keep SEA on existing accounts only. I will not open new SEA prospecting while the spearhead is held. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Hold Brno US separator plan for now. Flag the 376 hours/week vs 400 tripwire breach to Aino Niemi, and run the Brno capacity review before any December US separator orders are committed. No hours change until the review quantifies options. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `meetings.csv#brno-capacity`, `company_profile.csv#Spearhead market budget 2027`)

*World update:* Vireon holds: no SEA spearhead, EUR 6M unspent, 12% US pump surcharge and Brno plan unchanged. Harbor Ridge cuts effort 15 points. US customers hold renewals and orders for surcharge relief. SEA tenders shift to an HCMC-service rival. Brno hours sit at 376, below the 400 tripwire.
- Chain vireon -> harbor_ridge -> sales_org -> us_customers: Vireon's hold keeps the 12% surcharge, so Harbor Ridge cuts effort. The sales director's bonus is 60% tied to Harbor Ridge bookings, so the shift of effort into that channel meets less distributor activity. US customers hold orders until relief arrives.
- Chain us_competitor -> harbor_ridge -> us_customers: Tallgrass's 8-week lead time and held list prices hit Harbor Ridge deals. Juniper Reach-type cancellations compound this, and Harbor Ridge asks for a rebate to offset the surcharge.
- Chain sea_competitor -> sea_customers -> sales_org: The rival's locked renewals and HCMC service centre push SEA customers to shortlist it. SEA prospecting is already dropped because SEA quotas carry no accelerator, so Vireon has no counter-move in SEA.
- Chain us_customers -> operations: Held US separator orders keep Brno volume low, yet Brno hours already sit below 400 with two fitters leaving. The Brno review is still needed before December orders are committed.

*Surprise for next round:* A rival wins a multi-year SEA distributor renewal, locking Vireon out of its key SEA regional distributors for three years. (plausible because: The rival is already locking multi-year terms with SEA distributors and end-users from Dec 2026, and SEA customers are moving tenders to its HCMC service centre.)

*Vireon responds:* Cut the US pump surcharge from 12% to 5% for the US pump list, keep separator list prices and the Brno plan, and keep the EUR 6M unspent.. Change course if: If the Brno capacity review confirms headroom and US separator orders recover above the 400-hour tripwire, or if tariffs end (tariffs-end-probability falls toward zero), restore the surcharge and consider the US spend option.

### Round 3
- **Harbor Ridge (US distributor)**: Hold Harbor Ridge selling effort at index 85 (the -15 cut already in place) from Dec 2026 to Feb 2027. Keep working the four price-protected separator accounts. Restore effort only after Vireon gives a written rebate or discount offsetting the remaining 5% pump surcharge. (`harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices and the 8-week lead time through Q1 2027. It does not match Vireon's pump surcharge cut to 5%. Sales focuses on Harbor Ridge-sourced utility and food-processor deals, offering lead-time terms on the open Harbor Ridge pipeline from December. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Regional pump makers in Southeast Asia**: Dec 2026 to Feb 2027: hold SEA prices at par, lock multi-year service and renewal terms with key SEA distributors and end-users, and add a written HCMC service-response commitment to every renewal and tender offer. Keep Singapore, Jakarta and HCMC teams on existing accounts. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-16-34`)
- **Vireon's US customers (water utilities, food processors)**: Accept the cut to a 5% US pump surcharge as partial relief. Renew service contracts only with a written discount covering the remaining 5%, and keep new US separator orders on hold until the Brno capacity review and a price-protection decision are in. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`)
- **Water utilities and food processors in Southeast Asia**: From December 2026, I place no new Vireon dosing-pump or separator orders. I keep existing contracts running. From March 2027, new tenders go to shortlists that include the regional supplier with an HCMC service centre, and I require written local service-response commitments from Vireon before any new order. (`events_log.csv#2026-02-01-11`, `events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`, `company_profile.csv#Southeast Asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold current trade settings through February 2027: keep the US duty on EU process equipment and pumps at 15%, make no new trade announcement, and keep Singapore and Vietnam at 0% under trade agreements. (`events_log.csv#2026-11-04-31`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org holds SEA effort at index 85 on existing Singapore, Jakarta and HCMC accounts only, with no new SEA prospecting. Prospecting time shifts to US pump and separator deals routed through Harbor Ridge, and the sales director's pipeline reviews focus on Harbor Ridge-sourced US bookings. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations holds Brno US separator hours at 376/week and does not change the hours lever. Before any December US separator order is committed, Aino Niemi and Oskari Laine complete the Brno capacity review, quantifying hours options against the 400 tripwire. Tampere stays on European orders. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `meetings.csv#brno-capacity`)

*World update:* Vireon holds the SEA spearhead, EUR 6M unspent, and Brno at 376 hours. It cuts the US pump surcharge to 5%. Harbor Ridge stays at index 85, and US renewals and new orders wait on a written discount. SEA tenders keep moving to the HCMC-centre rival.
- Chain us_competitor -> harbor_ridge -> us_customers: The 5% surcharge narrows the price gap, but Tallgrass keeps its 8-week lead time. Harbor Ridge holds effort at 85 until a written rebate arrives, and US customers hold renewals and orders until a written discount arrives.
- Chain harbor_ridge -> sales_org -> us_customers: The sales director's 60% US bonus pushes effort through Harbor Ridge, but Harbor Ridge cut effort. Brno's review gates orders, so US pushes may not convert into bookings.
- Chain spearhead_hold -> sea_customers -> sea_competitor -> sales_org: Holding the spearhead keeps SEA effort on existing accounts with no accelerator. SEA tenders move to the HCMC-centre rival, and the rival locks renewals, compounding the loss.

*Vireon responds:* Stay the course: hold surcharge at 5%, separator list prices, Brno at 376 hours, and EUR 6M unspent until the Brno review reports.. Change course if: Change course if the Brno capacity review shows hours cannot reach 400 for December orders, or if tariff end probability rises clearly above 27%, or if Harbor Ridge effort falls further.
