# Proven Play debrief: Hold: no spearhead market in 2027, the EUR 6M spearhead budget not spent

Run `cmp-hold-s5-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 5.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** Four US accounts have unanswered written price-protection requests. Harbor Ridge keeps separator effort reduced and US orders wait on the answer, the largest US drag under the hold.  
  Actors: harbor_ridge, us_customers. Data: `events_log.csv#2026-10-22-26`, `harbor_ridge_monthly.csv#last6`
- **F2 [weakness, high, round 2]** Price protection at 15% instead of 5% sharply cuts modelled US separator margin on the open orders. The hold keeps the 12% surcharge, so this exposure stays open.  
  Actors: vireon, us_customers. Data: `us_separator_orders_open.csv`, `LEDGER:us_separators_at_5pct`, `LEDGER:us_separators_at_15pct`
- **F3 [weakness, high, round 2]** Price drives US losses: 40-45% of lost deals cite price. Tallgrass leads contested quotes with a US-made delivery offer and targets the unanswered accounts first.  
  Actors: us_competitor, us_customers. Data: `spearhead_market_comparison.csv#Lost deals with price as the reason`, `LEDGER:lost_on_price_share_pct_monthly`
- **F4 [weakness, high, round 1]** Brno US separator assembly hours sit below the 400 tripwire, yet the decision still reads holding from a stale 410 reading. Overtime and reassigned fitters are the only restore lever before fitters leave.  
  Actors: operations. Data: `decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `LEDGER:brno`
- **F5 [weakness, medium, round 1]** Five US service contracts lapsed after discount requests. Renewals at the surcharge are not being offered on terms customers accept.  
  Actors: us_customers, sales_org. Data: `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `LEDGER:service_renewals`
- **F6 [weakness, medium, round 1]** The hold gives SEA no local application engineering or service contact, so Singapore, Jakarta and HCMC shortlists stay closed to Vireon until the Q1 2027 reviews.  
  Actors: sea_customers, sea_competitor. Data: `events_log.csv#2026-02-01-11`, `spearhead_budget.csv#Application engineering for local water utilities`
- **F7 [interaction, medium, round 1]** The sales bonus weights 60% on US growth through Harbor Ridge, which is throttled, so bookings may not convert. The December-versus-January pipeline review timing is unresolved.  
  Actors: sales_org, harbor_ridge. Data: `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `events_log.csv#2026-11-16-34`
- **F8 [opportunity, medium, round 1]** A written price-protection answer is a low-cost lever needing no spearhead spend. Harbor Ridge earns a 23% commission on list value and its rebate was zero, giving it reason to restore effort.  
  Actors: harbor_ridge, us_customers. Data: `company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`
- **F9 [opportunity, medium, round 2]** Tariff-end probability is about 27% with the duty in the 15% band. Keeping the 12% surcharge lets Vireon wait, but the hold sets no trigger to revisit it if the duty falls.  
  Actors: trade_policy, vireon. Data: `LEDGER:tariffs_end_probability_pct`, `instruments.csv#tariff-rate`, `events_log.csv#2026-11-15-33`

## Decision points

- **Send the written price-protection answer to the four requesting US accounts and restore Harbor Ridge separator effort.** by Mid-December 2026, on signal: Harbor Ridge's written request is still open and effort remains reduced.
- **Keep or revisit the Brno assembly of US separator orders, using the weekly hours series instead of the stale 410 reading.** by Before the November fitter departures take full effect, on signal: US assembly hours below the 400 tripwire for consecutive weeks.
- **Revisit the 12% US pump surcharge.** by The next 31-day US tariff reading, on signal: Duty reading moves into the 10-15% band or below.
- **Decide whether to name local application engineering and a service contact to re-admit Vireon to SEA shortlists.** by Q1 2027 SEA reviews, on signal: SEA shortlists still exclude Vireon and Vireon wins no SEA awards.
- **Confirm the hold on the 2027 spearhead market and the EUR 6M spend, or reopen it.** by End of Q1 2027, on signal: Outcomes of the SEA review and US price-protection and renewal results.

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| What tariff does the US charge on EU process equipment? | The US trade bulletin | below 10 percent | 10 to 15 percent | 15 percent or more | Tariff reaches 10% |
| Are Brno US separator assembly hours at or above the 400 tripwire each week? | brno_assembly_hours_weekly.csv (weekly Brno US assembly hours) | Weekly hours at or above 400 | Below 400 but overtime is restoring hours | Below 400 for consecutive weeks after the fitter departures | Brno assembly hours for US orders fall below 400 a week |
| Has Vireon given Harbor Ridge a written answer to the four price-protection accounts? | events_log.csv#2026-10-22-26 | Written answer sent and Harbor Ridge effort returning | Answer sent but effort still reduced | No written answer by mid-December | No reply by end-January 2027 |
| Is the share of US lost deals citing price rising? | LEDGER:lost_on_price_share_pct_monthly | Share flat or falling | Share rising while Tallgrass leads contested quotes | Share rising for consecutive months with US orders still on hold | Lost-on-price share keeps rising after the price-protection answer |

## How to strengthen the move

- Send Harbor Ridge the written price-protection answer for the four accounts before mid-December. It needs no spearhead spend and is the cheapest route to restoring US effort.
- Replace the stale 410 Brno reading with the weekly series and act on the 400 tripwire now, before the fitters leave.
- Name the 12% surcharge review as a trigger on the tariff-rate reading, so a drop toward 10% prompts a decision in the next cycle.
- Offer lapsed US service customers a renewal option, since five contracts lapsed after discount requests.
- Tie the sales bonus to US conversions, not only Harbor Ridge bookings, and settle the December-versus-January review date.
- Check whether the application-engineering line can fund the SEA local service contact without opening a spearhead market. This needs verification.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 384,560,521 | +0.00M | +0.00M |
| After round 1 | 380,089,582 | -4.47M | -4.47M |
| After round 2 | 379,277,821 | -0.81M | -5.28M |
| After round 3 | 379,216,928 | -0.06M | -5.34M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 1 | harbor_ridge | `hr_effort_index` | -1,930,344 |
| 1 | us_competitor | `us_win_rate_pct` | -996,506 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -345,032 |
| 1 | us_customers | `us_volume_change_pct` | -512,420 |
| 1 | sea_customers | `sea_volume_change_pct` | -692,989 |
| 1 | sales_org | `sales_effort_sea_index` | +0 |
| 1 | operations | `brno_us_hours_week` | +6,351 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | us_competitor | `us_win_rate_pct` | -430,015 |
| 2 | sea_competitor | `sea_volume_change_pct` | -121,984 |
| 2 | us_customers | `us_volume_change_pct` | -259,762 |
| 3 | harbor_ridge | `hr_effort_index` | +0 |
| 3 | us_competitor | `us_win_rate_pct` | +0 |
| 3 | sea_competitor | `sea_volume_change_pct` | -110,060 |
| 3 | sales_org | `us_service_renewal_rate_pct` | +49,167 |
| | **Total** | | **-5,343,593** |

By actor: harbor_ridge -1.93M; us_competitor -1.43M; us_customers -1.12M; sea_customers -0.69M; sea_competitor -0.23M; vireon +0.00M; operations +0.01M; sales_org +0.05M

Lever effects: 20 valid, 0 invalid (100.0% valid); control tried 0 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 2 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: none.

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,406,914; Southeast Asia EUR 966,294.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: By mid-December 2026, Harbor Ridge asks Vireon in writing for price protection for the four accounts that requested it (Juniper Reach Poultry Processing, Brindlemoor Regional Water Utility, Juniper Reach Wastewater Commission, Rushholt Produce Packers). Until Vireon answers, we shift about 10 index points of separator selling effort to competing lines for price-sensitive bids. We keep pump quotes as they are. (`events_log.csv#2026-10-22-26`, `harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Hold Tallgrass list prices through Q1 2027 with no further increase, and have US sales lead every Vireon-contested quote with our 8-week lead time and US-made delivery. Focus outreach on accounts where Vireon's 12% pump surcharge and 15% duty are most likely to decide the deal. (`events_log.csv#2026-05-14-13`, `events_log.csv#2025-07-01-5`, `us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `decisions.csv#spearhead-southeast-asia`)
- **Regional pump makers in Southeast Asia**: Hold list prices at par for Q1 2027 and do not cut. Redirect our Singapore, Jakarta and Ho Chi Minh City sales effort to renewing existing accounts and securing distributor exclusivity. Start within 30 days, reviewed at the end of Q1 2027. (`decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Price position against local competitors`, `spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `events_log.csv#2026-02-01-11`)
- **Vireon's US customers (water utilities, food processors)**: Over Dec 2026 to Feb 2027, US accounts keep expiring service contracts at list rather than renewing at the 12% surcharge. Purchasing writes jointly to Vireon via Harbor Ridge asking for price protection or a discount, and delays new US separator orders until a reply arrives. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `company_profile.csv#Spearhead market budget 2027`)
- **Water utilities and food processors in Southeast Asia**: Starting December 2026, our three SEA procurement teams (Singapore, Jakarta, Ho Chi Minh City) will drop Vireon from new-tender shortlists unless it names local application engineering and a local service contact. We will shortlist the regional pump maker with a Ho Chi Minh City service centre and hold new Vireon awards until Q1 2027 reviews. (`spearhead_budget.csv#Application engineering for local water utilities`, `spearhead_budget.csv#Sales team expansion in Singapore, Jakarta and Ho Chi Minh City`, `events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: No change to US duty rates or SEA trade terms in the next three months. The US duty on EU process equipment and pumps stays at 15%, and SEA stays at the existing 0-5% agreement rates. No new procurement or local-content rule is issued. (`events_log.csv#2026-11-04-31`, `instruments.csv#tariff-rate`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org moves selling time from Southeast Asia to US North America deals via Harbor Ridge from January 2027, prioritising US pipeline reviews and accelerator-eligible bookings. SEA stays on flat quotas with the existing Singapore team, with no extra pursuit. (`incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Distributor rebate`, `company_profile.csv#Spearhead market budget 2027`, `events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi, Brno) raises Brno assembly hours for US separator orders by 30 hours a week from December 2026, using overtime and reassigned fitters, to get back above the 400-hour tripwire before the two fitters leave in November. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `meetings.csv#brno-capacity`)

*World update:* Vireon holds the EUR 6M spearhead and keeps US pricing and Brno plans. Price protection for four US accounts stays unanswered, so Harbor Ridge throttles separator effort. SEA customers drop Vireon from shortlists, and sales time shifts from SEA to US from January 2027. US renewals lapse at list, and Brno hours are restored by overtime.
- Chain events_log.csv#2026-10-22-26 -> harbor_ridge -> us_customers -> us_volume: Unanswered price-protection requests lead Harbor Ridge to cut separator effort; customers defer orders until Vireon replies, compounding the volume drop.
- Chain spearhead-southeast-asia hold -> sea_customers -> sea_competitor -> sales_org: No local engineering or service funding drops Vireon from SEA tenders; the regional rival gains share, and sales moves effort out of SEA, amplifying the loss.
- Chain incentive_plan_2027.csv#Sales leadership bonus -> sales_org -> harbor_ridge: The 60% US-weighted bonus pushes sales toward US deals via Harbor Ridge, which is simultaneously withholding separator effort. The two actions conflict.
- Chain us_competitor -> us_win_rate -> us_customers -> service renewals: Tallgrass holds list price and 8-week lead time while the 12% surcharge stays; lapsed contracts and lower win rates reinforce each other.

*Surprise for next round:* US trade bulletin reports tariff-end talks and the duty reading drops toward the 10-15% band. (plausible because: Tariff-end probability sits at 27% and the duty is 15.1%; the tariff instrument reads every 31 days and the revisit trigger is 10%.)

*Vireon responds:* Grant price protection to the four requesting US accounts before mid-December; keep the 12% pump surcharge, separator list prices, and the Brno plan.. Change course if: Change course if the duty reading reaches the 10-15% band (tariffs end) or Brno hours fall below 400 again for the next full week; then revisit the pump surcharge (option 3).

### Round 2
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps separator selling effort 10 index points below normal (hr_effort_index 90) and stops pushing Vireon separators on price-sensitive bids. It formally tells Vireon that effort returns only after the four requested price-protection accounts get a written answer. Pump quotes stay as they are, and effort goes to Tallgrass and other local lines. (`harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `company_profile.csv#Harbor Ridge commercial model`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Dec 2026 to Feb 2027: Tallgrass sales leads every Vireon-contested US quote with our 8-week, US-made delivery offer. Outreach starts with the four price-protection accounts and US buyers delaying Vireon orders. Pump list prices stay held, with no further increase. (`us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-05-14-13`, `events_log.csv#2025-07-01-5`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: Hold SEA list prices at par through Q1 2027. Within 30 days, Singapore, Jakarta and HCMC teams renew existing accounts, secure distributor exclusivity, and pitch local application engineering and our HCMC service centre into water and food-processor tenders Vireon has dropped. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: US purchasing and operations hold new Vireon separator orders via Harbor Ridge until Vireon answers the joint price-protection letter, and defer orders further until the tariff-end talks settle the duty. Service contracts keep lapsing at list. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `company_profile.csv#Spearhead market budget 2027`, `events_log.csv#2026-11-16-34`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Jakarta and Ho Chi Minh City procurement teams drop Vireon from new-tender shortlists from December 2026 unless it names local application engineering and a local service contact. We shortlist the regional pump maker with a Ho Chi Minh City service centre and hold new Vireon awards until the Q1 2027 reviews. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `incentive_plan_2027.csv#Southeast Asia quotas`, `spearhead_budget.csv#Application engineering for local water utilities`)
- **Trade policy and regulators (US, EU, ASEAN)**: Trade policy holds: no change to US duty rates (15% on EU process equipment and pumps) or SEA trade terms in the next three months, and no new procurement or local-content rule is issued. Tariff-end talks are not formally announced or timed. (`tariff-rate`, `events_log.csv#2026-11-04-31`, `events_log.csv#2026-11-15-33`, `decisions.csv#spearhead-southeast-asia`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org pulls US pipeline reviews forward from January to December 2026. Each Harbor Ridge pipeline review covers the four price-protection accounts and lapsed US service renewals. SEA stays at its current reduced effort (index -10) on flat quotas, with no added SEA pursuit. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Distributor rebate`, `events_log.csv#2026-11-16-34`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi, Brno) keeps the current +30 hours/week overtime and reassigned-fitter plan for US separator orders, reports Brno US assembly hours weekly from December, and holds the plan through the November fitter departures. No new lever change. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `meetings.csv#brno-capacity`)

*World update:* Vireon holds the EUR 6M spearhead and US pricing and Brno plans. Price protection for four US accounts is unanswered, so Harbor Ridge keeps separator effort at 90. SEA tenders drop Vireon. Brno US hours are 376, below the 400 tripwire, with two fitters leaving.
- Chain vireon -> harbor_ridge -> us_customers -> us_competitor: Unanswered price-protection letter keeps Harbor Ridge separator effort throttled. US buyers hold new orders, and Tallgrass leads contested quotes on 8-week delivery, compounding the volume and win-rate losses.
- Chain vireon -> sea_customers -> sea_competitor: No SEA spend and flat quotas leave the local service gap open. Procurement drops Vireon from shortlists, and the HCMC competitor takes awards before the Q1 2027 review.
- Chain us_customers -> us_competitor -> harbor_ridge: Lapsing service contracts and deferred separator orders feed Tallgrass outreach on price-protection accounts, while Harbor Ridge pipeline losses cut its commission base.
- Chain sales_org -> harbor_ridge -> us_customers: Pulling US pipeline reviews forward concentrates selling time on the throttled accounts, while Harbor Ridge effort stays cut until the written reply arrives.

*Surprise for next round:* Brno US separator assembly hours fall below 400 for a fourth consecutive week after the November fitter departures, and US separator orders start waiting for assembly slots. (plausible because: Latest reading is 376 with three of last four weeks below 400, the two fitters leave in November, and the recorded 410 is stale.)

*Vireon responds:* Answer the four price-protection accounts in writing now. Keep the 12% pump surcharge, list prices, and the Brno plan. No spearhead spend in 2027.. Change course if: If Harbor Ridge effort is not back near normal within 60 days of the written answer, or lost-on-price share stays above 40%, move to option 2.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge holds US separator selling effort at index 90 through the next three months and keeps steering price-sensitive bids to Tallgrass. It will restore effort only after Vireon gives a written answer to the four price-protection accounts and a service-renewal plan. It presses for pump quotes and the growth rebate to stay intact. (`company_profile.csv#Harbor Ridge commercial model`, `harbor_ridge_monthly.csv#last6`, `events_log.csv#2026-10-22-26`, `incentive_plan_2027.csv#Distributor rebate`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass keeps list prices held and sales leads every Vireon-contested US quote with its 8-week, US-made offer from Dec 2026 to Feb 2027. Outreach goes first to the four price-protection accounts and to US buyers delaying Vireon orders. No further list increase. (`us_pipeline_deals.csv#summary`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-05-14-13`)
- **Regional pump makers in Southeast Asia**: Singapore, Jakarta and HCMC teams pitch local application engineering and the HCMC service centre into water and food-processor tenders Vireon has dropped, and renew existing SEA accounts. Hold list prices at par through Q1 2027. (`events_log.csv#2026-02-01-11`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Price position against local competitors`)
- **Vireon's US customers (water utilities, food processors)**: US purchasing and operations keep the joint price-protection letter live through Harbor Ridge and press for a written answer by mid-December. New US separator orders stay on hold, and lapsed service contracts are not renewed at list. If no reply arrives by end-January, we defer further orders and seek discounts. (`us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-036-2026-Q1`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-073-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Jakarta and HCMC procurement teams keep Vireon off new-tender shortlists from December 2026. They shortlist the regional pump maker with the HCMC service centre and hold new Vireon awards until the Q1 2027 reviews. Vireon is reinstated only if it names local application engineering and a local service contact. (`events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`, `incentive_plan_2027.csv#Southeast Asia quotas`, `spearhead_budget.csv#Application engineering for local water utilities`, `events_log.csv#2026-02-01-11`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold: keep US duty on EU process equipment and pumps at 15%, keep SEA trade terms at 0-5%, issue no new procurement or local-content rule, and do not formally announce or time tariff-end talks over the next three months. (`events_log.csv#2026-11-04-31`, `tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `instruments.csv#tariff-rate`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales org keeps SEA on flat quotas at current reduced effort (index 90) with no added pursuit. Singapore, Jakarta and HCMC teams keep renewals and distributor exclusivity only. Selling time goes to Harbor Ridge pipeline reviews from December 2026, covering the four price-protection accounts and lapsed US service renewals. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations keeps the +30 hours/week Brno overtime and reassigned-fitter plan in place, reports Brno US assembly hours weekly from December, and convenes the Brno capacity review now (Aino Niemi, Oskari Laine) to decide whether to revisit the Brno US-assembly decision before the two November fitter departures take full effect. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `events_log.csv#2026-09-25-21`, `meetings.csv#brno-capacity`)

*World update:* Hold keeps the EUR 6M unspent, the 12% US surcharge and the Brno plan. Harbor Ridge stays at effort 90 with no price-protection answer. Tallgrass leads contested US quotes. SEA shortlists stay closed to Vireon. Brno US hours are 376, under the 400 tripwire. Five US renewals have lapsed.
- Chain us_customers -> harbor_ridge -> us_competitor: Unanswered price protection keeps Harbor Ridge separator effort at 90 and US orders on hold. Tallgrass then leads contested quotes with 8-week US-made delivery, so buyers move and Vireon's US win rate falls.
- Chain trade_policy -> us_customers -> us_competitor: The 15% duty holds, so the 12% surcharge stays needed. Price drives a large share of lost US deals, and Tallgrass targets buyers who are delaying orders.
- Chain sea_customers -> sea_competitor -> sales_org: SEA tenders drop Vireon. The regional maker wins with its HCMC service centre. The hold adds no local engineering spend, so Vireon cannot re-enter shortlists.
- Chain sales_org -> harbor_ridge -> us_customers: The sales bonus is 60% on US bookings through Harbor Ridge, so pipeline reviews target lapsed renewals. The throttled channel limits how many renewals this recovers.
- Chain us_customers -> operations: US separator orders queue for Brno assembly slots while hours sit at 376. The tripwire is armed, and the hold keeps the plan unchanged.

*Vireon responds:* Stay the course: hold the EUR 6M, keep the 12% pump surcharge, list prices, and Brno plan; answer the four price-protection accounts in writing; restore Harbor Ridge effort.. Change course if: No written answer to the four accounts by end-January, Brno US hours stay below 400 for another month, or tariff-end talks are formally timed.
