# Proven Play: see the response before you move

Entry for the Atenos challenge at the Aaltoes Prompt Strategy Hackathon (2026-11-28 to 29), team Argmax (solo).

**Live demo:** https://5ebaadb9-e0fe-4243-b493-c5ed0f301483.mtm.sh/ (play a move round by round; the recorded game replays without a key). The leadership playbook is at https://5ebaadb9-e0fe-4243-b493-c5ed0f301483.mtm.sh/playbook.

**Problem.** A leadership team of 5 to 8 has a few weeks, partial information and one or two meetings to commit to a strategic move. Their usual tools (a board pack, a market model, one strong prompt) give a snapshot. None of them plays out the back-and-forth: our move, their reaction, our response, the next surprise.

**What Proven Play does.** It plays a proposed move against everyone who will answer it, outside and inside the company: competitors, the US distributor Harbor Ridge, customers, Vireon's own sales organisation, the Brno plant and others. It plays several rounds, prices every reaction in euros with a deterministic model, and compares the alternatives. It then searches for the plan that makes the most money, and tests that plan on a future the system never saw.

**Test case:** Vireon (fictional), from Atenos's case material in `data/vireon/` (31 CSVs). The sales director proposes putting the EUR 6M 2027 spearhead budget into Southeast Asia (`sea-all-in`).

## What it found (Vireon)

All numbers are 24-month gross margin net of spend, as the move minus doing nothing (`hold`) on the same seed. The table covers 8 seeds × 3 rounds per move; intervals are 90%.

| Move | Move − hold | 90% interval | Seeds beating hold |
| --- | --- | --- | --- |
| **split** (EUR 3.5M SEA / 2.5M US) | **+2.80M** | +1.13 to +4.46 | 7/8 |
| staged | +0.61M | −0.27 to +1.63 | 4/8 |
| sea-all-in (the proposal) | −1.31M | −2.52 to +0.01 | 3/8 |
| us-all-in | −2.32M | −3.59 to −1.14 | 1/8 |

- **Split beats the proposal in 8 of 8 plays,** by +4.11M (+2.41 to +5.75). The lead comes from the reactions. Harbor Ridge raises its selling effort when the US base is defended, and Vireon's own sales team wins more US deals.
- **The money matters, not just the wording.** A probe move used the proposal's budget plus split's US-defence sentence, but with no money behind it. Split beats it 8 of 8, by +2.61M (+2.00 to +3.26). Talking to Harbor Ridge first recovers about a third of split's lead as played, and a fifth with spend held fixed.
- **Recommended plan,** found by policy search and frozen before the held-out test:
  - split;
  - plus a 10% surcharge on US separators, with the 4 accounts that asked for price protection exempt;
  - if US service renewals fall below 80% by month 6, move the unspent budget to Southeast Asia.

  It beats plain split by +0.425M (+0.407 to +0.444) in the model, in all 15 sensitivity settings. On the held-out scripted future it beats split by +0.122M (+0.103 to +0.140).
- **Waiting for signals adds little.** The contingent plan beats the best fixed plan by only +0.039M, and that edge vanishes in 6 of 15 sensitivity settings. The value is in choosing the right opening, not in reacting later.

## Does the simulation see responses one prompt misses?

**Backtest on three real past decisions.** The past decisions are:
- renewing US service at list price (2026-06-30);
- holding US list prices (2026-07-15);
- Brno assembly (2026-09-01).

Each is replayed with every data row after the decision date hidden. A leak probe and an audit both find 0 leaks. Proven Play foresaw **7 and 7 of 10** of the responses that really happened (2 seeds). A single-prompt baseline with the leadership team's own view foresaw **5 and 5**; the same baseline given all the data foresaw 5 and 6. A stricter judge gives 7 and 6 against 5 and 3. Lead time is 86 to 96 days.

**Losses disclosed:**
- On the planted weaknesses in `eval/answer_key.json` (frozen before the first run), the single-prompt baseline matched or beat the simulation (baseline 19/27 vs simulation 16/27, 3 seeds). Here one prompt sees every fact, so it needs no rounds to find them. We dropped the recall claim and moved the claims to euros, the backtest and the held-out test.
- An asymmetry claim (each actor sees only its own data) also lost to the leadership-view baseline (simulation 19/27 vs baseline 23/27), so it is dropped.

## How it works (what is AI)

1. **RAG.** The case data becomes 179 cited facts. Each actor is briefed by BM25 retrieval over those facts, and every line carries its `file#row`.
2. **LLM actors** (Claude Haiku via OpenRouter) react over 3 rounds. Each actor emits typed lever effects: a level within bounds taken from the data, with a citation. A control step accepts only levers the actor named, and Vireon's leadership responds between rounds.
3. **Deterministic world model** (`sim/world.py`, `sim/ledger.py`). It turns the levers into euros, with a waterfall per lever, and reproduces the case brief's own numbers exactly (margin 31% to 18%, EUR 6.2M, 4 price-protection requests).
4. **ML on the CRM history.** It fits win-rate and lapse models with bootstrap intervals on the case's sales history. The 48 typed plays are distilled into reaction rules with probabilities fitted over 8 seeds. The rules rebuild every play exactly (`tests/rule_check.py`).
5. **RL policy search** over the rules: backward induction plus Q-learning. It is held against a ladder of fixed plans, so a contingent plan only counts if it beats the best fixed one. The search is checked by a sensitivity sweep, a reward red-team and a reproducibility check.
6. **Held-out test.** The case's scripted future is never shown to the simulator, the baseline or any critic. Four held-out runs were made, one per frozen plan, and all are disclosed, including the one the plan lost (v3: −0.166M vs split).

## Honest limits

- How large each reaction is gets chosen by the model, within bounds from the data. It is not fitted to outcomes.
- Revenue per euro of spearhead spend (3.0) is an assumption. Across 1 to 5, split stays first among the moves and the order split > staged > proposal > us-all-in holds. Split beats doing nothing from 2 up; at 1 it is level with it (−0.00M), and the proposal beats doing nothing only at 4 and 5 (`runs/cmp-summary/summary-n8-r3-typed-framing.md`).
- About 10 other constants have no data row. Each is marked as an assumption in `sim/world.py` (`ASSUMPTIONS`).
- Seed 1 drew a US duty cut. The results hold without it: split − hold is +1.99M (+0.51 to +3.09).
- 9 of the 48 typed runs have fewer than 90% of their numbers traced to a data row.
- Total LLM spend for everything recorded here was about $6.1.

## Run

Python 3.12+, standard library only.

```
uv venv .venv
bash verify.sh                                                    # PASS or FAIL, offline, about 1 min
.venv/Scripts/python.exe -I sim/ledger.py                         # the world on the case date, every value with its source
.venv/Scripts/python.exe -I sim/engine.py --move split --typed --seed 2 --run-id cmp-split-s2-typed   # replays a recorded play offline
.venv/Scripts/python.exe -I sim/live.py --script 1,3,2            # the live seat: a leader picks Vireon's responses
COUNTERPLAY_OFFLINE=1 .venv/Scripts/python.exe -I web/server.py   # the war-game board at http://localhost:8080 (replays the recorded game)
.venv/Scripts/python.exe -I eval/compare.py --typed --moves hold,sea-all-in,us-all-in,split,staged --n 8 --rounds 3 --no-score --no-cluster
```

New runs need `OPENROUTER_API_KEY` in `.env`. Recorded runs replay from `runs/cache/` with no key and no network.

## Judge path

1. Run `bash verify.sh`. Its 45 checks cover:
   - the ledger reproduces the case's numbers;
   - every recorded run replays offline;
   - citations resolve and the euro waterfalls add up;
   - the backtest saw no later facts;
   - the rule model rebuilds every play;
   - the frozen plan's held-out result replays;
   - the web demo server's selftest (stub API, no network).
2. Results of the move comparison: `runs/cmp-summary/summary-n8-r3-typed-framing.md`.
3. One play round by round: `runs/cmp-split-s2-typed/`, the transcript with every actor's reaction, citations and the euro waterfall.
4. The frozen plan and its tests: `runs/pol-frozen.json`, `runs/pol-heldout/`, `runs/pol-sensitivity/`.
