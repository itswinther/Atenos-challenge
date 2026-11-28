# Lane 3: Typed actions, world model and the euro waterfall (v2.1 item 3)

**Goal:** show compounding in euros. Each actor's reaction carries typed lever effects (`sim/contract.py`). A monthly world model turns lever timelines into gross margin over 24 months. Each round records the world state, and the report shows a waterfall of which actor's move moved the euros.

**You own:** `sim/engine.py`, `sim/ledger.py`, `sim/world.py`, `sim/report.py`, `runs/eng-*`, `evidence/engine-*`.

**Keep stable:**
- `sim/engine.run`'s signature and its existing keyword arguments (other lanes call it).
- `sim/world.py`'s two functions and their return keys, exactly as in `sim/contract.py`.
- `sim/ledger.py --check` passing (the brief's 31% to 18%).

**Steps**
1. **`sim/world.py`, the real model.** Every coefficient is either computed from the CSVs (cite the file in a comment) or a named ASSUMPTION constant at the top of the file, with a comment. Start from the monthly gross margin by market and product line in `revenue_margin_monthly.csv` (the last 12 months as the run-rate), then model:
   - **US separators and pumps:** duty and surcharge mechanics as in the ledger (duty and the 23% commission both apply to the invoiced value). Volume moves with us_win_rate_pct and us_volume_change_pct; hr_effort_index scales US volume.
   - **US service:** us_service_renewal_rate_pct times the contract value from the renewals files.
   - **Brno:** hours below the need delay separator revenue (orders from `us_separator_orders_open.csv`).
   - **SEA:** volume change and price vs local.
   - **Spearhead spend:** a cost (sea_spend_eur_m and us_spend_eur_m spread over the months). Its revenue effect uses ASSUMPTION parameters (ramp months, revenue per euro) that the policy lane can sweep.
   - **Sales effort:** sales_effort_sea_index scales the SEA effect.

   `baseline_levers()` reads today's values from the ledger. Keep it fast: pure Python, under 5 ms per call, because the policy lane will call it thousands of times.
2. **`sim/engine.py`:**
   - Extend the actor JSON with `lever_effects` (contract format). Validate them against LEVERS and keep invalid ones under `lever_effects_invalid`.
   - The control step may apply only levers an actor named in this round (the Snow Globe failure mode is control inventing moves). Flag any mismatch.
   - Add the company's own lever choices from its chosen response.
   - After each round, compute `t["rounds"][i]["world"]`; at the end, compute `t["waterfall"]`. Both exactly as in the contract.
3. **`sim/report.py`:** add a "Euros, round by round" section (2-year gross margin per round, the drivers, the waterfall as a table) and keep the existing sections.
4. **Record two new 3-round runs:** `run("sea-all-in", 3, 1, "haiku", run_id="eng-sea-all-in-s1")` and the same for "us-all-in" (`eng-us-all-in-s1`). Check that:
   - the waterfall sums to the total change within €1
   - at least 80% of lever effects are valid
   - trace is at least 90%
5. **Evidence:** write `evidence/engine-<time>.md` with:
   - the euro totals per round and per move
   - the validity rate of lever effects
   - a sensitivity line: the 2-year margin when each ASSUMPTION parameter is halved and doubled
6. **The verify run.** Your prompt changes invalidate the recorded run that `verify.sh` replays (`runs/sea-all-in-haiku-s1-r3`). Don't delete it. In "Requests to MAIN", give the new run id to switch the verify step to, and the exact new step lines (for example a world-model unit test).

**Budget:** $0.60. **Done when:** both runs are recorded with a world state per round and a waterfall, `sim/ledger.py --check` passes, and the evidence file is written.
