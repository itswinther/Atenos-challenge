# Counterplay debrief: Southeast Asia as the 2027 spearhead market (the sales director's proposal)

Run `cmp-sea-all-in-s6-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 6.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** The EUR 6M sales line has no owner. SEA quotas are flat with no accelerator, new SEA hires earn no commission for six months, and the sales director's bonus is weighted toward US Harbor Ridge growth, so the plan pulls effort away from SEA.  
  Actors: sales_org. Data: `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`
- **F2 [interaction, high, round 1]** Shifting focus from the US exposes the US book to price. Price is the largest loss reason in the joint pipeline. US margin is 31% at a 5% duty and 18% at 15% on the same list value.  
  Actors: us_customers, us_competitor, harbor_ridge. Data: `spearhead_market_comparison.csv#Lost deals with price as the reason`, `us_pipeline_deals.csv#summary`, `LEDGER:us_separators_at_5pct`, `LEDGER:us_separators_at_15pct`
- **F3 [opportunity, high, round 1]** SEA has a real price edge: Singapore and Vietnam carry 0% duty and SEA price sits at par, while the US carries a 12% surcharge. Utilities award nothing until a named local service contact and reference site exist, so local service is the gate.  
  Actors: sea_customers, sea_competitor, trade_policy. Data: `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-11-16-34`
- **F4 [weakness, medium, round 1]** The Brno tripwire is stale. It recorded a holding reading while the data shows US separator hours below the 400 floor, and the fitter count fell from 12 to 10. The Tampere fallback is due if 400 is not reached by mid-January.  
  Actors: operations, us_customers. Data: `decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `events_log.csv#2026-09-25-21`, `headcount_monthly.csv#Brno`, `LEDGER:brno`
- **F5 [weakness, medium, round 1]** The SEA tripwire sits far below the current duty. It fires below 5% while the duty stands at 15.1%, and the instrument revisits at 10%. Tariff-end probability fell from 31% to 27%, so the gate may not fire in the budget year and has no reversal plan.  
  Actors: trade_policy, sales_org. Data: `decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `us_tariffs_end_probability_daily.csv`, `events_log.csv#2026-11-15-33`, `LEDGER:tariffs_end_probability_pct`, `LEDGER:instrument_drift`
- **F6 [interaction, medium, round 2]** US separator orders and service renewals are held until Vireon answers in writing on price protection. Tallgrass is targeting the same accounts on lead time, and one US utility has already signed with Tallgrass.  
  Actors: us_customers, us_competitor. Data: `us_separator_orders_open.csv`, `LEDGER:service_renewals`
- **F7 [interaction, medium, round 3]** The SEA case rests on demand growth of at least 8% a year, but the near-term loss is share. Utilities freeze awards, and a regional pump maker opened a Ho Chi Minh City service centre.  
  Actors: sea_customers, sea_competitor. Data: `assumptions.csv#sea-demand`, `events_log.csv#2026-02-01-11`
- **F8 [interaction, low, round 1]** Harbor Ridge, the channel partner for most US volume, opposes the proposal and withholds any SEA pitch. Its rebate is zero on the current volume trend, yet it is paid from the international growth budget that funds SEA.  
  Actors: harbor_ridge. Data: `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`

## Decision points

- **Release the SEA sales-expansion line only after the incentive plan adds an SEA accelerator or commission for new hires.** by 2026-12-31, on signal: Incentive plan for 2027 changed to pay SEA hires and quotas.
- **Name a local SEA service contact and reference site in Ho Chi Minh City to pass the utility gate.** by 2027-02-28, on signal: Utilities still freezing awards and the 90-day window is running.
- **Move US separator final assembly to Tampere, or keep it at Brno.** by 2027-01-15, on signal: Brno US separator hours at or above 400 a week, per the weekly data.
- **Give the written price-protection answer for the four accounts and the service-renewal discount, then release held US orders.** by 2027-02-28, on signal: Held US orders and renewals still open, with Tallgrass winning accounts on lead time.
- **Scale SEA spend beyond the gated amount, or hold it, against the duty reading.** by Next 31-day tariff bulletin reading, on signal: Effective US duty on EU dosing-pump imports relative to the instrument bands.

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| What tariff does the US charge on EU process equipment? | The US trade bulletin | below 10 | 10 to 15 | 15 or more | Tariff reaches 10% |
| Are Brno assembly hours for US orders at or above the 400 floor? | brno_assembly_hours_weekly.csv weekly US separator hours | 400 or more a week | below 400 a week while backfill is under way | still below 400 by mid-January, so final assembly moves to Tampere | Mid-January 2027 |
| Is the effective US duty on EU dosing-pump imports below 5%? | The US trade bulletin, 31-day reading | 5% or above | below 10, the instrument revisit point | below 5%, so the SEA spearhead is revisited | Each 31-day bulletin reading |

## How to strengthen the move

- Add an SEA new-market accelerator and commission for new hires before any SEA hiring line is released.
- Use the application engineering line to name a local SEA service contact and reference site first, since utilities gate on it.
- Assign owners and dates for Brno backfill and the Tampere move, and re-read the Brno tripwire against weekly data, not the stale reading.
- Replace the 5% trigger with a ladder on the instrument bands (below 10, 10 to 15, 15 or more) and add a reversal plan.
- Answer the four US price-protection requests in writing so held orders can move while SEA price stays at par.
- Assumption: the EUR 6M budget is proposed, not funded, and the sales-line and incentive effects rest only on the cited plan terms.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 385,420,493 | +0.86M | +0.86M |
| After round 1 | 380,942,082 | -4.48M | -3.62M |
| After round 2 | 380,275,959 | -0.67M | -4.28M |
| After round 3 | 381,074,143 | +0.80M | -3.49M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +859,972 |
| 1 | harbor_ridge | `hr_effort_index` | +1,799,002 |
| 1 | us_competitor | `us_win_rate_pct` | -1,439,933 |
| 1 | sea_competitor | `sea_volume_change_pct` | -392,621 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -431,290 |
| 1 | us_customers | `us_volume_change_pct` | -1,201,668 |
| 1 | sea_customers | `sea_volume_change_pct` | -785,242 |
| 1 | sales_org | `sales_effort_sea_index` | -1,290,148 |
| 1 | operations | `brno_us_hours_week` | +191,132 |
| 1 | vireon | `sea_spend_eur_m` | +698,233 |
| 1 | vireon | `us_spend_eur_m` | -1,625,876 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | us_competitor | `us_win_rate_pct` | -424,726 |
| 2 | sea_competitor | `sea_volume_change_pct` | -163,502 |
| 2 | sea_customers | `sea_volume_change_pct` | +0 |
| 2 | operations | `brno_us_hours_week` | -77,895 |
| 3 | us_competitor | `us_win_rate_pct` | +699,959 |
| 3 | sea_competitor | `sea_volume_change_pct` | -288,033 |
| 3 | sales_org | `sales_effort_sea_index` | +386,257 |
| 3 | operations | `brno_us_hours_week` | +0 |
| | **Total** | | **-3,486,378** |

By actor: us_customers -1.63M; us_competitor -1.16M; vireon -0.93M; sales_org -0.90M; sea_competitor -0.84M; sea_customers -0.79M; operations +0.11M; vireon_move +0.86M; harbor_ridge +1.80M

Lever effects: 30 valid, 0 invalid (100.0% valid); control tried 2 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 0 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: none.

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,662,081; Southeast Asia EUR 1,202,095.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge tells Vireon in December 2026 that it will not accept SEA as the 2027 spearhead without a US plan. We will push price protection for the four accounts that asked, and raise our selling effort on Vireon US separators and pumps. We will also demand the tripwire be reviewed against the current 15.1% duty. (`company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `incentive_plan_2027.csv#Sales leadership bonus`, `decisions.csv#spearhead-southeast-asia`)
- **Tallgrass Pump Works and other US local makers**: Hold Tallgrass US list prices through Q1 2027 (no 2% increase) and target Vireon's US pipeline accounts with an 8-week lead-time offer, led by our account executives from December 2026. (`events_log.csv#2026-11-16-34`, `spearhead_market_comparison.csv#Price position against local competitors`, `us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `decisions.csv#spearhead-southeast-asia`)
- **Regional pump makers in Southeast Asia**: Within 90 days, our Singapore, Jakarta and Ho Chi Minh City teams lock in water-utility and food-processing accounts with multi-year service bundles, and offer distributors volume rebates tied to exclusivity. We hold list prices rather than cutting. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_market_comparison.csv#Existing presence`, `company_profile.csv#Southeast Asia`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: Within three months (Dec 2026 to Feb 2027), US purchasing and operations ask Vireon in writing for price protection on open separator orders and a service-renewal discount. Until Vireon answers, we hold new US equipment orders and renew no service contract at list. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `events_log.csv#2026-10-22-26`, `decisions.csv#spearhead-southeast-asia`)
- **Water utilities and food processors in Southeast Asia**: Over the next three months we will keep Vireon on our existing SEA shortlists but will not award new utility or processor contracts to it until it shows a named local service contact and a reference site. We will also invite the regional pump maker with a Ho Chi Minh City service centre to quote on our next tenders. (`company_profile.csv#Southeast Asia`, `events_log.csv#2026-02-01-11`, `events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: No change to US duties in the next three months. Trade policy keeps the 15% US duty on EU process equipment and pumps. The tariff-rate bulletin is re-checked at its next 31-day reading, and no ASEAN rule changes are announced. (`decisions.csv#spearhead-southeast-asia`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `events_log.csv#2026-11-15-33`, `instruments.csv#tariff-rate`)
- **Vireon's sales organisation (sales director and regional teams)**: From December 2026 through February 2027, the regional teams shift selling time from Southeast Asia toward North American pursuits, where the 1.5x accelerator applies. Southeast Asia coverage is held at the Singapore, Jakarta and Ho Chi Minh City teams, with no new hires pulled forward. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations reopens the armed Brno tripwire now. Brno hours for US orders are 376 a week against a 400 floor. Within December, Brno staffing backfills or cross-trains at least two separator fitters from its 373 headcount to lift hours to 400+. If that is not reached by mid-January, US separator final assembly moves to Tampere. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`)

*World update:* Within the first quarter, US separator orders (11 open, EUR 6.2M list) are held and renewals slip while Tallgrass holds price. Brno US hours sit at 376 against a 400 floor. SEA coverage thins as sales effort moves to North America. Ledger: US margin is 31% at a 5% duty and 18% at 15%, a EUR 620k gap on the same list value (us_separator_orders_open.csv). The SEA spearhead is proposed, not funded.
- Chain sales_org -> sea_customers -> sea_competitor: Accelerator pay pulls selling time from SEA. Utility and processor buyers withhold awards until Vireon shows local service, while the rival locks accounts with service bundles. SEA losses compound.
- Chain us_customers -> us_competitor -> harbor_ridge: Price-protection asks and held orders from four accounts pull US volume down. Tallgrass exploits it with held prices and 8-week lead times. Harbor Ridge raises effort, but its 60% US bonus makes it a counterweight to the proposal.
- Chain operations -> us_customers: Brno hours falling below 400 and fitters leaving can delay US separator delivery, which feeds the held-order and price-protection pressure. A Tampere fallback would add load to engineering.

*Surprise for next round:* Two more Brno separator fitters resign in December, taking the fitter count to 8. US hours drop below 400 for a fourth week and the Tampere fallback is triggered early. (plausible because: Fitters already fell from 12 to 10 and two resignations were recorded in November. Hours have been below 400 for three weeks.)

*Vireon responds:* Hybrid: keep EUR 3.5M in SEA, move EUR 2.5M to US defence, grant price protection to four US accounts, and gate the remaining SEA spend on US duty and Brno hours.. Change course if: Effective US duty falls below 5% (the sales director's tripwire), or Brno US hours are still below 400 at mid-January, triggering the Tampere move; then restore SEA spend to EUR 6M or reassess US assembly.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge will keep its US selling effort at the +10 index already in place from month 0 and put its account executives on the four price-protection accounts (Juniper Reach Poultry Processing, Brindlemoor Regional Water Utility, Juniper Reach Wastewater Commission, Rushholt Produce Packers). It will hold its rebate claim on US growth and withhold any SEA-linked pitch until Vireon names a US plan. (`company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices through Q1 2027 and keeps its 8-week lead-time offer. From December 2026, its account executives target Vireon's open US pipeline accounts, leaning on the lead-time advantage while Vireon's Brno hours sit below the 400 floor. (`events_log.csv#2026-05-14-13`, `events_log.csv#2025-07-01-5`, `events_log.csv#2026-03-01-12`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Price position against local competitors`)
- **Regional pump makers in Southeast Asia**: Within 90 days, our Singapore, Jakarta and Ho Chi Minh City teams lock in water-utility and food-processing accounts with multi-year service bundles, and offer distributors volume rebates tied to exclusivity. We hold list prices and do not cut. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Existing presence`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-11-16-34`)
- **Vireon's US customers (water utilities, food processors)**: US purchasing and operations hold the 11 open separator orders and renew no service contract at list. We require Vireon's written answer by Feb 2027 on price protection for the four accounts and a service-renewal discount. Meanwhile we request Tallgrass quotes with its 8-week lead time. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `events_log.csv#2026-10-22-26`, `decisions.csv#spearhead-southeast-asia`)
- **Water utilities and food processors in Southeast Asia**: Over Dec 2026 to Feb 2027 we keep Vireon on our SEA shortlists but award no new utility or processor contracts to it until it names a local service contact and a reference site. We invite the regional pump maker with a Ho Chi Minh City service centre to quote on our next tenders. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Trade policy holds the US duty at 15% on EU process equipment and pumps through the next three months. No change to US duties, and no ASEAN rule changes are announced. The tariff-rate bulletin is re-checked at its next 31-day reading. (`events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `instruments.csv#tariff-rate`, `events_log.csv#2026-11-15-33`)
- **Vireon's sales organisation (sales director and regional teams)**: Regional sales teams shift selling time from SEA toward North American pursuits from December 2026 through February 2027. Singapore, Jakarta and Ho Chi Minh City keep current coverage with no new hires pulled forward. Sales effort in SEA stays at the already-reduced level. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Executive long-term incentive`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations backfills or cross-trains at least two separator fitters from the 373 Brno headcount in December to lift US separator assembly hours to 400+ a week. If 400 is not reached by mid-January, US separator final assembly moves to Tampere. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`)

*World update:* Brno US hours sit at 376 against the 400 floor, with 10 fitters. Eleven open US separator orders (EUR 6.2M list) are held pending Vireon's written price-protection answer. Sales effort shifts from SEA to North America. SEA utilities withhold new awards. The SEA spearhead is proposed, not funded. [brno_assembly_hours_weekly.csv#since-2026-09; events_log.csv#2026-11-16-34]
- Chain us_customers -> us_competitor -> operations: Held US orders and paused renewals, plus Tallgrass's held price and 8-week lead time, cut US intake. Lower intake weakens the case for the Brno backfill, so the hours recovery is at risk.
- Chain sales_org -> sea_customers -> sea_competitor: Sales shifts to North America, leaving SEA coverage thin. Utilities withhold awards until a named service contact exists, and the rival locks in accounts with bundles and exclusivity rebates, compounding SEA volume loss.
- Chain sales_org -> harbor_ridge: The sales director's 60% US-bookings bonus and Harbor Ridge's 23% commission plus growth rebate push effort to the US. Harbor Ridge withholds any SEA pitch until a US plan exists.
- Chain trade_policy -> sales_org -> harbor_ridge: Holding 15% US duty keeps the tariff gap that drives the spearhead debate. Harbor Ridge demands the tripwire be reviewed against 15.1%, and the sales pull goes to the US.

*Surprise for next round:* Juniper Reach Wastewater Commission signs with Tallgrass on its 8-week lead time before Vireon answers the price-protection request. (plausible because: Four accounts asked for price protection, Vireon has not answered in writing, and lead time drives 39 of the joint losses. [events_log.csv#2026-10-22-26; us_pipeline_deals.csv#summary])

*Vireon responds:* Stay the course with the hybrid, gate further SEA spend on US duty and Brno hours, and answer the four price-protection requests in writing by Feb 2027.. Change course if: US effective duty falls below 5% (the proposal's tripwire), then reopen the full SEA spearhead allocation.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge holds selling effort at the +10 index from month 0 and puts its account executives on the four price-protection accounts (Juniper Reach Poultry, Brindlemoor, Juniper Reach Wastewater, Rushholt). We keep our rebate claim, withhold any SEA-linked pitch, and tell Vireon we need its written price-protection answer by Feb 2027. (`company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-11-16-34`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices through Q1 2027 (no 2% increase) and keeps its 8-week lead-time offer. From December 2026, account executives target Vireon's open US pipeline accounts, including the 11 held separator orders, with the lead-time offer, starting with the four price-protection accounts. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `brno_assembly_hours_weekly.csv#since-2026-09`, `events_log.csv#2026-11-16-34`)
- **Regional pump makers in Southeast Asia**: Within 90 days, our Singapore, Jakarta and Ho Chi Minh City teams lock in water-utility and food-processing accounts with multi-year service bundles, and offer distributors volume rebates tied to exclusivity. We hold list prices and do not cut. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-11-16-34`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: Our purchasing and operations hold the 11 open separator orders (EUR 6.2M list) and renew no service contract at list. We require Vireon's written answer by Feb 2027 on price protection for the four accounts and a service-renewal discount. Meanwhile we request Tallgrass quotes on its 8-week lead time. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `events_log.csv#2026-10-22-26`, `brno_assembly_hours_weekly.csv#since-2026-09`, `events_log.csv#2026-11-16-34`)
- **Water utilities and food processors in Southeast Asia**: Keep Vireon on our SEA shortlists but award no new utility or processor contracts until it names a local service contact and a reference site. Hold our Dec 2026 to Feb 2027 freeze, and keep inviting the HCMC-service-centre pump maker to quote on our next tenders. (`events_log.csv#2026-11-16-34`, `incentive_plan_2027.csv#Southeast Asia quotas`, `spearhead_market_comparison.csv#Existing presence`, `events_log.csv#2026-02-01-11`, `assumptions.csv#sea-demand`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold the US duty on EU process equipment and pumps at 15% through the next three months (Dec 2026 to Feb 2027). Make no ASEAN rule change. Re-check the tariff-rate bulletin at its next 31-day reading. (`events_log.csv#2026-11-16-34`, `tariff-rate`, `decisions.csv#spearhead-southeast-asia`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org keeps Singapore, Jakarta and Ho Chi Minh City at the reduced SEA effort, pulls no SEA hires forward, and directs NA pursuits and the 1.5x accelerator toward Harbor Ridge-linked US bookings through Feb 2027. SEA effort drifts slightly lower from month 6. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia new hires`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Brno plant lead, Aino Niemi) backfills or cross-trains at least two separator fitters from the 373 Brno headcount in December, targeting 400+ US separator assembly hours a week. If 400 is not reached by mid-January, US separator final assembly moves to Tampere, as the tripwire provides. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `events_log.csv#2026-09-25-21`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-11-16-34`)

*World update:* Through Feb 2027 the 11 US separator orders (EUR 6.2M list) and renewals stay held, Brno US hours sit at 376 against 400, and the 15% duty stands. SEA utilities freeze awards and sales effort shifts north. The EUR 6M SEA spearhead remains proposed, not funded.
- Chain us_customers -> us_competitor -> harbor_ridge: Held US orders and the price-protection demand give Tallgrass's 8-week lead time an opening. Tallgrass has already won Juniper Reach Wastewater. Harbor Ridge puts account executives on the other contested accounts.
- Chain operations -> us_competitor: Brno hours below the 400 floor weaken Vireon's lead-time offer against Tallgrass. A missed mid-January target moves US final assembly to Tampere, adding delay exactly where Tallgrass is attacking.
- Chain sales_org -> sea_customers -> sea_competitor: The accelerator pays only in North America, SEA quotas are flat and new SEA hires earn no commission for six months. Selling effort falls, utilities withhold awards, and the HCMC-service-centre pump maker takes tenders and locks in bundles.
- Chain harbor_ridge -> sales_org: The sales director's bonus is 60% weighted on US bookings through Harbor Ridge. Harbor Ridge withholds SEA pitches until Vireon names a US plan. Both pull effort away from the SEA spearhead.
- Chain trade_policy -> us_customers -> harbor_ridge: The 15% duty hold keeps US margin at 18%, not 31%, which amplifies price-protection pressure. Price drives 42.9% of lost deals, so the pressure sustains the US hold. The spearhead tripwire stays armed.

*Vireon responds:* Stay the course with the hybrid: EUR 3.5M SEA, EUR 2.5M US defence, price-protection answers in writing by Feb 2027, and SEA spend gated on duty and Brno hours.. Change course if: US duty falls below 5%, or Brno US hours reach 400+ for consecutive weeks, or SEA utilities lift the freeze after a named local service contact and reference site.
