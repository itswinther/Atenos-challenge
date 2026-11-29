# Proven Play debrief: Southeast Asia as the 2027 spearhead market, plus a no-budget defence of the US base through Harbor Ridge

Run `cmp-sea-all-in-defend-s1-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 1.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** The EUR 6M SEA plan cannot run as written. Sales effort is at flat-quota baseline, SEA quotas have no accelerator, and new SEA hires earn no commission for six months. The EUR 2.5M sales expansion is undeployable.  
  Actors: sales_org, sea_customers. Data: `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`
- **F2 [opportunity, high, round 1]** SEA tariffs on EU-made pumps are 0% under trade agreements, against 15.1% in the US, and Singapore has an existing sales and service team. The SEA case is strongest where tariffs are zero.  
  Actors: trade_policy, sea_customers. Data: `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Existing presence`
- **F3 [interaction, high, round 1]** Price protection is the hinge. Granting it moves the margin on the four held separator orders sharply lower, and it drives open-order holds, renewal requests and joint-selling win rate together.  
  Actors: us_customers, harbor_ridge, us_competitor. Data: `us_separator_orders_open.csv`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`
- **F4 [weakness, high, round 1]** Brno's US separator hours are below the 400 tripwire, which has already fired. The decision still reads armed on the stale October reading, and November leavers push the figure lower.  
  Actors: operations. Data: `decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `LEDGER:brno`, `LEDGER:instrument_drift`
- **F5 [interaction, high, round 2]** Harbor Ridge's 3% growth rebate is paid from the same international growth budget that funds the SEA spearhead. Joint-selling success in the US therefore draws down the SEA pot, and the rebate is currently zero.  
  Actors: harbor_ridge, sales_org. Data: `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`
- **F6 [weakness, high, round 2]** The sales director's bonus is 60% weighted on US bookings through Harbor Ridge, so the incentive pulls effort away from the SEA plan the director proposed.  
  Actors: sales_org. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `events_log.csv#2026-11-16-34`
- **F7 [opportunity, high, round 1]** Price is the largest loss reason in the joint pipeline, with 89 of 235 losses. The monthly price-lost share is reported higher, so the basis of that figure needs checking before relying on it.  
  Actors: harbor_ridge, us_customers. Data: `us_pipeline_deals.csv#summary`, `us_lost_deals_price_share_monthly.csv`, `LEDGER:lost_on_price_share_pct_monthly`
- **F8 [weakness, medium, round 2]** Two US service contracts lapsed after discount requests, and renewals sit at 84.2%. Holding renewals at list without a concession leaves more lapses likely.  
  Actors: us_customers, harbor_ridge. Data: `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_renewals_quarterly.csv#2026-Q3`, `LEDGER:service_renewals`
- **F9 [weakness, medium, round 1]** A Regional pump maker has opened a Ho Chi Minh City service centre, and SEA buyers are deferring Vireon awards until it shows local service presence and references.  
  Actors: sea_competitor, sea_customers. Data: `events_log.csv#2026-02-01-11`
- **F10 [opportunity, medium, round 3]** Only 39 of 235 joint losses cite lead time, against 89 for price. Matching Tallgrass's 8-week offer with firm Brno or Tampere lead-time commitments may counter it better than deeper price protection.  
  Actors: us_competitor, operations. Data: `us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`
- **F11 [interaction, medium, round 3]** The probability that US tariffs end has fallen. If they end, the US-as-spearhead alternative reopens, so the SEA choice partly bets on tariffs persisting.  
  Actors: trade_policy. Data: `us_tariffs_end_probability_daily.csv`, `instruments.csv#tariff-rate`, `LEDGER:tariffs_end_probability_pct`
- **F12 [opportunity, low, round 3]** The SEA spearhead sits 10 points above its 5% revisit point in duty terms, so the trigger is far away. The US duty stays at 15.1%, which holds the SEA case in place.  
  Actors: trade_policy. Data: `decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `LEDGER:us_separators_at_15pct`

## Decision points

- **Release Brno overtime and cross-training to restore US separator hours; activate Tampere backup until Brno is back above 400 a week.** by Early December 2026 (Aino Niemi approval), on signal: Weekly Brno US separator hours versus the 400 tripwire, using the current reading, not the stale 410.
- **Release the EUR 6M SEA budget only after the incentive gap is fixed: accelerator for SEA quotas and a commission path for new hires.** by Before the next trade bulletin reading, early January 2027, on signal: Incentive plan change approved for SEA quotas and new-hire commission; sales director bonus weighting revised.
- **Grant price protection in writing to the four held separator accounts, or switch them to lead-time terms.** by Month 3 (assumed early 2027), on signal: Written price-protection terms accepted, or Tallgrass 8-week offer taken by held accounts.
- **Decide whether Harbor Ridge's growth rebate is funded separately from the SEA pot.** by Before joint-selling growth turns the rebate positive, from December 2026, on signal: Harbor Ridge monthly rebate amount above zero against the SEA budget line.

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| Is Brno US separator assembly at or above 400 hours a week? | Brno weekly assembly hours (brno_assembly_hours_weekly.csv) against decisions.csv#brno-assembly | At or above 400 a week | Below 400 and at or above 370 (assumed band) | Below 370 a week | Any reading below 400 a week, now already fired |
| What tariff does the US charge on EU process equipment? | The US trade bulletin | Below 10 percent | 10 to 15 percent | 15 percent or more | Tariff reaches 10% |
| Is the effective US duty on EU dosing-pump imports below the SEA revisit point? | The US trade bulletin, 31-day instrument check | 15 percent or more (SEA case stands) | 5 to 15 percent | Below 5 percent | Falls below 5% |

## How to strengthen the move

- Fix the SEA incentive gap (accelerator and new-hire commission) before releasing the EUR 6M, so the EUR 2.5M expansion can deploy.
- Commit firm Brno or Tampere lead times to counter Tallgrass's 8-week offer, rather than deepening price protection.
- Pre-agree a renewal concession path for at-risk contracts so holding list does not cause further lapses.
- Ring-fence the Harbor Ridge rebate from the SEA pot, so US joint-selling success does not defund the spearhead.
- Start a Ho Chi Minh City service presence and local references early, to answer the regional competitor before SEA buyers defer awards.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 385,420,493 | +0.86M | +0.86M |
| After round 1 | 383,821,117 | -1.60M | -0.74M |
| After round 2 | 382,979,436 | -0.84M | -1.58M |
| After round 3 | 382,318,922 | -0.66M | -2.24M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +859,972 |
| 1 | harbor_ridge | `hr_effort_index` | +1,799,002 |
| 1 | us_competitor | `us_win_rate_pct` | -951,737 |
| 1 | sea_competitor | `sea_volume_change_pct` | -643,320 |
| 1 | us_customers | `us_volume_change_pct` | -802,336 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -431,290 |
| 1 | sea_customers | `sea_volume_change_pct` | -605,917 |
| 1 | sales_org | `sales_effort_sea_index` | -967,328 |
| 1 | sales_org | `us_win_rate_pct` | +943,088 |
| 1 | operations | `brno_us_hours_week` | +60,462 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | harbor_ridge | `hr_effort_index` | +0 |
| 2 | us_competitor | `us_win_rate_pct` | -803,145 |
| 2 | sea_competitor | `sea_volume_change_pct` | -372,160 |
| 2 | us_customers | `us_volume_change_pct` | +333,623 |
| 2 | sea_customers | `sea_volume_change_pct` | +0 |
| 2 | sales_org | `sales_effort_sea_index` | +0 |
| 2 | sales_org | `us_win_rate_pct` | +0 |
| 2 | operations | `brno_us_hours_week` | +0 |
| 3 | harbor_ridge | `hr_effort_index` | +12,386 |
| 3 | us_competitor | `us_win_rate_pct` | +347,754 |
| 3 | sea_competitor | `sea_volume_change_pct` | -831,763 |
| 3 | us_customers | `us_service_renewal_rate_pct` | -147,501 |
| 3 | sea_customers | `sea_volume_change_pct` | -41,390 |
| 3 | sales_org | `us_win_rate_pct` | +0 |
| 3 | operations | `brno_us_hours_week` | +0 |
| | **Total** | | **-2,241,599** |

By actor: sea_competitor -1.85M; us_competitor -1.41M; us_customers -1.05M; sea_customers -0.65M; sales_org -0.02M; vireon +0.00M; operations +0.06M; vireon_move +0.86M; harbor_ridge +1.81M

Lever effects: 32 valid, 0 invalid (100.0% valid); control tried 0 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 3 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: `hr_effort_index` at [89.9, 110.1] (as US volume (hr_effort_index scales US volume 1:1): harbor_ridge_monthly.csv, 10.1 points), `sea_volume_change_pct` at [-13.2488, 13.2488] (revenue_margin_monthly.csv: largest |yoy| of SEA equipment revenue (complete quarters), 13.2%).

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,613,306; Southeast Asia EUR 1,308,931.

### Against holding the budget (`eng-hold-s1`, same seed 1)

The hold play faces the same tariff and competitors with the EUR 6M unspent, so reactions the move did not cause cancel out. This is the number to compare moves by.

| | move - hold (EUR) |
|---|---:|
| after round 1 | +2,994,535 |
| after round 2 | +3,698,960 |
| after round 3 | +4,438,640 |
| by market: Nordics | +0 |
| by market: Rest of Europe | +0 |
| by market: United States | +5,374,789 |
| by market: Southeast Asia | -936,149 |
| month-23 run-rate (per month) | +638,091 |

Spearhead revenue per euro (`SEA_REV_PER_EUR` = `US_REV_PER_EUR`, no data row) swept: 1: +1.06M; 2: +2.75M; 3: +4.44M; 4: +6.13M; 5: +7.82M. The sign holds across 1..5.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge commits to joint selling on the four open separator accounts that asked for price protection and on US deals lost on price, starting December 2026. We will not cut our own commission to win these deals. We will hold service renewals at list and make Vireon's price-protection offer the lead argument. (`spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-10-22-26`, `harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices and keeps its 2% increase. Sales targets Vireon-and-Harbor Ridge accounts and the four open separator customers with 8-week lead-time offers, starting now. We do not match any price protection Vireon grants. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Regional pump makers in Southeast Asia**: Hold list price at par in Southeast Asia. Within three months, the Singapore team locks existing utility and distributor accounts with service-contract bundles and volume rebates, and adds application-engineering support in Ho Chi Minh City and Jakarta before Vireon's team lands. (`events_log.csv#2026-02-01-11`, `events_log.csv#2025-11-12-10`, `spearhead_market_comparison.csv#Price position against local competitors`, `decisions.csv#spearhead-southeast-asia`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`)
- **Vireon's US customers (water utilities, food processors)**: Our purchasing team will hold the four open separator orders (Juniper Reach Poultry, Brindlemoor Regional Water, Juniper Reach Wastewater, Rushholt Produce) until Vireon grants price protection in writing, and will request discounts on the 2027 service renewals, letting contracts lapse if refused. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `company_profile.csv#Harbor Ridge commercial model`)
- **Water utilities and food processors in Southeast Asia**: Over the next three months, our utility and food-processor buyers in Singapore, Jakarta and Ho Chi Minh City shortlist the local pump maker with a Ho Chi Minh City service centre alongside Vireon. We defer new Vireon awards until Vireon shows a local service presence and local references. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Existing presence`)
- **Trade policy and regulators (US, EU, ASEAN)**: No change to tariffs or trade-agreement treatment. US duty on EU process equipment and pumps stays at 15%, and Southeast Asia tariffs stay at the current 0-5% under trade agreements. I will keep the instrument check on the US trade bulletin running every 31 days. (`decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `events_log.csv#2026-11-15-33`)
- **Vireon's sales organisation (sales director and regional teams)**: Over the next three months, the sales director shifts selling time to US deals closed through Harbor Ridge, joint-selling on price-lost deals. Singapore, Jakarta and Ho Chi Minh City teams cut back SEA prospecting to flat-quota baseline activity, with no new-market push. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `company_profile.csv#Harbor Ridge commercial model`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Brno ops restores US separator assembly hours to at least 400/week from December 2026 by cross-training remaining fitters and using overtime on US lines (Aino Niemi to approve by early December). Tampere is kept as the fallback. No US field service hires, given the freeze. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `meetings.csv#brno-capacity`)

*World update:* Vireon shifts effort from SEA to the US via Harbor Ridge and defends price. Four open US separator orders (EUR 6.2M list) are held pending price protection. Brno US hours read 376, below the 400 tripwire, though the decision still shows 410. SEA sales effort falls while Singapore's competitor and HCMC service centre gain ground.
- Chain sales_org -> sea_customers -> sea_competitor: Flat SEA quotas and no accelerator push sellers to US deals, so SEA prospecting drops. Buyers, needing local service and references, defer awards, while the competitor locks accounts with bundles.
- Chain us_customers -> us_service_contract_renewals -> us_competitor: Customers hold orders and request discounts on renewals. Two prior contracts lapsed after such requests, and Tallgrass uses 8-week lead times to win the deferred demand.
- Chain harbor_ridge -> sales_org -> us_competitor: Harbor Ridge joint selling and US-weighted bonuses raise contested US effort. Price-protection terms decide whether the lost-on-price share falls or Tallgrass keeps winning head-to-head.
- Chain operations -> us_customers: Brno hours below 400 delay separator delivery. Late delivery adds to customer hesitation on the held orders and weakens the price-protection argument.

*Surprise for next round:* Brno US separator hours fall further in December, below 370 a week, as the two November leavers are not replaced. Tampere fallback becomes necessary and the four held separator orders slip past their dates. (plausible because: Brno hours fell from 410 to 376, three of the last four weeks are under 400, and two fitters leave in November; the decision's armed status relies on the stale reading.)

*Vireon responds:* Keep SEA at EUR 6M. Grant price protection to the four held separator accounts in writing. Joint-sell with Harbor Ridge on price-lost deals. Hold renewals at list.. Change course if: Brno weekly hours stay below 400 after the Tampere fallback, or the effective US duty on EU dosing pumps falls below 5%, or price-protection requests rise beyond the four accounts.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge joint-sells from December 2026 on the four open separator accounts and on US deals lost on price, with Vireon's price-protection offer as the lead argument. We keep our 23% commission on list value, do not cut it to win, and hold US service renewals at list. (`company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-10-22-26`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass (US local maker) holds US list prices and its 2% increase. From now, its sales team targets Vireon-and-Harbor Ridge accounts and the four open separator customers, offering 8-week lead times from the second US plant. Tallgrass does not match Vireon's price protection. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `events_log.csv#2026-03-01-12`, `spearhead_market_comparison.csv#Price position against local competitors`)
- **Regional pump makers in Southeast Asia**: Hold list price at par in Southeast Asia. Within three months, the Singapore team locks existing utility and distributor accounts with service-contract bundles and volume rebates. Add application-engineering support in Ho Chi Minh City and Jakarta before Vireon's team lands. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_market_comparison.csv#Existing presence`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2025-11-12-10`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: From month 3, the four held separator accounts (Juniper Reach Poultry, Brindlemoor Regional Water, Juniper Reach Wastewater, Rushholt Produce) release their orders once Vireon's price protection is confirmed in writing. We keep requesting renewal discounts and let contracts lapse if refused. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `company_profile.csv#Harbor Ridge commercial model`)
- **Water utilities and food processors in Southeast Asia**: Over the next three months, our Singapore, Jakarta and Ho Chi Minh City utility and food-processor buyers shortlist the local pump maker with a Ho Chi Minh City service centre alongside Vireon. We defer new Vireon awards until Vireon shows a local service presence and local references. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Existing presence`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold current trade settings for the next three months: US duty on EU process equipment and pumps stays at 15%, and Southeast Asia tariffs stay at 0-5% under trade agreements. Keep the 31-day US trade bulletin instrument check running. (`spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `instruments.csv#tariff-rate`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org shifts selling time to US deals closed through Harbor Ridge from December 2026, joint-selling on the four open separator accounts and price-lost deals. Singapore, Jakarta and HCMC cut SEA prospecting to flat-quota baseline. No new SEA hires are made in the next three months. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Brno ops (Aino Niemi) approves overtime and cross-trains remaining fitters now, not in early December, to lift US separator hours back to 400/week. Tampere is activated for held US separator orders until Brno is back above 400. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`)

*World update:* Brno US separator hours read 376 on 2026-11-23, below the 400 tripwire; the decision still shows 410 from October. SEA effort is being cut to baseline while Tallgrass's 8-week offer targets the four held separator orders. Price protection is pending in writing.
- Chain sales_org -> sea_customers -> sea_competitor: SEA prospecting cut to baseline and no new hires leave Singapore, Jakarta and HCMC without a local service centre or references. Buyers defer awards, and the local maker locks accounts with bundles and rebates first.
- Chain us_customers -> us_competitor -> harbor_ridge: Four separator orders are held pending price protection. Tallgrass's 8-week lead-time quotes target those same accounts, while Harbor Ridge needs them released to show joint-selling results.
- Chain operations -> us_customers -> us_competitor: Brno hours below 400 slow assembly. Even after price protection releases the held orders, slipped dates give Tallgrass a longer window to win on lead time.
- Chain harbor_ridge -> incentive_plan_2027: If Harbor Ridge joint selling lifts US volume growth, its 3% rebate is paid from the international growth budget. That is the same pot as the EUR 6M SEA plan.
- Chain trade_policy -> decisions.csv#spearhead-southeast-asia: Holding the 15% US duty and 0-5% SEA tariffs keeps the spearhead rationale intact, but the tripwire at 5% is far away at 15.1%.

*Surprise for next round:* Harbor Ridge's joint selling turns US volume growth positive in December. Its 3% rebate on US growth then starts drawing from the international growth budget, the same EUR 6M pot the SEA spearhead needs. (plausible because: Harbor Ridge's rebate is EUR 0 and its October volume growth was positive (10.8%), while its rebate is paid from the international growth budget, so any growth triggers a draw on the SEA pot.)

*Vireon responds:* Keep SEA at EUR 6M. Fix Brno hours first with Tampere backup. Grant price protection only to the four held separator accounts, conditionally. Hold renewals at list.. Change course if: Brno stays below 400 hours for two more weeks after overtime starts, or the effective US duty on EU pumps falls below 5% (trade trigger), or the lost-on-price share stays above 42.9% after Q1.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps joint-selling from December 2026 on the four held separator accounts and on US deals lost on price, leading with Vireon's conditional price-protection offer. We keep our 23% commission, do not cut it, and hold US service renewals at list. We raise our selling effort on Vireon products to 120. (`company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-10-22-26`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list and its 2% increase, and keeps its 8-week lead-time offer from the second US plant. Its sales team targets the four held separator accounts and Vireon-plus-Harbor Ridge deals now. It does not match Vireon's price protection. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `events_log.csv#2026-03-01-12`, `instruments.csv#lost-on-price`)
- **Regional pump makers in Southeast Asia**: Singapore team locks existing utility and distributor accounts in Singapore, Jakarta and Ho Chi Minh City with service-contract bundles and volume rebates, and adds application-engineering support in Ho Chi Minh City and Jakarta. Hold list price at par, with no price cut. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_market_comparison.csv#Existing presence`, `events_log.csv#2025-11-12-10`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: Our purchasing team holds the four open separator orders (Juniper Reach Poultry, Brindlemoor Regional Water, Juniper Reach Wastewater, Rushholt Produce) until Vireon's price protection is confirmed in writing, releasing from month 3. We keep requesting renewal discounts on 2027 service contracts and let them lapse if refused, and we take Tallgrass's 8-week lead-time offer to the held accounts if written terms slip. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `events_log.csv#2026-10-22-26`, `company_profile.csv#Harbor Ridge commercial model`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Jakarta and HCMC utility and food-processor buyers shortlist the local pump maker with an HCMC service centre alongside Vireon over the next three months, and defer new Vireon awards until Vireon shows a local service presence and local references. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Existing presence`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold current trade settings for the next three months: US duty on EU process equipment and pumps stays at 15%, and Southeast Asia tariffs stay at 0-5% under trade agreements. Keep the 31-day US trade bulletin instrument check running, with the next reading due by early January 2027. (`instruments.csv#tariff-rate`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org concentrates selling time on US deals closed through Harbor Ridge from December 2026, joint-selling on the four held separator accounts and price-lost deals. SEA stays at flat-quota baseline with no new hires, and the sales director's effort follows the 60% US-bookings bonus weighting. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `company_profile.csv#Harbor Ridge commercial model`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Aino Niemi approves overtime on US separator lines and starts cross-training the remaining Brno fitters now, not in early December. Tampere is activated for the four held US separator orders until Brno is back above 400 hours/week. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `meetings.csv#brno-capacity`)

*World update:* Final round, close 2026-11-23. Brno US separator hours read 376, below the 400 tripwire, while the decision still shows 410. Four held separator orders (EUR 6.2M list) await written price protection, and Tallgrass is quoting 8-week lead times to them. SEA buyers are deferring awards. Trade settings hold, with US duty at 15.1%.
- Chain sales_org -> sea_customers -> sea_competitor: The sales bonus (60% US, 40% group) and the SEA accelerator gap move selling time to US deals. SEA prospecting drops to baseline, so buyers shortlist the HCMC-serviced rival, which locks accounts. SEA volume falls before Vireon's spearhead team lands.
- Chain us_customers -> us_competitor -> harbor_ridge: Held orders and renewal discount demands invite Tallgrass's 8-week offer. Harbor Ridge then leads joint selling with price protection, which cuts realised price and margin on the same accounts.
- Chain harbor_ridge -> sales_org: Harbor Ridge's US growth triggers the 3% rebate, which is paid from the same EUR 6M international growth pot the SEA spearhead needs. Growth in the US competes directly with SEA funding.
- Chain operations -> us_customers -> us_competitor: Brno attrition keeps hours below 400, so the held orders depend on Tampere backup. Slipping dates give Tallgrass a window to quote the same accounts with faster lead times.

*Vireon responds:* Stay the course, gated on Brno. Fix US separator hours to 400+ with Tampere backup, grant conditional price protection to the four accounts, joint-sell with Harbor Ridge, hold SEA at EUR 6M, hold renewals at list.. Change course if: Brno US separator hours stay below 400 after the cross-training window, or US duty falls below 5% (revisit trigger), or the tariff-end probability (27%, recorded 31) moves sharply in the next 31-day check.
