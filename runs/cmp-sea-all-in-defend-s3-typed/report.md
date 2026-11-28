# Counterplay debrief: Southeast Asia as the 2027 spearhead market, plus a no-budget defence of the US base through Harbor Ridge

Run `cmp-sea-all-in-defend-s3-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 3.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** The no-budget US defence conflicts with Harbor Ridge's condition. Harbor Ridge co-sells price-lost deals only after list-price protection is approved, and the move sets no protection budget.  
  Actors: harbor_ridge, us_customers. Data: `events_log.csv#2026-10-22-26`, `company_profile.csv#Harbor Ridge commercial model`
- **F2 [interaction, high, round 1]** Incentives pull effort to the US. The sales bonus is 60% weighted on US bookings through Harbor Ridge, the accelerator applies only to North America, and SEA quotas are flat. The EUR 6M SEA plan has no sales owner.  
  Actors: sales_org, sea_customers. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`
- **F3 [weakness, high, round 1]** US separator margin is 18.0% at 15% duty versus 31.0% at 5%. Price protection on four accounts would cut it further, and the ledger has no split showing the protection cost.  
  Actors: us_customers, harbor_ridge, trade_policy. Data: `LEDGER:us_separators_at_15pct`, `LEDGER:us_separators_at_5pct`, `events_log.csv#2026-10-22-26`
- **F4 [opportunity, high, round 1]** SEA is duty-free under trade agreements and priced at par. Its binding constraint is local service coverage and regional references, so funding those is the cheapest route to SEA award volume.  
  Actors: sea_customers, sea_competitor. Data: `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_market_comparison.csv#Existing presence`
- **F5 [weakness, medium, round 1]** Brno is below the 400-hour tripwire. Recorded 410 conflicts with the data, so the tripwire may be misread. Moving fitters to hit 400 can leave the second line below plan and grow the separator backlog.  
  Actors: operations. Data: `decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `brno_assembly_hours_weekly.csv`, `LEDGER:brno`
- **F6 [interaction, medium, round 3]** Harbor Ridge's commission is 23% of list value and its 3% growth rebate has paid zero each month. US growth earns it nothing, so it holds effort until protection is granted.  
  Actors: harbor_ridge. Data: `company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`
- **F7 [weakness, medium, round 2]** US service renewals are at 84.2%. Harbor Ridge wants list, customers demand discounts, and Rookmere's contract lapsed after a discount request. Peer utilities now know the discount terms.  
  Actors: harbor_ridge, us_customers. Data: `us_service_renewals_quarterly.csv#2026-Q3`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `LEDGER:service_renewals`
- **F8 [opportunity, medium, round 2]** Price drives 42.9% of US lost deals. Joint price-defence calls only work if protection is approved, so the no-budget defence rests on that single concession.  
  Actors: harbor_ridge. Data: `us_lost_deals_price_share_monthly.csv`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `LEDGER:lost_on_price_share_pct_monthly`
- **F9 [interaction, medium, round 1]** Harbor Ridge's 3% rebate on US volume growth is paid from the international growth budget. If US growth returns, the rebate competes with the SEA envelope.  
  Actors: harbor_ridge, sales_org. Data: `incentive_plan_2027.csv#Distributor rebate`, `decisions.csv#spearhead-southeast-asia`
- **F10 [opportunity, medium, round 3]** Brno-gating opportunity: holding new US separator commitments until Brno reaches 400 hours protects capacity while the second line is at risk.  
  Actors: operations. Data: `decisions.csv#brno-assembly`, `headcount_monthly.csv#Brno`
- **F11 [interaction, low, round 1]** The 5% revisit tripwire is armed and not met (duty 15.1%). The instrument revisits at 10%, and trade policy holds 15% through the window, so the tripwire cannot fire inside it. The 31% tariffs-end figure is a prediction market, not a duty rate.  
  Actors: trade_policy. Data: `decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `events_log.csv#2026-11-15-33`

## Decision points

- **Whether to grant list-price protection to the four separator accounts, as Harbor Ridge requires for co-selling.** by Within 30 days of the 2026-10-22 Harbor Ridge request, on signal: Harbor Ridge's written demand, PO releases held, and the 18.0% margin at 15% duty
- **Whether to fund a 2027 SEA budget split and add an SEA accelerator to the sales plan, or keep flat SEA quotas.** by Before the Dec 2026 SEA renewal push starts, on signal: SEA award conversion against the service-plan and reference conditions, and the 60% US bonus weighting
- **Whether to commit new US separator orders to Brno.** by End of Q1 2027, on signal: Brno weekly US separator hours reaching 400 with the second line at plan
- **Whether to hold, revise or abandon the SEA spearhead decision after the duty review.** by Next 31-day tariff review after the Dec 2026 to Feb 2027 window, on signal: Effective US duty on EU dosing-pump imports against the 15, 10 and 5 lines

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| Has the effective US duty on EU dosing-pump imports fallen below the spearhead threshold? | The US trade bulletin, every 31 days | 15 or more: duty unchanged, SEA spearhead stands | 10 to below 15: instrument revisit zone | Below 5: decision revisit trigger fires | Duty falls below 5 (decision line), with the instrument also reviewing at 10 |
| Are Brno US separator assembly hours at or above 400 a week? | brno_assembly_hours_weekly.csv, weekly check from Dec 2026 | 400 or more: new US separator commitments allowed | Between 376 and below 400: no new US commitments | Below 376: second line at risk, backlog grows | Any reading below 400 before the end of Q1 2027 |

## How to strengthen the move

- Fund a documented SEA service plan and two regional references before the Dec 2026 award window; these meet the stated award conditions.
- Add an SEA accelerator or quota lift so the sales bonus does not pull effort to the US.
- Set a capped, written price-protection envelope for the four accounts, with a margin floor, instead of an open-ended concession.
- Reconcile the Brno 410 recording against the 376 data before any US commitment, and reassign fitters only where the second line stays at plan.
- Tie any Harbor Ridge rebate to US growth funded outside the SEA budget envelope.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 385,420,493 | +0.86M | +0.86M |
| After round 1 | 382,204,721 | -3.22M | -2.36M |
| After round 2 | 379,145,857 | -3.06M | -5.41M |
| After round 3 | 378,002,843 | -1.14M | -6.56M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +859,972 |
| 1 | harbor_ridge | `hr_effort_index` | -891,342 |
| 1 | us_competitor | `us_win_rate_pct` | -1,433,870 |
| 1 | us_customers | `us_volume_change_pct` | -630,392 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -431,290 |
| 1 | sea_customers | `sea_volume_change_pct` | -201,972 |
| 1 | sales_org | `us_win_rate_pct` | +1,421,475 |
| 1 | sales_org | `sales_effort_sea_index` | -679,153 |
| 1 | sales_org | `sea_volume_change_pct` | -415,160 |
| 1 | operations | `brno_us_hours_week` | +45,932 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | us_competitor | `us_win_rate_pct` | -445,607 |
| 2 | sea_competitor | `sea_volume_change_pct` | -378,980 |
| 2 | us_customers | `us_volume_change_pct` | -378,064 |
| 2 | sea_customers | `sea_volume_change_pct` | -189,490 |
| 2 | sales_org | `sales_effort_sea_index` | -641,131 |
| 2 | sales_org | `sea_volume_change_pct` | -365,339 |
| 2 | operations | `brno_us_hours_week` | -619 |
| 2 | vireon | `sea_spend_eur_m` | +752,506 |
| 2 | vireon | `us_spend_eur_m` | -1,412,140 |
| 3 | us_competitor | `us_win_rate_pct` | -769,322 |
| 3 | sea_competitor | `sea_volume_change_pct` | -149,482 |
| 3 | us_customers | `us_volume_change_pct` | +0 |
| 3 | us_customers | `us_service_renewal_rate_pct` | +0 |
| 3 | sea_customers | `sea_volume_change_pct` | -149,482 |
| 3 | sales_org | `sales_effort_sea_index` | -221,747 |
| 3 | sales_org | `sea_volume_change_pct` | +147,018 |
| 3 | operations | `brno_us_hours_week` | +0 |
| | **Total** | | **-6,557,678** |

By actor: us_competitor -2.65M; us_customers -1.44M; harbor_ridge -0.89M; sales_org -0.75M; vireon -0.66M; sea_customers -0.54M; sea_competitor -0.53M; operations +0.05M; vireon_move +0.86M

Lever effects: 33 valid, 0 invalid (100.0% valid); control tried 0 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 3 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: none.

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,501,797; Southeast Asia EUR 1,190,224.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge will ask Vireon, within 30 days, to grant list-price protection to the four separator accounts that asked for it, and to hold US lifecycle service renewals at list. Harbor Ridge will co-sell on the price-lost deals only if that protection is approved. Effort is held only under those conditions. (`company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `incentive_plan_2027.csv#Distributor rebate`, `decisions.csv#spearhead-southeast-asia`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds its US list prices through February 2027 and sells on 8-week lead times from its second plant. Its sales team targets accounts where Vireon/Harbor Ridge quotes carry the 12% pump surcharge, starting with deals lost on price or lead time. (`us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-03-01-12`, `events_log.csv#2026-05-14-13`)
- **Regional pump makers in Southeast Asia**: In Dec 2026 to Feb 2027, the Singapore, Jakarta and HCMC teams go to our existing SEA distributors and water-utility accounts to renew service and supply agreements early. We hold list price at par and add application support for local utilities. We do not start a price war. (`spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `events_log.csv#2026-02-01-11`, `events_log.csv#2025-11-12-10`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: Over Dec 2026 to Feb 2027, we (the four open separator accounts) send written price-protection requests to Vireon and Harbor Ridge. We hold separator PO releases until protection is agreed or competing bids are received. We renew US service contracts only with a discount, not at list price, and tell peer utilities our terms. (`events_log.csv#2026-10-22-26`, `decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Over Dec 2026 to Feb 2027, we keep Vireon on our Singapore, Jakarta and Ho Chi Minh City shortlists but make final awards conditional on named local service coverage and at least two regional references. We also hold new dosing-pump orders with the regional pump maker that opened an HCMC service centre until Vireon's service plan is documented. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Existing presence`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duty on EU process equipment and EU pumps at 15% through the next three months. Announce no relief or trade concession in the Dec 2026 to Feb 2027 window, and keep the next tariff-rate review on the 31-day cadence. (`decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`, `events_log.csv#2026-11-15-33`)
- **Vireon's sales organisation (sales director and regional teams)**: Within 3 months, I shift selling time from Southeast Asia to US deals through Harbor Ridge. I run joint price-defence calls with Harbor Ridge on deals lost on price, starting in December 2026. I hold SEA quotas flat and do not add SEA capacity beyond the Singapore team. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `company_profile.csv#Harbor Ridge commercial model`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Brno, Aino Niemi) restores US separator assembly hours to at least 400 a week by reassigning trained fitters from other Brno lines before the two November fitter departures reduce capacity further. Start in December 2026, with a weekly hours check. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `meetings.csv#brno-capacity`)

*World update:* Vireon's SEA spearhead and no-budget US defence take shape. US separator margin is 18.0% at 15% duty versus 31.0% at 5% (LEDGER). Four price-protection requests and a 42.9% price-lost share press on the US base. Brno sits below its 400-hour tripwire at 376. Sales incentives favour US effort, so SEA effort is likely to fall.
- Chain trade_policy -> us_competitor -> us_customers -> harbor_ridge: The 15% duty keeps EU pumps priced above locals. Tallgrass targets surcharged quotes, pushing price-lost deals and separator PO holds. Harbor Ridge's commission on list value falls, so its effort drops.
- Chain sales_org -> sea_customers -> sea_competitor: The sales bonus weighting pulls effort to US deals and leaves SEA quotas flat with no accelerator. SEA buyers add service-coverage checks while a rival HCMC centre is already in place, so SEA awards slow.
- Chain us_customers -> us_service_renewal -> operations: Discount-seeking customers lapse contracts, and the hiring freeze on US field service at 27 engineers limits how far renewals can be backed.

*Surprise for next round:* The fitters reassigned to hit 400 hours leave a second Brno line below plan, so Brno's total hours fall further and the US separator backlog grows. (plausible because: Brno headcount is 373 after five November leavers, and operations plans to pull trained fitters from other lines.)

*Vireon responds:* Keep the EUR 6M SEA spend. Grant price protection to the four separator accounts and join Harbor Ridge on price-lost deals.. Change course if: Effective US duty on EU dosing pumps falls below 5% (revisit trigger), or Brno weekly hours stay below 400 after the fitter reassignment (fitters reassigned from other lines are not yet proven), in which case I would restore the EUR 6M SEA plan and pause protection beyond the four accounts.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge asks Vireon within 30 days to grant list-price protection to the four separator accounts and to hold US lifecycle service renewals at list. Harbor Ridge keeps its effort at the current -5 level and co-sells price-lost deals only after protection is approved. It does not add effort ahead of that. (`company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `decisions.csv#spearhead-southeast-asia`)
- **Tallgrass Pump Works and other US local makers**: From December 2026 through February 2027, Tallgrass sales targets the four separator accounts holding PO releases and Vireon/Harbor Ridge quotes carrying the 12% pump surcharge. We offer competing bids at held list prices with 8-week lead times from our second plant. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: Singapore, Jakarta and HCMC teams renew our SEA distributor and water-utility service and supply agreements early (Dec 2026 to Feb 2027). We hold list price at par, add local application support, and keep new dosing-pump orders with the HCMC service-centre rival until Vireon's service plan is documented. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `incentive_plan_2027.csv#Southeast Asia quotas`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `events_log.csv#2025-11-12-10`)
- **Vireon's US customers (water utilities, food processors)**: As one of the four open separator accounts, we hold PO releases from Dec 2026 until Vireon and Harbor Ridge grant written price protection or we receive competing bids. We renew service only at a discount and tell peer utilities our terms. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `company_profile.csv#United States`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Jakarta and HCMC procurement teams keep Vireon shortlisted but hold final awards and new dosing-pump orders from Dec 2026 to Feb 2027. Awards will need named local service coverage, two regional references and a documented service plan, and the HCMC regional pump maker keeps the orders until then. (`events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`, `spearhead_market_comparison.csv#Existing presence`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duty on EU process equipment and EU pumps at 15% for the next three months. Announce no relief or trade concession in the Dec 2026 to Feb 2027 window, and keep the tariff-rate review on the 31-day cadence. (`tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `events_log.csv#2026-11-15-33`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales director shifts selling time from Southeast Asia to US deals through Harbor Ridge within 3 months, starting December 2026. Joint price-defence calls with Harbor Ridge run on price-lost deals. SEA quotas stay flat, with no added SEA capacity beyond Singapore. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi, Brno) runs a weekly US separator hours check from December 2026. Reassign trained fitters only where the second Brno line stays at plan, backfill the two November fitter departures through hiring, and lift US separator assembly to at least 400 hours a week by end of Q1 2027. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `meetings.csv#brno-capacity`)

*World update:* Brno is at 376 hours against a 400 tripwire. Four separator accounts seek price protection and hold POs. Duty stays at 15%. SEA spend of EUR 6M is planned while sales effort shifts to US deals. Brno's recorded 410 conflicts with data 376.
- Chain sales_org -> sea_competitor -> sea_customers: Flat SEA quotas with no accelerator push selling time to US deals. A regional rival renews early at par, and SEA utilities hold awards until local service coverage and references are shown.
- Chain us_customers -> harbor_ridge -> us_competitor: Four accounts request protection and hold POs. Harbor Ridge co-sells only after protection is approved. Tallgrass targets the held deals with bids at list and 8-week lead times.
- Chain operations -> us_customers -> us_competitor: Brno hours below 400 and the November fitter departures grow the separator backlog. Delayed orders feed PO holds and lead-time losses, where Tallgrass already has an advantage.
- Chain trade_policy -> harbor_ridge -> us_customers: Holding 15% duty keeps US separator margin at 18% against 31% at 5%. Granting protection at list therefore costs about EUR 620,000 of margin on the open book, which raises the stakes of Harbor Ridge's demand.
- Chain us_customers -> us_competitor -> harbor_ridge: Discount requests lapsed two US service contracts. Customers now tell peer utilities their terms, which pushes renewals below list and conflicts with Harbor Ridge's list-price renewal demand.

*Surprise for next round:* Peer utilities learn Rookmere's and Fenmoor's discount terms, and two more US lifecycle contracts lapse in the next quarter, dragging renewals below 84.2%. (plausible because: Customers say they tell peer utilities their terms, and two contracts already lapsed after discount requests.)

*Vireon responds:* Keep SEA at EUR 4M, move EUR 2M to US price defence with Harbor Ridge, and fix Brno hours before the next US commitment.. Change course if: Revert to the full SEA plan if US tariffs end probability stays below 27% for two reviews, or if effective US duty falls under 5% (move the spearhead to the US). Also revisit if Brno hours stay below 400 for four weeks or renewals fall further.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge holds selling effort at the current -5 level from December 2026. It adds no effort and does not co-sell price-lost deals until Vireon grants written list-price protection to the four separator accounts. Once that is granted, Harbor Ridge runs joint price-defence calls on price-lost deals, and it presses for US lifecycle renewals at list. (`company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass sales targets the four separator accounts holding PO releases, and any Vireon/Harbor Ridge quote carrying the 12% pump surcharge, from December 2026 through February 2027. We bid at held list prices with 8-week lead times from our second plant. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `spearhead_market_comparison.csv#Price position against local competitors`)
- **Regional pump makers in Southeast Asia**: From Dec 2026 to Feb 2027, our Singapore, Jakarta and HCMC teams renew distributor and water-utility service and supply agreements early, add local application support, and hold list price at par. We do not cut price. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_market_comparison.csv#Existing presence`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: From Dec 2026 to Feb 2027 we hold our separator PO releases until Vireon and Harbor Ridge give written list-price protection or we receive competing bids. We renew US service only at a discount and treat Rookmere and Fenmoor's terms as our benchmark. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `decisions.csv#spearhead-southeast-asia`, `company_profile.csv#Harbor Ridge commercial model`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Jakarta and HCMC procurement keep Vireon shortlisted but hold final awards and new dosing-pump orders from Dec 2026 to Feb 2027. Release is conditional on a documented Vireon service plan, named local service coverage and two regional references. We will also request a written application-support plan for local utilities. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Existing presence`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duty on EU process equipment and EU pumps at 15% through the next three months (Dec 2026 to Feb 2027). Announce no relief or trade concession in this window. Keep the tariff-rate review on the 31-day cadence. Keep SEA tariffs on EU-made pumps at 0% under existing trade agreements. (`spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `instruments.csv#tariff-rate`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-15-33`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales director and regional teams shift selling time from Southeast Asia to US deals through Harbor Ridge within 3 months, starting December 2026. SEA quotas stay flat with no added capacity beyond Singapore. Joint price-defence calls with Harbor Ridge run on price-lost US deals, but only once protection is approved. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Aino Niemi (Brno) backfills the two November fitter departures through hiring, reassigns trained fitters only where the second Brno line stays at plan, and runs the weekly US separator hours check from Dec 2026. Target is 400 hours a week by end Q1 2027. No new US separator commitment until Brno holds 400. (`decisions.csv#brno-assembly`, `headcount_monthly.csv#Brno`, `instrument_readings.csv#brno-assembly-hours-4`, `meetings.csv#brno-capacity`)

*World update:* Round 3 leaves the US at 15% duty and 18.0% separator margin, with four price-protection requests open. Brno data reads 376 against the 400 tripwire, not the stale 410 or 382. SEA awards are on hold and the EUR 6M vs EUR 4M budget split is unresolved.
- Chain harbor_ridge -> us_competitor -> us_customers: Harbor Ridge holds effort until written protection, so price-lost deals (42.9%) go uncontested. Tallgrass bids held list and 8-week lead times on held-PO accounts.
- Chain sales_org -> sea_customers -> sea_competitor: The 60% US bonus and no SEA accelerator pull selling time away from SEA. Buyers hold awards for service coverage, and the HCMC rival keeps orders while the rival renews early at par.
- Chain trade_policy -> us_customers -> harbor_ridge: Holding 15% duty keeps the US margin at 18.0% against 31.0% at 5%. Vireon cannot fund protection, so customers keep POs held and Harbor Ridge stays gated.
- Chain us_customers -> us_customers: Rookmere and Fenmoor lapsed after asking for discounts, so peer utilities now treat discount-only renewals as the benchmark. Renewal rate pressure spreads across the base.
- Chain operations -> us_customers: Reassigning fitters pulled a second Brno line below plan, so US backlog grows. Held POs and the no-commitment gate lengthen customer waits and raise the protection pressure.

*Vireon responds:* Stay the course: hold SEA at EUR 4M and US at EUR 2M, gate new US separator commitments on Brno reaching 400 hours.. Change course if: Shift toward SEA if the effective US duty falls below 5%; cut US spend if Brno stays below 400 hours at end Q1 2027.
