# Proven Play debrief: Stage the 2027 spearhead budget: EUR 2.5M to Southeast Asia now, EUR 3.5M held to a February 2027 checkpoint

Run `cmp-staged-s5-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 5.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 2]** The SEA routing sends money to a market the plan is shrinking. Selling effort is reduced, SEA hires wait until after February, and new hires earn no commission for six months. The SEA spend may outrun conversion.  
  Actors: sales_org, sea_customers. Data: `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`
- **F2 [weakness, high, round 1]** Incentives pull against the SEA spend. The sales leadership bonus is weighted 60% on US bookings through Harbor Ridge, and SEA quotas have no new-market accelerator.  
  Actors: sales_org. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`
- **F3 [weakness, high, round 1]** Margin exposure is large if US duty moves toward 15%. Price protection at 5% on the two held orders and the flagged accounts is the main cost lever. The cost of protecting the non-granted flagged accounts is not in the data.  
  Actors: us_customers, harbor_ridge. Data: `us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2609`, `events_log.csv#2026-10-22-26`, `LEDGER:us_separators_at_5pct`, `LEDGER:us_separators_at_15pct`
- **F4 [weakness, high, round 1]** Brno hours are below the 400-per-week tripwire, and Juniper Reach's January ship date and order are exposed. Juniper Reach has asked for price protection and threatens cancellation. The Brno backfill is the only lever protecting it, and it must start before the ship date.  
  Actors: operations, us_customers. Data: `us_separator_orders_open.csv#US-SEP-2604`, `decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `LEDGER:brno`
- **F5 [interaction, medium, round 1]** Harbor Ridge has earned no growth rebate in any month of the last six, and its US volume is volatile. Its 3% rebate is paid from the international growth budget, so a US growth turn draws on the same pool as the SEA spend. Its push for protection gives it leverage at the checkpoint.  
  Actors: harbor_ridge, sales_org. Data: `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`
- **F6 [weakness, medium, round 1]** Instrument readings are stale. The decision record shows Brno at 410 as holding, but the data shows 376 with the tripwire fired. The end-of-tariffs probability was recorded at 31 but is now 27. The checkpoint would read old values.  
  Actors: operations, trade_policy. Data: `instrument_readings.csv#brno-assembly-hours-4`, `us_tariffs_end_probability_daily.csv#monthly`, `LEDGER:instrument_drift`, `LEDGER:tariffs_end_probability_pct`
- **F7 [opportunity, medium, round 1]** Service renewals are holding, and three discount-driven lapses suggest a targeted renewal discount may protect more value than price protection on equipment.  
  Actors: us_customers. Data: `us_service_renewals_quarterly.csv#2026-Q3`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `LEDGER:service_renewals`
- **F8 [weakness, medium, round 2]** SEA buyers shortlist only suppliers that show local service references and application support. A regional pump maker with a Ho Chi Minh City service centre is taking planned volume. The application-engineering line should be sequenced before the January renewals.  
  Actors: sea_customers, sea_competitor. Data: `events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`
- **F9 [interaction, medium, round 2]** No trigger fires. The US duty reading is far from its threshold, and the tariff-end probability is far from 70%. Lost-on-price is worsening against the October figure, so the US price problem is growing even as routing favours SEA.  
  Actors: us_competitor, harbor_ridge. Data: `instruments.csv#tariff-rate`, `LEDGER:tariffs_end_probability_pct`, `LEDGER:lost_on_price_share_pct_monthly`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `us_pipeline_deals.csv#summary`
- **F10 [weakness, low, round 1]** The trigger threshold does not match. The move's duty trigger differs from the decision record's 5% tripwire, and the instrument uses bands. Fix one threshold before the February checkpoint.  
  Actors: trade_policy. Data: `decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`
- **F11 [weakness, low, round 1]** Two analysis gaps. The sea_competitor reaction is written in Vireon's voice and needs a separate read. The pre-March assembly hours cited do not reconcile with the open order data.  
  Actors: sea_competitor, operations. Data: `spearhead_market_comparison.csv#Price position against local competitors`, `us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2609`
- **F12 [opportunity, medium, round 3]** Pre-agree the February checkpoint pack. Include the Harbor Ridge pipeline and win-rate data it requested, plus the January distributor renewals, as early evidence before the trigger test.  
  Actors: harbor_ridge, sea_competitor. Data: `events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Distributor rebate`

## Decision points

- **Grant or refuse price protection on the flagged US accounts beyond the current agreed ones.** by Early December 2026, on signal: Harbor Ridge's formal request, the Brno hours reading against the 400-per-week tripwire, and the unquantified cost of protecting non-granted accounts.
- **Fix Brno assembly hours to 400 or more per week so Juniper Reach can ship in January.** by End of December 2026, on signal: Weekly Brno assembly hours for US orders.
- **Fix one duty threshold (5% or the move's trigger) and correct stale readings before the checkpoint.** by Before the February 2027 checkpoint, on signal: The instrument readings and the decision record's tripwire.
- **Release the EUR 3.5M to SEA or to the US through Harbor Ridge at the checkpoint, and decide whether to add an SEA accelerator to the sales incentives.** by End of February 2027, on signal: The three trigger readings: US duty, tariff-end probability, and lost-on-price share.

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| Is the US effective duty rate on EU process equipment and pumps holding? | The US trade bulletin | below 10 | 10 to 15 | 15 or more | Tariff reaches 10% |
| Are Brno assembly hours for US separator orders at or above the tripwire? | brno_assembly_hours_weekly.csv | at or above 400 a week | below 400 with backfill in progress | below 400 with backfill not started | Weekly reading falls below 400 |

## How to strengthen the move

- Sequence the EUR 0.8M application-engineering line before the January distributor renewals, so SEA buyers see local references when they shortlist.
- Tie price protection to the duty path, for example a 5% reference, so the held orders stay open without a blanket concession.
- Replace blanket protection with a targeted renewal discount for lapsed service contracts.
- Add an SEA new-market accelerator or re-weight the bonus so sales effort matches the SEA spend.
- Assumption (not in facts): the cost of protecting the non-granted flagged accounts is unknown and should be quantified before the checkpoint.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 384,918,843 | +0.36M | +0.36M |
| After round 1 | 381,262,026 | -3.66M | -3.30M |
| After round 2 | 381,232,305 | -0.03M | -3.33M |
| After round 3 | 379,145,510 | -2.09M | -5.42M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +358,322 |
| 1 | us_competitor | `us_win_rate_pct` | -458,143 |
| 1 | sea_competitor | `sea_volume_change_pct` | -523,270 |
| 1 | us_customers | `us_volume_change_pct` | -908,864 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -198,393 |
| 1 | sea_customers | `sea_volume_change_pct` | -1,252,193 |
| 1 | sales_org | `sales_effort_sea_index` | -381,783 |
| 1 | operations | `brno_us_hours_week` | +65,830 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | us_competitor | `us_win_rate_pct` | -462,388 |
| 2 | sea_competitor | `sea_volume_change_pct` | -342,407 |
| 2 | us_customers | `us_volume_change_pct` | +732,569 |
| 2 | sea_customers | `sea_volume_change_pct` | +0 |
| 2 | sales_org | `sales_effort_sea_index` | +0 |
| 2 | operations | `brno_us_hours_week` | +42,504 |
| 3 | sea_competitor | `sea_volume_change_pct` | +0 |
| 3 | operations | `brno_us_hours_week` | +0 |
| 3 | vireon | `sea_spend_eur_m` | -2,086,795 |
| | **Total** | | **-5,415,011** |

By actor: vireon -2.09M; sea_customers -1.25M; us_competitor -0.92M; sea_competitor -0.87M; sales_org -0.38M; us_customers -0.37M; operations +0.11M; vireon_move +0.36M

Lever effects: 26 valid, 0 invalid (100.0% valid); control tried 1 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 6 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: `sea_volume_change_pct` at [-13.2488, 13.2488] (revenue_margin_monthly.csv: largest |yoy| of SEA equipment revenue (complete quarters), 13.2%).

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,554,732; Southeast Asia EUR 1,303,588.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge holds its US selling effort at current levels (no shift to other lines) and, by early December 2026, formally asks Vireon to grant price protection to the four accounts that raised it. It also asks that US pipeline and win-rate data be part of the February 2027 checkpoint. (`harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `decisions.csv#spearhead-southeast-asia`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices flat through February 2027, with no further increase after the March 2026 rise. Sales targets Vireon-quoted accounts in the Harbor Ridge pipeline with 8-week lead-time quotes, starting December 2026. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Regional pump makers in Southeast Asia**: Within Dec 2026 to Feb 2027, hold SEA list prices at par and lock in our top distributors with multi-year service and rebate terms, and add application-engineering support for local utilities in Ho Chi Minh City, Jakarta and Singapore. Sales director owns this; target first distributor renewals in January. (`spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: Purchasing at Hazelwick (US-SEP-2608) and Mistlewick (US-SEP-2609) asks Vireon in December 2026 for price protection at 5% duty. Both hold their scheduled shipments until Vireon answers. Service renewals stay on hold unless Vireon offers a discount or price protection. (`us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2609`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Procurement at our Singapore, Jakarta and Ho Chi Minh City accounts will require Vireon to show local service references and application support before shortlisting. We defer new dosing-pump POs by one quarter and move part of planned volume to the regional pump maker that already runs a Ho Chi Minh service centre. (`company_profile.csv#Southeast Asia`, `spearhead_budget.csv#Application engineering for local water utilities`, `events_log.csv#2026-02-01-11`, `events_log.csv#2026-11-16-34`)
- **Trade policy and regulators (US, EU, ASEAN)**: No change to US duty rates or SEA tariff schedules in Dec 2026 to Feb 2027. Monitor the US trade bulletin tariff reading and the month-end prediction-market probability, and hold any relief for the February 2027 checkpoint window. (`instruments.csv#tariff-rate`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `us_tariffs_end_probability_daily.csv#monthly`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's sales organisation (sales director and regional teams)**: Over Dec 2026 to Feb 2027, the regional teams shift selling time from Southeast Asia to North American deals. SEA effort drops to about 85 (index) and no new SEA hires are made before the February checkpoint. US pursuit runs through Harbor Ridge, with the sales director pushing its US bookings. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations treats the Brno tripwire as breached (376 hours/week vs 400 threshold). Within December, it backfills the two departed fitters and adds overtime to lift US assembly hours, and it protects the Juniper Reach order (ship 2027-01-15) in the Brno schedule. No change to the SEA or US budget split. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `us_separator_orders_open.csv#US-SEP-2611`, `us_separator_orders_open.csv#US-SEP-2610`)

*World update:* No trigger fires: US duty 15.1% (threshold below 6%), US tariff-end probability 27% (threshold 70% or more), lost-on-price 42.9% (threshold below 25%). Under the rule the EUR 3.5M goes to Southeast Asia. Brno is at 376 hours, below the 400 tripwire. Sales incentives and competitor lock-in weaken the SEA side.
- Chain us_customers -> harbor_ridge -> us_competitor: Hazelwick and Mistlewick hold shipments pending price protection; Harbor Ridge asks Vireon to grant it; Tallgrass keeps prices flat and wins contested deals on lead time while Vireon's US pursuit is thin.
- Chain sales_org -> sea_customers -> sea_competitor: Sales bonus and accelerator pull effort to North America, cutting SEA effort to index 85; SEA customers defer POs and shift volume to the competitor that already has an HCMC service centre.
- Chain us_customers -> service_renewals -> sales_org: Renewal holds after discount requests (three lapses already, EUR 290k a year combined) reduce service revenue; less SEA effort leaves the SEA service gap open.
- Chain operations -> us_customers -> harbor_ridge: Brno hours below 400 risk slipping Juniper Reach's 2027-01-15 ship, which strengthens its price-protection request and Harbor Ridge's ask.

*Surprise for next round:* Juniper Reach Wastewater Commission's order US-SEP-2604 slips past its 2027-01-15 ship date because Brno hours stay under 400, and the customer demands price protection, threatening cancellation. (plausible because: Juniper has price protection requested and the order is in assembly; Brno headcount fell to 373 in November with two fitters leaving.)

*Vireon responds:* Keep the EUR 2.5M/3.5M split and grant price protection to Hazelwick, Mistlewick and Juniper Reach only.. Change course if: Effective duty falls below 6%, tariff-end probability reaches 70%, or lost-on-price falls below 25% at the February checkpoint, or Brno hours hold at or above 400 for two weeks, triggering a review of the US allocation.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge holds US selling effort at current levels (no shift to other lines) through February 2027. By early December 2026 it formally asks Vireon to extend price protection to the remaining flagged accounts (Brindlemoor, Rushholt, Juniper Reach Poultry) and to include US pipeline and win-rate data in the February checkpoint. (`company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Hold Tallgrass US list prices flat through February 2027 with no further rise. From December 2026, push 8-week lead-time quotes into Vireon-quoted Harbor Ridge pipeline accounts, prioritising Hazelwick, Mistlewick and Juniper Reach, which are already asking Vireon for price protection. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Regional pump makers in Southeast Asia**: Within Dec 2026 to Feb 2027: hold SEA list prices at par; sign multi-year service and rebate terms with our top distributors, starting with January renewals; add application-engineering support for utilities in Ho Chi Minh City, Jakarta and Singapore; and promote our existing HCMC service centre in shortlisting references. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2025-11-12-10`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`)
- **Vireon's US customers (water utilities, food processors)**: Hazelwick and Mistlewick accept Vireon's price protection at 5% duty and release their held shipments for the scheduled Brno dates. Service renewals stay on hold until Vireon also offers a discount. (`us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2609`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Procurement at our Singapore, Jakarta and Ho Chi Minh City accounts shortlists only suppliers that show local service references and application support. New dosing-pump POs are deferred one quarter, and part of planned volume moves to the regional pump maker with a Ho Chi Minh City service centre, from December 2026. (`events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`, `company_profile.csv#Southeast Asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duties on EU process equipment and pumps at 15% through the February 2027 checkpoint, with no relief announced in Dec 2026 to Feb 2027. Keep monitoring the US trade bulletin reading and the month-end prediction-market probability, and hold any relief for the checkpoint window. (`instruments.csv#tariff-rate`, `instruments.csv#tariffs-end-probability`, `us_tariffs_end_probability_daily.csv#monthly`, `decisions.csv#spearhead-southeast-asia`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`)
- **Vireon's sales organisation (sales director and regional teams)**: Keep SEA selling effort at about 85 through February 2027 and make no SEA hires before the checkpoint. Move the regional teams' time to North American deals and push Harbor Ridge US bookings, as the incentive plan rewards. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations backfills the two departed Brno fitters and adds overtime from December, lifting US assembly hours above the 400/week tripwire by January. Juniper Reach (US-SEP-2604) is sequenced first for its 2027-01-15 ship date, then Hollinwick and Kestrelmere. (`decisions.csv#brno-assembly`, `headcount_monthly.csv#Brno`, `instrument_readings.csv#brno-assembly-hours-4`, `us_separator_orders_open.csv#US-SEP-2604`)

*World update:* No trigger fires: US duty 15.1% (not below 6%), tariff-end probability 27% (not 70%+), lost-on-price 42.9% (not below 25%). Under the rule, the EUR 3.5M routes to Southeast Asia at the checkpoint. Brno at 376 hours breaches the 400 tripwire, putting Juniper Reach's 2027-01-15 ship date at risk.
- Chain sales_org -> sea_customers -> sea_competitor: Sales org moves selling time to North America (60% bonus on Harbor Ridge bookings, 1.5x accelerator NA only). SEA effort falls to index 85. Buyers defer POs and shift volume to the regional maker with a HCMC service centre, which locks in distributors. The SEA case for the Feb 2027 EUR 3.5M weakens.
- Chain operations -> us_customers -> harbor_ridge: Brno at 376 hours breaches the 400 tripwire, so US-SEP-2604 slips past its ship date. Juniper Reach demands price protection and threatens cancellation. Hazelwick and Mistlewick ask for 5% protection too. Harbor Ridge then asks for protection on the remaining flagged accounts.
- Chain trade_policy -> us_customers -> operations: Duties held at 15% mean Vireon, as importer of record, must absorb the gap if it grants 5% protection. Protected orders keep margins near 31% instead of 18%. Holding price protection on scheduled orders also raises the cost of the Brno backfill and overtime.
- Chain us_competitor -> harbor_ridge -> sales_org: Tallgrass holds flat prices and sells 8-week lead times into Harbor Ridge accounts. Harbor Ridge win rates fall, Harbor Ridge commissions and rebate stay under pressure, and Harbor Ridge pushes Vireon harder on price protection, which the sales director then reinforces through US bookings.

*Surprise for next round:* Juniper Reach Wastewater Commission cancels US-SEP-2604 (EUR 496,000 list) in January 2027 after the slip past 2027-01-15 and the unmet protection demand. (plausible because: Brno hours are below the 400 tripwire, the order is in assembly with a 2027-01-15 ship date, and the customer has threatened cancellation over price protection.)

*Vireon responds:* Stay the course: hold the EUR 3.5M to the February 2027 checkpoint. Fix Brno hours and decide price protection only on the pre-agreed checkpoint triggers.. Change course if: At the February 2027 checkpoint, duty falls below 6%, tariff-end probability reaches 70% or more, or lost-on-price falls below 25%.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge holds US selling effort at current levels (no shift to other lines) through Feb 2027. By early Dec 2026 it asks Vireon to extend price protection to Brindlemoor, Rushholt and Juniper Reach Poultry, and to add US pipeline and win-rate data to the Feb 2027 checkpoint. (`company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `decisions.csv#spearhead-southeast-asia`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices flat through February 2027 and keeps pushing 8-week lead-time quotes into Vireon-quoted Harbor Ridge pipeline accounts, starting with Hazelwick, Mistlewick and Juniper Reach. Tallgrass does not raise prices in the next three months. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Regional pump makers in Southeast Asia**: Hold SEA list prices at par. Sign multi-year service and rebate terms with top distributors at January renewals. Add application-engineering support for utilities in Singapore, Jakarta and Ho Chi Minh City. Promote our existing HCMC service centre in shortlisting references. (`events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: Hazelwick and Mistlewick hold our accepted price-protected orders for their scheduled Brno dates (Feb-Mar 2027). Rookmere Regional, Fenmoor and Garnetholt keep service renewals on hold unless Vireon offers a discount. We will not sign at list in the next three months. (`us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2609`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Jakarta and Ho Chi Minh City procurement keeps the one-quarter deferral of new dosing-pump POs through February 2027. Shortlists exclude Vireon until it shows local service references and application support. Planned volume stays with the regional maker that runs the HCMC service centre. Owner: regional procurement leads, Dec 2026 to Feb 2027. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duties on EU process equipment and pumps at 15% through the February 2027 checkpoint. Announce no relief in Dec 2026 to Feb 2027 and keep relief for the checkpoint window. Keep SEA tariff schedules unchanged. (`instruments.csv#tariff-rate`, `instruments.csv#tariffs-end-probability`, `us_tariffs_end_probability_daily.csv#monthly`, `tariff_schedule.csv#Singapore-6`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org keeps SEA selling effort at about 85 through February 2027, makes no SEA hires before the checkpoint, and moves regional teams to North American deals. Sales director pushes Harbor Ridge US bookings in Dec 2026 to Feb 2027. No extra price protection beyond the three agreed accounts. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Distributor rebate`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations backfills the two departed Brno fitters and runs overtime from December so US assembly hours clear 400/week by January. Juniper Reach (US-SEP-2604) is sequenced first for its 2027-01-15 ship, then Hollinwick and Kestrelmere. No new price protection beyond the current three accounts before the February checkpoint. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `us_separator_orders_open.csv#US-SEP-2611`, `us_separator_orders_open.csv#US-SEP-2610`)

*World update:* No trigger fires at 2026-11-23: US duty 15.1%, tariff-end probability 27% (31% at 2026-11-15), lost-on-price 42.9%. The EUR 3.5M routes to Southeast Asia at the February checkpoint. Brno at 376 hours breaches the 400 tripwire.
- Chain operations -> us_customers -> harbor_ridge: Brno hours below 400 delayed Juniper Reach, which the customer tied to price protection. Harbor Ridge then asked to extend protection to three more accounts, so each unmet ask raises pressure on the US side.
- Chain harbor_ridge -> us_competitor -> sea_competitor: Price protection demands and flat Tallgrass prices keep US losses on price high. Harbor Ridge's pipeline is the main target of Tallgrass's 8-week quotes, while SEA rivals gain share in the meantime.
- Chain sales_org -> sea_customers -> sea_competitor: Incentives reward North America and Harbor Ridge bookings, so SEA effort stays at 85 with no hires. Buyers defer POs and shortlist the rival with an HCMC service centre, and the SEA budget then has no local references to spend against.
- Chain sea_customers -> sea_competitor -> trade_policy: SEA weakens under the default route while tariffs stay unchanged. The rule's US triggers do not fire, so the default routes EUR 3.5M to a weakening SEA market.

*Vireon responds:* Stay the course: keep EUR 2.5M in SEA, hold EUR 3.5M to the Feb 2027 checkpoint, and fix Brno hours to 400+ before then.. Change course if: Brno hours stay below 400 at the Feb 2027 checkpoint, US tariff-end probability reaches 70%+, US duty falls below 6%, or lost-on-price share falls below 25%.
