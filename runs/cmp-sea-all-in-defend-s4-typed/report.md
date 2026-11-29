# Proven Play debrief: Southeast Asia as the 2027 spearhead market, plus a no-budget defence of the US base through Harbor Ridge

Run `cmp-sea-all-in-defend-s4-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 4.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** The no-budget US defence is unfunded. Harbor Ridge joint selling and the 3% rebate start only if Vireon funds them in writing, while list price is held. Joint selling on price-lost deals is unlikely to start in December.  
  Actors: harbor_ridge, us_customers. Data: `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `decisions.csv#spearhead-southeast-asia`
- **F2 [weakness, high, round 1]** Price protection on the four open separator orders cuts margin. The ledger gap across the 11 open separators is material, and Vireon as importer of record carries that cost, so the no-budget defence is not free.  
  Actors: us_customers, operations. Data: `us_separator_orders_open.csv`, `company_profile.csv#Harbor Ridge commercial model`, `LEDGER:us_separators_at_5pct`, `LEDGER:us_separators_at_15pct`
- **F3 [interaction, high, round 1]** SEA tenders require named local service staff, a service SLA and two references before award. The SEA budget is 2027 spend, so the Dec–Feb shortlist closes first, while Q1 hiring is deprioritised and new hires carry no commission.  
  Actors: sea_customers, sales_org, sea_competitor. Data: `events_log.csv#2026-11-16-34`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`
- **F4 [weakness, high, round 1]** Harbor Ridge zeroed its rebate accrual and cut US separator pursuit on the four open accounts, then routed that pursuit to a second pump principal. The joint pipeline Vireon was relying on is withdrawn.  
  Actors: harbor_ridge, us_competitor. Data: `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`
- **F5 [weakness, high, round 1]** Four separator buyers hold release orders until written price protection, refuse list-price renewals, and plan to share discounted terms with peers. Tallgrass quotes the same accounts at 8-week lead times.  
  Actors: us_customers, us_competitor. Data: `events_log.csv#2026-10-22-26`, `us_separator_orders_open.csv`, `events_log.csv#2026-05-14-13`
- **F6 [weakness, high, round 1]** Brno US hours were 376, below the 400 tripwire, yet the decision record and instrument still show 410 from October. Price protection stays blocked until hours recover, and backfill is the only path back.  
  Actors: operations, us_customers. Data: `brno_assembly_hours_weekly.csv`, `instrument_readings.csv#brno-assembly-hours-4`, `decisions.csv#brno-assembly`
- **F7 [weakness, medium, round 2]** Two service contracts lapsed after discount requests. Frozen US field service, at 27 heads, cannot support list-price renewals elsewhere, so renewal leakage is likely to continue.  
  Actors: us_customers, operations. Data: `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `headcount_monthly.csv#US field service (remote)`
- **F8 [opportunity, medium, round 1]** Price is the main US loss driver: 42.9% of monthly lost deals and 89 of 235 losses overall. Tallgrass attacks the same accounts, so joint selling is likely to recover little net.  
  Actors: us_competitor, sales_org. Data: `us_pipeline_deals.csv#summary`, `LEDGER:lost_on_price_share_pct_monthly`, `events_log.csv#2026-05-14-13`, `instruments.csv#lost-on-price`
- **F9 [interaction, medium, round 1]** The 15% US duty reading is armed, but the decision's 5% tripwire and the instrument's 10% revisit point disagree. The SEA revisit trigger is ambiguous, and the tariff-end probability has drifted.  
  Actors: trade_policy, sales_org. Data: `decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `events_log.csv#2026-11-15-33`, `LEDGER:tariffs_end_probability_pct`
- **F10 [opportunity, medium, round 2]** The SEA case does not depend on US tariffs. Singapore and Vietnam EU-made pumps and separators are at 0%, so Vireon can compete on service rather than price against regional makers holding at par.  
  Actors: trade_policy, sea_customers. Data: `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Existing presence`

## Decision points

- **Commit SEA shortlist terms (named local service staff, service SLA, two SEA references) or accept that Vireon drops off the Dec–Feb tender shortlist.** by Before the Dec 2026–Feb 2027 tender shortlist stage, on signal: Shortlist invitation from Singapore, Jakarta and Ho Chi Minh City procurement
- **Release or refuse written price protection on the four open separator accounts.** by End of December 2026, the buyers' stated deadline, on signal: Weekly Brno US hours reaching at or above 400
- **Fund Harbor Ridge joint selling and the rebate in writing, or stop counting on the US defence.** by End of December 2026, on signal: Written Harbor Ridge joint-selling and rebate terms, or continued pursuit cuts
- **Move US separator assembly from Brno to Tampere.** by When Brno weekly US hours stay below 400, on signal: Weekly Brno US assembly hours from brno_assembly_hours_weekly.csv
- **Settle one spearhead revisit threshold and set the SEA revisit trigger.** by Next US tariff bulletin reading, on signal: Tariff bulletin reading against the 5% and 10% thresholds

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| Do weekly Brno US separator assembly hours hold at or above 400? | brno_assembly_hours_weekly.csv | At or above 400 each week | Below 400 in a single week | Below 400 for consecutive weeks, triggering the move to Tampere | Any week below 400 |
| What tariff does the US charge on EU process equipment? | The US trade bulletin | Below 10 | 10 to 15 | 15 or more | Tariff reaches 10% |
| What share of lost US deals has price as the loss reason? | Joint pipeline with Harbor Ridge, internal | 35 or more | 25 to 35 | Below 25 | Below 20% (proposal) |
| Does Vireon name local service staff, a service SLA and two SEA references in writing before shortlist? | Singapore, Jakarta and Ho Chi Minh City tender documents | All three committed in writing | Some but not all three committed | None committed | Before the shortlist stage of the Dec 2026–Feb 2027 tender |

## How to strengthen the move

- Correct the decision record: replace the stale 410 reading with the 376 reading against the 400 tripwire before any leadership vote.
- Reconcile the tariff trigger: pick one threshold (5% in the decision or 10% in the instrument) and write it into the decision.
- Fund the US defence only against written Harbor Ridge joint-selling and rebate terms; otherwise do not spend on it.
- Pull SEA tender commitments (local service staff, SLA, references) into the plan now, rather than relying on 2027 budget timing.
- Track the tariff-end probability drift alongside the tariff bulletin, since it weakens the SEA-over-US case if it ends.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 385,420,493 | +0.86M | +0.86M |
| After round 1 | 379,666,272 | -5.75M | -4.89M |
| After round 2 | 376,942,274 | -2.72M | -7.62M |
| After round 3 | 374,933,089 | -2.01M | -9.63M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +859,972 |
| 1 | harbor_ridge | `hr_effort_index` | +819,512 |
| 1 | us_competitor | `us_win_rate_pct` | -1,412,068 |
| 1 | sea_competitor | `sea_volume_change_pct` | -621,437 |
| 1 | us_customers | `us_volume_change_pct` | -2,059,769 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -517,548 |
| 1 | sea_customers | `sea_volume_change_pct` | -1,072,199 |
| 1 | sales_org | `sales_effort_sea_index` | -631,133 |
| 1 | sales_org | `us_win_rate_pct` | +496,586 |
| 1 | operations | `brno_us_hours_week` | +8,414 |
| 1 | vireon | `sea_spend_eur_m` | +421,756 |
| 1 | vireon | `us_spend_eur_m` | -1,186,334 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | harbor_ridge | `hr_effort_index` | -1,784,577 |
| 2 | harbor_ridge | `us_volume_change_pct` | -19,264 |
| 2 | us_competitor | `us_win_rate_pct` | -870,787 |
| 2 | sea_competitor | `sea_volume_change_pct` | -344,670 |
| 2 | sea_customers | `sea_volume_change_pct` | +172,335 |
| 2 | sales_org | `us_win_rate_pct` | -217,697 |
| 2 | vireon | `us_spend_eur_m` | +1,038,871 |
| 2 | vireon | `sea_spend_eur_m` | -698,210 |
| 3 | harbor_ridge | `hr_effort_index` | -733,500 |
| 3 | harbor_ridge | `us_volume_change_pct` | +0 |
| 3 | us_competitor | `us_win_rate_pct` | -708,479 |
| 3 | sea_competitor | `sea_volume_change_pct` | -333,887 |
| 3 | sales_org | `us_win_rate_pct` | +177,120 |
| 3 | operations | `brno_us_hours_week` | +0 |
| 3 | vireon | `us_spend_eur_m` | -1,211,027 |
| 3 | vireon | `sea_spend_eur_m` | +800,587 |
| | **Total** | | **-9,627,433** |

By actor: us_competitor -2.99M; us_customers -2.58M; harbor_ridge -1.72M; sea_competitor -1.30M; sea_customers -0.90M; vireon -0.83M; sales_org -0.18M; operations +0.01M; vireon_move +0.86M

Lever effects: 32 valid, 0 invalid (100.0% valid); control tried 0 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 3 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: `us_volume_change_pct` at [-10.1, 10.1] (harbor_ridge_monthly.csv#quarter_volume_growth_yoy_pct: largest |quarter yoy|, 10.1%), `hr_effort_index` at [89.9, 110.1] (as US volume (hr_effort_index scales US volume 1:1): harbor_ridge_monthly.csv, 10.1 points).

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,334,882; Southeast Asia EUR 1,217,966.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge will hold list price on all US deals, not discount. It will run joint selling on the four price-protection accounts only if Vireon funds it, and it will push for the 3% rebate on US growth to be paid in 2027 from the international growth budget. Effort stays at today's level until those terms are agreed. (`company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `decisions.csv#spearhead-southeast-asia`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds its US list prices through Q1 2027 and does not follow any further increase. Sales targets the accounts Vireon's Harbor Ridge is quoting, leading with 8-week lead times and firm pricing. Quoting starts this week, with the sales director owning the target list. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `decisions.csv#spearhead-southeast-asia`)
- **Regional pump makers in Southeast Asia**: Within Dec 2026 to Feb 2027, hold SEA list prices at par and do not cut. Tie Jakarta and Ho Chi Minh City distributors to service-level commitments, and book application-engineering support for local water-utility tenders before Vireon's 2027 spend arrives. (`events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: As the four open separator buyers (Juniper Reach Poultry, Brindlemoor, Juniper Reach Wastewater, Rushholt), we hold separator release orders until Vireon grants written price protection. We refuse list-price service renewals and seek discounted or price-protected terms, then share our terms with peers in December to January. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `decisions.csv#spearhead-southeast-asia`, `company_profile.csv#Harbor Ridge commercial model`)
- **Water utilities and food processors in Southeast Asia**: Procurement leads in Singapore, Jakarta and Ho Chi Minh City will run a formal tender for the next dosing-pump and separator purchases (Dec 2026 to Feb 2027). Vireon makes the shortlist only if it names local service staff, a service response SLA and two SEA references. We keep two local rivals in the same process. (`events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duty on EU process equipment and pumps at 15% with no change in the next three months. Keep Singapore and Vietnam EU-made pump and separator tariffs at 0% under existing trade agreements. Re-check the US tariff bulletin at its 31-day cadence. (`spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `instruments.csv#tariff-rate`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-15-33`)
- **Vireon's sales organisation (sales director and regional teams)**: From December 2026, regional sales redirect pipeline time to North America: joint deal reviews with Harbor Ridge on price-lost bids, and Singapore keeps existing accounts while SEA hiring and new-account pursuit are deprioritised for Q1 2027. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Southeast Asia quotas`, `company_profile.csv#Harbor Ridge commercial model`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations will hold US separator volume to Brno only while Brno hours stay workable. Brno (Aino Niemi) backfills the two departing separator fitters by Jan 2027 and ring-fences US assembly hours. US field service stays frozen. Harbor Ridge joint-selling and list-price renewals are accepted only where field-engineer coverage holds. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `headcount_monthly.csv#US field service (remote)`, `meetings.csv#brno-capacity`, `company_profile.csv#Harbor Ridge commercial model`)

*World update:* By late Nov 2026 the no-budget US defence stalls. Harbor Ridge holds list and effort until joint selling and the rebate are funded. Four separator buyers hold releases, and Tallgrass quotes the price-lost accounts. SEA tenders demand local service Vireon cannot fund before 2027, and sales incentives pull effort to the US.
- Chain harbor_ridge -> us_customers -> us_competitor: Harbor Ridge holds list price, so four separator buyers hold releases and seek price protection. Tallgrass targets the same quoted accounts with 8-week lead times and firm pricing, compounding the volume loss.
- Chain us_customers -> harbor_ridge -> operations: Slower US release dates cut Harbor Ridge's 23% commission on list value, weakening its incentive to add effort. Operations then ring-fences Brno hours for US orders, which cuts margin further if price protection is granted.
- Chain sales_org -> sea_customers -> sea_competitor: The incentive plan pays only in North America and gives SEA new hires no commission for six months, so SEA pursuit slows. Tender buyers then shortlist without Vireon, and the SEA rival locks distributors and references.
- Chain us_customers -> operations -> us_customers: Customers decline list-price renewals and let contracts lapse, while frozen US field service cannot guarantee coverage. The lapses reinforce buyers' discount demands.

*Surprise for next round:* Harbor Ridge reduces US pursuit on the four open separator accounts and opens talks with a second pump line principal, citing zero rebate accrual. (plausible because: Rebate paid zero in each of the last six months, US volume fell in four of six, and Harbor Ridge already says effort stays flat until terms are agreed.)

*Vireon responds:* Split the EUR 6M: EUR 2M to US defence, EUR 4M to SEA. Give price protection to the four separator accounts only as Brno hours recover.. Change course if: Brno hours stay below 400 for another 4 weeks, or Harbor Ridge rejects the funded joint-selling terms by end-Dec. Shift the EUR 2M back to SEA if a Singapore or Jakarta tender shortlists Vireon. Revisit the US spearhead if the effective US duty falls below 5%.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps list price on all US deals and cuts pursuit on the four open separator accounts. Effort returns toward baseline. Joint selling and the 3% rebate stay off until Vireon funds them in writing. Talks with a second pump principal continue. (`company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass quotes the Harbor Ridge price-lost accounts this week with 8-week lead times and firm pricing. We hold US list through Q1 2027 and do not follow Vireon's further increases. The sales director owns the target list and starts with the four open separator accounts. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`, `spearhead_market_comparison.csv#Price position against local competitors`, `instruments.csv#lost-on-price`)
- **Regional pump makers in Southeast Asia**: From March 2027, hold SEA list prices at par and do not cut. Tie the Jakarta and Ho Chi Minh City distributors to written service-level commitments, and book our application engineers for the local water-utility tenders before Vireon's 2027 spend arrives. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_market_comparison.csv#Existing presence`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-16-34`)
- **Vireon's US customers (water utilities, food processors)**: Our four separator buyers (Juniper Reach Poultry, Brindlemoor, Juniper Reach Wastewater, Rushholt) keep release orders on hold until Vireon gives written price protection. We keep refusing list-price service renewals, and in Dec 2026 to Jan 2027 we share our terms with peers. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Jakarta and Ho Chi Minh City procurement runs the Dec 2026 to Feb 2027 tender with two local rivals kept in. Vireon is shortlisted only if it names local service staff, a service response SLA and two SEA references. We move award volume to rivals if these are not committed by the shortlist stage. (`incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Existing presence`, `assumptions.csv#sea-demand`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duty on EU process equipment and pumps at 15% for the next three months (Dec 2026 to Feb 2027). Make no tariff change. Re-check the US tariff bulletin at its 31-day cadence and report the reading to Vireon. (`spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `events_log.csv#2026-11-15-33`)
- **Vireon's sales organisation (sales director and regional teams)**: From December 2026, regional sales move pipeline time to US price-lost bids through joint deal reviews with Harbor Ridge, and Tallgrass-quoted accounts are prioritised. No list-price cuts. SEA effort stays at current levels, limited to existing Singapore accounts, with no new SEA hiring or pursuit in Q1 2027. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `spearhead_market_comparison.csv#Existing presence`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Aino Niemi backfills the two departing Brno separator fitters by Jan 2027 and ring-fences US assembly hours. Operations keeps US separator volume in Brno only while weekly Brno US hours stay at or above 400. US field service stays frozen. Price protection for the four separator accounts is released only as Brno hours recover. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `meetings.csv#brno-capacity`, `headcount_monthly.csv#US field service (remote)`)

*World update:* By late Nov 2026 the no-budget US defence stalls: Harbor Ridge holds list and cuts separator pursuit, four buyers hold releases, and Tallgrass quotes price-lost accounts. Brno US hours are 376, below the 400 tripwire, so price protection is blocked. SEA tenders need local service Vireon has not funded.
- Chain harbor_ridge -> us_competitor -> us_customers: Harbor Ridge cuts pursuit on the four separator accounts, Tallgrass quotes them with 8-week lead times, and the buyers hold releases, so the US base loses volume on several fronts at once.
- Chain operations -> us_customers -> harbor_ridge: Withholding price protection until Brno hours recover keeps the four buyers on hold. Harbor Ridge reads the stall as no return on effort and pulls back further, while peer sharing in Dec to Jan widens the hold.
- Chain sales_org -> sea_customers -> sea_competitor: Incentives weighted to US bookings and the NA-only accelerator pull effort away from SEA. Jakarta and HCMC hiring is deprioritised, so Vireon fails the shortlist gate while rivals lock in local service.
- Chain harbor_ridge -> incentive_plan_2027 -> sea_budget: The 3% rebate Harbor Ridge wants in 2027 is paid from the international growth budget, the same pool as the EUR 6M SEA spearhead. Funding the US defence therefore draws on the SEA budget.
- Chain trade_policy -> us_competitor -> harbor_ridge: The 15% US duty hold keeps Vireon's EU-made price above local makers, so Tallgrass keeps the price edge and Harbor Ridge has less reason to push Vireon separators.

*Surprise for next round:* In Jan 2027 Harbor Ridge signs a term sheet with the second pump principal and moves pursuit of the four open separator accounts to it, withdrawing the joint pipeline Vireon was relying on. (plausible because: Harbor Ridge already opened talks citing zero rebate accrual, and rebate has accrued zero every month from June to November, so it has a clear reason to switch principals.)

*Vireon responds:* Shift the EUR 2M US allocation to Southeast Asia and hold US list price without defence spend until Brno hours recover.. Change course if: Brno US hours reach at least 400 for consecutive weeks, or Harbor Ridge restores joint selling and the 3% rebate in writing, or the US duty falls below 5%.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps list price on Vireon US deals, withholds further effort on Vireon separator lines (cut to 80 from month 3), and routes separator pursuit to the second pump principal under its January term sheet. Vireon pump effort continues only at list. Restoring effort requires written joint-selling and rebate funding. (`harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `events_log.csv#2026-10-22-26`, `decisions.csv#spearhead-southeast-asia`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass sales director makes the four open separator accounts (Juniper Reach Poultry, Brindlemoor, Juniper Reach Wastewater, Rushholt) the first targets. Quote now with 8-week lead times and firm pricing, hold US list through Q1 2027, and do not follow Vireon's further increases. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: Hold SEA list prices at par from December 2026 to February 2027 with no cuts. Sign written service-level commitments with the Jakarta and Ho Chi Minh City distributors. Book our application engineers for the Singapore, Jakarta and HCMC utility tenders before Vireon's 2027 spend arrives. (`events_log.csv#2026-02-01-11`, `events_log.csv#2025-11-12-10`, `spearhead_market_comparison.csv#Existing presence`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`)
- **Vireon's US customers (water utilities, food processors)**: Over Dec 2026 to Feb 2027 we keep our four separator release orders on hold and keep refusing list-price service renewals. We ask Vireon for written price protection by end-December. If none arrives, Juniper Reach Poultry, Brindlemoor, Juniper Reach Wastewater and Rushholt start sharing discounted terms with peers in January and move separator pursuit toward other suppliers. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `company_profile.csv#Harbor Ridge commercial model`)
- **Water utilities and food processors in Southeast Asia**: Run the Dec 2026 to Feb 2027 formal tender in Singapore, Jakarta and Ho Chi Minh City with two local rivals kept in. Shortlist Vireon only if it names local service staff, a service response SLA and two SEA references in writing. Keep our existing -4% volume shift to rivals and do not add a further one before the shortlist stage. (`spearhead_budget.csv#Application engineering for local water utilities`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `company_profile.csv#Southeast Asia`, `events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duty on EU process equipment and pumps at 15% through Feb 2027 with no tariff change. Keep Singapore and Vietnam EU-made pump and separator tariffs at 0%. Report each 31-day US tariff bulletin reading to Vireon. (`spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `instruments.csv#tariff-rate`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-15-33`)
- **Vireon's sales organisation (sales director and regional teams)**: Regional sales move pipeline time to Tallgrass-quoted US price-lost bids, quoting Vireon direct at list (no cuts) where Brno coverage holds. SEA stays limited to existing Singapore accounts, with no new hires or new-account pursuit in Q1 2027. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `company_profile.csv#Harbor Ridge commercial model`, `spearhead_market_comparison.csv#Existing presence`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Aino Niemi backfills the two departing Brno separator fitters by Jan 2027 and ring-fences US assembly hours. Brno keeps US separator volume only while weekly US hours are at or above 400. If they stay below 400, operations moves US separator assembly to Tampere. US field service stays frozen. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `meetings.csv#brno-capacity`, `headcount_monthly.csv#US field service (remote)`, `sites.csv#United States`)

*World update:* Nov 2026: Harbor Ridge holds list and cuts separator pursuit, four buyers hold releases, Tallgrass quotes price-lost accounts, and Brno US hours sit at 376 against the 400 tripwire. SEA tenders need local service Vireon has not funded. No surprise this round.
- Chain sales_org -> sea_customers -> sea_competitor: SEA hiring and new-account pursuit are deprioritised for Q1 2027, while the tender demands named local staff and an SLA. Vireon cannot show them before shortlist, so rivals keep the award volume.
- Chain operations -> us_customers -> harbor_ridge: Brno hours at 376 block price protection. The four separator buyers keep releases on hold, and Harbor Ridge cuts pursuit and moves the accounts to a second principal.
- Chain harbor_ridge -> us_competitor -> sales_org: Zero rebate accrual leaves Harbor Ridge on commission only, so it holds list and effort. Tallgrass takes the price-lost accounts at 8-week lead times while sales effort is pulled to US bookings with a 1.5x accelerator.
- Chain us_customers -> us_service_renewals -> trade_policy: Refused list-price renewals and lapsed discount requests erode service revenue, while the 15% duty holds and keeps Vireon priced above local US makers.

*Vireon responds:* Split EUR 6M: EUR 2M to US defence via Harbor Ridge joint selling and rebate funding; EUR 4M to SEA. Hold US list; release price protection only when Brno weekly hours reach 400.. Change course if: Brno weekly US hours stay below 400 for two more weeks, moving assembly to Tampere, or Harbor Ridge does not sign funded joint selling within 60 days; then shift the US EUR 2M back to SEA.
