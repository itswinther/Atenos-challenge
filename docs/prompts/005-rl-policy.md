# Lane 5: CRM calibration (ML), rule distillation, policy search (RL), held-out test (v2.1 items 6 and 8)

**Goal:** find the contingent plan with the highest expected 2-year gross margin, optimised across many ways the world can answer. Reaction probabilities are fitted on the CRM history wherever it exists (ML). Then test the frozen policy on the case's scripted future.

**You own:** `sim/calibrate.py`, `sim/distil.py`, `sim/policy.py`, `eval/heldout.py`, `tests/` (create it), `runs/pol-*`, `evidence/policy-*`, `evidence/calibration-*`, `evidence/heldout-*`.

**Steps**
1. **`sim/calibrate.py`: ML on the CRM.** Use standard-library logistic regression with a 1,000-draw bootstrap for 90% intervals. Fit two models:
   - the win probability of a closed US deal (`us_pipeline_deals.csv`) against the US price position at its close month (surcharge and duty by product line, from `price_position_monthly.csv`, `tariff_schedule.csv` and `us_duty_rate_eu_dosing_pumps_monthly.csv`), plus segment and product line
   - the lapse probability of a service contract (`us_service_contract_renewals.csv`) against discount_requested and annual value

   Report the coefficients, intervals and n, plus a held-out-by-time check: fit on deals closed up to 2026-06, test on later ones, and compare log loss with the base rate. If an interval spans zero, say "not calibrated" (kill criterion 7).
2. **`sim/distil.py`.** Turn transcripts into reaction rules `{id, actor, trigger, lever, change, start_month, p, source: "calibrated"|"elicited", n, interval, cites}`.
   - Read `lever_effects` from the transcripts (contract format). The engine lane is adding them now; until they exist, build a fixture transcript with lever effects in `tests/`.
   - p is how often the effect appears across plays of the same move (its recurrence). Calibrated rules take their p and size from step 1 instead.
3. **`sim/policy.py`: RL / policy search.**
   - **Decision tree.** Keep it small:
     - the allocation now: SEA all-in / US all-in / split / staged
     - decision points at month 3 and month 6, on observable signals: tariff-end probability, US duty, Brno hours, renewal rate, lost-on-price share
     - a US price response: hold / surcharge x% / protect key accounts
   - **World.** Use `sim.world.simulate` (the contract signature; the engine lane is replacing the stub now), plus sampled rules, plus exogenous risk. The risk is tariffs ending within 12 months, at the prediction-market probability *as of the case date* (`us_tariffs_end_probability_daily.csv`). Never use the scripted future.
   - **Search.** Run Monte Carlo rollouts, with either MCTS or tabular Q-learning over the discretised signals. Optimise against an ensemble: sample the rules per rollout instead of using one fixed set of actors (the Cournot pitfall).
   - **Output.** The best contingent plan, with its expected 2-year margin, P10 and P90. Compare it with the proposal's fixed plan (SEA all-in) and with "do nothing" (no spearhead spend), under common random numbers.
   - **Until the real world model lands,** develop against a clearly marked stub in `tests/`, and keep `sim/policy.py` calling `sim.world.simulate`.
4. **`eval/heldout.py`, written only after the policy is frozen.** First save the policy to `runs/pol-frozen.json`, with its sha256 and the time in `evidence/policy-freeze.txt`.
   - The test: score the frozen policy and the proposal on the scripted future from `data/vireon/csv/README.md`. In it, a tariff deal comes in January 2027 and US tariffs on EU goods end in February 2027, so duties return to the pre-2025 rows of `tariff_schedule.csv`.
   - The policy never sees this; only this file reads it.
5. **Stretch (item 8).** For a US price move, compare the competitor's simulated price reaction with a best response computed from the calibrated win-rate model, and flag cooperative drift (the Cournot paper).
6. **Evidence:** one file per step.

**Budget:** $0.40 (most of this lane is local compute). **Done when:**
- the calibration is reported with intervals and the time-split check
- the policy runs end to end, on the stub or the real world model, and outputs the plan, E[margin], P10 and P90 vs the proposal
- `tests/` has a runnable `python -I tests/test_policy.py`
