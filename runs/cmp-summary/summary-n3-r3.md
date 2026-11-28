# Alternatives compared under common random numbers

Each move played on seeds 1, 2, 3, 3 rounds, same 8 actors, actor and control model `anthropic/claude-haiku-5.5`. Only the move changes. Euros come from the deterministic world model when the engine writes it; recall is on the frozen answer key (written for the SEA proposal; judge `anthropic/claude-sonnet-5.5`). World model at summary time: real.

| Move | Plays | Findings per play | Key items faced (recall per seed) | Key items, plays that face each | Top recurring responses | 2-year gross margin, last round (median [min, max]) | vs no move, last round |
|---|---|---|---|---|---|---|---|
| sea-all-in | 3 | 11.0 | 6, 6, 4 of 9 | K1-incentives-us-tilted 3/3, K2-rebate-competes-for-budget 1/3, K3-tariff-reversal-unhedged 3/3, K4-brno-tripwire-already-fired 3/3, K5-us-installed-base-erosion 3/3, K6-competitors-respond 2/3, K9-capacity-pulled-from-home 1/3 | 3 of 3: Harbor Ridge: Harbor Ridge keeps pushing lifecycle service contracts to US accounts<br>3 of 3: Harbor Ridge: Harbor Ridge sends Vireon written terms on price protection and investment<br>3 of 3: Tallgrass Pump Works and other US local makers: Tallgrass holds US list prices through Q1 2027 | n/a (no world field in transcripts) | n/a |
| us-all-in | 3 | 10.3 | 6, 5, 6 of 9 | K1-incentives-us-tilted 2/3, K2-rebate-competes-for-budget 2/3, K3-tariff-reversal-unhedged 3/3, K4-brno-tripwire-already-fired 3/3, K5-us-installed-base-erosion 3/3, K6-competitors-respond 3/3, K7-price-premise-weakening 1/3 | 3 of 3: Harbor Ridge: Harbor Ridge conditions commitments on Vireon's written terms<br>3 of 3: Harbor Ridge: Harbor Ridge shifts price-protection and duty costs onto Vireon<br>3 of 3: Tallgrass Pump Works and other US local makers: Tallgrass and local makers hold list prices, no surcharge | n/a (no world field in transcripts) | n/a |
| split | 3 | 11.3 | 8, 5, 6 of 9 | K1-incentives-us-tilted 3/3, K2-rebate-competes-for-budget 3/3, K3-tariff-reversal-unhedged 2/3, K4-brno-tripwire-already-fired 3/3, K5-us-installed-base-erosion 3/3, K6-competitors-respond 2/3, K7-price-premise-weakening 1/3, K9-capacity-pulled-from-home 2/3 | 3 of 3: Harbor Ridge: Seeks control of joint deal desk for price-lost deals<br>3 of 3: Harbor Ridge: Insists US budget funds concessions and rebate placement<br>3 of 3: Tallgrass Pump Works and other US local makers: Tallgrass holds US list prices flat and skips matching Vireon | n/a (no world field in transcripts) | n/a |
| staged | 2 (+1 failed) | 11.0 | 6, 5 of 9 | K1-incentives-us-tilted 2/2, K2-rebate-competes-for-budget 1/2, K4-brno-tripwire-already-fired 2/2, K5-us-installed-base-erosion 2/2, K6-competitors-respond 1/2, K7-price-premise-weakening 1/2, K9-capacity-pulled-from-home 2/2 | 2 of 2: Harbor Ridge: Harbor Ridge demands price protection and rebate funding from Vireon<br>2 of 2: Harbor Ridge: Harbor Ridge sends dated written asks to Vireon with deadlines<br>2 of 2: Tallgrass Pump Works and other US local makers: Tallgrass holds US list price and refuses to cut against Vireon | n/a (no world field in transcripts) | n/a |

**Failed play, left out of the table:** staged seed 2: no parsable JSON object after 5 tries and repair (actor:operations:r2): Expecting value: line 1 column 1 (char 0)

## How to strengthen each (one LLM call over the debriefs; every line cites them)

### sea-all-in: Southeast Asia as the 2027 spearhead market (the sales director's proposal)
- **Biggest weakness:** The SEA spend is gated and deferred, with no staff and no internal owner, so the service proof utilities and the February tender need arrives too late. The gate is also circular, tied to a duty trigger that is far from the current reading. (cmp-sea-all-in-s1:F2, cmp-sea-all-in-s1:F3, cmp-sea-all-in-s1:F5, cmp-sea-all-in-s2:F7, cmp-sea-all-in-s1:F1)
- Fund the EUR 0.8M application-engineering line first, so named service staff and written local support terms exist before the February tender review. (cmp-sea-all-in-s1:S1, cmp-sea-all-in-s1:F11, cmp-sea-all-in-s2:F8)
- Gate the SEA budget on measurable SEA signals such as shortlist position, references and named staff, not only the US duty rate. (cmp-sea-all-in-s1:S2, cmp-sea-all-in-s1:F3)
- Name an internal SEA owner and align the incentive plan, with commission for SEA hires and an accelerator, before the budget is approved. (cmp-sea-all-in-s1:S3, cmp-sea-all-in-s1:F1, cmp-sea-all-in-s2:S2)
- Limit price protection to the four open accounts so US list price stays intact while the SEA budget is gated. (cmp-sea-all-in-s1:S4, cmp-sea-all-in-s1:F9)

### us-all-in: The US as the 2027 spearhead market
- **Biggest weakness:** A US-first recovery depends on price and delivery fixes that the EUR 6M cannot cover. The 15.1% duty leaves a EUR 620k margin gap, and Brno at 376 h against 400 h undermines the delivery promise, while SEA is left on flat quotas. (cmp-us-all-in-s1:F2, cmp-us-all-in-s1:F1, cmp-us-all-in-s2:F1, cmp-us-all-in-s3:F2, cmp-us-all-in-s3:F4)
- Decide Brno on 2026-12-05 from the 376 h reading, release tranche 1 only after that, and gate tranche 2 and the office lease to sustained 400 h weeks. (cmp-us-all-in-s1:S1, cmp-us-all-in-s3:S2, cmp-us-all-in-s3:F1)
- Fund Harbor Ridge protection only through written, capped terms on the four disputed orders, never as an outright discount, with written non-encroachment terms. (cmp-us-all-in-s1:S2, cmp-us-all-in-s2:S1, cmp-us-all-in-s3:S3, cmp-us-all-in-s3:F6)
- Reserve part of the EUR 6M for Southeast Asia service via the EUR 0.8M engineering line, since 0% duty and local service are unused advantages. (cmp-us-all-in-s1:S4, cmp-us-all-in-s1:F7, cmp-us-all-in-s3:F8)
- Re-weight the sales bonus away from Harbor Ridge bookings toward margin and Southeast Asia service milestones. (cmp-us-all-in-s1:S6, cmp-us-all-in-s3:S4, cmp-us-all-in-s3:F5)

### split: Split the 2027 spearhead budget: EUR 3.5M Southeast Asia, EUR 2.5M defending the US
- **Biggest weakness:** The EUR 2.5M US defence does not offset the EUR 620k margin gap, and Brno's 376 h shortfall gates both US shipments and SEA engineering. The EUR 3.5M SEA allocation also has no sales pull, since quotas are flat and bonuses are US-weighted. (cmp-split-s2:F2, cmp-split-s1:F1, cmp-split-s1:F4, cmp-split-s2:F5, cmp-split-s3:F1)
- Make Brno recovery the first gate: fund backfill and the Tampere transfer of 2604 before any US price term or ship date is issued. (cmp-split-s1:S1, cmp-split-s3:F5, cmp-split-s2:S1, cmp-split-s3:F7)
- Replace blanket price protection with named-deal or order-by-order terms, funded above a finance margin floor and netted against Harbor Ridge commission. (cmp-split-s1:S2, cmp-split-s2:S2, cmp-split-s2:F8, cmp-split-s2:F3)
- Give SEA sales pull: add an accelerator and commission for new SEA hires, and fund the EUR 3.5M against written service commitments. (cmp-split-s1:S4, cmp-split-s2:S4, cmp-split-s3:F7)
- Deliver the SEA RFI evidence by 2026-12-15 with named engineers, references and the contracted service network, before rivals lock utilities. (cmp-split-s1:S5, cmp-split-s3:F9, cmp-split-s1:F5)

### staged: Stage the 2027 spearhead budget: EUR 2.5M to Southeast Asia now, EUR 3.5M held to a February 2027 checkpoint
- **Biggest weakness:** The February checkpoint is effectively pre-decided because all tripwires are unmet, so the EUR 3.5M defaults to SEA. The SEA evidence arrives too late, the thresholds conflict across documents, and the trigger readings are stale. (cmp-staged-s1:F4, cmp-staged-s1:F5, cmp-staged-s1:F6, cmp-staged-s3:F4)
- Agree one duty threshold (5% or 6%) and refresh all trigger readings, including Brno and lost-on-price, before the checkpoint. (cmp-staged-s1:S2, cmp-staged-s3:S3, cmp-staged-s3:F4)
- Bring the checkpoint forward or add an interim review, so SEA references and service evidence arrive before the EUR 3.5M decision. (cmp-staged-s1:S7, cmp-staged-s1:F4)
- Name Singapore, Jakarta and HCMC service partners and engineers before 2026-12-31, and publish three references by end-January 2027. (cmp-staged-s1:S4, cmp-staged-s3:S8, cmp-staged-s3:F11)
- Make Brno at or above 400 hours an explicit release condition for the EUR 3.5M and add it to the checkpoint rule. (cmp-staged-s3:S2, cmp-staged-s3:F1)

**Across the plays:** The split holds up best because it funds a bounded US defence and a dated SEA test in parallel, rather than betting on one market or one gate, though it only works if Brno is fixed first and incentives are rebalanced; the staged checkpoint is largely pre-decided, and the US-first and SEA-first moves each leave a major region under-funded. (cmp-split-s1:F5, cmp-split-s2:F9, cmp-split-s1:S1, cmp-staged-s1:F4, cmp-us-all-in-s1:F4, cmp-sea-all-in-s1:F5)

Invalid citations dropped: 0.

## Per move: euros per round and recurring findings

### sea-all-in
- Euros per round: n/a (transcripts carry no `world` field yet)
- Finding in 3 of 3 plays: SEA sales incentives and ownership gap: no commission, no accelerator, no owner
- Finding in 3 of 3 plays: Gated SEA budget arrives after RFQ and tender deadlines, losing the window
- Finding in 3 of 3 plays: Duty revisit trigger far off; tariff-end odds keep US-first blocked
- Finding in 3 of 3 plays: 15% duty cuts US margin by about EUR 620k and deepens price protection losses
- Finding in 3 of 3 plays: Brno tripwire reads Armed on stale 410 h data while live hours are breached
- Finding in 3 of 3 plays: SEA edge rests on local service, references and stable rules, not price

### us-all-in
- Euros per round: n/a (transcripts carry no `world` field yet)
- Finding in 3 of 3 plays: Brno fitter shortfall and stale tripwire threaten US delivery dates
- Finding in 3 of 3 plays: 15.1% US duty persists, compressing separator margin and limiting tariff-end relief
- Finding in 3 of 3 plays: Harbor Ridge conditions retention on funded, written price protection and duty-sharing
- Finding in 3 of 3 plays: Price protection offered via service renewals rather than discounts to protect lapsing base
- Finding in 3 of 3 plays: Sales incentives and rebates reward Harbor Ridge US volume over Southeast Asia
- Finding in 3 of 3 plays: Southeast Asia lacks local service and references; cutting spend leaves SLA gap

### split
- Euros per round: n/a (transcripts carry no `world` field yet)
- Finding in 3 of 3 plays: Brno below tripwire gates US shipments and SEA engineering
- Finding in 3 of 3 plays: 15% duty cuts open separator margin by EUR 620k
- Finding in 3 of 3 plays: Written order-specific price terms hold US orders and renewals
- Finding in 3 of 3 plays: US-weighted incentives and shared envelope starve SEA allocation
- Finding in 3 of 3 plays: Harbor Ridge concessions and joint deal desk need margin limits
- Finding in 3 of 3 plays: SEA RFI gate by 2026-12-15 is the test for SEA spend

### staged
- Euros per round: n/a (transcripts carry no `world` field yet)
- Finding in 2 of 2 plays: Brno capacity shortfall blocks US ship dates and freed hours
- Finding in 2 of 2 plays: Unfunded price protection on US separator orders erodes margin
- Finding in 2 of 2 plays: Service retention and bundles, not discounts, hold US revenue
- Finding in 2 of 2 plays: SEA application engineering starved by Brno and Tampere staffing
- Finding in 2 of 2 plays: Sales and LTI incentives favour US over SEA allocation
- Finding in 2 of 2 plays: Checkpoint inputs stale and thresholds inconsistent across documents

