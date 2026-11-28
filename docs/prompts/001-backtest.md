# Lane 1: Backtest on past decisions (v2.1 item 1)

**Goal:** measure the brief's exact claim on dated cases. From data truncated at a past decision date, does the simulation foresee the responses that really came, and does it beat the single-prompt baseline given the same truncated data?

**You own:** the function `_known_on` in `sim/data.py` (plus new private helpers and constants next to it in `sim/data.py`; don't change the public functions), `eval/backtest.py`, `eval/backtest_keys.json`, `runs/bt-*`, `evidence/backtest-*`.

**Steps**
1. Implement `_known_on(name, rows, date)`. Hide the rows not known on `date`, *and* mask column values that leak later status:
   - Monthly tables: keep a month only if it ended before `date`.
   - Weekly: keep a week only if `week_start + 6 days < date`.
   - Quarterly: keep a quarter only if it ended before `date`.
   - Events, readings, decisions, deals, contracts and orders: by their own date column.
   - `decisions.csv`: drop the `tripwire_status_2026_11_23` column, and drop decisions with `decided_on` after `date`.
   - `assumptions.csv`: `latest_status` is unknown before the case date.
   - `us_separator_orders_open.csv`: `price_protection_requested` is unknown before 2026-10-22, and so is the status column.
   - `incentive_plan_2027.csv` (dated Dec 2026) and the spearhead files (Nov 2026): hidden before those dates.
   - `instrument_readings`: by `read_at`.

   Go through all 31 files and write one line per file in your evidence file saying how it is masked. Then probe for leaks: for each case date, grep the visible fact texts (`sim.rag.facts()` after `set_as_of`) for outcome words ("price protection", "84", "resign", "15%" from October) and show that none leak.
2. Build three cases, each a past decision as a move dict for `sim.engine.run(move_dict, ..., as_of=...)`:
   - "renew US service contracts at list price" (as_of 2026-06-30)
   - "hold US list prices through the tariff" (as_of 2026-07-15)
   - "assemble US separator orders in Brno" (as_of 2026-09-01)

   Write each move's text from `decisions.csv` (description, rationale) as it was known on that date.
3. **Before any run**, write `eval/backtest_keys.json`: for each case, the real responses that followed in the data, each with the date it became public and its source row. Examples:
   - Q3 renewals 84%, with three discount-requesting customers lapsing (2026-10-16)
   - tariff 5→15% (2026-10-21)
   - four customers ask for price protection (2026-10-22)
   - separator shipments pulled forward (2026-10-31)
   - two Brno fitters resign (2026-09-25)
   - hours below 400 from 2026-11-09

   Use only what the data shows. Record the file's sha256 and the time in `evidence/backtest-key-freeze.txt`.
4. Write `eval/backtest.py`. For each case:
   - Run the simulation (3 rounds, haiku, seeds 1 and 2, view "god", run ids `bt-<case>-s<seed>`) and the single-prompt baseline with the same as_of. You may call `eval/baseline.py`'s function with a move dict, or write your own baseline call in `eval/backtest.py` with the identical prompt. Don't edit `eval/baseline.py`; another lane owns it.
   - Score each run against the case key with the same judge approach as `eval/score.py` (Sonnet, temperature 0, mechanism match).
   - Report the responses foreseen, and the lead time in days (as_of to the real date) for each one foreseen.
   - Sanity checks: the key scored against itself gives all items; an empty set gives 0.
5. Evidence: write `evidence/backtest-<time>.md` with the table (case | sim seed 1 | sim seed 2 | baseline seed 1 | baseline seed 2 | lead times).

**Budget:** $1.00. **Done when:** 3 cases × 2 seeds × 2 conditions are scored, your probe finds no leak, and the evidence file is written.
