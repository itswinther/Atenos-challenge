"use strict";
/* Counterplay UI. Spec: docs/parallax/brief.md. Server contract: web/contract.md.
   No libraries, no external requests. ?fixture=1 runs against FIXTURE (recorded split game) without the server. */
(() => {
const Q = new URLSearchParams(location.search);
const FX = Q.get("fixture") === "1";
const FIXTURE = {"config":{"moves":[{"id":"sea-all-in","title":"All-in on Southeast Asia: put the whole EUR 6M spearhead budget into Southeast Asia","text":""},{"id":"split","title":"Split the 2027 spearhead budget: EUR 3.5M Southeast Asia, EUR 2.5M defending the US","text":""},{"id":"us-all-in","title":"All-in on the US: put the whole EUR 6M spearhead budget into defending the US","text":""},{"id":"staged","title":"Staged: EUR 3M to Southeast Asia now, EUR 3M to the US at a checkpoint","text":""},{"id":"hold","title":"Hold: no move, keep the budget unspent","text":""}],"max_text":300,"per_ip_hour":3,"total_rounds":3,"replay":{"move":"split","seed":1,"picks":[2,1,1]},"cap_usd":2.0,"spent_usd":0.0,"api":"fixture","offline":false,"cap_reached":false,"running":0,"queued":0},"decide":{"headline":{"best_move":"split","best_title":"Split the budget","best_mean_eur":2797949.72,"best_n_positive":7,"n":8,"proposal_move":"sea-all-in","proposal_title":"All-in on Southeast Asia (the proposal)","proposal_mean_eur":-1308499.22,"proposal_n_positive":3},"moves":[{"id":"split","title":"Split the budget","short_title":"Split the budget","per_play_eur":[8454637.58,3065153.49,3632384.51,-2834777.49,3540420.66,2120948.17,1558142.91,2846687.96],"mean_eur":2797949.72,"n_positive":7,"n":8},{"id":"staged","title":"SEA now, US at checkpoint","short_title":"SEA now, US at checkpoint","per_play_eur":[-1102722.61,4244308.03,-332164.97,-564681.39,-71417.84,2129151.54,283696.73,331816.56],"mean_eur":614748.26,"n_positive":4,"n":8},{"id":"sea-all-in-defend","title":"All-in on SEA, then defend the US","short_title":"All-in on SEA, then defend the US","per_play_eur":[4438639.79,-132573.48,-720875.27,-4762031.29,778990.56,606547.5,-102583.96,1361311.92],"mean_eur":183428.22,"n_positive":4,"n":8},{"id":"sea-all-in","title":"All-in on Southeast Asia (the proposal)","short_title":"All-in on Southeast Asia (the proposal)","per_play_eur":[230019.65,1732185.22,-2717431.21,-3275628.27,-2289160.48,1901968.21,-3956506.92,-2093439.99],"mean_eur":-1308499.22,"n_positive":3,"n":8},{"id":"us-all-in","title":"All-in on the US","short_title":"All-in on the US","per_play_eur":[-4380382.03,73484.94,-579991.35,-3708302.54,-6301454.59,-1888168.33,-586706.25,-1164170.83],"mean_eur":-2316961.37,"n_positive":1,"n":8}],"plan_sentence":"Fixture: split the budget (EUR 3.5M SEA / 2.5M US), add price protection for the four asking US accounts.","trigger":"If US service renewals fall below 80% by month 6, move the unspent budget to Southeast Asia.","signals":[{"name":"US service renewal rate","file":"us_service_contract_renewals.csv"},{"name":"Brno US separator hours","file":"brno_assembly_hours_weekly.csv"},{"name":"US tariff end probability","file":"us_tariffs_end_probability_daily.csv"}],"recorded_date":"28 November 2026","sources":{}},"actors":[{"id":"harbor_ridge","name":"Harbor Ridge (US distributor)"},{"id":"us_competitor","name":"Tallgrass Pump Works and other US local makers"},{"id":"sea_competitor","name":"Regional pump makers in Southeast Asia"},{"id":"us_customers","name":"Vireon's US customers (water utilities, food processors)"},{"id":"sea_customers","name":"Water utilities and food processors in Southeast Asia"},{"id":"trade_policy","name":"Trade policy and regulators (US, EU, ASEAN)"},{"id":"sales_org","name":"Vireon's sales organisation (sales director and regional teams)"},{"id":"operations","name":"Vireon operations (Tampere engineering, Brno assembly, service)"}],"rounds":[{"round":1,"reactions":[{"actor_id":"harbor_ridge","actor_name":"Harbor Ridge (US distributor)","side":"outside: partner","reaction":"Over Dec 2026 to Feb 2027, Harbor Ridge puts a dedicated US push behind the four at-risk separator accounts, joint-quoting with Vireon on price-lost deals, and conditions our effort on Vireon committing the US EUR 2.5M to price-protection and service-renewal support.","cites":["events_log.csv#2026-10-22-26","harbor_ridge_monthly.csv#last6","spearhead_market_comparison.csv#Lost deals with price as the reason","company_profile.csv#Harbor Ridge commercial model","incentive_plan_2027.csv#Distributor rebate"],"why":"Harbor Ridge's commission is on list value, so keeping list price on the four accounts protects my income. US volume growth was negative in five of six recent months, and 40-45% of lost deals cite price.","early_signal":"Monthly Harbor Ridge US volume growth versus yoy and the share of pipeline lost on price in Jan-Feb 2027, plus whether the four price-protection accounts sign.","lever_effects":[{"lever":"hr_effort_index","lever_label":"Harbor Ridge selling effort","change":15.0}]},{"actor_id":"us_competitor","actor_name":"Tallgrass Pump Works and other US local makers","side":"outside: competitor","reaction":"Hold US list prices through Q1 2027 with no further raise. Within 30 days, quote 8-week lead times on every open US bid where Harbor Ridge is competing, and have our sales lead call the four open separator customers to present lead-time and service terms.","cites":["events_log.csv#2026-05-14-13","events_log.csv#2026-03-01-12","us_pipeline_deals.csv#summary","decisions.csv#spearhead-southeast-asia"],"why":"Vireon's US spend is aimed at price and lead-time losses, which are where our second plant and 8-week lead time are strongest. Holding list prices avoids giving Vireon a price gap to exploit.","early_signal":"Harbor Ridge quotes where Vireon offers price protection, and any Harbor Ridge loss notes citing lead time or Tallgrass.","lever_effects":[{"lever":"us_win_rate_pct","lever_label":"US win rate on deals","change":-2.0}]},{"actor_id":"sea_competitor","actor_name":"Regional pump makers in Southeast Asia","side":"outside: competitor","reaction":"Within 30 days, cut our Southeast Asia list prices about 3% on dosing and process pumps in Singapore, Jakarta and Ho Chi Minh City, and push distributors to match with rebates on existing accounts. Pair it with a service-centre visit plan for HCMC accounts.","cites":["spearhead_market_comparison.csv#Price position against local competitors","dosing_pump_market_annual.csv#2024-0","events_log.csv#2026-02-01-11","decisions.csv#spearhead-southeast-asia"],"why":"Vireon's SEA price is already at par with local rivals, so a small local cut widens its price gap and makes its new-market spend less effective. Vireon's SEA share was only 2.9% in 2024, so we can defend share before its sales expansion ramps.","early_signal":"Vireon hiring or distributor quotes in Singapore, Jakarta or HCMC that undercut our list, or customers asking us to match Vireon's price in the first quarter of 2027.","lever_effects":[{"lever":"sea_price_vs_local","lever_label":"Southeast Asia price versus local makers","change":3.0}]},{"actor_id":"us_customers","actor_name":"Vireon's US customers (water utilities, food processors)","side":"outside: customers","reaction":"Within three months (Dec 2026 to Feb 2027), we tell Harbor Ridge we renew US service contracts only with a discount, and we hold Hazelwick (US-SEP-2608) and other unplaced US separator orders until price protection is confirmed in writing.","cites":["us_service_contract_renewals.csv#SC-US-001-2026-Q4","us_service_contract_renewals.csv#SC-US-036-2026-Q1","us_separator_orders_open.csv#US-SEP-2608","us_separator_orders_open.csv#US-SEP-2603"],"why":"Five of seven lapsed US contracts had requested discounts, and our open separator orders carry thin margins at 15% duty. Price protection and discounts are our main leverage.","early_signal":"Renewal requests returned with discount conditions, and Hazelwick or other buyers asking to move ship dates.","lever_effects":[{"lever":"us_service_renewal_rate_pct","lever_label":"US service renewals","change":-4.0},{"lever":"us_volume_change_pct","lever_label":"US volume","change":-5.0}]},{"actor_id":"sea_customers","actor_name":"Water utilities and food processors in Southeast Asia","side":"outside: customers","reaction":"Buyers in Singapore, Indonesia and Vietnam hold their 2027 Vireon pump and separator orders for a local service test. We shortlist the regional pump maker with a Ho Chi Minh City service centre alongside Vireon, and ask Vireon to name local service staff and references per country before we commit. Hold runs Dec 2026 to Feb 2027.","cites":["events_log.csv#2026-02-01-11","spearhead_budget.csv#Application engineering for local water utilities","company_profile.csv#Southeast Asia","spearhead_market_comparison.csv#Market growth for dosing pumps"],"why":"Vireon's SEA share of the budget now sits in sales and distributor build-out, while the one visible local rival already has a service centre in Vietnam. We will not commit volume until local service coverage is proven.","early_signal":"Vireon RFQ responses slow, or Vireon asks for extended lead times and fails to name local service staff or references in Singapore, Jakarta or Ho Chi Minh City by January.","lever_effects":[{"lever":"sea_volume_change_pct","lever_label":"Southeast Asia volume","change":-4.0}]},{"actor_id":"trade_policy","actor_name":"Trade policy and regulators (US, EU, ASEAN)","side":"outside: legislation","reaction":"Hold US duties at 15% on EU process equipment and pumps through Q1 2027. No new US tariff or deal announcement. Re-check the US trade bulletin at each 31-day cadence.","cites":["decisions.csv#spearhead-southeast-asia","instruments.csv#tariff-rate","spearhead_market_comparison.csv#Tariff on pumps shipped from Europe","tariff_schedule.csv#Singapore-6","tariff_schedule.csv#Vietnam-7","us_tariffs_end_probability_daily.csv#monthly"],"why":"Vireon's split budget does not change US duty policy. Holding avoids a premature signal while the tripwire remains armed at 15.1%.","early_signal":"Trade bulletin showing the US duty on EU pumps or separators moving below 15%, or the tariff-rate instrument reaching 10%.","lever_effects":[]},{"actor_id":"sales_org","actor_name":"Vireon's sales organisation (sales director and regional teams)","side":"inside: sales","reaction":"Within three months (Dec 2026 to Feb 2027), the regional sales teams shift selling time toward US deals: we run joint pursuits with Harbor Ridge on price-threatened separator bids and contact the four open customers. SEA stays staffed at current levels, with no new SEA hiring push in Q1.","cites":["incentive_plan_2027.csv#Sales leadership bonus","incentive_plan_2027.csv#Southeast Asia quotas","incentive_plan_2027.csv#New-market accelerator","company_profile.csv#Spearhead market budget 2027","decisions.csv#spearhead-southeast-asia"],"why":"My bonus is weighted 60% on US bookings growth through Harbor Ridge, and the SEA quotas carry standard commission with no accelerator. The US-favouring split is the one that pays me.","early_signal":"Win rate on US deals flagged as price-lost, and the count of joint Harbor Ridge pursuits in Q1 2027.","lever_effects":[{"lever":"us_win_rate_pct","lever_label":"US win rate on deals","change":3.0},{"lever":"us_service_renewal_rate_pct","lever_label":"US service renewals","change":2.0},{"lever":"sales_effort_sea_index","lever_label":"Southeast Asia sales effort","change":-10.0}]},{"actor_id":"operations","actor_name":"Vireon operations (Tampere engineering, Brno assembly, service)","side":"inside: operations","reaction":"Operations will (1) treat the Brno tripwire as crossed and formally revisit decision brno-assembly before 2026-12-07; (2) restore US separator assembly hours to at least 400/week by December through overtime and cross-training of remaining fitters; (3) prepare a Tampere fallback for US-SEP-2604 if hours stay under 400 into January.","cites":["decisions.csv#brno-assembly","brno_assembly_hours_weekly.csv#since-2026-09","assumptions.csv#brno-hours","headcount_monthly.csv#Brno","us_separator_orders_open.csv#US-SEP-2604","instrument_readings.csv#brno-assembly-hours-4"],"why":"Weekly Brno hours have been under the 400 tripwire since 2026-11-09, and the load-bearing assumption no longer holds. Juniper Reach needs 780 hours before its 2027-01-15 ship date, and Brno is losing fitters.","early_signal":"Weekly Brno US assembly hours (below 400 for two weeks now) and fitter headcount after the November departures.","lever_effects":[{"lever":"brno_us_hours_week","lever_label":"Brno hours on US orders","change":28.0}]}],"world_update":"Vireon's split budget (EUR 3.5M SEA, EUR 2.5M US defence) meets a US base that is shrinking and a Brno plant below its 400-hour tripwire. Harbor Ridge conditions its effort on the US commitment, while SEA customers and a local rival act within 30 days. Brno hours (376) and fitter attrition limit how far the US defence can deliver.","hold_round_eur":-3733939.15,"hold_source":"eng-hold-s1","surprise":"A US-EU tariff deal is announced that cuts the duty on EU pumps and separators to 10%, moving the tariff instrument out of the 15% zone.","surprise_detail":{"event":"A US-EU tariff deal is announced that cuts the duty on EU pumps and separators to 10%, moving the tariff instrument out of the 15% zone.","plausible_because":"Tariff-end probability sits at 27% and the instrument reads 15.1% against a holding threshold below 10%, so a bulletin move would reshape the US margin case.","cites":["us_tariffs_end_probability_daily.csv#monthly","instruments.csv#tariff-rate","decisions.csv#spearhead-southeast-asia"]},"chains":[{"steps":["harbor_ridge","us_customers","sales_org"],"description":"Harbor Ridge's price-protection condition is met by the EUR 2.5M, but US customers still tie renewals and holds to discounts. Sales effort shifts toward US renewals at list, a partial offset that cannot fully close the gap.","cites":["events_log.csv#2026-10-22-26","us_service_contract_renewals.csv#SC-US-001-2026-Q4","incentive_plan_2027.csv#Sales leadership bonus"]},{"steps":["operations","us_customers","us_competitor"],"description":"Brno hours below 400 threaten the 2027-01-15 ship date on US-SEP-2604, while US customers hold orders and Tallgrass offers 8-week lead times. Delivery slippage gives rivals an opening on lead time and volume.","cites":["assumptions.csv#brno-hours","us_separator_orders_open.csv#US-SEP-2604","events_log.csv#2026-05-14-13"]},{"steps":["sea_competitor","sea_customers","sales_org"],"description":"The local SEA price cut and customer service-test holds compound with Vireon's shift of selling time to the US and flat SEA staffing. SEA volume is squeezed from three sides at once.","cites":["spearhead_market_comparison.csv#Price position against local competitors","events_log.csv#2026-02-01-11","incentive_plan_2027.csv#Southeast Asia quotas"]},{"steps":["trade_policy","us_competitor","harbor_ridge"],"description":"Holding 15% US duty keeps Vireon priced above local rivals, so price-driven losses continue. Harbor Ridge's joint pricing must absorb that gap.","cites":["instruments.csv#tariff-rate","spearhead_market_comparison.csv#Tariff on pumps shipped from Europe"]}],"round_waterfall":[{"actor_id":"vireon_move","lever":"sea_spend_eur_m","lever_label":"Spend in Southeast Asia","eur":501650.32},{"actor_id":"vireon_move","lever":"us_spend_eur_m","lever_label":"Spend in the US","eur":-1382653.97},{"actor_id":"harbor_ridge","lever":"hr_effort_index","lever_label":"Harbor Ridge selling effort","eur":1898912.28},{"actor_id":"us_competitor","lever":"us_win_rate_pct","lever_label":"US win rate on deals","eur":-936443.7},{"actor_id":"sea_competitor","lever":"sea_price_vs_local","lever_label":"Southeast Asia price versus local makers","eur":-471830.92},{"actor_id":"us_customers","lever":"us_service_renewal_rate_pct","lever_label":"US service renewals","eur":-345031.88},{"actor_id":"us_customers","lever":"us_volume_change_pct","lever_label":"US volume","eur":-576672.7},{"actor_id":"sea_customers","lever":"sea_volume_change_pct","lever_label":"Southeast Asia volume","eur":-348106.4},{"actor_id":"sales_org","lever":"us_win_rate_pct","lever_label":"US win rate on deals","eur":918689.21},{"actor_id":"sales_org","lever":"us_service_renewal_rate_pct","lever_label":"US service renewals","eur":79357.33},{"actor_id":"sales_org","lever":"sales_effort_sea_index","lever_label":"Southeast Asia sales effort","eur":-382179.22},{"actor_id":"operations","lever":"brno_us_hours_week","lever_label":"Brno hours on US orders","eur":194869.53}],"euro_vs_hold":2884499.02,"options":[{"response":"Stay the course: keep the EUR 3.5M SEA / EUR 2.5M US split and current US list prices, with no new price protection.","pros":"No new margin concession. Keeps the 31% margin level on the open US separator orders at 5% pricing.","cons":"Four open separator customers asked for price protection, and 42.9% of lost US deals cite price. Brno hours remain below 400."},{"response":"Targeted price protection for the four open US separator accounts, keeping list price, with the spend split unchanged.","pros":"Addresses the four requests directly and protects the orders most exposed to the price-loss trend.","cons":"Concession costs margin: 5% pricing gives 1.48M margin versus 0.86M at 15% on the same 11 orders. Benefit depends on Brno output."},{"response":"Move EUR 1.0M of the spearhead budget from US defence to Southeast Asia.","pros":"Puts money where SEA buyers are holding 2027 orders and a local rival is active. Less US spend that Brno hours may not deliver.","cons":"Gives up US defence the Harbor Ridge push is conditioned on. US base is already shrinking on renewals and price."}],"surprise_info":{"cites":["us_tariffs_end_probability_daily.csv#monthly","instruments.csv#tariff-rate","decisions.csv#spearhead-southeast-asia"],"why":"Tariff-end probability sits at 27% and the instrument reads 15.1% against a holding threshold below 10%, so a bulletin move would reshape the US margin case."}},{"round":2,"reactions":[{"actor_id":"harbor_ridge","actor_name":"Harbor Ridge (US distributor)","side":"outside: partner","reaction":"Harbor Ridge accepts the US EUR 2.5M defence and runs a dedicated push on the four at-risk separator accounts from Dec 2026 to Feb 2027, with joint quoting on price-lost deals. Our effort is conditional on written price protection for those four accounts.","cites":["spearhead_market_comparison.csv#Lost deals with price as the reason","company_profile.csv#Harbor Ridge commercial model","events_log.csv#2026-10-22-26","harbor_ridge_monthly.csv#last6","incentive_plan_2027.csv#Distributor rebate"],"why":"Price-lost deals are 40-45% of US losses, and our commission is 23% of list value, so keeping list price and winning deals protects our income. Recent volume is falling, so we need the push. The 10% EU duty cut improves our price position.","early_signal":"Harbor Ridge monthly US volume growth (yoy) and win rate on jointly quoted separator bids, plus written confirmation of price protection for the four accounts.","lever_effects":[{"lever":"hr_effort_index","lever_label":"Harbor Ridge selling effort","change":20.0},{"lever":"us_win_rate_pct","lever_label":"US win rate on deals","change":3.0}]},{"actor_id":"us_competitor","actor_name":"Tallgrass Pump Works and other US local makers","side":"outside: competitor","reaction":"Tallgrass holds US list prices through Q1 2027 with no raise. From March 2027, every open US bid where Harbor Ridge competes gets an 8-week lead-time quote. Our sales lead calls the four open separator customers to present lead-time and service terms, and we target the same accounts Vireon is protecting on price.","cites":["us_pipeline_deals.csv#summary","events_log.csv#2026-05-14-13","events_log.csv#2026-03-01-12","spearhead_market_comparison.csv#Lost deals with price as the reason"],"why":"Lead time and price drove most lost deals in the joint pipeline, and our second plant already supports 8-week delivery. Holding list price keeps our price position while Vireon's split budget defends the US base.","early_signal":"Win/loss outcomes on the four separator accounts and Harbor Ridge joint bids in Q1 2027, plus any Vireon price-protection notices to those accounts.","lever_effects":[{"lever":"us_win_rate_pct","lever_label":"US win rate on deals","change":-3.0}]},{"actor_id":"sea_competitor","actor_name":"Regional pump makers in Southeast Asia","side":"outside: competitor","reaction":"Hold the ~3% Singapore/Jakarta/HCMC list cut from month 0 and do not add rebates beyond existing accounts. Within 30 days, our HCMC service centre team meets Vireon-shortlisted buyers in Singapore, Indonesia and Vietnam with named local service staff and references, and targets Vireon's 2027 holds.","cites":["events_log.csv#2026-02-01-11","spearhead_market_comparison.csv#Price position against local competitors","dosing_pump_market_annual.csv#2024-0"],"why":"Our local service presence and price position at par are our defence; Vireon's SEA spend is pitched at the same buyers, and its SEA sales effort is held flat.","early_signal":"Vireon SEA buyers in Singapore, Indonesia and Vietnam report holds or cancellations, or ask for our HCMC service references.","lever_effects":[{"lever":"sea_volume_change_pct","lever_label":"Southeast Asia volume","change":-3.0}]},{"actor_id":"us_customers","actor_name":"Vireon's US customers (water utilities, food processors)","side":"outside: customers","reaction":"Accept Vireon's price protection for the four open separator accounts once it is confirmed in writing (target early Jan 2027). Release the held Brindlemoor and Hazelwick orders on that basis. Keep the service-renewal discount ask in place for lapsed-discount accounts.","cites":["us_separator_orders_open.csv#US-SEP-2603","us_separator_orders_open.csv#US-SEP-2608","us_service_contract_renewals.csv#SC-US-001-2026-Q4","us_service_contract_renewals.csv#SC-US-036-2026-Q1"],"why":"Price protection meets our stated condition, and Brindlemoor already requested it. Hazelwick's 810 planned hours and Feb 2027 ship date make delay costly. Lapsed service contracts show discounts win renewals.","early_signal":"Written price-protection confirmation from Vireon, release of Hazelwick and Brindlemoor on the planned ship dates, and any new service-contract lapses in Q1 2027.","lever_effects":[{"lever":"us_volume_change_pct","lever_label":"US volume","change":-1.0}]},{"actor_id":"sea_customers","actor_name":"Water utilities and food processors in Southeast Asia","side":"outside: customers","reaction":"Singapore, Jakarta and HCMC buying teams keep 2027 Vireon pump and separator orders on hold through Feb 2027. We shortlist the regional pump maker with the HCMC service centre alongside Vireon and require Vireon to name local service staff and references per country before committing.","cites":["events_log.csv#2026-02-01-11","company_profile.csv#Southeast Asia","incentive_plan_2027.csv#Southeast Asia quotas","decisions.csv#spearhead-southeast-asia"],"why":"Vireon's SEA spend is aimed at sales hiring and distributors, while the regional rival already has HCMC service. Our service-test condition is unmet, so we shift volume to the local option. Vireon's SEA sales are on flat quotas with no new-market incentive.","early_signal":"Buyers ask for named local service staff and country references in Dec 2026; slipping shortlist or PO deferrals at Singapore, Jakarta or HCMC accounts before Feb 2027.","lever_effects":[{"lever":"sea_volume_change_pct","lever_label":"Southeast Asia volume","change":-5.0}]},{"actor_id":"trade_policy","actor_name":"Trade policy and regulators (US, EU, ASEAN)","side":"outside: legislation","reaction":"Trade policy holds the US duty at the new 10% on EU pumps and separators from the US-EU deal, with no further cut or raise announced through Q1 2027. The bulletin is rechecked every 31 days.","cites":["instruments.csv#tariff-rate","instruments.csv#tariffs-end-probability","decisions.csv#spearhead-southeast-asia"],"why":"The deal moves the tariff instrument from the 15% zone into the 10% band, which is still in the weakened zone. Holding avoids a second move while Vireon and rivals reposition.","early_signal":"The next 31-day US trade bulletin check and the public prediction-market price for US tariffs ending within 12 months.","lever_effects":[{"lever":"us_duty_process_pct","lever_label":"US duty on separators","change":-5.0},{"lever":"us_duty_pumps_pct","lever_label":"US duty on pumps","change":-5.0}]},{"actor_id":"sales_org","actor_name":"Vireon's sales organisation (sales director and regional teams)","side":"inside: sales","reaction":"Regional sales teams shift selling time toward US deals in Dec 2026 to Feb 2027: joint pursuits with Harbor Ridge on price-threatened separator bids, and direct calls to the four open US separator customers. SEA stays at current staffing with no new hiring in Q1.","cites":["incentive_plan_2027.csv#Sales leadership bonus","incentive_plan_2027.csv#New-market accelerator","incentive_plan_2027.csv#Southeast Asia quotas","incentive_plan_2027.csv#Distributor rebate"],"why":"The 60% US-bookings weighting of the sales leadership bonus and the 1.5x North America accelerator pay for US bookings, not SEA. Flat SEA quotas earn no accelerator, so selling time follows pay.","early_signal":"Weekly US separator bid win/loss by account, and whether the four open customers take Harbor Ridge joint quotes; SEA quote-to-order rate in Singapore, Jakarta and HCMC.","lever_effects":[{"lever":"us_win_rate_pct","lever_label":"US win rate on deals","change":3.0}]},{"actor_id":"operations","actor_name":"Vireon operations (Tampere engineering, Brno assembly, service)","side":"inside: operations","reaction":"Operations holds Brno US separator hours at or above 400/week from December by overtime and cross-training of remaining fitters, and formally revisits decision brno-assembly before 2026-12-07. If hours stay under 400 into January, Tampere prepares a fallback for US-SEP-2604.","cites":["decisions.csv#brno-assembly","brno_assembly_hours_weekly.csv#since-2026-09","headcount_monthly.csv#Brno","assumptions.csv#brno-hours","us_separator_orders_open.csv#US-SEP-2604"],"why":"The tripwire is crossed: the weekly series fell to 376 h with 10 fitters, and the 400-h assumption is load-bearing. The Brno plan cannot carry the US defence without restored hours.","early_signal":"Weekly Brno US assembly hours on brno_assembly_hours_weekly.csv for December; a fourth consecutive week under 400 h or a further fitter leaver.","lever_effects":[{"lever":"brno_us_hours_week","lever_label":"Brno hours on US orders","change":30.0}]}],"world_update":"The split budget meets a shrinking US base, a Brno plant at 376 h/week below its 400 h tripwire, and a US duty now at 10% on EU pumps. Harbor Ridge conditions effort on written price protection. SEA buyers hold 2027 orders for a local HCMC service test.","hold_round_eur":-1546105.73,"hold_source":"eng-hold-s1","surprise":"Brno logs a fourth consecutive week under 400 h after a further fitter leaves in January, and Tampere must start the US-SEP-2604 fallback, risking its 2027-01-15 ship date.","surprise_detail":{"event":"Brno logs a fourth consecutive week under 400 h after a further fitter leaves in January, and Tampere must start the US-SEP-2604 fallback, risking its 2027-01-15 ship date.","plausible_because":"Hours fell from 406 to 372-376 with fitters down from 12 to 10 and five leavers in November; fitter attrition is ongoing.","cites":["brno_assembly_hours_weekly.csv#since-2026-09","headcount_monthly.csv#Brno","us_separator_orders_open.csv#US-SEP-2604","decisions.csv#brno-assembly"]},"chains":[{"steps":["vireon","us_customers","harbor_ridge","us_competitor"],"description":"Written price protection releases Hazelwick and Brindlemoor and unlocks Harbor Ridge's push. Tallgrass then targets the same four accounts with 8-week lead times from March, so the protected base is contested on lead time.","cites":["us_separator_orders_open.csv#US-SEP-2608","events_log.csv#2026-05-14-13","us_pipeline_deals.csv#summary"]},{"steps":["trade_policy","harbor_ridge","sales_org"],"description":"The 10% duty narrows the price gap and strengthens the joint-quote case. The sales bonus (60% US) and the 1.5x North America accelerator then pull selling time toward US pursuits, amplifying US win-rate gains.","cites":["instruments.csv#tariff-rate","incentive_plan_2027.csv#Sales leadership bonus","incentive_plan_2027.csv#New-market accelerator"]},{"steps":["sea_competitor","sea_customers","sales_org"],"description":"The HCMC service shortlist triggers SEA holds. Flat SEA quotas and no Q1 hiring leave no sales response, so held orders are less likely to convert back before February.","cites":["events_log.csv#2026-02-01-11","incentive_plan_2027.csv#Southeast Asia quotas","decisions.csv#spearhead-southeast-asia"]},{"steps":["operations","us_customers","vireon"],"description":"Brno hours of 376 with 10 fitters constrain shipments. Releasing held orders such as Hazelwick (810 planned hours) and US-SEP-2604 both depend on Brno capacity, and a Tampere fallback would delay ship dates.","cites":["brno_assembly_hours_weekly.csv#since-2026-09","us_separator_orders_open.csv#US-SEP-2604","assumptions.csv#brno-hours"]}],"round_waterfall":[{"actor_id":"vireon","lever":"us_price_protection_accounts","lever_label":"US accounts given price protection","eur":0.0},{"actor_id":"harbor_ridge","lever":"hr_effort_index","lever_label":"Harbor Ridge selling effort","eur":0.0},{"actor_id":"harbor_ridge","lever":"us_win_rate_pct","lever_label":"US win rate on deals","eur":828531.23},{"actor_id":"us_competitor","lever":"us_win_rate_pct","lever_label":"US win rate on deals","eur":-414265.61},{"actor_id":"sea_competitor","lever":"sea_volume_change_pct","lever_label":"Southeast Asia volume","eur":-319468.47},{"actor_id":"sea_customers","lever":"sea_volume_change_pct","lever_label":"Southeast Asia volume","eur":-479202.7},{"actor_id":"sales_org","lever":"us_win_rate_pct","lever_label":"US win rate on deals","eur":0.0},{"actor_id":"operations","lever":"brno_us_hours_week","lever_label":"Brno hours on US orders","eur":0.0}],"euro_vs_hold":4046199.19,"options":[{"response":"Stay the course: keep the EUR 3.5M SEA / EUR 2.5M US split and price protection for the four open separator accounts.","pros":"Honours Harbor Ridge's condition on the EUR 2.5M US commitment and keeps the SEA hold-and-test plan intact.","cons":"Brno at 376 h/week and 42.9% of US deals lost on price leave the US defence exposed."},{"response":"Shift EUR 0.5M from SEA to the US (SEA 3.0 / US 3.0) to fund a bigger Harbor Ridge push on price-lost deals.","pros":"Adds joint-pursuit capacity where 42.9% of deals are lost on price.","cons":"Cuts SEA service and distributor spend while SEA buyers are already holding orders, and US separator output is capped by Brno hours."},{"response":"Shift EUR 0.5M from US to SEA (SEA 4.0 / US 2.0) and cut US price-protection scope.","pros":"Puts more money behind SEA buyers holding orders for a local service test.","cons":"Falls below the EUR 2.5M Harbor Ridge conditions on, and reduces price protection for accounts already at risk."}],"surprise_info":{"cites":["brno_assembly_hours_weekly.csv#since-2026-09","headcount_monthly.csv#Brno","us_separator_orders_open.csv#US-SEP-2604","decisions.csv#brno-assembly"],"why":"Hours fell from 406 to 372-376 with fitters down from 12 to 10 and five leavers in November; fitter attrition is ongoing."}},{"round":3,"reactions":[{"actor_id":"harbor_ridge","actor_name":"Harbor Ridge (US distributor)","side":"outside: partner","reaction":"Harbor Ridge runs its dedicated Dec 2026 to Feb 2027 push on the four at-risk separator accounts, with joint quoting on price-lost bids. Effort stays conditional on Vireon's written price protection for those four accounts, and Harbor Ridge will not accept a surcharge that moves list price.","cites":["harbor_ridge_monthly.csv#last6","company_profile.csv#Harbor Ridge commercial model","incentive_plan_2027.csv#Distributor rebate","events_log.csv#2026-10-22-26","spearhead_market_comparison.csv#Lost deals with price as the reason"],"why":"Harbor Ridge earns 23% commission on list value plus a growth rebate. Growth has been negative in most recent months, so the rebate is zero, and list-price protection keeps the commission base intact. Price is the reason for 40-45% of US lost deals.","early_signal":"Written price-protection confirmation for the four accounts, release of Brindlemoor and Hazelwick orders, and Brno weekly separator hours against 400 h in early January.","lever_effects":[]},{"actor_id":"us_competitor","actor_name":"Tallgrass Pump Works and other US local makers","side":"outside: competitor","reaction":"Tallgrass holds US list prices through Q1 2027 with no raise, quotes 8-week lead times on every open US bid where Harbor Ridge competes, and its sales lead keeps direct calls on the four open separator accounts Vireon is protecting on price, presenting lead-time and service terms.","cites":["us_pipeline_deals.csv#summary","events_log.csv#2026-05-14-13","spearhead_market_comparison.csv#Lost deals with price as the reason"],"why":"Price is Vireon's largest loss reason, but Vireon's own price protection is now on those four accounts. Lead time and service is where Tallgrass can keep taking share while Brno hours sit below 400.","early_signal":"Harbor Ridge joint-quote hit rate on price-lost deals and whether the four accounts' written price protection is actually signed in early January.","lever_effects":[{"lever":"us_win_rate_pct","lever_label":"US win rate on deals","change":-5.0}]},{"actor_id":"sea_competitor","actor_name":"Regional pump makers in Southeast Asia","side":"outside: competitor","reaction":"Hold the ~3% Singapore/Jakarta/HCMC list cut from month 0 with no new rebates beyond existing accounts. Within 30 days, our HCMC service-centre team meets the Vireon-shortlisted buyers in Singapore, Indonesia and Vietnam with named local service staff and references, and targets the accounts holding 2027 Vireon orders through Feb 2027.","cites":["events_log.csv#2026-02-01-11","incentive_plan_2027.csv#Southeast Asia new hires","decisions.csv#spearhead-southeast-asia"],"why":"Vireon's SEA staffing stays flat with no Q1 hiring, and buyers are already holding orders for a local service test. Our service presence and price cut are the levers we control to convert those holds while avoiding a rebate war.","early_signal":"Buyer hold-to-cancel notices or shortlist confirmations from Singapore, Indonesia and Vietnam buyers after the HCMC service-team meetings, and any Vireon service-staff naming in those markets.","lever_effects":[{"lever":"sea_volume_change_pct","lever_label":"Southeast Asia volume","change":-4.0}]},{"actor_id":"us_customers","actor_name":"Vireon's US customers (water utilities, food processors)","side":"outside: customers","reaction":"Confirm acceptance of Vireon's price protection for the four open separator accounts in writing by early Jan 2027. Release held Brindlemoor (US-SEP-2603) and Hazelwick (US-SEP-2608) on that basis. Keep the service-renewal discount ask for lapsed-discount accounts.","cites":["us_separator_orders_open.csv#US-SEP-2603","us_separator_orders_open.csv#US-SEP-2608","us_service_contract_renewals.csv#SC-US-001-2026-Q4","us_service_contract_renewals.csv#SC-US-066-2026-Q3"],"why":"Price protection at list removes our main reason to hold separator orders. Brindlemoor is already in assembly and Hazelwick is scheduled. Renewal discounts stay our lever on service because the lapsed accounts asked for them.","early_signal":"Written price-protection confirmation for the four accounts, and whether Brindlemoor and Hazelwick POs are re-released before the 2027-02-26 planned ship date.","lever_effects":[{"lever":"us_volume_change_pct","lever_label":"US volume","change":-1.0},{"lever":"us_service_renewal_rate_pct","lever_label":"US service renewals","change":-4.0}]},{"actor_id":"sea_customers","actor_name":"Water utilities and food processors in Southeast Asia","side":"outside: customers","reaction":"Singapore, Jakarta and HCMC buyers keep 2027 Vireon pump and separator orders on hold through Feb 2027 and extend the hold to March if Vireon has not named local service staff and references per country. We keep the regional pump maker with the HCMC service centre on the shortlist.","cites":["events_log.csv#2026-02-01-11","company_profile.csv#Southeast Asia","spearhead_budget.csv#Application engineering for local water utilities","decisions.csv#spearhead-southeast-asia"],"why":"Vireon's SEA plan is thin on local service: sales effort is at 90, SEA staffing is frozen, and the Q1 focus has moved to the US. A rival HCMC service centre already covers our need, so we have no reason to commit before Vireon proves local support.","early_signal":"Vireon does not name per-country local service staff and references by late January 2027, or the HCMC rival wins a shortlisted tender.","lever_effects":[{"lever":"sea_volume_change_pct","lever_label":"Southeast Asia volume","change":-8.0}]},{"actor_id":"trade_policy","actor_name":"Trade policy and regulators (US, EU, ASEAN)","side":"outside: legislation","reaction":"Trade policy holds the US duty at 10% on EU pumps and separators through Q1 2027, with no further cut or raise. The US trade bulletin is rechecked every 31 days, and no new tariff or deal is announced in the window.","cites":["instruments.csv#tariff-rate","decisions.csv#spearhead-southeast-asia","tariff_schedule.csv#Singapore-6","tariff_schedule.csv#Vietnam-7","us_tariffs_end_probability_daily.csv#monthly"],"why":"The 10% rate from the US-EU deal is the current position. Holding it keeps the tariff instrument in the 'weakened' band and avoids a new signal to competitors or buyers during the Dec 2026 to Feb 2027 hold.","early_signal":"Monthly US trade bulletin checks (each 31 days) and the prediction-market probability for US tariffs ending within 12 months, currently 27%.","lever_effects":[]},{"actor_id":"sales_org","actor_name":"Vireon's sales organisation (sales director and regional teams)","side":"inside: sales","reaction":"Sales org keeps the Q1 2027 shift: regional teams run joint pursuits with Harbor Ridge on price-threatened US separator bids and call the four open accounts. No new SEA hiring; SEA effort stays at the -10 level already set. Bookings focus stays on US deals.","cites":["incentive_plan_2027.csv#Sales leadership bonus","incentive_plan_2027.csv#New-market accelerator","incentive_plan_2027.csv#Southeast Asia quotas","decisions.csv#spearhead-southeast-asia"],"why":"The sales director's bonus is 60% on US bookings through Harbor Ridge, and the 1.5x accelerator applies only to North American bookings. SEA quotas are flat with no accelerator, so the paid effort goes to the US.","early_signal":"Weekly Brno US separator hours against the 400 h tripwire, Harbor Ridge joint-quote count, and SEA order holds reaching Feb 2027 expiry.","lever_effects":[{"lever":"us_win_rate_pct","lever_label":"US win rate on deals","change":3.0}]},{"actor_id":"operations","actor_name":"Vireon operations (Tampere engineering, Brno assembly, service)","side":"inside: operations","reaction":"Operations (Aino Niemi) formally revisits decision brno-assembly before 2026-12-07, since weekly hours have stayed under 400 for four weeks. Brno restores US separator hours to at least 400/week by December through overtime and cross-training of the 10 remaining fitters. Tampere starts the fallback for US-SEP-2604 now, not only if hours stay under 400 into January.","cites":["decisions.csv#brno-assembly","brno_assembly_hours_weekly.csv#since-2026-09","headcount_monthly.csv#Brno","us_separator_orders_open.csv#US-SEP-2604","assumptions.csv#brno-hours"],"why":"The tripwire is crossed and the fitter base is shrinking (11 then 10 fitters). Waiting until January risks the 2027-01-15 ship date on a EUR 496k order that is already in assembly.","early_signal":"Weekly Brno US-order hours: a week at or above 400 h with 10+ fitters, and whether the 2026-12-07 revisit confirms or moves the US assembly split.","lever_effects":[{"lever":"brno_us_hours_week","lever_label":"Brno hours on US orders","change":25.0}]}],"world_update":"Split budget is set: EUR 3.5M SEA, EUR 2.5M US defence. Brno is at 376 h/week with 10 fitters, below the 400 h tripwire. The US-EU duty sits at 10%. Four US separator accounts await written price protection. SEA buyers hold 2027 orders pending named local service staff.","hold_round_eur":-1400194.13,"hold_source":"eng-hold-s1","surprise":"","surprise_detail":{"event":"","plausible_because":"","cites":[]},"chains":[{"steps":["operations","harbor_ridge","us_customers","us_volume"],"description":"Brno hours drive US delivery. Harbor Ridge's push and released Brindlemoor and Hazelwick orders need assembly capacity, so Brno hours cap the whole US defence.","cites":["brno_assembly_hours_weekly.csv#since-2026-09","decisions.csv#brno-assembly","harbor_ridge_reaction","us_separator_orders_open.csv#US-SEP-2603"]},{"steps":["sea_customers","sea_competitor","sea_volume"],"description":"SEA buyers hold orders pending local service proof. The HCMC rival meets the same buyers with named staff, so held volume moves to the competitor.","cites":["events_log.csv#2026-02-01-11","sea_customers_reaction","sea_competitor_reaction"]},{"steps":["sales_org","sea_customers","sea_volume"],"description":"Sales shifts effort to the US and keeps SEA staffing flat. That leaves buyers without named service staff, extending the hold to March.","cites":["incentive_plan_2027.csv#Southeast Asia quotas","incentive_plan_2027.csv#Sales leadership bonus","sales_org_reaction"]},{"steps":["us_competitor","harbor_ridge","us_service_renewal_rate_pct"],"description":"Tallgrass offers 8-week lead times and direct calls to the same four accounts Vireon protects on price. Renewals weaken as buyers gain alternatives.","cites":["events_log.csv#2026-05-14-13","us_pipeline_deals.csv#summary","us_competitor_reaction"]},{"steps":["trade_policy","harbor_ridge","us_win_rate_pct"],"description":"Holding the 10% duty narrows the price gap with local makers. That supports joint quoting on price-lost bids.","cites":["instruments.csv#tariff-rate","spearhead_market_comparison.csv#Lost deals with price as the reason","trade_policy_reaction"]}],"round_waterfall":[{"actor_id":"us_competitor","lever":"us_win_rate_pct","lever_label":"US win rate on deals","eur":0.0},{"actor_id":"sea_competitor","lever":"sea_volume_change_pct","lever_label":"Southeast Asia volume","eur":0.0},{"actor_id":"us_customers","lever":"us_service_renewal_rate_pct","lever_label":"US service renewals","eur":0.0},{"actor_id":"sea_customers","lever":"sea_volume_change_pct","lever_label":"Southeast Asia volume","eur":-423417.55},{"actor_id":"sales_org","lever":"us_win_rate_pct","lever_label":"US win rate on deals","eur":0.0},{"actor_id":"operations","lever":"brno_us_hours_week","lever_label":"Brno hours on US orders","eur":-38646.99}],"euro_vs_hold":4984328.76,"options":[{"response":"Stay the course: keep the EUR 3.5M SEA / EUR 2.5M US split and price protection for the four open separator accounts.","pros":"Keeps Harbor Ridge's conditional US push alive and protects the 31% margin on US separators at 5% net price, with no new spend moves before the Brno check.","cons":"Brno is at 376 h/week against the 400 h tripwire, and 42.9% of lost deals are on price. US defence may not deliver with 10 fitters."},{"response":"Shift EUR 1.0M from US defence to Southeast Asia (SEA 4.5, US 1.5).","pros":"Puts money where SEA buyers are holding 2027 orders pending local service staff, which the HCMC service centre can target.","cons":"Weakens Harbor Ridge's conditional effort and the price-protection commitment. The shrinking US base and 84.2% renewal rate are put at more risk."},{"response":"Shift EUR 1.0M from SEA to US defence (SEA 2.5, US 3.5).","pros":"Adds money to the base where 42.9% of lost deals are on price and four separator accounts await price protection.","cons":"Brno hours cap US delivery under 400 h/week, so extra spend may not convert. The tariff instrument is now at 10%, with end probability at 27%, and SEA holds stay open."}],"surprise_info":{"cites":[],"why":""}}],"outcome":{"rows":[{"actor_id":"vireon_move","lever":"sea_spend_eur_m","lever_label":"Spend in Southeast Asia","eur":501650.32},{"actor_id":"vireon_move","lever":"us_spend_eur_m","lever_label":"Spend in the US","eur":-1382653.97},{"actor_id":"harbor_ridge","lever":"hr_effort_index","lever_label":"Harbor Ridge selling effort","eur":1898912.28},{"actor_id":"us_competitor","lever":"us_win_rate_pct","lever_label":"US win rate on deals","eur":-1350709.31},{"actor_id":"sea_competitor","lever":"sea_price_vs_local","lever_label":"Southeast Asia price versus local makers","eur":-471830.92},{"actor_id":"us_customers","lever":"us_service_renewal_rate_pct","lever_label":"US service renewals","eur":-345031.88},{"actor_id":"us_customers","lever":"us_volume_change_pct","lever_label":"US volume","eur":-576672.7},{"actor_id":"sea_customers","lever":"sea_volume_change_pct","lever_label":"Southeast Asia volume","eur":-1250726.65},{"actor_id":"sales_org","lever":"us_win_rate_pct","lever_label":"US win rate on deals","eur":918689.21},{"actor_id":"sales_org","lever":"us_service_renewal_rate_pct","lever_label":"US service renewals","eur":79357.33},{"actor_id":"sales_org","lever":"sales_effort_sea_index","lever_label":"Southeast Asia sales effort","eur":-382179.22},{"actor_id":"operations","lever":"brno_us_hours_week","lever_label":"Brno hours on US orders","eur":156222.54},{"actor_id":"vireon","lever":"us_price_protection_accounts","lever_label":"US accounts given price protection","eur":0.0},{"actor_id":"harbor_ridge","lever":"us_win_rate_pct","lever_label":"US win rate on deals","eur":828531.23},{"actor_id":"sea_competitor","lever":"sea_volume_change_pct","lever_label":"Southeast Asia volume","eur":-319468.47}],"move_sum_eur":-1695910.21,"total_vs_no_move_eur":-1695910.24,"hold_baseline_eur":-6680239.0,"hold_rows":[{"actor_id":"harbor_ridge","lever":"hr_effort_index","lever_label":"Harbor Ridge selling effort","eur":-1848386.61},{"actor_id":"us_competitor","lever":"us_win_rate_pct","lever_label":"US win rate on deals","eur":-2185237.18},{"actor_id":"us_customers","lever":"us_service_renewal_rate_pct","lever_label":"US service renewals","eur":-321310.94},{"actor_id":"us_customers","lever":"us_volume_change_pct","lever_label":"US volume","eur":-843489.35},{"actor_id":"sea_customers","lever":"sea_volume_change_pct","lever_label":"Southeast Asia volume","eur":-1299487.1},{"actor_id":"sales_org","lever":"sales_effort_sea_index","lever_label":"Southeast Asia sales effort","eur":0.0},{"actor_id":"vireon","lever":"us_price_protection_accounts","lever_label":"US accounts given price protection","eur":0.0},{"actor_id":"sea_competitor","lever":"sea_volume_change_pct","lever_label":"Southeast Asia volume","eur":-366270.37},{"actor_id":"sales_org","lever":"us_win_rate_pct","lever_label":"US win rate on deals","eur":183942.54},{"actor_id":"sales_org","lever":"sea_volume_change_pct","lever_label":"Southeast Asia volume","eur":0.0},{"actor_id":"operations","lever":"brno_us_hours_week","lever_label":"Brno hours on US orders","eur":0.0}],"hold_source":"eng-hold-s1","reconciles":true,"vs_hold_eur":4984328.76,"final_response_eur":0,"per_round":[2884499.02,4046199.19,4984328.76],"findings":[{"finding":"Brno US separator hours are 376 a week against the 400 needed, with fitters down from 12 to 10. The tripwire is crossed, yet the Brno decision still reads armed. Price protection and lead-time selling are not credible until assembly recovers.","kind":"weakness","euro_impact":"high"},{"finding":"Price protection holds the four open US separator accounts near 31% margin at 5% duty versus about 18% at 15%. The duty now sits at 10%, so the protection is worth most if that rate holds. A tariff reversal would erase the gain.","kind":"opportunity","euro_impact":"high"},{"finding":"SEA buyers hold 2027 orders until named local service staff and references are shown per country. The regional rival's Ho Chi Minh City service centre is the differentiator, since price is at par. The plan does not yet fund or name that staff, and the application engineering line is the fastest fix.","kind":"interaction","euro_impact":"high"},{"finding":"The SEA budget conflicts with the sales plan. Sales expansion is funded while Q1 hiring is frozen, new SEA hires earn no commission for six months, and SEA quotas have no accelerator. The bonus is 60% US-weighted, and the accelerator applies only to North America.","kind":"weakness","euro_impact":"high"},{"finding":"Service renewals are conditioned on discounts, which contradicts renewing at list price. Three US contracts lapsed after discount requests, and the discount-only stance risks further lapses.","kind":"weakness","euro_impact":"medium"},{"finding":"Harbor Ridge's rebate is paid from the international growth budget and is zero while US growth is negative. If US volume returns, the rebate draws on the pool that funds SEA. Harbor Ridge's commission rises with list protection, so it is cheap for Vireon to grant.","kind":"interaction","euro_impact":"medium"}]}}; // FIXTURE-PLACEHOLDER (data shaped like web/contract.md, built from runs/live-typed-split-s1)

const NS = "http://www.w3.org/2000/svg";
const MINUS = "−", NEAR0 = 50000, TOTAL = 3;
const $ = id => document.getElementById(id);
function el(tag, cls, txt) { const e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; }
function add(p, ...kids) { for (const k of kids) { if (k == null || k === false) continue; p.appendChild(typeof k === "string" ? document.createTextNode(k) : k); } return p; }
function sv(tag, attrs, parent) { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); if (parent) parent.appendChild(e); return e; }
function cut(s, n) { s = String(s || "").trim(); if (s.length <= n) return s; let c = s.slice(0, n); const i = c.lastIndexOf(" "); if (i > n * 0.5) c = c.slice(0, i); return c.replace(/[\s,;:.\-]+$/, "") + "…"; }

/* ---------- euros ---------- */
const near0 = x => Math.abs(x) < NEAR0;
function fm(x) { return near0(x) ? "≈ €0" : (x < 0 ? MINUS : "+") + "€" + (Math.abs(x) / 1e6).toFixed(1) + "m"; }
const ecls = x => near0(x) ? "zero" : x < 0 ? "loss" : "gain";
function eur(x, cls) { return el("span", "eur " + ecls(x) + (cls ? " " + cls : ""), fm(x)); }
const ink = x => (x < 0 ? "var(--loss)" : "var(--gain)");

/* ---------- lanes (brief 6.1) ---------- */
const LANES = [["Outside", [["harbor_ridge", "Harbor Ridge"], ["us_competitor", "US rivals"], ["sea_competitor", "SEA rivals"], ["us_customers", "US customers"], ["sea_customers", "SEA customers"], ["trade_policy", "Trade policy"]]],
  ["Inside", [["sales_org", "Sales organisation"], ["operations", "Operations, Brno"]]]];
const ACTORS = LANES.flatMap(g => g[1]).map(a => a[0]);
const SHORT = Object.fromEntries(LANES.flatMap(g => g[1]));
const LANE_IDS = new Set([...ACTORS, "vireon"]);
const isVir = id => id === "vireon" || id === "vireon_move";
const ordinal = n => n + (n % 100 >= 11 && n % 100 <= 13 ? "th" : ({1: "st", 2: "nd", 3: "rd"}[n % 10] || "th"));
const mmss = s => Math.floor(s / 60) + ":" + String(Math.floor(s % 60)).padStart(2, "0");

/* ---------- state ---------- */
const S = {cfg: null, decide: null, dstate: "loading", game: null, pickMove: null, sel: null, choice: 0, choiceFor: -1, own: "",
  busy: false, t0: 0, err: null, lastBody: null, seen: 0, reveal: null, fails: 0, pollT: null, revT: null, tickT: null, mobile: false, abSig: ""};

const rounds = () => (S.game && S.game.rounds) || [];
const moveCfg = id => S.cfg && S.cfg.moves.find(m => m.id === id);
const moveDecide = id => S.decide && S.decide.moves.find(m => m.id === id);
const moveShort = id => (moveDecide(id) && moveDecide(id).short_title) || (moveCfg(id) && moveCfg(id).title) || id;
const isReplayOnly = () => S.cfg && !S.cfg.live;
const capReached = () => !!S.cfg && S.cfg.cap_reached === true;
const LIVE_ONLY = "Live play only: replay uses the recorded response";
function rowsFor(round, actor) { return (round.round_waterfall || []).filter(w => actor === "vireon" ? isVir(w.actor_id) : w.actor_id === actor); }
const sumRows = rows => rows.reduce((a, w) => a + (+w.eur || 0), 0);
const reactionOf = (round, actor) => (round.reactions || []).find(x => x.actor_id === actor);
function respText(i) { // the response given before round i+1 (i is 1-based)
  const g = S.game; if (!g) return "";
  if (g.mode === "replay" && g.replay_picks) {
    const k = g.replay_picks[Math.min(i - 1, g.replay_picks.length - 1)];
    const o = g.rounds[i - 1] && g.rounds[i - 1].options && g.rounds[i - 1].options[k - 1];
    if (o) return o.response;
  }
  return g.responses[i - 1] || "";
}
function vireonText(c) { return c === 1 ? ((moveCfg(S.game.move) || {}).title || S.game.move) : respText(c - 1); }
function splitOption(t) {
  t = String(t || "").trim();
  let idx = -1, dl = 0;
  const depth0 = i => { let dp = 0; for (let k = 0; k < i; k++) { if (t[k] === "(") dp++; else if (t[k] === ")") dp--; } return dp === 0; }; // never split inside brackets
  for (const [d, len] of [[":", 1], [",", 1], [" with ", 6], [" keeping ", 9]]) { let i = t.indexOf(d); while (i > 0 && !depth0(i)) i = t.indexOf(d, i + 1); if (i > 0 && (idx < 0 || i < idx)) { idx = i; dl = len; } }
  let label = idx > 0 ? t.slice(0, idx) : t, rest = idx > 0 ? t.slice(idx + dl).trim() : "";
  label = label.replace(/[\s.;]+$/, "");
  if (label.length > 90) {
    let c = label.slice(0, 90); const i = c.lastIndexOf(" "); if (i > 45) c = c.slice(0, i);
    rest = (label.slice(c.length).trim() + (rest ? " " + rest : "")).trim();
    label = c.replace(/[\s,;:.\-]+$/, "");
  }
  return {label, rest};
}
function gist(x) {
  const le = (x && x.lever_effects) || [];
  if (!le.length) return {text: "No priced effect", more: 0};
  const a = le[0].change > 0 ? " ↑" : le[0].change < 0 ? " ↓" : "";
  return {text: (le[0].lever_label || le[0].lever) + a, more: le.length - 1};
}
function noEffect(r) { return ordActors(r).filter(a => near0(sumRows(rowsFor(r, a)))).length + (ACTORS.length - ordActors(r).length); }
function ordActors(round) { return ACTORS.filter(a => reactionOf(round, a) || rowsFor(round, a).length); }

/* ---------- api (real or fixture) ---------- */
async function api(path, body) {
  if (FX) return fxApi(path, body);
  try {
    const r = await fetch(path, body === undefined ? {} : {method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify(body)});
    let j = {}; try { j = await r.json(); } catch (e) { /* not json */ }
    return {ok: r.ok, status: r.status, j};
  } catch (e) { return {ok: false, status: 0, j: {error: "The server did not answer."}}; }
}

/* ---------- chart pieces ---------- */
/* shared dot-strip component: one axis per list, ticks above the first row, beeswarm dots, hatched band to the average */
const GRID = "#E3E5EA", ROWH = 32;
function niceAxis(moves, w) {
  // fixed +-10m axis, gridlines every 5m (widened in 5m steps only if a play falls outside)
  let m = 10e6; moves.forEach(mv => mv.per_play_eur.forEach(v => { m = Math.max(m, Math.ceil(Math.abs(v) / 5e6) * 5e6); }));
  const ticks = []; for (let t = -m; t <= m + 1; t += 5e6) ticks.push(t);
  return {min: -m, max: m, ticks};
}
const axX = (ax, w) => v => 10 + (v - ax.min) / (ax.max - ax.min) * (w - 20);
function tickLabel(v, w) {
  if (v === 0) return w >= 300 ? "doing nothing" : "€0";
  const a = Math.abs(v) / 1e6, t = Number.isInteger(+a.toFixed(2)) ? String(Math.round(a)) : a.toFixed(1);
  return (v < 0 ? MINUS : "+") + "€" + t + "m";
}
function axisHeader(ax, w) {
  const X = axX(ax, w), s = sv("svg", {width: w, height: 18, viewBox: `0 0 ${w} 18`, class: "strip", style: "max-width:100%;height:auto", "aria-hidden": "true"});
  const last = ax.ticks.length - 1;
  ax.ticks.forEach((v, i) => {
    const z = v === 0, edge = i === 0 ? "start" : i === last ? "end" : "middle";
    const t = sv("text", {x: edge === "start" ? 0 : edge === "end" ? w : X(v), y: 13, "text-anchor": edge, "font-size": 13, fill: "var(--ink3)", "font-family": "var(--sans)", "font-weight": z ? 600 : 400}, s);
    t.textContent = tickLabel(v, w);
  });
  return s;
}
const DOT = {r: 5, step: 7, lv: 3}, DOT_C = {r: 4, step: 6, lv: 2};
function swarm(vals, X, o) {
  o = o || DOT; const r = o.r, step = o.step, placed = [], off = new Array(vals.length).fill(0);
  vals.map((v, i) => i).sort((a, b) => vals[a] - vals[b]).forEach(i => {
    const x = X(vals[i]);
    for (const dy of [0, -step, step, -2 * step, 2 * step, -3 * step, 3 * step].slice(0, 2 * o.lv + 1)) {
      if (placed.every(p => Math.hypot(p.x - x, p.y - dy) >= 2 * r + 0.5)) { placed.push({x, y: dy}); off[i] = dy; return; }
    }
    placed.push({x, y: 0});
  });
  return off;
}
function listRowH(moves, ax, w, o) { o = o || DOT; const X = axX(ax, w); let mo = 0; moves.forEach(m => swarm(m.per_play_eur, X, o).forEach(d => { mo = Math.max(mo, Math.abs(d)); })); return Math.max(24, 2 * (mo + o.r) + 6); }
function stripRow(m, ax, w, rh, o) {
  o = o || DOT;
  const ROWH = rh || 32, X = axX(ax, w), cy = ROWH / 2;
  const s = sv("svg", {width: w, height: ROWH, viewBox: `0 0 ${w} ${ROWH}`, role: "img", class: "strip", style: "max-width:100%;height:auto;overflow:visible"});
  sv("title", {}, s).textContent = m.short_title + ": " + m.per_play_eur.map(fm).join(", ") + "; average " + fm(m.mean_eur);
  ax.ticks.forEach(v => { if (v !== 0) sv("line", {x1: X(v), x2: X(v), y1: 0, y2: ROWH, stroke: GRID, "stroke-width": 1}, s); });
  sv("line", {x1: X(0), x2: X(0), y1: 0, y2: ROWH, stroke: "var(--line)", "stroke-width": 1}, s);
  const mx = X(m.mean_eur), z = X(0), col = m.mean_eur >= 0 ? "var(--gain)" : "var(--loss)";
  sv("rect", {x: Math.min(mx, z), y: cy - 4, width: Math.max(Math.abs(mx - z), 1), height: 8, fill: col, opacity: 0.35}, s);
  sv("rect", {x: Math.min(mx, z), y: cy - 4, width: Math.max(Math.abs(mx - z), 1), height: 8, fill: "url(#hatch)"}, s);
  sv("line", {x1: mx, x2: mx, y1: cy - 10, y2: cy + 10, stroke: "var(--ink)", "stroke-width": 2}, s);
  const off = swarm(m.per_play_eur, X, o);
  m.per_play_eur.forEach((v, i) => sv("circle", {cx: X(v), cy: cy + off[i], r: o.r, fill: v > 0 ? "var(--gain)" : "var(--loss)", stroke: "#fff", "stroke-width": 1.5}, s));
  return s;
}
function legendNode(n) {
  const d = el("div", "legend"), sep = " · ";
  const sw = (w, draw) => { const s = sv("svg", {width: w, height: 12, viewBox: `0 0 ${w} 12`, "aria-hidden": "true"}); draw(s); return s; };
  add(d,
    sw(12, s => sv("circle", {cx: 6, cy: 6, r: 4.5, fill: "var(--gain)", stroke: "#fff", "stroke-width": 1}, s)), " one play (" + n + " per move)", sep,
    sw(6, s => sv("line", {x1: 3, x2: 3, y1: 0, y2: 12, stroke: "var(--ink)", "stroke-width": 2}, s)), " average", sep,
    sw(14, s => { sv("rect", {x: 0, y: 2, width: 14, height: 8, fill: "var(--gain)", opacity: 0.35}, s); sv("rect", {x: 0, y: 2, width: 14, height: 8, fill: "url(#hatch)"}, s); }), " hatched = simulated", sep,
    sw(8, s => sv("line", {x1: 4, x2: 4, y1: 0, y2: 12, stroke: "var(--line)", "stroke-width": 1}, s)), " line = doing nothing");
  return d;
}
function srcAttr(node, path) { const s = S.decide && S.decide.sources && S.decide.sources[path]; if (s) node.setAttribute("data-src", s); return node; }

/* ---------- decide panel (6.2) ---------- */
function lowerFirst(t) { t = String(t || ""); return /^[A-Z][a-z]/.test(t) ? t[0].toLowerCase() + t.slice(1) : t; }
const WORDS = {1: "One", 2: "Two", 3: "Three", 4: "Four", 5: "Five", 6: "Six", 7: "Seven", 8: "Eight", 9: "Nine", 10: "Ten"};
function renderDecide() {
  const box = $("decide"); box.textContent = "";
  const d = S.decide;
  if (S.dstate === "loading") { add(box, el("h1", null, "Loading the comparison…")); return; }
  if (!d) {
    add(box, el("h1", null, "Comparison unavailable"));
    const p = el("p", "head2"); const a = el("a", "btn", "Open the playbook"); a.href = "/playbook"; add(p, a); add(box, p); return;
  }
  const h = d.headline, n = h.n;
  const h1 = el("h1");
  add(h1, "Best move found: " + lowerFirst(h.best_title) + ": ");
  add(h1, srcAttr(eur(h.best_mean_eur), "headline.best_mean_eur"), " vs doing nothing, ahead in " + h.best_n_positive + " of " + n + " plays.");
  add(box, h1);
  const p2 = el("p", "head2");
  add(p2, "The proposal: ", srcAttr(eur(h.proposal_mean_eur), "headline.proposal_mean_eur"), ", " + h.proposal_n_positive + " of " + n + ".");
  add(box, p2);
  const moves = d.moves.slice().sort((a, b) => b.mean_eur - a.mean_eur), W = 200, ax = niceAxis(moves, W), rh = listRowH(moves, ax, W, DOT_C);
  const nm = moves.length;
  add(box, el("h2", null, (WORDS[nm] || nm) + " moves, " + (WORDS[n] || n).toLowerCase() + " plays each, recorded " + d.recorded_date));
  const axh = el("div", "axh"); axh.appendChild(axisHeader(ax, W)); add(box, axh);
  moves.forEach((m, i) => {
    const can = !S.game && canPick(m.id), on = !S.game && S.pickMove === m.id;
    const r = el("div", "mrow" + (on ? " on" : "") + (can ? "" : " off"));
    const t = el("div", "t"); add(t, el("b", null, m.short_title), srcAttr(eur(m.mean_eur), "moves." + m.id + ".mean_eur")); add(r, t);
    const st = el("div", "st"); add(st, stripRow(m, ax, W, rh, DOT_C));
    const c = el("span", "cap", m.n_positive + " of " + m.n); c.title = m.n_positive + " of " + m.n + " plays beat doing nothing"; add(st, c); add(r, st);
    if (can) r.onclick = () => { S.pickMove = m.id; render(); };
    add(box, r);
  });
  add(box, legendNode(n));
  add(box, el("h2", null, "The plan"), el("p", "plan", d.plan_sentence));
  const tg = el("div", "trig"); tg.style.marginTop = "14px"; add(tg, el("span", "tag sig", "Trigger"), " ", d.trigger); add(box, tg);
  add(box, el("h2", null, "Signals to watch"));
  const sg = el("div", "sigs");
  d.signals.forEach(x => { const r = el("div"); { const ch = el("span", "chip", x.file); ch.title = x.file; add(r, x.name, el("br"), ch); } add(sg, r); });
  add(box, sg);
}
function canPick(id) { return !!moveCfg(id) && (!isReplayOnly() || id === S.cfg.replay.move); }

/* ---------- top bar ---------- */
function renderTop() {
  const g = S.game;
  $("movetitle").textContent = g ? moveShort(g.move) : "";
  const replay = g ? g.mode === "replay" : isReplayOnly();
  const chip = $("modechip"); chip.textContent = replay ? "Replay: recorded game, not live" : "Live"; chip.className = replay ? "replay" : "";
  let rp = "";
  if (g) {
    if (S.reveal && !g.finished) rp = "Round " + S.reveal.round + " of " + TOTAL; // hold the counter until the column has filled in
    else if (g.finished) rp = "Finished";
    else if (phase() === "busy") rp = g.rounds_done >= TOTAL ? "Finishing…" : "Round " + (g.rounds_done + 1) + " of " + TOTAL;
    else rp = "Round " + Math.max(1, g.rounds_done) + " of " + TOTAL;
  }
  $("roundprog").textContent = rp;
}

/* ---------- phase ---------- */
function phase() {
  const g = S.game;
  if (!g) return S.err ? "pickererr" : "picker";
  if (S.err) return "error";
  if (S.busy || g.status === "queued" || g.status === "running" || S.reveal) return "busy";
  if (g.finished && g.outcome) return "outcome";
  if (g.rounds_done > 0) return "choose";
  return "busy";
}

/* ---------- picker ---------- */
function renderPicker(area) {
  const box = el("div", "picker");
  if (S.decide && S.decide.headline) { // T1: with the Decide panel closed (<=1500px) the best move still shows, one quiet line
    const h = S.decide.headline, bl = el("p", "bestline");
    add(bl, el("b", null, "Best move: "), lowerFirst(h.best_title) + " ", srcAttr(eur(h.best_mean_eur), "headline.best_mean_eur"), " vs doing nothing, ahead in " + h.best_n_positive + " of " + h.n + " · the proposal ", srcAttr(eur(h.proposal_mean_eur), "headline.proposal_mean_eur"), ", " + h.proposal_n_positive + " of " + h.n);
    add(box, bl);
  }
  add(box, el("h2", null, "Which move do you want to test?"));
  const moves = (S.cfg && S.cfg.moves) || [], dm = S.decide ? S.decide.moves : [], W = 360, ax = dm.length ? niceAxis(dm, W) : null, rh = ax ? listRowH(dm, ax, W) : 32;
  const list = el("div", "plist");
  if (ax) { const hd = el("div", "pick pickhead"); add(hd, el("div"), el("div"), (() => { const c = el("div", "strip"); c.appendChild(axisHeader(ax, W)); return c; })(), el("div"), el("div")); add(list, hd); }
  moves.forEach(m => {
    const can = canPick(m.id), on = S.pickMove === m.id;
    const r = el("div", "pick" + (on ? " on" : "") + (can ? "" : " off"));
    const inp = el("input"); inp.type = "radio"; inp.name = "mv"; inp.checked = on; inp.disabled = !can; inp.setAttribute("aria-label", m.title);
    const nm = el("div", "nm", m.title);
    const d1 = moveDecide(m.id);
    const proposal = S.decide && S.decide.headline.proposal_move === m.id;
    if (!can) add(nm, el("div", "sub livesub", "Live play only"));
    else if (proposal && !isReplayOnly()) add(nm, el("div", "sub", "The proposal on the table"));
    else if (isReplayOnly() && can) add(nm, el("div", "sub", "The recorded game"));
    add(r, inp, nm);
    if (d1 && ax) {
      const st = el("div", "strip"); st.appendChild(stripRow(d1, ax, W, rh)); add(r, st);
      const me = el("div", "mean"); add(me, eur(d1.mean_eur)); add(r, me);
      add(r, el("div", "cnt", d1.n_positive + " of " + d1.n));
    } else add(r, el("div", "ref", "Reference: the other moves are measured against this"));
    if (can) r.onclick = () => { S.pickMove = m.id; render(); };
    add(list, r);
  });
  add(box, list);
  if (ax) { const lg = legendNode((dm[0] || {}).n || 8); lg.className += " pl"; add(box, lg); }
  if (moves.some(m => !canPick(m.id))) add(box, el("p", "livenote2", "Greyed moves are live play only: replay uses the recorded response."));
  add(box, el("p", "how", "What happens: 8 actors outside and inside Vireon react to the move, you choose Vireon’s response, three rounds, about a minute each when live."));
  area.appendChild(box);
}

/* ---------- board ---------- */
const rowH = () => parseInt(getComputedStyle(document.documentElement).getPropertyValue("--row")) || 56;
function revealing(c) { return !!S.reveal && S.reveal.round === c; }
function inProgress(c) { const g = S.game; return phase() === "busy" && !S.reveal && c === g.rounds_done + 1 && c <= TOTAL; }
const holdOf = r => (r && r.hold_round_eur != null ? +r.hold_round_eur : null);
const roundSum = r => sumRows(r.round_waterfall || []);
const bothDone = c => !!rounds()[c - 1] && !revealing(c);
/* this round's result = the column's cells minus the doing-nothing baseline (= change in euro_vs_hold) */
function thisRound(i) {
  const R = rounds(), r = R[i], h = holdOf(r);
  if (h != null) return roundSum(r) - h;
  return (+r.euro_vs_hold || 0) - (i > 0 ? (+R[i - 1].euro_vs_hold || 0) : 0);
}
const BASE_TIP = "What the same play does to Vireon with no move (the doing-nothing run on the same seed). Subtracted from the rows above to give each round's result.";
function baseTotal() { const R = rounds(); let t = null; R.forEach((r, i) => { if (bothDone(i + 1) && holdOf(r) != null) t = (t || 0) + holdOf(r); }); return t; }
function shown(c, idx) { return !revealing(c) || idx < S.reveal.k; }

function cellNode(c, actor, idx, r) {
  const g = S.game, round = r, nm = SHORT[actor] || actor;
  const d = el("div", "cell"); d.dataset.c = c; d.dataset.a = actor;
  if (!round) { if (inProgress(c)) { d.className += " wait"; d.textContent = nm + " is deciding…"; } else d.className += " empty"; return d; }
  if (!shown(c, idx)) { d.className += " wait"; d.textContent = nm + " is deciding…"; return d; }
  const x = reactionOf(round, actor);
  const sum = sumRows(rowsFor(round, actor));
  const gi = gist(x);
  const l1 = el("div", "gist", gi.text); l1.title = gi.text + (gi.more > 0 ? " (+" + gi.more + " more)" : ""); if (gi.more > 0) add(l1, el("span", "more", "+" + gi.more + " more"));
  const mc = mainChain(round), so = mc && mc.first === actor ? mc.n : 0, l2 = el("div", "l2"); add(l2, eur(sum, "ce")); if (so > 0) add(l2, setsOffTag(so));
  add(d, l1, l2); if (near0(sum)) d.className += " z";
  if (S.sel && S.sel.k === "cell" && S.sel.round === c && S.sel.actor === actor) d.className += " sel";
  d.onclick = () => select({k: "cell", round: c, actor});
  return d;
}
function vireonCell(c, round) {
  const g = S.game, d = el("div", "cell slim"); d.dataset.c = c; d.dataset.a = "vireon";
  const known = c === 1 || g.responses.length >= c - 1;
  if (!known) { d.className += " empty"; return d; }
  if (!round && !inProgress(c)) { d.className += " empty"; return d; }
  const label = c === 1 ? moveShort(g.move) : splitOption(vireonText(c)).label;
  { const vl = el("div", "gist vl", label); vl.title = c === 1 ? ((moveCfg(g.move) || {}).title || label) : vireonText(c); d.appendChild(vl); }
  if (round && shown(c, 8)) add(d, eur(sumRows(rowsFor(round, "vireon")), "ce")); /* a shown response always prints its euros, even ≈ €0 */
  if (S.sel && S.sel.k === "vireon" && S.sel.round === c) d.className += " sel";
  d.onclick = () => select({k: "vireon", round: c});
  return d;
}
function surpriseOf(r) { return r ? ((r.surprise_detail && r.surprise_detail.event) || r.surprise || "") : ""; }
function bannerText(ev) { const seg = String(ev).trim(); return seg.length > 130 ? cut(seg, 130) : seg; } // T5: the whole event (two lines), not only the clause before the first comma
function biggestMover(r) {
  let best = null;
  ACTORS.forEach(a => { const rows = rowsFor(r, a); if (!rows.length) return; const sm = sumRows(rows); if (!best || Math.abs(sm) > Math.abs(best.sum)) best = {a, sum: sm}; });
  if (!best || near0(best.sum)) return null;
  const nm = SHORT[best.a]; let t = gist(reactionOf(r, best.a)).text;
  if (t.toLowerCase().startsWith(nm.toLowerCase() + " ")) t = t.slice(nm.length + 1);
  return {text: nm + ": " + t + " ", sum: best.sum};
}
function totalSums() {
  const t = {};
  // the response picked after the last round has no board column; its euros (outcome.final_response_eur) go in the Vireon total
  rounds().forEach((r, i) => { if (!bothDone(i + 1)) return; (r.round_waterfall || []).forEach(w => { const a = isVir(w.actor_id) ? "vireon" : w.actor_id; t[a] = (t[a] || 0) + (+w.eur || 0); }); });
  const o = S.game && S.game.outcome; if (o && o.final_response_eur != null) t.vireon = (t.vireon || 0) + (+o.final_response_eur || 0);
  return t;
}
function totalCell(actor, sums, mx) {
  const d = el("div", "tcell"); const v = sums[actor];
  if (v == null || !rounds().length) { return d; }
  const H = rowH(), W = 120, z = 60, len = Math.min(46, Math.abs(v) / mx * 46), tall = H >= 40, by = tall ? 8 : 4, bh = tall ? 14 : 11;
  const s = sv("svg", {width: W, height: H, viewBox: `0 0 ${W} ${H}`}, d);
  sv("title", {}, s).textContent = (SHORT[actor] || "Vireon") + " over the rounds played: " + fm(v);
  if (!near0(v)) {
    const x0 = v >= 0 ? z : z - len, fill = ink(v);
    sv("rect", {x: x0, y: by, width: Math.max(len, 1), height: bh, fill}, s);
    sv("rect", {x: x0, y: by, width: Math.max(len, 1), height: bh, fill: "url(#hatch)"}, s);
  }
  sv("line", {x1: z, x2: z, y1: by - 3, y2: by + bh + 3, stroke: "var(--line)", "stroke-width": 1}, s);
  const tip = near0(v) ? z : v >= 0 ? z + len : z - len;
  const lab = sv("text", {x: Math.min(Math.max(tip, 30), W - 30), y: H - (tall ? 10 : 4), "text-anchor": "middle", class: "lbl", fill: near0(v) ? "var(--ink3)" : ink(v)}, s);
  lab.textContent = fm(v);
  if (S.sel && S.sel.k === "total" && S.sel.actor === actor) d.className += " sel";
  d.onclick = () => select({k: "total", actor});
  return d;
}

function renderBoard(area) {
  const g = S.game, board = el("div", "board"); board.id = "board";
  const R = rounds();
  add(board, el("div", "bh corner"));
  for (let c = 1; c <= TOTAL; c++) {
    const r = R[c - 1], h = el("div", "bh"); h.dataset.c = c;
    if (inProgress(c)) {
      const q = g.status === "queued" && g.queue_position > 0;
      add(h, el("div", "h1", "Round " + c + " · " + (q ? ordinal(g.queue_position) + " in line" : "playing · " + mmss((Date.now() - S.t0) / 1000))));
    } else if (r && !revealing(c)) {
      add(h, el("div", "h1", "Round " + c));
      const mv = biggestMover(r); if (mv) { const l2 = el("div", "h2"); add(l2, el("span", "mt", mv.text), eur(mv.sum)); l2.title = mv.text + fm(mv.sum); add(h, l2); }
      const n = noEffect(r);
      if (n > 0) add(h, el("div", "sub", n + " of " + ACTORS.length + " with no priced effect"));
      if (S.sel && S.sel.k === "round" && S.sel.round === c) h.className += " sel";
      h.onclick = () => select({k: "round", round: c});
    } else { add(h, el("div", "h1", "Round " + c)); if (!r) add(h, el("div", "sub", "to play")); h.style.cursor = "default"; }
    add(board, h);
  }
  add(board, (() => { const h = el("div", "bh tot"); add(h, el("div", "h1", "Total"), el("div", "sub", "all rounds")); return h; })());
  // surprise banners: a draw in round N sits at the top of round N+1
  const evs = [0, 1, 2].map(i => (i === 0 || revealing(i)) ? "" : surpriseOf(R[i - 1]));
  if (evs.some(Boolean)) {
    add(board, el("div", "sbc"));
    for (let c = 1; c <= TOTAL; c++) {
      const cell = el("div", "sbc"), ev = evs[c - 1];
      if (ev) {
        const b = el("div", "sbanner" + (S.sel && S.sel.k === "surprise" && S.sel.round === c - 1 ? " sel" : ""));
        { const bt = el("span", "bt"); add(bt, el("b", null, "Surprise "), bannerText(ev)); b.appendChild(bt); } b.tabIndex = 0; b.title = ev;
        b.onclick = () => select({k: "surprise", round: c - 1}); b.onkeydown = e => { if (e.key === "Enter") { e.stopPropagation(); select({k: "surprise", round: c - 1}); } };
        cell.appendChild(b);
      }
      add(board, cell);
    }
    add(board, el("div", "sbc"));
  }
  const sums = totalSums(), mx = Math.max(1e6, ...Object.values(sums).map(Math.abs));
  const lane = (name, side, slim) => { const l = el("div", "lane" + (slim ? " slim" : "")); add(l, el("b", null, name)); if (side) add(l, el("span", "side", side)); return l; };
  LANES.forEach(([gname, acts]) => {
    add(board, el("div", "grp", gname));
    acts.forEach(([id, short]) => {
      let side = ""; for (const r of R) { const x = reactionOf(r, id); if (x && x.side) { side = x.side; break; } }
      add(board, lane(short, side));
      for (let c = 1; c <= TOTAL; c++) add(board, cellNode(c, id, ACTORS.indexOf(id), R[c - 1]));
      add(board, totalCell(id, sums, mx));
    });
  });
  add(board, lane("Vireon (you)", "your move and responses", true));
  for (let c = 1; c <= TOTAL; c++) add(board, vireonCell(c, R[c - 1]));
  add(board, totalCell("vireon", sums, mx));
  { const bl = el("div", "trow lab base", "Less: doing nothing"); bl.title = BASE_TIP; add(board, bl); }
  for (let c = 1; c <= TOTAL; c++) {
    const t = el("div", "trow base"); t.title = BASE_TIP;
    if (bothDone(c) && holdOf(R[c - 1]) != null) add(t, eur(holdOf(R[c - 1])));
    add(board, t);
  }
  { const bt = baseTotal(), t = el("div", "trow base"); t.title = BASE_TIP; if (bt != null) add(t, eur(bt)); add(board, t); }
  add(board, el("div", "trow lab", "Euros vs doing nothing, after the round"));
  let lastV = null;
  for (let c = 1; c <= TOTAL; c++) {
    const r = R[c - 1], t = el("div", "trow v");
    if (r && r.euro_vs_hold != null && !revealing(c)) {
      lastV = r.euro_vs_hold; add(t, el("div", "tv", null)); t.firstChild.appendChild(eur(r.euro_vs_hold));
      const tr = el("div", "tr"); add(tr, "this round ", eur(thisRound(c - 1))); tr.title = "This round: the column's cells minus the doing-nothing row"; add(t, tr);
    }
    add(board, t);
  }
  { const t = el("div", "trow v"), o = g && g.outcome;
    if (lastV != null || o) { const v = o && o.vs_hold_eur != null ? o.vs_hold_eur : lastV; const tv = el("div", "tv"); tv.appendChild(eur(v)); add(t, tv, el("div", "tr", o ? "result" : "so far")); }
    add(board, t); }
  area.appendChild(board);
}

function renderMobileBoard(area) {
  const g = S.game, R = rounds(), wrap = el("div");
  const row = (nm, c2, node, onclick, sel) => { const m = el("div", "mr" + (sel ? " sel" : "")); add(m, el("div", "nm", nm), node); if (onclick) m.onclick = onclick; return m; };
  for (let c = 1; c <= TOTAL; c++) {
    const r = R[c - 1], card = el("section", "rcard");
    const h = el("h3"); card.dataset.round = c;
    if (inProgress(c)) {
      const q = g.status === "queued" && g.queue_position > 0;
      h.textContent = "Round " + c + " · " + (q ? ordinal(g.queue_position) + " in line" : "playing · " + mmss((Date.now() - S.t0) / 1000));
    } else {
      h.textContent = "Round " + c; if (r && !revealing(c)) { add(h, "  "); add(h, eur(r.euro_vs_hold || 0)); h.onclick = () => select({k: "round", round: c}); }
    }
    add(card, h);
    if (r && !revealing(c) && noEffect(r) > 0) add(card, el("div", "rsub small muted", noEffect(r) + " of " + ACTORS.length + " with no priced effect"));
    const pe = c > 1 && !revealing(c - 1) ? surpriseOf(R[c - 2]) : "";
    if (pe) { const sb = el("div", "sbanner m"); { const bt = el("span", "bt"); add(bt, el("b", null, "Surprise "), bannerText(pe)); sb.appendChild(bt); } sb.onclick = () => select({k: "surprise", round: c - 1}); add(card, sb); }
    if (r || inProgress(c)) {
      ACTORS.forEach((a, i) => {
        const nm = SHORT[a];
        if (!r || !shown(c, i)) { add(card, row(nm, c, el("div", "g muted", nm + " is deciding…"))); return; }
        const x = reactionOf(r, a), gi = gist(x), sum = sumRows(rowsFor(r, a));
        const body = el("div", "g"); add(body, gi.text, gi.more > 0 ? " +" + gi.more + " more" : "", el("br"), eur(sum, "ce"));
        add(card, row(nm, c, body, () => select({k: "cell", round: c, actor: a}), S.sel && S.sel.k === "cell" && S.sel.round === c && S.sel.actor === a));
      });
      const known = (c === 1 || g.responses.length >= c - 1);
      if (known) { const b = el("div", "g"); b.textContent = c === 1 ? moveShort(g.move) : splitOption(vireonText(c)).label; if (r && !revealing(c)) add(b, el("br"), eur(sumRows(rowsFor(r, "vireon")), "ce")); add(card, row("Vireon (you)", c, b, () => select({k: "vireon", round: c}), S.sel && S.sel.k === "vireon" && S.sel.round === c)); }
      if (r && bothDone(c) && holdOf(r) != null) { const bb = el("div", "g"); add(bb, eur(holdOf(r), "base"), " ", el("span", "muted", "this round " ), eur(thisRound(c - 1))); const m = row("Less: doing nothing", c, bb); m.classList.add("basem"); m.title = BASE_TIP; m.style.cursor = "default"; add(card, m); }
    } else add(card, row("", c, el("div", "g muted", "to play")));
    add(wrap, card);
  }
  const sums = totalSums(), card = el("section", "rcard"); add(card, el("h3", null, "Total over the rounds played"));
  const mx = Math.max(1e6, ...Object.values(sums).map(Math.abs));
  ACTORS.concat(["vireon"]).forEach(a => { if (sums[a] == null) return; const b = el("div", "g"); b.appendChild(eur(sums[a], "ce")); const m = row(a === "vireon" ? "Vireon (you)" : SHORT[a], 0, b, () => select({k: "total", actor: a}), S.sel && S.sel.k === "total" && S.sel.actor === a); add(card, m); });
  { const bt = baseTotal(); if (bt != null) { const bb = el("div", "g"); bb.appendChild(eur(bt, "base")); const m = row("Less: doing nothing", 0, bb); m.classList.add("basem"); m.title = BASE_TIP; m.style.cursor = "default"; add(card, m); } }
  add(wrap, card);
  area.appendChild(wrap);
}

/* chain connectors (brief 6.1): SVG paths in each round column's left gutter */
function validSteps(ch) { return ch.steps.filter((a, k) => LANE_IDS.has(a) && ch.steps.indexOf(a) === k); }
function mainChain(round) {
  let best = null;
  (round.chains || []).forEach(ch => {
    const st = validSteps(ch); if (st.length < 2) return;
    const v = Math.abs(sumRows(rowsFor(round, st[0])));
    if (!best || v > best.v) best = {v, first: st[0], n: st.length - 1};
  });
  return best;
}
function setsOff(round, actor) {
  const down = new Set();
  (round.chains || []).forEach(ch => { const st = validSteps(ch); if (st.length > 1 && st[0] === actor) st.slice(1).forEach(a => down.add(a)); });
  return down.size;
}
function setsOffTag(n) {
  const t = el("span", "tag so"); const ar = sv("svg", {width: 10, height: 10, viewBox: "0 0 10 10", "aria-hidden": "true"});
  sv("path", {d: "M1 1V6H8M5 3L8 6L5 9", fill: "none", stroke: "currentColor", "stroke-width": 1.4}, ar);
  add(t, ar, " sets off " + n); t.title = "This reaction sets off " + n + " other " + (n === 1 ? "reaction" : "reactions") + " in this round"; return t;
}
function chainsFor(round, actor) { return (round.chains || []).filter(ch => ch.steps.includes(actor)); }
function drawChains() {
  const board = $("board"); if (!board || S.mobile) return;
  const old = board.querySelector("svg.chains"); if (old) old.remove();
  const sel = S.sel; if (!sel || (sel.k !== "cell" && sel.k !== "vireon")) return;
  const c = sel.round, r = rounds()[c - 1]; if (!r || revealing(c)) return;
  const me = sel.k === "vireon" ? "vireon" : sel.actor;
  const br = board.getBoundingClientRect();
  const s = sv("svg", {class: "chains", width: board.scrollWidth, height: board.scrollHeight});
  const defs = sv("defs", {}, s);
  const mk = sv("marker", {id: "ar1", markerWidth: 7, markerHeight: 7, refX: 6, refY: 3.5, orient: "auto", markerUnits: "userSpaceOnUse"}, defs);
  sv("path", {d: "M0 0L7 3.5L0 7z", fill: "var(--accent)"}, mk);
  const at = a => { const n = board.querySelector(`.cell[data-c="${c}"][data-a="${a}"]`); if (!n) return null; const b = n.getBoundingClientRect(); return {x: b.left - br.left, y: b.top - br.top + b.height / 2}; };
  (r.chains || []).forEach(ch => {
    const st = validSteps(ch); if (st.length < 2 || !st.includes(me)) return;
    for (let k = 0; k < st.length - 1; k++) {
      const a = at(st[k]), b = at(st[k + 1]); if (!a || !b) continue;
      const xl = a.x + 19, dy = Math.abs(b.y - a.y), bow = Math.min(16, 5 + dy / 25), cx = xl - bow * 1.4;
      sv("path", {d: `M${xl} ${a.y}C${cx} ${a.y} ${cx} ${b.y} ${xl} ${b.y}`, fill: "none", stroke: "var(--accent)", "stroke-width": 2, "marker-end": "url(#ar1)"}, s);
    }
  });
  board.appendChild(s);
}

/* ---------- rail ---------- */
function railValues() {
  const g = S.game; if (!g) return [];
  if (S.reveal) return g.rounds.slice(0, S.reveal.round - 1).filter(r => r.euro_vs_hold != null).map(r => r.euro_vs_hold); // column still filling in: hold the previous values
  if (g.outcome && g.outcome.per_round && g.outcome.per_round.length) return g.outcome.per_round;
  return g.rounds.filter(r => r.euro_vs_hold != null).map(r => r.euro_vs_hold);
}
function renderRail() {
  const vals = railValues(), has = vals.length > 0, last = has ? vals[vals.length - 1] : 0;
  const bn = $("bignum"); bn.textContent = ""; bn.className = has ? "" : "zero";
  if (has) add(bn, eur(last)); else bn.textContent = "€0.0m · no move played yet";
  $("caption").textContent = "vs doing nothing · 24-month gross margin · computed by the ledger";
  const sw = $("swing"); sw.textContent = "";
  const W = 280, Hh = 90, L = 10, Rr = 58, T = 14, B = 62, pts = [0].concat(vals);
  const lo = Math.min(0, ...pts), hi = Math.max(0, ...pts), span = (hi - lo) || 1e6;
  const y = v => B - (v - (lo - span * 0.3)) / (span * 1.4) * (B - T);
  const x = i => L + i * (W - L - Rr) / 3;
  const s = sv("svg", {width: W, height: Hh, viewBox: `0 0 ${W} ${Hh}`, role: "img"}, sw);
  sv("title", {}, s).textContent = has ? "Result vs doing nothing after each round: " + vals.map(fm).join(", ") : "No rounds played yet";
  sv("line", {x1: L, x2: W, y1: y(0), y2: y(0), stroke: "var(--line)", "stroke-width": 1, "stroke-dasharray": "4 3"}, s);
  const dn = sv("text", {x: W, y: y(0) + 14, "text-anchor": "end", "font-size": 13, fill: "var(--ink3)", "font-family": "var(--sans)"}, s); dn.textContent = "doing nothing";
  if (has) {
    sv("polyline", {points: pts.map((v, i) => x(i) + "," + y(v)).join(" "), fill: "none", stroke: "var(--ink)", "stroke-width": 2, "stroke-linejoin": "round"}, s);
    sv("circle", {cx: x(0), cy: y(0), r: 3, fill: "var(--ink)"}, s);
    const n = pts.length - 1;
    sv("circle", {cx: x(n), cy: y(last), r: 6, fill: ink(last)}, s);
    const t = sv("text", {x: x(n) + 10, y: y(last) + 5, "font-size": 14, "font-weight": 600, fill: near0(last) ? "var(--ink3)" : ink(last), "font-family": "var(--sans)"}, s); t.textContent = fm(last);
  }
  ["R0", "R1", "R2", "R3"].forEach((t, i) => { const e = sv("text", {x: x(i), y: 86, "text-anchor": "middle", "font-size": 13, fill: "var(--ink3)", "font-family": "var(--sans)"}, s); e.textContent = t; });
  $("legend").textContent = "Hatched bars: simulated, not actual (computed by the ledger from AI-played reactions)";
  renderEval(vals);
}
/* evaluation bar: fixed scale of plus or minus 6m so games are comparable */
const EV = {max: 6e6, W: 100};
const evY = (v, c, half) => c - Math.max(-1, Math.min(1, v / EV.max)) * half;
function renderEval(vals) {
  const bar = $("evalbar"); if (S.mobile) { renderEvalH(vals); return; }
  const h = bar.clientHeight || 300, W = EV.W, has = vals.length > 0, last = has ? vals[vals.length - 1] : 0;
  let st = bar._ev;
  if (!st) {
    bar.textContent = "";
    const s = sv("svg", {width: W, height: h, viewBox: `0 0 ${W} ${h}`, role: "img"}, bar); st = bar._ev = {s};
    const t1 = sv("text", {x: 8, y: 16, "font-size": 13, "font-weight": 600, fill: "var(--ink)", "font-family": "var(--sans)"}, s); t1.textContent = "Score vs";
    const t2 = sv("text", {x: 8, y: 30, "font-size": 13, "font-weight": 600, fill: "var(--ink)", "font-family": "var(--sans)"}, s); t2.textContent = "doing nothing";
    st.track = sv("rect", {x: 50, width: 28, fill: "var(--bg)", stroke: "var(--line)", "stroke-width": 1}, s);
    st.zero = sv("line", {x1: 46, x2: 82, stroke: "var(--ink2)", "stroke-width": 1}, s);
    st.fill = sv("rect", {x: 50, width: 28, fill: "var(--gain)", class: "ef"}, s);
    st.hat = sv("rect", {x: 50, width: 28, fill: "url(#hatch)", class: "ef"}, s);
    const lab = (txt, anchor) => { const t = sv("text", {x: 44, "text-anchor": "end", "font-size": 13, fill: anchor, "font-family": "var(--sans)"}, s); t.textContent = txt; return t; };
    st.better = lab("Better", "var(--ink2)"); st.worse = lab("Worse", "var(--ink2)");
    st.dn1 = lab("doing", "var(--ink3)"); st.dn2 = lab("nothing", "var(--ink3)");
    st.ticks = [1, 2, 3].map(i => ({l: sv("line", {x1: 78, x2: 84, stroke: "var(--ink)", "stroke-width": 1.5}, s), t: (() => { const t = sv("text", {x: 86, "font-size": 13, fill: "var(--ink3)", "font-family": "var(--sans)"}, s); t.textContent = "R" + i; return t; })()}));
    st.bub = sv("g", {class: "ebub"}, s); st.bubr = sv("rect", {x: -29, y: -10, width: 58, height: 20, rx: 4, fill: "var(--bg)", stroke: "var(--line)"}, st.bub);
    st.bubt = sv("text", {x: 0, y: 5, "text-anchor": "middle", "font-size": 14, "font-weight": 600, "font-family": "var(--sans)"}, st.bub);
  }
  const T = 46, B = h - 8, c = (T + B) / 2, half = (B - T) / 2 - 4;
  st.s.setAttribute("height", h); st.s.setAttribute("viewBox", `0 0 ${W} ${h}`);
  st.track.setAttribute("y", T); st.track.setAttribute("height", B - T);
  st.zero.setAttribute("y1", c); st.zero.setAttribute("y2", c);
  const len = has ? Math.abs(Math.max(-1, Math.min(1, last / EV.max))) * half : 0;
  const y0 = last >= 0 ? c - len : c;
  st.fill.style.y = y0 + "px"; st.fill.style.height = len + "px"; st.hat.style.y = y0 + "px"; st.hat.style.height = len + "px";
  st.fill.setAttribute("fill", last >= 0 ? "var(--gain)" : "var(--loss)");
  st.better.setAttribute("y", T + 12); st.worse.setAttribute("y", B - 4); st.dn1.setAttribute("y", c - 3); st.dn2.setAttribute("y", c + 10);
  st.ticks.forEach((tk, i) => { const v = vals[i], vis = v != null; const y = vis ? evY(v, c, half) : c; tk.l.setAttribute("y1", y); tk.l.setAttribute("y2", y); tk.t.setAttribute("y", y + 4); tk.l.style.display = tk.t.style.display = vis ? "" : "none"; });
  if (has) {
    const tipY = last >= 0 ? c - len : c + len, by = last >= 0 ? tipY - 14 : tipY + 14;
    st.bub.style.display = ""; st.bub.style.transform = `translate(64px, ${Math.max(T + 12, Math.min(B - 12, by))}px)`;
    st.bubt.textContent = fm(last); st.bubt.setAttribute("fill", near0(last) ? "var(--ink3)" : ink(last));
  } else st.bub.style.display = "none";
}
function renderEvalH(vals) {
  const box = $("evalh"); box.textContent = ""; const w = Math.max(200, box.clientWidth || 340), has = vals.length > 0, last = has ? vals[vals.length - 1] : 0;
  const s = sv("svg", {width: w, height: 26, viewBox: `0 0 ${w} 26`, role: "img"}, box), c = w / 2, half = w / 2 - 2;
  sv("rect", {x: 1, y: 3, width: w - 2, height: 10, fill: "var(--bg)", stroke: "var(--line)"}, s);
  if (has) { const len = Math.abs(Math.max(-1, Math.min(1, last / EV.max))) * half; const x0 = last >= 0 ? c : c - len, f = last >= 0 ? "var(--gain)" : "var(--loss)"; sv("rect", {x: x0, y: 3, width: len, height: 10, fill: f}, s); sv("rect", {x: x0, y: 3, width: len, height: 10, fill: "url(#hatch)"}, s); }
  sv("line", {x1: c, x2: c, y1: 0, y2: 16, stroke: "var(--ink2)", "stroke-width": 1}, s);
  [["Worse", 1, "start"], ["doing nothing", c, "middle"], ["Better", w - 1, "end"]].forEach(([t, x, a]) => { const e = sv("text", {x, y: 25, "text-anchor": a, "font-size": 13, fill: "var(--ink3)", "font-family": "var(--sans)"}, s); e.textContent = t; });
}

/* ---------- drawer ---------- */
function sec(d, label) { return add(d, el("div", "lbl", label)); }
function chipsOf(d, cites) {
  const w = el("div");
  (cites || []).forEach(k => {
    const c = el("span", "chip", String(k)); c.title = k; add(w, c);
  });
  return add(d, w);
}
function euroLines(d, rows) {
  const w = el("div", "rows");
  if (!rows.length) add(w, el("div", null, "No priced effect this round."));
  rows.forEach(r => { const l = el("div"); add(l, el("span", null, r.lever_label || r.lever), eur(+r.eur)); add(w, l); });
  return add(d, w);
}
function select(sel) {
  S.sel = (S.sel && JSON.stringify(S.sel) === JSON.stringify(sel)) ? S.sel : sel;
  render();
}
function renderDrawer() {
  const d = $("drawer"); d.textContent = ""; document.body.classList.toggle("dsheet", !!S.sel && S.mobile);
  const s = S.sel, R = rounds();
  if (!s) { add(d, el("p", "muted", "Click any reaction to see what it rests on.")); return; }
  if (S.mobile) { const b = el("button", "link", "Close"); b.onclick = () => { S.sel = null; render(); }; b.style.float = "right"; add(d, b); }
  if (s.k === "cell") {
    const r = R[s.round - 1], x = r && reactionOf(r, s.actor); if (!r) return;
    add(d, el("h3", null, ((x && x.actor_name) || SHORT[s.actor]) + " · Round " + s.round), el("span", "tag", "AI-generated reaction"));
    if (x) {
      add(d, el("p", null, x.reaction));
      if (x.why) { const p = el("p"); add(p, el("b", null, "Why: "), x.why); add(d, p); }
    }
    sec(d, "Euros (computed by the ledger):"); euroLines(d, rowsFor(r, s.actor));
    if (x && x.cites && x.cites.length) { sec(d, "Rests on:"); chipsOf(d, x.cites); }
    if (x && x.early_signal) { sec(d, "Signal to watch:"); add(d, el("div", "sigbox", x.early_signal)); }
    const ch = chainsFor(r, s.actor);
    if (ch.length) { sec(d, "Sets off:"); ch.forEach(c => add(d, el("p", null, c.description))); }
  } else if (s.k === "vireon") {
    add(d, el("h3", null, "Vireon (you) · Round " + s.round));
    const rep = S.game.mode === "replay" && s.round > 1;
    add(d, el("span", "tag", s.round === 1 ? "Your move" : rep ? "Recorded response" : "Your response"));
    add(d, el("p", null, s.round === 1 ? ((moveCfg(S.game.move) || {}).title || S.game.move) : vireonText(s.round)));
    if (s.round === 1) { const m = moveCfg(S.game.move); if (m && m.text) add(d, el("p", null, m.text)); }
    const r = R[s.round - 1]; if (r) { sec(d, "Euros (computed by the ledger):"); euroLines(d, rowsFor(r, "vireon")); }
    const ch = r ? chainsFor(r, "vireon") : []; if (ch.length) { sec(d, "Sets off:"); ch.forEach(c => add(d, el("p", null, c.description))); }
  } else if (s.k === "surprise") {
    const r = R[s.round - 1]; if (!r) return; const sd = r.surprise_detail || {}; if (!(sd.event || r.surprise)) return;
    add(d, el("h3", null, "Surprise drawn in round " + s.round + (s.round < TOTAL ? ", shapes round " + (s.round + 1) : "")), el("span", "tag sig", "Surprise"));
    add(d, el("p", null, sd.event || r.surprise));
    if (sd.plausible_because) { const p = el("p"); add(p, el("b", null, "Why it is plausible: "), sd.plausible_because); add(d, p); }
    if (sd.cites && sd.cites.length) { sec(d, "Rests on:"); chipsOf(d, sd.cites); }
    add(d, el("p", "muted", "A draw by the game master from the data, not a forecast."));
  } else if (s.k === "round") {
    const r = R[s.round - 1]; if (!r) return;
    add(d, el("h3", null, "Round " + s.round + " · the world after the reactions"), el("span", "tag", "AI-generated reaction"));
    add(d, el("p", null, r.world_update));
    if (r.euro_vs_hold != null) { const p = el("p"); add(p, "After the round: ", eur(r.euro_vs_hold), " vs doing nothing (computed by the ledger)."); add(d, p); }
    const ev = surpriseOf(r);
    if (ev) { sec(d, "Surprise drawn after this round:"); add(d, el("p", null, ev)); const sd = r.surprise_detail || {}; if (sd.plausible_because) { const p = el("p"); add(p, el("b", null, "Why it is plausible: "), sd.plausible_because); add(d, p); } add(d, el("p", "muted", "A draw by the game master from the data, not a forecast.")); }
  } else if (s.k === "total") {
    const nm = s.actor === "vireon" ? "Vireon (you)" : SHORT[s.actor];
    add(d, el("h3", null, nm + " · all rounds played"));
    sec(d, "Euros (computed by the ledger):");
    const w = el("div", "rows");
    R.forEach((r, i) => rowsFor(r, s.actor).forEach(x => { const l = el("div"); add(l, el("span", null, "Round " + (i + 1) + ": " + (x.lever_label || x.lever)), eur(+x.eur)); add(w, l); }));
    { const o = S.game.outcome; if (s.actor === "vireon" && o && o.final_response_eur != null) { const l = el("div"); add(l, el("span", null, "Final response, after round " + TOTAL + " (no column)"), eur(+o.final_response_eur)); add(w, l); } }
    if (!w.childNodes.length) add(w, el("div", null, "No priced effect."));
    add(d, w);
    const t = totalSums()[s.actor]; if (t != null) { const p = el("p"); add(p, el("b", null, "Total: "), eur(t)); add(d, p); }
  } else if (s.k === "findings") {
    const o = S.game.outcome; if (!o) return;
    add(d, el("h3", null, "What the debrief found"));
    if (o.hold_baseline_eur != null && o.vs_hold_eur != null) { const p = el("p"); add(p, "Move rows ", eur(o.move_sum_eur), " minus the doing-nothing baseline ", eur(o.hold_baseline_eur), " = ", eur(o.vs_hold_eur), o.reconciles ? "" : " (the rows do not add up; treat with caution)", " (computed by the ledger)."); add(d, p); }
    o.findings.slice(0, 5).forEach(f => { const p = el("p"); add(p, el("span", "tag", findingKind(f.kind)), " ", f.finding); add(d, p); });
  } else if (s.k === "finding") {
    const o = S.game.outcome, f = o && o.findings[s.i]; if (!f) return;
    add(d, el("h3", null, "What the debrief found"), el("span", "tag", f.kind || "Finding"));
    add(d, el("p", null, f.finding));
    if (f.euro_impact) add(d, el("p", "muted", "Euro impact: " + f.euro_impact));
  }
}

/* ---------- action bar ---------- */
function btn(label, cls, fn) { const b = el("button", "btn" + (cls ? " " + cls : ""), label); b.type = "button"; if (fn) b.onclick = fn; return b; }
const recordedPick = () => { const g = S.game; return g && g.mode === "replay" && g.replay_picks ? g.replay_picks[Math.min(g.rounds_done - 1, g.replay_picks.length - 1)] : 0; };
function abSignature() {
  const g = S.game, p = phase();
  return [p, g && g.id, g && g.rounds_done, g && g.finished, g && g.status, S.err && S.err.msg, S.pickMove, g && g.status === "queued" ? g.queue_position : "", p === "busy" ? "" : ""].join("|");
}
function renderActionBar() {
  const sig = abSignature(); if (sig === S.abSig && phase() !== "busy") return; S.abSig = sig;
  const bar = $("actionbar"); bar.textContent = "";
  const g = S.game, p = phase();
  if (p === "picker") {
    const grid = el("div", "ab-grid"), left = el("div");
    const note = capReached() ? "Live play is off: the demo's spend cap is reached. Watch the recorded game." : isReplayOnly() ? "Live play is off here, so this plays the recorded game from stored model outputs." : "Live play: real model calls, about 1 minute per round.";
    add(left, el("div", "muted", note));
    const side = el("div", "ab-side"); const go = btn(capReached() ? "Watch the recorded game" : "Play round 1", "primary", () => startGame(isReplayOnly())); go.id = "primary"; add(side, go);
    if (!isReplayOnly() && S.cfg) add(side, btn("Watch the recorded game", "", () => startGame(true)));
    add(grid, left, side); bar.appendChild(grid);
  } else if (p === "pickererr") {
    const grid = el("div", "ab-grid"), left = el("div", "amberbox", S.err.msg); const side = el("div", "ab-side");
    const go = btn("Watch the recorded game", "primary", () => startGame(true)); go.id = "primary"; add(side, go);
    add(grid, left, side); bar.appendChild(grid);
  } else if (p === "error") {
    const gone = S.err.kind === "gone", grid = el("div", "ab-grid"), left = el("div", "amberbox", gone ? "The server no longer has this game (it may have restarted). Start again with the same move, or watch the recorded game." : "This round failed: " + S.err.msg), side = el("div", "ab-side");
    const go = gone ? btn("Start again", "primary", retry) : btn(S.err.kind === "net" ? "Try again" : "Try the round again", "primary", retry); go.id = "primary"; add(side, go, btn("Watch the recorded game", "", () => startGame(true)));
    add(grid, left, side); bar.appendChild(grid);
  } else if (p === "busy") {
    const row = el("div", "busy"), msg = el("div", "msg"), closing = g.rounds_done >= TOTAL;
    const el_s = mmss((Date.now() - S.t0) / 1000);
    if (g.status === "queued" && g.queue_position > 0) msg.textContent = "Their move: " + ordinal(g.queue_position) + " in line · about 1 minute per round";
    else if (closing) msg.textContent = "Finishing the game and pricing the outcome… " + el_s;
    else msg.textContent = "Their move: 8 actors are deciding… " + el_s + (g.mode === "replay" ? " (replaying stored model outputs)" : "");
    add(row, msg); bar.appendChild(row);
  } else if (p === "choose") renderChooser(bar);
  else if (p === "outcome") renderOutcomeBar(bar);
  if (mqP.matches) phoneBar(bar, p);
}
/* phone (<=700px): only the primary button (and the one-line instruction) stays pinned; everything else flows with the page */
function phoneBar(bar, p) {
  if (p === "busy") { const b = bar.querySelector(".busy"); if (b) b.classList.add("stickyab"); return; }
  if (p === "choose") { const h = bar.querySelector(".chead"); if (h) h.classList.add("stickyab"); return; }
  const go = $("primary"); if (!go) return;
  const w = el("div", "stickyab"); w.appendChild(go); bar.appendChild(w);
}
/* phone: show the latest round played, not round 1 */
function scrollLatest() {
  if (!mqP.matches || !S.game) return;
  const n = Math.min(Math.max(S.game.rounds.length, 1), TOTAL);
  const go = () => {
    const card = document.querySelector('#boardarea .rcard[data-round="' + n + '"]'); if (!card) return;
    const top = $("top").offsetHeight + $("rail").offsetHeight + 4;
    scrollTo({top: Math.max(0, card.getBoundingClientRect().top + scrollY - top), behavior: "auto"});
  };
  requestAnimationFrame(() => requestAnimationFrame(go));
}
function renderChooser(bar) { if (mqC.matches) return renderChooserC(bar); return renderChooserW(bar); }
function chooseHead(last, N, rep) {
  const label = last ? "Finish the game" : "Play round " + (N + 1);
  const t = last
    ? (rep ? "Round " + TOTAL + " played. Replay uses the recorded final response; " + label + " prices it and shows the result"
           : "Last move: choose Vireon’s final response; " + label + " prices it and shows the result")
    : "Your move: choose how Vireon responds, then press " + label;
  const h = rep ? "press 1–4 · replay plays the recorded responses" : "press 1–4";
  // phone (<=700px): the instruction must fit one line in the sticky bar
  const pt = mqP.matches ? (last ? (rep ? "Replay plays the recorded final response" : "Choose Vireon’s final response") : "Choose how Vireon responds") : t;
  return {label, t: pt, h: mqP.matches || (last && rep) ? "" : h};
}
function renderChooserW(bar) {
  const g = S.game, N = g.rounds_done, last = N >= TOTAL, opts = (g.options || []).slice(0, 3), rep = g.mode === "replay", rp = recordedPick();
  if (S.choiceFor !== N + ":" + g.id) { S.choiceFor = N + ":" + g.id; S.choice = rep ? rp : 0; S.own = ""; }
  const wrap = el("div", "chooser"), head = el("div", "chead"), hl = el("div", "hl"), ch = chooseHead(last, N, rep);
  const go = btn(ch.label, "primary", () => submitResponse()); go.id = "primary";
  add(hl, el("span", "t", ch.t), ch.h ? el("span", "hint", ch.h) : null);
  add(head, hl, go); add(wrap, head);
  const cards = el("div", "cards"), els = [];
  const mkCard = (key, val) => {
    const c = el("label", "card"), inp = el("input"); inp.type = "radio"; inp.name = "resp"; inp.value = val; inp.className = "sr";
    const chk = sv("svg", {width: 16, height: 16, viewBox: "0 0 16 16", class: "chk", "aria-hidden": "true"}); sv("path", {d: "M3 8.5L6.5 12L13 4.5", fill: "none", stroke: "var(--accent)", "stroke-width": 2.2}, chk);
    add(c, inp, el("span", "key", key), chk); c.dataset.v = val; return {c, inp};
  };
  opts.forEach((o, i) => {
    const {c, inp} = mkCard(String(i + 1), String(i + 1)), sp = splitOption(o.response);
    add(c, el("div", "cl", sp.label)); if (sp.rest) add(c, el("div", "cr", sp.rest)); c.title = o.response;
    if (rep && rp === i + 1) add(c, el("span", "tag recd", "Recorded"));
    if (rep && rp !== i + 1) { c.className += " dis"; inp.disabled = true; add(c, el("div", "livenote", LIVE_ONLY)); }
    inp.onchange = () => { S.choice = i + 1; sync(); };
    els.push(c); add(cards, c);
  });
  const own = mkCard("4", "own"), ta = el("textarea"); ta.rows = 2; ta.maxLength = (S.cfg && S.cfg.max_text) || 300; ta.value = S.own; ta.setAttribute("aria-label", "Write your own response"); ta.placeholder = rep ? LIVE_ONLY : "Write your own";
  const cnt = el("div", "cnt", ta.value.length + " / " + ta.maxLength);
  add(own.c, el("div", "cl", "Write your own"), ta, cnt);
  if (rep) { own.c.className += " dis"; own.inp.disabled = true; ta.disabled = true; own.c.title = LIVE_ONLY; ta.placeholder = "Not available in replay"; add(own.c, el("div", "livenote", LIVE_ONLY)); }
  own.inp.onchange = () => { S.choice = "own"; sync(); };
  ta.onfocus = () => { S.choice = "own"; sync(); };
  ta.oninput = () => { S.own = ta.value; cnt.textContent = ta.value.length + " / " + ta.maxLength; sync(); };
  els.push(own.c); add(cards, own.c); add(wrap, cards);
  bar.appendChild(wrap);
  S.focusOwn = () => { if (!ta.disabled) { own.inp.checked = true; S.choice = "own"; sync(); ta.focus(); } };
  function sync() {
    els.forEach(c => { const on = String(S.choice) === c.dataset.v; c.classList.toggle("on", on); c.querySelector("input").checked = on; });
    go.disabled = !(S.choice === "own" ? S.own.trim() : S.choice >= 1);
  }
  sync();
}
function submitResponse() {
  if (phase() !== "choose") return;
  const g = S.game, rep = g.mode === "replay";
  let body = {};
  if (!rep) { if (S.choice === "own") { if (!S.own.trim()) return; body = {free_text: S.own.trim()}; } else if (S.choice >= 1) body = {pick: S.choice}; else return; }
  else if (!(S.choice === "own" ? S.own.trim() : S.choice >= 1)) return;
  playRound(body);
}
function renderChooserC(bar) {
  const g = S.game, N = g.rounds_done, last = N >= TOTAL, opts = (g.options || []).slice(0, 3), rep = g.mode === "replay", rp = recordedPick();
  if (S.choiceFor !== N + ":" + g.id) { S.choiceFor = N + ":" + g.id; S.choice = rep ? rp : 0; S.own = ""; S.ownOpen = false; }
  const wrap = el("div", "chooser cc"), hl = el("div", "hl"), ch = chooseHead(last, N, rep);
  const go = btn(ch.label, "primary", () => submitResponse()); go.id = "primary";
  const tx = el("div", "htx"); add(tx, el("span", "t", ch.t), ch.h ? el("span", "hint", ch.h) : null);
  add(hl, tx, go); add(wrap, hl);
  const chips = el("div", "chips");
  const mk = (key, txt, full, i) => { const b = el("button", "chipb"); b.type = "button"; add(b, el("span", "key", key), el("span", "ct", txt)); b.title = full; b.dataset.v = i; return b; };
  const bs = [];
  if (S.ownOpen && !rep) {
    const inp = el("input"); inp.type = "text"; inp.className = "ownin"; inp.maxLength = (S.cfg && S.cfg.max_text) || 300; inp.value = S.own; inp.placeholder = "Write your own response (Esc to go back)"; inp.setAttribute("aria-label", "Write your own response");
    const cnt = el("span", "cnt", inp.value.length + " / " + inp.maxLength);
    inp.oninput = () => { S.own = inp.value; S.choice = "own"; cnt.textContent = inp.value.length + " / " + inp.maxLength; go.disabled = !S.own.trim(); };
    add(chips, el("span", "key", "4"), inp, cnt); setTimeout(() => inp.focus(), 0);
    S.choice = "own";
  } else {
    opts.forEach((o, i) => { const b = mk(String(i + 1), o.response, o.response, String(i + 1)); if (rep && rp === i + 1) { b.className += " rec"; } if (rep && rp !== i + 1) { b.disabled = true; b.className += " dis"; b.title = o.response + " (" + LIVE_ONLY + ")"; } b.onclick = () => { S.choice = i + 1; sync(); }; bs.push(b); add(chips, b); });
    const ob = mk("4", rep ? "Write your own: live play only" : (S.own.trim() ? "Your own: " + S.own.trim() : "Write your own…"), rep ? LIVE_ONLY : "Write your own response", "own"); if (rep) { ob.disabled = true; ob.className += " dis"; }
    ob.onclick = () => { S.ownOpen = true; S.choice = "own"; S.abSig = ""; renderActionBar(); }; bs.push(ob); add(chips, ob);
  }
  add(wrap, chips); bar.appendChild(wrap);
  S.focusOwn = () => { if (!rep) { S.ownOpen = true; S.choice = "own"; S.abSig = ""; renderActionBar(); } };
  function sync() { bs.forEach(b => b.classList.toggle("on", String(S.choice) === b.dataset.v)); go.disabled = !(S.choice === "own" ? S.own.trim() : S.choice >= 1); }
  sync();
}
/* the euro chain of the result: after round N, the final response (no board column), result; and the reconciliation of the board */
function outcomeLines(o, g, compact) {
  const R = g.rounds, lastR = R[R.length - 1], vh = o.vs_hold_eur != null ? o.vs_hold_eur : o.move_sum_eur;
  const after = lastR && lastR.euro_vs_hold != null ? lastR.euro_vs_hold : null, fin = after != null ? vh - after : null;
  const l1 = el("div", "res1");
  if (after != null) add(l1, "After round " + R.length + " ", eur(after), " · final response ", eur(fin), " · Result ", eur(vh), el("span", "rec", compact ? " vs doing nothing" : " vs doing nothing over 24 months"));
  else add(l1, "Result ", eur(vh), el("span", "rec", " vs doing nothing over 24 months"));
  const l2 = el("div", "res2");
  if (o.hold_baseline_eur != null && o.vs_hold_eur != null) {
    add(l2, "Move rows ", eur(o.move_sum_eur), " minus the doing-nothing baseline ", eur(o.hold_baseline_eur), " = ", eur(o.vs_hold_eur), " · one play, not a forecast" + (compact ? "" : " · computed by the ledger"));
    if (!o.reconciles) add(l2, el("span", "amberbox", " The rows do not add up to the result; treat it with caution."));
  } else add(l2, "The doing-nothing baseline is not available, so the rows cannot be reconciled. · one play, not a forecast" + (compact ? "" : " · computed by the ledger"));
  return [l1, l2];
}
const againLabel = g => g.mode === "replay" ? "Replay the recorded game" : "Play again";
function renderOutcomeC(bar) {
  const g = S.game, o = g.outcome, row = el("div", "oc"), left = el("div", "ol");
  add(left, ...outcomeLines(o, g, true));
  const tg = btn(Math.min(o.findings.length, 5) + " findings", "", () => select({k: "findings"})); tg.className += " tgl";
  const go = btn(againLabel(g), "primary", () => startGame(g.mode === "replay", g.move)); go.id = "primary"; go.title = g.mode === "replay" ? "Replay shows the recorded game again; live play lets you choose other responses" : "Play again with other responses";
  const other = btn("Another move", "", () => { stopAll(); S.game = null; S.sel = null; S.err = null; S.pickMove = g.mode === "replay" ? S.pickMove : g.move; render(); }); other.title = "Test another move";
  const a = el("a", "btn", "Playbook"); a.href = "/playbook"; a.title = "Open the playbook";
  add(row, left, tg, go, other, a); bar.appendChild(row);
}
function renderOutcomeBar(bar) { if (mqC.matches) return renderOutcomeC(bar); return renderOutcomeW(bar); }
function renderOutcomeW(bar) {
  const g = S.game, o = g.outcome, grid = el("div", "ab-grid"), left = el("div"), side = el("div", "ab-side");
  add(left, ...outcomeLines(o, g));
  if (o.findings.length) {
    add(left, el("h3", null, "What the debrief found"));
    o.findings.slice(0, 5).forEach((f, i) => {
      const r = el("div", "find" + (S.sel && S.sel.k === "finding" && S.sel.i === i ? " sel" : ""));
      const tx = el("span", null, cut(f.finding, 140)); tx.title = f.finding; add(r, el("span", "tag", findingKind(f.kind)), tx);
      r.onclick = () => select({k: "finding", i}); r.tabIndex = 0; r.onkeydown = e => { if (e.key === "Enter") { e.stopPropagation(); select({k: "finding", i}); } };
      add(left, r);
    });
  }
  const go = btn(g.mode === "replay" ? "Replay the recorded game" : "Play again with other responses", "primary", () => startGame(g.mode === "replay", g.move)); go.id = "primary";
  if (g.mode === "replay") go.title = "Replay shows the recorded game again; live play lets you choose other responses";
  const a = el("a", "btn", "Open the playbook"); a.href = "/playbook";
  add(side, go, btn("Test another move", "", () => { stopAll(); S.game = null; S.sel = null; S.err = null; S.pickMove = g.mode === "replay" ? S.pickMove : g.move; render(); }), a);
  add(grid, left, side); bar.appendChild(grid);
}
function findingKind(k) { k = String(k || "").toLowerCase(); return k === "weakness" ? "Weakness" : k === "opportunity" ? "Opportunity" : k === "interaction" ? "Interaction" : (k ? k[0].toUpperCase() + k.slice(1) : "Finding"); }

/* ---------- game flow ---------- */
function stopAll() { clearInterval(S.pollT); clearInterval(S.revT); clearInterval(S.tickT); S.pollT = S.revT = S.tickT = null; S.reveal = null; S.busy = false; }
async function startGame(replay, moveId) {
  stopAll(); S.err = null; S.sel = null; S.game = null; S.seen = 0; S.busy = true; S.t0 = Date.now(); S.abSig = "";
  const move = moveId || S.pickMove;
  const body = replay ? {replay: true} : {move};
  S.game = {id: "", move: replay ? S.cfg.replay.move : move, mode: replay ? "replay" : "live", status: "queued", rounds: [], rounds_done: 0, responses: [], options: [], queue_position: 0, replay_picks: replay ? S.cfg.replay.picks : null, finished: false, outcome: null};
  render();
  const r = await api("/api/game", body);
  if (!r.ok) { S.game = null; S.busy = false; S.err = {kind: "start", status: r.status, msg: r.j.error || "Could not start the game.", canReplay: !!r.j.can_replay}; render(); return; }
  S.game = r.j; S.pickMove = r.j.move;
  playRound({});
}
async function playRound(body) {
  stopAll(); S.err = null; S.busy = true; S.t0 = Date.now(); S.lastBody = body; S.abSig = ""; startTick(); render();
  const r = await api("/api/game/" + S.game.id + "/round", body);
  if (!r.ok) { S.busy = false; clearInterval(S.tickT); S.err = isGone(r) ? goneErr() : {kind: "round", msg: r.j.error || "The server did not answer."}; render(); return; }
  ingest(r.j); startPoll(); render();
}
const isGone = r => r.status === 404 || /no such game/i.test((r.j && r.j.error) || "");
const goneErr = () => ({kind: "gone", msg: "no such game", replay: S.game ? S.game.mode === "replay" : isReplayOnly(), move: S.game ? S.game.move : S.pickMove});
function startTick() { clearInterval(S.tickT); S.tickT = setInterval(() => { if (phase() === "busy" && !S.reveal) { renderBoardArea(); renderActionBar(); drawChains(); } }, 1000); }
function startPoll() {
  clearInterval(S.pollT);
  S.pollT = setInterval(async () => {
    if (!S.game || !S.game.id) return;
    const r = await api("/api/game/" + S.game.id);
    if (!r.ok && isGone(r)) { stopAll(); S.fails = 0; S.err = goneErr(); render(); return; }
    if (!r.ok) { if (++S.fails >= 3) { stopAll(); S.fails = 0; S.err = {kind: "net", msg: "The server did not answer."}; render(); } return; }
    S.fails = 0; ingest(r.j);
    if (r.j.status === "idle") { S.busy = false; clearInterval(S.pollT); clearInterval(S.tickT); S.pollT = S.tickT = null; }
    render();
  }, 1000);
}
function ingest(g) {
  S.game = g;
  if (g.rounds.length > S.seen) { S.seen = g.rounds.length; startReveal(g.rounds.length); }
  if (g.error && g.status === "idle") { S.err = {kind: "round", msg: g.error}; S.busy = false; }
}
function startReveal(c) {
  clearInterval(S.revT); S.reveal = {round: c, k: 0}; setTimeout(scrollLatest, 0);
  S.revT = setInterval(() => {
    S.reveal.k++;
    if (S.reveal.k >= 9) { clearInterval(S.revT); S.revT = null; S.reveal = null; render(); scrollLatest(); return; }
    renderBoardArea(); drawChains();
  }, 120);
}
function retry() {
  const e = S.err; S.err = null;
  if (e.kind === "gone") return startGame(e.replay, e.move);
  if (e.kind === "start") return startGame(isReplayOnly());
  if (e.kind === "net") { S.busy = true; startPoll(); render(); return; }
  playRound(S.lastBody || {});
}

/* ---------- render ---------- */
function renderBoardArea() {
  const area = $("boardarea"), st = area.scrollTop; area.textContent = "";
  if (!S.game) { if (S.mobile) { const ml = el("div", "modeline small", $("modechip").textContent); if (isReplayOnly()) ml.className += " replay"; area.appendChild(ml); } renderPicker(area); }
  else if (S.mobile) { const ml = el("div", "modeline small", $("modechip").textContent); ml.className += S.game.mode === "replay" ? " replay" : ""; area.appendChild(ml); renderMobileBoard(area); }
  else renderBoard(area);
  area.scrollTop = st;
}
function render() {
  renderTop(); renderBoardArea(); renderActionBar(); renderRail(); renderDrawer();
  if (S.cfg && !S.game) renderDecide(); else if (S.cfg) markDecide();
  requestAnimationFrame(() => { fitChips(); drawChains(); });
}
/* compact response chips: show the whole sentence; if it still overflows its 4 lines, cut at a clause boundary (never mid-word); the tooltip keeps the full text */
function fitChips() {
  document.querySelectorAll("#actionbar .chipb .ct").forEach(ct => {
    const full = ct.dataset.full || (ct.dataset.full = ct.textContent);
    ct.textContent = full;
    if (ct.scrollHeight <= ct.clientHeight + 1) return;
    const fits = n => { ct.textContent = full.slice(0, n).trim() + "…"; return ct.scrollHeight <= ct.clientHeight + 1; };
    const cuts = []; for (let i = 8; i < full.length; i++) if (full[i] === " ") cuts.push(i);
    let lo = 0, hi = cuts.length - 1, best = 0;
    while (lo <= hi) { const m = (lo + hi) >> 1; if (fits(cuts[m])) { best = cuts[m]; lo = m + 1; } else hi = m - 1; }
    let clause = 0; for (const c of cuts) if (c <= best && /[.;:,]$/.test(full.slice(0, c))) clause = c;
    const n = clause >= best * 0.6 ? clause : best;
    ct.textContent = full.slice(0, n).replace(/[\s,;:.\-]+$/, "") + "…";
  });
}
function markDecide() { renderDecide(); }

/* ---------- keyboard ---------- */
document.addEventListener("keydown", e => {
  const t = e.target, typing = t && (t.tagName === "INPUT" && t.type === "text" || t.tagName === "TEXTAREA");
  if (e.key === "Escape") {
    // order: the open Decide panel (the top layer), then a typing box, then the drawer selection, then the chosen response
    if (!mqDock.matches && document.body.classList.contains("dopen")) { setDecide(false); return; }
    if (typing) { if (S.ownOpen) { S.ownOpen = false; S.abSig = ""; t.blur(); renderActionBar(); return; } t.blur(); return; }
    if (S.sel) { S.sel = null; render(); return; }
    if (phase() === "choose" && S.choice) { S.choice = 0; S.abSig = ""; renderActionBar(); }
    return;
  }
  if (typing && e.key === "Enter" && !e.shiftKey && !e.isComposing) { // Enter in the response box plays the round; Shift+Enter is a new line
    const b = $("primary"); e.preventDefault(); if (b && !b.disabled) b.click(); return;
  }
  if (typing || e.ctrlKey || e.metaKey || e.altKey) return;
  if ((e.key === "1" || e.key === "2" || e.key === "3" || e.key === "4") && phase() === "choose") {
    if (e.key === "4") { if (S.focusOwn) { e.preventDefault(); S.focusOwn(); } return; }
    const inp = document.querySelector(`#actionbar input[type=radio][value="${e.key}"]`);
    if (inp && !inp.disabled) { inp.checked = true; inp.dispatchEvent(new Event("change")); }
    const chip = document.querySelector(`#actionbar .chipb[data-v="${e.key}"]`);
    if (chip && !chip.disabled) chip.click();
    return;
  }
  if (e.key === "Enter" && t.tagName !== "BUTTON" && t.tagName !== "A") {
    const b = $("primary"); if (b && !b.disabled) { e.preventDefault(); b.click(); }
  }
});

/* ---------- decide pull-tab / phone ---------- */
const mqDock = matchMedia("(min-width:1501px)");
function setDecide(open) { const a = document.activeElement; if (a && a.id === "dtab") a.blur(); document.body.classList.toggle("dopen", !!open); $("dtab").setAttribute("aria-expanded", String(!!open)); setTimeout(drawChains, 220); }
function applyHash() { if (location.hash === "#decide") setDecide(true); }
$("dtab").onclick = () => setDecide(!document.body.classList.contains("dopen"));
addEventListener("hashchange", applyHash);
document.addEventListener("click", e => { if (!mqDock.matches && document.body.classList.contains("dopen") && !e.target.closest("#dwrap, #dtab")) setDecide(false); });
mqDock.addEventListener("change", () => setDecide(mqDock.matches));
const mqP = matchMedia("(max-width:800px)");
mqP.addEventListener("change", () => { S.abSig = ""; if (S.cfg) render(); });
const mqC = matchMedia("(max-width:1500px) and (min-width:801px)");
mqC.addEventListener("change", () => { S.abSig = ""; if (S.cfg) render(); });
const mq = matchMedia("(max-width:800px)");
function placeTab() { const t = $("dtab"); if (S.mobile) { const top = $("top"); if (t.parentNode !== top) top.insertBefore(t, top.querySelector(".seg")); } else if (t.parentNode !== $("dwrap")) $("dwrap").appendChild(t); }
function onMq() { S.mobile = mq.matches; placeTab(); S.abSig = ""; $("evalbar")._ev = null; if (S.cfg) render(); }
mq.addEventListener("change", onMq);
addEventListener("resize", () => { requestAnimationFrame(() => { fitChips(); drawChains(); renderRail(); }); });

/* ---------- init ---------- */
async function init() {
  S.mobile = mq.matches; placeTab(); setDecide(mqDock.matches); applyHash();
  S.cfg = {moves: [], live: true, replay: {move: "split", picks: [2, 1, 1]}, max_text: 300};
  render();
  const [c, d] = await Promise.all([api("/api/config"), api("/api/decide")]);
  if (c.ok) S.cfg = c.j;
  S.decide = d.ok ? d.j : null; S.dstate = d.ok ? "ready" : "error";
  const prop = S.decide && S.decide.headline.proposal_move;
  S.pickMove = isReplayOnly() ? S.cfg.replay.move : (prop && moveCfg(prop) ? prop : (S.cfg.moves[0] || {}).id);
  render();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => { fitChips(); drawChains(); });
}

/* ---------- fixture API (only with ?fixture=1) ---------- */
const fx = {g: null, failed: false, until: 0, pending: null};
function fxDelay() { return Q.get("fast") === "1" ? 300 : 2500; }
function fxState() {
  const g = fx.g; if (!g) return null;
  const now = Date.now();
  if (g.status !== "idle" && now >= fx.until) {
    if (g.status === "queued" && Q.get("queue")) { g.status = "running"; fx.until = now + fxDelay(); g.busyAt = now; }
    else {
      const n = g.rounds.length + 1;
      if (Q.get("fail") === String(n) && !fx.failed) { fx.failed = true; g.error = "The model call timed out after 60 seconds."; g.status = "idle"; if (g.responses.length >= n) g.responses.pop(); return g; }
      if (n > TOTAL) { g.finished = true; g.outcome = JSON.parse(JSON.stringify(FIXTURE.outcome)); g.status = "idle"; g.options = []; }
      else { g.rounds.push(JSON.parse(JSON.stringify(FIXTURE.rounds[n - 1]))); g.rounds_done = n; g.status = "idle"; }
    }
  }
  return g;
}
function fxPublic() {
  const g = fxState(), now = Date.now(), awaiting = g.status === "idle" && !g.finished && g.rounds.length > 0;
  return Object.assign({}, g, {rounds_done: g.rounds.length, options: awaiting ? g.rounds[g.rounds.length - 1].options : [], elapsed_s: g.status === "idle" ? 0 : (now - (g.busyAt || now)) / 1000, queue_position: g.status === "queued" ? +Q.get("queue") || 0 : 0});
}
async function fxApi(path, body) {
  await new Promise(r => setTimeout(r, 40));
  const ok = j => ({ok: true, status: 200, j: JSON.parse(JSON.stringify(j))});
  if (path === "/api/config") return ok(Object.assign({}, FIXTURE.config, {live: Q.get("replay") !== "1" && Q.get("cap0") !== "1"}, Q.get("cap0") === "1" ? {offline: false, cap_reached: true, spent_usd: FIXTURE.config.cap_usd} : {}));
  if (path === "/api/decide") return Q.get("nodecide") === "1" ? {ok: false, status: 404, j: {error: "decide.json not built"}} : ok(FIXTURE.decide);
  if (path === "/api/game") {
    if (Q.get("limit") === "1" && !body.replay) return {ok: false, status: 429, j: {error: "Limit: 3 live games per hour per visitor. Try the replay.", can_replay: true}};
    const rep = !!body.replay || Q.get("replay") === "1";
    fx.failed = false;
    fx.g = {id: "0123456789ab", move: rep ? "split" : body.move, seed: 1, mode: rep ? "replay" : "live", status: "idle", rounds: [], rounds_done: 0, total_rounds: TOTAL, options: [], responses: [], queue_position: 0, elapsed_s: 0, actors: FIXTURE.actors, outcome: null, error: "", finished: false, replay_picks: rep ? [2, 1, 1] : null};
    return ok(fxPublic());
  }
  const m = path.match(/^\/api\/game\/([0-9a-f]{12})(\/round)?$/);
  if (!m || !fx.g) return {ok: false, status: 404, j: {error: "no such game"}};
  if (!m[2]) return ok(fxPublic());
  if (Q.get("gone") === "1" && fx.g.rounds.length === 1) return {ok: false, status: 404, j: {error: "no such game"}};
  const g = fxState();
  if (g.status !== "idle") return {ok: false, status: 409, j: {error: "a round is already in progress"}};
  const n = g.rounds.length;
  if (n > 0) {
    if (g.mode === "replay") g.responses.push("option " + g.replay_picks[Math.min(n - 1, 2)] + " (recorded)");
    else if (body.free_text) g.responses.push(String(body.free_text).slice(0, 300));
    else if (body.pick >= 1 && body.pick <= 3) g.responses.push(g.rounds[n - 1].options[body.pick - 1].response);
    else return {ok: false, status: 400, j: {error: "pick an option or write a response"}};
  }
  g.error = ""; g.busyAt = Date.now();
  g.status = Q.get("queue") && n === 0 ? "queued" : "running"; fx.until = Date.now() + fxDelay();
  return {ok: true, status: 202, j: fxPublic()};
}

init();
})();
