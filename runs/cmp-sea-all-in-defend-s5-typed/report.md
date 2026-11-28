# Counterplay debrief: Southeast Asia as the 2027 spearhead market, plus a no-budget defence of the US base through Harbor Ridge

Run `cmp-sea-all-in-defend-s5-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 5.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 2]** Sales incentives pull effort to the US. The leadership bonus is 60% US via Harbor Ridge, SEA quotas are flat with no accelerator, and new SEA hires get no commission for six months. The EUR 6M SEA plan has no committed sales capacity.  
  Actors: sales_org, sea_customers. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia new hires`, `decisions.csv#spearhead-southeast-asia`
- **F2 [weakness, high, round 1]** The no-budget US defence cannot deliver its own conditions. Harbor Ridge joins price-lost deals only with a funded, capped Vireon concession, and no US budget line exists to fund it.  
  Actors: harbor_ridge, us_customers, operations. Data: `events_log.csv#2026-10-22-26`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `decisions.csv#spearhead-southeast-asia`
- **F3 [weakness, high, round 1]** Price is the largest loss reason: 89 of 235 lost US deals, and 42.9% of lost deals monthly. Vireon's 12% surcharge and unfunded price protection leave this share open to Tallgrass and Bramwell.  
  Actors: us_competitor, harbor_ridge. Data: `us_pipeline_deals.csv#summary`, `us_lost_deals_price_share_monthly.csv`, `LEDGER:lost_on_price_share_pct_monthly`, `spearhead_market_comparison.csv#Price position against local competitors`
- **F4 [opportunity, high, round 3]** A capped, funded concession is the lever Harbor Ridge needs. Across the 11 open separator orders, margin at a 5% concession is far above margin at 15%, so a small capped concession protects most of the value.  
  Actors: harbor_ridge, us_customers. Data: `LEDGER:us_separators_at_5pct`, `LEDGER:us_separators_at_15pct`, `events_log.csv#2026-10-22-26`
- **F5 [weakness, high, round 1]** The Brno tripwire has fired: US assembly hours of 376 are below the 400 threshold, but the decision still reads Armed on the stale 410 reading. The planned backfill lever falls short of 400, and US separator capacity binds any price response.  
  Actors: operations. Data: `instrument_readings.csv#brno-assembly-hours-4`, `decisions.csv#brno-assembly`, `headcount_monthly.csv#Brno`, `LEDGER:brno`, `LEDGER:instrument_drift`
- **F6 [opportunity, high, round 1]** SEA is the cheaper market for EU kit: 0% tariff under trade agreements against 15% on EU pumps into the US. SEA price is at par with local competitors, so the spearhead logic holds.  
  Actors: trade_policy, sea_customers. Data: `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `spearhead_market_comparison.csv#Price position against local competitors`
- **F7 [opportunity, high, round 2]** Named regional service coverage is the cheapest lever to hold the SEA shortlist. Singapore, Jakarta and HCMC buyers hold new dosing-pump awards until Vireon names service coverage in writing.  
  Actors: sea_customers, trade_policy. Data: `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Price position against local competitors`, `tariff_schedule.csv#Vietnam-7`
- **F8 [interaction, medium, round 1]** The Harbor Ridge 3% growth rebate is paid from the international growth budget that funds SEA. Recent months are mostly negative, but one positive month would draw the pool before SEA spend is approved.  
  Actors: harbor_ridge, sales_org. Data: `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`
- **F9 [weakness, medium, round 2]** Discount-only renewals are losing contracts. Two US service contracts lapsed after discount requests, and the pattern repeats across the renewal base, which sits at 84.2%.  
  Actors: us_customers. Data: `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `LEDGER:service_renewals`
- **F10 [weakness, medium, round 3]** Four price-protection separator accounts are held open while Tallgrass quotes at or below list with 8-week lead times. Tallgrass already holds 52 of the 235 lost US deals.  
  Actors: us_competitor, us_customers. Data: `us_pipeline_deals.csv#summary`, `events_log.csv#2026-10-22-26`
- **F11 [interaction, medium, round 3]** SEA competitor and SEA customer effects act on the same lever, so applied together they risk double counting. SEA volume loss is kept at the lower-confidence level.  
  Actors: sea_competitor, sea_customers. Data: `sea_competitor`, `sea_customers`
- **F12 [signal, low, round 2]** The tariff-end probability fell from 31 to 27 and no tariff relief is announced. The 15% US duty is expected to hold through the next review, so the US price gap persists.  
  Actors: trade_policy. Data: `LEDGER:tariffs_end_probability_pct`, `instruments.csv#tariff-rate`

## Decision points

- **Approve the EUR 6M SEA spearhead spend and its sales capacity, including SEA hires and an SEA accelerator** by Q1 2027 review gate, on signal: Named regional service-coverage letter issued and SEA hires committed in Singapore, Jakarta and HCMC
- **Fund a capped Harbor Ridge concession and grant price protection on the four separator accounts** by Month 9 (from December 2026), on signal: Brno US separator hours at or above 400 a week, proven on the weekly report
- **Move new US separator orders to Tallgrass if Brno stays under capacity** by Month 6 (from December 2026), on signal: Brno US hours still under 400 a week
- **Cap the Harbor Ridge rebate draw on the international growth budget before SEA spend is approved** by December 2026, on signal: Any positive Harbor Ridge US volume growth month

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| What tariff does the US charge on EU process equipment? | The US trade bulletin | below 10 | 10 to 15 | 15 or more | Tariff reaches 10% |
| Are Brno US separator assembly hours at least 400 a week? | Weekly Brno US hours report (brno_assembly_hours_weekly.csv) | At least 400 a week | Below 400 in 3 of the last 4 weeks | A second fitter exit cuts capacity further | Hours fall below 400 a week |
| Is Harbor Ridge US volume growth positive in a month? | Harbor Ridge monthly channel data (harbor_ridge_monthly.csv) | Volume growth negative | A single positive month | Sustained positive growth triggering the rebate draw | Any positive month, before SEA spend is approved |

## How to strengthen the move

- Ring-fence the Harbor Ridge rebate from the SEA pool, or cap it, before SEA approval.
- Add a new-market accelerator for Singapore, Jakarta and HCMC reps; today it applies only to North America bookings.
- Replace the stale Brno 410 reading in the instrument with the current 376 so the tripwire re-tests the decision.
- Issue the named regional service-coverage letter to shortlisted SEA buyers now, not after spend lands.
- Fund the Harbor Ridge concession as a separate capped line sized to the 5% versus 15% margin gap, not from the SEA pool.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 385,420,493 | +0.86M | +0.86M |
| After round 1 | 382,252,714 | -3.17M | -2.31M |
| After round 2 | 380,617,212 | -1.64M | -3.94M |
| After round 3 | 379,995,918 | -0.62M | -4.56M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +859,972 |
| 1 | harbor_ridge | `hr_effort_index` | +1,448,036 |
| 1 | us_competitor | `us_win_rate_pct` | -1,348,573 |
| 1 | us_competitor | `us_service_renewal_rate_pct` | -132,837 |
| 1 | sea_competitor | `sea_volume_change_pct` | -785,242 |
| 1 | us_customers | `us_volume_change_pct` | -995,501 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -431,290 |
| 1 | sales_org | `sales_effort_sea_index` | -988,073 |
| 1 | operations | `brno_us_hours_week` | +65,701 |
| 2 | us_competitor | `us_win_rate_pct` | -406,966 |
| 2 | sea_competitor | `sea_volume_change_pct` | -372,160 |
| 2 | us_customers | `us_volume_change_pct` | -593,779 |
| 2 | sea_customers | `sea_volume_change_pct` | -372,160 |
| 2 | sales_org | `us_win_rate_pct` | +482,423 |
| 2 | sales_org | `sea_volume_change_pct` | -372,160 |
| 2 | operations | `brno_us_hours_week` | -701 |
| 3 | us_competitor | `us_win_rate_pct` | -410,140 |
| 3 | sea_competitor | `sea_volume_change_pct` | -499,058 |
| 3 | us_customers | `us_volume_change_pct` | +328,294 |
| 3 | sea_customers | `sea_volume_change_pct` | -41,390 |
| 3 | operations | `brno_us_hours_week` | +1,000 |
| 3 | vireon | `us_price_protection_accounts` | +0 |
| | **Total** | | **-4,564,603** |

By actor: us_competitor -2.30M; us_customers -1.69M; sea_competitor -1.66M; sales_org -0.88M; sea_customers -0.41M; vireon +0.00M; operations +0.07M; vireon_move +0.86M; harbor_ridge +1.45M

Lever effects: 30 valid, 0 invalid (100.0% valid); control tried 1 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 3 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: `sea_volume_change_pct` at [-13.2488, 13.2488] (revenue_margin_monthly.csv: largest |yoy| of SEA equipment revenue (complete quarters), 13.2%).

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,498,954; Southeast Asia EUR 1,308,931.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge accepts joint selling on the price-lost US pipeline (40-45% of lost deals) from Dec 2026, only if Vireon funds any price concession. I raise selling effort on separators and pursue renewals at list, but I will not commit to a rebate-linked volume target. (`company_profile.csv#Harbor Ridge commercial model`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `events_log.csv#2026-10-22-26`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass sales (Dec 2026 to Feb 2027) targets the US separator and pump accounts Vireon leaves unprotected: we offer quotes held at or below our current list, 8-week lead times, and a pitch to Harbor Ridge's lost-on-price deals. We will not raise prices in response to Vireon's surcharge. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Price position against local competitors`, `decisions.csv#spearhead-southeast-asia`)
- **Regional pump makers in Southeast Asia**: From December 2026, our regional sales director leads a defence of SEA utility accounts: hold list prices at par, lock multi-year service contracts with existing utilities, and put our application engineers into Jakarta and Ho Chi Minh City references before Vireon's spend lands. (`events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `events_log.csv#2026-02-01-11`)
- **Vireon's US customers (water utilities, food processors)**: Hold open separator orders from the four price-protection accounts (Juniper Reach Poultry, Brindlemoor, Juniper Reach Wastewater, Rushholt) until Vireon gives written price protection. Ask Harbor Ridge for quotes. Renew service contracts only with discounts, not at list. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `company_profile.csv#Harbor Ridge commercial model`, `decisions.csv#spearhead-southeast-asia`)
- **Water utilities and food processors in Southeast Asia**: Over the next three months, SEA buyers in Singapore, Jakarta and Ho Chi Minh City will shortlist only suppliers that show a local service presence and local references. We will ask Vireon for named regional service coverage before awarding new dosing-pump orders, and will keep the regional competitor with a Ho Chi Minh City service centre on the shortlist. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Existing presence`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duties on EU process equipment and pumps at 15% through the next review. Announce no tariff relief or new trade deal in the next three months, and keep SEA trade terms unchanged. (`decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `events_log.csv#2026-11-15-33`)
- **Vireon's sales organisation (sales director and regional teams)**: From December 2026, Vireon's sales org shifts rep time from Singapore, Jakarta and Ho Chi Minh City toward US separator deals routed through Harbor Ridge, joining Harbor Ridge on deals lost on price and prioritising the four separator accounts asking for price protection. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#New-market accelerator`, `company_profile.csv#Harbor Ridge commercial model`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations restores Brno US assembly hours to at least 400 a week by backfilling the two November fitter leavers and adding overtime, with a weekly hours report from December. US field service stays at 27 under the hiring freeze, and Harbor Ridge service visits are prioritised to the accounts most at risk of non-renewal. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `headcount_monthly.csv#US field service (remote)`, `company_profile.csv#Harbor Ridge commercial model`)

*World update:* Nov 2026: Brno US hours 376 (below 400 for 3 of the last 4 weeks), Harbor Ridge commission and volume swinging, US renewals at 84.2%, 4 separator accounts waiting on price protection, tariffs at 15.1%. Unfunded: price protection and the rebate. Sales bonus pulls effort to the US, leaving SEA hires uncommitted.
- Chain us_customers -> harbor_ridge -> sales_org -> sea_customers: Price-protection holds stall separator POs. Harbor Ridge joint selling needs Vireon-funded concessions. The 60% US bonus moves rep time from SEA, weakening SEA pipeline and service proof.
- Chain sales_org -> sea_competitor -> sea_customers: Flat SEA quotas and no commission for new hires cut SEA effort, while the SEA competitor locks service contracts and the Ho Chi Minh City rival stays shortlisted.
- Chain us_customers -> us_competitor: Discount-seeking renewals lapse and Tallgrass targets unprotected accounts with list-or-below quotes and 8-week lead times.
- Chain harbor_ridge -> incentive_plan_2027.csv: Any US volume growth triggers the 3% rebate, paid from the international budget, which has no line in the EUR 6M breakdown.
- Chain trade_policy -> us_competitor -> harbor_ridge: Duty held at 15% keeps EU pumps priced against local rivals, so Harbor Ridge needs price concessions that Vireon has not budgeted.
- Chain operations -> harbor_ridge: Brno hours under 400 slow separator delivery, which weakens the price-protection pitch on delayed deals.

*Surprise for next round:* Harbor Ridge reports positive US volume growth in December, triggering the 3% rebate and a EUR-amount draw on the international growth budget before SEA spend is approved. (plausible because: October 2026 volume growth was +10.8% yoy and the rebate is paid from the international growth budget with no budget line for it.)

*Vireon responds:* Stay the course on EUR 6M for Southeast Asia, no separator surcharge, no unfunded price protection, and Harbor Ridge joint selling only with a capped, funded concession.. Change course if: Revisit if the effective US duty rate on EU dosing-pump imports falls below 5%, or if Q4 renewals fall further below 84.2% with lapses rising for two quarters.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps its effort on Vireon separators at the current level and joins joint selling on price-lost US deals only where Vireon funds a capped concession. It also pursues renewals at list, without a rebate-linked volume target. (`spearhead_market_comparison.csv#Lost deals with price as the reason`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `events_log.csv#2026-10-22-26`, `harbor_ridge_monthly.csv#last6`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass (Dec 2026 to Feb 2027) pitches the four price-protection separator accounts and Harbor Ridge's lost-on-price US deals with quotes at or below current list, 8-week lead times, and no price rise in response to Vireon's surcharge. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `assumptions.csv#us-tariffs-stay-high`)
- **Regional pump makers in Southeast Asia**: Over the next three months, our regional sales director holds SEA list prices at par, locks multi-year service contracts with existing Singapore, Jakarta and Ho Chi Minh City utilities, and places application engineers in Jakarta and Ho Chi Minh City references before Vireon's spend lands. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_market_comparison.csv#Existing presence`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2025-11-12-10`)
- **Vireon's US customers (water utilities, food processors)**: Over the next three months, US purchasing holds open separator orders from the four price-protection accounts (Juniper Reach Poultry, Brindlemoor, Juniper Reach Wastewater, Rushholt) until Vireon gives written price protection. We ask Harbor Ridge and Tallgrass for competing quotes, and renew service contracts only with discounts. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `company_profile.csv#United States`)
- **Water utilities and food processors in Southeast Asia**: Buyers in Singapore, Jakarta and Ho Chi Minh City hold new dosing-pump awards until Vireon names regional service coverage in writing. We keep the Ho Chi Minh City service-centre competitor shortlisted and split new orders toward suppliers with local references. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Existing presence`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Trade policy and regulators (US, EU, ASEAN)**: No change. Hold US duties on EU process equipment and pumps at 15% through the next review, announce no tariff relief or new trade deal in the next three months, and keep SEA trade terms unchanged. (`instruments.csv#tariff-rate`, `decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `events_log.csv#2026-11-15-33`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org moves rep time from Singapore, Jakarta and Ho Chi Minh City to US separator deals routed through Harbor Ridge from December. Reps join Harbor Ridge on price-lost deals, prioritise the four price-protection separator accounts, and pursue renewals. SEA effort stays at -15 with no new SEA hires. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations backfills the two November Brno fitter leavers and adds overtime, lifting US separator assembly hours to at least 400 a week from month 3 (March 2027). Weekly hours report starts December 2026. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `world_update.csv#Nov 2026`)

*World update:* Nov 2026: Brno US hours 376, below the 400 tripwire for 3 of 4 weeks; the decision still reads Armed on the stale 410 reading. Renewals 84.2%; four separator accounts await price protection; tariffs 15.1%. Harbor Ridge volume growth is negative in 4 of 6 months. Tariff-end probability recorded 31, now 27.
- Chain us_customers -> us_competitor -> harbor_ridge: Vireon refuses unfunded price protection, so the four accounts hold orders and seek quotes. Tallgrass pitches at or below list. Harbor Ridge joint selling stays conditional on a funded concession, so the lost-on-price pool is not recovered.
- Chain us_customers -> us_service_renewals: Discount-only renewals plus list-price refusal lapse contracts, as at Fenmoor and Rookmere (EUR 231k a year combined), pushing renewal rate below 84.2%.
- Chain sales_org -> sea_customers -> sea_competitor: US-weighted bonus (60%) moves rep time out of Singapore, Jakarta and Ho Chi Minh City. Buyers need named local service coverage, which Vireon lacks, so the regional competitor with a service centre wins shortlists and locks utilities.
- Chain harbor_ridge -> decisions.csv#spearhead-southeast-asia: A positive December growth month triggers the 3% rebate, drawn from the international growth budget before SEA spend is approved, shrinking the EUR 6M SEA pool.
- Chain trade_policy -> sea_customers -> us_competitor: Unchanged 15% US duty keeps EU pumps above local US prices, while 0% SEA duty supports Vireon's SEA case. Tallgrass exploits the US gap.
- Chain operations -> us_customers: Brno hours (376) below 400 slow US separator assembly, adding delay to the four held accounts. The +18 hours lift reaches about 394, still under the tripwire.

*Surprise for next round:* Brno assembly hours fall further in December as the Nov leavers' backfill lags, and a second fitter exit cuts US separator capacity below the 376 reading. (plausible because: Headcount shows 4-5 leavers a month with hires of 2-3, and the 376 reading already sits below the 400 tripwire.)

*Vireon responds:* Stay the course on EUR 6M for Southeast Asia. Hold US price protection and separator surcharge until Brno capacity is proven. Cap any Harbor Ridge concession and fund it.. Change course if: Brno hours hold at or above 400 for consecutive weeks, or the tariff-end probability (now 27%) moves decisively. Then reopen option 2 price protection, with the capped Harbor Ridge concession.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge holds Vireon separator effort at the current +8 index (108) from December. It joins joint selling on price-lost US deals only once Vireon funds a capped concession in writing, and pursues service renewals at list, with no rebate-linked volume target. (`harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds quotes at or below current list through Feb 2027 on the four price-protection separator accounts and on Harbor Ridge's price-lost US deals, keeps 8-week lead times, and does not match Vireon's surcharge. Tallgrass sales pitches these accounts directly from December 2026. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: Singapore, Jakarta and HCMC SEA team: from December, hold list at par, lock multi-year service contracts with existing utilities, and place application engineers at Jakarta and HCMC reference sites. Pair with a named regional service-coverage letter for buyers. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_market_comparison.csv#Existing presence`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2025-11-12-10`)
- **Vireon's US customers (water utilities, food processors)**: From December, I keep the four price-protection separator orders on hold and ask Harbor Ridge and Tallgrass for competing quotes. I renew service contracts only at a discount. From month 6, if Brno hours stay under 400, I move new separator orders to Tallgrass. (`events_log.csv#2026-10-22-26`, `company_profile.csv#Harbor Ridge commercial model`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Water utilities and food processors in Southeast Asia**: Buyers in Singapore, Jakarta and Ho Chi Minh City hold new dosing-pump awards until Vireon names regional service coverage in writing. We split open orders toward suppliers with local references and keep the HCMC service-centre competitor shortlisted. We set a Q1 2027 review gate. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Existing presence`, `spearhead_budget.csv#Application engineering for local water utilities`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duties on EU process equipment and pumps at 15% through the next review. Announce no tariff relief or new trade deal in the next three months, and keep SEA trade terms unchanged. No lever change. (`instruments.csv#tariff-rate`, `events_log.csv#2026-11-15-33`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org keeps SEA effort at -15 with no new hires. Reps join Harbor Ridge on price-lost US separator deals only inside Vireon's capped, funded concession. Reps quote the four price-protection accounts without holding list, and prioritise accounts Brno can supply each week. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations backfills the Brno US separator fitter roles, adds overtime, and restates the Brno US hours target at 400 a week from December 2026. Weekly hours go to Aino Niemi and Oskari Laine, with a second-fitter-exit contingency plan ready. (`decisions.csv#brno-assembly`, `headcount_monthly.csv#Brno`, `instrument_readings.csv#brno-assembly-hours-4`, `meetings.csv#brno-capacity`, `World update: Nov 2026: Brno US hours 376`)

*World update:* Nov 2026 end state: Brno US hours 376 (below 400 in 3 of last 4 weeks; Armed tripwire still reads stale 410). Renewals 84.2%. Four price-protection accounts unresolved. Tariffs 15.1%. Harbor Ridge volume negative in 4 of 6 months. SEA effort at -15 with no hires.
- Chain operations -> us_customers -> us_competitor -> harbor_ridge: Brno hours below 400 limit Vireon's supply. Customers hold orders and move new volume to Tallgrass, which pitches price-lost deals at list. Harbor Ridge will not join price-lost deals without a funded concession.
- Chain trade_policy -> sales_org -> sea_customers -> sea_competitor: The 15% US duty and 60% US bonus weighting pull rep time to the US. SEA effort stays at -15, so buyers defer awards pending named service coverage, and the local rival gains share.
- Chain sea_competitor -> sea_customers -> sea_volume: Locked SEA contracts and a HCMC service centre keep awards with local suppliers. Vireon's unnamed regional service coverage keeps buyers shortlisting rivals.
- Chain us_customers -> service_renewals -> harbor_ridge: Discounted-only renewals let some customers lapse. Harbor Ridge pursues renewals at list, so renewal outcomes depend on whether Vireon funds concessions.

*Vireon responds:* Keep EUR 6M in SEA. Hold the four separator accounts until Brno proves 400 hours a week, then grant price protection from month 9 and fund a capped Harbor Ridge concession.. Change course if: Brno US hours fall below 400 for 4 consecutive weeks after March 2027 (withdraw protection), or the effective US duty on EU dosing pumps falls below 5% (revisit SEA spend per the move).
