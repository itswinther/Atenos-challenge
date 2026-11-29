# Proven Play debrief: Southeast Asia as the 2027 spearhead market (the sales director's proposal)

Run `cmp-sea-all-in-s2-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 2.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** The sales incentive plan works against the SEA budget. SEA quotas are flat with no accelerator, the 1.5x accelerator pays only North American bookings, SEA new hires get no commission for six months, and the director's bonus is 60% US-weighted.  
  Actors: sales_org. Data: `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Executive long-term incentive`
- **F2 [weakness, high, round 1]** The Brno tripwire has already fired: weekly US separator hours are 376 against the 400 needed. The decision still reads armed off the stale 410 reading from October, so governance is judging recovery on old data.  
  Actors: operations. Data: `decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `instrument_readings.csv#brno-assembly-hours-4`
- **F3 [interaction, high, round 1]** The SEA dependencies are circular. Application engineering and local references need Tampere engineers, but Tampere is held on US assembly until Brno holds above the tripwire, so SEA cannot earn references while Brno is short.  
  Actors: operations, sales_org. Data: `brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `meetings.csv#brno-capacity`
- **F4 [interaction, high, round 2]** Holding US orders and declining renewals costs more than SEA recovers. Four price-protection accounts hold open separator orders, and three renewals lapsed after discount requests. Price protection answered in writing releases the held orders.  
  Actors: us_customers, harbor_ridge. Data: `us_separator_orders_open.csv`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `events_log.csv#2026-10-22-26`
- **F5 [opportunity, high, round 1]** The US duty gap is large on the open separator book. Margin on the 11 open separator orders is about 31% at 5% duty against about 18% at 15%, so the 15% duty, not SEA demand, is the main case for SEA over the US.  
  Actors: trade_policy, harbor_ridge. Data: `us_separator_orders_open.csv`, `LEDGER:us_separators_at_5pct`, `LEDGER:us_separators_at_15pct`
- **F6 [interaction, high, round 2]** Price is the main US loss reason, at 89 of 235 losses and 42.9% of losses in the monthly series. SEA is at 0% duty and price parity, so its gap is service and local references, not tariffs.  
  Actors: trade_policy, us_competitor, sea_competitor. Data: `us_pipeline_deals.csv#summary`, `LEDGER:lost_on_price_share_pct_monthly`, `tariff_schedule.csv#Singapore-6`, `spearhead_market_comparison.csv#Price position against local competitors`
- **F7 [weakness, high, round 2]** The SEA budget has no deployable sales capacity. The Singapore sales lead is leaving for a rival with two key water-treatment accounts, and the commission and hiring freezes block replacement, so most spend cannot be committed in 2027.  
  Actors: sales_org, sea_customers. Data: `events_log.csv#2026-11-16-34`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`
- **F8 [weakness, high, round 2]** Brno backfill is not in place. Assembly headcount has fallen and two more fitters are on the leaver list, while the US line depends on the two transferred fitters. Recovery rests on hiring that has not started.  
  Actors: operations. Data: `headcount_monthly.csv#Brno`, `brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`
- **F9 [opportunity, medium, round 2]** Price protection is the cheapest US retention lever. It releases the held separator orders and may reduce further renewal losses, with no list-price cut.  
  Actors: harbor_ridge, us_customers. Data: `events_log.csv#2026-10-22-26`, `us_separator_orders_open.csv`
- **F10 [interaction, medium, round 2]** The distributor rebate for US volume growth is paid from the same international growth budget as SEA spend, so US support and the SEA spearhead compete for one pool.  
  Actors: harbor_ridge, sales_org. Data: `incentive_plan_2027.csv#Distributor rebate`, `decisions.csv#spearhead-southeast-asia`
- **F11 [opportunity, medium, round 2]** The duty tripwire for the spearhead choice is far off. US duty stands at 15.1% against the revisit line of 5%, and tariff-end odds sit below the 40% holding line, so the SEA choice is effectively locked for 2027.  
  Actors: trade_policy. Data: `decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `instruments.csv#tariffs-end-probability`, `events_log.csv#2026-11-15-33`

## Decision points

- **Whether to fix the SEA commission and accelerator design before any SEA hiring or tranche release** by End of February 2027, the end of the Dec 2026 to Feb 2027 window, on signal: Commission fix agreed; SEA quotas and new-hire pay in the plan
- **Whether to release the first SEA tranche and hire a replacement Singapore lead, or hold spend** by Month 6 of 2027, on signal: Brno holds at or above 400 h/week on the live series and a named HCMC Vireon reference exists
- **Whether to answer price protection in writing for the four accounts and release the held separator orders** by Within three months of the Harbor Ridge request (about February 2027), on signal: Four accounts keep orders on hold; Harbor Ridge presses for written confirmation
- **Whether to shift the remaining budget from US to SEA or keep it on US margin and Brno recovery** by Month 9 of 2027, with the 31-day trade-bulletin check each cycle, on signal: Duty stays at or above the 5% revisit line and tariff-end odds stay below 40%

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| Is Brno US separator assembly back at or above the 400 h/week tripwire? | brno_assembly_hours_weekly.csv (live weekly series, not the 2026-10-19 reading) | 400 h/week or more | Below 400 h/week but rising week on week | Below 400 h/week and falling | Two consecutive weeks at or above 400 h/week, or any further fitter resignation |
| Has the effective US duty rate on EU dosing-pump imports fallen below the 5% revisit line? | US trade bulletin (31-day cadence) | 15% or more | Between 5% and 15% | Below 5% | Below 5%, the decision's stated revisit point |
| Have US tariffs on EU goods ended within 12 months (prediction market)? | Prediction market price, public, daily | Below 40% | 40% to 70% | 70% or more | Above 70%, the proposal's revisit point |

## How to strengthen the move

- Fix the SEA commission and add an accelerator before any SEA hire; the current plan pays for North America.
- Answer price protection in writing for the four accounts to release the held orders and stop renewal losses.
- Start Brno backfill now and gate SEA tranches on the live hours series, not the stale reading.
- Gate SEA tranches on a named HCMC reference and a replacement Singapore lead, and secure Tampere support for SEA references.
- Ring-fence the distributor rebate from the SEA spearhead budget so the two stop competing.
- Lead SEA with bundled service and HCMC references, where price is at par and duty is 0%, not with tariff arguments.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 385,420,493 | +0.86M | +0.86M |
| After round 1 | 383,105,766 | -2.31M | -1.45M |
| After round 2 | 381,096,377 | -2.01M | -3.46M |
| After round 3 | 380,260,498 | -0.84M | -4.30M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +859,972 |
| 1 | harbor_ridge | `hr_effort_index` | +1,799,002 |
| 1 | sea_competitor | `sea_price_vs_local` | -302,099 |
| 1 | us_customers | `us_volume_change_pct` | -1,019,144 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -431,290 |
| 1 | sea_customers | `sea_volume_change_pct` | -816,499 |
| 1 | sales_org | `sales_effort_sea_index` | -973,413 |
| 1 | operations | `brno_us_hours_week` | +243,509 |
| 1 | vireon | `sea_spend_eur_m` | +467,424 |
| 1 | vireon | `us_spend_eur_m` | -1,282,218 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | harbor_ridge | `hr_effort_index` | +0 |
| 2 | us_competitor | `us_win_rate_pct` | -808,067 |
| 2 | sea_competitor | `sea_price_vs_local` | -176,682 |
| 2 | us_customers | `us_volume_change_pct` | +339,336 |
| 2 | sea_customers | `sea_volume_change_pct` | -662,189 |
| 2 | sales_org | `sales_effort_sea_index` | -440,610 |
| 2 | sales_org | `sea_volume_change_pct` | -321,516 |
| 2 | operations | `brno_us_hours_week` | -36,280 |
| 2 | vireon | `sea_spend_eur_m` | -954,465 |
| 2 | vireon | `us_spend_eur_m` | +1,051,084 |
| 3 | us_competitor | `us_win_rate_pct` | +0 |
| 3 | sea_competitor | `sea_volume_change_pct` | -498,533 |
| 3 | sea_customers | `sea_volume_change_pct` | +0 |
| 3 | sales_org | `sales_effort_sea_index` | -267,166 |
| 3 | sales_org | `sea_volume_change_pct` | +0 |
| 3 | vireon | `sea_spend_eur_m` | +1,113,909 |
| 3 | vireon | `us_spend_eur_m` | -1,184,089 |
| | **Total** | | **-4,300,023** |

By actor: sales_org -2.00M; sea_customers -1.48M; us_customers -1.11M; sea_competitor -0.98M; us_competitor -0.81M; vireon -0.79M; operations +0.21M; vireon_move +0.86M; harbor_ridge +1.80M

Lever effects: 33 valid, 1 invalid (97.1% valid); control tried 0 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 0 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: `sea_volume_change_pct` at [-13.2488, 13.2488] (revenue_margin_monthly.csv: largest |yoy| of SEA equipment revenue (complete quarters), 13.2%), `sales_effort_sea_index` at [70.0, 130.0] (ASSUMPTION SALES_EFFORT_BOUND (no data row)).

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,674,443; Southeast Asia EUR 1,114,284.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps US selling effort at or above today's level and pushes Vireon to grant price protection to the four accounts that asked. We will not shift effort to SEA, and we will press for a US quote review in Dec-Feb. (`company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-10-22-26`, `decisions.csv#spearhead-southeast-asia`)
- **Tallgrass Pump Works and other US local makers**: Hold US list prices and the 8-week lead-time offer through Feb 2027. Sales leads target Vireon-quoted US pump and separator deals where price or lead time decided the outcome. No SEA entry; monitor the Singapore build-out. (`events_log.csv#2026-05-14-13`, `events_log.csv#2026-11-16-34`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Price position against local competitors`, `decisions.csv#spearhead-southeast-asia`)
- **Regional pump makers in Southeast Asia**: Within 90 days, the Singapore sales lead and regional distributor manager lock in multi-year service-bundle deals with top water-treatment and food-processing accounts in Singapore, Jakarta and Ho Chi Minh City. We hold list price at par and add bundled service, which widens Vireon's relative price gap. (`company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: Within three months, US purchasing and operations ask Vireon for price protection for the four open-order accounts that requested it (Juniper Reach Poultry, Brindlemoor, Juniper Reach Wastewater, Rushholt). We hold open separator orders for those accounts until Vireon answers, and we decline list-price renewals for Rookmere, Fenmoor and Garnetholt unless a discount is offered. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `decisions.csv#spearhead-southeast-asia`)
- **Water utilities and food processors in Southeast Asia**: Over Dec 2026 to Feb 2027, our procurement teams in Singapore, Jakarta and Ho Chi Minh City shortlist the regional pump maker with a Ho Chi Minh City service centre and require local service references before awarding Vireon SEA tenders. We also extend evaluation timelines. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `events_log.csv#2026-11-16-34`)
- **Trade policy and regulators (US, EU, ASEAN)**: No change to US duty rates (15% on process equipment and pumps) and no new SEA tariff measure in the next three months. Hold the current settings and publish the trade-bulletin check at the 31-day cadence. (`decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariffs-end-probability`, `events_log.csv#2026-11-15-33`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`)
- **Vireon's sales organisation (sales director and regional teams)**: In Dec 2026 to Feb 2027, the sales org shifts selling time toward North American deals, where the 1.5x accelerator and the director's 60% US-bookings bonus pay. SEA teams keep working existing Singapore pipeline at reduced effort, and new SEA hiring waits for a commission fix. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Executive long-term incentive`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations restores Brno US separator assembly above the 400 h/week tripwire by transferring two experienced fitters from other Brno lines to US separator lines from December, and starts backfill hiring in Brno. Tampere engineers are not reassigned to SEA application engineering until Brno is stable. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `meetings.csv#brno-capacity`)

*World update:* The SEA spearhead is effectively unfunded in practice. Sales incentives, Brno capacity and Tampere engineering all pull effort toward the US. Price protection and held orders weaken US renewals and volume. Local SEA rivals bundle service and wait for Vireon to prove references. The 15.1% US duty stays armed, and tariff-end odds sit at 27%.
- Chain harbor_ridge -> us_customers -> sales_org -> sea_customers: Harbor Ridge pushes price protection, and four accounts ask for it. US buyers hold open orders and refuse list renewals. Sales time then shifts to North America, where the accelerator pays, so SEA tenders lose effort and face reference checks.
- Chain sales_org -> sea_customers -> sea_competitor: Flat SEA quotas and six months without commission for new hires freeze hiring. Tenders then stall, and the local rival locks in bundled service deals, widening Vireon's relative price gap.
- Chain operations -> trade_policy: Brno is at 376 h against the 400 h tripwire. Operations moves two fitters to US lines, so Tampere engineers stay on US support. The SEA application-engineering spend is then delayed, while duty settings stay unchanged.

*Surprise for next round:* A third Brno separator fitter resigns in December, dropping US assembly hours further and forcing Operations to pull Tampere engineers into US assembly support. (plausible because: Brno headcount shows 5 leavers in 2026-11 and fitters on US orders already fell to 10.)

*Vireon responds:* Hybrid: SEA at EUR 4M, EUR 2M to US separator margin and Brno recovery, price protection for four accounts.. Change course if: Effective US duty falls below 5% (revisit trigger), or Brno hours hold above 400 for four straight weeks; then shift remaining spend to SEA.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps US selling effort at index 110 through Feb 2027, pushes Vireon to grant price protection to the four accounts (Juniper Reach Poultry, Brindlemoor, Juniper Reach Wastewater, Rushholt), and requests a US quote review in Dec-Feb. We will not shift effort to SEA and will not promote the SEA spearhead to US customers. (`company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices and the 8-week lead-time offer through Feb 2027, and sales leads focus on open Vireon-quoted US pump and separator deals where price or lead time decides. No SEA entry; monitor the Singapore build-out. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `spearhead_market_comparison.csv#Price position against local competitors`)
- **Regional pump makers in Southeast Asia**: Within 90 days, our Singapore sales lead and regional distributor manager sign multi-year service-bundle deals with top water-treatment and food-processing accounts in Singapore, Jakarta and Ho Chi Minh City. We hold list price at par and add bundled service. (`company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Existing presence`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: Within three months, US purchasing and operations keep the four price-protection accounts' open separator orders on hold until Vireon confirms protection in writing. We release them once confirmed. We keep declining list-price renewals for Rookmere, Fenmoor and Garnetholt unless Vireon offers a discount. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Our Singapore, Jakarta and Ho Chi Minh City procurement teams shortlist the regional pump maker with a Ho Chi Minh City service centre from Dec 2026 to Feb 2027, require local service references before awarding any Vireon SEA tender, and extend evaluation timelines. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Existing presence`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold current US duty settings (15% on EU process equipment and pumps) and no new SEA tariff measure through the next three months. Keep publishing the trade-bulletin check on its 31-day cadence. (`instruments.csv#tariff-rate`, `instruments.csv#tariffs-end-probability`, `events_log.csv#2026-11-15-33`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's sales organisation (sales director and regional teams)**: Over Dec 2026 to Feb 2027, the sales org shifts selling time toward North American deals. SEA teams keep working the existing Singapore pipeline at reduced effort, and new SEA hiring waits for a commission fix. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations keeps Brno US separator recovery as the first priority. Transfer two experienced fitters to US lines from December, start backfill hiring in Brno now, and use Tampere engineers for US assembly support only. No Tampere engineers go to SEA application engineering until Brno holds above 400 h/week. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `events_log.csv#2026-09-25-21`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `meetings.csv#brno-capacity`)

*World update:* SEA spearhead is effectively unfunded: sales incentives pull effort to North America, Brno US hours sit at 376 h below the 400 h tripwire, and Tampere engineers are held for US assembly. Price protection and held orders weaken US renewals, while SEA rivals lock in bundled service and HCMC references.
- Chain sales_org -> sea_customers -> sea_competitor: Reduced SEA selling effort and a hiring freeze thin the Singapore pipeline, so SEA buyers shortlist the local HCMC-centre maker, which then locks multi-year bundles before Vireon can build references.
- Chain operations -> sales_org -> sea_customers: Brno fitter losses pull Tampere engineers into US assembly, so SEA application engineering and local references stay missing, which is the reference gap buyers now require.
- Chain us_customers -> harbor_ridge -> us_competitor: Held separator orders and declined list renewals reduce US volume while Harbor Ridge keeps effort on the same accounts; Tallgrass then targets Vireon-quoted deals on price and 8-week lead time.
- Chain trade_policy -> us_competitor -> us_customers: The 15.1% duty stays armed, keeping Vireon's US price disadvantage; Tallgrass exploits price and lead time, and price-protection requests grow.

*Surprise for next round:* The Singapore sales lead, who holds the existing SEA accounts, leaves for the SEA rival and takes two key water-treatment accounts with them in January 2027. (plausible because: SEA hires earn nothing for six months and quotas carry no accelerator, so the Singapore team has weak incentives to stay while the rival is signing bundles with the same accounts.)

*Vireon responds:* Move the remaining EUR 2M from US to SEA from month 6, released in tranches once Brno holds above 400 h/week and a replacement Singapore lead is hired.. Change course if: Brno stays below 400 h/week for two more weeks, or the effective US duty falls below 5% (the proposal's stated revisit trigger), or SEA references are not secured within two quarters.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge holds US selling effort at index 110 through Feb 2027 and does not shift effort to SEA. We press Vireon in writing to confirm price protection for the four accounts so held orders release, and we request the US quote review in Dec-Feb. (`company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `events_log.csv#2026-10-22-26`, `decisions.csv#spearhead-southeast-asia`)
- **Tallgrass Pump Works and other US local makers**: Hold US list prices and the 8-week lead-time offer through Feb 2027. Tallgrass sales leads target Vireon-quoted US deals and the accounts Vireon has held or declined to renew: Juniper Reach Poultry, Brindlemoor, Juniper Reach Wastewater, Rushholt, Rookmere, Fenmoor, Garnetholt. No SEA entry; monitor the Singapore build-out. (`us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: Within 90 days, our Singapore sales lead and regional distributor manager sign multi-year service-bundle deals with top water-treatment and food-processing accounts in Singapore, Jakarta and Ho Chi Minh City. We hold list price at par, keep the HCMC service centre as the local reference, and offer bundled service to accounts Vireon is courting. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `incentive_plan_2027.csv#Southeast Asia quotas`, `spearhead_market_comparison.csv#Price position against local competitors`)
- **Vireon's US customers (water utilities, food processors)**: Vireon's US customers keep the four price-protection accounts' open separator orders on hold until Vireon confirms protection in writing, and keep declining list-price renewals for Rookmere, Fenmoor and Garnetholt unless a discount is offered. We hold these positions through Feb 2027 and reassess at the three-month mark. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `decisions.csv#spearhead-southeast-asia`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Jakarta and HCMC procurement keep the regional pump maker with an HCMC service centre shortlisted through Feb 2027. We require local service references before any Vireon SEA award and extend evaluations. We will not award Vireon SEA tenders until a named Vireon reference exists in HCMC. (`incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-02-01-11`, `assumptions.csv#sea-demand`, `company_profile.csv#Southeast Asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duty settings at 15% on EU process equipment and pumps, impose no new SEA tariff measure, and publish the trade-bulletin check on its 31-day cadence through the next three months (Dec 2026 to Feb 2027). (`decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `instruments.csv#tariffs-end-probability`, `assumptions.csv#us-tariffs-stay-high`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org keeps shifting selling time to North American deals through Dec 2026 to Feb 2027. SEA teams work the existing Singapore pipeline at reduced effort, with no new SEA hiring until a commission fix is agreed. Effort is held at 65 on the SEA index from month 6. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations keeps Brno US separator recovery as first priority. Brno starts backfill hiring for the fitters now, and the two transferred fitters stay on US lines from December. Tampere engineers support US assembly only, with no SEA application engineering until Brno holds above 400 h/week. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `events_log.csv#2026-09-25-21`, `headcount_monthly.csv#Brno`, `meetings.csv#brno-capacity`)

*World update:* The SEA spearhead is effectively unfunded in practice. Sales incentives and Brno's 376 h/week pull effort to the US, and Tampere engineers are held there. Price protection and held orders weaken US renewals. SEA rivals lock in bundled service and HCMC references while Vireon's tariff advantage persists.
- Chain sales_org -> sea_customers -> sea_competitor: Bonus and accelerator pay only on US bookings, and new SEA hires earn nothing for six months. SEA effort drops, so tenders stall pending references, and rivals lock in top accounts first.
- Chain operations -> sea_customers -> sales_org: Brno below 400 h/week holds Tampere engineers on US assembly. With no SEA application engineering or local references, buyers keep the HCMC-centre rival shortlisted, which lowers the case for SEA hiring.
- Chain us_customers -> harbor_ridge -> us_competitor: Customers hold open separator orders for four accounts until price protection is confirmed. Harbor Ridge's 23% commission falls with held list value, while Tallgrass targets the same held and declined accounts.
- Chain trade_policy -> us_competitor -> us_customers: The 15.1% US duty stays armed, so Vireon's price gap persists. Tallgrass's 8-week lead time and price hold win Vireon-quoted deals, and customers hold the orders that protection would release.

*Vireon responds:* Rebalance: EUR 4M stays in SEA, gated on a named HCMC reference. EUR 2M goes to US separator margin and Brno recovery from month 9.. Change course if: Effective US duty falls below 5% (the proposal's revisit trigger), or Brno stays below 400 h for another month, or a named HCMC reference is secured early.
