# Proven Play debrief: Split the 2027 spearhead budget: EUR 3.5M Southeast Asia, EUR 2.5M defending the US

Run `cmp-split-s7-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 7.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** Brno assembly sits at 376 h a week against the 400 h floor, with 10 fitters. The split moves selling to US deals but does not fix capacity, so Brindlemoor and Juniper Reach are exposed.  
  Actors: operations, sales_org. Data: `brno_assembly_hours_weekly.csv#since-2026-09`, `assumptions.csv#brno-hours`, `us_separator_orders_open.csv#US-SEP-2603`, `us_separator_orders_open.csv#US-SEP-2604`
- **F2 [weakness, high, round 2]** Brindlemoor has slipped and invoked price protection, and Juniper Reach has slipped past its planned ship date. Brno overtime was diverted to Brindlemoor recovery, so the US order book is now at risk.  
  Actors: operations, us_customers, harbor_ridge. Data: `us_separator_orders_open.csv#US-SEP-2603`, `us_separator_orders_open.csv#US-SEP-2604`, `brno_assembly_hours_weekly.csv#since-2026-09`
- **F3 [interaction, high, round 1]** Price protection comes straight out of margin. Across the 11 open separator orders, margin falls sharply when duty moves from 5% to 15%, and any concession widens that gap.  
  Actors: us_customers, harbor_ridge. Data: `us_separator_orders_open.csv#US-SEP-2603`, `us_separator_orders_open.csv#US-SEP-2604`, `us_separator_orders_open.csv#US-SEP-2608`, `LEDGER:us_separators_at_5pct`, `LEDGER:us_separators_at_15pct`
- **F4 [weakness, high, round 2]** Hazelwick is unprotected and scheduled for late February. If Brno is below 400 h by 2027-01-31, it goes to a competitive re-bid, where Tallgrass offers 8-week lead times and holds list.  
  Actors: us_customers, us_competitor. Data: `us_separator_orders_open.csv#US-SEP-2608`, `events_log.csv#2026-05-14-13`
- **F5 [weakness, high, round 1]** The Brno tripwire is stale. The decision record still reads Armed on the 410 h reading from 2026-10-19, while weekly data shows 376 h, so leadership is not seeing the trigger.  
  Actors: operations. Data: `decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `brno_assembly_hours_weekly.csv#since-2026-09`
- **F6 [opportunity, high, round 2]** Restoring Brno to the 400 h floor protects Juniper Reach and Hazelwick. It also lets Vireon grant price protection on more accounts without changing the defence budget.  
  Actors: operations, harbor_ridge. Data: `us_separator_orders_open.csv#US-SEP-2604`, `brno_assembly_hours_weekly.csv#since-2026-09`, `assumptions.csv#brno-hours`
- **F7 [weakness, medium, round 1]** Vireon's SEA spend arrives after the rival's Ho Chi Minh City service centre and distributor lock-in. SEA buyers need service proof before shortlisting, and SEA effort is being cut.  
  Actors: sea_competitor, sea_customers, sales_org. Data: `events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia new hires`
- **F8 [interaction, medium, round 1]** Tallgrass targets the same US accounts with 8-week lead times and holds list price. Harbor Ridge earns commission on list value, so its incentive favours list closes and the net gain from joint selling is smaller than assumed.  
  Actors: harbor_ridge, us_competitor. Data: `events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `company_profile.csv#Harbor Ridge commercial model`
- **F9 [weakness, medium, round 2]** SEA awards are gated on a named service commitment and local references, but SEA quotas carry no new-market accelerator and pipeline pushes stop. The engineering and distributor spend must land before February to avoid losing tenders.  
  Actors: sea_customers, sales_org, sea_competitor. Data: `spearhead_budget.csv#Application engineering for local water utilities`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-02-01-11`
- **F10 [weakness, medium, round 2]** Two US service contracts lapsed after discount requests. Holding list on renewals risks losing recurring service revenue, so the renewal trade needs a deliberate design.  
  Actors: us_customers, sales_org. Data: `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `LEDGER:service_renewals`
- **F11 [opportunity, medium, round 1]** SEA price is at par and Singapore and Vietnam EU-made pump and separator tariffs are 0%. This cost position is a real advantage to use in tenders.  
  Actors: sea_customers, trade_policy. Data: `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Price position against local competitors`
- **F12 [opportunity, medium, round 3]** Price is the leading US loss reason and the monthly price-lost review gives a targeting list for defence spend. Baselines differ between cumulative and monthly views, so confirm them before sizing the US leg.  
  Actors: harbor_ridge, sales_org. Data: `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `LEDGER:lost_on_price_share_pct_monthly`

## Decision points

- **Restore Brno to 400 h/week before any further price protection; hold the Juniper, Brindlemoor recovery and backfill sequence.** by 2027-01-31, on signal: Weekly Brno assembly hours for US orders against the 400 h floor, using the corrected 376 h reading.
- **Re-bid Hazelwick with Tallgrass or keep it on list.** by 2027-01-31, on signal: Brno below 400 h/week on 2027-01-31 triggers the competitive re-bid.
- **Grant price protection on the held accounts (Hazelwick and the three held requests).** by 2027-02, on signal: Brno confirmed at 400 h/week, with ship dates confirmed by operations.
- **Fund SEA service and reference commitments before tenders close, or reallocate the SEA leg.** by 2027-02, on signal: Written named service commitment and local references requested by Singapore, Indonesia and Vietnam procurement.
- **Correct the Brno tripwire reading in the decision record.** by Now, on signal: Decision record shows 376 h, not the stale 410 h reading.

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| Is Brno assembly for US separator orders at or above 400 h a week? | brno_assembly_hours_weekly.csv | At or above 400 h/week for consecutive weeks. | Below 400 h/week but rising week on week. | Below 400 h/week at the 2027-01-31 check. | Below 400 h/week on 2027-01-31, which opens the Hazelwick re-bid and pauses price protection. |
| Probability that US tariffs on EU goods end within 12 months | instruments.csv#tariffs-end-probability | Below 40 percent. | 40 to 70 percent. | 70 percent or more. | Above 70 percent (proposal). |
| What tariff does the US charge on EU process equipment? | instruments.csv#tariff-rate | Below 10 percent. | 10 to 15 percent. | 15 percent or more. | Tariff reaches 10 percent. |

## How to strengthen the move

- Fix Brno first: overtime on Juniper Reach, then the Brindlemoor recovery slot, then backfill hiring for the leavers, with weekly reporting to leadership.
- Correct the Brno tripwire reading to 376 h so the governance trigger is live.
- Trade price protection for multi-year service terms rather than price cuts. Assumption: customers accept the trade.
- Quote ship dates only where Brno confirms capacity, so price protection is not granted on dates the plant cannot meet.
- Use the 0% Singapore and Vietnam tariffs and at-par price in SEA tenders, and commit the service spend before February.
- Use the monthly price-lost review to target defence spend on the accounts where price is the stated loss reason.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 383,679,517 | -0.88M | -0.88M |
| After round 1 | 384,708,880 | +1.03M | +0.15M |
| After round 2 | 382,953,006 | -1.76M | -1.61M |
| After round 3 | 382,615,632 | -0.34M | -1.94M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +501,650 |
| 0 | vireon_move | `us_spend_eur_m` | -1,382,654 |
| 1 | harbor_ridge | `hr_effort_index` | +1,880,280 |
| 1 | harbor_ridge | `us_win_rate_pct` | +895,046 |
| 1 | us_competitor | `us_win_rate_pct` | -935,593 |
| 1 | sea_competitor | `sea_volume_change_pct` | -335,783 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -431,290 |
| 1 | sea_customers | `sea_volume_change_pct` | +323,030 |
| 1 | sales_org | `sales_effort_sea_index` | -600,171 |
| 1 | operations | `brno_us_hours_week` | +233,843 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | us_competitor | `us_win_rate_pct` | -853,380 |
| 2 | sea_competitor | `sea_volume_change_pct` | -323,847 |
| 2 | us_customers | `us_win_rate_pct` | -1,310,380 |
| 2 | sales_org | `us_win_rate_pct` | +665,314 |
| 2 | sales_org | `us_service_renewal_rate_pct` | +66,419 |
| 2 | operations | `brno_us_hours_week` | +0 |
| 3 | us_competitor | `us_win_rate_pct` | +0 |
| 3 | sea_competitor | `sea_volume_change_pct` | -142,897 |
| 3 | us_customers | `us_volume_change_pct` | -127,816 |
| 3 | sea_customers | `sea_volume_change_pct` | -185,322 |
| 3 | sales_org | `us_win_rate_pct` | +181,387 |
| 3 | operations | `brno_us_hours_week` | -62,724 |
| | **Total** | | **-1,944,889** |

By actor: us_customers -1.87M; us_competitor -1.79M; vireon_move -0.88M; sea_competitor -0.80M; vireon +0.00M; sea_customers +0.14M; operations +0.17M; sales_org +0.31M; harbor_ridge +2.78M

Lever effects: 32 valid, 0 invalid (100.0% valid); control tried 0 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 0 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: none.

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,693,134; Southeast Asia EUR 1,230,216.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge commits to joint selling with Vireon on the four open separator accounts that asked for price protection, starting December 2026. It will run a price-lost deal review each month and bring Vireon into bids where price is the stated issue. Harbor Ridge will not discount its own margin to close these deals. (`events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `company_profile.csv#Harbor Ridge commercial model`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass sales director targets the four open separator accounts Vireon is courting with price protection, quoting firm lead times (8 weeks) and a local-supply pitch from December 2026 through February 2027. Tallgrass holds list prices and does not match Vireon's price-protection terms. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Price position against local competitors`, `assumptions.csv#us-tariffs-stay-high`)
- **Regional pump makers in Southeast Asia**: Within three months, hold our Southeast Asia list prices at par, add field service staff in Ho Chi Minh City to match the rival's new service centre, and sign multi-year distributor terms with our top regional distributors before Vireon's partnership spending lands. (`events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `dosing_pump_market_annual.csv#2024-0`)
- **Vireon's US customers (water utilities, food processors)**: Within 3 months, our purchasing team tells Vireon in writing that we will renew US service contracts only with a discount or price protection, not at list. We ask for price protection on the open Hazelwick and Brindlemoor separator orders before the Brindlemoor ship date. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `us_separator_orders_open.csv#US-SEP-2603`, `us_separator_orders_open.csv#US-SEP-2608`)
- **Water utilities and food processors in Southeast Asia**: Within Dec 2026 to Feb 2027, our procurement teams in Singapore, Indonesia and Vietnam shortlist Vireon for upcoming dosing and separator tenders, conditional on a named local service response commitment and two local references before award. (`spearhead_budget.csv#Application engineering for local water utilities`, `company_profile.csv#Southeast Asia`, `events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duties on EU process equipment and pumps at 15% through Q1 2027, with no new US trade concession or surcharge relief. Keep Singapore and Vietnam EU-made pump and separator tariffs at 0% under the existing agreements. Re-check the US trade bulletin in early December 2026 and at each 31-day cadence after. (`decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `us_tariffs_end_probability_daily.csv#monthly`, `events_log.csv#2026-11-16-34`)
- **Vireon's sales organisation (sales director and regional teams)**: Within 3 months (Dec 2026 to Feb 2027), the regional sales teams move selling time from Southeast Asia to US deals at risk on price, working joint pursuits with Harbor Ridge, and prioritise US renewals. The Singapore and Jakarta teams keep existing SEA accounts but stop new SEA pipeline pushes. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `company_profile.csv#Spearhead market budget 2027`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Brno operations (Aino Niemi, with Oskari Laine) acts in December: re-plan the US separator schedule to hold at least 400 assembly hours a week, starting with an overtime shift and backfill hires for the two fitters leaving in November. Juniper Reach (US-SEP-2604) is re-sequenced first. (`decisions.csv#brno-assembly`, `assumptions.csv#brno-hours`, `brno_assembly_hours_weekly.csv#since-2026-09`, `headcount_monthly.csv#Brno`, `instrument_readings.csv#brno-assembly-hours-4`, `us_separator_orders_open.csv#US-SEP-2604`, `meetings.csv#brno-capacity`)

*World update:* Vireon's split moves selling effort from Southeast Asia to US defence, but Brno is already below the 400-hour floor (376 h latest, 10 fitters). The Brno tripwire has fired, though the decision record still reads Armed on stale 410 data. Tallgrass contests the same US accounts, and SEA gains depend on service spend that lands late. Assumption: Brno hours can be restored within about one to two months.
- Chain sales_org -> harbor_ridge -> operations: The bonus and accelerator pull sales effort into US deals with Harbor Ridge, which raises US bookings and load on Brno. Brno hours are already below 400, so the extra US demand collides with the capacity constraint.
- Chain harbor_ridge -> us_competitor: Harbor Ridge's joint selling on price-lost deals targets the same four open separator accounts. Tallgrass answers with 8-week lead times and local supply, holding list prices, so the joint gain is partly offset.
- Chain us_customers -> us_competitor: Price-protection demands from open customers and renewing service customers spread beyond the four named accounts. Tallgrass can pitch into the same lifecycle base, which is not modeled here.
- Chain sea_competitor -> sea_customers -> sales_org: The rival's HCMC service centre and distributor lock-in let it win first. SEA buyers shortlist only with service commitments and references, and sales effort is cut from SEA, so Vireon arrives late.
- Chain trade_policy -> harbor_ridge -> us_competitor: A 15% US duty keeps the price gap, so price-lost deals stay central. That raises the value of joint selling, and it also gives Tallgrass a price-free opening on lead time and local supply.

*Surprise for next round:* Brindlemoor (US-SEP-2603, planned ship 2026-12-18) slips past its date as Brno assembly stays near 376 h with 10 fitters. Brindlemoor then formally invokes its price-protection request. (plausible because: Brno hours fell from 410 to 376 while fitters dropped from 12 to 10 and 620 planned hours remain. Brindlemoor already requested price protection.)

*Vireon responds:* Keep the 3.5M SEA / 2.5M US split. Grant price protection on Brindlemoor only. Hold the other three requests until Brno is back at 400 h.. Change course if: Brno does not hold at least 400 h for four consecutive weeks by end of February 2027, or lost-on-price share stays above 42.9%. Then move part of SEA budget to the US and extend price protection.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge runs joint selling on the four open separator accounts from December 2026 as committed, but only quotes ship dates Brno has confirmed. It holds its own margin, keeps pushing list-price deals, and tells Brindlemoor and the three held accounts that price protection depends on Brno returning to 400 h. It also runs the monthly price-lost review and brings Vireon into bids where price is the stated issue. (`company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-10-22-26`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass sales director holds US list prices and offers no price protection. From December 2026 to February 2027, pitch 8-week lead times and local supply to the open separator accounts, including Hazelwick and Brindlemoor, while Vireon's Brno assembly is below 400 h. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `events_log.csv#2025-07-01-5`, `events_log.csv#2026-03-01-12`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Regional pump makers in Southeast Asia**: In Dec 2026 to Feb 2027, hold our Southeast Asia list prices at par, add field service staff in Ho Chi Minh City to match the new rival service centre, and sign multi-year terms with our top regional distributors before Vireon's EUR 1.5M partnership spend lands. (`events_log.csv#2026-02-01-11`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `spearhead_market_comparison.csv#Price position against local competitors`, `dosing_pump_market_annual.csv#2024-0`)
- **Vireon's US customers (water utilities, food processors)**: Purchasing tells Vireon in writing by Feb 2027 that we renew US service contracts only with a discount or price protection. We ask for price protection on Hazelwick (US-SEP-2608) now, not only Brindlemoor. If Brno is not at 400 h/week by 2027-01-31, we take Hazelwick to a competitive re-bid with Tallgrass, which quotes 8-week lead times. (`us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2603`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Shortlist Vireon for the Dec 2026 to Feb 2027 dosing and separator tenders, but make award conditional. Before award we will require a named local service response commitment and two local references from Vireon. Procurement in Singapore, Indonesia and Vietnam will ask Vireon for these in writing by February 2027. (`events_log.csv#2026-02-01-11`, `sales_effort_sea_index`, `incentive_plan_2027.csv#Southeast Asia quotas`, `spearhead_budget.csv#Application engineering for local water utilities`, `company_profile.csv#Southeast Asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duties on EU process equipment and pumps at 15% through Q1 2027, with no new concession or surcharge relief. Keep Singapore and Vietnam EU-made pump and separator tariffs at 0%. Re-check the US trade bulletin in early December 2026, then every 31 days. (`instruments.csv#tariff-rate`, `instruments.csv#tariffs-end-probability`, `us_tariffs_end_probability_daily.csv#monthly`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`)
- **Vireon's sales organisation (sales director and regional teams)**: From December 2026 to February 2027, the regional sales teams move selling time from SEA pipeline pushes to US deals at risk on price, joint pursuits with Harbor Ridge, and US service renewals. Singapore and Jakarta keep existing SEA accounts only. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Executive long-term incentive`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Brno operations (Aino Niemi with Oskari Laine) acts in December 2026: re-plan the US separator schedule to hold at least 400 assembly hours a week, starting with an overtime shift on Juniper Reach (US-SEP-2604), backfill hires for the fitters leaving, and a Brindlemoor (US-SEP-2603) recovery slot. Refresh the stale Armed tripwire reading. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `assumptions.csv#brno-hours`, `instrument_readings.csv#brno-assembly-hours-4`)

*World update:* Split holds on paper, but Brno sits at 376 h against the 400 h floor with 10 fitters. The Brno tripwire has fired, yet the decision record still reads Armed on stale 410 data. Brindlemoor has slipped and invoked price protection. Three of four price-protection requests are held, and Tallgrass is pitching the same accounts.
- Chain operations -> us_customers -> us_competitor -> harbor_ridge: Brno below 400 h delays Brindlemoor, which invokes price protection. Vireon holds the other three requests, so Hazelwick customers threaten a re-bid to Tallgrass's 8-week lead times. Harbor Ridge ties its price protection to Brno recovery, so the hours shortfall pushes the whole US defence.
- Chain trade_policy -> us_competitor -> harbor_ridge -> sales_org: The 15% US duty holds with no relief, so EU-made equipment stays priced against local makers. Lost-on-price share is 42.9%, so the joint Harbor Ridge pursuits meet a price gap they cannot close without protection, which widens Tallgrass's advantage.
- Chain sales_org -> sea_competitor -> sea_customers: The sales director's 60% US bonus and the 1.5x North America accelerator push selling time to US defence. SEA quotas have no accelerator, so Singapore and Jakarta stop new pipeline pushes. The rival locks distributors and holds par, while SEA buyers make awards conditional on local service and references.

*Surprise for next round:* Juniper Reach (US-SEP-2604, 780 planned hours, ship 2027-01-15) slips past its date because Brno overtime is diverted to Brindlemoor recovery, and the Juniper customer formally invokes price protection. (plausible because: Brno is at 376 h with 10 fitters against a 400 h floor, Juniper is planned as the largest hours load, and the Brindlemoor slip already shows the pattern.)

*Vireon responds:* Stay the course on the 3.5M/2.5M split. Grant no further price protection until Brno is at 400 h/week. If not at 400 h by 2027-01-31, re-bid Hazelwick with Tallgrass. Refresh the stale Brno reading.. Change course if: Brno holds at least 400 h/week for four consecutive weeks: move to option 2. Or if SEA procurement will not award without local references by February 2027: move to option 3.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps joint selling on the four open separator accounts from December 2026, quotes only Brno-confirmed ship dates, and holds its own margin. It also asks Vireon in writing to restore Brno to 400 h/week before any further price protection, and runs the monthly price-lost review to bring Vireon into price-stated bids. (`company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices and offers no price protection. From December 2026 to February 2027, the sales director pitches 8-week lead times and local supply to Hazelwick and Brindlemoor, and prepares a competitive re-bid for Hazelwick ahead of the 2027-01-31 Brno check. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: Dec 2026 to Feb 2027: hold Southeast Asia list prices at par, add field service staff in Ho Chi Minh City to match the rival's new centre, and sign multi-year terms with our top regional distributors before Vireon's partnership spend lands. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-11-16-34`)
- **Vireon's US customers (water utilities, food processors)**: Purchasing sends Vireon written notice by Feb 2027 that we renew US service contracts only with a discount or price protection. We ask for price protection on Hazelwick (US-SEP-2608) now. If Brno is below 400 h/week on 2027-01-31, we open a competitive re-bid of Hazelwick with Tallgrass from February. (`us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2603`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`)
- **Water utilities and food processors in Southeast Asia**: Procurement in Singapore, Indonesia and Vietnam keeps Vireon on the Dec 2026 to Feb 2027 dosing and separator shortlists, but holds award. We will ask Vireon in writing by February 2027 for a named local service response commitment and two local references, and will not award without both. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_budget.csv#Application engineering for local water utilities`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duties on EU process equipment and pumps at 15% through Q1 2027. Offer no new concession or surcharge relief. Re-check the US trade bulletin in early December 2026, then every 31 days. Keep Singapore and Vietnam EU-made pump and separator tariffs at 0%. (`instruments.csv#tariff-rate`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `decisions.csv#spearhead-southeast-asia`, `us_tariffs_end_probability_daily.csv#monthly`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org keeps SEA effort at 85 with no new SEA pipeline pushes. Regional teams put selling time on US deals at risk on price, joint pursuits with Harbor Ridge, and US renewals from December 2026. Quote ship dates only where Brno confirms them. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Distributor rebate`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi with Oskari Laine), December 2026: restore Brno to 400 h/week by 2027-01-31. Run an overtime shift on Juniper Reach (US-SEP-2604) first, then a Brindlemoor recovery slot, and start backfill hiring for the leavers. Replace the stale 410 reading with 376 h and report weekly. Quote ship dates only where Brno capacity is confirmed. (`brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `assumptions.csv#brno-hours`, `us_separator_orders_open.csv#US-SEP-2604`, `headcount_monthly.csv#Brno`, `instrument_readings.csv#brno-assembly-hours-4`, `events_log.csv#2026-11-16-34`)

*World update:* Final round, no surprise. Brno is still at 376 h against the 400 h floor with 10 fitters, and the tripwire reads Armed on stale 410 data. The split holds on paper, but Brindlemoor has slipped and Juniper Reach is at risk. Assumption: Brno recovers to 400 h within one to two months.
- Chain operations -> us_customers -> us_competitor -> harbor_ridge: Brno below 400 h delays Brindlemoor and Juniper Reach. Customers invoke price protection and Hazelwick faces a 2027-01-31 Tallgrass re-bid. Tallgrass pitches 8-week lead times on the same accounts. Harbor Ridge ties further price protection to Brno recovery.
- Chain sales_org -> harbor_ridge -> operations: The 60% US bonus and 1.5x North America accelerator push sales toward US deals. Harbor Ridge quotes only Brno-confirmed dates, so the sales push is capped by Brno capacity.
- Chain sales_org -> sea_competitor -> sea_customers: SEA pipeline pushes stop because SEA quotas carry no accelerator. The rival locks in distributors and HCMC service cover. Procurement holds award until Vireon names a service commitment and two references, which the late spend cannot yet deliver.
- Chain us_customers -> harbor_ridge -> us_competitor: Purchasing demands discounts on renewals. Lapsed contracts show discounts work, while Harbor Ridge holds its 23% commission on list value and will not discount, leaving price and lead time as the open levers for Tallgrass.

*Vireon responds:* Stay the course on the 3.5M/2.5M split. Grant no further price protection and hold Hazelwick until Brno is at 400 h/week, with the tripwire reading corrected to 376 h.. Change course if: If Brno is below 400 h/week on 2027-01-31, re-bid Hazelwick with Tallgrass and move part of the SEA budget to US defence. If the tariff end probability moves materially from 27%, re-check the split.
