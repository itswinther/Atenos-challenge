# Proven Play debrief: Southeast Asia as the 2027 spearhead market, plus a no-budget defence of the US base through Harbor Ridge

Run `cmp-sea-all-in-defend-s6-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 6.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** Price protection on the four open separators costs margin: LEDGER shows far less margin at 15% duty than at 5%. Harbor Ridge accepts protection only if list is held, so the defence cannot offer protection and keep list-based commission without a trade-off.  
  Actors: harbor_ridge, us_customers. Data: `events_log.csv#2026-10-22-26`, `company_profile.csv#Harbor Ridge commercial model`, `LEDGER:us_separators_at_5pct`, `LEDGER:us_separators_at_15pct`
- **F2 [weakness, high, round 1]** Price drives US losses: 89 of 235 lost deals, with a monthly price share of 42.9%, above the 35% holding line. The no-budget defence has no lever on price beyond joint selling, so the main loss driver is only partly addressed.  
  Actors: us_competitor, harbor_ridge. Data: `us_pipeline_deals.csv#summary`, `instruments.csv#lost-on-price`, `LEDGER:lost_on_price_share_pct_monthly`
- **F3 [weakness, high, round 1]** The Brno tripwire is breached in the data: 376 hours against the 400 tripwire, yet the decision still reads Armed on a stale 410 reading. The Tampere contingency may start late because governance follows the recorded value.  
  Actors: operations. Data: `decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `LEDGER:brno`, `LEDGER:instrument_drift`
- **F4 [interaction, high, round 2]** The EUR 6M SEA budget is fully allocated, including EUR 2.5M for sales expansion, but the sales plan cuts SEA selling time further and adds no hires. Flat quotas and no new-market accelerator give no reason to build SEA capacity.  
  Actors: sales_org, sea_customers. Data: `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `decisions.csv#spearhead-southeast-asia`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#New-market accelerator`
- **F5 [interaction, high, round 3]** Brno lead-time slippage is the hidden link: the joint-selling pitch depends on 8-week lead times. Harbor Ridge has said it will cut its effort on Vireon deals by 10 index points from month 3 if lead times slip, which would move effort to Tallgrass.  
  Actors: operations, harbor_ridge, us_competitor. Data: `decisions.csv#brno-assembly`, `harbor_ridge_monthly.csv#last6`
- **F6 [interaction, medium, round 1]** The Harbor Ridge 3% growth rebate is paid from the international growth budget, which the spearhead proposal reallocates. The rebate is zero in every recent month, so the distributor's growth incentive is unfunded if the budget moves to SEA.  
  Actors: harbor_ridge, sales_org. Data: `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`
- **F7 [weakness, medium, round 2]** Holding list on service renewals causes lapses: two cited US service contracts lapsed after discount requests. The renewal rate is at risk as Tallgrass offers alternatives.  
  Actors: us_customers, us_competitor. Data: `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `LEDGER:service_renewals`
- **F8 [weakness, medium, round 1]** The SEA gap is local service, not tariff: Singapore and Vietnam tariffs are 0% under agreement, but a regional pump maker has opened an HCMC service centre. Service commitments are the lever against that rival.  
  Actors: sea_customers, sea_competitor. Data: `events_log.csv#2026-02-01-11`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`
- **F9 [interaction, medium, round 1]** Harbor Ridge US volume growth is negative in most recent months, so its joint-selling commitment is only partly credible. The effort lift needs monthly proof before the price-lost push is judged.  
  Actors: harbor_ridge. Data: `harbor_ridge_monthly.csv#last6`
- **F10 [weakness, medium, round 2]** Tallgrass took 52 of the 235 losses and holds list through Q1 2027 while targeting the separator accounts with 8-week leads. Vireon's price-held quotes compete directly on the same deals.  
  Actors: us_competitor. Data: `us_pipeline_deals.csv#summary`
- **F11 [opportunity, medium, round 1]** The US duty is 15.1% against the 5% revisit threshold, and the prediction market gives 27% that US tariffs on EU goods end within 12 months. A fall below 5% would reopen the US spearhead case; the SEA move is reversible.  
  Actors: trade_policy. Data: `decisions.csv#spearhead-southeast-asia`, `LEDGER:tariffs_end_probability_pct`, `events_log.csv#2026-11-15-33`

## Decision points

- **Whether to release EUR 2.5M sales expansion in SEA, or hold it until the incentive plan gives new hires commission and an accelerator.** by 2026-12-12, on signal: Incentive plan changes for SEA hires and quotas; SEA selling time cut below current levels.
- **Release held orders on the four separator accounts only with written price protection, and set the duty basis used for protection.** by 2026-12-31 (assumption), on signal: Written protection confirmed; margin at 15% duty versus 5% duty; Harbor Ridge commission held on list.
- **Start Tampere final US assembly, or keep the contingency, on the Brno hours recovery.** by 2027-01-15, on signal: Brno US assembly hours at 400 or more a week by 2026-12-31; if not, the Tampere move proceeds.
- **Keep list-only service renewals, or allow discounts on lapsing contracts.** by 2027-01-15 (assumption), on signal: Further lapses after discount requests; renewal rate against the 84.2% baseline.
- **Reopen the US spearhead case.** by Each 31-day tariff bulletin reading, on signal: Effective US duty below the 5% tripwire.

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| Share of lost US deals with price as the loss reason | Joint pipeline with Harbor Ridge, internal | 35 or more percent of lost deals | 25 to 35 percent | below 25 percent | Below 20 percent (proposal) |
| What tariff does the US charge on EU process equipment? | The US trade bulletin | below 10 percent | 10 to 15 percent | 15 percent or more | Tariff reaches 10 percent; decision tripwire is below 5 percent |
| Brno US assembly hours per week | Brno weekly assembly hours (brno_assembly_hours_weekly.csv) | 400 or more a week | below 400 but recovering week on week | below 400 for a fourth straight week | 2027-01-15 go/no-go |
| Harbor Ridge US volume growth and effort on Vireon deals | harbor_ridge_monthly.csv | positive year-on-year volume growth | negative growth in most months | effort cut from month 3 after lead-time slippage | Month 3 of the joint-selling push |

## How to strengthen the move

- Fix the SEA incentive: give new hires commission in the first six months and add an accelerator, so the EUR 2.5M sales expansion has a reason to build capacity.
- Correct the Brno decision record to the 376-hour reading, so the tripwire is treated as fired and the Tampere contingency starts without waiting.
- Offer a service commitment in Singapore, Jakarta and HCMC (field crew and distributor service-level agreements) to counter the HCMC rival on utility shortlists.
- Tie Harbor Ridge's rebate to a funded budget line separate from the SEA EUR 6M, so the distributor's growth incentive is funded.
- Offer a conditional discount on lapsing US service contracts, to stop renewal losses while keeping list on the rest.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 385,420,493 | +0.86M | +0.86M |
| After round 1 | 381,661,215 | -3.76M | -2.90M |
| After round 2 | 381,070,748 | -0.59M | -3.49M |
| After round 3 | 379,778,722 | -1.29M | -4.78M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +859,972 |
| 1 | harbor_ridge | `hr_effort_index` | +1,816,550 |
| 1 | us_competitor | `us_win_rate_pct` | -1,440,616 |
| 1 | sea_competitor | `sea_volume_change_pct` | -428,880 |
| 1 | us_customers | `us_volume_change_pct` | -2,033,224 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -431,290 |
| 1 | sea_customers | `sea_volume_change_pct` | -621,437 |
| 1 | sales_org | `sales_effort_sea_index` | -651,713 |
| 1 | operations | `brno_us_hours_week` | +31,331 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | harbor_ridge | `us_win_rate_pct` | +683,909 |
| 2 | us_competitor | `us_win_rate_pct` | -922,849 |
| 2 | sea_competitor | `sea_volume_change_pct` | +0 |
| 2 | sea_customers | `sea_volume_change_pct` | -508,992 |
| 2 | sales_org | `sales_effort_sea_index` | -314,042 |
| 2 | sales_org | `us_win_rate_pct` | +477,929 |
| 2 | operations | `brno_us_hours_week` | -6,421 |
| 3 | harbor_ridge | `hr_effort_index` | -1,087,677 |
| 3 | us_competitor | `us_win_rate_pct` | +0 |
| 3 | sea_competitor | `sea_volume_change_pct` | -166,353 |
| 3 | sea_customers | `sea_volume_change_pct` | -332,705 |
| 3 | sales_org | `sales_effort_sea_index` | +294,709 |
| 3 | sales_org | `us_win_rate_pct` | +0 |
| 3 | operations | `brno_us_hours_week` | +0 |
| | **Total** | | **-4,781,799** |

By actor: us_customers -2.46M; us_competitor -2.36M; sea_customers -1.46M; sea_competitor -0.60M; sales_org -0.19M; vireon +0.00M; operations +0.02M; vireon_move +0.86M; harbor_ridge +1.41M

Lever effects: 35 valid, 0 invalid (100.0% valid); control tried 3 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 3 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: `us_volume_change_pct` at [-10.1, 10.1] (harbor_ridge_monthly.csv#quarter_volume_growth_yoy_pct: largest |quarter yoy|, 10.1%), `hr_effort_index` at [89.9, 110.1] (as US volume (hr_effort_index scales US volume 1:1): harbor_ridge_monthly.csv, 10.1 points).

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,459,801; Southeast Asia EUR 1,357,280.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge commits to joint selling on the four price-protection accounts and the price-lost pipeline from December 2026, with its US selling effort raised 15% from month 0. It accepts Vireon's price protection only if list price is kept, so its 23% commission stays on list value. It also agrees to renew service contracts at list. (`company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `decisions.csv#spearhead-southeast-asia`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices through Q1 2027, with no further increase and no matching of Vireon's 12% pump surcharge. From December 2026, our US sales team targets the Harbor Ridge pipeline deals where Vireon is quoting, leading with our 8-week lead time and price-held quotes. (`events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Price position against local competitors`)
- **Regional pump makers in Southeast Asia**: Within 90 days, hold SEA price at par and reinforce Singapore, Jakarta and HCMC service: add a field-service crew and distributor service-level agreements in HCMC and Jakarta, and bid aggressively on utility tenders where Vireon is at par. (`spearhead_market_comparison.csv#Price position against local competitors`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-02-01-11`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`)
- **Vireon's US customers (water utilities, food processors)**: Over Dec 2026 to Feb 2027, our four open-separator accounts (Juniper Reach Poultry, Brindlemoor, Juniper Reach Wastewater, Rushholt) hold new orders until Vireon confirms written price protection. We also refuse list-price service renewals and push for discounts. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `company_profile.csv#Harbor Ridge commercial model`)
- **Water utilities and food processors in Southeast Asia**: Over Dec 2026 to Feb 2027, Singapore, Jakarta and HCMC procurement teams keep Vireon on shortlists but add a local service-coverage reference check. We run parallel tenders with the HCMC-based regional pump maker and delay new Vireon awards by about one quarter until Vireon shows local service capacity. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Existing presence`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duties on EU process equipment and pumps at 15% for the next three months. Announce no US tariff concession and no tariff-cut timetable. Keep SEA trade terms at current under-agreement levels, with no change to procurement rules. (`decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `instruments.csv#tariff-rate`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `events_log.csv#2026-11-15-33`)
- **Vireon's sales organisation (sales director and regional teams)**: Regional teams shift selling time from SEA to US deals through Harbor Ridge in Dec-Feb: prioritise the four open separator accounts and the service renewals, and push joint selling on price-lost deals. SEA stays at Singapore-led coverage, with no new hires. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `company_profile.csv#Harbor Ridge commercial model`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations will restore Brno US assembly hours to at least 400 a week by 2026-12-31 through overtime and retention of remaining fitters, with Aino Niemi and Oskari Laine owning a plan due 2026-12-12. If it is not feasible by 2027-01-15, Operations will propose moving US final assembly to Tampere under the brno-assembly tripwire. (`decisions.csv#brno-assembly`, `headcount_monthly.csv#Brno`, `instrument_readings.csv#brno-assembly-hours-4`, `meetings.csv#brno-capacity`)

*World update:* Vireon's 2027 plan moves the spearhead budget to SEA while Harbor Ridge and US service carry the US base. Brno hours sit at 376, below the 400 tripwire. The four separator accounts hold orders pending price protection. Tallgrass holds price with 8-week lead times. SEA stays at par, with a competitor HCMC service centre and flat quotas.
- Chain us_customers -> harbor_ridge -> sales_org: Four accounts hold orders for price protection, but Harbor Ridge commission stays on list value. Joint selling must hold list, so the protection offer and the commission base conflict. Sales bonus (60% on Harbor Ridge growth) pulls effort from SEA to the US.
- Chain us_customers -> sales_org -> sea_customers: Renewals lapse after discount requests, and the US effort is weighted to renewals. SEA quotas are flat with no accelerator, so SEA selling time shrinks just as SEA customers ask for local service proof, delaying awards.
- Chain sea_customers -> sea_competitor: A regional pump maker with an HCMC service centre runs parallel tenders. Its response is to add an HCMC field crew and distributor SLAs, which raises the bar Vireon must clear before any award.
- Chain us_competitor -> us_win_rate -> harbor_ridge: Tallgrass holds price and 8-week lead time, so price and lead-time losses persist. Harbor Ridge needs list price to hold its commission base, so the price-loss problem is not fixed by its effort.
- Chain operations -> sea_customers: Brno hours below 400 risk US separator delivery. If restoration fails by 2027-01-15, Operations proposes moving final assembly to Tampere, which adds a second move on top of the US and SEA chains.

*Surprise for next round:* Brno's data-based tripwire is formally recognised: US assembly hours stay below 400 for a fourth straight week, and Operations files a Tampere move proposal for final US assembly. (plausible because: Brno hours are 376 with three weeks below 400 in the last four, two fitters leave in November, and the instrument recorded 410 while the data shows 376.)

*Vireon responds:* Proceed with the SEA spearhead plan and give price protection to the four separator accounts, keeping list price for Harbor Ridge and service renewals. Start the Brno and Tampere contingency now.. Change course if: Brno hours stay below 400 after the 2026-12-12 plan, or the US duty rate falls below 5% (tariffs end probability is 27%, down from 31%). Either would trigger a Tampere move or a re-run of the spearhead split.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge commits to joint selling on the four price-protection accounts and the price-lost pipeline from December 2026, raising US selling effort 15% from month 0. We accept price protection only if it keeps list price, so our 23% commission stays on list value. We also renew service contracts at list. (`company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `company_profile.csv#United States`)
- **Tallgrass Pump Works and other US local makers**: From December 2026, Tallgrass sales targets the four open separator accounts (Juniper Reach Poultry, Brindlemoor, Juniper Reach Wastewater, Rushholt) with price-held quotes and our 8-week lead time. We keep list prices through Q1 2027 and do not match Vireon's 12% pump surcharge. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Price position against local competitors`)
- **Regional pump makers in Southeast Asia**: Hold SEA price at par and fund a field-service crew plus distributor service-level agreements in HCMC and Jakarta from month 3. Bid aggressively on utility tenders where Vireon is at par, and keep Singapore, Jakarta and HCMC shortlist service-coverage references current. (`decisions.csv#spearhead-southeast-asia`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: Once Vireon confirms written price protection, our four separator accounts (Juniper Reach Poultry, Brindlemoor, Juniper Reach Wastewater, Rushholt) release their held new orders in Dec 2026 to Feb 2027. Service renewals stay at list only where discounts are refused, and we keep lapsed contracts lapsed unless a discount is offered. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `company_profile.csv#United States`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Jakarta and HCMC procurement teams keep Vireon on shortlists but add a local service-coverage reference check from December 2026. We run parallel tenders with the HCMC-based regional pump maker and delay new Vireon awards by about one quarter until Vireon shows local service capacity. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Existing presence`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-11-16-34`)
- **Trade policy and regulators (US, EU, ASEAN)**: Trade policy holds the status quo for the next three months (Dec 2026 to Feb 2027): US duties on EU process equipment and pumps stay at 15%, with no tariff concession and no tariff-cut timetable. SEA trade terms stay at current under-agreement levels, with no change to procurement rules. (`trade_policy_hold: Hold US duties on EU process equipment and pumps at 15% for the next three months`, `decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `events_log.csv#2026-11-15-33`)
- **Vireon's sales organisation (sales director and regional teams)**: From December 2026, Singapore, Jakarta and HCMC keep Singapore-led coverage with no new hires and cut SEA selling time further. US regional teams redirect that time to Harbor Ridge price-lost deals and the four open separator accounts, using 8-week lead-time, price-held quotes. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations keeps Brno US assembly at 400+ hours a week through overtime and retention of remaining fitters. Aino Niemi and Oskari Laine deliver the plan by 2026-12-12. Tampere final US assembly stays a costed contingency, with a go/no-go by 2027-01-15. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `meetings.csv#brno-capacity`)

*World update:* Brno US assembly is 376 hours, below the 400 tripwire; 3 of the last 4 weeks are below. Four separator accounts hold orders pending written price protection. Tallgrass holds list with 8-week lead times. SEA stays at par against a competitor HCMC service centre, with flat quotas. The US duty holds at 15%.
- Chain harbor_ridge -> us_competitor -> us_customers: Harbor Ridge joint selling and Tallgrass quotes target the same four held separator accounts. Written price protection releases their orders, but only if list is kept. Tallgrass can still undercut on price and lead time.
- Chain sales_org -> sea_customers -> sea_competitor: The 1.5x accelerator pays only North America and SEA quotas are flat. Selling time moves to the US, while SEA buyers add service-coverage checks and split tenders to the HCMC maker, delaying awards.
- Chain operations -> sales_org -> us_competitor -> harbor_ridge: Brno hours below 400 put the 8-week lead-time pitch at risk. Harbor Ridge selling pushes deals into a lead-time contest that Tallgrass can win.
- Chain trade_policy -> us_competitor -> harbor_ridge: The unchanged 15% duty keeps EU pumps priced above local US makers. Price-lost deals stay near 40-45%, and joint selling at list cannot close that gap.

*Surprise for next round:* Operations misses the 2027-01-15 retention check: Brno stays below 400 and the Tampere move starts, disrupting US lead times during the Harbor Ridge push. (plausible because: Brno headcount fell to 373 after five November leavers, and two fitters left; hours are 376 with no retention data yet.)

*Vireon responds:* Stay the course: proceed with the SEA spearhead, keep price protection on the four separator accounts with list kept for Harbor Ridge, and run the Brno and Tampere contingency.. Change course if: Revisit if the effective US duty rate on EU dosing-pump imports falls below 5%, or if Brno stays below 400 hours past 2027-01-15 and the Tampere move is approved.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps joint selling on the four price-protection accounts and the price-lost pipeline, but only at list-based commission. It cuts its effort on Vireon deals by 10 index points from month 3 if US lead times slip, and moves that effort to Tallgrass on the separator accounts. (`company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: From December 2026, Tallgrass sales targets the four open separator accounts (Juniper Reach Poultry, Brindlemoor, Juniper Reach Wastewater, Rushholt) and Harbor Ridge pipeline deals where Vireon is quoting. We offer price-held quotes and our 8-week lead time from the second plant. We hold list through Q1 2027, do not match the 12% pump surcharge, and review extending the hold in February. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `instruments.csv#lost-on-price`)
- **Regional pump makers in Southeast Asia**: From month 6, hold SEA price at par, fund a field-service crew and distributor service-level agreements in HCMC and Jakarta, and bid aggressively on utility tenders where Vireon is at par, keeping our Singapore, Jakarta and HCMC service-coverage references current. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: Release the held new orders from our four separator accounts (Juniper Reach Poultry, Brindlemoor, Juniper Reach Wastewater, Rushholt) in Dec 2026 to Feb 2027, once Vireon confirms written price protection. Keep refusing list-price service renewals and press for discounts. Price-held Tallgrass quotes stay as the fallback. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `company_profile.csv#Harbor Ridge commercial model`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Jakarta and HCMC procurement teams formalise the local service-coverage reference check and run parallel tenders with the HCMC-based regional pump maker. New Vireon awards are held about one quarter until Vireon shows local service capacity. Vireon stays on shortlists. (`events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`, `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Existing presence`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold the status quo for Dec 2026 to Feb 2027: US duties on EU process equipment and pumps stay at 15%, with no tariff concession and no tariff-cut timetable. SEA trade terms and procurement rules stay unchanged. Re-check the tariff-rate bulletin at each 31-day reading. (`decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org keeps SEA at Singapore-led coverage with no new hires and cuts SEA selling time further, from 85 to 75. US regional teams redirect that time to Harbor Ridge price-lost deals and the four open separator accounts, using 8-week lead-time, price-held quotes. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi, Oskari Laine) delivers the Brno US hours recovery plan by 2026-12-12: overtime, retention of remaining fitters, and backfill hiring to restore at least 400 US assembly hours a week by 2026-12-31. Tampere final US assembly stays a costed contingency, with a go/no-go by 2027-01-15. (`decisions.csv#brno-assembly`, `headcount_monthly.csv#Brno`, `instrument_readings.csv#brno-assembly-hours-4`, `meetings.csv#brno-capacity`)

*World update:* Final round, no surprise. Brno US hours are 376, below the 400 tripwire, with 3 of the last 4 weeks below. Four separator accounts hold orders pending written price protection. Tallgrass targets them with 8-week leads. SEA is at par against a new HCMC centre, with flat quotas. US duty is 15.1%. [instrument_readings.csv#brno-assembly-hours-4] [decisions.csv#spearhead-southeast-asia]
- Chain operations -> harbor_ridge -> us_competitor: Brno hours below 400 risk US lead times. Harbor Ridge cuts Vireon effort 10 points from month 3 and shifts separator deals to Tallgrass, whose 8-week leads and held prices win them.
- Chain sales_org -> sea_customers -> sea_competitor: Sales cuts SEA selling time from 85 to 75 with no hires. Customers add service-coverage checks and hold awards a quarter. The HCMC regional maker bids aggressively on tenders where Vireon is at par, compounding SEA volume loss.
- Chain us_customers -> us_competitor -> harbor_ridge: Refused discounts lead to lapsed service contracts and held separator orders. Tallgrass targets the same accounts with price-held quotes, while Harbor Ridge's list-based commission keeps it indifferent to Vireon's price-protection cost.
- Chain trade_policy -> us_competitor -> sales_org: The held 15% duty keeps EU pumps priced above local makers, widening Tallgrass's advantage. Sales bonus weighting on US bookings pushes effort to the same US deals, creating a US-only push that leaves SEA exposed.

*Vireon responds:* Stay the course on SEA and US price protection. Activate the Tampere contingency now, because the Brno tripwire has fired in the data. Monitor Brno weekly hours and Harbor Ridge effort.. Change course if: Brno stays below 400 hours after 2026-12-31, or Harbor Ridge cuts its effort index, then move EUR 1.5M from SEA to US (option 2).
