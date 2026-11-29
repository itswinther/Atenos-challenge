# Proven Play debrief: Hold: no spearhead market in 2027, the EUR 6M spearhead budget not spent

Run `cmp-hold-s7-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 7.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** Separator margin is 18% at the 15% surcharge versus 31% at 5% (ledger). Holding 12% while Harbor Ridge throttles leaves US separator volume and margin both exposed.  
  Actors: harbor_ridge, us_customers. Data: `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `LEDGER:us_separators_at_15pct`, `LEDGER:us_separators_at_5pct`
- **F2 [weakness, high, round 2]** Four open price-protection requests are unresolved and Harbor Ridge effort stays throttled. Harbor Ridge earns a 23% commission on list value, so the throttle directly cuts US pipeline.  
  Actors: harbor_ridge, us_customers. Data: `events_log.csv#2026-10-22-26`, `company_profile.csv#Harbor Ridge commercial model`
- **F3 [interaction, high, round 1]** Price is the top US loss reason, and the 12% surcharge drives it. Tallgrass's 8-week lead time compounds the loss, and Juniper Reach and Brindlemoor have already signed with Tallgrass.  
  Actors: us_competitor, harbor_ridge. Data: `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`
- **F4 [weakness, high, round 1]** Five lapsed US service contracts are on discount-only renewal terms, and each customer asked for a discount. Holding the surcharge keeps this renewal revenue at risk.  
  Actors: us_customers. Data: `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`
- **F5 [weakness, high, round 1]** Brno US assembly hours are 376, below the 400 tripwire. The decision record still reads Armed on the stale 410 reading. Quoting 8-week delivery before Brno capacity is confirmed undermines the lead-time answer to Tallgrass.  
  Actors: operations, us_competitor. Data: `brno_assembly_hours_weekly.csv`, `decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`
- **F6 [weakness, high, round 3]** Price protection on the open accounts is a margin cost. Separator margin is lower at the 15% surcharge than at 5% on the same list, so each protected account reduces margin.  
  Actors: vireon, harbor_ridge. Data: `us_separator_orders_open.csv`, `LEDGER:us_separators_at_15pct`, `LEDGER:us_separators_at_5pct`
- **F7 [opportunity, medium, round 1]** Hold gives no answer to Southeast Asia shortlist erosion. Operations can give a written HCMC service commitment that recovers RFQ awards without a price cut, but the sales org's SEA maintenance cut could block the follow-up that makes it work.  
  Actors: operations, sea_customers, sales_org. Data: `events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`, `spearhead_budget.csv#Application engineering for local water utilities`, `incentive_plan_2027.csv#Southeast Asia quotas`
- **F8 [opportunity, medium, round 1]** Tariff-end probability is 27%, down from 31%. A tariff reaching 10% would remove the stated basis for the 12% surcharge, so the surcharge is the lever to revisit when relief appears, not a blanket cut now.  
  Actors: trade_policy, vireon. Data: `us_tariffs_end_probability_daily.csv`, `instruments.csv#tariff-rate`

## Decision points

- **Whether to release price protection beyond the current accounts and restore Harbor Ridge separator effort** by February 2027, the end of the Dec 2026 to Feb 2027 hold window, on signal: Harbor Ridge pipeline win rate on price-loss deals and open US separator accounts, against margin given up
- **Whether to revisit the 12% US pump surcharge** by February 2027, with the next US trade bulletin reading, on signal: US tariff on EU process equipment reaching 10% or below
- **Whether to quote 8-week separator delivery to US customers** by December 2026, at the Brno review, on signal: US separator assembly hours at or above 400 a week after the fitter backfill
- **Whether to issue the written HCMC service and application-engineering commitment to SEA procurement** by December 2026, before the Dec 2026 to Feb 2027 RFQ window, on signal: Shortlisted SEA water utilities still withholding new dosing or separator awards
- **Whether to keep the EUR 6M spearhead budget unspent and name no 2027 spearhead market** by The 2027 planning review, on signal: Effective US duty on EU dosing-pump imports falling below 5%, per the spearhead tripwire

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| What tariff does the US charge on EU process equipment? | The US trade bulletin | below 10 | 10 to 15 | 15 or more | Tariff reaches 10% |
| Is Brno's US separator assembly at or above the 400 hours-a-week tripwire? | brno_assembly_hours_weekly.csv | at or above 400 hours a week | below 400 hours a week (band not stated in facts; assumption) | below 400 hours a week after the December 2026 backfill (band not stated in facts; assumption) | Brno assembly hours for US orders fall below 400 a week |
| Is the effective US duty on EU dosing-pump imports holding at or above 5%? | The US trade bulletin, via the spearhead tripwire | at or above 5% (tripwire not armed) | not defined in facts (assumption) | below 5%, which revisits the spearhead decision | Effective US duty on EU dosing-pump imports falls below 5% |

## How to strengthen the move

- Make price protection conditional and time-limited per account, and tie any surcharge revisit to the tariff reading reaching 10%.
- Confirm Brno hours at 400 or above before quoting 8-week separator delivery; until then, quote lead times only where capacity is confirmed.
- Fix the Brno decision record to the 376 reading so the tripwire status matches the data.
- Deliver the written HCMC service commitment by December 2026 and keep SEA sales effort at a level that follows up on RFQs.
- Track Harbor Ridge effort, price-loss share and open accounts monthly to decide whether the hold is still working.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 384,560,521 | +0.00M | +0.00M |
| After round 1 | 380,106,394 | -4.45M | -4.45M |
| After round 2 | 381,057,489 | +0.95M | -3.50M |
| After round 3 | 381,057,489 | +0.00M | -3.50M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 1 | harbor_ridge | `hr_effort_index` | -1,953,297 |
| 1 | us_competitor | `us_win_rate_pct` | -1,495,623 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -317,429 |
| 1 | sea_customers | `sea_volume_change_pct` | -692,989 |
| 1 | sales_org | `sales_effort_sea_index` | +0 |
| 1 | operations | `brno_us_hours_week` | +5,211 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | harbor_ridge | `hr_effort_index` | +946,364 |
| 2 | us_competitor | `us_win_rate_pct` | +0 |
| 2 | sea_competitor | `sea_volume_change_pct` | -256,210 |
| 2 | us_customers | `us_service_renewal_rate_pct` | +132,837 |
| 2 | sea_customers | `sea_volume_change_pct` | +128,105 |
| 2 | sales_org | `sales_effort_sea_index` | +0 |
| 2 | vireon | `us_price_protection_accounts` | +0 |
| 3 | harbor_ridge | `hr_effort_index` | +0 |
| 3 | us_competitor | `us_win_rate_pct` | +0 |
| 3 | sea_competitor | `sea_volume_change_pct` | +0 |
| 3 | sales_org | `sales_effort_sea_index` | +0 |
| 3 | operations | `brno_us_hours_week` | +0 |
| | **Total** | | **-3,503,032** |

By actor: us_competitor -1.50M; harbor_ridge -1.01M; sea_customers -0.56M; sea_competitor -0.26M; us_customers -0.18M; sales_org +0.00M; vireon +0.00M; operations +0.01M

Lever effects: 24 valid, 0 invalid (100.0% valid); control tried 0 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 2 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: `hr_effort_index` at [89.9, 110.1] (as US volume (hr_effort_index scales US volume 1:1): harbor_ridge_monthly.csv, 10.1 points).

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,495,236; Southeast Asia EUR 973,034.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: From December 2026, Harbor Ridge cuts proactive selling effort on Vireon separators to about 75% of today's level and moves that effort to non-Vireon lines. It keeps pump selling at current effort. It will restore full effort only after Vireon gives price protection to the four accounts that asked for it. (`harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds its US list prices through Q1 2027 and sells on its 8-week lead time. Our sales team targets Harbor Ridge pipeline deals that Vireon is pricing with its 12% US pump surcharge, starting December 2026, and offers 8-week delivery quotes on separators and pumps. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`)
- **Regional pump makers in Southeast Asia**: Hold price at par with local rivals and keep our Ho Chi Minh City service coverage. Redirect sales effort to renewing SEA service contracts and existing distributor accounts in Singapore, Jakarta and HCMC over Dec 2026 to Feb 2027. No price cut. (`decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-02-01-11`)
- **Vireon's US customers (water utilities, food processors)**: Over the next three months, US purchasing refuses to renew lapsed-or-expiring service contracts at list without a discount. We keep the current contract count on hold and tell peer utilities and food processors to do the same until the pump surcharge and list terms are revisited. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `company_profile.csv#Spearhead market budget 2027`)
- **Water utilities and food processors in Southeast Asia**: Over Dec 2026 to Feb 2027, our procurement teams in Singapore, Jakarta and Ho Chi Minh City keep Vireon on shortlists but require a written local service and application-engineering commitment before awarding new dosing or separator orders. We also add the regional pump maker with a Ho Chi Minh City service centre to upcoming RFQs. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold current trade policy for the next three months: keep US duties on EU process equipment and pumps at 15%, announce no relief or new measures, and keep Vietnam and Singapore at 0% under the trade agreements. Re-read the US trade bulletin at its 31-day cadence. (`spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `events_log.csv#2026-11-04-31`, `instruments.csv#tariff-rate`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's sales organisation (sales director and regional teams)**: From December 2026, the sales org shifts selling time from Southeast Asia to North America. Regional teams keep SEA on flat quotas but stop extra SEA pursuit, and push US pipeline through Harbor Ridge to earn the 1.5x accelerator. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations reviews the Brno tripwire in December 2026: Aino Niemi and Oskari Laine restore US separator assembly hours from 376 to at least 400 a week by backfilling the two November fitter departures through overtime and reassignment, and keep the Brno assembly plan for US orders unchanged. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `meetings.csv#brno-capacity`)

*World update:* Vireon holds: no 2027 spearhead, EUR 6M unspent, 12% US surcharge and Brno plan kept. Harbor Ridge throttles separator selling, four price-protection requests stay open, US renewals stall, and Southeast Asia loses its funded push while the local competitor gains RFQ share.
- Chain harbor_ridge -> us_customers -> us_competitor: Harbor Ridge cuts separator effort until price protection is granted, while the 12% surcharge keeps US customers price-sensitive. Tallgrass exploits the gap with 8-week quotes, and lapsed contracts follow the price pressure.
- Chain trade_policy -> us_competitor -> harbor_ridge: The unchanged 15.1% duty keeps Vireon's US price above local rivals, so the surcharge persists and Harbor Ridge has no reason to restore separator effort.
- Chain decisions -> sales_org -> sea_customers -> sea_competitor: The hold removes the SEA budget, so sales shifts effort to North America and SEA customers demand local service commitments. The regional competitor with an HCMC centre gains shortlist share.
- Chain sales_org -> harbor_ridge: The sales director's 60% US bonus and 1.5x accelerator push pipeline into Harbor Ridge, which is simultaneously cutting Vireon separator effort. The incentive and channel signals conflict.
- Chain operations -> decisions: Brno tripwire is breached on weekly data (376 vs 400) while the instrument reads 410 holding, so the hold does not reach Brno and operations must fix staffing itself.

*Surprise for next round:* Juniper Reach Poultry Processing signs a separator order with Tallgrass citing its 8-week lead time, and the other price-protection accounts follow. (plausible because: Four accounts already asked for price protection, Tallgrass holds list prices and offers 8-week lead times, and Harbor Ridge is cutting Vireon effort.)

*Vireon responds:* Give price protection to the four accounts. Keep 12% pump surcharge, Brno plan and EUR 6M unspent. Restore Harbor Ridge full separator effort.. Change course if: Brno hours stay below 400 at the December review, or tariff end probability passes 50% in the daily series, or more than four accounts request protection.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge restores most separator selling effort from month 3 (March 2027), once Vireon confirms price protection for the four open accounts. Effort goes to about 95 of today's level instead of 75. Pump effort stays unchanged. (`events_log.csv#2026-10-22-26`, `company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass keeps its US list prices flat through Q1 2027 and aims its sales team at Harbor Ridge pipeline deals Vireon prices with its 12% US pump surcharge. It offers 8-week delivery quotes on separators and pumps, starting December 2026. (`us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-05-14-13`, `assumptions.csv#us-tariffs-stay-high`)
- **Regional pump makers in Southeast Asia**: From December 2026 to February 2027, our Singapore, Jakarta and Ho Chi Minh City teams hold price at par, keep the Ho Chi Minh City service centre staffed, and renew SEA service contracts and distributor accounts. They also issue written local service and application-engineering commitments to procurement teams and bid in RFQs that Vireon is holding on shortlists. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2025-11-12-10`)
- **Vireon's US customers (water utilities, food processors)**: US purchasing keeps refusing list-price renewals of lapsed or expiring service contracts for the next three months, offering renewal only with a discount. We keep the contract count on hold and tell peer utilities and food processors to do the same until the 12% pump surcharge and list terms are revisited. We will not order separators from Vireon while the surcharge stands. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `company_profile.csv#Spearhead market budget 2027`)
- **Water utilities and food processors in Southeast Asia**: Procurement teams in Singapore, Jakarta and Ho Chi Minh City keep Vireon on shortlists but award no new dosing or separator orders until Vireon gives a written local service and application-engineering commitment. We add the regional pump maker with an HCMC service centre to upcoming RFQs, starting December 2026 and running through February 2027. (`events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`, `spearhead_budget.csv#Application engineering for local water utilities`, `company_profile.csv#Southeast Asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold current trade policy for Dec 2026 to Feb 2027: keep US duty on EU process equipment and pumps at 15%, announce no relief or new measures, and keep Vietnam and Singapore at 0% under the trade agreements. (`events_log.csv#2026-11-04-31`, `tariff_schedule.csv#Vietnam-7`, `tariff_schedule.csv#Singapore-6`, `instruments.csv#tariff-rate`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's sales organisation (sales director and regional teams)**: From Dec 2026 to Feb 2027, the regional sales teams cut SEA pursuit further to a maintenance level and put the freed time into US pipeline. They focus on Harbor Ridge deals priced with the 12% pump surcharge, offer 8-week delivery quotes, and keep SEA flat-quota renewals and distributor accounts only. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations backfills the two November Brno fitter departures by Dec 2026 through overtime and reassignment (Aino Niemi, Oskari Laine), holds US separator assembly at or above 400 hours/week, and quotes 8-week separator delivery only where Brno capacity is confirmed. Operations also gives SEA procurement a written HCMC service and application-engineering commitment for Dec 2026 to Feb 2027 RFQs. (`decisions.csv#brno-assembly`, `events_log.csv#2026-09-25-21`, `meetings.csv#brno-capacity`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`)

*World update:* Vireon holds: no 2027 spearhead, EUR 6M unspent, 12% US surcharge and Brno plan kept. Price protection is not offered, so Harbor Ridge stays throttled, the four requests stay open, US renewals stall, and Tallgrass keeps winning on lead time. Brno hours sit below the 400 tripwire.
- Chain vireon -> harbor_ridge -> us_competitor -> us_customers: Holding the surcharge without price protection keeps Harbor Ridge at reduced separator effort. Tallgrass wins the priced deals on 8-week lead times, and US customers respond by refusing list renewals.
- Chain vireon -> sales_org -> sea_customers -> sea_competitor: The accelerator shifts sales time to North America. SEA buyers then withhold awards until a written local service commitment exists, and the HCMC rival is added to RFQs.
- Chain vireon -> operations -> us_competitor: Brno hours below 400 limit 8-week quotes to confirmed capacity. Without that capacity Tallgrass's lead-time advantage would be unchecked.
- Chain trade_policy -> us_competitor -> us_pipeline_deals: Holding 15% duty keeps EU equipment priced above local US makers, so price losses persist alongside Tallgrass's lead-time win.

*Surprise for next round:* Brindlemoor Regional Water Utility signs a separator order with Tallgrass citing 8-week lead time, while another price-protection account stays open. (plausible because: Juniper Reach already switched to Tallgrass, four accounts requested price protection, and the surcharge is unchanged.)

*Vireon responds:* Give price protection to the four open US accounts; keep list prices, the 12% pump surcharge, Brno plan and EUR 6M unspent.. Change course if: Brno US separator hours stay below 400 after the December review, tariff-end probability moves sharply from 27%, or new price-protection requests appear beyond the four.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge holds separator selling effort at 95 (about 5% below today's full level) from December 2026, since Vireon's price protection now covers 8 US accounts. It keeps pump effort unchanged and does not move effort back to 100 until the 12% pump surcharge is revisited. (`events_log.csv#2026-10-22-26`, `company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices flat through Q1 2027 and keeps its sales team aimed at Harbor Ridge pipeline deals that Vireon prices with the 12% pump surcharge. It keeps offering 8-week delivery quotes on separators and pumps from December 2026, and does not cut list price. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: Singapore, Jakarta and HCMC teams hold price at par, keep the HCMC service centre staffed, renew SEA service contracts and distributor accounts, and bid in every RFQ Vireon holds on shortlists, from December 2026 through February 2027. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: Keep refusing list-price renewals of lapsed or expiring service contracts through Q1 2027 and offer renewal only at a discount. Hold the contract count and place no separator orders with Vireon while the 12% pump surcharge stands. Tell peer utilities and food processors to do the same. Accept price protection only if it is granted to our own accounts. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`)
- **Water utilities and food processors in Southeast Asia**: Procurement teams in Singapore, Jakarta and HCMC keep Vireon on shortlists but award no new dosing or separator orders until Vireon delivers a written local service and application-engineering commitment. We keep the regional HCMC pump maker in upcoming RFQs through Feb 2027, and we keep the existing -4% SEA effect with no new lever change. (`events_log.csv#2026-11-16-34`, `events_log.csv#2026-02-01-11`, `spearhead_budget.csv#Application engineering for local water utilities`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Trade policy holds for Dec 2026 to Feb 2027: US duty on EU process equipment and pumps stays at 15%, no relief or new measures are announced, and Vietnam and Singapore stay at 0% under the trade agreements. The next US trade bulletin reading is taken at its 31-day cadence. (`events_log.csv#2026-11-04-31`, `instruments.csv#tariff-rate`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org holds SEA at maintenance (sales_effort_sea_index to 70 from month 6) and moves freed time to Harbor Ridge US pipeline deals priced with the 12% pump surcharge, pursuing the 1.5x North America accelerator. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations keeps the Brno plan for US separator orders unchanged. Aino Niemi and Oskari Laine backfill the two November fitter departures by Dec 2026 through overtime and reassignment, and hold US separator assembly at or above 400 hours/week. Operations quotes 8-week separator delivery only where Brno capacity is confirmed, and gives SEA procurement the written HCMC service and application-engineering commitment for Dec 2026 to Feb 2027. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `meetings.csv#brno-capacity`)

*World update:* Hold keeps the 12% US surcharge, Brno plan and EUR 6M unspent. Harbor Ridge throttles separators to 95, US renewals stay on discount-only terms, and SEA loses funded push. Brno hours sit at 376, below the 400 tripwire, while Tallgrass keeps winning on lead time.
- Chain vireon -> harbor_ridge -> us_competitor -> us_win_rate: Surcharge keeps price losses high, so Harbor Ridge holds separator effort at 95. Tallgrass presses surcharged deals on price and 8-week delivery, cutting Vireon's US wins.
- Chain vireon -> us_customers -> us_service_renewal_rate -> us_volume: Surcharge keeps US customers refusing list renewals and separator orders. Lapsed contracts and separator volume move to Tallgrass, which offers 8-week delivery.
- Chain sales_org -> sea_customers -> sea_competitor -> sea_volume: Sales cut SEA to maintenance, so procurement freezes awards pending a written HCMC commitment. The regional HCMC pump maker gains RFQ share meanwhile.
- Chain operations -> sea_customers -> sea_volume: The written HCMC commitment and Brno backfill are the conditions procurement set. Delivering them lifts the SEA freeze and partly offsets the sales cut.
- Chain trade_policy -> us_competitor -> us_win_rate: The 15% EU duty persists, so Vireon stays priced above US local makers. Tallgrass's price and lead-time gap is reinforced.
- Chain sales_org -> harbor_ridge -> us_pipeline: The 1.5x North America accelerator and 60% US bonus weighting pull sales effort to Harbor Ridge surcharged deals, while Harbor Ridge still keeps effort at 95.

*Vireon responds:* Stay the course on the hold. Keep the 12% pump surcharge, the Brno plan and the EUR 6M unspent. Enforce the Brno backfill to 400 hours a week and keep price protection at the current 8 accounts.. Change course if: Brno assembly hours stay below 400 a week at the December review, or the US lost-deal price share stays above 42.9% for another monthly read; then revisit the pump surcharge.
