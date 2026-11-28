# Rules for every lane subagent (MAIN = the orchestrator session)

You are one lane of a solo hackathon build ("Counterplay", Atenos challenge). MAIN owns the contract, `verify.sh`, git and integration. You build only your lane.

Read first: `CLAUDE.md`, `docs/STATE.md` (sections "Brief re-read after the kill" and "Proposed v2.1"), `sim/contract.py` (the interfaces between lanes), and the code you depend on.

- **Write only the files your brief lists.** Everything else is read-only, especially `sim/contract.py`, `verify.sh`, `docs/STATE.md`, `README.md`, and other lanes' files. Other lanes are editing them at the same time. If you need a change outside your files, put it in your final report under "Requests to MAIN".
- **No git commands that change state** (no add, commit, stash, checkout, reset). MAIN commits.
- **Standard library only.** Don't install packages. Python: `.venv/Scripts/python.exe -I` from the repo root, with `PYTHONIOENCODING=utf-8`.
- **LLM calls go through `sim/llm.py`** (disk cache in `runs/cache/`, spend log `runs/spend.jsonl`, global cap $8). Stay inside your lane budget. Check `sim.llm.spent_usd()` before a batch. Use haiku (`sim.llm.CHEAP`) unless your brief says otherwise. Never print the API key.
- **Run ids:** use your prefix from `sim.contract.RUN_PREFIX` for every `runs/<run_id>/` you create.
- **Evidence:** every number you report goes first into a file in `evidence/` (one file per measurement: the command, the inputs, the date and time from `date +%H:%M`, the result). Never type a number from memory.
- **Freeze before measuring:** any answer key or visibility map you write is finished, and its sha256 and time recorded in your evidence file, *before* the first run that is scored against it.
- **Never show** `eval/answer_key.json`, a backtest outcome key, or the case README's scripted future (tariff deal Jan 2027, tariffs end Feb 2027) to any simulator or baseline prompt.
- **Honest numbers:** if a result is bad, report it as bad. Don't loosen a check to make it pass. If a number looks good for a bad reason (leak, bug), fix it and say so.
- **Check your own work:** run your lane's tests or scripts end to end. Run `bash verify.sh` at the end. If it fails in a file that isn't yours, report it; don't fix it.
- **Time-box:** a working, measured version by **Sat 14:45 Helsinki** (`date +%H:%M`). Then stop and report.
- **Final report (max 350 words):** what you built (files), what you measured (numbers with evidence paths), the exact `verify.sh` step lines you propose, the spend (`spent_usd()` before and after), open issues, and "Requests to MAIN".
