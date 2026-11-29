# Proven Play debrief: Southeast Asia as the 2027 spearhead market, plus a no-budget defence of the US base through Harbor Ridge

Run `cmp-sea-all-in-defend-s2-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 2.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** Price protection on the four separator accounts, if Vireon funds it, is paid from a margin that falls from 31% at 5% duty to 18% at 15%. Harbor Ridge will not fund it, so Vireon carries the full cost.  
  Actors: us_customers, harbor_ridge. Data: `us_separator_orders_open.csv`, `events_log.csv#2026-10-22-26`, `LEDGER:us_separators_at_5pct`, `LEDGER:us_separators_at_15pct`
- ** [weakness, high, round 1]** The Brno tripwire has fired: US assembly hours are below the 400 floor (LEDGER:brno). The decision log still reads Armed at 410, so the Tampere move is being decided on stale status and risks the four protected deliveries.  
  Actors: operations, us_customers. Data: `decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `LEDGER:brno`
- ** [weakness, high, round 1]** The SEA spearhead has no matching effort. The budget is only proposed, SEA effort is cut to about 80, SEA hiring is deferred, and the SEA quotas carry no new-market accelerator. The EUR 2M moved out of SEA adds no growth.  
  Actors: sales_org, sea_customers, sea_competitor. Data: `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia new hires`, `decisions.csv#spearhead-southeast-asia`
- ** [weakness, high, round 2]** Tallgrass is pitching Brno delivery risk to the four separator accounts and the open US book from March 2027. Price protection without a firm delivery date leaves that risk open, and the first protected deliveries have already slipped.  
  Actors: us_competitor, us_customers, operations. Data: `us_separator_orders_open.csv`, `brno_assembly_hours_weekly.csv`, `decisions.csv#brno-assembly`, `events_log.csv#2025-07-01-5`
- ** [interaction, medium, round 1]** Harbor Ridge is paid a commission on list value and a 3% growth rebate from the international growth budget. Its incentive favours list-price deals, while the four buyers need price protection, and any US growth draws on the budget the spearhead needs.  
  Actors: harbor_ridge, sales_org, us_customers. Data: `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`
- ** [opportunity, medium, round 1]** Lost-on-price share is above the 35% holding level (LEDGER:lost_on_price_share_pct_monthly). Price is the largest loss reason (89 of 235 joint losses), so joint Harbor Ridge pursuits on price-lost deals are worth running if concessions are capped.  
  Actors: harbor_ridge, sales_org. Data: `us_pipeline_deals.csv#summary`, `instruments.csv#lost-on-price`, `spearhead_market_comparison.csv#Lost deals with price as the reason`
- ** [opportunity, medium, round 1]** SEA buyers want a local HCMC service centre and in-region references before awarding Vireon. A competitor already has an HCMC centre. Vireon is at price parity, and EU-made pumps and separators are at 0% duty in Singapore and Vietnam, so a local service package is the cheapest route to contested awards.  
  Actors: sea_customers, sea_competitor. Data: `events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Price position against local competitors`
- ** [interaction, medium, round 1]** US service renewals are at risk: two contracts have lapsed (LEDGER:service_renewals), and the defence insists on renewals at list, which customers reject. The spearhead revisit trigger is 5% while the tariff instrument revisits at 10%, and the 27% end-probability is not a duty reading. The US duty is held at 15% for the window, so the revisit is unlikely to fire.  
  Actors: us_customers, harbor_ridge, trade_policy. Data: `LEDGER:service_renewals`, `decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `events_log.csv#2026-11-15-33`, `LEDGER:tariffs_end_probability_pct`
- ** [opportunity, medium, round 2]** Tallgrass holds list only through Q1 2027 and does not follow further local increases. Once delivery timing is fixed, there is a window to reprice US separators after Q1.  
  Actors: us_competitor. Data: `events_log.csv#2025-07-01-5`, `us_pipeline_deals.csv#summary`

## Decision points

- **Whether to grant written price protection to the four separator accounts, and on what cap.** by 2026-12-31, on signal: A firm Brno or Tampere delivery date that can be written, and Harbor Ridge's funding position on any concession.
- **Whether to confirm the Tampere transfer of US separator assembly or keep it as a fallback.** by 2026-12 review, on signal: Weekly brno-capacity readings against the 400-hour floor, and whether the Armed status in the decision log is corrected to fired.
- **Whether to approve the SEA spearhead budget and restore SEA effort and hiring, or resize it.** by Before the SEA budget is approved for 2027, on signal: Budget approval status, and whether the SEA incentive plan adds an accelerator or hiring changes.
- **Whether to reprice US separators or keep list after Tallgrass's Q1 2027 list hold ends.** by 2027-03-31, on signal: Delivery timing on the open book and the lost-on-price share.
- **Whether to renew US service contracts at a discount or let them lapse.** by 2027-02-28, on signal: Renewal outcomes against the lapsed contracts and customer response to discounted offers.

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| Is Brno US separator assembly holding at or above the 400-hour floor? | brno_assembly_hours_weekly.csv; decisions.csv#brno-assembly | 400 hours a week or more | Below 400 in some weeks | Below 400 for consecutive weeks | The tripwire is fired (LEDGER:brno); revisit the Tampere move at the December review |
| What share of lost US deals has price as the loss reason? | Joint pipeline with Harbor Ridge, internal | 35 percent or more | 25 to 35 percent | Below 25 percent | Below 20 percent (proposal) |
| What tariff does the US charge on EU process equipment? | The US trade bulletin | Below 10 percent | 10 to 15 percent | 15 percent or more | Tariff reaches 10 percent |
| Has the effective US duty rate on EU dosing-pump imports fallen below 5 percent (spearhead revisit trigger)? | decisions.csv#spearhead-southeast-asia | 5 percent or more | Not defined in the facts | Below 5 percent | Effective US duty rate falls below 5 percent |

## How to strengthen the move

- Make any price protection conditional on a written firm delivery date and a capped concession, with Vireon's funding explicitly stated, so margin loss is bounded.
- Correct the Brno decision log to fired now and run the transfer with weekly reporting to brno-capacity, so the decision reflects the data.
- Fund the HCMC service centre and in-region references first, since they close the SEA award gap at the lowest cost.
- Ask Harbor Ridge to tie its 3% rebate to list-price protection outcomes and to cap any growth rebate against the spearhead budget.
- Set a joint SEA and US plan with one owner, so the SEA budget is not cut to fund US defence without a matching SEA effort plan.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 385,420,493 | +0.86M | +0.86M |
| After round 1 | 383,556,194 | -1.86M | -1.00M |
| After round 2 | 380,963,411 | -2.59M | -3.60M |
| After round 3 | 378,395,740 | -2.57M | -6.16M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +859,972 |
| 1 | harbor_ridge | `hr_effort_index` | +1,799,002 |
| 1 | harbor_ridge | `us_win_rate_pct` | +418,544 |
| 1 | us_competitor | `us_win_rate_pct` | -878,853 |
| 1 | us_competitor | `us_service_renewal_rate_pct` | -99,628 |
| 1 | sea_competitor | `sea_price_vs_local` | +93,251 |
| 1 | us_customers | `us_volume_change_pct` | -1,648,341 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -431,290 |
| 1 | sea_customers | `sea_volume_change_pct` | -832,172 |
| 1 | sales_org | `us_win_rate_pct` | +217,537 |
| 1 | sales_org | `sales_effort_sea_index` | -661,501 |
| 1 | operations | `brno_us_hours_week` | +159,153 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | harbor_ridge | `hr_effort_index` | +14,338 |
| 2 | harbor_ridge | `us_win_rate_pct` | +388,091 |
| 2 | us_competitor | `us_win_rate_pct` | -777,873 |
| 2 | sea_competitor | `sea_volume_change_pct` | -380,673 |
| 2 | sea_customers | `sea_volume_change_pct` | -380,673 |
| 2 | sales_org | `sales_effort_sea_index` | -630,283 |
| 2 | operations | `brno_us_hours_week` | -77,535 |
| 2 | vireon | `sea_spend_eur_m` | +746,922 |
| 2 | vireon | `us_spend_eur_m` | -1,495,096 |
| 3 | harbor_ridge | `hr_effort_index` | +0 |
| 3 | us_competitor | `us_win_rate_pct` | -343,386 |
| 3 | us_competitor | `us_service_renewal_rate_pct` | +0 |
| 3 | sea_competitor | `sea_volume_change_pct` | -300,292 |
| 3 | us_customers | `us_volume_change_pct` | +287,399 |
| 3 | us_customers | `us_service_renewal_rate_pct` | -197,962 |
| 3 | sea_customers | `sea_volume_change_pct` | -487,795 |
| 3 | sales_org | `us_win_rate_pct` | +173,066 |
| 3 | operations | `brno_us_hours_week` | -1,698,702 |
| | **Total** | | **-6,164,781** |

By actor: us_competitor -2.10M; us_customers -1.99M; sea_customers -1.70M; operations -1.62M; sales_org -0.90M; vireon -0.75M; sea_competitor -0.59M; vireon_move +0.86M; harbor_ridge +2.62M

Lever effects: 37 valid, 0 invalid (100.0% valid); control tried 1 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 4 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: `us_service_renewal_rate_pct` at [73.6737, 94.7263] (us_service_renewals_quarterly.csv: largest 4-quarter change, 10.5 pp), `hr_effort_index` at [89.9, 110.1] (as US volume (hr_effort_index scales US volume 1:1): harbor_ridge_monthly.csv, 10.1 points), `sea_volume_change_pct` at [-13.2488, 13.2488] (revenue_margin_monthly.csv: largest |yoy| of SEA equipment revenue (complete quarters), 13.2%).

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,513,426; Southeast Asia EUR 1,170,374.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge will (1) put extra selling effort on the 11 open US separator deals from December, and jointly price-review the four accounts (Juniper Reach Poultry, Brindlemoor Water, Juniper Reach Wastewater, Rushholt Produce) with Vireon; (2) run joint selling on price-lost deals; (3) push service renewals at list, and ask Vireon to fund any price protection. (`company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `decisions.csv#spearhead-southeast-asia`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices through Q1 2027 and does not follow any further local increase. Sales targets Vireon-quoted US bids, offering 8-week lead times and list-price quotes. Sales also approaches Vireon's US service customers at renewal with a list-price offer. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `events_log.csv#2025-07-01-5`, `events_log.csv#2026-03-01-12`, `spearhead_market_comparison.csv#Price position against local competitors`, `instruments.csv#lost-on-price`)
- **Regional pump makers in Southeast Asia**: Within 90 days, the Singapore team and existing SEA distributors lock in the largest contested accounts with multi-year service agreements and targeted tender pricing of up to 3% below list, while HCMC and Jakarta coverage is strengthened through distributor reinforcement. (`spearhead_market_comparison.csv#Existing presence`, `spearhead_market_comparison.csv#Price position against local competitors`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-02-01-11`, `events_log.csv#2025-11-12-10`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: By 2026-12-31 the four open separator buyers jointly demand written price protection on open orders. Until it is granted, we hold those POs. We renew US service contracts only with a discount, and let them lapse otherwise, over Dec 2026 to Feb 2027. (`events_log.csv#2026-10-22-26`, `company_profile.csv#Harbor Ridge commercial model`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `decisions.csv#spearhead-southeast-asia`)
- **Water utilities and food processors in Southeast Asia**: Over Dec 2026 to Feb 2027, our Singapore, Jakarta and Ho Chi Minh City buying teams shortlist a regional pump maker with a Ho Chi Minh City service centre alongside Vireon. We require written local service-response commitments and two in-region references before any Vireon award, and we slow Vireon-only sign-offs. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Existing presence`)
- **Trade policy and regulators (US, EU, ASEAN)**: No change to US duty rates or SEA procurement rules in the next three months. Hold the US duty on EU process equipment and pumps at 15%, and keep EU-made pumps and separators at 0% duty in Singapore and Vietnam. Publish no new tariff relief before the next tariff-rate reading. (`decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `events_log.csv#2026-11-15-33`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales redirects effort to North American deals through Harbor Ridge in Q1 2027. Reps prioritise the four separator accounts asking for price protection and joint Harbor Ridge pursuits on price-lost deals. SEA effort eases to about 90 and is not expanded. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `company_profile.csv#Harbor Ridge commercial model`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations keeps US separator assembly in Brno. Before the two fitters leave in November, Aino Niemi moves cross-trained fitters from non-US lines and adds scheduled overtime to lift US assembly hours to about 406 a week by December. Oskari Laine reports weekly to the brno-capacity follow-up, and the 400-hour tripwire is checked monthly. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `meetings.csv#brno-capacity`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)

*World update:* Case date 2026-11-23. US separators: 11 open orders, EUR 6.2M list, 4 price-protection requests, margin 31% at 5% duty vs 18% at 15%. Brno US hours read 376, below the 400 tripwire. Two US service contracts lapsed (EUR 231k/yr). The SEA budget is proposed, not yet approved, and SEA incentives are flat.
- Chain us_competitor -> us_customers -> harbor_ridge: Tallgrass list-price holds and renewal offers push customers to discount or lapse, and Harbor Ridge then asks Vireon to fund price protection.
- Chain us_customers -> harbor_ridge: Price-protection demands on four accounts depend on Vireon funding, which the plan does not do. Harbor Ridge joins only if Vireon pays.
- Chain sales_org -> harbor_ridge: The 60% US bonus weighting and 1.5x accelerator pull effort to US deals, which triggers the 3% Harbor Ridge rebate from the international growth budget.
- Chain sea_competitor -> sea_customers -> sales_org: Competitor lock-ins and dual-sourcing slow SEA awards, while flat quotas and no-commission hires give reps little reason to push SEA, so the spearhead ramp weakens.
- Chain us_customers -> operations: Held POs may cut US volume, but Brno overtime and transfers are still committed, so cost rises while demand may fall.

*Surprise for next round:* In the December review the Brno tripwire is formally recognised as fired (376 vs 400). Operations proposes moving US separator assembly to Tampere, while Harbor Ridge reports US volume still down, which lifts the cost and timing risk for the four price-protected deliveries. (plausible because: Brno data is already 376 with three weeks below 400, and the decision's tripwire reads armed at the stale 410 reading. Harbor Ridge November volume is -27% yoy.)

*Vireon responds:* Grant price protection to the four separator accounts now, keep list elsewhere, and keep the EUR 6M spearhead in Southeast Asia with no US spend.. Change course if: Change course if the effective US duty on EU dosing-pump imports falls below 5%, or if Brno weekly hours stay under 400 for the next readings, pushing the Tampere move decision.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge puts extra selling effort on the 11 open US separator deals from December and joins Vireon in Q1 2027 price-lost pursuits. We back price protection for the four accounts only if Vireon funds any price concession, and we keep quoting at list and pushing renewals at list. (`company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-10-22-26`, `harbor_ridge_monthly.csv#last6`)
- **Tallgrass Pump Works and other US local makers**: From March 2027 (month 3), Tallgrass sales targets the four Vireon separator accounts (Juniper Reach Poultry, Brindlemoor Water, Juniper Reach Wastewater, Rushholt Produce) and the open US separator deals with list-price quotes and 8-week lead times, using Brno's delivery risk as the pitch. Tallgrass holds list through Q1 2027 and does not follow further local increases. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2025-07-01-5`)
- **Regional pump makers in Southeast Asia**: Singapore team and SEA distributors lock in the largest contested SEA accounts with multi-year service agreements, keep tender pricing up to 3% below list, and reinforce HCMC and Jakarta coverage through distributors within 90 days. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: We four open-order buyers hold our POs until Vireon grants written price protection and confirms a firm Brno or Tampere delivery date. Service contracts renew only with a discount, otherwise they lapse. We do not accept list-price renewals. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `decisions.csv#spearhead-southeast-asia`, `company_profile.csv#Harbor Ridge commercial model`)
- **Water utilities and food processors in Southeast Asia**: Our Singapore, Jakarta and HCMC buying teams shortlist a regional pump maker with an HCMC service centre alongside Vireon over Dec 2026 to Feb 2027. We require written local service-response commitments and two in-region references before any Vireon award, and we slow Vireon-only sign-offs. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold the US duty on EU process equipment and pumps at 15% and publish no new tariff relief before the next tariff-rate reading. Keep Singapore and Vietnam 0% duty on EU-made pumps and separators. Make no change to SEA procurement rules in the next three months. (`spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `instruments.csv#tariff-rate`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's sales organisation (sales director and regional teams)**: Over Dec 2026 to Feb 2027, reps move effort to the four US separator accounts and to joint Harbor Ridge pursuits on price-lost deals. SEA selling effort drops to about 80, and SEA hiring is deferred because new hires earn nothing for six months. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Distributor rebate`, `company_profile.csv#Harbor Ridge commercial model`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations keeps US separator assembly in Brno and holds the tripwire response there. Before the two fitters leave in November, Aino Niemi cross-trains non-US fitters and schedules overtime to lift US assembly hours to about 406 a week by December. Oskari Laine reports weekly to brno-capacity. Tampere relocation is held as a fallback, not started, until the weekly readings show whether the 400-hour floor holds. (`decisions.csv#brno-assembly`, `headcount_monthly.csv#Brno`, `instrument_readings.csv#brno-assembly-hours-4`, `meetings.csv#brno-capacity`)

*World update:* Case date 2026-11-23. Brno US hours read 376, below the 400 tripwire, and three of the last four weeks were below 400. Four of eleven open US separator buyers want price protection, and the US tariff reading is 15.1%. SEA budget is still a proposal.
- Chain us_customers -> operations -> us_competitor -> sales_org: Buyers hold POs until protection and a firm delivery date are in writing. Brno hours sit below 400 after fitter departures, so Tampere relocation is a fallback. Tallgrass pitches 8-week lead times and list quotes on the same accounts, and reps shift effort to them.
- Chain harbor_ridge -> us_customers -> us_competitor: Harbor Ridge quotes and renews at list because its 23% commission is on list value. Buyers refuse list renewals and let contracts lapse. Tallgrass offers list-price renewals to the same service customers.
- Chain sales_org -> sea_competitor -> sea_customers: Bonus and accelerator reward only North American bookings, so SEA effort falls and hiring is deferred. A regional maker locks in accounts and HCMC buyers demand local SLAs and references, so SEA awards move away from Vireon before the spearhead budget lands.
- Chain trade_policy -> harbor_ridge -> us_customers: The 15% US duty holds with no relief before the next reading, so the US margin is 18% rather than 31%. Price protection is therefore costly, and Harbor Ridge asks Vireon to fund concessions.

*Surprise for next round:* In the December review, Brno US hours stay below 400 for a second consecutive week after the November fitter departures. Operations formally moves US separator assembly to Tampere, and the first price-protected deliveries slip past Q1. (plausible because: Brno hours are already below 400 for three of the last four weeks, headcount fell to 373 with two fitters leaving in November, and the Brno decision names 400 as its revisit tripwire.)

*Vireon responds:* Option 2: grant protection only with a firm delivery date; move EUR 2M from SEA to US defence; keep the four-account offer conditional.. Change course if: Restore full protection and EUR 6M SEA if Brno US hours hold at or above 400 for four consecutive weeks. Move the remaining SEA budget to US if the tariff reading falls below 5%.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps quoting at list and will not fund any price protection. It raises selling effort on the 11 open US separator deals and joins Vireon's Q1 2027 price-lost pursuits. It backs price protection only for the four accounts if Vireon funds the concession and gives a firm delivery date. (`company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-10-22-26`)
- **Tallgrass Pump Works and other US local makers**: From March 2027, Tallgrass sales targets the four Vireon separator accounts and open US separator deals with list-price quotes and 8-week lead times, pitching Brno delivery risk. Tallgrass holds list through Q1 2027 and does not follow further local increases. Sales also offers list-price renewals to Vireon's US service customers at renewal. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `events_log.csv#2025-07-01-5`, `spearhead_market_comparison.csv#Price position against local competitors`)
- **Regional pump makers in Southeast Asia**: Singapore team and SEA distributors lock in the largest contested accounts with multi-year service agreements, hold tender pricing up to 3% below list, and reinforce HCMC and Jakarta coverage through distributors within 90 days, with an HCMC service centre and in-region references ready for buyers. (`decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-02-01-11`, `events_log.csv#2025-11-12-10`, `incentive_plan_2027.csv#Southeast Asia quotas`, `spearhead_market_comparison.csv#Price position against local competitors`)
- **Vireon's US customers (water utilities, food processors)**: We keep our four separator POs on hold until Vireon gives written price protection plus a firm Brno or Tampere delivery date. From June 2027 (month 6) we shift part of the open separator volume to Tallgrass's 8-week quotes if no firm date exists. We renew service contracts only with a discount, otherwise let them lapse. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `decisions.csv#spearhead-southeast-asia`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Jakarta and HCMC buying teams shortlist the regional pump maker with an HCMC service centre alongside Vireon over Dec 2026 to Feb 2027. We require written local service-response commitments and two in-region references before any Vireon award, and we slow Vireon-only sign-offs. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Existing presence`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold. Trade policy keeps the US duty at 15% on EU process equipment and pumps, publishes no new tariff relief before the next tariff-rate reading, keeps 0% duty on EU-made pumps and separators in Singapore and Vietnam, and makes no SEA procurement change for three months. (`tariff-rate`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales keeps US effort at the four separator accounts and joint Harbor Ridge price-lost pursuits from Dec 2026 to Feb 2027, holds SEA effort at about 80 with no SEA hiring, and makes no SEA push to offset the EUR 2M cut. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `company_profile.csv#Harbor Ridge commercial model`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations fires the Brno tripwire and moves US separator assembly to Tampere from January 2027. Brno keeps only work already in progress. Aino Niemi and Oskari Laine run the transfer and report weekly to brno-capacity. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `meetings.csv#brno-capacity`)

*World update:* Case date 2026-11-23. Brno US hours read 376 against a 400 floor, so the tripwire has fired. The SEA budget is unapproved and SEA effort is down to about 80. US separator margin is 31% at 5% duty and 18% at 15%. Tariff-end probability is 27%.
- Chain operations -> us_customers -> us_competitor -> harbor_ridge: The Brno tripwire leads to a Tampere move, which delays the four protected deliveries. Buyers hold POs for a firm date, and Tallgrass pitches Brno delivery risk at list price. Harbor Ridge refuses to fund concessions, so the delivery problem is left for Vireon to carry alone.
- Chain sales_org -> sea_competitor -> sea_customers: The sales bonus and the 1.5x accelerator pull reps to US deals. SEA effort falls to about 80 and hiring is deferred. Local rivals lock in accounts, and SEA buyers shortlist a regional pump maker with HCMC service, so SEA losses compound.
- Chain harbor_ridge -> us_customers -> us_competitor: Harbor Ridge earns 23% on list and 0 rebate, so it will not fund concessions. Price protection therefore depends on Vireon paying. Without it, buyers hold POs and Tallgrass offers list-price quotes to the same accounts.
- Chain us_customers -> us_competitor: Buyers renew service only at a discount and let contracts lapse otherwise. Tallgrass offers list-price renewals at the same moment, so lapsed customers are pulled to a competitor.

*Vireon responds:* Stay the course: hold the four POs until price protection and a firm delivery date are written; keep SEA at about 80 effort; no lever moves.. Change course if: Effective US duty falls below 5% (revisit trigger), or Brno US hours hold at or above 400 for consecutive weeks after the Tampere transfer, or the SEA budget is approved in full.
