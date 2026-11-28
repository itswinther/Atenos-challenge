# Lane 2: Information asymmetry (v2.1 item 2)

**Goal:** each actor knows only what it would know. Measure whether the simulation then surfaces what the room doesn't know, against two baselines: god-view (all facts, the current 19/27) and leadership-view (the board pack a real meeting has).

**You own:** `sim/visibility.py`, `sim/actors.py`, `eval/baseline.py`, `runs/asym-*`, `evidence/asymmetry-*`.

**Steps**
1. **Visibility map.** In `sim/visibility.py`, implement `visible(fact, actor_id, view)` for the views "god", "silo" and "leadership" (see the module docstring and `sim/contract.py` VIEWS).
   - Classify every fact id from `sim.rag.facts()` as public, leadership (the board pack), or one or more silos. Classify by file, and for `events_log` by category.
   - Silos: sales_org, operations, harbor_ridge, us_customers, sea_customers, us_competitor, sea_competitor, trade_policy.
   - In "silo", an actor sees the public facts, its own silo, and what that kind of actor would plausibly know.
   - The leadership view is the meeting's board pack:
     - the proposal and the spearhead files
     - decisions, assumptions, instruments and instrument_readings (their own tracker)
     - the company profile and the revenue and margin summary
     - the tariff schedule and the market data
     - meetings, follow-ups and people
   - **Be fair:** the 2027 incentive plan is approved by leadership, so it belongs in the leadership view.
   - Write the full mapping, with a one-line reason per file, in the module docstring.
   - **Freeze the map before any scored run:** record its sha256 and the time in `evidence/asymmetry-map-freeze.txt`.
2. In `sim/actors.py`, add whatever actors need for visibility (for example their silo list). Keep the ids and the other fields unchanged.
3. In `eval/baseline.py`, add `--view god|leadership`. The default stays god, so the current output and its cache stay identical. Also add a `run(...)` that accepts a move dict and `as_of`. The leadership view gets only the leadership-visible facts. Keep the function signature backward compatible.
4. **Measure** on the frozen key `eval/answer_key.json` with `eval/score.py`: 3 seeds each, haiku, two new conditions.
   - The simulation with view "silo": `sim.engine.run("sea-all-in", 3, seed, "haiku", view="silo", run_id="asym-silo-s<seed>")`.
   - The baseline with the leadership view.

   The god-view numbers already exist (`runs/baseline-sea-all-in-haiku-s{1,2,3}` and `runs/sea-all-in-haiku-s{1,2,3}-r3`). Also trace the new runs with `eval/trace.py`.
5. **Evidence:** write `evidence/asymmetry-<time>.md` covering all four conditions (sim god, sim silo, baseline god, baseline leadership):
   - recall per seed
   - the items matched
   - the traced %
   - which key items each condition can even *see* under its view. This is a ceiling, so it explains a low score.

**Budget:** $0.80. **Done when:** the map is frozen, 3 seeds × 2 new conditions are scored, and the evidence file is written.
