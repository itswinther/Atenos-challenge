# Proven Play debrief: Stage the 2027 spearhead budget: EUR 2.5M to Southeast Asia now, EUR 3.5M held to a February 2027 checkpoint

Run `cmp-staged-s8-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 8.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 3]** Lost-on-price share is 42.9% against a 25% gate, yet the EUR 3.5M trigger ignores Brno delivery. Releasing funds to US deals Vireon cannot ship on time would not fix the price gap.  
  Actors: harbor_ridge, operations. Data: `spearhead_market_comparison.csv#Lost deals with price as the reason`, `decisions.csv#brno-assembly`, `LEDGER:lost_on_price_share_pct_monthly`
- **F2 [weakness, high, round 1]** Hazelwick (US-SEP-2608) and Mistlewick (US-SEP-2609) have no price protection. Their margins fall from about 31.6% and 30.0% at 5% duty to 18.6% and 17.0% at 15%, making them the largest near-term margin risk.  
  Actors: us_customers. Data: `us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2609`, `LEDGER:us_separators_at_15pct`
- **F3 [interaction, high, round 1]** Harbor Ridge asks to tie the EUR 3.5M to US release, and the sales bonus is weighted 60% on US bookings. Both push toward a US release that the gates do not justify, so the decision should rest on the gates.  
  Actors: harbor_ridge, sales_org, us_customers. Data: `events_log.csv#2026-10-22-26`, `decisions.csv#spearhead-southeast-asia`, `incentive_plan_2027.csv#Sales leadership bonus`, `company_profile.csv#Harbor Ridge commercial model`
- **F4 [weakness, high, round 1]** Brno is at 376 hours against a 400 tripwire, and further fitter losses have pushed hours down. Planned ship dates for Hazelwick (2027-02-26) and Mistlewick (2027-03-12) are slipping, and Juniper Reach Wastewater (2027-01-15) is at risk.  
  Actors: operations, us_customers. Data: `instrument_readings.csv#brno-assembly-hours-4`, `decisions.csv#brno-assembly`, `us_separator_orders_open.csv#US-SEP-2604`, `LEDGER:brno`
- **F5 [weakness, high, round 2]** SEA buyers have said they will sign no multi-year frameworks before the February 2027 checkpoint. Revenue from the EUR 1.5M distributor spend cannot arrive before the release decision.  
  Actors: sea_customers, sea_competitor. Data: `events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`
- **F6 [interaction, high, round 1]** SEA sales quotas are flat with no new-market accelerator, while the 1.5x accelerator applies only to North America. The SEA build-up relies on effort the pay plan does not reward, and sales time is moving to the US.  
  Actors: sales_org, sea_customers. Data: `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#New-market accelerator`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`
- **F7 [opportunity, medium, round 2]** The SEA buyer requirement for named local references and a response-time commitment matches the Singapore customer base. Vireon can win back shortlists if it commits early, but only if SEA selling time is protected.  
  Actors: sea_customers, sea_competitor. Data: `company_profile.csv#Southeast Asia`, `events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`
- **F8 [opportunity, medium, round 2]** Price protection on named US accounts is the lever most likely to restore volume, but it widens the margin hit. Each grant should be priced per account and tied to confirmed Brno delivery.  
  Actors: harbor_ridge, us_customers. Data: `events_log.csv#2026-10-22-26`, `us_separator_orders_open.csv#US-SEP-2604`, `LEDGER:us_separators_at_15pct`
- **F9 [weakness, medium, round 1]** Recorded readings are stale. Tariff-end probability was 31% on 2026-11-15 and is now 27%, and Brno was recorded at 410 (holding) on 2026-10-19 while the data shows 376. The checkpoint cannot use these recorded values.  
  Actors: operations, trade_policy. Data: `instrument_readings.csv#brno-assembly-hours-4`, `instruments.csv#tariffs-end-probability`, `LEDGER:instrument_drift`
- **F10 [weakness, medium, round 1]** Gate definitions conflict. The decision tripwire sets the duty revisit below 5%, the move uses below 6%, and the lost-on-price reference is 30% in October against a 42.9% monthly value. Fix these before February.  
  Actors: sales_org, trade_policy. Data: `decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `us_lost_deals_price_share_monthly.csv#monthly`, `LEDGER:lost_on_price_share_pct_monthly`
- **F11 [opportunity, medium, round 1]** Four accounts asked for price protection. Targeted, time-limited protection for these accounts can keep volume without a broad price cut.  
  Actors: harbor_ridge, us_customers. Data: `events_log.csv#2026-10-22-26`, `us_separator_orders_open.csv#US-SEP-2604`
- **F12 [interaction, medium, round 3]** Harbor Ridge earns a 23% commission on list value, and its US volume growth was negative in most recent months. Its incentive favours deals it can get volume on, so it will push for protection on deals Vireon may not deliver.  
  Actors: harbor_ridge, operations. Data: `harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`

## Decision points

- **Grant or refuse price protection, account by account, for the four requesting accounts, priced at the 15% duty.** by Early December 2026, when Harbor Ridge's written request arrives, on signal: Per-account margin at 15% versus 5% duty, and whether Brno hours support the ship date
- **Whether to release Hazelwick and Mistlewick from hold and confirm shipment dates.** by Mid-January 2027, before the 2027-01-15 Juniper Reach Wastewater ship, on signal: Brno weekly US hours at or above 400 and confirmed revised ship dates
- **Escalate to a Tampere fallback for US assembly.** by Mid-January 2027, on signal: Brno hours below 400 at the mid-January check
- **Release the EUR 3.5M held budget to SEA or to the US.** by End of February 2027 checkpoint, on signal: Three gates read from validated values with the 5%/6% and lost-on-price definitions fixed; Harbor Ridge's US-tie request is not a release criterion
- **Change the SEA sales incentive or add a new-market accelerator for Singapore, Jakarta and Ho Chi Minh City.** by Before the SEA spend commits, ideally December 2026, on signal: Sales effort index in SEA and US bookings through Harbor Ridge

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| What is the effective US duty rate on EU dosing-pump and separator imports? | The US trade bulletin, monthly | 6% or more (gate not tripped) | Between 5% and 6% (gate definition conflict; resolve before reading) | Below 5% (revisit SEA decision) | Any change in the trade bulletin rate |
| What is the probability that US tariffs on EU goods end within 12 months? | Prediction market price, public | Below 40 | 40 to 70 | 70 or more (gate tripped) | Above 70% |
| What is Brno's weekly assembly hours for US separator orders? | brno_assembly_hours_weekly.csv, reported Mondays to Oskari Laine | At least 400 a week | Below 400 (tripwire fired; escalate for Tampere fallback) | Below 376 and falling after Tampere transfers | Mid-January 2027, before the 2027-01-15 ship |
| What share of lost US deals is lost on price? | us_lost_deals_price_share_monthly.csv | Below 25 | 25 to 40 | 40 or more (currently 42.9, gate tripped) | Monthly, and at the February 2027 checkpoint |

## How to strengthen the move

- Fix gate definitions (duty 5% or 6%, lost-on-price reference) and use validated readings only before the February checkpoint.
- Protect Brno hours first, since delivery reliability is what the price-protection and US-release decisions depend on.
- Grant price protection only per account, tied to confirmed Brno ship dates, and do not grant broad discounts.
- Add an SEA accelerator or commission change, so the SEA sales effort is rewarded.
- Commit early on the named local references and local response-time commitment buyers require, so SEA shortlists are kept.
- Do not let Harbor Ridge's US-tie request or the US bonus set the EUR 3.5M release; decide on the gates.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 384,918,843 | +0.36M | +0.36M |
| After round 1 | 380,945,327 | -3.97M | -3.62M |
| After round 2 | 380,385,901 | -0.56M | -4.17M |
| After round 3 | 379,505,630 | -0.88M | -5.05M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +358,322 |
| 1 | us_competitor | `us_win_rate_pct` | -1,305,997 |
| 1 | sea_competitor | `sea_price_vs_local` | -442,710 |
| 1 | us_customers | `us_volume_change_pct` | -1,043,410 |
| 1 | sea_customers | `sea_volume_change_pct` | -651,678 |
| 1 | sales_org | `sales_effort_sea_index` | -534,837 |
| 1 | operations | `brno_us_hours_week` | +5,116 |
| 2 | sea_competitor | `sea_volume_change_pct` | -440,984 |
| 2 | us_customers | `us_volume_change_pct` | -567,096 |
| 2 | sales_org | `us_win_rate_pct` | +449,254 |
| 2 | operations | `brno_us_hours_week` | -599 |
| 2 | vireon | `us_price_protection_accounts` | +0 |
| 3 | us_competitor | `us_win_rate_pct` | -772,988 |
| 3 | sea_competitor | `sea_volume_change_pct` | +128,769 |
| 3 | us_customers | `us_service_renewal_rate_pct` | -245,835 |
| 3 | sea_customers | `sea_volume_change_pct` | -128,769 |
| 3 | sales_org | `sales_effort_sea_index` | -250,092 |
| 3 | sales_org | `us_win_rate_pct` | +388,643 |
| 3 | operations | `brno_us_hours_week` | +0 |
| | **Total** | | **-5,054,892** |

By actor: us_competitor -2.08M; us_customers -1.86M; sea_customers -0.78M; sea_competitor -0.75M; vireon +0.00M; operations +0.00M; sales_org +0.05M; vireon_move +0.36M

Lever effects: 23 valid, 0 invalid (100.0% valid); control tried 0 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 5 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: none.

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,455,733; Southeast Asia EUR 1,087,427.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps its US selling effort at current levels and, by early December 2026, formally asks Vireon for price protection for the four accounts that requested it (Juniper Reach Poultry Processing, Brindlemoor Regional Water Utility, Juniper Reach Wastewater Commission, Rushholt Produce Packers). It also asks that the EUR 3.5M held budget be tied to US release at the February 2027 checkpoint. (`events_log.csv#2026-10-22-26`, `harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `decisions.csv#spearhead-southeast-asia`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices through Feb 2027 and pushes an 8-week lead-time offer to price-sensitive US accounts in the Harbor Ridge pipeline, starting Dec 2026. Sales leads prioritize deals where Vireon's tariff-driven price gap is likely to decide the outcome. (`events_log.csv#2026-11-16-34`, `us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `assumptions.csv#us-tariffs-stay-high`)
- **Regional pump makers in Southeast Asia**: Over Dec 2026 to Feb 2027, lock in multi-year distributor terms in Singapore, Jakarta and Ho Chi Minh City, and cut list price about 3% on contested utility tenders. Extend service response in Ho Chi Minh City to match the regional rival's new centre. (`spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-11-16-34`)
- **Vireon's US customers (water utilities, food processors)**: Our US purchasing team asks Vireon in December 2026 for price protection on Hazelwick (US-SEP-2608) and Mistlewick (US-SEP-2609), and holds release of both orders until the duty rate is clear. Until then we defer shipment confirmation, which pushes some US volume out of the next three months. (`us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2609`, `us_separator_orders_open.csv#US-SEP-2604`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Over Dec 2026 to Feb 2027, our procurement teams keep Vireon on the shortlist but add the Ho Chi Minh City regional pump maker with a local service centre to every new dosing-pump tender. We require Vireon to show named local service references and a local response-time commitment before any SEA award. We do not sign new multi-year SEA framework contracts until after Vireon's February 2027 checkpoint. (`company_profile.csv#Southeast Asia`, `events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: No change to US duties or SEA tariff terms in the next three months. Keep the US duty at 15% and monitor the trade bulletin monthly. Publish no new SEA concession. (`decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `instruments.csv#tariffs-end-probability`, `us_tariffs_end_probability_daily.csv#monthly`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`)
- **Vireon's sales organisation (sales director and regional teams)**: From Dec 2026, the sales org shifts selling time from Southeast Asia to US deals, pushing US bookings through Harbor Ridge and pressing the leadership team to hold the EUR 3.5M for the US and to open the own US sales office in 2027. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#US entry bonus`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations restores Brno US assembly hours to at least 400 a week before the January 2027 ship date. By 2026-12-07, Aino Niemi backfills the two departing fitters with transfers from Tampere and overtime. Brno's weekly US hours are reported to Oskari Laine every Monday from December. (`decisions.csv#brno-assembly`, `headcount_monthly.csv#Brno`, `instrument_readings.csv#brno-assembly-hours-4`, `us_separator_orders_open.csv#US-SEP-2604`, `us_separator_orders_open.csv#US-SEP-2611`, `us_separator_orders_open.csv#US-SEP-2610`, `meetings.csv#brno-capacity`)

*World update:* No gate trips: US duty 15.1% (threshold below 6%), tariff-end probability 27% (threshold 70%+), lost-on-price 42.9% (threshold below 25%). The EUR 3.5M stays in Southeast Asia. Brno is at 376 hours, below its 400 tripwire. US separator margin falls from 31.0% to 18.0% at 15% duty.
- Chain trade_policy -> us_customers -> harbor_ridge -> us_competitor: No duty change keeps the 15% rate. US buyers defer confirmation and ask for price protection, while Harbor Ridge presses for protection. Tallgrass targets the price gap, and price is the top loss reason.
- Chain sea_competitor -> sea_customers -> sea_volume: The competitor's 3% price cut and HCMC service lock-in make SEA buyers require local service proof and defer multi-year contracts until after the February checkpoint.
- Chain sales_org -> sea_volume: Bonus weighting (60% US via Harbor Ridge) and the US-only 1.5x accelerator pull selling time away from SEA. New SEA hires earn no commission for six months, so the SEA build-up lags.
- Chain operations -> us_customers: Brno hours below 400 and two fitter departures put January-March ship dates at risk. Customers already withholding release have less reason to confirm, so late delivery compounds the deferral.

*Surprise for next round:* Brno loses further fitters in December, and weekly US hours fall below 376 even after the Tampere transfers. (plausible because: Brno headcount fell from 377 to 373 with five leavers in November against two hires, and the backfill depends on transfers and overtime.)

*Vireon responds:* Stay the course: keep EUR 2.5M in Southeast Asia, hold EUR 3.5M to the February 2027 checkpoint, and fix Brno hours first.. Change course if: At the February 2027 checkpoint, Brno holds at or above 400 hours for consecutive weeks and any one gate trips (duty below 6%, tariff-end at 70% or more, or lost-on-price below 25%).

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps US selling effort at 100 through Q1 2027 and prioritises the four accounts that asked for price protection (Juniper Reach Poultry, Brindlemoor, Juniper Reach Wastewater, Rushholt). It makes a written price-protection request to Vireon by early December 2026 and asks that the EUR 3.5M held budget be tied to US release at the February 2027 checkpoint. (`events_log.csv#2026-10-22-26`, `harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices through Feb 2027 and pushes its 8-week lead-time offer to price-sensitive US accounts in the Harbor Ridge pipeline from Dec 2026. Sales leads prioritise deals where Vireon's tariff-driven price gap is likely to decide the outcome. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: Lock multi-year distributor terms in Singapore, Jakarta and Ho Chi Minh City before Vireon's February 2027 checkpoint. Keep the about 3% list cut on contested utility tenders. Match our Ho Chi Minh City service response time and publish named local references to meet buyers' new requirements. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: Our US purchasing team keeps release of Hazelwick (US-SEP-2608) and Mistlewick (US-SEP-2609) on hold and keeps shipment confirmation deferred. We reject the 15% duty price without price protection, and we extend the deferral past February/March 2027 unless Vireon grants price protection or the duty falls. We do not renew service contracts at list. (`us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2609`, `events_log.csv#2026-11-16-34`)
- **Water utilities and food processors in Southeast Asia**: Over Dec 2026 to Feb 2027, our procurement teams keep Vireon on the SEA shortlist but require named local service references and a local response-time commitment before any new dosing-pump award. We add the Ho Chi Minh City regional maker to every tender and sign no multi-year SEA framework contracts before Vireon's February 2027 checkpoint. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold the US duty on EU pumps and separators at 15% through the next three months, publish no new SEA tariff concession, and keep the monthly trade-bulletin monitoring cadence. No rate change, no tariff-end signal, and no tripwire-triggering announcement before the February 2027 checkpoint. (`instruments.csv#tariff-rate`, `instruments.csv#tariffs-end-probability`, `us_tariffs_end_probability_daily.csv#monthly`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org shifts selling time further from SEA to US deals via Harbor Ridge from Dec 2026. Sales leads prioritise price-contested US deals and offer targeted discounts to meet Tallgrass's 8-week lead-time offer. We press for the EUR 3.5M to be tied to US release at the Feb 2027 checkpoint. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations restores Brno US assembly hours to at least 400 a week before the January 2027 ship date. Aino Niemi backfills the two departing fitters with Tampere transfers and overtime by 2026-12-07, and Brno's weekly US hours go to Oskari Laine every Monday. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `meetings.csv#brno-capacity`)

*World update:* No gate trips on 2026-11-23: duty 15.1% (gate below 6%), tariff-end probability 27% (gate 70%+), lost-on-price 42.9% (gate below 25%). EUR 3.5M stays in SEA. Brno latest 376 hours, below the 400 tripwire. Ledger margin gap at 15% vs 5% duty is EUR 620,000 across 11 orders.
- Chain us_customers -> harbor_ridge -> sales_org: Customers defer US-SEP-2608/2609 and reject 15% duty. Harbor Ridge volume falls (-27% yoy in Nov) and its commission shrinks, so it pushes price protection and a US-tied EUR 3.5M. Sales bonus (60% US) pushes the sales org the same way.
- Chain sales_org -> sea_customers -> sea_competitor: Selling time shifts from SEA to US. SEA buyers gate awards on local references and a response SLA, and the rival locks distributors early. SEA volume is squeezed before the February checkpoint.
- Chain us_competitor -> harbor_ridge -> us_customers: Tallgrass's 8-week offer and held list prices hit the price-protection accounts. Harbor Ridge escalates requests, and customers hold orders while Vireon decides.
- Chain operations -> us_customers: Brno hours (376) drive on-time risk for planned ship dates in Feb-Mar 2027. Backfill cost is not in the facts. Customers' deferral already removes some of this volume.

*Surprise for next round:* Brno loses another fitter in January, after the Tampere backfill is confirmed. Hours fall again, and the planned Hazelwick (2027-02-26) and Mistlewick (2027-03-12) ship dates slip. (plausible because: Brno has seen leavers of 4-5 a month and a 373 headcount, and the backfill is not yet confirmed.)

*Vireon responds:* Grant price protection to the four requesting US accounts; keep EUR 2.5M in SEA; hold EUR 3.5M to the February 2027 checkpoint.. Change course if: Any gate trips at the February checkpoint (duty below 6%, tariff-end probability at 70% or more, or lost-on-price below 25%), or Brno holds at 400 hours or more for consecutive weeks, then route the EUR 3.5M to the US.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps US selling effort at 100 through Q1 2027 and prioritises the four price-protected accounts. It will not offer discounts beyond Vireon's approved terms, and it asks Vireon to confirm Brno hours and revised ship dates for Hazelwick and Mistlewick before Harbor Ridge re-commits those deals. (`company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `events_log.csv#2026-10-22-26`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass keeps US list prices flat through Feb 2027 and extends its 8-week lead-time offer from Dec 2026 to price-contested US accounts in the Harbor Ridge pipeline, prioritising the deals where Vireon's tariff-driven gap is likely to decide the outcome. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Regional pump makers in Southeast Asia**: Lock multi-year distributor terms in Singapore, Jakarta and Ho Chi Minh City before Vireon's February 2027 checkpoint. Keep the about 3% list cut on contested utility tenders. Match the Ho Chi Minh City service response and publish named local references. (`decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: Keep Hazelwick (US-SEP-2608) and Mistlewick (US-SEP-2609) on hold and shipment confirmation deferred. Reject the 15% duty price without price protection. Extend the deferral past Feb/Mar 2027 unless Vireon grants protection or the duty falls. Do not renew remaining service contracts at list. (`us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2609`, `us_separator_orders_open.csv#US-SEP-2604`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Over the next three months, our SEA procurement teams keep Vireon on the shortlist but award no new dosing-pump contract until Vireon shows named local service references and a local response-time commitment. We sign no multi-year SEA framework contract before Vireon's February 2027 checkpoint, and we keep the Ho Chi Minh City regional maker in every tender. (`events_log.csv#2026-02-01-11`, `events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold the US duty on EU pumps and separators at 15% and publish no tariff-end signal, no US concession and no new SEA tariff concession through February 2027. Keep the monthly trade-bulletin monitoring. No tripwire-triggering announcement before the February 2027 checkpoint. (`instruments.csv#tariff-rate`, `instruments.csv#tariffs-end-probability`, `us_tariffs_end_probability_daily.csv#monthly`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org keeps shifting selling time from SEA to US deals via Harbor Ridge from Dec 2026. Leads prioritise price-contested US deals, use targeted discounts to match Tallgrass's 8-week lead-time offer, and press for the EUR 3.5M to be tied to US release at the Feb 2027 checkpoint. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Distributor rebate`, `events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`, `company_profile.csv#Spearhead market budget 2027`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi, with Oskari Laine reviewing) lifts Brno US assembly hours to at least 400 a week before the 2027-01-15 Juniper Reach Wastewater ship. Tampere transfers and overtime start now, and cross-training of Brno fitters runs alongside. Weekly hours report Mondays. If hours are below 400 by mid-January, escalate to leadership for a Tampere fallback. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`)

*World update:* No gate trips on 2026-11-23: duty 15.1% (gate below 6%), tariff-end probability 27% (gate 70%+), lost-on-price 42.9% (gate below 25%). EUR 3.5M stays in SEA. Brno is at 376 hours, below its 400 tripwire, and the 15% duty cuts US separator margin from 31.0% to 18.0%.
- Chain trade_policy -> us_customers -> harbor_ridge -> us_competitor: Holding the 15% duty keeps the price gap open. US customers keep Hazelwick and Mistlewick on hold, Harbor Ridge needs confirmed ship dates to re-commit, and Tallgrass's 8-week offer targets the contested deals.
- Chain sales_org -> sea_customers -> sea_volume: The 60% US bonus and 1.5x North America accelerator pull selling time from SEA. SEA buyers already require named references and a local response commitment, so SEA awards stall further.
- Chain operations -> us_customers -> harbor_ridge: Brno hours below 400 risk slipping the 2027-02-26 and 2027-03-12 ship dates. Those slips extend customer deferral and make Harbor Ridge's re-commitment depend on Vireon's operations.
- Chain sea_competitor -> sea_customers: The rival's Ho Chi Minh City centre and tender list placement, plus locked distributor terms, reinforce the SEA buyers' shortlist without Vireon.

*Vireon responds:* Stay the course: EUR 2.5M to SEA, EUR 3.5M held to Feb 2027, and Brno hours restored first.. Change course if: By Feb 2027 any gate trips (duty below 6%, tariff-end probability 70% or more, or lost-on-price share below 25%), or Brno stays below 400 hours in mid-January and the Tampere fallback fails.
