# Counterplay debrief: Hold: no spearhead market in 2027, the EUR 6M spearhead budget not spent

Run `cmp-hold-s2-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 2.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** Price is the top US loss reason at 40-45% of lost deals. The hold keeps the 12% pump surcharge and gives no answer on price protection for the four open separator accounts.  
  Actors: harbor_ridge, us_competitor, us_customers. Data: `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-10-22-26`, `us_pipeline_deals.csv#summary`, `LEDGER:lost_on_price_share_pct_monthly`
- **F2 [weakness, high, round 2]** Price protection costs margin on open US separators. Margin falls from 31.0% at a 5% surcharge to 18.0% at 15% on the same list value. Holding costs volume, so the trade-off is real in both directions.  
  Actors: harbor_ridge, us_customers. Data: `us_separator_orders_open.csv`, `LEDGER:us_separators_at_5pct`, `LEDGER:us_separators_at_15pct`, `events_log.csv#2026-10-22-26`
- **F3 [interaction, high, round 1]** Harbor Ridge earns a 23% commission on list value, so list holds cut its own income. Its growth rebate has paid EUR 0 in every month shown. Its incentive is misaligned with Vireon's price stance.  
  Actors: harbor_ridge. Data: `company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`
- **F4 [interaction, medium, round 2]** Harbor Ridge is shifting pump selling effort to non-Vireon lines, and Vireon's North American push depends on Harbor Ridge closing deals. The reps' move has less to close.  
  Actors: sales_org, harbor_ridge. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `harbor_ridge_monthly.csv#last6`
- **F5 [weakness, medium, round 1]** Brno US separator hours are 376, below the 400 tripwire, with two fitters leaving in November. The tripwire is armed on a stale October reading, so operations should act on the current figure.  
  Actors: operations, us_customers. Data: `decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `LEDGER:brno`
- **F6 [weakness, medium, round 1]** Zero SEA spearhead spend with at-par pricing and no local service leaves Vireon exposed. A regional rival with an HCMC service centre is winning SEA tenders, and buyers now require local service and references.  
  Actors: sea_customers, sales_org. Data: `events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `spearhead_market_comparison.csv#Price position against local competitors`
- **F7 [interaction, medium, round 2]** The sales bonus weights 60% on US growth through Harbor Ridge and gives a North America-only accelerator. Selling time is pulled away from SEA, which cedes share to local-service rivals.  
  Actors: sales_org, sea_customers, sea_competitor. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `events_log.csv#2026-02-01-11`
- **F8 [weakness, medium, round 1]** US customers are withholding non-urgent separator orders and pressing for service discounts. Tallgrass is bidding on Harbor Ridge pipeline deals and has already won one price-protection account.  
  Actors: us_customers, us_competitor. Data: `events_log.csv#2026-10-22-26`, `us_pipeline_deals.csv#summary`, `LEDGER:service_renewals`
- **F9 [opportunity, medium, round 2]** The hold is reversible, so the unspent spearhead budget stays available for US price-gap or SEA local-service options. The existing application-engineering line can fund local references without committing the full budget.  
  Actors: trade_policy, harbor_ridge, sea_customers. Data: `decisions.csv#spearhead-southeast-asia`, `spearhead_budget.csv#Application engineering for local water utilities`
- **F10 [opportunity, medium, round 1]** The tariff-end probability fell from 31% to 27%, and the duty is 15.1%. The 12% surcharge exists to cover the tariff, so it could be revisited cheaply if the tariff ends.  
  Actors: trade_policy, harbor_ridge, us_competitor. Data: `us_tariffs_end_probability_daily.csv#tariffs-end-probability`, `instruments.csv#tariff-rate`, `events_log.csv#2026-11-15-33`, `LEDGER:tariffs_end_probability_pct`
- **F11 [interaction, low, round 2]** The spearhead 5% duty tripwire is armed at 15.1%, far above the trigger. The hold should be reviewed at each 31-day trade bulletin, and the surcharge assumption needs checking.  
  Actors: trade_policy. Data: `decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariff-rate`, `LEDGER:instrument_drift`

## Decision points

- **Whether to grant price protection on the four open separator accounts, and at what margin cost** by Before the next Harbor Ridge written request is answered, in Q1 2027, on signal: Price-driven losses rising in the joint pipeline, or another price-protection account lost to Tallgrass
- **Whether to restore Brno US separator hours through the backfill or move orders** by December 2026 Brno tripwire review, with backfill complete by month 6, on signal: Brno hours below 400 a week at the review, or further December resignations
- **Whether to release part of the EUR 6M spearhead budget for SEA local service or US price-gap options** by February 2027, before the Q1 2027 SEA tender cycle closes, on signal: SEA shortlists excluding Vireon for lack of local service or references
- **Whether to revisit the 12% US pump surcharge** by At each 31-day US trade bulletin, on signal: Tariff-end probability rising or the duty falling toward 10%

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| Has the Brno US separator assembly hours tripwire been breached? | instrument_readings.csv#brno-assembly-hours-4 and LEDGER:brno | Hours at or above 400 a week after backfill | Hours below 400 a week, currently 376 | Hours still falling after the month 6 backfill target | December 2026 Brno tripwire review, then monthly |
| Has the US tariff on EU process equipment and pumps fallen below 10%? | instruments.csv#tariff-rate (US trade bulletin, every 31 days) | Below 10% | 10 to 15% | 15% or more | Tariff reaches 10% |
| Has the effective US duty on EU dosing-pump imports fallen below the spearhead trigger? | decisions.csv#spearhead-southeast-asia | Duty at or above 5% | Duty approaching 5% | Duty below 5% | Each 31-day trade bulletin |
| Is the share of lost US deals on price moving? | LEDGER:lost_on_price_share_pct_monthly and us_pipeline_deals.csv#summary | Price share of losses stable or falling | Price share of losses rising | Price share rising with more open accounts lost to Tallgrass | Monthly pipeline review from January 2027 |

## How to strengthen the move

- Set a margin floor for price protection on the four open separator accounts, rather than a blanket grant, and tie it to the Brno lead-time commitment.
- Fix the Harbor Ridge growth rebate, which has paid EUR 0, to re-engage the distributor without price relief.
- Use the EUR 0.8M application-engineering line to produce HCMC local references before the next SEA water-utility award.
- Correct the Brno tripwire to the current 376 reading and sequence open separator orders against restored hours.
- Track Tallgrass wins weekly on the four open accounts and the lead-time gap against its 8-week lead.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 384,560,521 | +0.00M | +0.00M |
| After round 1 | 381,864,092 | -2.70M | -2.70M |
| After round 2 | 379,438,561 | -2.43M | -5.12M |
| After round 3 | 378,528,313 | -0.91M | -6.03M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 1 | us_competitor | `us_win_rate_pct` | -919,728 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -215,645 |
| 1 | us_customers | `us_volume_change_pct` | -379,254 |
| 1 | sea_customers | `sea_volume_change_pct` | -692,989 |
| 1 | sales_org | `sales_effort_sea_index` | +0 |
| 1 | sales_org | `sea_volume_change_pct` | -583,360 |
| 1 | operations | `brno_us_hours_week` | +94,546 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | harbor_ridge | `hr_effort_index` | -1,881,236 |
| 2 | sea_competitor | `sea_volume_change_pct` | -128,105 |
| 2 | us_customers | `us_service_renewal_rate_pct` | +0 |
| 2 | sea_customers | `sea_volume_change_pct` | -416,189 |
| 2 | operations | `brno_us_hours_week` | +0 |
| 3 | harbor_ridge | `hr_effort_index` | -16,445 |
| 3 | us_competitor | `us_win_rate_pct` | -379,081 |
| 3 | sea_competitor | `sea_volume_change_pct` | +0 |
| 3 | us_customers | `us_volume_change_pct` | -440,972 |
| 3 | us_customers | `us_service_renewal_rate_pct` | -73,751 |
| 3 | sea_customers | `sea_volume_change_pct` | +0 |
| 3 | operations | `brno_us_hours_week` | +0 |
| | **Total** | | **-6,032,208** |

By actor: harbor_ridge -1.90M; us_competitor -1.30M; us_customers -1.11M; sea_customers -1.11M; sales_org -0.58M; sea_competitor -0.13M; vireon +0.00M; operations +0.09M

Lever effects: 25 valid, 1 invalid (96.2% valid); control tried 0 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 3 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: `hr_effort_index` at [89.9, 110.1] (as US volume (hr_effort_index scales US volume 1:1): harbor_ridge_monthly.csv, 10.1 points), `sea_volume_change_pct` at [-13.2488, 13.2488] (revenue_margin_monthly.csv: largest |yoy| of SEA equipment revenue (complete quarters), 13.2%).

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,395,039; Southeast Asia EUR 924,180.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge (as distributor) asks Vireon in December 2026 to grant price protection (list price kept) to the four named open separator accounts, and keeps quoting US separators at list while the requests are pending. It will not promise customers any US price relief or future spearhead investment. (`events_log.csv#2026-10-22-26`, `company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `decisions.csv#spearhead-southeast-asia`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices through Q1 2027 (no repeat of the 2% March rise) and uses its second plant's 8-week lead time to bid for open US deals in the Harbor Ridge pipeline, starting with accounts where Vireon's 12% pump surcharge is the likely price gap. Sales leads begin outreach in December 2026 and January 2027. (`events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `us_pipeline_deals.csv#summary`, `events_log.csv#2026-03-01-12`, `decisions.csv#spearhead-southeast-asia`)
- **Regional pump makers in Southeast Asia**: Hold SEA prices at par and keep the current Singapore, Jakarta and HCMC sales teams. Over the next three months, prioritise renewals and service visits with our largest SEA distributors and accounts, and do not cut price in response to Vireon's hold. (`events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon's US customers (water utilities, food processors)**: Within 3 months (Dec 2026 to Feb 2027), Rookmere Regional and the other lapsed-discount accounts will refuse to renew service at list. We will push for a discount in writing, and we will hold non-urgent US separator orders until Vireon responds on pump surcharge and service pricing. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`)
- **Water utilities and food processors in Southeast Asia**: Over Dec 2026 to Feb 2027, our procurement teams in Singapore, Jakarta and Ho Chi Minh City shortlist only suppliers with a local service presence. We ask Vireon for local application-engineering references before any Vireon award, and we move the next pump tenders toward the regional maker that opened an HCMC service centre. (`decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`, `company_profile.csv#Southeast Asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: No change to trade measures. Keep the 15% US duty on EU process equipment and pumps and the 0% SEA tariffs as they are through Q1 2027. Issue no new procurement or local-content rule. Re-read the US trade bulletin at the next 31-day cadence. (`instruments.csv#tariff-rate`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `events_log.csv#2026-11-04-31`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's sales organisation (sales director and regional teams)**: Over Dec 2026 to Feb 2027, shift Singapore, Jakarta and Ho Chi Minh City selling time toward North American deals that Harbor Ridge can close, and stop pushing the withdrawn SEA spearhead plan. Set SEA effort to 80 and keep SEA on flat quotas. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `company_profile.csv#Spearhead market budget 2027`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations takes the Brno tripwire to review in December 2026 and backfills the two departing separator fitters with the Brno staffing plan, aiming to restore US separator assembly hours to the 400 h/week tripwire level. Tampere keeps European orders. (`decisions.csv#brno-assembly`, `events_log.csv#2026-09-25-21`, `headcount_monthly.csv#Brno`, `instrument_readings.csv#brno-assembly-hours-4`)

*World update:* Hold removes the 2027 SEA spearhead spend and keeps the 12% US pump surcharge. Four open separator accounts seek price protection, Harbor Ridge keeps quoting at list, and Tallgrass prepares price and lead-time bids. Brno US hours sit at 376, below the 400 tripwire, with two fitters leaving in November.
- Chain sales_org -> sea_customers -> us_competitor: Hold leaves SEA effort unfunded and flat quotas. SEA buyers shift tenders to the rival with an HCMC service centre, and Tallgrass targets US accounts where the surcharge is the price gap.
- Chain us_customers -> harbor_ridge -> us_competitor: The 12% surcharge and list pricing drive price-protection requests and lapsed discounts. Harbor Ridge keeps list quotes, so price-driven losses rise and Tallgrass wins the gap.
- Chain sales_org -> harbor_ridge: The 1.5x NA accelerator and 60% US bonus push sales toward Harbor Ridge deals, but Harbor Ridge has no price relief to close them.
- Chain operations -> us_customers: Brno hours below tripwire and a fitter gap risk delivery delays. Customers already holding orders then face the 8-week Tallgrass lead time.

*Surprise for next round:* Tallgrass wins one of the four price-protection accounts (Juniper Reach or Brindlemoor) in January 2027 while Harbor Ridge still quotes at list. (plausible because: Harbor Ridge has no price answer, Tallgrass starts outreach in Dec and Jan, and four accounts already asked for price protection.)

*Vireon responds:* Grant price protection to the four open separator accounts, keep the 12% pump surcharge, keep the Brno backfill and the EUR 6M spearhead hold.. Change course if: Tallgrass wins more than the four protected accounts, lost-on-price share stays above 42.9%, or Brno US hours stay below 400 h/week after backfill. Then review the pump surcharge.

### Round 2
- **Harbor Ridge (US distributor)**: From Dec 2026 to Feb 2027, Harbor Ridge keeps quoting US separators at list, presses Vireon in writing to grant price protection to the four open separator accounts, and cuts selling effort on Vireon pump lines by about 10% from month 3, moving that time to non-Vireon pump lines where the 12% surcharge leaves a price gap. (`company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices through Q1 2027 and bids on open Harbor Ridge deals in Dec 2026 to Jan 2027. We lead with our 8-week lead time from the second plant, targeting accounts where Vireon's 12% pump surcharge is the likely gap. (`events_log.csv#2026-05-14-13`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Regional pump makers in Southeast Asia**: Hold SEA prices at par. Keep the Singapore, Jakarta and HCMC sales teams. Over Dec 2026 to Feb 2027, prioritise renewals and service visits with our largest SEA distributors and accounts, and lead next tenders with local service presence and application-engineering references. (`events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`, `spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2025-11-12-10`)
- **Vireon's US customers (water utilities, food processors)**: As US purchasing and operations for water utilities and food processors, we push for written discounts on lapsed-discount service contracts and hold non-urgent US separator orders until Vireon answers on the 12% pump surcharge and service pricing (Dec 2026 to Feb 2027). (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`)
- **Water utilities and food processors in Southeast Asia**: Procurement teams in Singapore, Jakarta and HCMC will shortlist only suppliers with a local service presence. We will ask Vireon for local application-engineering references before any award, and move the next pump tenders toward the regional maker that opened an HCMC service centre, from Dec 2026 to Feb 2027. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold all trade measures unchanged through Q1 2027: keep the 15% US duty on EU process equipment and pumps, keep 0% tariffs on EU-made pumps and separators into Singapore and Vietnam, and issue no new procurement or local-content rule. Re-read the US trade bulletin at the 31-day cadence. (`instruments.csv#tariff-rate`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `events_log.csv#2026-11-04-31`)
- **Vireon's sales organisation (sales director and regional teams)**: Singapore, Jakarta and HCMC reps move selling time into North American deals Harbor Ridge can close in Dec 2026 to Feb 2027, keeping the existing SEA effort at 80 on flat quotas. SEA renewals and service visits continue only for the largest accounts. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi, Brno) reviews the Brno tripwire in December 2026 and backfills the two departing separator fitters from the Brno staffing plan, aiming to restore US separator assembly hours to 400 h/week. Tampere keeps European orders. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `meetings.csv#brno-capacity`, `company_profile.csv#Spearhead market budget 2027`)

*World update:* Hold stands: no 2027 SEA spearhead, EUR 6M unspent, 12% US pump surcharge kept. Four price-protection requests are pending and Harbor Ridge quotes at list. Tallgrass holds list and bids with an 8-week lead time. Brno US hours are 376, below the 400 tripwire, and two fitters leave in November.
- Chain harbor_ridge -> us_competitor -> us_customers: Harbor Ridge keeps list and the 12% surcharge gap stays. Tallgrass bids into that gap on price and lead time. Lapsed-discount accounts and held separator orders then move toward Tallgrass.
- Chain sales_org -> sea_customers -> sea_competitor: Sales shifts SEA selling time to North America under flat quotas. SEA buyers shortlist only local-service suppliers, and the regional rival with HCMC service gains tenders while Vireon lacks references.
- Chain trade_policy -> harbor_ridge -> us_competitor: The 15% duty holds, so the US price gap persists. Harbor Ridge's list-price stance then leaves the surcharge exposed to Tallgrass bids.
- Chain operations -> us_customers: Brno backfill is meant to restore assembly hours. Delays in US separator lead time would reinforce customer holds and Tallgrass's lead-time pitch.

*Surprise for next round:* The remaining Brno separator fitters resign in December, leaving US separator assembly hours well below 400 and delaying open US separator orders. (plausible because: Brno headcount fell to 373 in November with 5 leavers against 2 hires, and the assembly backfill is still pending.)

*Vireon responds:* Stay the course on pricing and spend, and fix Brno by backfilling the separator fitters now.. Change course if: Brno US hours stay below 400 for two more weeks after backfill, or the US price-lost share keeps rising while the tariff end probability holds near 27%.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps quoting US separators at list and does not offer price relief to customers. It deepens its shift of pump selling effort to non-Vireon lines where the 12% surcharge creates a price gap, and it presses Vireon in writing for price protection and a growth-rebate fix. Harbor Ridge states that it will not promise US price relief or future spearhead investment. (`harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds US list prices through Q1 2027 and bids on open Harbor Ridge deals from Dec 2026 to Jan 2027. Sales leads target accounts where Vireon's 12% pump surcharge is the likely price gap, and we lead with our 8-week lead time from the second plant. (`us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: Hold SEA prices at par and keep the Singapore, Jakarta and HCMC teams. Over Dec 2026 to Feb 2027, prioritise renewals and service visits with our largest SEA distributors. Lead the next water-utility tenders with our HCMC service centre and application-engineering references. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: Over Dec 2026 to Feb 2027, we press Vireon in writing for a service discount on lapsed contracts, starting with Rookmere Regional, and hold non-urgent US separator orders until Vireon answers on the 12% pump surcharge and service pricing. From June 2027, we move further separator orders to Tallgrass if no answer comes. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `events_log.csv#2026-11-16-34`)
- **Water utilities and food processors in Southeast Asia**: Procurement teams in Singapore, Jakarta and HCMC shortlist only suppliers with a local service presence from Dec 2026. Vireon must supply local application-engineering references before any award. Next pump tenders go to the regional maker with the HCMC service centre, and Vireon is excluded from those shortlists unless it meets both conditions. (`events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`, `spearhead_budget.csv#Application engineering for local water utilities`, `incentive_plan_2027.csv#Southeast Asia quotas`, `company_profile.csv#Southeast Asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold all trade measures unchanged through Q1 2027: keep the 15% US duty on EU process equipment and pumps, keep 0% tariffs on EU-made pumps and separators into Singapore and Vietnam, and issue no new procurement or local-content rule. Re-read the US trade bulletin at each 31-day cadence. (`events_log.csv#2026-11-04-31`, `instruments.csv#tariff-rate`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `events_log.csv#2026-11-15-33`)
- **Vireon's sales organisation (sales director and regional teams)**: Singapore, Jakarta and HCMC reps move selling time into North American deals that Harbor Ridge can close, Dec 2026 to Feb 2027. SEA effort stays at 80 on flat quotas, with renewals and service visits only for the largest SEA accounts. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Aino Niemi (Brno operations) runs the armed Brno tripwire review in December 2026, backfills the two November fitter departures and any further December resignations from the Brno staffing plan, and sequences open US separator orders against restored hours. Target: 400 h/week, with the backfill complete by month 6. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `meetings.csv#brno-capacity`)

*World update:* Hold stands: no 2027 SEA spearhead, EUR 6M unspent, 12% US pump surcharge kept. Four price-protection requests are pending, Harbor Ridge quotes at list, and Tallgrass bids on an 8-week lead time. Brno US hours are 376, below the 400 tripwire, with fitter departures.
- Chain sales_org -> harbor_ridge -> us_customers: Reps shift to North American deals Harbor Ridge should close, but Harbor Ridge is cutting Vireon pump effort. The shift lands on fewer closable deals while US customers hold separator orders.
- Chain trade_policy -> us_competitor -> us_customers: The unchanged 15% duty keeps the surcharge gap open. Tallgrass bids on surcharge-gap deals, and customers use Tallgrass as the threat to force a price answer.
- Chain sea_customers -> sea_competitor -> sales_org: SEA shortlists exclude Vireon without local service presence, the regional rival wins on HCMC service, and Vireon moves reps to North America. Losses compound with no SEA price or service response.
- Chain operations -> us_customers -> us_competitor: Brno hours below 400 delay separator orders, customers hold orders, and Tallgrass's 8-week lead time wins the held deals. Backfill speed determines how much volume leaks.

*Vireon responds:* Stay the course on pricing and spend. Backfill Brno separator fitters, sequence open US separator orders against restored hours, and keep the spearhead hold.. Change course if: If lost-on-price share stays at or above 42.9% after month 6 while Brno hours remain below 400, reopen the pump surcharge cut in option 2.
