# Counterplay debrief: Hold: no spearhead market in 2027, the EUR 6M spearhead budget not spent

Run `cmp-hold-s8-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 8.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** Price is the top US loss reason: 89 of 235 joint losses. Lost-on-price share is about 43% monthly. The hold keeps the 12% pump surcharge, so the largest US loss driver is untouched.  
  Actors: us_competitor, us_customers, harbor_ridge. Data: `us_pipeline_deals.csv#summary`, `LEDGER:lost_on_price_share_pct_monthly`, `spearhead_market_comparison.csv#Lost deals with price as the reason`
- **F2 [weakness, high, round 2]** Price protection on the four named separator accounts cuts separator margin from 31% at 5% duty to 18% at 15%. Harbor Ridge still asks for protection on remaining open accounts.  
  Actors: harbor_ridge, operations, us_customers. Data: `us_separator_orders_open.csv`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`
- **F3 [weakness, high, round 2]** US service contracts lapse after discount requests: three by round 2, five by round 3. Customers refuse list-price renewals while the 12% surcharge is held.  
  Actors: us_customers, us_competitor. Data: `LEDGER:service_renewals`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`
- **F4 [interaction, high, round 3]** Hold and SEA cuts compound: SEA loses selling push and faces local tenders while the US is pressed on price and lead time. Vireon has no price or lead-time answer in either market.  
  Actors: sales_org, sea_customers, us_competitor. Data: `events_log.csv#2026-11-16-34`, `LEDGER:lost_on_price_share_pct_monthly`, `spearhead_market_comparison.csv#Lost deals with price as the reason`
- **F5 [weakness, high, round 1]** Harbor Ridge cut Vireon selling effort and moved two separator accounts to tender. Its price-protection demands have spread to remaining open accounts, and its commission on list value holds.  
  Actors: harbor_ridge, us_customers. Data: `events_log.csv#2026-10-22-26`, `company_profile.csv#Harbor Ridge commercial model`
- **F6 [opportunity, medium, round 1]** The spearhead budget is unspent and not redirected to Brno backfill or US price-protection options. The hold leaves a Brno capacity gap and US price exposure without a funded fix.  
  Actors: operations, harbor_ridge. Data: `company_profile.csv#Spearhead market budget 2027`, `meetings.csv#brno-capacity`, `decisions.csv#brno-assembly`
- **F7 [weakness, medium, round 1]** Brno US hours are below the 400/week tripwire, and two fitters leave in November. The recorded 410 reading is stale, yet the decision still reads holding. The December restoration relies on unproven reassignment.  
  Actors: operations. Data: `instrument_readings.csv#brno-assembly-hours-4`, `decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv`, `headcount_monthly.csv#Brno`, `LEDGER:brno`, `LEDGER:instrument_drift`
- **F8 [interaction, medium, round 1]** The sales bonus is weighted 60% on US bookings through Harbor Ridge and 40% on group bookings. SEA quotas are flat with no accelerator, so selling time moves away from SEA as rivals gain.  
  Actors: sales_org, sea_customers, harbor_ridge. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`
- **F9 [opportunity, medium, round 2]** Tariff-end probability fell from 31% to 27%. The US duty stays above the 10% revisit threshold, so the hold can stand, and the SEA agreement rate stays at 0%.  
  Actors: trade_policy. Data: `LEDGER:tariffs_end_probability_pct`, `instruments.csv#tariff-rate`, `tariff_schedule.csv#Singapore-6`
- **F10 [weakness, medium, round 3]** The SEA service gap is unaddressed: no Ho Chi Minh City service centre. A regional rival opened one, and the spearhead decision stays open while the US duty tripwire is armed.  
  Actors: sea_competitor, trade_policy. Data: `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-02-01-11`

## Decision points

- **Grant or refuse price protection on remaining open separator accounts** by Early December 2026, Harbor Ridge deadline, on signal: Harbor Ridge request on open accounts and further US separator tender losses
- **Backfill the two Brno fitters or move US separator assembly to Tampere** by Early December 2026 (Aino Niemi), on signal: Brno US assembly hours below 400/week from month 0
- **Whether to fund a spearhead market for 2027 or keep the hold** by Before the spearhead decision is finalised (proposed November 2026), on signal: US duty tripwire crossing, SEA service gap, and SEA tender losses
- **Whether to keep the 12% US pump surcharge through the hold window** by End of February 2027, hold review, on signal: Lost-on-price share staying in the 40-45% band and further service-contract lapses

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| Are Brno US separator assembly hours at or above 400/week? | brno_assembly_hours_weekly.csv and instrument_readings.csv#brno-assembly-hours-4 | At or above 400/week from month 0 | Below 400/week with backfill confirmed but not yet effective | Below 400/week with no backfill or Tampere move in place | Early December 2026 backfill decision |
| Is the effective US duty on EU dosing-pump imports below 10%? | instruments.csv#tariff-rate and LEDGER:tariffs_end_probability_pct | Below 10% | 10% to 15% | 15% or more | Tariff reaches 10% |
| Is lost-on-price share in US joint losses within the 40-45% band? | spearhead_market_comparison.csv#Lost deals with price as the reason and LEDGER:lost_on_price_share_pct_monthly | Below the 40-45% band | Within the 40-45% band | Above the 40-45% band | End of February 2027 hold review |

## How to strengthen the move

- Tie price protection to renewal terms so service contracts renew without lapsing
- Refresh the Brno instrument reading weekly and retire the stale 410 reading
- Set a dated Brno backfill milestone rather than relying on unproven reassignment
- Add an SEA accelerator or pair the 60% US bonus weighting with SEA quota protection
- Use the unspent spearhead budget to fund Brno backfill or a US price-protection option

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 384,560,521 | +0.00M | +0.00M |
| After round 1 | 380,427,779 | -4.13M | -4.13M |
| After round 2 | 379,659,086 | -0.77M | -4.90M |
| After round 3 | 379,173,813 | -0.49M | -5.39M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 1 | harbor_ridge | `hr_effort_index` | -1,953,297 |
| 1 | harbor_ridge | `us_volume_change_pct` | -638,806 |
| 1 | us_competitor | `us_win_rate_pct` | -970,707 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -215,645 |
| 1 | us_customers | `us_win_rate_pct` | -926,922 |
| 1 | sea_customers | `sea_volume_change_pct` | -400,601 |
| 1 | sales_org | `sales_effort_sea_index` | +0 |
| 1 | sales_org | `us_win_rate_pct` | +970,707 |
| 1 | operations | `brno_us_hours_week` | +2,527 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | us_competitor | `us_win_rate_pct` | -857,517 |
| 2 | sea_competitor | `sea_volume_change_pct` | -128,105 |
| 2 | sea_customers | `sea_volume_change_pct` | +0 |
| 2 | operations | `us_win_rate_pct` | +216,929 |
| 3 | us_competitor | `us_win_rate_pct` | -375,213 |
| 3 | sea_competitor | `sea_volume_change_pct` | -110,060 |
| 3 | sea_customers | `sea_volume_change_pct` | +0 |
| 3 | sales_org | `us_win_rate_pct` | +0 |
| 3 | operations | `brno_us_hours_week` | +0 |
| | **Total** | | **-5,386,708** |

By actor: harbor_ridge -2.59M; us_competitor -2.20M; us_customers -1.14M; sea_customers -0.40M; sea_competitor -0.24M; vireon +0.00M; operations +0.22M; sales_org +0.97M

Lever effects: 25 valid, 0 invalid (100.0% valid); control tried 0 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 2 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: `hr_effort_index` at [89.9, 110.1] (as US volume (hr_effort_index scales US volume 1:1): harbor_ridge_monthly.csv, 10.1 points).

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,387,455; Southeast Asia EUR 979,773.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge cuts its Vireon-specific selling effort to 85 (from 100) from December 2026 and moves effort to non-Vireon lines. It also sends Vireon a written price-protection request for the four named separator accounts and asks for a decision by early December 2026. (`harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass keeps list prices unchanged through Q1 2027 and sells its 8-week lead time directly against Vireon's EU-sourced US quotes. It targets accounts where price or lead time is the deciding factor, using its second US plant to offer short-notice delivery. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `decisions.csv#spearhead-southeast-asia`, `assumptions.csv#us-tariffs-stay-high`)
- **Regional pump makers in Southeast Asia**: Hold SEA list prices at par and keep current pricing. In Dec 2026 to Feb 2027, the Singapore-led distributor and service network should win back accounts in Ho Chi Minh City and Jakarta, starting with service-renewal visits and a local-reference push. (`events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Price position against local competitors`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: In Dec 2026 to Feb 2027, US purchasing will not renew expiring service contracts at list. We will require a discount or price protection first, and we will run competitive tenders for separator orders before awarding them to Vireon. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `company_profile.csv#Spearhead market budget 2027`)
- **Water utilities and food processors in Southeast Asia**: Over Dec 2026 to Feb 2027, we keep Vireon on the shortlist for existing SEA work but require Singapore-based service references and a local service commitment before awarding new dosing-pump tenders. We invite the regional pump maker with its Ho Chi Minh City service centre into new tenders and shift a minority share of new awards to it. (`spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `spearhead_budget.csv#Application engineering for local water utilities`, `events_log.csv#2026-02-01-11`, `company_profile.csv#Spearhead market budget 2027`, `company_profile.csv#Southeast Asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Trade policy holds the current US duty schedule (15% on EU process equipment and pumps) and makes no new tariff, procurement or local-content moves in the next three months. Southeast Asia's 0-5% agreement rates stay unchanged. (`spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `events_log.csv#2026-11-04-31`, `instruments.csv#tariff-rate`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's sales organisation (sales director and regional teams)**: Over Dec 2026 to Feb 2027, shift about 10% of Singapore, Jakarta and Ho Chi Minh City selling time toward US deals run through Harbor Ridge (pipeline reviews, joint bids), while keeping SEA quotas on standard commission. No spearhead market is named. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `company_profile.csv#Spearhead market budget 2027`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations holds the Brno US separator plan but restores US assembly hours to the 400/week tripwire by month 0 (Dec 2026), using Tampere and Brno staff reassignment. Aino Niemi reviews by early December whether to backfill the two fitters or move US separator assembly back to Tampere. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `meetings.csv#brno-capacity`, `company_profile.csv#Spearhead market budget 2027`)

*World update:* Hold takes effect: no 2027 spearhead market, EUR 6M unspent, US and SEA otherwise unchanged. US separator pricing stays at 12% surcharge. Harbor Ridge effort drops, customers push discounts, Tallgrass gains lead-time advantage, and Brno US hours sit below the 400 tripwire. SEA loses sales push and faces local rival tenders.
- Chain operations -> us_competitor -> us_customers: Brno hours at 376 with a fitter gap risk slower US separator delivery. Tallgrass sells its 8-week lead time against Vireon's EU-sourced quotes, and customers use tenders to press Vireon.
- Chain sales_org -> harbor_ridge -> sea_customers: The 1.5x accelerator is NA-only and the bonus is 60% US-weighted, so sales time moves from SEA to US. SEA pipeline slows while Harbor Ridge still cuts its own effort, so the US gain is partly offset.
- Chain harbor_ridge -> us_customers -> us_competitor: Harbor Ridge's price-protection request for four named accounts, plus customer discount demands, leaves Vireon's 12% surcharge exposed. Discounts and tenders favour a rival with shorter lead times.

*Surprise for next round:* Harbor Ridge escalates: four named accounts receive a formal price-protection decision deadline, and it moves two more Vireon separator accounts to tender. (plausible because: Harbor Ridge already requested a decision by early December and four of eleven open separator customers asked for price protection; discount lapses continue.)

*Vireon responds:* Option 2: grant price protection to the four named Harbor Ridge separator accounts by the early-December deadline, keep list prices and the 12% pump surcharge, and keep the hold.. Change course if: Change course if Brno US hours stay below 400/week in the December and January weeks after reassignment, or if lost-on-price share stays above 42.9% after the four accounts are protected; then consider option 3.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps its reduced Vireon effort at 85 from December 2026 and does not cut further. It accepts Vireon's price protection on the four named separator accounts and focuses its Vireon effort on those accounts. It moves effort to non-Vireon lines on the two accounts now in tender. (`company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `events_log.csv#2026-10-22-26`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds list prices through Q1 2027 and targets the two accounts Harbor Ridge moved to tender, plus other US deals where lead time or price decides. It leads with 8-week lead times and short-notice delivery from its second US plant. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: Singapore-led distributor and service team runs service-renewal visits and a local-reference push in Ho Chi Minh City and Jakarta from Dec 2026 to Feb 2027. We hold SEA list prices at par and bid for new dosing-pump tenders with our HCM service centre. (`events_log.csv#2026-02-01-11`, `events_log.csv#2025-11-12-10`, `spearhead_market_comparison.csv#Price position against local competitors`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: US purchasing accepts price protection for the four named Harbor Ridge separator accounts if Vireon confirms it by early December. We keep the two newly tendered separator accounts competitive. Service contracts still do not renew at list without a discount or price protection. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `company_profile.csv#Spearhead market budget 2027`)
- **Water utilities and food processors in Southeast Asia**: Procurement keeps Vireon on the shortlist for existing SEA work. For new dosing-pump tenders from Dec 2026 to Feb 2027, we require Singapore-based service references and a local service commitment. We invite the Ho Chi Minh City regional pump maker and shift a minority of new awards to it. (`decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`, `company_profile.csv#Southeast Asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Trade policy holds the current US duty schedule (15% on EU process equipment and pumps) and makes no new tariff, procurement or local-content moves in the next three months. Southeast Asia's 0-5% agreement rates stay unchanged. (`instruments.csv#tariff-rate`, `events_log.csv#2026-11-04-31`, `tariff_schedule.csv#Vietnam-7`, `tariff_schedule.csv#Singapore-6`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org keeps the Dec 2026 to Feb 2027 shift: about 10% of Singapore, Jakarta and Ho Chi Minh City selling time moves to US deals run through Harbor Ridge (weekly pipeline reviews, joint bids on the two accounts moved to tender). SEA quotas stay at standard commission. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#New-market accelerator`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Grant price protection to the four named Harbor Ridge separator accounts before the early-December deadline, keep list prices and the 12% pump surcharge, and keep the hold. Operations restores Brno US assembly to 400 hours/week by month 0 (Dec 2026) via Tampere and Brno reassignment. Aino Niemi decides by early December whether to backfill the two fitters or move US separator assembly to Tampere. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `events_log.csv#2026-09-25-21`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-11-16-34`, `spearhead_budget.csv#Total`)

*World update:* Hold takes effect: no 2027 spearhead market, EUR 6M unspent, US and SEA otherwise unchanged. Harbor Ridge stays at effort 85 and its price-protection demands spread. Tallgrass gains on lead time. Brno US hours sit at 376, below the 400 tripwire. SEA loses sales push and faces local rival tenders.
- Chain harbor_ridge -> operations -> us_customers -> us_competitor: Harbor Ridge's deadline forces price protection on four separators. Two more accounts move to tender, where Tallgrass targets them with lead-time offers, so US win rate falls.
- Chain trade_policy -> us_competitor -> us_win_rate: The unchanged 15% duty keeps EU-sourced US quotes at a cost disadvantage, which Tallgrass's local pricing and 8-week lead times exploit.
- Chain hold -> sea_customers -> sea_competitor -> sales_org: No spearhead removes the SEA accelerator. Customers demand Singapore service references and a rival with an HCM centre takes awards. Bonus weighting pulls sales time to US deals, compounding SEA loss.
- Chain us_customers -> us_service_renewals -> harbor_ridge: Discount-seeking renewals lapse, and Harbor Ridge's effort cut plus two tenders keep US volume under pressure.

*Surprise for next round:* Harbor Ridge asks for price protection on the remaining open separator accounts beyond the four, and moves a further separator account to tender in early December. (plausible because: Four of eleven open separator customers already asked, and Harbor Ridge is escalating its commission-protection demands.)

*Vireon responds:* Stay the course: four named price protections only, list and 12% pump surcharge held, hold kept, Brno restored to 400 hours/week by month 0.. Change course if: Brno US hours stay below 400 for the next two weeks after restoration, or tariff end probability (data 27%) moves sharply, or Harbor Ridge escalates beyond the named four accounts.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge holds Vireon selling effort at 85 from December 2026 and does not cut further. It keeps its effort on the four price-protected separator accounts, where list-based commission is secure, and moves effort to non-Vireon lines on the two tendered accounts. It makes no further commitment on the remaining open separator accounts until Vireon responds on price protection. (`company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices through Q1 2027 and targets the two Harbor Ridge tender accounts and other US deals where lead time decides. It leads with 8-week lead times and short-notice delivery from its second US plant. No price cut. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Regional pump makers in Southeast Asia**: Singapore-led distributor and service team runs service-renewal visits and a local-reference push in Ho Chi Minh City and Jakarta from Dec 2026 to Feb 2027. We hold SEA list prices at par and bid for new dosing-pump tenders with our HCM service centre, offering a minority share of new awards to the local service commitment. (`events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`, `incentive_plan_2027.csv#Southeast Asia quotas`, `spearhead_market_comparison.csv#Price position against local competitors`)
- **Vireon's US customers (water utilities, food processors)**: US purchasing holds its current position through Feb 2027. We will not renew expiring service contracts at list without a discount or price protection. We keep separator orders in competitive tenders before awarding to Vireon. We will ask Harbor Ridge and Vireon for price protection on the remaining open separator accounts, but will not add new volume moves beyond the lever effects already set. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `company_profile.csv#Spearhead market budget 2027`)
- **Water utilities and food processors in Southeast Asia**: Keep Vireon on the shortlist for existing SEA work. For new dosing-pump tenders from Dec 2026 to Feb 2027, require Singapore-based service references and a local service commitment, and shift a minority of new awards to the Ho Chi Minh City regional pump maker. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `events_log.csv#2026-11-16-34`)
- **Trade policy and regulators (US, EU, ASEAN)**: Trade policy holds the current US duty schedule (15% on EU process equipment and pumps) and makes no new tariff, procurement or local-content moves for the next three months. Southeast Asia's 0-5% agreement rates stay unchanged. The US trade bulletin is re-read every 31 days. (`spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Vietnam-7`, `tariff_schedule.csv#Singapore-6`, `events_log.csv#2026-11-04-31`, `events_log.csv#2026-11-15-33`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org keeps the Dec 2026 to Feb 2027 shift of about 10% of Singapore, Jakarta and Ho Chi Minh City selling time into US deals run through Harbor Ridge. We add joint bids on the two accounts moved to tender and run weekly pipeline reviews. SEA quotas stay at standard commission, and no extra SEA selling effort is added. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Distributor rebate`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Hold price protection at the four named Harbor Ridge separator accounts and decline the extra requests on remaining open accounts for now. Aino Niemi backfills the two Brno fitters by early December rather than moving US separator assembly to Tampere, keeping Brno US hours at or above 400/week from month 0. Keep the hold and the 12% pump surcharge. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `spearhead_budget.csv#Total`)

*World update:* Hold stands: no 2027 spearhead, EUR 6M unspent, US and SEA otherwise unchanged. Harbor Ridge holds effort at 85. Tallgrass gains on lead time. Brno US hours read 376 against the 400 tripwire. SEA loses selling push to local tenders. Five lapsed US service contracts.
- Chain sales_org -> sea_customers -> sea_competitor: Sales org moves about 10% of SEA selling time to US deals, while SEA quotas carry no accelerator. SEA customers then shift a minority of new awards to the HCM maker, which bids with its local service centre.
- Chain harbor_ridge -> us_competitor -> us_customers: Harbor Ridge holds effort at 85 and moves tendered accounts to non-Vireon lines. Tallgrass targets those tenders on 8-week lead times. US customers push discounts and tenders, so price protection pressure widens.
- Chain us_customers -> harbor_ridge -> operations: Price-protection demands on the remaining open separators keep spreading. Vireon declines extra protection, so Harbor Ridge makes no commitment and Brno hours stay under the 400 tripwire.
- Chain sales_org -> harbor_ridge -> us_competitor: Joint bids on the two tendered accounts add support against Tallgrass, partly offsetting Harbor Ridge's reduced effort.

*Vireon responds:* Stay the course: four price protections only, list and 12% pump surcharge held, hold kept, Brno backfill decision by early December.. Change course if: If Brno US hours stay below 400 after the early-December backfill decision, or Harbor Ridge moves more accounts to tender, reopen price protection.
