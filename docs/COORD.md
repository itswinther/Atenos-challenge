# Coordination board (MAIN orchestrates; lanes are subagents)

- **Contract:** `sim/contract.py`. Only MAIN edits it.
- **Common rules:** `docs/prompts/000-common-rules.md`.
- **Lane briefs:** `docs/prompts/001` to `006`.

| Lane | Brief | Owns (only this lane writes) | Prefix | Budget |
| --- | --- | --- | --- | --- |
| MAIN | orchestrator | `sim/contract.py`, `verify.sh`, `README.md`, `docs/STATE.md`, `docs/COORD.md`, `eval/score.py`, `eval/trace.py`, `eval/answer_key.json`, `sim/llm.py`, `sim/rag.py`, git | - | - |
| 1 Backtest | 001 | `_known_on` in `sim/data.py`, `eval/backtest.py`, `eval/backtest_keys.json` | bt- | $1.00 |
| 2 Asymmetry | 002 | `sim/visibility.py`, `sim/actors.py`, `eval/baseline.py` | asym- | $0.80 |
| 3 Engine/world | 003 | `sim/engine.py`, `sim/ledger.py`, `sim/world.py`, `sim/report.py` | eng- | $0.60 |
| 4 Compare/ensemble | 004 | `sim/moves.py`, `eval/compare.py`, `eval/ensemble.py` | cmp-, ens- | $1.50 |
| 5 RL/ML | 005 | `sim/calibrate.py`, `sim/distil.py`, `sim/policy.py`, `eval/heldout.py`, `eval/sensitivity.py`, `tests/` | pol- | $0.40 |
| 6 Ritual/export | 006 | `sim/export.py`, `sim/live.py`, `sim/html_report.py`, `docs/RITUAL.md` | rit- | $0.30 |

Lanes started Sat ~12:40, paused 12:42 to 15:31 (usage limit), re-launched 15:31 and time-boxed to Sat 17:30. Spend before the lanes: $0.279; at resume: $1.272. New agents (critic, follow-ups) run on Sonnet; lanes that were mid-build keep their model.

## Integration order (MAIN)
1. Lane 3 (engine/world). Then switch the verify replay run and re-record if needed.
2. Lanes 1, 2 and 6.
3. Lanes 4 and 5, then rerun the final N = 10 compare/ensemble and the policy on the real world model.
