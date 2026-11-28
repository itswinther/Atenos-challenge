# How a leadership team uses Counterplay

The brief says: "Nobody yet knows how, or how a leadership team would use it." This is our answer for Vireon's own
team and calendar. The team is the six people in `people.csv`; the meeting is their existing 60-minute
`leadership-weekly` slot (`meetings.csv`). The move is the Sales Director's proposal to make Southeast Asia the 2027
spearhead market (`decisions.csv#spearhead-southeast-asia`, status *proposed*).

| Seat | Person (`people.csv`) | Owns in the rehearsal |
| --- | --- | --- |
| Chair | Elina Kallio, CEO | Runs the meeting; second reviewer of the sales-org actor (see below) |
| Finance | Mikko Saar, CFO | The ledger's assumptions (duty rates, margins) and the trade-policy actor; owns `us-tariff` in `assumptions.csv` |
| Commercial | Jonas Lehto, CCO | The Harbor Ridge, US competitor and US customer actors; owns "Hold US list prices" |
| Operations | Aino Niemi, COO | The operations actor (Brno hours, Tampere); owns `brno-hours` |
| Services | Oskari Laine, EVP Lifecycle Services | The service-renewal side of the US customer actor; owns `renewal-rate` |
| Proposer | Sales Director (presenter) | The sales-org and Southeast Asia actors; wrote the proposal |

## 1. The week before (Mon 23 Nov to Mon 30 Nov 2026): rehearse often and widely, then correct

*Answers:* "Teams rarely have time to rehearse that more than once, from more than a few perspectives. AI could change
how often and how widely it is done"; "a few weeks, partial information"; "Responses come from outside the company and
from inside it".

1. **Overnight ensemble.** The proposal and its alternatives (SEA all-in, US all-in, split, staged) are each played
   several times by 8 actors over 3 rounds (`sim/engine.py`; the ensemble and comparison lane). One play costs about
   $0.04 and 3.5 minutes on the cheap model. Each executive gets the offline page `runs/<run_id>/report.html`: findings
   with the data rows behind them, decision points, tripwires, and the play round by round.
2. **Each executive corrects their own actor.** Inside knowledge sits in silos, so the person who holds the silo
   checks the actor that speaks for it: Aino reads what the operations actor did with Brno's 376 hours a week; Mikko
   checks the duty and margin numbers the ledger used; Jonas checks whether Harbor Ridge would really put its 2027
   pipeline on hold. Each correction is one line: actor, round, what is wrong, the data row or fact that says so.
3. **Conflicts get a second reviewer.** Our recorded live play found that the Sales Director's bonus is 60% tied to
   US bookings while the proposal deprioritises the US (`incentive_plan_2027.csv#Sales leadership bonus`). The person
   who wrote the move should not be the only one calibrating the sales-org actor, so the CEO reviews it too.
4. **Re-run with the corrections** on Monday night. Only corrected plays go into the meeting pack.

*Built today:* ensemble of plays, cited findings, the HTML page. *Not built yet:* a correction form; corrections are
written by hand and applied to the actor briefs before the re-run.

## 2. In the meeting (Tue 1 Dec 2026, `leadership-weekly`, 60 minutes): the team takes Vireon's seat

*Answers:* "None plays out the back-and-forth: our move, their reaction, our response, the next surprise"; "one or two
meetings to decide"; "Effects that compound ... a small effect can grow far beyond the move that started it";
"6. Compare: the alternatives and how to strengthen each".

| Minutes | What happens | On screen |
| --- | --- | --- |
| 0 to 5 | The Sales Director states the move. | `sim/live.py` prints the move and today's ledger in euros: 11 open US separator orders, EUR 6.2M list, margin 31% at 5% duty vs 18% at 15%, 4 price-protection requests, Brno 376 h/week against 400 |
| 5 to 40 | **One live 3-round play.** After each round the screen shows what every actor did, the world update, the chains between reactions and the surprise coming next. The team argues and picks one of three drafted responses, or types its own. The next round's actors react to *the team's* choice, not the model's. | `python -I sim/live.py --move sea-all-in --rounds 3` |
| 40 to 50 | **Compare the alternatives** from the overnight ensemble: euros per plan (a range over plays), which responses each plan triggers, and how to strengthen each. | The comparison table and the euro waterfall on the HTML page |
| 50 to 60 | **Commit or not**, and name an owner and a date for each decision point. | The debrief: decision points and tripwires |

Rules for the room: the euros compare plans and show compounding; they are not a forecast. Every claim on the screen
carries the data row it came from, so a challenge ("where does 376 come from?") is answered on the spot.

Network fallback: a rehearsed play replays from the on-disk LLM cache, so the meeting runs with no Wi-Fi. The recorded
example is `python -I sim/live.py --script 1,3,2` (run `rit-live-sea-all-in-s1`): the team chose "stay the course" in
round 1, then a gated split in rounds 2 and 3.

## 3. After the meeting: tripwires into the decision tracker, with owners and dates

*Answers:* "Outputs: plans, contingencies, decision points, risks, signals to watch"; "before they commit"; "expose
weaknesses, interactions and opportunities that would otherwise stay invisible".

1. `python -I sim/export.py runs/<run_id>/transcript.json` writes `runs/<run_id>/export/`:
   - `assumptions.csv` and `instruments.csv` with **exactly the columns of the case's own tables**
     (`data/vireon/csv/assumptions.csv`, `instruments.csv`): each tripwire becomes an assumption (what the plan relies
     on) and an instrument (question, where to look, holding / weakened / not holding, cadence, data file). When a
     tripwire watches the same signal as an existing instrument (for example Brno hours), the row says so.
   - `decision_points.csv`: what to decide, owner (a person in `people.csv`, chosen by area: Brno goes to the COO,
     duty and margin to the CFO, Harbor Ridge and pricing to the CCO, SEA and incentives to the Sales Director), due
     date, and the signal that triggers it.
   - `--check` validates headers, owners, dates and links before anything is written into the tracker.
2. Rows are appended to the tracker the team already uses (`decisions.csv`, `assumptions.csv`, `instruments.csv`).
   Owners review their instruments on the case's cadence (every 31 days, or as the matched instrument says).
3. **Second meeting, only if a tripwire fires.** The decision points carry their own dates (for example "Confirm Brno
   restoration to 400 h/week" by 2026-12-05, owner Aino Niemi). If a tripwire moves to *not holding*, the team re-runs
   the play from that new state before the next weekly, which is the "one or two meetings" the brief allows.
