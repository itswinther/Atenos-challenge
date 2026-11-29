# Proven Play debrief: Stage the 2027 spearhead budget: EUR 2.5M to Southeast Asia now, EUR 3.5M held to a February 2027 checkpoint

Run `cmp-staged-s2-typed`: 3 rounds, actor model `anthropic/claude-haiku-5.5`, control model `anthropic/claude-haiku-5.5`, seed 2.

## Findings (ranked by euro impact)

- **F1 [weakness, high, round 1]** Every trigger test for the EUR 3.5M is unmet, and the readings are moving. Tariff-end probability fell from 31% to 27%. The duty threshold is 6% in the move but 5% in the decision's tripwire, so the test is ambiguous before February.  
  Actors: trade_policy. Data: `decisions.csv#spearhead-southeast-asia`, `instruments.csv#tariffs-end-probability`, `us_tariffs_end_probability_daily.csv#monthly`, `LEDGER:tariffs_end_probability_pct`, `LEDGER:instrument_drift`
- **F2 [weakness, high, round 3]** At 15% duty, US margin on open separator orders falls sharply from its 5%-duty level, and the gap is not costed. The four price-protection requests are not yet priced into the margin.  
  Actors: us_customers, harbor_ridge. Data: `company_profile.csv#Harbor Ridge commercial model`, `us_separator_orders_open.csv#US-SEP-2604`, `LEDGER:us_separators_at_5pct`, `LEDGER:us_separators_at_15pct`
- **F3 [opportunity, high, round 1]** Written price protection is the cheapest US lever. Four accounts asked, but Hazelwick and Mistlewick are still open and deferring ship dates. Harbor Ridge makes its 11-deal push and added effort conditional on written protection.  
  Actors: harbor_ridge, us_customers. Data: `events_log.csv#2026-10-22-26`, `us_separator_orders_open.csv#US-SEP-2604`, `us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2609`, `us_pipeline_deals.csv#summary`
- **F4 [interaction, high, round 1]** SEA incentives undercut the default. New SEA hires earn no commission for six months and quotas are flat with no accelerator, so the EUR 1.5M distributor spend lands with no added sales capacity before the checkpoint.  
  Actors: sales_org, sea_customers. Data: `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`
- **F5 [weakness, high, round 1]** US delivery is at risk. Brno runs below the 400-hour tripwire, and backfill reaches only about 394 hours. Juniper (US-SEP-2604, 780 planned hours, ship 2027-01-15) is most exposed, and Kestrelmere and Hollinwick also ship from Brno in Q1 2027.  
  Actors: operations, us_customers. Data: `us_separator_orders_open.csv#US-SEP-2604`, `us_separator_orders_open.csv#US-SEP-2610`, `us_separator_orders_open.csv#US-SEP-2611`, `headcount_monthly.csv#Brno`, `instrument_readings.csv#brno-assembly-hours-4`, `LEDGER:brno`
- **F6 [weakness, medium, round 1]** Stale readings mask the Brno breach. The decision still reads Armed and the instrument still reads holding from an October reading, even though weekly data show the 400-hour tripwire has fired.  
  Actors: operations. Data: `decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `brno_assembly_hours_weekly.csv`, `LEDGER:instrument_drift`
- **F7 [weakness, medium, round 1]** Discount-driven lapses are already visible. Two US service contracts lapsed after asking for a discount, and the renewal rate is weakening. The at-risk base is larger than these two contracts.  
  Actors: us_customers. Data: `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_renewals_quarterly.csv`, `LEDGER:service_renewals`
- **F8 [weakness, medium, round 1]** SEA buyers want a named technician, spares stock, response time and two reference sites. The EUR 2.5M has no line for these; only the application engineering line can produce them, and a competitor has already opened a service centre in Ho Chi Minh City.  
  Actors: sea_customers, sea_competitor. Data: `spearhead_budget.csv#Application engineering for local water utilities`, `events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`
- **F9 [opportunity, medium, round 1]** A named local service commitment and two SEA reference sites before February could reverse the Ho Chi Minh City tender split. This is the cheapest lever Vireon controls before the checkpoint.  
  Actors: sea_customers, sea_competitor. Data: `events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `decisions.csv#spearhead-southeast-asia`
- **F10 [interaction, medium, round 2]** Harbor Ridge's 3% rebate on US growth is paid from the international growth budget that also funds SEA. US volume fell in November, so the draw is likely small but uncertain, and the staging logic is not isolated from US growth.  
  Actors: harbor_ridge, trade_policy, sales_org. Data: `incentive_plan_2027.csv#Distributor rebate`, `harbor_ridge_monthly.csv#last6`
- **F11 [opportunity, medium, round 2]** Tallgrass accounts for the largest share of lost US deals and holds frozen prices through Q1 2027. Protected Harbor Ridge quotes are the only US place Vireon can defend, so the US push should focus there.  
  Actors: us_competitor, harbor_ridge. Data: `us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`

## Decision points

- **Reconcile the duty threshold (5% decision vs 6% move) into one trigger value.** by Before the February 2027 checkpoint, ideally by 2026-12-05, on signal: Conflict between decisions.csv#spearhead-southeast-asia and the move; no trigger can be read until fixed.
- **Grant written price protection to Hazelwick and Mistlewick, or decline it.** by 2026-12-05, before their 2027 ship dates, on signal: Written requests from US-SEP-2608 and US-SEP-2609 buyers; Harbor Ridge effort stays gated until answered.
- **Approve a Brno split or keep single-site assembly, and fund backfill to lift hours toward 400.** by 2026-12-05 load-check readout, on signal: Weekly Brno US hours below 400 and the Tampere capacity check for US-SEP-2604, -2610 and -2611.
- **Add an accelerator or commission for new SEA hires, or keep the flat plan.** by Before any SEA headcount is added, at the February 2027 checkpoint, on signal: Flat quotas and six-month no-commission terms against SEA win-loss by account.
- **Release the EUR 3.5M to the US (Harbor Ridge) or SEA sales expansion, or keep it held.** by End of February 2027 checkpoint, on signal: The three tripwires below, read from current instrument data and not stale October readings.

## Tripwires to watch

| Question | Look at | Holding | Weakened | Not holding | Revisit when |
|---|---|---|---|---|---|
| What tariff does the US charge on EU process equipment (duty trigger for the EUR 3.5M)? | The US trade bulletin (31-day cadence) | Duty at or above the agreed trigger; no release to the US | Duty moving toward the trigger, with the threshold not yet reconciled | Duty below the trigger; release the EUR 3.5M to the US | Threshold is reconciled to one value (5% or 6%) |
| Probability that US tariffs on EU goods end within 12 months | Prediction market price, public (daily) | Below 40 | 40 to 70 | 70 or more | Above 70 (proposal) |
| Share of lost US deals lost on price | US pipeline deals with Harbor Ridge, monthly | At or above the current level; no US release | Falling but not yet below the trigger | Below 25% of lost deals; release the EUR 3.5M to the US | Monthly pipeline close each month to the February checkpoint |
| Brno US assembly hours per week (Brno tripwire) | brno_assembly_hours_weekly.csv (weekly, not the October reading) | 400 or more a week | Below 400 with backfill under way and hours rising | Below 400 with no backfill or a ship-date slip | Any weekly reading below 400, or the 2026-12-05 load check |

## How to strengthen the move

- Grant written price protection to Hazelwick and Mistlewick before 2026-12-05 to reopen the Harbor Ridge push.
- Redirect part of the EUR 0.8M application engineering line to a named technician, spares and response-time offer and two SEA reference sites for Ho Chi Minh City by February.
- Change the SEA incentive plan (commission and accelerator for new hires) before adding SEA headcount, so the EUR 1.5M distributor spend has capacity behind it.
- Fix the stale instrument readings now so the February checkpoint reads current Brno and duty data, not October values.
- Cost the four price-protection requests and the 15% margin gap on open orders before the checkpoint.

## Euros, round by round

Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum to the total change vs the no-move world.

| Stage | 2-year gross margin (EUR) | vs previous | vs no move |
|---|---:|---:|---:|
| No move | 384,560,521 | | |
| The move itself | 384,918,843 | +0.36M | +0.36M |
| After round 1 | 383,391,451 | -1.53M | -1.17M |
| After round 2 | 383,302,128 | -0.09M | -1.26M |
| After round 3 | 382,772,621 | -0.53M | -1.79M |

**Waterfall** (round 0 = the move's own budget):

| Round | Who | Lever | EUR |
|---:|---|---|---:|
| 0 | vireon_move | `sea_spend_eur_m` | +358,322 |
| 1 | harbor_ridge | `hr_effort_index` | +1,799,002 |
| 1 | us_competitor | `us_win_rate_pct` | -951,737 |
| 1 | sea_competitor | `sea_volume_change_pct` | -348,847 |
| 1 | us_customers | `us_service_renewal_rate_pct` | -396,787 |
| 1 | us_customers | `us_volume_change_pct` | -834,213 |
| 1 | sea_customers | `sea_volume_change_pct` | -523,270 |
| 1 | sales_org | `sales_effort_sea_index` | -271,541 |
| 1 | vireon | `us_price_protection_accounts` | +0 |
| 2 | us_competitor | `us_win_rate_pct` | -406,219 |
| 2 | sea_competitor | `sea_volume_change_pct` | -153,682 |
| 2 | us_customers | `us_volume_change_pct` | +414,158 |
| 2 | sea_customers | `sea_volume_change_pct` | +0 |
| 2 | sales_org | `sales_effort_sea_index` | +0 |
| 2 | operations | `brno_us_hours_week` | +56,420 |
| 2 | vireon | `us_price_protection_accounts` | +0 |
| 3 | us_competitor | `us_win_rate_pct` | -353,354 |
| 3 | sea_competitor | `sea_volume_change_pct` | -269,790 |
| 3 | us_customers | `us_volume_change_pct` | +0 |
| 3 | sea_customers | `sea_volume_change_pct` | +67,447 |
| 3 | operations | `brno_us_hours_week` | +26,190 |
| | **Total** | | **-1,787,900** |

By actor: us_competitor -1.71M; us_customers -0.82M; sea_competitor -0.77M; sea_customers -0.46M; sales_org -0.27M; vireon +0.00M; operations +0.08M; vireon_move +0.36M; harbor_ridge +1.80M

Lever effects: 27 valid, 0 invalid (100.0% valid); control tried 0 effect(s) no actor named or larger than named (rejected or capped).

Guards: 0 win-rate/volume double count(s) dropped; 4 effect(s) on a market the move does not touch capped (no fact of the move and no dated event cited); levers held at a data bound at the end: none.

Still earning in month 23 (monthly gross margin when the 24-month sum stops): Nordics EUR 5,891,207; Rest of Europe EUR 8,504,385; United States EUR 1,563,462; Southeast Asia EUR 1,143,916.

Assumptions in the world model (not in the case data; swept in the evidence): `SEA_REV_PER_EUR` = 3, `US_REV_PER_EUR` = 3, `RAMP_MONTHS` = 9, `SPEND_MONTHS` = 12, `HR_EFFORT_ELASTICITY` = 1, `WIP_FINAL_ASSEMBLY` = 0.9, `WIP_IN_ASSEMBLY` = 0.5, `SEA_ELASTICITY_TRANSFER` = 1.

## The play, round by round

### Round 1
- **Harbor Ridge (US distributor)**: Harbor Ridge asks Vireon in December 2026 to grant price protection to the four accounts that requested it, and commits to a 60-day US pipeline push on the eleven open separator deals, with weekly reporting to Vireon. (`harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-16-34`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds its 8-week lead-time offer and freezes US list prices through Q1 2027, skipping the 2% rise it could take. Sales targets Harbor Ridge deals where Vireon is quoting, starting December 2026 and reviewed at the February 2027 checkpoint. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Regional pump makers in Southeast Asia**: Over Dec 2026 to Feb 2027, hold list prices at par in Singapore, Jakarta and Ho Chi Minh City. Offer existing SEA distributors and utility accounts multi-year service bundles and renewal discounts, with Singapore leading and the Jakarta and HCMC teams following. Re-check win-loss by account at the February 2027 checkpoint. (`spearhead_market_comparison.csv#Price position against local competitors`, `events_log.csv#2025-11-12-10`, `events_log.csv#2026-02-01-11`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: Over Dec 2026 to Feb 2027, Hazelwick (MO) and Mistlewick (IL) purchasing press Vireon in writing for price protection on their open separator orders before the planned ship dates. Until it is granted, we hold new US separator and service commitments, and we renew service contracts only at a discount. (`company_profile.csv#Spearhead market budget 2027`, `events_log.csv#2026-11-16-34`, `us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2609`, `us_separator_orders_open.csv#US-SEP-2604`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Over Dec 2026 to Feb 2027, our Singapore, Jakarta and Ho Chi Minh City buying teams will shortlist Vireon only where it can show a local service commitment (named technician, spares stock, response time) and two SEA reference sites. Until then we split new pump tenders, moving part of Ho Chi Minh City volume to the regional maker with a local service centre. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`, `decisions.csv#spearhead-southeast-asia`, `spearhead_budget.csv#Application engineering for local water utilities`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold all US duty rates at 15% and keep SEA duties at 0% under existing agreements through March 2027. No new tariff, trade deal, or procurement rule in the next three months. Publish the next trade bulletin on its 31-day cadence without change. (`tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `instruments.csv#tariff-rate`, `instruments.csv#tariffs-end-probability`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's sales organisation (sales director and regional teams)**: Over the next three months, the sales director shifts selling time from Southeast Asia toward US pursuits through Harbor Ridge, keeps SEA existing-customer coverage, and adds no SEA headcount ahead of the February 2027 checkpoint. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#New-market accelerator`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations reopens the brno-assembly decision before the Juniper ship date. By 2026-12-05, Aino Niemi and Oskari Laine run a Brno hours-to-order load check and a Tampere final-assembly capacity check for US-SEP-2604, US-SEP-2611 and US-SEP-2610. Brno keeps assembling until a split is approved. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `us_separator_orders_open.csv#US-SEP-2611`, `us_separator_orders_open.csv#US-SEP-2610`, `meetings.csv#brno-capacity`)

*World update:* No tripwire fires on current data: duty 15.1% (need below 6%), tariff-end probability 27% (need 70%+), lost-on-price 42.9% (need below 25%). The EUR 3.5M therefore defaults to Southeast Asia. US margin at 15% duty drops from 31.0% to 18.0%, a EUR 620k gap on open orders. Brno's Oct 'holding' reading has already breached its 400-hour tripwire.
- Chain trade_policy -> us_customers -> harbor_ridge -> us_competitor: Trade policy holds 15% duty, so open-order margins fall. US customers withhold orders and renewals, Harbor Ridge asks for price protection, and Tallgrass uses frozen prices and lead time to win contested deals.
- Chain sales_org -> sea_customers -> sea_competitor: Sales bonus weighting pulls effort from SEA. SEA buyers split tenders for lack of local service proof, and the competitor's bundles take the rest, so SEA losses compound.
- Chain us_customers -> operations -> harbor_ridge: Delayed US orders and Brno's sub-400-hour load push operations to reopen Brno. Price protection and the pipeline push then compete for the same order slots.

*Surprise for next round:* Hazelwick (US-SEP-2608) defers its 2027-02-26 ship date and asks for price protection in writing, while Harbor Ridge reports November US volume down 27%, and another Brno fitter leaves. (plausible because: Hazelwick has not asked for protection yet but orders are held without it. Harbor Ridge November volume is already at -27%, and Brno headcount is below 375 with leavers at 5 in November.)

*Vireon responds:* Grant price protection to the four requesting US accounts, keep EUR 2.5M in Southeast Asia, and hold EUR 3.5M to the February 2027 checkpoint. Run the Brno and Tampere load checks by 2026-12-05.. Change course if: At the February 2027 checkpoint, any tripwire fires on current data: duty below 6%, tariff-end probability 70% or more, or lost-on-price share below 25%. Or the Brno check confirms the 400-hour breach is real and Vireon cannot meet US ship dates.

### Round 2
- **Harbor Ridge (US distributor)**: Run the committed 60-day push on the eleven open separator deals with weekly reporting, but only on deals where Vireon holds list and price protection is in writing. Ask Vireon to extend written price protection to Hazelwick and Mistlewick before I put more effort into their pipeline. Keep current selling effort, no added effort. (`harbor_ridge_monthly.csv#last6`, `incentive_plan_2027.csv#Distributor rebate`, `company_profile.csv#Harbor Ridge commercial model`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass keeps its 8-week lead time and frozen US list prices through Q1 2027, and targets Harbor Ridge deals where Vireon is quoting. Sales reviews those pursuits at the February 2027 checkpoint and extends the price freeze only if win rates hold. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `spearhead_market_comparison.csv#Lost deals with price as the reason`, `events_log.csv#2026-03-01-12`)
- **Regional pump makers in Southeast Asia**: Singapore leads over Dec 2026 to Feb 2027 with multi-year service bundles and renewal discounts for existing SEA distributors and utility accounts. Jakarta and HCMC follow. List prices stay at par. HCMC utility accounts that have split tenders get a named-technician, spares and response-time offer, and we line up two reference sites. (`events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`, `spearhead_market_comparison.csv#Price position against local competitors`, `incentive_plan_2027.csv#Southeast Asia quotas`, `events_log.csv#2026-02-01-11`)
- **Vireon's US customers (water utilities, food processors)**: As US water-utility and food-processor buyers, we hold new separator and service commitments until Vireon grants written price protection on all our open orders (US-SEP-2608, US-SEP-2609, US-SEP-2604). We move new pump tenders to Tallgrass for Q1 2027 and renew service contracts only at a discount. Hazelwick and Mistlewick confirm ship dates only after the Brno load check reports on 2026-12-05. (`us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2609`, `us_separator_orders_open.csv#US-SEP-2604`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: Singapore, Jakarta and HCMC buying teams shortlist Vireon only if it shows a local service commitment (named technician, spares stock, response time) and two SEA reference sites. Until then, we keep splitting new pump tenders, moving part of HCMC volume to the regional maker with a local service centre. Review at the February 2027 checkpoint. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold US duties at 15% and SEA duties at 0% under existing agreements through March 2027. Make no new tariff, trade deal, or procurement rule in the next three months. Publish the next trade bulletin on its 31-day cadence without change. (`tariff_schedule.csv#Singapore-6`, `tariff_schedule.csv#Vietnam-7`, `instruments.csv#tariff-rate`, `decisions.csv#spearhead-southeast-asia`, `events_log.csv#2026-11-16-34`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales director shifts selling time from Southeast Asia to US pursuits through Harbor Ridge, pushing the eleven open separator deals in the 60-day pipeline push, and keeps existing SEA customer coverage. No SEA headcount is added before the February 2027 checkpoint. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Distributor rebate`, `events_log.csv#2026-11-16-34`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi, Oskari Laine) runs the Brno hours-to-order load check and Tampere final-assembly check by 2026-12-05 for US-SEP-2604, US-SEP-2611 and US-SEP-2610. Brno keeps assembling until a split is approved. Operations starts Brno fitter backfill now to restore US assembly hours to the 400-hour tripwire. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `meetings.csv#brno-capacity`)

*World update:* No tripwire fires: duty 15.1% (needs below 6%), tariff-end probability 27% (needs 70%+, down from 31%), lost-on-price 42.9% (needs below 25%). The EUR 3.5M defaults to Southeast Asia. Brno US hours (376) are below the 400 tripwire, which has fired in the data. The US margin gap is 31.0% to 18.0%, EUR 620k. Assumption: the move's 6% duty threshold differs from the decision's 5%.
- Chain operations -> us_customers -> sales_org -> harbor_ridge: Brno hours are below 400 and fitters are leaving, so ship dates slip. Hazelwick defers and Mistlewick presses for protection. Buyers hold commitments, and the sales director pushes US deals through Harbor Ridge, which reduces the US pipeline Harbor Ridge can deliver.
- Chain sea_competitor -> sea_customers -> sales_org -> sea_volume: Singapore bundles and renewal discounts start during the staging window. Buyers split tenders while SEA effort is cut, so the EUR 2.5M SEA spend lands on a weakened position.
- Chain us_competitor -> harbor_ridge -> sales_org -> trade_policy: Tallgrass holds prices and lead time, so Vireon loses Harbor Ridge quotes. The sales bonus rewards US Harbor Ridge bookings, so effort moves further to the US. Held duty at 15% keeps the margin gap in place, so the US has no path to a tripwire.

*Surprise for next round:* Mistlewick (US-SEP-2609) defers its 2027-03-12 ship date and asks for written price protection, as Hazelwick did, and moves its next pump tenders to Tallgrass. (plausible because: Mistlewick has asked for protection and has no answer, its order is still scheduled with Brno assembly, and buyers are already holding commitments.)

*Vireon responds:* Grant price protection to Hazelwick and Mistlewick. Keep EUR 2.5M in Southeast Asia and hold EUR 3.5M to the February 2027 checkpoint. Fund Brno backfill to restore hours toward 400.. Change course if: Duty falls below 6% (or 5% per decision), tariff-end probability reaches 70%+, or lost-on-price share falls below 25% at the checkpoint, triggering the US release. Brno hours stay below 400 after backfill, requiring a split.

### Round 3
- **Harbor Ridge (US distributor)**: Harbor Ridge keeps selling effort at its current level (index 110) and runs the 60-day push only on deals where Vireon holds list and price protection is in writing. It adds no effort to Hazelwick or Mistlewick until Vireon extends written protection, and it reports weekly on the eleven open deals. (`harbor_ridge_monthly.csv#last6`, `company_profile.csv#Harbor Ridge commercial model`, `incentive_plan_2027.csv#Distributor rebate`, `events_log.csv#2026-10-22-26`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Tallgrass Pump Works and other US local makers**: Tallgrass holds its 8-week lead time and frozen US list prices through Q1 2027. Sales keeps targeting Harbor Ridge deals where Vireon quotes, takes the Hazelwick and Mistlewick pump tenders for Q1 2027, and reviews at the February 2027 checkpoint, extending the freeze only if win rates hold. (`us_pipeline_deals.csv#summary`, `events_log.csv#2026-05-14-13`, `events_log.csv#2026-03-01-12`, `events_log.csv#2025-07-01-5`, `spearhead_market_comparison.csv#Lost deals with price as the reason`)
- **Regional pump makers in Southeast Asia**: Hold list prices at par in Singapore, Jakarta and HCMC through Feb 2027. Singapore leads multi-year service bundles and renewal discounts for existing SEA distributors and utility accounts, Jakarta and HCMC follow. Offer HCMC split-tender accounts a named-technician, spares and response-time commitment, and line up two SEA reference sites. (`events_log.csv#2026-02-01-11`, `spearhead_market_comparison.csv#Price position against local competitors`, `incentive_plan_2027.csv#Southeast Asia quotas`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's US customers (water utilities, food processors)**: Hold new US separator and service commitments until Vireon grants written price protection on all open orders (US-SEP-2608, US-SEP-2609, US-SEP-2604). Move new US pump tenders to Tallgrass for Q1 2027. Renew service contracts only at a discount. Confirm ship dates only after the 2026-12-05 Brno load check. (`us_separator_orders_open.csv#US-SEP-2608`, `us_separator_orders_open.csv#US-SEP-2609`, `us_separator_orders_open.csv#US-SEP-2604`, `us_service_contract_renewals.csv#SC-US-001-2026-Q4`, `us_service_contract_renewals.csv#SC-US-066-2026-Q3`, `us_service_contract_renewals.csv#SC-US-067-2026-Q3`)
- **Water utilities and food processors in Southeast Asia**: From Feb 2027 (month 6), Singapore, Jakarta and HCMC buying teams keep splitting new pump tenders. We shortlist Vireon only with a named technician, spares stock, a response-time commitment and two SEA reference sites. Volume stays with the regional maker with a local service centre until Vireon shows these. (`events_log.csv#2026-02-01-11`, `company_profile.csv#Southeast Asia`)
- **Trade policy and regulators (US, EU, ASEAN)**: Hold the status quo through March 2027: US duties stay at 15% on EU separators and pumps, SEA duties stay at 0%, and no new tariff, trade deal or procurement rule is issued. The next trade bulletin publishes on its 31-day cadence without change. (`spearhead_market_comparison.csv#Tariff on pumps shipped from Europe`, `instruments.csv#tariff-rate`, `instruments.csv#tariffs-end-probability`, `us_tariffs_end_probability_daily.csv#monthly`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon's sales organisation (sales director and regional teams)**: Sales director keeps the US shift already in place: runs the 60-day Harbor Ridge push on the eleven open separator deals with weekly reviews, pursuing only deals where list and price protection are in writing. SEA teams keep existing-customer coverage and Singapore leads the multi-year service bundles, with no new SEA headcount before the February 2027 checkpoint. (`incentive_plan_2027.csv#Sales leadership bonus`, `incentive_plan_2027.csv#New-market accelerator`, `incentive_plan_2027.csv#Southeast Asia quotas`, `incentive_plan_2027.csv#Southeast Asia new hires`, `incentive_plan_2027.csv#Distributor rebate`, `decisions.csv#spearhead-southeast-asia`)
- **Vireon operations (Tampere engineering, Brno assembly, service)**: Operations (Aino Niemi, Oskari Laine) runs the Brno hours-to-order and Tampere final-assembly checks by 2026-12-05 for US-SEP-2604, US-SEP-2611 and US-SEP-2610, keeps Brno assembling, and funds Brno fitter backfill to lift US assembly hours from 382 toward 400 a week. (`decisions.csv#brno-assembly`, `instrument_readings.csv#brno-assembly-hours-4`, `headcount_monthly.csv#Brno`, `us_separator_orders_open.csv#US-SEP-2604`, `us_separator_orders_open.csv#US-SEP-2611`, `us_separator_orders_open.csv#US-SEP-2610`)

*World update:* No trigger fires: duty 15.1% (needs below 6%), tariff-end probability 27% (needs 70%+), lost-on-price 42.9% (needs below 25%). EUR 3.5M defaults to Southeast Asia. Brno US hours 376 are below the 400 tripwire, which has fired. US margin gap is 31.0% to 18.0%, EUR 620k.
- Chain harbor_ridge -> us_customers -> us_competitor: Harbor Ridge withholds effort on unprotected deals. Hazelwick and Mistlewick defer ship dates and move pump tenders to Tallgrass, which is quoting where Vireon quotes.
- Chain us_customers -> us_competitor -> operations: Customers hold commitments until price protection is written, and Brno hours fall. Ship dates slip, which strengthens Tallgrass's lead-time offer.
- Chain us_customers -> sales_org: Discount-seeking service renewals lapse, while the sales director keeps effort on Harbor Ridge.
- Chain sea_competitor -> sea_customers -> sea_volume: Competitor holds SEA prices at par and offers service bundles. Buyers split tenders to the regional maker until Vireon shows local service and references.
- Chain trade_policy -> us_customers -> us_competitor: Holding 15% duty keeps Vireon priced above local makers, so US customers shift tenders to Tallgrass.
- Chain sales_org -> harbor_ridge -> sea_customers: Incentives tilt effort to the US and freeze SEA headcount. The Harbor Ridge rebate is funded from the international growth budget that the SEA spend also draws on.

*Vireon responds:* Stay the course: hold EUR 3.5M to Feb 2027; keep EUR 2.5M in SEA; fund Brno backfill toward 400 hours; run the 2026-12-05 load checks.. Change course if: Any tripwire fires at the February checkpoint (duty below 6%, tariff-end at 70%+, or lost-on-price below 25%), or Brno stays below 400 hours after backfill.
