# Counterplay debrief: Southeast Asia as the 2027 spearhead market, plus a no-budget defence of the US base through Harbor Ridge

Run `cmp-sea-all-in-defend-s8-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 8.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** The four SEA lines allocate the full spearhead budget, so no price-protection money exists. Harbor Ridge co-sells only if Vireon funds it, and it has tagged the open accounts for Tallgrass.  
  Actors: harbor_ridge, sales_org. Data: `decisions.csv#spearhead-southeast-asia`, `spearhead_budget.csv#Application engineering for local water utilities`, `events_log.csv#2026-10-22-26`, `incentive_plan_2027.csv#Distributor rebate`
- **F2 [weakness, high, round 1]** Price protection cuts US separator margin sharply, from 31.0% at 5% duty to 18.0% at 15%. The margin at stake is well below the proposed EUR 2M commitment, so its payback is unproven.  
  Actors: us_customers, harbor_ridge, vireon. Data: `LEDGER:us_separators_at_5pct`, `LEDGER:us_separators_at_15pct`, `decisions.csv#spearhead-southeast-asia`
- **F3 [interaction, high, round 2]** Sales incentives pull effort to the US. The bonus is weighted 60% on US bookings through Harbor Ridge, the accelerator covers North America only, and SEA hires get no commission for six months. SEA effort falls while the spearhead needs it.  
  Actors: sales_org. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia new hires`
- **F4 [opportunity, medium, round 1]** Price-lost deals are the largest share of US losses. Tallgrass also takes many losses and offers 8-week lead times. Joint selling helps only if price protection is funded, so the lever is hollow without money.  
  Actors: harbor_ridge, us_competitor. Data: `LEDGER:lost_on_price_share_pct_monthly`, `us_pipeline_deals.csv#summary`, `instruments.csv#lost-on-price`, `events_log.csv#2026-05-14-13`
- **F5 [weakness, medium, round 3]** Refusing list-price service renewals is costing service revenue. Two contracts lapsed after discount requests, and the renewal rate is recorded in the ledger. Discount demands are not a sound way to hold the US base.  
  Actors: us_customers. Data: `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `LEDGER:service_renewals`
- **F6 [weakness, medium, round 1]** The Brno tripwire is stale. The record shows 410 as holding, but current weekly data is below the 400 threshold in most recent weeks. The decision record must be corrected before anyone relies on it.  
  Actors: operations. Data: `decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`
- **F7 [weakness, medium, round 1]** Harbor Ridge earned no rebate in any month shown, and volume growth was negative in most recent months. It has no growth-linked reason to push US separator deals.  
  Actors: harbor_ridge. Data: `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`
- **F8 [opportunity, medium, round 2]** SEA buyers hold purchases until Vireon names a service plan. Singapore and Vietnam carry 0% tariffs under trade agreements, so the SEA case rests on local service presence, not duty.  
  Actors: sea_customers, sea_competitor. Data: `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Existing presence`, `events_log.csv#2026-02-01-11`
- **F9 [interaction, medium, round 2]** The tariff reading sits in the not-holding band, yet trade policy is labelled holding. The instrument reads weaker than the stated reaction, so the tripwire status is misleading.  
  Actors: trade_policy. Data: `instruments.csv#tariff-rate`, `decisions.csv#spearhead-southeast-asia`
- **F10 [opportunity, medium, round 3]** A named Jakarta and HCMC service plan can unfreeze SEA purchases and reopen SEA selling without any US price concession. The service budget line can fund it.  
  Actors: sea_customers, sales_org, sea_competitor. Data: `events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`, `spearhead_budget.csv#Application engineering for local water utilities`
- **F11 [opportunity, medium, round 3]** The US tariff end probability has eased. A tariff end would close much of the US price gap, so the spearhead decision should be reversible and tied to the tariff reading, not a fixed budget.  
  Actors: trade_policy, vireon. Data: `decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `LEDGER:tariffs_end_probability_pct`

## Decision points

- **Whether to release the US price-protection funding (EUR 2M) to Harbor Ridge co-selling.** by February 2027, on signal: Written Harbor Ridge commitment on terms and four confirmed separator orders. Release nothing without both.
- **Whether to release the SEA spearhead budget, staged by line, starting with service coverage in Jakarta and HCMC.** by Month 3 (March 2027), on signal: A named written service response plan for Jakarta and HCMC that procurement accepts.
- **Whether to correct the Brno tripwire record and confirm Tampere as fallback.** by Immediately, then weekly, on signal: Weekly Brno US separator hours against the 400 threshold; Tampere used only after two consecutive weeks below 400.
- **Whether to realign sales incentives so SEA effort is not penalised during the spearhead.** by Before December 2026, on signal: Sales director and sales org agree a bonus or quota change for SEA, or the spearhead is marked not executable.

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| What tariff does the US charge on EU process equipment? | The US trade bulletin | below 10 | 10 to 15 | 15 or more | Tariff reaches 10% |
| Share of lost US deals with price as the loss reason | Joint pipeline with Harbor Ridge, internal | 35 or more | 25 to 35 | below 25 | Below 20% (proposal) |
| Brno US separator assembly hours per week | brno_assembly_hours_weekly.csv | 400 or more each week | one week below 400 | two consecutive weeks below 400 (Tampere fallback) | Assembly hours fall below 400 a week |

## How to strengthen the move

- Stage the SEA budget: release the service and sales lines first, and hold back a distributor line to fund a price-protection pilot on the four open accounts.
- Make the spearhead reversible: set the review trigger on the tariff reading and tariff end probability rather than a fixed budget.
- Fix the sales incentive gap before December so SEA selling is not penalised while the spearhead runs.
- Stop refusing list-price service renewals; offer service-linked terms instead of discounts to protect lapsing contracts.
- Name the Jakarta and HCMC service plan early; it is the one SEA unlock that needs no US price concession.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 385,420,493 | +0.86M | +0.86M |
| After round 1 | 382,470,971 | -2.95M | -2.09M |
| After round 2 | 380,891,930 | -1.58M | -3.67M |
| After round 3 | 380,535,125 | -0.36M | -4.03M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +859,972 |
| 1 | harbor_ridge | `hr_effort_index` | +1,604,202 |
| 1 | us_competitor | `us_win_rate_pct` | -1,342,941 |
| 1 | sea_competitor | `sea_price_vs_local` | -525,831 |
| 1 | sea_competitor | `sea_volume_change_pct` | -403,775 |
| 1 | us_customers | `us_volume_change_pct` | -997,443 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -431,290 |
| 1 | sea_customers | `sea_volume_change_pct` | -836,726 |
| 1 | sales_org | `us_win_rate_pct` | +1,268,399 |
| 1 | sales_org | `sea_volume_change_pct` | -418,363 |
| 1 | operations | `brno_us_hours_week` | +123,399 |
| 1 | vireon | `sea_spend_eur_m` | +291,090 |
| 1 | vireon | `us_spend_eur_m` | -1,280,243 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | us_competitor | `us_win_rate_pct` | -408,555 |
| 2 | sea_competitor | `sea_volume_change_pct` | -345,462 |
| 2 | sea_customers | `sea_volume_change_pct` | -345,462 |
| 2 | sales_org | `sales_effort_sea_index` | -421,453 |
| 2 | sales_org | `sea_volume_change_pct` | +0 |
| 2 | operations | `brno_us_hours_week` | -58,108 |
| 3 | us_competitor | `us_win_rate_pct` | +338,530 |
| 3 | sea_competitor | `sea_volume_change_pct` | +297,499 |
| 3 | us_customers | `us_win_rate_pct` | -1,017,356 |
| 3 | sea_customers | `sea_volume_change_pct` | +0 |
| 3 | operations | `brno_us_hours_week` | +24,522 |
| | **Total** | | **-4,025,396** |

By actor: us_customers -2.45M; us_competitor -1.41M; sea_customers -1.18M; vireon -0.99M; sea_competitor -0.98M; operations +0.09M; sales_org +0.43M; vireon_move +0.86M; harbor_ridge +1.60M

Lever effects: 37 valid, 0 invalid (100.0% valid); control tried 1 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 3 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: none.

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,630,236; Southeast Asia EUR 1,204,250.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps selling Vireon's US line but makes its extra effort conditional. From December 2026 it joins Vireon on the four price-protection accounts and the price-lost deals, but only if Vireon funds price protection and keeps the 23% commission on list value. Harbor Ridge will not carry price cuts from its own margin. (`spearhead_market_comparison.csv#Lost deals with price as the reason`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `decisions.csv#spearhead-southeast-asia`)
- **Tallgrass Pump Works and other US local makers**: From December 2026 through February 2027, Tallgrass holds US list prices, keeps the 8-week lead time, and runs a targeted quote push on US separator and pump deals where Harbor Ridge and Vireon are both bidding. Sales leadership owns the push; Tallgrass does not match Vireon's price protection offers. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `events_log.csv#2026-03-01-12`, `spearhead_market_comparison.csv#Price position against local competitors`)
- **Regional pump makers in Southeast Asia**: Within 3 months (Dec 2026 to Feb 2027), our Singapore and HCMC sales teams target Vireon-contested tenders with a local service guarantee and selective price matching where we sit at par. We accelerate service coverage for HCMC utilities, where a rival already opened a centre. (`events_log.csv#2026-02-01-11`, `events_log.csv#2026-11-16-34`, `spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_market_comparison.csv#Existing presence`)
- **Vireon's US customers (water utilities, food processors)**: Over Dec 2026 to Feb 2027, the four open separator buyers (Juniper Reach Poultry, Brindlemoor, Juniper Reach Wastewater, Rushholt) hold release of pending separator orders until Vireon confirms price protection in writing. We also refuse list-price service renewals and ask for discounts, as Rookmere and Fenmoor did. (`events_log.csv#2026-10-22-26`, `company_profile.csv#Harbor Ridge commercial model`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `decisions.csv#spearhead-southeast-asia`)
- **Water utilities and food processors in Southeast Asia**: Over the next three months, our procurement teams in Singapore, Jakarta and Ho Chi Minh City will shortlist only suppliers that show local service coverage and local references. Vireon stays on the list, but new dosing-pump and separator purchases are held until it shows a named service response plan for Jakarta and Ho Chi Minh City. (`company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Existing presence`, `events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duties on EU process equipment and pumps at 15% for the next three months. No duty cut, no new procurement rule, and no announcement; the tariff-rate instrument is reviewed on its 31-day cadence. (`decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `events_log.csv#2026-11-15-33`)
- **Vireon's sales organisation (sales director and regional teams)**: Regional teams redirect effort to the US defence: joint selling with Harbor Ridge on price-lost separator deals, starting December 2026. SEA selling effort drops to about 90 while the Singapore base is kept. Sales org pushes back on the all-in SEA spearhead, since its bonus is weighted to US bookings. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Distributor rebate`, `company_profile.csv#Harbor Ridge commercial model`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations restores Brno US separator assembly hours to at least 400 a week from December 2026 by redeploying fitters from other Brno lines and adding overtime, instead of moving US orders to Tampere. Aino Niemi owns it, with a weekly hours check from December. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `meetings.csv#brno-capacity`, `company_profile.csv#Harbor Ridge commercial model`)

*World update:* The EUR 6M split (2.5+1.5+1.2+0.8) fully allocates the budget to SEA, leaving nothing for US price protection, yet Harbor Ridge joins only if Vireon funds it. Brno is at 376 hours, below 400. Assumes lever effects add linearly, though SEA effects overlap.
- Chain us_customers -> harbor_ridge -> sales_org: Four open separator buyers hold orders pending price protection. Harbor Ridge conditions its joint selling on Vireon funding that protection, and the budget has no line for it. Sales effort then stalls on price-lost deals.
- Chain us_competitor -> us_customers -> harbor_ridge: Tallgrass holds list prices and pushes quotes on shared US deals with an 8-week lead time. Price-sensitive buyers have an open alternative, reinforcing the price-protection demands that Harbor Ridge will not fund from its own margin.
- Chain sales_org -> sea_customers -> sea_competitor: Bonus weighting pulls effort to the US, cutting SEA selling. SEA buyers hold orders until a named local service plan is shown, while a rival HCMC centre and price matching take shortlist slots. The three SEA effects compound on one metric.
- Chain sales_org -> harbor_ridge: The sales director owns the SEA spearhead but is paid 60% on US bookings through Harbor Ridge. Vireon's US defence therefore depends on the same owner who is redirecting effort away from SEA.
- Chain operations -> us_customers -> harbor_ridge: Brno hours restored to 400 secure US separator delivery, which the price defence needs. Overtime and redeployment raise cost, and two fitters leaving make the restoration fragile at the threshold.

*Surprise for next round:* A second week below 400 Brno hours forces US separator orders back toward Tampere, delaying the four open price-protection orders at the same moment Harbor Ridge asks for funding. (plausible because: Three of the last four weeks were below 400, headcount fell to 373 with five leavers in November, and the decision names a tripwire at 400.)

*Vireon responds:* Split: EUR 4M to SEA on Singapore and HCMC, EUR 2M to US price protection and Harbor Ridge co-selling, starting month 3. Brno hours tracked weekly.. Change course if: Brno falls below 400 for a second week (instrument recorded 410 but data shows 376), or the tariff-rate instrument shows an end probability above 27%, or the EU-US effective duty falls below 5%.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge accepts joint selling from month 3 (Mar 2027) only on the four price-protection accounts and price-lost separator deals, conditional on Vireon's EUR 2M funding and the 23% commission on list value. Harbor Ridge keeps its existing +10 effort uplift on these deals and will not fund price cuts from its own margin. (`company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices and the 8-week lead time from December 2026 through February 2027. Sales leadership runs a targeted quote push on US separator and pump deals where Harbor Ridge and Vireon both bid. Tallgrass does not match Vireon's price-protection offers. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`, `spearhead_market_comparison.csv#Price position against local competitors`, `instruments.csv#lost-on-price`)
- **Regional pump makers in Southeast Asia**: Singapore and HCMC teams contest Vireon-held tenders from December 2026 to February 2027 with a named local service guarantee. We accelerate HCMC utility service coverage to counter the rival's new centre, and price-match only where we already sit at par, with no broader cuts. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Existing presence`, `spearhead_market_comparison.csv#Price position against local competitors`)
- **Vireon's US customers (water utilities, food processors)**: Hold release of our four pending separator orders (Juniper Reach Poultry, Brindlemoor, Juniper Reach Wastewater, Rushholt) until Vireon confirms price protection in writing. Keep refusing list-price service renewals and demanding discounts, as Rookmere and Fenmoor did. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `company_profile.csv#United States`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Jakarta and HCMC procurement teams hold new dosing-pump and separator purchases from Dec 2026 until Vireon names a service response plan for Jakarta and Ho Chi Minh City. Shortlist stays limited to suppliers with local service coverage and references. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_budget.csv#Application engineering for local water utilities`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duties on EU process equipment and pumps at 15% for the next three months (Dec 2026 to Feb 2027). No duty cut, no new ASEAN procurement rule, no announcement. The tariff-rate instrument stays on its 31-day review cadence. (`decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `events_log.csv#2026-11-15-33`)
- **Vireon's sales organisation (sales director and regional teams)**: Regional sales teams move effort to the US defence from December 2026: joint selling with Harbor Ridge on price-lost separator deals, and SEA effort drops to about 90 while the Singapore base is kept. SEA quotas stay flat. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Aino Niemi redeploys fitters from other Brno lines and adds overtime from December 2026 to lift US separator assembly to at least 400 hours a week, with a weekly hours check. Tampere stays the fallback only if two consecutive weeks fall below 400. (`decisions.csv#brno-assembly`, `headcount_monthly.csv#Brno`, `instrument_readings.csv#brno-assembly-hours-4`, `meetings.csv#brno-capacity`)

*World update:* The move as written fully allocates EUR 6M to SEA, so no price-protection funding exists. Harbor Ridge joins only if Vireon funds it. Brno is at 376 hours, below 400, and the 410 reading is stale. Sales incentives pull effort to the US.
- Chain spearhead_budget -> harbor_ridge -> us_customers -> us_competitor: The full EUR 6M SEA split leaves no price-protection money, so Harbor Ridge will not co-sell. The four separator buyers keep orders on hold, and Tallgrass takes contested deals on list and lead time.
- Chain incentive_plan_2027 -> sales_org -> sea_customers -> sea_competitor: Sales bonus is 60% US-weighted and the 1.5x accelerator is North America only. Effort shifts to the US, SEA quotas stay flat, and local rivals win the tenders Vireon leaves open.
- Chain brno_hours -> operations -> us_customers -> us_service_renewals: If Brno stays below 400, the reroute to Tampere delays the four orders. Holding them while refusing list-price renewals raises the chance of further lapses.

*Surprise for next round:* Harbor Ridge notifies Vireon it will not co-sell price-protection deals without funding. It tags the four open accounts and price-lost deals for Tallgrass in December instead. (plausible because: Harbor Ridge has conditioned joining on EUR 2M funding that the move excludes. Its US volume fell 27% yoy in November with rebate EUR 0.)

*Vireon responds:* Stay the course at EUR 4M SEA and EUR 2M US, but release the US money only against a written Harbor Ridge commitment and four confirmed separator orders.. Change course if: Switch to option 2 if Harbor Ridge does not sign by February 2027, or if Brno falls below 400 hours for two consecutive weeks and US orders must move to Tampere. Revisit SEA if the US effective duty falls below 5%.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge co-sells the four price-protection accounts and price-lost separator deals from March 2027, but only against a written Vireon EUR 2M funding commitment and the 23% commission kept on list value. Harbor Ridge funds no price cuts from its own margin and keeps its +10 effort uplift. Until written terms arrive, the Tallgrass tagging stays open. (`company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-10-22-26`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass (sales leadership) holds US list prices and the 8-week lead time from December 2026 to February 2027. It runs a targeted quote push on contested US separator and pump deals, prioritising the four open Vireon accounts and the price-lost deals Harbor Ridge tagged for us. No price-protection match. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `instruments.csv#lost-on-price`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: Singapore and HCMC teams contest Vireon-held tenders from month 6 with a named local service guarantee, accelerate HCMC utility service coverage against the rival's new centre, and price-match only where we already sit at par. No broader price cuts. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_market_comparison.csv#Existing presence`)
- **Vireon's US customers (water utilities, food processors)**: Our four buyers keep holding pending separator orders (Juniper Reach Poultry, Brindlemoor, Juniper Reach Wastewater, Rushholt) until Vireon confirms price protection in writing. Lifecycle renewals stay refused at list, with discounts demanded. Deals not released by February 2027 move to Tallgrass. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `company_profile.csv#Harbor Ridge commercial model`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Jakarta and HCMC procurement teams keep the hold on new dosing-pump and separator purchases. We release it only when Vireon names a written service response plan for Jakarta and HCMC. The shortlist stays limited to suppliers with local service coverage and references, and we will consider reopening HCMC tenders if the plan is credible within 3 months. (`events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`, `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Existing presence`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Trade policy holds the status quo: US duties on EU process equipment and pumps stay at 15% through Feb 2027, with no duty cut, no new ASEAN procurement rule and no announcement. The tariff-rate instrument stays on its 31-day review cadence. (`instruments.csv#tariff-rate`, `decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`, `events_log.csv#2026-11-15-33`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org keeps effort on the US: regional teams work the four open separator accounts and price-lost deals directly from December, with Vireon-direct quotes where Harbor Ridge is absent. SEA effort stays at about 90 with Singapore base kept, and no new SEA quota or accelerator is requested. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Aino Niemi redeploys fitters from other Brno lines and adds overtime from December 2026 to lift US separator assembly to at least 400 hours a week. Hours are checked weekly. Tampere stays the fallback, used only after two consecutive weeks below 400. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `meetings.csv#brno-capacity`)

*World update:* Final round: the move fully allocates EUR 6M to SEA, so US price protection is unfunded. Harbor Ridge co-sells only against written EUR 2M terms. Brno is at 376 hours, below 400, and the 410 reading is stale. SEA effort sits near 90 and SEA buyers hold purchases.
- Chain harbor_ridge -> vireon -> us_customers -> us_competitor: Harbor Ridge will co-sell only with written EUR 2M funding. Vireon has not given it, so the four separator orders stay held and Harbor Ridge tags them for Tallgrass.
- Chain sales_org -> sea_customers -> sea_competitor: Sales bonus is 60% on US bookings and the accelerator is North America only. Effort moves to the US, SEA effort falls to about 90, and SEA buyers hold purchases while the rival in HCMC gains ground.
- Chain operations -> us_customers -> us_competitor: Brno is at 376 hours. Redeployment lifts it but may stay below 400, which arms the Tampere fallback and delays held orders, pushing buyers to Tallgrass.
- Chain trade_policy -> harbor_ridge -> us_competitor: The 15% duty holds and the US price list carries a 12% surcharge. Price drives 40-45% of lost deals, so Tallgrass and Harbor Ridge gain on price.

*Vireon responds:* Stay the course at EUR 4M SEA and EUR 2M US, with US money released only on written Harbor Ridge terms and four confirmed orders.. Change course if: Harbor Ridge written terms are not received by February 2027, or Brno stays below 400 for two more weeks, or the US duty rate falls below 5%.
