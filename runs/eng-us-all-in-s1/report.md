# Counterplay debrief: The US as the 2027 spearhead market

Run `eng-us-all-in-s1`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 1.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** The Brno tripwire has fired: US assembly runs at 376 hours against the 400-hour assumption, while the decision record still reads armed on a stale 410 reading. Brno cannot be restored to 400 by the 12-hour lever alone, so the Tampere fallback is needed and its cost is not in the facts.  
  Actors: operations, harbor_ridge. Data: `brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `LEDGER:instrument_drift`, `assumptions.csv#brno-hours`
- **F2 [weakness, high, round 1]** Price drives the US problem. At 15% duty the US margin falls from 31.0% to 18.0% on the same EUR 4.77M net revenue, so the EUR 6M US bet depends on price concessions.  
  Actors: trade_policy, harbor_ridge, us_customers. Data: `us_separator_orders_open.csv`, `spearhead_market_comparison.csv#Lost deals with price as the reason`
- **F3 [interaction, high, round 2]** Price protection plus the 23% commission on list value compounds the margin loss. The ledger gap between 5% and 15% price levels is EUR 620,000 on EUR 6.2M list, so concessions are costly.  
  Actors: harbor_ridge, us_customers. Data: `company_profile.csv#Harbor Ridge commercial model`, `LEDGER:us_separators_at_5pct`, `LEDGER:us_separators_at_15pct`, `harbor_ridge_monthly.csv#last6`
- **F4 [interaction, high, round 1]** Moving the budget to the US removes SEA spearhead support just as SEA buyers hold POs and the rival price-matches. Singapore-only coverage leaves the SEA gap open and the SEA growth assumption at risk.  
  Actors: sales_org, sea_customers, sea_competitor. Data: `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`, `assumptions.csv#sea-demand`
- **F5 [weakness, high, round 1]** Tallgrass wins on the same quotes with an 8-week lead time and flat pricing, and lead time accounts for 39 losses. Tallgrass has already taken Brindlemoor and Rushholt by cancelling open Vireon orders.  
  Actors: us_competitor. Data: `us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `us_separator_orders_open.csv`
- **F6 [weakness, high, round 3]** Presence does not fix price. The 15.1% duty and 12% surcharge keep price the top loss reason, while Singapore carries 0% duty, so Vireon's US presence alone cannot recover share.  
  Actors: trade_policy, us_competitor. Data: `spearhead_market_comparison.csv#Price position against local competitors`, `tariff_schedule.csv#Singapore-6`, `us_pipeline_deals.csv#summary`
- **F7 [opportunity, high, round 3]** SEA has a cheap recapture route. Duty is 0% under the trade agreement and price is at par, so a local SEA service commitment is the clearest fix for the held dosing-pump POs.  
  Actors: sea_competitor, sea_customers. Data: `tariff_schedule.csv#Singapore-6`, `spearhead_market_comparison.csv#Price position against local competitors`
- **F8 [interaction, medium, round 2]** The 60% US bonus weighting and 1.5x North America accelerator tilt the sales director's incentive toward the US while SEA quotas stay flat. This amplifies the SEA loss instead of balancing it.  
  Actors: sales_org. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`
- **F9 [opportunity, medium, round 1]** Written price protection by 2026-12-15 is the single gate that unlocks Harbor Ridge effort and the January releases. It is a fast, low-cost step, and Harbor Ridge's 3% growth rebate has paid EUR 0 in recent months, so it gives little pull on its own.  
  Actors: harbor_ridge, us_customers. Data: `events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `harbor_ridge_monthly.csv#last6`
- **F10 [interaction, medium, round 2]** The distributor rebate is paid from the international growth budget, so the EUR 6M spearhead funds Harbor Ridge rebates on US volume growth.  
  Actors: harbor_ridge, sales_org. Data: `incentive_plan_2027.csv#Distributor rebate`
- **F11 [opportunity, low, round 2]** The SEA reversal tripwire (US duty below 5%) is not armed. Duty is 15.1%, so the reversal logic can only be tested against a real duty change.  
  Actors: trade_policy. Data: `decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariffs-end-probability`

## Decision points

- **Whether to run the Tampere fallback and move some US separator orders** by 2027-01-31, on signal: Weekly Brno hours still below 400 (376 now)
- **Grant written price protection and 23% commission to the three remaining open-order accounts** by 2026-12-15, on signal: Harbor Ridge terms received and Juniper Reach Poultry, Juniper Reach Wastewater and Rushholt releasing held orders in January
- **Commit 2027 SEA local service coverage in writing, to unlock held dosing-pump POs** by 2026-12-31, on signal: SEA RFQ shortlists and held POs from Singapore, Jakarta and HCMC buyers
- **Whether to keep the US EUR 2M / SEA EUR 4M rebalance or shift further** by 2027-01-31, on signal: Brno hours, protected-account releases and US tariff-end probability (27% vs 40% trigger)

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| Is US separator assembly at or above 400 hours a week? | brno_assembly_hours_weekly.csv#since-2026-09 | Weekly hours at or above 400 after backfill | Hours below 400 but rising week on week | Hours still below 400 by 2027-01-31, which triggers the Tampere fallback | Every Monday from 2026-11-30 |
| Is the US tariff-end probability still below the 40% trigger? | us_tariffs_end_probability_daily.csv | Below 40% (27% now) with 15.1% duty persisting | Probability rising toward 40% in the monthly trade bulletin | At or above 40%, which reopens the US-versus-SEA allocation | Monthly trade bulletin re-read, through Feb 2027 |
| Are the protected US accounts releasing held orders? | us_separator_orders_open.csv | Juniper Reach Poultry and Juniper Reach Wastewater release in January 2027 with a confirmed delivery date | Releases delayed past January while terms are pending | Another protected account cancels to Tallgrass | 2026-12-15 and January 2027 |
| Are SEA buyers still holding dosing-pump POs? | assumptions.csv#sea-demand | SEA POs flow once local service coverage is committed in writing | Holds continue after the commitment is made | Singapore, Jakarta or HCMC awards the shortlist to the regional pump maker | December 2026 RFQ awards |

## How to strengthen the move

- Commit written price protection by 2026-12-15 for the three remaining accounts, with the 23% commission kept on list value.
- Fix Brno hours first: backfill the two fitters by transfers and overtime, and correct the stale 410 record in decisions.csv.
- Put a visible lead-time response against Tallgrass's 8-week offer on the accounts it is targeting.
- Commit SEA local service coverage for 2027 in writing before the December RFQs close, to unlock held POs.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 381,207,990 | -3.35M | -3.35M |
| After round 1 | 377,089,005 | -4.12M | -7.47M |
| After round 2 | 375,539,709 | -1.55M | -9.02M |
| After round 3 | 372,221,467 | -3.32M | -12.34M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `us_spend_eur_m` | -3,352,531 |
| 1 | us_competitor | `us_win_rate_pct` | -1,019,371 |
| 1 | sea_competitor | `sea_price_vs_local` | -351,241 |
| 1 | sea_competitor | `sea_volume_change_pct` | -270,171 |
| 1 | us_customers | `us_volume_change_pct` | -1,480,438 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -345,032 |
| 1 | sea_customers | `sea_volume_change_pct` | -374,516 |
| 1 | sales_org | `sales_effort_sea_index` | +0 |
| 1 | sales_org | `sea_volume_change_pct` | -405,256 |
| 1 | operations | `brno_us_hours_week` | +127,040 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | harbor_ridge | `hr_effort_index` | +795,323 |
| 2 | us_competitor | `us_win_rate_pct` | -1,294,729 |
| 2 | us_competitor | `us_volume_change_pct` | -296,947 |
| 2 | sea_competitor | `sea_price_vs_local` | -548,298 |
| 2 | sea_competitor | `sea_volume_change_pct` | -475,516 |
| 2 | us_customers | `us_volume_change_pct` | +296,947 |
| 2 | sea_customers | `sea_volume_change_pct` | -356,637 |
| 2 | sales_org | `sales_effort_sea_index` | +0 |
| 2 | operations | `brno_us_hours_week` | +120,217 |
| 2 | vireon | `us_spend_eur_m` | +1,410,142 |
| 2 | vireon | `sea_spend_eur_m` | -1,199,798 |
| 3 | harbor_ridge | `hr_effort_index` | +604,232 |
| 3 | harbor_ridge | `us_volume_change_pct` | +121,751 |
| 3 | us_competitor | `us_win_rate_pct` | -1,211,594 |
| 3 | sea_competitor | `sea_volume_change_pct` | -510,685 |
| 3 | sea_competitor | `sea_price_vs_local` | -652,926 |
| 3 | us_customers | `us_volume_change_pct` | +297,292 |
| 3 | sea_customers | `sea_volume_change_pct` | -473,519 |
| 3 | operations | `brno_us_hours_week` | +0 |
| 3 | vireon | `us_spend_eur_m` | +0 |
| 3 | vireon | `sea_spend_eur_m` | -1,492,793 |
| | **Total** | | **-12,339,054** |

By actor: us_competitor -3.82M; vireon_move -3.35M; sea_competitor -2.81M; vireon -1.28M; us_customers -1.23M; sea_customers -1.20M; sales_org -0.41M; operations +0.25M; harbor_ridge +1.52M

Lever effects: 36 valid, 0 invalid (100.0% valid); control tried 1 effect(s) no actor named or larger than named (rejected or capped).

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge will hold its US selling effort at current levels and keep quoting Vireon, but makes continued push conditional. By 2026-12-15 it will send Vireon written terms: price protection for the four accounts that asked (Juniper Reach Poultry Processing, Brindlemoor Regional Water Utility, Juniper Reach Wastewater Commission, Rushholt Produce Packers), and a 23% commission kept on list value for protected deals. Harbor Ridge will not add effort until Vireon responds. (`harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Hold Tallgrass US list prices flat through Q1 2027 (no further increase). From December 2026, our sales team targets accounts where Harbor Ridge is quoting Vireon, leading with our 8-week lead time and local stock, and offers no discounts. (`events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Price position against local competitors`, `us_lost_deals_price_share_monthly.csv#last8`)
- **Regional pump makers in Southeast Asia**: Dec 2026: our SEA sales leads visit the top 20 Vietnam and Indonesia accounts and offer a 3% price match on pump tenders where Vireon is bidding. Jan 2027: we open a service-response team in HCMC and bring distributor renewals forward to lock in multi-year terms before Vireon's Singapore team can respond. (`incentive_plan_2027.csv#Southeast Asia quotas`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: Our four open-order accounts (Juniper Reach Poultry, Brindlemoor, Juniper Reach Wastewater, Rushholt Produce) hold releases of open separator orders from Dec 2026 and tell Harbor Ridge they will release only after written price protection. Service renewals go to Vireon only with a discount. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`)
- **Water utilities and food processors in Southeast Asia**: Procurement teams in Singapore, Jakarta and Ho Chi Minh City will issue RFQs in Dec 2026 to a shortlist that includes the regional pump maker with a Ho Chi Minh City service centre. We will hold new Vireon dosing-pump POs until Vireon commits local service coverage for SEA in 2027. (`spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: US trade policy holds the current 15% duty on EU process equipment and EU pumps through the next three months (Dec 2026 to Feb 2027). No relief, no new exemptions, and no change to US procurement rules. The duty is re-read on the trade bulletin each month. (`instruments.csv#tariff-rate`, `instruments.csv#tariffs-end-probability`, `events_log.csv#2026-11-04-31`, `events_log.csv#2026-11-15-33`, `tariff_schedule.csv#Singapore-6`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`)
- **Vireon's sales organisation (sales director and regional teams)**: Within 3 months (Dec 2026 to Feb 2027), the sales org shifts selling time toward US pursuits: reassign about a fifth of SEA selling hours to US deals, prioritise Harbor Ridge pipeline reviews, and draft the 2027 US office hiring plan. Singapore, Jakarta and Ho Chi Minh City keep flat quotas. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Distributor rebate`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi, Oskari Laine) restores Brno US separator assembly to at least 400 hours a week by December 2026: backfill the two departing fitters through transfers and overtime, and prepare a reversible fallback that moves some US separator orders to Tampere if hours stay below 400 by end-January 2027. (`decisions.csv#brno-assembly`, `assumptions.csv#brno-hours`, `brno_assembly_hours_weekly.csv#since-2026-09`, `events_log.csv#2026-09-25-21`, `headcount_monthly.csv#Brno`)

*World update:* Vireon's US-spearhead move is committed. The 15.1% duty persists and the tariff-end probability is 27%, still below the 40% trigger. The Brno tripwire has fired: US assembly hours are 376 against the 400 assumption, and the 410 recorded in October is stale. Four accounts hold releases pending price protection.
- Chain harbor_ridge -> us_customers -> operations: Harbor Ridge's conditional stance leads four accounts to hold releases. Held orders lower Brno's US load, so the 400-hour backfill may be sized to a shrinking order book. This is an assumption that hours track order volume.
- Chain sales_org -> sea_customers -> sea_competitor: Reassigning a fifth of SEA selling hours thins coverage. Buyers hold SEA POs pending a local service commitment, and the rival's HCMC service team and 3% price match take the gap.
- Chain sales_org -> harbor_ridge -> us_competitor: The 60% bonus on Harbor Ridge growth pushes sales toward Harbor Ridge pursuits. Harbor Ridge still refuses added effort without price terms, while Tallgrass targets the same quotes with 8-week lead times and flat prices.
- Chain trade_policy -> us_customers -> harbor_ridge: The static 15% duty keeps the price gap open, so price protection demands persist. Each concession raises the commission cost Harbor Ridge needs.

*Surprise for next round:* Brindlemoor Regional Water Utility, one of the four price-protection accounts, signs a separator supply with Tallgrass on 8-week lead time before Harbor Ridge's 15 December terms, cancelling its open order. (plausible because: Tallgrass targets accounts Harbor Ridge quotes with lead time and flat prices, and lead time already cost 39 deals.)

*Vireon responds:* Grant price protection to the three remaining open-order accounts, keep EUR 6M in the US, and run the Brno fallback if hours stay below 400 by end-January.. Change course if: Tariff-end probability reaches 40% or higher, or Brno stays below 400 hours by end-January 2027 with no fallback in place; then revisit US spend and order routing.

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge sends written terms by 2026-12-15: price protection for the three remaining open-order accounts (Juniper Reach Poultry, Juniper Reach Wastewater, Rushholt Produce) and our 23% commission on list value for those deals. We raise selling effort on protected accounts once Vireon confirms in writing. (`company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices flat through Q1 2027 and keeps targeting Harbor Ridge-quoted accounts from December 2026, leading with the 8-week lead time and local stock. No discounts. Tallgrass also pursues the Brindlemoor-style cancellation pattern where Vireon's open orders are at risk. (`events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`, `us_pipeline_deals.csv#summary`, `us_lost_deals_price_share_monthly.csv#last8`)
- **Regional pump makers in Southeast Asia**: Dec 2026: our SEA leads visit the top 20 Vietnam and Indonesia accounts and offer a 3% price match on tenders where Vireon bids. Jan 2027: we open an HCMC service-response team and bring distributor renewals forward for multi-year terms. (`events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`, `spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: Release held open separator orders for the three remaining price-protection accounts (Juniper Reach Poultry, Juniper Reach Wastewater, Rushholt Produce) in January 2027, once Vireon's written protection arrives. Keep renewing US service contracts only with a discount. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`)
- **Water utilities and food processors in Southeast Asia**: Procurement teams in Singapore, Jakarta and Ho Chi Minh City issue Dec 2026 RFQs for dosing pumps to a shortlist that includes the regional pump maker with the HCMC service centre. We hold new Vireon dosing-pump POs until Vireon commits SEA local service coverage for 2027. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold the US duty on EU process equipment and EU pumps at 15% through Feb 2027: no relief, no new exemptions, no change to US procurement rules. Re-read the trade bulletin monthly and publish no early signal of relief. (`instruments.csv#tariff-rate`, `instruments.csv#tariffs-end-probability`, `events_log.csv#2026-11-15-33`, `instrument_readings.csv#tariffs-end-probability-9`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`)
- **Vireon's sales organisation (sales director and regional teams)**: From Dec 2026 to Feb 2027, move about a fifth of SEA selling hours to US pursuits. Sales director prioritises Harbor Ridge pipeline reviews and drafts the 2027 US office hiring plan. Singapore, Jakarta and HCMC keep flat quotas. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#US entry bonus`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi, Oskari Laine): from Dec 2026, backfill the departing Brno fitters through transfers and overtime to restore at least 400 US separator assembly hours a week. Confirm weekly hours each Monday. If hours stay below 400 by end-January 2027, move some US separator orders to Tampere under the reversible fallback. (`decisions.csv#brno-assembly`, `brno_assembly_hours_weekly.csv#since-2026-09`, `assumptions.csv#brno-hours`, `events_log.csv#2026-09-25-21`, `headcount_monthly.csv#Brno`)

*World update:* Brindlemoor has left for Tallgrass. Three price-protection accounts remain open. Brno US hours are 376 against the 400 assumption, and the tripwire has fired. The duty stays at 15.1% and tariff-end probability is 27%. Harbor Ridge and Tallgrass are both working the same US accounts.
- Chain us_competitor -> us_customers -> harbor_ridge -> sales_org: Brindlemoor's switch to Tallgrass on 8-week lead time shows other held-release accounts can leave. Harbor Ridge makes effort conditional on written protection, and the sales org's US bonus weighting pushes hours toward those deals.
- Chain sea_competitor -> sea_customers -> sales_org: The rival's 3% match and HCMC service centre make Vireon's Singapore-only SEA coverage look weaker. Buyers hold POs, while the sales org moves about a fifth of SEA selling hours to the US.
- Chain operations -> us_customers -> harbor_ridge: If Brno hours stay below 400, the 3 remaining protected US orders risk slipping, which weakens the written protection that releases and Harbor Ridge effort depend on. The Tampere fallback is the only backstop.
- Chain trade_policy -> us_competitor -> harbor_ridge -> us_customers: The 15% duty persists, so the price gap that drives 42.9% of US losses on price stays. Tallgrass pressure and Harbor Ridge's commission-on-list model both lean on that gap.
- Chain us_customers -> us_service_contract_renewals: Discount-conditioned renewals keep lapsing, which weakens the service base the US pivot depends on.

*Surprise for next round:* Rushholt Produce Packers, another protected account, signs a separator supply with Tallgrass before Harbor Ridge's 15 December terms, cancelling its open order. (plausible because: Brindlemoor already did this, Tallgrass is targeting Harbor Ridge-quoted accounts from December, and Rushholt is still waiting on written protection.)

*Vireon responds:* Rebalance EUR 2M from US to SEA service coverage, cutting US spend to EUR 4M while keeping Harbor Ridge and the three protected accounts.. Change course if: Tariff-end probability reaches 40% or Brno hours stay below 400 by end-January 2027 (fallback to Tampere triggered), or Harbor Ridge terms are not received by 2026-12-15.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge will raise selling effort on the three protected accounts (Juniper Reach Poultry, Juniper Reach Wastewater, Rushholt Produce) only after Vireon confirms price protection and our 23% commission on list value in writing, due by 2026-12-15. Until then we hold effort flat and pitch Vireon's US service and lead-time offer to the accounts Tallgrass is targeting. (`harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass (Dec 2026 onward): hold US list prices flat through Q1 2027 and no discounts. Sales team targets Harbor Ridge-quoted accounts, leading with 8-week lead time and local stock. Pursue accounts with open Vireon orders at risk, as with Brindlemoor and Rushholt. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`)
- **Regional pump makers in Southeast Asia**: Sales leads visit the top 20 Vietnam and Indonesia accounts in Dec 2026, offering a 3% price match on tenders where Vireon bids. In Jan 2027, open the HCMC service-response team and bring distributor renewals forward for multi-year terms. (`events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Price position against local competitors`)
- **Vireon's US customers (water utilities, food processors)**: Purchasing (US accounts) releases held separator orders at Juniper Reach Poultry and Juniper Reach Wastewater in January 2027, once Vireon's written price protection arrives. Release is conditional on a confirmed delivery date. Service renewals stay at list pending Vireon's written protection terms. (`events_log.csv#2026-10-22-26`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Jakarta and HCMC buyers keep the hold on new Vireon dosing-pump POs. In Dec 2026 we run RFQs with the regional pump maker that has an HCMC service centre on the shortlist, and we release no award to Vireon until it commits SEA local service coverage for 2027 in writing. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `decisions.csv#spearhead-southeast-asia`, `assumptions.csv#sea-demand`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold the 15% US duty on EU process equipment and EU pumps through Feb 2027. Publish no relief, no new exemptions and no procurement rule change. Re-read the trade bulletin monthly, starting Dec 2026. (`instruments.csv#tariff-rate`, `events_log.csv#2026-11-04-31`, `instruments.csv#tariffs-end-probability`, `instrument_readings.csv#tariffs-end-probability-9`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org keeps the Dec 2026 to Feb 2027 shift toward US pursuits. It runs Harbor Ridge pipeline reviews, drafts the 2027 US office hiring plan, and focuses US selling on the three protected accounts once Vireon confirms terms in writing. SEA effort stays at its current level, with no further cut. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi, Oskari Laine) backfills the two departing Brno fitters by transfers and overtime, targeting at least 400 US separator assembly hours a week by 2026-12-31. Confirm weekly hours each Monday from 2026-11-30. If hours are still below 400 by 2027-01-31, activate the reversible fallback that moves some US separator orders to Tampere. (`brno_assembly_hours_weekly.csv#since-2026-09`, `decisions.csv#brno-assembly`, `assumptions.csv#brno-hours`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `meetings.csv#brno-capacity`, `company_profile.csv#Plants`)

*World update:* The US move is committed, with EUR 6M in the US and SEA on Singapore. Brno runs 376 h against the 400 h assumption (instrument_drift tripwire fired). Brindlemoor and Rushholt have left for Tallgrass. Duty stays at 15.1%, tariff-end probability 27%. [brno_assembly_hours_weekly.csv#since-2026-09; us_separator_orders_open.csv; us_tariffs_end_probability_daily.csv]
- Chain us_competitor -> harbor_ridge -> us_customers -> operations: Tallgrass takes accounts on lead time and local stock, which cuts Harbor Ridge's effort and its volume. Protected accounts release orders only with firm delivery dates, which Brno's 376 h threatens.
- Chain operations -> us_customers -> harbor_ridge -> sales_org: If hours stay below 400 by end-January, the Tampere fallback moves orders. That threatens the January releases that the sales org's US push depends on.
- Chain sea_competitor -> sea_customers -> sales_org: The rival's HCMC service and 3% match win the Dec RFQs. Buyers hold POs, and flat SEA quotas with no accelerator give the sales org no reason to fight back.
- Chain trade_policy -> harbor_ridge -> us_competitor: The duty holds, so the price gap persists. Price drives 40-45% of lost US deals, and Harbor Ridge's commission and protection terms erode margin while Tallgrass keeps undercutting on lead time.
- Chain sales_org -> harbor_ridge -> sea_customers: The 60% US bonus weighting pulls effort toward Harbor Ridge pipelines. SEA gets no added effort while buyers hold POs, so the EUR 6M sits in the US while SEA demand leaks.

*Vireon responds:* Rebalance EUR 2M from US to SEA service coverage: US EUR 2M, SEA EUR 4M, with SEA spend unlocking held dosing-pump POs.. Change course if: Tariff-end probability reaches the 40% trigger, or the Brno hours recover to at least 400 by end-January 2027 with US margin holding near 31%, in which case return spend to the US.
