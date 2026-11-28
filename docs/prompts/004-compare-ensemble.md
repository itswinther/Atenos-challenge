# Lane 4: Alternatives under common random numbers, and the ensemble rehearsal (v2.1 items 4 and 5)

**Goal:** cover the brief's step 6 (compare the alternatives and how to strengthen each), and show "how often and how widely": many cheap plays, with how often each response recurs.

**You own:** `sim/moves.py`, `eval/compare.py`, `eval/ensemble.py`, `runs/cmp-*`, `runs/ens-*`, `evidence/compare-*`, `evidence/ensemble-*`.

**Steps**
1. **`sim/moves.py`.** Keep the "sea-all-in" and "us-all-in" text unchanged, because cached runs depend on it. Add two moves, written from the case data with cites:
   - "split": for example EUR 3.5M to SEA and EUR 2.5M to the US
   - "staged": for example EUR 2.5M to SEA now, with the rest held until a February 2027 checkpoint on named signals from `instruments.csv`
2. **`eval/ensemble.py`.** Run N plays of one move, varying the seed, plus a paraphrase control: 2 to 3 meaning-preserving rewordings of the move text, written by you and stored in the file.
   - Run the plays in parallel threads, and cache each play.
   - Cluster each actor's reactions across plays into response types, with one cheap LLM call per actor.
   - Count how often each type recurs ("Harbor Ridge pushes competitor pumps: 7 of 10").
   - Output JSON plus markdown: recurrence per actor, recurrence of findings across debriefs, and the spread.
3. **`eval/compare.py`.** Run every move with the **same seeds** (common random numbers) and summarise per move:
   - the findings
   - which key items it faces (score with `eval/score.py`)
   - the recurring responses
   - if the transcripts carry `world` / `waterfall` fields, the 2-year euros per round. The engine lane is adding these fields (see `sim/contract.py`), so the code must work with and without them.

   Then make one LLM call that writes "how to strengthen each" from the debriefs, citing them. Output a comparison table in markdown.
4. **Now, on the current engine,** run N = 3 per move for all 4 moves (haiku, 3 rounds) to prove the tooling. Use run ids `cmp-<move>-s<seed>` and `ens-<move>-p<para>-s<seed>`. The final N = 10 runs happen after MAIN integrates the engine lane, so make the scripts take `--n`, `--moves` and `--rounds`.
5. **Evidence:** write `evidence/compare-<time>.md` and `evidence/ensemble-<time>.md`.

**Budget:** $1.50 total. Check `spent_usd()`: 12 plays cost about $0.50. **Done when:** 4 moves × 3 seeds have run, the comparison table and the recurrence tables exist, and the scripts are parameterised for the final run.
