# Proven Play debrief: The US as the 2027 spearhead market

Run `cmp-us-all-in-s5-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 5.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** US volume depends on Harbor Ridge funding price protection for four accounts. Harbor Ridge earns commission with a zero rebate and has little reason to fund it. No protection cost figure exists (assumption).  
  Actors: harbor_ridge, us_customers. Data: `events_log.csv#2026-10-22-26`, `company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`
- **F2 [weakness, high, round 1]** The Brno tripwire has fired: weekly US assembly hours are below the 400 h assumption, with more fitters leaving in December. The decision still reads Armed from the 410 reading of 2026-10-19.  
  Actors: operations, us_customers. Data: `brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `assumptions.csv#brno-hours`
- **F3 [weakness, high, round 1]** Mistlewick margin falls from 30.0% at 5% duty to 17.0% at 15% duty in the order record; the ledger shows 18%, so the figure needs correcting. Harbor Ridge's own price protection is unfunded.  
  Actors: us_customers, harbor_ridge. Data: `us_separator_orders_open.csv#US-SEP-2609`, `events_log.csv#2026-11-15-33`
- **F4 [interaction, high, round 2]** Price drives most US losses. Price is 89 of 235 losses, and about 43% of losses in the trailing year were on price. A 5% surcharge plus held releases hits win rate and volume together.  
  Actors: us_competitor, us_customers, harbor_ridge. Data: `us_lost_deals_price_share_monthly.csv#last8`, `us_pipeline_deals.csv#summary`, `events_log.csv#2026-10-22-26`
- **F5 [weakness, high, round 1]** SEA is left with only the Singapore team on flat quotas and no accelerator. A regional rival has had a Ho Chi Minh City service centre since February, and buyers are shortlisting for 2027 tenders without Vireon.  
  Actors: sea_customers, sea_competitor, sales_org. Data: `events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`, `spearhead_budget.csv#Application engineering for local water utilities`, `decisions.csv#spearhead-southeast-asia`
- **F6 [interaction, medium, round 1]** The sales director's bonus is weighted 60% on Harbor Ridge bookings. That rewards selling into a channel whose price-protection decision is unresolved, so incentives and channel risk are misaligned.  
  Actors: sales_org, harbor_ridge. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `events_log.csv#2026-10-22-26`
- **F7 [weakness, medium, round 3]** Moving money to SEA without written Ho Chi Minh City coverage terms does not change the shortlist. The funds land without the commitment buyers require, and the EUR 2.5M team and EUR 0.8M engineering asks stay unfunded.  
  Actors: sea_customers, sales_org. Data: `events_log.csv#2026-02-01-11`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `incentive_plan_2027.csv#Southeast Asia quotas`
- **F8 [interaction, medium, round 3]** The 5% surcharge is the trigger buyers name. Renewals have lapsed and releases are held, so Vireon's own pricing move extends the hold and deepens the lapse.  
  Actors: us_customers, sales_org. Data: `events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`
- **F9 [opportunity, medium, round 2]** Harbor Ridge's rebate is paid from the international growth budget. Redirecting part of it to price protection could align its incentive (assumption: the rebate budget can be used this way).  
  Actors: harbor_ridge. Data: `incentive_plan_2027.csv#Distributor rebate`, `events_log.csv#2026-10-22-26`
- **F10 [opportunity, medium, round 1]** Tariff-end odds are about 27% at month-end, against a 31% reading on 15 November. A cut toward 10% would reduce the 15% duty gap and free the surcharge decision.  
  Actors: trade_policy, us_customers. Data: `us_tariffs_end_probability_daily.csv#monthly`, `instruments.csv#tariff-rate`, `instrument_readings.csv#tariffs-end-probability-9`
- **F11 [opportunity, medium, round 2]** SEA is priced at par with local rivals and carries 0% duty in Singapore and Vietnam. A low-cost SEA service push is the cheapest way to protect share while the US is rebuilt. It complements the US plan rather than replacing it.  
  Actors: sea_competitor, trade_policy. Data: `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Price position against local competitors`
- **F12 [weakness, low, round 2]** Minor data issues: Mistlewick margin is 18% in the ledger and 17% in the order record, and tariff-end odds differ between readings. Correct both before the December price-protection call.  
  Actors: us_customers. Data: `events_log.csv#2026-11-15-33`

## Decision points

- **Whether to fund or refuse price protection for the four contested US accounts, and who pays for it** by Mid-December 2026, on signal: Harbor Ridge written funding answer; cost figure sized (assumption: none exists yet)
- **Whether to drop or defer the 5% US separator surcharge** by End-January 2027, on signal: Eleven held separator releases and renewal lapses; Harbor Ridge price-protection funding confirmed
- **Whether to commit in writing to Ho Chi Minh City local coverage and fund the EUR 2.5M team and EUR 0.8M engineering in SEA** by Within three months, on signal: HCMC shortlist status for 2027 tenders; rival service centre position
- **Whether to keep Brno as the US assembly site or add capacity, given the tripwire** by December 2026, on signal: Weekly Brno US assembly hours against the 400 h assumption after backfill hires
- **Whether the US-first spend stays at 15% duty or is revisited** by Next 31-day trade bulletin, on signal: Bulletin rate and tariff-end odds

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| What tariff does the US charge on EU process equipment? | The US trade bulletin | below 10 | 10 to 15 | 15 or more | Tariff reaches 10% |
| Does Brno US separator assembly reach at least 400 hours a week? | brno_assembly_hours_weekly.csv weekly readings | at or above 400 hours a week | below 400 hours with backfill hires in place | below 400 hours with exits still unreplaced | Any weekly reading below 400 hours |

## How to strengthen the move

- Make a bounded, written price-protection decision for the four accounts by mid-December, funded from the distributor rebate budget (assumption) and sized first.
- Hold the 5% surcharge until the price-protection and tariff picture is clearer, so renewals and releases can restart.
- Put a written Ho Chi Minh City service commitment and local application engineering in place before the SEA tender shortlist closes, so buyers reinstate Vireon.
- Fund Brno backfill and cross-training now, and report weekly hours against 400 until the tripwire clears.
- Align the sales bonus with group bookings and SEA coverage so the sales director is not rewarded only for Harbor Ridge sales.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 381,207,990 | -3.35M | -3.35M |
| After round 1 | 377,941,274 | -3.27M | -6.62M |
| After round 2 | 374,011,779 | -3.93M | -10.55M |
| After round 3 | 372,915,473 | -1.10M | -11.65M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `us_spend_eur_m` | -3,352,531 |
| 1 | us_competitor | `us_win_rate_pct` | -1,530,003 |
| 1 | sea_competitor | `sea_volume_change_pct` | -400,601 |
| 1 | us_customers | `us_volume_change_pct` | -956,571 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -690,064 |
| 1 | sea_customers | `sea_volume_change_pct` | -512,421 |
| 1 | sales_org | `sales_effort_sea_index` | +0 |
| 1 | operations | `brno_us_hours_week` | +127,593 |
| 1 | vireon | `us_separator_surcharge_pct` | +424,415 |
| 1 | vireon | `us_spend_eur_m` | +595,309 |
| 1 | vireon | `sea_spend_eur_m` | -324,374 |
| 2 | harbor_ridge | `hr_effort_index` | -2,017,931 |
| 2 | us_competitor | `us_win_rate_pct` | -1,001,808 |
| 2 | sea_competitor | `sea_volume_change_pct` | +0 |
| 2 | us_customers | `us_volume_change_pct` | -926,664 |
| 2 | sea_customers | `sea_volume_change_pct` | -270,740 |
| 2 | operations | `brno_us_hours_week` | +0 |
| 2 | vireon | `us_spend_eur_m` | +1,040,726 |
| 2 | vireon | `sea_spend_eur_m` | -753,079 |
| 3 | harbor_ridge | `hr_effort_index` | +0 |
| 3 | us_competitor | `us_win_rate_pct` | -818,120 |
| 3 | sea_competitor | `sea_volume_change_pct` | -250,951 |
| 3 | us_customers | `us_volume_change_pct` | -14,773 |
| 3 | us_customers | `us_service_renewal_rate_pct` | +0 |
| 3 | sales_org | `sales_effort_sea_index` | -85,749 |
| 3 | operations | `brno_us_hours_week` | +0 |
| 3 | vireon | `us_separator_surcharge_pct` | +73,287 |
| 3 | vireon | `us_price_protection_accounts` | +0 |
| | **Total** | | **-11,645,048** |

By actor: vireon_move -3.35M; us_competitor -3.35M; us_customers -2.59M; harbor_ridge -2.02M; sea_customers -0.78M; sea_competitor -0.65M; sales_org -0.09M; operations +0.13M; vireon +1.06M

Lever effects: 32 valid, 0 invalid (100.0% valid); control tried 0 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 0 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: `us_volume_change_pct` at [-10.1, 10.1] (harbor_ridge_monthly.csv#quarter_volume_growth_yoy_pct: largest |quarter yoy|, 10.1%).

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,345,946; Southeast Asia EUR 1,083,381.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps selling Vireon US equipment at current effort (hr_effort_index unchanged). We will not grant price protection to the four accounts until Vireon confirms in writing who funds it. We quote Mistlewick (US-SEP-2609) at list with the 15% duty disclosed, and ask Vireon for a price-protection decision by mid-December. (`company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `us_separator_orders_open.csv#US-SEP-2609`, `decisions.csv#spearhead-southeast-asia`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices with no further increase through February 2027 and pushes its 8-week lead time at Harbor Ridge-contested accounts, with sales leads assigned in December and a weekly bid review starting January. (`events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`, `us_pipeline_deals.csv#summary`, `us_lost_deals_price_share_monthly.csv#last8`, `decisions.csv#spearhead-southeast-asia`)
- **Regional pump makers in Southeast Asia**: Within three months, hold our SEA list prices at par with local rivals, prioritise service visits and distributor renewals in Singapore, Jakarta and Ho Chi Minh City, and put our sales reps on Vireon-contested accounts with local references. (`events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-11-16-34`)
- **Vireon's US customers (water utilities, food processors)**: Purchasing holds open separator orders and renewals for 2027: we ask Harbor Ridge for written price protection by end-January 2027 and delay separator releases until it is answered. Service renewals go to lapse unless a discount is granted. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Jakarta and Ho Chi Minh City buyers shortlist the regional pump maker with a Ho Chi Minh City service centre for 2027 tenders unless Vireon commits to local coverage. We ask for the EUR 2.5M team expansion and EUR 0.8M application engineering to stay in SEA. (`events_log.csv#2026-02-01-11`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `spearhead_budget.csv#Application engineering for local water utilities`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold the US duty on EU process equipment and EU pumps at 15% through the next three months. No change to the trade bulletin rate, and no new US procurement or local-content rules. Review again at the next 31-day bulletin. (`instruments.csv#tariff-rate`, `events_log.csv#2026-11-04-31`, `instrument_readings.csv#tariffs-end-probability-9`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `us_tariffs_end_probability_daily.csv#monthly`)
- **Vireon's sales organisation (sales director and regional teams)**: From December 2026, regional sales teams shift pipeline focus to North American deals: weekly US pipeline reviews, joint account plans with Harbor Ridge, and preparation for the own US sales office in 2027. Singapore, Jakarta and Ho Chi Minh City keep existing-customer coverage at reduced prospecting effort. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#US entry bonus`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations restores Brno US separator assembly to at least 400 hours a week by December 2026. Aino Niemi backfills the two fitters leaving in November, and cross-trains Brno staff or adds overtime to cover the gap. Brno stays the US assembly site; the tripwire breach is escalated now. (`brno_assembly_hours_weekly.csv#since-2026-09`, `assumptions.csv#brno-hours`, `decisions.csv#brno-assembly`, `events_log.csv#2026-09-25-21`, `headcount_monthly.csv#Brno`)

*World update:* Vireon's US-first move leaves the US spearhead dependent on Harbor Ridge funding price protection and on Brno hours recovering. Harbor Ridge margin is zero-rebate and commission-led, so it has little incentive to fund protection. SEA loses sales effort and faces a local-service rival. Assumption: no price-protection cost figure exists in the facts. Data note: Mistlewick margin is 18% in the ledger but 17% in the order record.
- Chain harbor_ridge -> us_customers -> sales_org: Harbor Ridge refuses price protection until Vireon funds it. Customers hold separator releases and let renewals lapse, cutting US volume. The sales bonus is 60% weighted on Harbor Ridge bookings, so the sales push is exposed to the same dispute.
- Chain trade_policy -> us_competitor -> harbor_ridge: Holding the 15% duty keeps EU pumps priced above locals, and 42.9% of lost US deals are price losses. Tallgrass holds prices and an 8-week lead time, deepening the losses. Harbor Ridge then sells at list with zero rebate.
- Chain sales_org -> sea_customers -> sea_competitor: Sales effort shifts from SEA to the US because SEA quotas carry no accelerator. SEA buyers shortlist the rival with Ho Chi Minh City service. The SEA rival holds prices at par and locks in service relationships, so SEA volume falls from several directions.
- Chain us_customers -> operations: Customers holding separator releases until January means restored Brno hours may not convert into deliveries in Q1 2027. Capacity is needed for the ramp, but orders may stall before the hours are used.

*Surprise for next round:* Two more Brno fitters leave in December, and Brno's US assembly hours fall below 350 a week. (plausible because: November saw 5 leavers against 2 hires, and Brno hours have fallen each week since the first two departures.)

*Vireon responds:* Reprice and rebalance: 5% US separator surcharge from month 3; EUR 1M moved from US to SEA; Brno backfill continues.. Change course if: Brno hours stay below 350 for two consecutive weeks after the backfill, or the tariff-end probability moves sharply from 27%. Then I would reverse the surcharge and reassess the US budget.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge will not fund price protection for the four accounts (Juniper Reach Poultry, Brindlemoor Water, Juniper Reach Wastewater, Rushholt Produce) until Vireon confirms funding in writing. From month 3, we cut Vireon selling effort 10% and steer contested accounts to Tallgrass quotes. (`company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices through February 2027, keeps the 8-week lead time on Harbor Ridge-contested accounts, assigns sales leads in December, and starts weekly bid reviews in January to target Vireon-contested deals. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `us_lost_deals_price_share_monthly.csv#last8`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: Hold SEA list prices at par with local rivals. Put our reps on Vireon-contested accounts in Singapore, Jakarta and Ho Chi Minh City with local references, and prioritise service visits and distributor renewals there within three months. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: Purchasing keeps the eleven open separator releases on hold until Vireon confirms price protection in writing and drops or defers the 5% US separator surcharge, with a decision needed by end-January 2027. Service renewals stay lapsed unless a discount is granted. Peers are told the surcharge is the trigger. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Jakarta and Ho Chi Minh City buyers shortlist the regional pump maker with a Ho Chi Minh City service centre for 2027 tenders. Vireon stays off the HCMC shortlist unless it commits to local coverage and the EUR 2.5M team and EUR 0.8M application engineering stay in SEA. (`events_log.csv#2026-02-01-11`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `spearhead_budget.csv#Application engineering for local water utilities`, `decisions.csv#spearhead-southeast-asia`, `company_profile.csv#Southeast Asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold the US duty on EU process equipment and EU pumps at 15% through the next three months. Make no change to the trade bulletin rate and no new US procurement or local-content rules. Re-check at the next 31-day bulletin. (`events_log.csv#2026-11-04-31`, `events_log.csv#2026-11-15-33`, `instruments.csv#tariff-rate`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`)
- **Vireon's sales organisation (sales director and regional teams)**: From December 2026, the sales org runs weekly US pipeline reviews, joint account plans with Harbor Ridge, and prepares the own US sales office. Singapore, Jakarta and Ho Chi Minh City stay on existing-customer coverage at the reduced effort already set. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Brno backfills the two November fitter exits and the two December exits: Aino Niemi hires or transfers fitters, cross-trains staff and adds overtime, with the 400 h/week tripwire escalated now and recovery targeted by December 2026. (`brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `assumptions.csv#brno-hours`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`)

*World update:* The US spearhead now rests on Harbor Ridge funding price protection, which it has no incentive to do, plus a 15% duty and a 5% surcharge from month 3. Brno US hours are 376 against a 400 requirement, with two more fitters leaving in December. SEA keeps only the Singapore team on flat quotas while a Ho Chi Minh City rival holds a service centre. Tallgrass holds prices and 8-week lead times.
- Chain trade_policy -> us_competitor -> harbor_ridge -> us_customers: The 15% duty keeps EU pumps priced above local makers, so the 12% surcharge is needed. Tallgrass holds list prices and steers contested accounts. Harbor Ridge refuses unfunded price protection and cuts effort, and buyers hold separator releases.
- Chain operations -> us_customers: Brno hours fall below the 400 h tripwire as fitters leave, so separator capacity drops. Held orders are released later, which extends the volume shortfall that buyers already use as leverage.
- Chain sales_org -> sea_competitor -> sea_customers: The 1.5x accelerator pays only on North American bookings and SEA quotas are flat. SEA effort therefore stays reduced, the rival prices at par and offers local service, and SEA buyers shortlist without Vireon for 2027 tenders.
- Chain harbor_ridge -> us_competitor: Harbor Ridge earns a 23% commission on list value with a zero rebate, so it cuts Vireon effort and steers contested deals to Tallgrass. Price and lead time already drive most US losses, so Tallgrass gains share.
- Chain us_customers -> us_competitor: Buyers tell peers the surcharge is the trigger for holding orders and let service contracts lapse after discount requests. Peer caution lowers Vireon's US demand while Tallgrass's held prices attract the accounts.

*Surprise for next round:* In January, Harbor Ridge drops Mistlewick and the four contested accounts from its active quote list, leaving Vireon without distributor quotes on them. (plausible because: Harbor Ridge's November volume is down 27% year on year with a zero rebate, and it has said it will cut effort and steer contested accounts to Tallgrass.)

*Vireon responds:* Rebalance EUR 1.5M from US to SEA for Ho Chi Minh City coverage, keep the 5% surcharge, and fund Brno backfill to reach 400 hours.. Change course if: If Brno returns above 400 hours a week by December and the tariff end probability holds above 27%, restore the US budget. If Harbor Ridge funds price protection in writing, revisit option 2.

### Round 3
- **Harbor Ridge (US distributor)**: Hold Harbor Ridge selling effort at the 10% cut (index 90) from month 3. Refuse to fund price protection for the four accounts unless Vireon confirms funding in writing. Keep Mistlewick and the four accounts off the active quote list. Steer contested bids to Tallgrass quotes. Quote list plus 15% duty plus the 5% surcharge, disclosed. (`company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `us_separator_orders_open.csv#US-SEP-2609`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices through February 2027, assigns sales leads in December, and starts weekly bid reviews in January. We bid hardest on Vireon-contested and Harbor Ridge-dropped accounts, offering our 8-week lead time. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `us_lost_deals_price_share_monthly.csv#last8`)
- **Regional pump makers in Southeast Asia**: Over the next three months, the Singapore, Jakarta and Ho Chi Minh City teams put reps on Vireon-contested accounts with local references and prioritise service visits and distributor renewals. Hold SEA list prices at par and keep the regional service presence visible in HCMC. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: Purchasing keeps the eleven open separator releases on hold past end-January 2027 unless Vireon confirms price protection in writing and drops or defers the 5% surcharge. Service renewals stay lapsed unless a discount is granted. Peers are told the surcharge is the trigger. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Jakarta and Ho Chi Minh City buyers keep Vireon off the HCMC 2027 tender shortlist for the next three months. We will reinstate it only after Vireon commits in writing to HCMC local coverage, with the EUR 2.5M team and EUR 0.8M application engineering kept in SEA. (`events_log.csv#2026-02-01-11`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `spearhead_budget.csv#Application engineering for local water utilities`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold the US duty on EU process equipment and EU pumps at 15% for the next three months, with no change to the trade bulletin rate and no new US procurement or local-content rules. Re-check at the next 31-day bulletin. (`instruments.csv#tariff-rate`, `events_log.csv#2026-11-04-31`, `instrument_readings.csv#tariffs-end-probability-9`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org runs weekly US pipeline reviews with Harbor Ridge and prepares the own US office. SEA teams keep existing-customer coverage only, with no added prospecting or new SEA reps. Effort on SEA is cut further from month 6. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations restores Brno US separator assembly to at least 400 hours a week by December 2026. Aino Niemi escalates the 400 h tripwire now, hires or transfers fitters to replace the November and December exits, cross-trains Brno staff, and adds overtime. Tampere stays on European orders. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `assumptions.csv#brno-hours`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`)

*World update:* The US-first spearhead holds 11 separator releases (EUR 6.2M list) pending Harbor Ridge price protection, which Harbor Ridge will not fund. Mistlewick and four contested accounts are off its quote list. Brno sits at 376 h against 400. SEA keeps only Singapore flat-quota coverage while HCMC buyers shortlist a local rival.
- Chain harbor_ridge -> us_customers -> us_competitor: Harbor Ridge refuses to fund price protection and drops quotes. Purchasing holds the 11 releases. Tallgrass bids hardest on the dropped accounts with 8-week lead times and flat prices.
- Chain sales_org -> sea_customers -> sea_competitor: The sales incentive pays on US bookings and leaves SEA quotas flat. SEA effort falls, HCMC buyers keep Vireon off the shortlist, and the local rival gains tender volume.
- Chain trade_policy -> us_customers -> us_competitor: The 15% duty holds, keeping a 12% US price gap. Buyers already cite the 5% surcharge as the trigger, so price pressure compounds with Tallgrass's flat pricing.
- Chain operations -> us_customers: Brno hours at 376 against the 400 requirement put the assumption at risk. Hold releases depend on price protection, not assembly, so Brno recovery does not unlock the 11 orders.

*Vireon responds:* Drop the 5% separator surcharge and grant price protection to four accounts from month 9, with Harbor Ridge's funding question settled in writing.. Change course if: Harbor Ridge refuses funded protection in writing by mid-December, or Brno stays below 400 h/week in December, or tariff end probability rises above 50%.
