# Proven Play debrief: The US as the 2027 spearhead market

Run `cmp-us-all-in-s3-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 3.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** Brno US separator hours fell from 440 to 376 a week as fitters dropped from 12 to 10. The 400-hour tripwire has fired, but the assumption still reads 'holding'.  
  Actors: operations, sales_org. Data: `brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `assumptions.csv#brno-hours`
- **F2 [weakness, high, round 1]** At 15% duty, US separator margin is 18%, against 31% at 5%. Granting price protection on the four accounts gives up that margin before any volume gain. Protection held at zero stalls those accounts.  
  Actors: harbor_ridge, us_customers, us_competitor. Data: `LEDGER:us_separators_at_5pct`, `LEDGER:us_separators_at_15pct`, `us_separator_orders_open.csv`, `events_log.csv#2026-10-22-26`
- **F3 [interaction, high, round 2]** Harbor Ridge US volume was down 27% yoy in November, and its effort uplift has been cut. The US spearhead's volume base is shrinking while the move assumes growth.  
  Actors: harbor_ridge, sales_org. Data: `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Sales leadership bonus`
- **F4 [weakness, high, round 2]** Lost-on-price share is 42.9% month to date, near the trailing 43.0%. Tallgrass won 52 losses and lead time cost 39 deals. Price and lead time both hit the US push.  
  Actors: us_competitor, us_customers. Data: `LEDGER:lost_on_price_share_pct_monthly`, `us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`
- **F5 [weakness, high, round 2]** SEA keeps only the Singapore team with reduced coverage and no funded defence. The SEA demand assumption is load-bearing, and a local rival is cheaper.  
  Actors: sea_competitor, sea_customers, sales_org. Data: `assumptions.csv#sea-demand`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`
- **F6 [weakness, medium, round 1]** The US duty holds at 15.1%, and tariff-end probability is 27%, below the 40% threshold. The US move must win on presence and capacity, not on tariff relief.  
  Actors: trade_policy, us_competitor. Data: `instruments.csv#tariff-rate`, `LEDGER:tariffs_end_probability_pct`, `events_log.csv#2026-11-04-31`
- **F7 [interaction, medium, round 1]** The sales leadership bonus is weighted 60% on US bookings, and the 1.5x accelerator applies only in North America. Incentives therefore reward the SEA cut.  
  Actors: sales_org, sea_customers. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`
- **F8 [interaction, medium, round 1]** Harbor Ridge's 3% rebate on US growth is paid from the international growth budget. No rebate has been paid so far, but the spearhead funds part of the US push.  
  Actors: harbor_ridge. Data: `incentive_plan_2027.csv#Distributor rebate`, `company_profile.csv#Harbor Ridge commercial model`
- **F9 [weakness, medium, round 3]** Three US service contracts lapsed after discount requests. Discount-only renewals are shrinking recurring US revenue.  
  Actors: us_customers. Data: `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`
- **F10 [opportunity, medium, round 2]** Restoring Brno to 400 hours a week would close the lead-time gap with Tallgrass's 8-week offer. This is the clearest US opportunity.  
  Actors: operations, us_competitor. Data: `us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `decisions.csv#brno-assembly`
- **F11 [opportunity, medium, round 3]** Named Vietnam and Indonesia service references and committed response times counter the regional rival's Ho Chi Minh City service centre in re-tendered awards.  
  Actors: sea_customers, sea_competitor, sales_org. Data: `events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`
- **F12 [opportunity, medium, round 1]** Tariff-end probability sits below the 40% threshold. A time-limited price-protection concession could be tied to a tariff signal rather than granted now.  
  Actors: trade_policy, harbor_ridge. Data: `us_tariffs_end_probability_daily.csv#monthly`, `instruments.csv#tariffs-end-probability`, `decisions.csv#spearhead-southeast-asia`

## Decision points

- **Whether to grant price protection to the four accounts or keep it at zero** by Q1 2027 bookings, on signal: Brno US hours back at 400 a week and tariff-end probability trend
- **Whether to keep the EUR 2M rebalance from US to SEA or hold the US spearhead budget** by month 3, on signal: Brno hours versus the 400 tripwire, and duty rate versus the 10% revisit level
- **Whether to fund a SEA defence (accelerator or service references) despite the reduced coverage** by month 3, on signal: SEA demand assumption and re-tender outcomes in Singapore, Jakarta and Ho Chi Minh City
- **Whether to escalate the Brno staffing breach to Oskari Laine** by now, on signal: Brno US hours at 376 with 10 fitters, below 400

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| Is Brno US separator assembly at or above 400 hours a week? | brno_assembly_hours_weekly.csv | At or above 400 hours a week | Below 400 but rising week on week | Below 400 and falling | Hours fall below 400 (already fired at 376) |
| Probability that US tariffs on EU goods end within 12 months | Prediction market price, public | below 40 | 40 to 70 | 70 or more | Above 70% (proposal) |
| What tariff does the US charge on EU process equipment? | The US trade bulletin | below 10 | 10 to 15 | 15 or more | Tariff reaches 10% |

## How to strengthen the move

- Fix Brno staffing first: fund fitter hiring or retention so hours recover to 400 before committing more US budget.
- Tie any price-protection concession to a time limit and to the tariff signal, not an open-ended promise.
- Fund a SEA service-reference and response-time offer in the accounts Vireon still covers, instead of a price cut.
- Reset the sales incentive so it does not reward only US bookings while SEA quotas are flat.
- Restore discount-only service renewals to standard terms to stop US contracts lapsing.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 381,207,990 | -3.35M | -3.35M |
| After round 1 | 379,505,338 | -1.70M | -5.06M |
| After round 2 | 378,527,149 | -0.98M | -6.03M |
| After round 3 | 378,143,727 | -0.38M | -6.42M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `us_spend_eur_m` | -3,352,531 |
| 1 | harbor_ridge | `hr_effort_index` | +1,899,156 |
| 1 | us_competitor | `us_win_rate_pct` | -1,612,980 |
| 1 | sea_competitor | `sea_price_vs_local` | +75,991 |
| 1 | us_customers | `us_volume_change_pct` | -1,323,528 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -690,064 |
| 1 | sea_customers | `sea_volume_change_pct` | -1,030,292 |
| 1 | sales_org | `sales_effort_sea_index` | +0 |
| 1 | operations | `brno_us_hours_week` | +154,489 |
| 1 | vireon | `us_spend_eur_m` | +1,312,765 |
| 1 | vireon | `sea_spend_eur_m` | -488,190 |
| 2 | us_competitor | `us_win_rate_pct` | +0 |
| 2 | sea_competitor | `sea_volume_change_pct` | -435,658 |
| 2 | us_customers | `us_volume_change_pct` | -538,340 |
| 2 | sea_customers | `sea_volume_change_pct` | -326,570 |
| 2 | sales_org | `sales_effort_sea_index` | +63,358 |
| 2 | operations | `brno_us_hours_week` | +136,049 |
| 2 | vireon | `us_spend_eur_m` | +997,851 |
| 2 | vireon | `sea_spend_eur_m` | -874,879 |
| 3 | us_competitor | `us_win_rate_pct` | -338,333 |
| 3 | sea_customers | `sea_volume_change_pct` | +0 |
| 3 | sales_org | `sales_effort_sea_index` | -55,368 |
| 3 | operations | `brno_us_hours_week` | +10,279 |
| | **Total** | | **-6,416,794** |

By actor: vireon_move -3.35M; us_customers -2.55M; us_competitor -1.95M; sea_customers -1.36M; sea_competitor -0.36M; sales_org +0.01M; operations +0.30M; vireon +0.95M; harbor_ridge +1.90M

Lever effects: 30 valid, 0 invalid (100.0% valid); control tried 3 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 2 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: `sea_volume_change_pct` at [-13.2488, 13.2488] (revenue_margin_monthly.csv: largest |yoy| of SEA equipment revenue (complete quarters), 13.2%).

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,576,040; Southeast Asia EUR 1,205,828.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge backs the US spearhead: from December 2026 it raises selling effort on Vireon separators and pumps by 15 index points and asks Vireon to grant price protection to the four accounts that requested it before Q1 2027 bookings. (`decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`)
- **Tallgrass Pump Works and other US local makers**: Over Dec 2026 to Feb 2027, Tallgrass holds US list prices with no further increase and keeps its 8-week lead time. Sales targets accounts in the Harbor Ridge pipeline where Vireon is bidding, with a standing 8-week delivery offer and a price-match review before quotes go out. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: Over Dec 2026 to Feb 2027, my SEA sales team will target Vireon's accounts in Singapore, Jakarta and Ho Chi Minh City with a price about 2 index points below Vireon's current 100.2 (near 98). We will also offer service-contract renewals and distributor incentives in the same accounts. (`decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Price position against local competitors`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-02-01-11`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`)
- **Vireon's US customers (water utilities, food processors)**: As US purchasing, we will hold open separator orders and push Harbor Ridge for price protection on all eleven open separator orders before releasing POs in Dec 2026-Feb 2027. Service renewals will go to Vireon only with a discount. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`)
- **Water utilities and food processors in Southeast Asia**: Over Dec 2026 to Feb 2027, we add the regional pump maker with a Ho Chi Minh City service centre to our dosing-pump shortlists in Vietnam and Indonesia. We require local service references and in-country response times from Vireon before awarding new orders, and we hold Vireon's pending quotes for re-tender. (`events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`, `company_profile.csv#Southeast Asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold the US duty at 15% on EU process equipment and EU pumps, with no change and no new EU-US concession announced in the next three months. Revisit at the next trade bulletin review. (`us_tariffs_end_probability_daily.csv#monthly`, `instruments.csv#tariffs-end-probability`, `instruments.csv#tariff-rate`, `events_log.csv#2026-11-04-31`)
- **Vireon's sales organisation (sales director and regional teams)**: From December 2026, the sales org moves selling time from Southeast Asia to US pursuits, prioritising Harbor Ridge pipeline and North America bookings. Singapore, Jakarta and Ho Chi Minh City keep flat quotas with reduced coverage, and I stop pushing SEA deals that lack an accelerator. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Distributor rebate`, `incentive_plan_2027.csv#Executive long-term incentive`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations restores Brno US assembly hours to at least 400 a week by Q1 2027: Aino Niemi backfills the two departing separator fitters through overtime and reassignment (starting December 2026), and reports weekly hours against the 400 tripwire. (`assumptions.csv#brno-hours`, `decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `events_log.csv#2026-09-25-21`, `headcount_monthly.csv#Brno`)

*World update:* US spearhead chosen. Price protection, Tallgrass's flat pricing and Harbor Ridge effort compete in the US; SEA loses sales coverage and faces a cheaper local rival. Brno US hours are at 376, below the 400 tripwire.
- Chain sales_org -> sea_customers -> sea_competitor: Sales org moves time from SEA to US, cutting SEA coverage. SEA competitor undercuts about 2 points, and SEA buyers shortlist a local-service rival and hold re-tenders.
- Chain harbor_ridge -> us_customers -> us_volume_change_pct: Harbor Ridge asks for price protection on four accounts, and US purchasing holds all eleven open POs until it is granted. Harbor Ridge's effort gain is offset by delayed releases.
- Chain us_customers -> us_service_renewal_rate_pct: Discount-seeking renewals lapse, adding to five lapsed contracts already on record and pushing the 84.2% renewal rate down.
- Chain harbor_ridge -> operations -> us_customers: Extra US push adds separator orders at Brno, which already runs below 400 hours with fewer fitters. Backfill must land before delivery reliability, which the price protection case depends on, slips.
- Chain trade_policy -> us_competitor -> harbor_ridge: Held 15% duty plus Tallgrass holding price and 8-week lead time keeps Vireon's US bids price-disadvantaged, limiting how much Harbor Ridge effort converts.

*Surprise for next round:* Two more Brno separator fitters resign in December, cutting US assembly to about 340 hours and pushing four Harbor Ridge price-protection orders past Q1 2027 bookings. (plausible because: Brno hours fell 412 to 372 over three weeks as fitters dropped from 12 to 10, and the two Q4 leavers were already counted.)

*Vireon responds:* Rebalance EUR 2M from US to Southeast Asia from month 3; hold US price protection at zero until Brno hours recover.. Change course if: Brno weekly US hours return to at least 400 for consecutive weeks and lost-on-price share falls below 42.9%. Then shift spend back toward the US and reconsider price protection.

### Round 2
- **Harbor Ridge (US distributor)**: From month 3, Harbor Ridge trims its Vireon effort uplift from +10 to +5 index points and redeploys the difference to non-Vireon lines. The cut holds until Brno US hours are back at 400 and Vireon decides on price protection for the four accounts. (`events_log.csv#2026-10-22-26`, `harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices through Feb 2027 and keeps the 8-week lead time with its standing delivery offer. From Dec 2026 the sales team targets Harbor Ridge bids where Vireon is quoting, and runs a price-match review before any quote goes out. (`events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Price position against local competitors`, `us_lost_deals_price_share_monthly.csv#last8`)
- **Regional pump makers in Southeast Asia**: From month 3, my SEA team holds the price about 2 index points below Vireon (near 98) in Singapore, Jakarta and Ho Chi Minh City, and pushes service-contract renewals and distributor incentives into the accounts Vireon is now covering with reduced coverage. We also offer local service references and in-country response times. (`incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`)
- **Vireon's US customers (water utilities, food processors)**: From month 3, keep holding all eleven open separator POs, including the four price-protection accounts, and tell Harbor Ridge the holds stay until Vireon grants protection. Keep service renewals at a discount-only offer. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`)
- **Water utilities and food processors in Southeast Asia**: From Dec 2026, we add the regional pump maker with the Ho Chi Minh City service centre to our Vietnam and Indonesia dosing-pump shortlists. We require local service references and in-country response times before awarding new orders, and we hold Vireon's pending quotes for re-tender. (`events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`, `assumptions.csv#sea-demand`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold the US duty on EU process equipment and EU pumps at 15% for the next three months. No change, no new EU-US concession, and no announcement before the next trade bulletin review. (`instruments.csv#tariff-rate`, `instruments.csv#tariffs-end-probability`, `events_log.csv#2026-11-15-33`, `events_log.csv#2026-11-04-31`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`)
- **Vireon's sales organisation (sales director and regional teams)**: Keep US pursuits as my top priority, but only on Harbor Ridge deals that Brno's reduced hours (about 340/week) can ship. Hold price-protection promises at zero, as Vireon decided. Keep Singapore, Jakarta and Ho Chi Minh City at reduced coverage, and do not push SEA deals without an accelerator. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Distributor rebate`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Aino Niemi backfills Brno US separator hours from December 2026 through overtime and reassignment of trained fitters, and reports weekly hours against the 400 tripwire from the 2026-11-23 reading of 376 h (10 fitters). (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `assumptions.csv#brno-hours`, `events_log.csv#2026-09-25-21`, `headcount_monthly.csv#Brno`)

*World update:* US chosen as spearhead with EUR 6M. Brno US hours fell to 376 (10 fitters), below the 400 tripwire. Price protection stays at zero for four accounts. Harbor Ridge trims effort. Tallgrass holds flat pricing. SEA is reduced and its price is held about 2 points below Vireon.
- Chain operations -> us_customers -> harbor_ridge: Falling Brno hours lead Vireon to hold price protection at zero, so US customers keep POs held and Harbor Ridge cuts its effort uplift from +10 to +5.
- Chain sales_org -> sea_competitor -> sea_customers: Sales org moves effort to US and cuts SEA coverage; the SEA rival holds price near 98, and SEA buyers move HCMC-service shortlists and hold Vireon quotes for re-tender.
- Chain trade_policy -> us_competitor -> harbor_ridge: The 15% duty holds, leaving a 12% surcharge; Tallgrass uses flat pricing, 8-week lead time and price-match reviews on Harbor Ridge bids, while Harbor Ridge cuts effort.
- Chain us_customers -> sales_org: Discount-only renewals lead customers to let contracts lapse, while the sales bonus pays on bookings, so the sales org will not push SEA or renewal recovery.

*Surprise for next round:* Harbor Ridge moves the four price-protection accounts' open orders to Tallgrass at Q1 2027 bookings, cutting Vireon's US bookings base. (plausible because: Four accounts asked for protection, Vireon has withheld it, Tallgrass already took 52 pipeline losses, and Harbor Ridge's November volume fell 27% yoy.)

*Vireon responds:* Move the remaining EUR 2M from the US to SEA from month 3, and keep price protection at zero until Brno recovers.. Change course if: Brno US hours are back at or above 400 for two consecutive weeks, verified against the instrument drift, or tariff-end probability rises above 31%.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps Vireon effort at +5 points (not the +10 it had earlier) for Dec 2026 to Feb 2027. It restores the uplift only after Brno US hours return to 400 and Vireon grants price protection to the four accounts. Harbor Ridge puts its freed capacity into non-Vireon lines and pitches Vireon pumps only where the 8-week Tallgrass offer is not winning. (`company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `events_log.csv#2026-10-22-26`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices through Feb 2027 and keeps the 8-week lead time with its standing delivery offer. From Dec 2026 we target Harbor Ridge bids where Vireon quotes, including the four price-protection accounts, with a price-match review before each quote. We do not raise list price while Vireon's US effort and supply are constrained. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `us_lost_deals_price_share_monthly.csv#last8`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: From month 3, my SEA team keeps the price about 2 points below Vireon in Singapore, Jakarta and Ho Chi Minh City and does not cut further. We push service-contract renewals, distributor incentives and local service references into the accounts Vireon now covers with reduced coverage, and hold Vireon's pending quotes for re-tender. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: Keep all eleven US separator POs on hold, including the four price-protection accounts, and keep service renewals discount-only through month 8. Re-open POs only after Vireon grants protection or Brno hours hold at 400. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Jakarta and Ho Chi Minh City buyers keep Vireon's pending dosing-pump quotes on hold for re-tender through Feb 2027, and shortlist the regional pump maker with the Ho Chi Minh City service centre. Vireon's SEA volume stays about 12% below baseline from month 3. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold the US duty on EU process equipment and EU pumps at 15% for the next three months (month 0 to 3). No change, no new EU-US concession, and no announcement before the next trade bulletin review. (`instruments.csv#tariff-rate`, `events_log.csv#2026-11-04-31`, `instrument_readings.csv#tariffs-end-probability-9`, `us_tariffs_end_probability_daily.csv#monthly`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org keeps US pursuits as top priority: Harbor Ridge deals only where Brno can ship, and no SEA deal pushed without an accelerator. SEA selling effort is cut further from month 6 to index 92, with flat quotas kept and no new-market accelerator. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Aino Niemi backfills Brno US separator hours from Dec 2026 to Q1 2027 through overtime and reassignment of trained fitters, and reports weekly hours against the 400 tripwire. Operations escalates the breach to Oskari Laine now, since the 2026-11-23 reading is 376 h with 10 fitters. (`decisions.csv#brno-assembly`, `assumptions.csv#brno-hours`, `brno_assembly_hours_weekly.csv#since-2026-09`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `instrument_readings.csv#brno-assembly-hours-4`)

*World update:* Final round, no surprise. US chosen as EUR 6M spearhead, but Brno US hours fell to 376 with 10 fitters, below the 400 tripwire. Price protection stays at zero, Harbor Ridge holds +5, Tallgrass holds flat price with 8-week lead, and SEA is reduced with quotes on re-tender.
- Chain operations -> brno_assembly -> harbor_ridge -> us_competitor -> us_customers: Brno hours below 400 keep price protection at zero. Harbor Ridge cuts effort and Tallgrass targets the same accounts, so the four price-protection accounts move their orders and the other US POs stay on hold.
- Chain sales_org -> sea_customers -> sea_competitor: Cutting SEA selling effort and holding flat quotas leaves Singapore, Jakarta and Ho Chi Minh City pending quotes open. The regional rival with a Ho Chi Minh City service centre takes re-tendered awards.
- Chain trade_policy -> us_competitor -> us_customers: The 15% duty holds, so Vireon carries a price gap against local makers. Lost-on-price share stays high and Tallgrass holding list price keeps that gap open, reinforcing customers' hold on POs.
- Chain sales_org -> harbor_ridge: The sales director's bonus is weighted 60% on Harbor Ridge US bookings, but Harbor Ridge only supports shippable deals at +5 and earns no rebate, so Vireon's US push depends on a distributor with little reason to sell it.

*Vireon responds:* Stay the course. Hold price protection at zero, keep US POs on hold, escalate the Brno breach to Oskari Laine, and keep SEA at its current level.. Change course if: Brno US hours recover to 400 for consecutive weeks, or tariff-end probability rises to 50% or more, then reconsider price protection and US spend.
