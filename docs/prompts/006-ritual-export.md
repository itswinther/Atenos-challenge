# Lane 6: The leadership ritual, Atenos-format export, live seat and debrief page (v2.1 item 7)

**Goal:** answer "nobody yet knows how a leadership team would use it" concretely, and make the demo work in a 5 to 10 minute slot with no network.

**You own:** `sim/export.py`, `sim/live.py`, `sim/html_report.py`, `docs/RITUAL.md`, `runs/rit-*`, `evidence/ritual-*`.

**Steps**
1. **`docs/RITUAL.md`** (tracked, short, concrete): how a leadership team of 5 to 8 people, with a few weeks and 1 to 2 meetings, uses Counterplay. Ground it in the case: the people in `people.csv` and the meetings in `meetings.csv`. Cover three stages:
   - **The week before:** an overnight ensemble runs. Each executive reviews and corrects *their own* inside actor: the COO owns the operations actor, the CFO the ledger assumptions. Corrections are logged.
   - **In the meeting (60 min):** one live 3-round play in which the team takes Vireon's seat and picks each response, with the ledger in euros on screen and the comparison of alternatives.
   - **After:** tripwires and decision points are exported into the decision tracker, with owners and review dates.

   For each step, say which phrases of the brief it answers.
2. **`sim/export.py`:** turn a transcript's debrief into files in the case's own data model, written to `runs/<run_id>/export/`:
   - `assumptions.csv`
   - `instruments.csv`, with the same columns as `data/vireon/csv/instruments.csv` (holding, weakened and not_holding thresholds, cadence, look_at)
   - `decision_points.csv`, with an owner (mapped to the roles in `people.csv`), a due date and a signal

   Validate that the columns match the case files exactly.
3. **`sim/live.py`:** a terminal seat for a human in the loop, using `sim.engine.run(..., choose=callback)`.
   - After each round it shows the actors' reactions and the three options. The human picks one or types their own.
   - A `--script 1,3,2` flag picks the options non-interactively, for demos and tests.
   - Record one scripted run as `rit-live-sea-all-in-s1` (haiku, 3 rounds).
4. **`sim/html_report.py`:** one static, offline HTML page per transcript, with no external requests. It shows:
   - the move
   - the findings with their citations
   - the decision points and tripwires
   - the play, round by round
   - a simple inline-SVG euro waterfall, if the transcript has `world` / `waterfall` fields (the engine lane is adding them; see `sim/contract.py`)

   Render it for the existing `runs/sea-all-in-haiku-s1-r3` and for your live run. It must be readable on a laptop at a judging table: clear type, no clutter.
5. **Evidence:** write `evidence/ritual-<time>.md`, listing the files produced and the checks (the columns match, the page opens offline).

**Budget:** $0.30. **Done when:** RITUAL.md exists, the export matches the columns, the scripted live run is recorded, and the HTML renders for both runs.
