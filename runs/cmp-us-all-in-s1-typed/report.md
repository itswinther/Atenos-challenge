# Counterplay debrief: The US as the 2027 spearhead market

Run `cmp-us-all-in-s1-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 1.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** The 15% duty keeps US margin at EUR 0.86M, against EUR 1.48M at 5% (a gap of EUR 0.62M). No tariff relief is expected in the window, so the spearhead rests on margin that does not clear.  
  Actors: trade_policy, harbor_ridge, us_customers. Data: `instruments.csv#tariff-rate`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `instrument_readings.csv#tariffs-end-probability-9`, `LEDGER:us_separators_at_15pct`, `LEDGER:us_separators_at_5pct`, `LEDGER:tariffs_end_probability_pct`
- **F2 [weakness, high, round 1]** The Brno tripwire fired: US assembly hours have been below 400 since 2026-11-09. The decision record and assumption still show it as armed or holding, and 11 open orders rest on that assumption.  
  Actors: operations. Data: `decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `assumptions.csv#brno-hours`, `LEDGER:brno`
- **F3 [interaction, high, round 2]** The US spearhead has two uncontrolled gates: Harbor Ridge's written price protection and Brno hours. Held orders leak to Tallgrass while both wait, and Tallgrass wins a large share of lost US deals.  
  Actors: harbor_ridge, operations, us_customers, us_competitor. Data: `events_log.csv#2026-10-22-26`, `us_separator_orders_open.csv`, `us_pipeline_deals.csv#summary`, `decisions.csv#brno-assembly`
- **F4 [weakness, high, round 2]** Price-protection delay has already cost orders: two of the four price-protection accounts moved open separator orders to Tallgrass in mid-January.  
  Actors: harbor_ridge, us_customers, us_competitor. Data: `events_log.csv#2026-10-22-26`, `us_pipeline_deals.csv#summary`
- **F5 [interaction, high, round 2]** Cutting SEA effort to 40 with no hires, while the HCMC rival opens shortlists, is a retreat. Buyers want city service that Vireon has not offered, so SEA bids are lost.  
  Actors: sales_org, sea_customers, sea_competitor. Data: `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`
- **F6 [weakness, medium, round 1]** Harbor Ridge's US volume growth was negative in four of the last six months, so the US push rests on a channel that is not yet growing.  
  Actors: harbor_ridge. Data: `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`
- **F7 [interaction, medium, round 1]** Sales pay rewards North American bookings through Harbor Ridge (1.5x accelerator, 60% bonus weight), but those bookings are paused, so the effort has no pipeline to convert.  
  Actors: sales_org, harbor_ridge. Data: `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`
- **F8 [weakness, medium, round 3]** Discount-only service renewals let three US contracts lapse, totalling EUR 355k a year of recurring revenue.  
  Actors: us_customers. Data: `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `LEDGER:service_renewals`
- **F9 [weakness, medium, round 2]** The Tampere fallback protects delivery but not margin, since Tampere is EU-made and faces the same 15% duty.  
  Actors: operations, trade_policy. Data: `decisions.csv#brno-assembly`, `instruments.csv#tariff-rate`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`
- **F10 [opportunity, medium, round 2]** Harbor Ridge earns a 23% commission on list value. A fast written price-protection answer for the four named accounts could release priority deals and align the channel.  
  Actors: harbor_ridge, us_customers. Data: `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`
- **F11 [opportunity, medium, round 2]** A city-level service commitment for Jakarta and HCMC counters the rival's HCMC centre at low cost and keeps the SEA option reversible.  
  Actors: sea_customers, sea_competitor. Data: `events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`

## Decision points

- **Whether to grant price protection in writing to the four named US accounts and confirm a Harbor Ridge-first channel.** by Dec 2026, on signal: Harbor Ridge commits in writing and the open separator orders are released, not moved to Tallgrass.
- **Whether to keep the US spearhead at 15% duty or re-plan the EUR 6M budget.** by Feb 2027, on signal: The monthly US trade bulletin reading on the EU pump duty, and whether margin still clears without a surcharge.
- **Whether to restore SEA effort or keep the cut to 40.** by Month 6, on signal: SEA shortlist share against the HCMC rival, and whether Vireon names city service commitments.

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| Is Brno US assembly at 400 hours a week or more? | brno_assembly_hours_weekly.csv | At least 400 hours a week for consecutive weeks, so held orders can be released from Brno. | Below 400 hours but recovering week on week; Tampere stays the fallback. | Below 400 hours with no recovery; the brno-assembly tripwire stays fired. | Brno holds 400 hours for consecutive weeks, or two weeks after the overtime and backfill start. |
| What tariff does the US charge on EU process equipment? | The US trade bulletin | Below 10 percent. | 10 to 15 percent. | 15 percent or more. | Tariff reaches 10 percent. |
| Has Harbor Ridge confirmed price protection in writing for the four named accounts? | events_log.csv | Written confirmation and Harbor Ridge-first channel agreed, with held orders released. | Confirmation given for some accounts only, or late. | No written confirmation; held orders move to Tallgrass. | Month 3 of the hold, or on any account moving orders to Tallgrass. |

## How to strengthen the move

- Confirm price protection in writing for the four named accounts this month, so held orders can be released and the Harbor Ridge channel tested.
- Correct the Brno decision record and assumption to show the breach since 2026-11-09, and set a dated recovery plan.
- Offer Jakarta and HCMC city-level service and spares commitments to counter the rival's HCMC centre and keep SEA reversible.
- Stop discount-only service renewals; offer service terms that keep the EUR 355k a year of lapsed contracts from leaving.
- Align sales pay with the paused pipeline, so effort is not rewarded for bookings that cannot convert.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 381,207,990 | -3.35M | -3.35M |
| After round 1 | 378,279,175 | -2.93M | -6.28M |
| After round 2 | 377,579,247 | -0.70M | -6.98M |
| After round 3 | 373,499,900 | -4.08M | -11.06M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `us_spend_eur_m` | -3,352,531 |
| 1 | harbor_ridge | `hr_effort_index` | +1,011,460 |
| 1 | us_competitor | `us_win_rate_pct` | -1,036,522 |
| 1 | sea_competitor | `sea_price_vs_local` | -201,724 |
| 1 | sea_competitor | `sea_volume_change_pct` | -252,454 |
| 1 | us_customers | `us_volume_change_pct` | -1,755,082 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -258,774 |
| 1 | sea_customers | `sea_volume_change_pct` | -682,903 |
| 1 | sales_org | `sales_effort_sea_index` | +0 |
| 1 | operations | `brno_us_hours_week` | +247,183 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | us_competitor | `us_win_rate_pct` | -422,915 |
| 2 | us_customers | `us_volume_change_pct` | +0 |
| 2 | us_customers | `us_service_renewal_rate_pct` | +0 |
| 2 | sea_customers | `sea_volume_change_pct` | -378,681 |
| 2 | sales_org | `sales_effort_sea_index` | +0 |
| 2 | sales_org | `sea_volume_change_pct` | -252,454 |
| 2 | operations | `brno_us_hours_week` | -116,215 |
| 2 | vireon | `us_separator_surcharge_pct` | +470,337 |
| 3 | harbor_ridge | `hr_effort_index` | -2,560,301 |
| 3 | us_competitor | `us_win_rate_pct` | -886,682 |
| 3 | sea_competitor | `sea_volume_change_pct` | +0 |
| 3 | us_customers | `us_volume_change_pct` | -349,432 |
| 3 | us_customers | `us_service_renewal_rate_pct` | -147,501 |
| 3 | sea_customers | `sea_volume_change_pct` | -135,430 |
| 3 | sales_org | `sales_effort_sea_index` | +0 |
| 3 | sales_org | `sea_volume_change_pct` | +0 |
| 3 | operations | `brno_us_hours_week` | +0 |
| | **Total** | | **-11,060,621** |

By actor: vireon_move -3.35M; us_customers -2.51M; us_competitor -2.35M; harbor_ridge -1.55M; sea_customers -1.20M; sea_competitor -0.45M; sales_org -0.25M; operations +0.13M; vireon +0.47M

Lever effects: 35 valid, 0 invalid (100.0% valid); control tried 1 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 1 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: `us_volume_change_pct` at [-10.1, 10.1] (harbor_ridge_monthly.csv#quarter_volume_growth_yoy_pct: largest |quarter yoy|, 10.1%), `sea_volume_change_pct` at [-13.2488, 13.2488] (revenue_margin_monthly.csv: largest |yoy| of SEA equipment revenue (complete quarters), 13.2%), `sales_effort_sea_index` at [70.0, 130.0] (ASSUMPTION SALES_EFFORT_BOUND (no data row)).

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,482,940; Southeast Asia EUR 915,180.

### Against holding the budget (`eng-hold-s1`, same seed 1)

The hold play faces the same tariff and competitors with the EUR 6M unspent, so reactions the move did not cause cancel out. This is the number to compare moves by.

| | move - hold (EUR) |
|---|---:|
| after round 1 | -2,547,407 |
| after round 2 | -1,701,229 |
| after round 3 | -4,380,382 |
| by market: Nordics | +0 |
| by market: Rest of Europe | +0 |
| by market: United States | -4,142,494 |
| by market: Southeast Asia | -237,888 |
| month-23 run-rate (per month) | +113,973 |

Spearhead revenue per euro (`SEA_REV_PER_EUR` = `US_REV_PER_EUR`, no data row) swept: 1: -6.11M; 2: -5.25M; 3: -4.38M; 4: -3.52M; 5: -2.69M. The sign holds across 1..5.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge commits to a 2027 push on Vireon US separators: raise selling effort 10% from December, prioritise the four accounts asking for price protection, and ask Vireon to confirm price protection and a Harbor Ridge-first channel before any direct US sales start. (`company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices through Q1 2027 and sells the 8-week lead time directly into Harbor Ridge-sourced accounts, prioritising deals where Vireon is pricing with its 12% pump surcharge. Sales reps start this in December 2026 and review win rates monthly. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `us_lost_deals_price_share_monthly.csv#last8`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: Over Dec 2026 to Feb 2027, hold our SEA list prices at par and offer Jakarta and Ho Chi Minh City distributors early 2027 volume-lock terms. Put the regional service team behind renewals of existing SEA contracts and target Vireon's Singapore-served accounts with service guarantees. (`decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-16-34`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`)
- **Vireon's US customers (water utilities, food processors)**: Starting December 2026, we hold release of our open US separator orders for 3 months until Harbor Ridge puts price protection in writing. We renew service contracts only with a discount, and we ask peers to do the same. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Over Dec 2026 to Feb 2027, our Singapore, Jakarta and Ho Chi Minh City procurement teams require local service and spares coverage in each city for any shortlist. We shortlist the regional pump maker that opened an HCMC service centre, and we hold Vireon's SEA bids in a longer review until Vireon names local service commitments. (`decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Existing presence`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duties on EU process equipment and pumps at 15% for the next three months. No new trade deal or duty cut in this window. Review at the next monthly US trade bulletin reading. (`instruments.csv#tariff-rate`, `instruments.csv#tariffs-end-probability`, `instrument_readings.csv#tariffs-end-probability-9`, `events_log.csv#2026-11-04-31`, `tariff_schedule.csv#Singapore-6`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org shifts selling time from SEA to US North America from December 2026: reassign Jakarta and Ho Chi Minh City effort to US accounts, keep Singapore on maintenance coverage, and prioritise Harbor Ridge deal pipeline through Q1 2027. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Distributor rebate`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Tripwire already breached: Brno US assembly hours fell below 400 from 2026-11-09. Operations will (1) add overtime and reassign fitters to lift Brno US hours to at least 400 a week from December 2026; (2) backfill the two departing fitters; (3) prepare Tampere as a fallback for new US separator orders, to switch only if Brno stays below 400. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `assumptions.csv#brno-hours`, `events_log.csv#2026-09-25-21`, `headcount_monthly.csv#Brno`)

*World update:* From Dec 2026 the US becomes the spearhead while SEA keeps the Singapore team. Open US separator orders (11, EUR 6.2M list) are held pending price protection. Tallgrass holds prices and sells on lead time. Brno US hours sit at 376, below the 400 tripwire. Net US margin is EUR 0.86M at 15% duty, versus EUR 1.48M at 5%.
- Chain harbor_ridge -> us_customers -> harbor_ridge: Harbor Ridge's price-protection condition triggers customers to hold open orders and renew only with discounts. Held orders cut the volume Harbor Ridge needs for its commission and rebate.
- Chain sales_org -> sea_customers -> sea_competitor: Cutting SEA effort to pay for US push leaves Vireon without local service. SEA buyers shortlist the HCMC-serviced rival, which then locks in distributors and service.
- Chain trade_policy -> us_competitor -> harbor_ridge: Duty held at 15% leaves Vireon's 12% surcharge in place. Tallgrass undercuts on lead time and held prices, so more Harbor Ridge deals are lost on price or to Tallgrass.
- Chain operations -> us_customers -> us_competitor: Brno hours below 400 and fitter losses slow US delivery. Customers already holding orders may lapse to Tallgrass's 8-week lead time.

*Surprise for next round:* Brno US hours stay below 400 for a second week in December, so operations switches new US separator orders to Tampere, adding delay on the 11 open orders. (plausible because: Hours have been below 400 since 2026-11-09 and fitters keep leaving, while the Tampere fallback is already prepared.)

*Vireon responds:* Give price protection to the 4 requesting US accounts, release held separator orders, and keep the EUR 6M US spearhead with Brno hours restored.. Change course if: Change course if tariff end probability stays under 30% at the January reading, or Brno US hours stay below 400 for another month, or price-protected orders still lose on price.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps its 10% selling-effort increase from December, but only for the four price-protection accounts, and only once Vireon confirms price protection in writing and a Harbor Ridge-first channel. Until then, we stop pitching new US separator quotes and redirect effort to pumps and other lines we carry. (`company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices through Q1 2027 and sells the 8-week lead time directly into Harbor Ridge-sourced accounts, prioritising deals where Vireon is pricing with its 12% pump surcharge. Reps start in December 2026 and review win rates monthly. (`us_pipeline_deals.csv#summary`, `us_lost_deals_price_share_monthly.csv#last8`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: From Dec 2026 to Feb 2027, our SEA teams hold list prices at par, offer Jakarta and HCMC distributors early-2027 volume-lock terms, and put regional service behind Singapore-served accounts with service guarantees. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `decisions.csv#spearhead-southeast-asia`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: Hold release of the 11 open US separator orders (EUR 6.2M list) until Harbor Ridge puts price protection in writing, for up to 3 months from December 2026. Renew US service contracts only at a discount, and urge peer accounts to do the same. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`)
- **Water utilities and food processors in Southeast Asia**: Our Singapore, Jakarta and HCMC procurement teams keep Vireon's SEA bids in a longer review and shortlist the regional pump maker with the HCMC service centre. We will not reopen Vireon bids until it names local service and spares commitments for each city, starting Dec 2026. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duties on EU process equipment and pumps at 15% for the next three months (Dec 2026 to Feb 2027). No new trade deal or duty cut in this window. Review at the next monthly US trade bulletin reading. (`instruments.csv#tariff-rate`, `events_log.csv#2026-11-04-31`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org keeps the December shift and deepens it: from month 3, Jakarta and HCMC effort moves fully to Harbor Ridge-sourced US pipeline, Singapore stays on maintenance only, and no SEA new hires are made. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations restores Brno US assembly to at least 400 hours a week from December 2026: add overtime, reassign fitters to the separator lines, and start backfilling the two departing fitters. Tampere stays the fallback for new US separator orders until Brno holds 400 hours. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `assumptions.csv#brno-hours`)

*World update:* Vireon's US spearhead stays at a 15% duty: net US margin is EUR 0.86M (18%), against EUR 1.48M at 5%. Brno US hours are 376, below the 400 tripwire. Harbor Ridge pauses new US quotes, and the 11 open orders (EUR 6.2M list) stay held. Tallgrass holds prices and sells on lead time. SEA bids slow as the rival with an HCMC service centre gains shortlist share.
- Chain operations -> us_customers: Brno hours below 400 trigger the Tampere fallback, but Tampere-made separators are also EU-made and face the same 15% duty. Delay on the held orders then extends the customer hold.
- Chain harbor_ridge -> us_competitor: Harbor Ridge stops pitching new US quotes until Vireon confirms price protection in writing. That pipeline gap lets Tallgrass win on its held prices and 8-week lead time, especially against the 12% surcharge.
- Chain trade_policy -> us_competitor -> us_customers: The 15% duty is held for three months, so the 12% surcharge gap persists. Tallgrass exploits it on price, while customers holding orders wait for price protection.
- Chain sales_org -> sea_customers -> sea_competitor: The 1.5x North America accelerator and 60% US-weighted bonus pull SEA effort away. SEA buyers need city-level service, which Vireon lacks, so they shortlist the HCMC-service rival and it locks distributors.
- Chain us_customers -> us_customers: Discount-only service renewals have already produced lapses after discount requests. Renewal pressure combines with the held orders, so the service base erodes as delivery slips.

*Surprise for next round:* Two of the four price-protection accounts (Juniper Reach Poultry Processing and Brindlemoor Regional Water Utility) move their open separator orders to Tallgrass in mid-January after Harbor Ridge's price-protection answer is late. (plausible because: Four accounts asked for price protection, lost-on-price share is 42.9%, Tallgrass offers 8-week lead times, and discount-driven service lapses have already occurred.)

*Vireon responds:* Recover separator margin with a 5% US separator surcharge from month 6, keep the spearhead in the US, hold price protection at 4 accounts, and restore Brno to 400 hours.. Change course if: Brno stays below 400 hours for four weeks, Harbor Ridge does not confirm price protection in writing by month 3, or a duty cut is confirmed in the US trade bulletin.

### Round 3
- **Harbor Ridge (US distributor)**: From month 6, Harbor Ridge keeps the 10% push only for the two remaining price-protection accounts (Rushholt Produce Packers, Juniper Reach Wastewater Commission). No new US separator quotes go out until Vireon confirms price protection in writing. Effort moves to pumps and other carried lines. (`harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `events_log.csv#2026-10-22-26`, `company_profile.csv#Harbor Ridge commercial model`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices through Q1 2027 and sells its 8-week lead time directly into Harbor Ridge-sourced accounts. Reps prioritise deals where Vireon's 12% pump surcharge and new 5% separator surcharge apply, with win rates reviewed monthly from December 2026. (`events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`, `us_pipeline_deals.csv#summary`, `us_lost_deals_price_share_monthly.csv#last8`, `spearhead_market_comparison.csv#Price position against local competitors`)
- **Regional pump makers in Southeast Asia**: Months 6-8: keep SEA list prices at par and offer Jakarta and HCMC distributors volume-lock terms. Put regional service teams and written service guarantees behind Singapore-served and HCMC accounts, and push HCMC service-centre shortlists while Vireon's SEA bids sit in review. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: From month 6, when the 5% separator surcharge lands, we move any still-held US separator orders to Tallgrass if Harbor Ridge has not confirmed price protection in writing. We renew service contracts only at a discount and let lapse those refused. New separator RFQs go to Tallgrass's list-price, 8-week-lead offer. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Keep Vireon's SEA bids in longer review and do not reopen them until Vireon names local service and spares commitments for Singapore, Jakarta and HCMC. Keep shortlisting the regional pump maker with the HCMC service centre, and move new dosing-pump volume to it from month 6. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-16-34`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duties on EU process equipment and pumps at 15% from Dec 2026 to Feb 2027. No new trade deal or duty cut in this window. Review at the next monthly US trade bulletin reading. (`instruments.csv#tariff-rate`, `events_log.csv#2026-11-04-31`, `instrument_readings.csv#tariffs-end-probability-9`, `tariff_schedule.csv#Singapore-6`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org deepens the US shift from month 6: SEA selling effort cut to 40 (from 75 today) and Singapore kept on maintenance only. Effort goes to Harbor Ridge-sourced US pipeline and the four price-protection accounts. No SEA new hires. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations keeps Brno US assembly hours at 400 a week from December 2026 by adding overtime, moving fitters onto the separator lines, and starting backfill of the two departing fitters. Tampere stays the fallback for new US separator orders until Brno holds 400 hours for consecutive weeks. (`brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `assumptions.csv#brno-hours`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `company_profile.csv#Plants`)

*World update:* From month 6 the US spearhead runs at 15% duty with 11 orders (EUR 6.2M list) still held. Harbor Ridge pauses separator quotes, Tallgrass holds prices, and Brno sits at 376 hours. SEA effort is cut to 40 while the HCMC rival gains shortlists.
- Chain harbor_ridge -> us_customers -> us_competitor: Harbor Ridge's missing written price protection pauses quotes, so held US orders move to Tallgrass. Tallgrass then targets Vireon-priced deals, deepening the losses.
- Chain sales_org -> sea_customers -> sea_competitor: Sales org cuts SEA effort to 40 with no hires. SEA buyers keep bids in review and shift volume to the HCMC-serviced rival, which gains shortlist share.
- Chain us_customers -> us_service_renewals: Discount-only renewal demands produce lapses to local providers, adding to the three lapses already seen.
- Chain operations -> harbor_ridge -> us_customers: Brno hours below 400 keep Tampere as fallback. Price protection stays unconfirmed, so customers' hold persists despite restored assembly.

*Vireon responds:* Stay the course in the US at EUR 6M, with Brno restored to 400 hours before releasing held orders.. Change course if: Brno stays below 400 hours for consecutive weeks after month 6, or Harbor Ridge gives no written price protection by month 6; then shift budget to SEA.
