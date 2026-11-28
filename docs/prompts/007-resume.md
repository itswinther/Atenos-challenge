# Resume after the pause (owner paused Sat 12:42 Helsinki; usage limit)

MAIN: when the owner says "resume", do this in order.

1. Run `date +%H:%M`, `bash verify.sh`, `git status --short`, and `sim.llm.spent_usd()`. At the pause: verify PASS 7/7, spend $1.272 of $8.
2. **Re-plan the clock** from the resume time with `timelines.md`, "Re-planning from the hours left". The deadline is fixed: Sun 15:00, submit 14:30. The freeze stays Sun 00:30 if at least 8 working hours remain before it; otherwise propose a later freeze to the owner and a cut list (never cut silently).
3. **Re-launch the six lanes in parallel** with the Agent tool. Each prompt is: "You are Lane N. You were stopped mid-work at Sat 12:42 by a pause, not by an error. Read `docs/prompts/000-common-rules.md` and your brief `docs/prompts/00N-*.md`, then your own files and `evidence/` files listed below, and continue where you stopped. Finished LLM calls are cached in `runs/cache/`, so re-running a finished run costs nothing. New time-box: <resume time + about 2 h>." Add the lane note below:
   - **Lane 1 (backtest):**
     - Done: `_known_on` masking in `sim/data.py`, `eval/backtest_keys.json` (frozen, `evidence/backtest-key-freeze.txt`), `evidence/backtest-masking-1240.md`, and a draft `eval/backtest.py`.
     - Not done: the leak probe write-up, the backtest runs (no `runs/bt-*` yet), and scoring.
     - Don't re-edit the key; its hash is recorded.
   - **Lane 2 (asymmetry):**
     - Done: map frozen (`evidence/asymmetry-map-freeze.txt`); `sim/visibility.py`, `sim/actors.py` and `eval/baseline.py` edited; runs `asym-silo-s1..3`, `asym-baseline-lead-s1..3` and `asym-silo-lledger-s1..3`; `evidence/asymmetry-1239.md`.
     - At the pause it had found a bug: "Replacement didn't apply (no assert). Fixing with Edit and deleting the bogus leadership runs."
     - Next: find which runs are bogus, fix the edit, re-run those, and finish the evidence file. If the fix changes the frozen map, re-freeze it with a new hash and say so in the evidence file.
   - **Lane 3 (engine/world):**
     - Its work is in the worktree `C:\Users\casim\Atenos-challenge\.claude\worktrees\agent-a73f71aeb89b85ba5`, branch `worktree-agent-a73f71aeb89b85ba5`, WIP commit e630772: `sim/engine.py` and `sim/world.py`, mid-rewrite of the round loop, untested.
     - Re-launch it **without** `isolation` (a new worktree would start from main and lose the WIP). Tell it to `cd` into that worktree path and continue there, with the worktree specifics from its first prompt: main venv by absolute path, copy `.env` in, evidence in the worktree, commit only on its branch.
   - **Lane 4 (compare/ensemble):**
     - Done: `sim/moves.py` (split, staged), `eval/compare.py`, `eval/ensemble.py`, `evidence/compare-freeze-1233.md`, and 11 of the 12 runs `cmp-*` (`cmp-staged-s2` is missing).
     - Next: `cmp-staged-s2`, the ensemble runs, the comparison and recurrence tables, and the evidence files.
   - **Lane 5 (ML/RL):**
     - Done: `sim/distil.py`, a draft `sim/policy.py`, `tests/fixtures.py`, `tests/stub_world.py`, `runs/pol-calibration`, `pol-rules`, `pol-smoke`, and `evidence/calibration-2026-11-28.md`.
     - At the pause it was writing `sim/calibrate.py`.
     - Next: finish calibrate, the policy, `tests/test_policy.py`, the freeze, then the held-out test.
   - **Lane 6 (ritual/export):**
     - Done: `docs/RITUAL.md`, `sim/export.py` (export in `runs/sea-all-in-haiku-s1-r3/export/`), `sim/html_report.py` (`runs/sea-all-in-haiku-s1-r3/report.html`), `sim/live.py`, and the run `rit-live-sea-all-in-s1`.
     - At the pause it was fixing "the YYYY-MM case" (dates in the export).
     - Next: that fix, the HTML for the live run, and `evidence/ritual-<time>.md`.
4. Then follow the integration order in `docs/COORD.md`.

Known harmless diff at the pause: `runs/sea-all-in-haiku-s1-r3/transcript.json` gained `"as_of": null, "view": "god"` when verify replayed it after the engine hooks. Commit it with MAIN's next commit.
