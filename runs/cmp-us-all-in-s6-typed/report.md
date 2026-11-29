# Proven Play debrief: The US as the 2027 spearhead market

Run `cmp-us-all-in-s6-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 6.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** The 15% duty holds, and the open US separator book margin falls from about 31% at 5% duty to about 18% at 15%. Duty costs more than the price-protection spend.  
  Actors: trade_policy, us_customers. Data: `instruments.csv#tariff-rate`, `us_separator_orders_open.csv`, `LEDGER:us_separators_at_15pct`
- **F2 [weakness, high, round 2]** Price drives lost US deals: 43.0% of trailing-12-month losses. The 12% pump surcharge stays, so the 7 accounts without protection remain price-exposed.  
  Actors: us_customers, us_competitor, harbor_ridge. Data: `us_lost_deals_price_share_monthly.csv#last8`, `events_log.csv#2026-10-22-26`, `LEDGER:lost_on_price_share_pct_monthly`
- **F3 [weakness, high, round 3]** Harbor Ridge has paused pump quoting while the surcharge stays. Its volume growth was -27.0% yoy in 2026-11, so the US channel is stalling.  
  Actors: harbor_ridge, us_competitor. Data: `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`
- **F4 [weakness, high, round 2]** Mistlewick (EUR 481k list, shipping 2027-03-12) moved to a local maker in January, releasing 830 planned Brno hours. Price protection was not requested on this order.  
  Actors: us_customers, us_competitor, operations. Data: `us_separator_orders_open.csv#US-SEP-2609`
- **F5 [interaction, high, round 3]** Incentives pay only on US bookings. SEA quotas are flat with no accelerator, and new SEA hires earn no commission for six months, so SEA effort is undermined.  
  Actors: sales_org, sea_competitor, sea_customers. Data: `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Sales leadership bonus`
- **F6 [weakness, high, round 1]** Brno US assembly is at 376 h/week, below the 400 floor, with 10 fitters. The tripwire is breached, but the 410 reading is stale instrument drift that hides it.  
  Actors: operations. Data: `brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`
- **F7 [interaction, medium, round 1]** Cutting SEA sales and application engineering removes the only defence against the rival's HCMC service centre. SEA RFQs are moving to the rival.  
  Actors: sea_customers, sales_org, sea_competitor. Data: `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `spearhead_budget.csv#Application engineering for local water utilities`, `events_log.csv#2026-02-01-11`
- **F8 [weakness, medium, round 3]** Price protection for named accounts only leaves five lapsed service contracts unrenewed (about EUR 511k a year), and renewal rates fall.  
  Actors: us_customers. Data: `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `LEDGER:service_renewals`
- **F9 [interaction, medium, round 1]** Harbor Ridge's commission is 23% of list value and its growth rebate is 3%. Price-protection demands cut margin on the same deals, so its incentives push it toward discounting.  
  Actors: harbor_ridge, sales_org. Data: `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`
- **F10 [opportunity, medium, round 1]** Opportunity: price protection on the four named accounts unlocks held orders. Harbor Ridge can push the 11 open separator accounts while Brno recovers.  
  Actors: harbor_ridge, us_customers. Data: `events_log.csv#2026-10-22-26`, `us_pipeline_deals.csv#summary`
- **F11 [opportunity, medium, round 3]** Opportunity: Mistlewick's released 830 Brno hours can re-cover the shortfall on other open US orders and reduce Tampere overflow.  
  Actors: operations, us_customers. Data: `us_separator_orders_open.csv#US-SEP-2609`, `brno_assembly_hours_weekly.csv#since-2026-09`
- **F12 [opportunity, medium, round 2]** Tariff-end odds are an upside trigger: the reading moved from 31 to 27, and the tariff-end odds are a reason to watch the 15% duty. Decisions should use data values.  
  Actors: trade_policy, harbor_ridge. Data: `events_log.csv#2026-11-04-31`, `instrument_readings.csv#tariffs-end-probability-9`, `LEDGER:instrument_drift`

## Decision points

- **Whether to restore SEA sales and application-engineering funding or keep the EUR 4M/2M split as it stands.** by 2026-12-31, on signal: Further SEA RFQs awarded to the HCMC-serviced rival, per events_log.csv#2026-02-01-11 and the SEA customer award rule.
- **Whether to offer service-renewal discounts and extend price protection to the remaining open accounts.** by 2027-01-31, on signal: Procurement's 30-day discount request unanswered, with open orders moving to local makers by late January.
- **Whether to remove the 12% pump surcharge so Harbor Ridge resumes pump quoting.** by 2027-02-28, on signal: Lost-on-price share and Harbor Ridge volume growth stay weak, and the 31-day US bulletin keeps duty at 15%.
- **Whether Tampere takes US separator overflow.** by 2027-01-31, on signal: Brno US assembly still below 400 h/week in late January.

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| What tariff does the US charge on EU process equipment? | The US trade bulletin | below 10 | 10 to 15 | 15 or more | Tariff reaches 10% |
| Are Brno US separator assembly hours at or above the 400 h/week floor? | brno_assembly_hours_weekly.csv, weekly Brno assembly hours | at least 400 h/week | below 400 h/week in a single week, then recovering (assumption) | still below 400 h/week in late January | Brno hours below 400 h/week in late January (Tampere overflow tripwire) |
| Is the tariff-end probability rising toward the 27–31 range read so far? | Prediction market price (tariffs-end-probability) | 31 or higher (assumption) | below 31 (assumption) | below 27 (assumption) | Reading moves below 27 or the US duty rate changes at the next 31-day bulletin |

## How to strengthen the move

- Fund the SEA sales and application-engineering lines from the EUR 6M so the SEA defence against the HCMC rival is not cut.
- Make the 12% surcharge decision with the 15% duty and Harbor Ridge's quoting pause in view, not as a standalone price call.
- Restore Brno to 400 h/week with fitter hiring started now, and use the 830 Mistlewick hours for US orders first.
- Replace the stale 410 Brno reading with the weekly data value, and log the instrument drift.
- Align incentives: pay SEA reps an accelerator and remove the six-month commission gap for new hires.
- Answer service-renewal discount requests in writing before late January to stop further lapses.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 381,207,990 | -3.35M | -3.35M |
| After round 1 | 377,387,872 | -3.82M | -7.17M |
| After round 2 | 377,940,064 | +0.55M | -6.62M |
| After round 3 | 377,284,006 | -0.66M | -7.28M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `us_spend_eur_m` | -3,352,531 |
| 1 | harbor_ridge | `hr_effort_index` | +1,011,460 |
| 1 | harbor_ridge | `us_volume_change_pct` | +195,883 |
| 1 | us_competitor | `us_win_rate_pct` | -1,485,739 |
| 1 | sea_competitor | `sea_price_vs_local` | -369,908 |
| 1 | sea_competitor | `sea_volume_change_pct` | -426,423 |
| 1 | us_customers | `us_volume_change_pct` | -1,720,971 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -690,064 |
| 1 | sea_customers | `sea_volume_change_pct` | -540,342 |
| 1 | sales_org | `sales_effort_sea_index` | +0 |
| 1 | operations | `brno_us_hours_week` | +205,986 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | harbor_ridge | `hr_effort_index` | -154,719 |
| 2 | sea_competitor | `sea_volume_change_pct` | -249,678 |
| 2 | sea_customers | `sea_volume_change_pct` | +0 |
| 2 | sales_org | `us_win_rate_pct` | +635,161 |
| 2 | operations | `brno_us_hours_week` | -45,350 |
| 2 | vireon | `us_spend_eur_m` | +1,410,876 |
| 2 | vireon | `sea_spend_eur_m` | -1,044,099 |
| 2 | vireon | `us_price_protection_accounts` | +0 |
| 3 | sea_competitor | `sea_volume_change_pct` | -235,520 |
| 3 | us_customers | `us_volume_change_pct` | -449,652 |
| 3 | us_customers | `us_service_renewal_rate_pct` | -124,211 |
| 3 | sea_customers | `sea_volume_change_pct` | +117,760 |
| 3 | sales_org | `sales_effort_sea_index` | +59,087 |
| 3 | operations | `brno_us_hours_week` | -23,522 |
| 3 | vireon | `us_price_protection_accounts` | +0 |
| | **Total** | | **-7,276,515** |

By actor: vireon_move -3.35M; us_customers -2.98M; us_competitor -1.49M; sea_competitor -1.28M; sea_customers -0.42M; operations +0.14M; vireon +0.37M; sales_org +0.69M; harbor_ridge +1.05M

Lever effects: 32 valid, 0 invalid (100.0% valid); control tried 0 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 1 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: `us_volume_change_pct` at [-10.1, 10.1] (harbor_ridge_monthly.csv#quarter_volume_growth_yoy_pct: largest |quarter yoy|, 10.1%), `us_service_renewal_rate_pct` at [73.6737, 94.7263] (us_service_renewals_quarterly.csv: largest 4-quarter change, 10.5 pp).

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,601,559; Southeast Asia EUR 1,055,894.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge backs the US spearhead conditionally. Over Dec 2026-Feb 2027 it raises selling effort on the 11 open US separator accounts and asks Vireon in writing for price protection on the four accounts that requested it. It will not push Mistlewick or other price-sensitive deals until Vireon answers. (`harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `company_profile.csv#Harbor Ridge commercial model`)
- **Tallgrass Pump Works and other US local makers**: Hold Tallgrass list prices with no cut, and skip any matching of Vireon's 12% pump surcharge. From January 2027, sell our 8-week lead time directly into accounts where Harbor Ridge is quoting against us, led by our Sales team in the first 90 days. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `us_lost_deals_price_share_monthly.csv#last8`, `instruments.csv#lost-on-price`, `decisions.csv#spearhead-southeast-asia`)
- **Regional pump makers in Southeast Asia**: Within 3 months (Dec 2026 to Feb 2027), we match Vireon's Singapore-led SEA push by cutting our list prices 3% on competing pump lines in Singapore, Jakarta and Ho Chi Minh City, and by putting our distributors on a fast-response quote desk for tenders Vireon contests. (`spearhead_market_comparison.csv#Price position against local competitors`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: Within three months, our US utility and food-processing accounts will hold open separator orders and renewals until Vireon offers price protection to the four accounts Harbor Ridge named and discounts on service renewals. We will tell peers and delay open orders in the meantime. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `events_log.csv#2026-10-22-26`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Jakarta and Ho Chi Minh City buyers keep current Vireon orders but add the regional pump maker with the Ho Chi Minh City service centre to all 2027 dosing-pump RFQs from December 2026. We require local service references and response-time commitments before any award, and we will not extend volume to Vireon without a local application-engineering plan. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_budget.csv#Application engineering for local water utilities`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duties on EU process equipment and pumps at 15% through the next three months (Dec 2026 to Feb 2027). Keep Southeast Asia EU-made pump and separator tariffs at 0% under the trade agreements. Make no change to procurement rules and review at the next 31-day US bulletin. (`instruments.csv#tariff-rate`, `events_log.csv#2026-11-04-31`, `events_log.csv#2026-11-15-33`, `instrument_readings.csv#tariffs-end-probability-9`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`)
- **Vireon's sales organisation (sales director and regional teams)**: From December 2026, the Singapore, Jakarta and Ho Chi Minh City teams cut selling time on SEA and redirect it to US pipeline, co-selling with Harbor Ridge and preparing the 2027 US sales office. SEA keeps existing accounts only. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Distributor rebate`, `incentive_plan_2027.csv#Executive long-term incentive`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations restores Brno US assembly hours above the 400 h/week floor by December: Aino Niemi approves overtime for the 10 remaining fitters and reassigns trained Brno staff from other lines, and starts replacing the two leaving fitters in November. If hours are still below 400 by late January, Tampere takes overflow US separator orders. (`assumptions.csv#brno-hours`, `brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`)

*World update:* The US spearhead is contested before it starts. The 15.1% duty and 27% tariff-end odds hold, US customers hold orders pending price protection, and Tallgrass sells on lead time. Brno US hours sit at 376, below the 400 floor. SEA loses effort and local service cover while the rival's price and service gains build.
- Chain harbor_ridge -> us_customers -> us_competitor: Harbor Ridge conditions its effort on price-protection answers, so customers hold orders and renewals. Tallgrass exploits the delay with 8-week lead times, which lowers Vireon's US win rate.
- Chain trade_policy -> us_competitor -> harbor_ridge: Holding the 15% duty keeps Vireon's 12% surcharge gap. Price remains the main loss reason, which raises the price-protection demand that Harbor Ridge will not drop.
- Chain sales_org -> sea_customers -> sea_competitor: Sales effort moves from SEA to the US, and the rival's Ho Chi Minh City service and 3% cut arrive at the same time. SEA RFQs shift toward the local competitor.
- Chain operations -> harbor_ridge: Brno hours must recover before extra US volume can ship. If hours stay below 400, Tampere overflow takes US orders and European delivery reliability is put at risk.

*Surprise for next round:* Brno hours stay below 400 into January and Tampere is forced to take US overflow, delaying European orders. (plausible because: Hours already fell from 440 to 376 with 10 fitters, two fitters left in November, and the tripwire says revisit below 400.)

*Vireon responds:* Grant price protection to the four Harbor Ridge-named accounts at list price. Keep the 12% pump surcharge and hold other US pricing. Answer Harbor Ridge in writing.. Change course if: If tariffs-end probability (us_tariffs_end_probability_daily.csv) rises above 50% or falls below 20%, or Brno hours (brno_assembly_hours_weekly.csv) stay below 400 in late January, reassess US pricing and the SEA split.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge accepts Vireon's written answer as conditional backing. From Dec 2026, it pushes the 11 open US separator accounts, leads with the four price-protected accounts, and holds Mistlewick back from price-led quoting while the 12% pump surcharge stays in place. (`events_log.csv#2026-10-22-26`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `us_separator_orders_open.csv#US-SEP-2609`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices with no cut and no matching of Vireon's 12% pump surcharge. From January 2027 our Sales team sells our 8-week lead time directly into Harbor Ridge-quoted accounts, leading in the first 90 days. (`events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`, `us_lost_deals_price_share_monthly.csv#last8`, `us_pipeline_deals.csv#summary`, `decisions.csv#spearhead-southeast-asia`)
- **Regional pump makers in Southeast Asia**: Singapore, Jakarta and Ho Chi Minh City teams hold the 3% list-price cut on competing pump lines from Feb 2027, run the fast-response quote desk for contested tenders, and offer local service-response commitments and references on all 2027 dosing-pump RFQs. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: Keep open US separator orders and service renewals on hold through Feb 2027. Accept the four named price-protection accounts as partial progress, but do not renew any lapsed contract until Vireon also offers service-renewal discounts. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`)
- **Water utilities and food processors in Southeast Asia**: From December 2026, our Singapore, Indonesian and Vietnamese buyers add the regional pump maker with the Ho Chi Minh City service centre to all 2027 dosing-pump RFQs. No 2027 volume goes to Vireon without local service references, response-time commitments and a local application-engineering plan. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-16-34`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duties on EU process equipment and pumps at 15% through Feb 2027, make no change to procurement rules, and review at the next 31-day US bulletin. Keep Southeast Asia EU-made pump and separator tariffs at 0%. (`tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `instruments.csv#tariff-rate`, `events_log.csv#2026-11-04-31`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`)
- **Vireon's sales organisation (sales director and regional teams)**: From December 2026, Singapore, Jakarta and Ho Chi Minh City reps keep existing SEA accounts only and shift selling time to co-selling with Harbor Ridge on the 11 open US separator accounts and the 2027 US sales office build-out. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#US entry bonus`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations restores Brno US assembly to at least 400 h/week by early February 2027. Aino Niemi approves overtime for the 10 remaining fitters, reassigns trained Brno staff from other lines, and opens replacement fitter hiring now. Tampere takes European orders first, and US overflow goes to Tampere only if Brno is still below 400 h in late January. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `assumptions.csv#brno-hours`, `instrument_readings.csv#brno-assembly-hours-4`, `meetings.csv#brno-capacity`)

*World update:* Vireon grants price protection to the four named accounts and keeps the 12% surcharge. Harbor Ridge backs the US push conditionally. Tallgrass sells on lead time. Brno US hours are 376, below the 400 floor, with 10 fitters. SEA customers move RFQ volume to the HCMC-serviced rival. Duty holds at 15%.
- Chain operations -> brno_us_hours -> harbor_ridge -> us_customers: Brno hours below 400 limit US assembly. If Brno does not recover, Tampere overflow delays European orders, and open US orders stay unplaced while Harbor Ridge has nothing to ship against.
- Chain trade_policy -> us_customers -> sales_org -> harbor_ridge: Holding the 15% duty keeps the landed-cost gap. Customers keep orders on hold, and reps co-sell on a pipeline that lacks the price relief the duty would give.
- Chain us_competitor -> harbor_ridge -> us_customers: Tallgrass holds price and sells 8-week lead time into Harbor Ridge-quoted accounts from January. Harbor Ridge's effort gain can be lost on deals without price protection, such as Mistlewick.
- Chain sea_customers -> sea_competitor -> sales_org: Buyers add the HCMC rival to RFQs and the rival cuts price and adds service cover. Reps move to US pipeline, leaving SEA with existing accounts only, which deepens the loss.
- Chain us_customers -> service_renewals: Discount-seeking accounts let service contracts lapse without a discount. Renewal discounts were requested but not offered, so further lapses follow.

*Surprise for next round:* Mistlewick Wastewater Commission (EUR 481k list, scheduled to ship 2027-03-12) moves its order to a local maker in January, citing Tallgrass lead time, and releases 830 planned Brno hours. (plausible because: Mistlewick has not requested price protection and Harbor Ridge is holding it back. Its order is planned on Brno hours that are already below the floor, and Tallgrass is selling lead time into Harbor Ridge-quoted accounts from January.)

*Vireon responds:* Split the budget: EUR 4M US and EUR 2M Southeast Asia. Extend price protection to 8 US accounts. Keep the 12% pump surcharge.. Change course if: Brno returns above 400 h for 4 straight weeks, or tariff-end odds exceed 50%, or price-led losses fall below 30% after price protection.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps selling the 11 open US separator accounts but stops quoting Vireon pumps while the 12% pump surcharge stays. It asks Vireon in writing to extend price protection to the remaining open accounts and to remove the surcharge. It holds its effort at index 104 and does not raise it. (`company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `us_separator_orders_open.csv#US-SEP-2609`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices with no cut and no matching of Vireon's 12% pump surcharge. From January 2027 our Sales team sells our 8-week lead time into Harbor Ridge-quoted accounts, leading in the first 90 days, and targets accounts where Vireon's price protection is not yet offered. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `us_lost_deals_price_share_monthly.csv#last8`)
- **Regional pump makers in Southeast Asia**: Singapore, Jakarta and HCMC teams hold the 3% list cut and run the fast-response quote desk on every contested Vireon tender. Dosing-pump RFQs get HCMC service references, response-time commitments and a local application-engineering plan, from Dec 2026 through May 2027. (`events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-16-34`)
- **Vireon's US customers (water utilities, food processors)**: Keep open US separator orders and all lapsed service renewals on hold past Feb 2027 unless Vireon offers service-renewal discounts in writing. Our procurement lead tells peers at the US utility and food-processor accounts to hold. Within 30 days we ask Vireon for a renewal discount offer, and we move any open order with no answer by late January to a local maker. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `events_log.csv#2026-10-22-26`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Indonesian and Vietnamese buyers keep existing Vireon orders but award all 2027 dosing-pump RFQs to the HCMC-serviced regional maker unless Vireon supplies local service references, response-time commitments and a local application-engineering plan before award. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `decisions.csv#spearhead-southeast-asia`, `assumptions.csv#sea-demand`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duties on EU process equipment and pumps at 15% through Feb 2027, keep Southeast Asia EU-made pump and separator tariffs at 0%, and make no procurement-rule change. Review at the next 31-day US bulletin. (`events_log.csv#2026-11-15-33`, `instrument_readings.csv#tariffs-end-probability-9`, `instruments.csv#tariffs-end-probability`, `instruments.csv#tariff-rate`, `events_log.csv#2026-11-04-31`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales teams shift further selling time from SEA to US co-selling with Harbor Ridge from month 6. Singapore, Jakarta and HCMC reps hold existing SEA accounts only and push the 11 open US separator accounts and the US sales office build-out. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#US entry bonus`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Brno keeps US separator assembly and closes the gap to 400 h/week by early February 2027. Aino Niemi approves overtime for the 10 fitters, reassigns trained Brno staff, and opens replacement fitter hiring now. The 830 Brno hours released by Mistlewick go to US orders first. Tampere takes European orders first and takes US overflow only if Brno is still below 400 h in late January. (`brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `assumptions.csv#brno-hours`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `instrument_readings.csv#brno-assembly-hours-4`)

*World update:* Vireon splits the budget EUR 4M US / EUR 2M SEA and keeps the 12% surcharge. Harbor Ridge pauses pump quoting, US customers hold renewals, Tallgrass sells on lead time, SEA RFQs move to the HCMC-serviced rival, and Brno sits at 376 h with 10 fitters. Assumption: lever sizes apply as set out in applied.
- Chain us_competitor -> us_customers -> harbor_ridge: Tallgrass lead time took Mistlewick. Its move lets US buyers see local makers absorb volume, and Harbor Ridge stops quoting pumps while the surcharge stays.
- Chain trade_policy -> us_competitor -> harbor_ridge: The 15% duty holds, so EU equipment stays priced above local makers. Lost-on-price share stays near 43%, which pushes Harbor Ridge toward pausing pump quotes.
- Chain sales_org -> sea_competitor -> sea_customers: Incentives pay only North American bookings, so SEA reps are redirected. The rival's HCMC service and 3% cut win dosing-pump RFQs, and buyers move volume.
- Chain us_customers -> operations: Held or moved US separator orders reduce Brno's US load, so the 400 h floor matters less. The 830 released Mistlewick hours can cover open orders, not just the floor.

*Vireon responds:* Targeted concession: extend price protection to the 3 remaining open US separator accounts, keep the 12% pump surcharge and the EUR 4M/2M split, and hold Brno to 400 h/week.. Change course if: Brno stays below 400 h/week on an independently checked measure by late January, the tariff-end probability falls below 27%, or price-protected accounts still hold orders past February 2027.
