# See the response before you move

Entry for the Atenos challenge at the Aaltoes Prompt Strategy Hackathon (2026-11-28 to 29). Work in progress.

A strategic move is played against the actors who will answer it (competitors, the distributor, customers, the company's own sales team and plants) over several rounds. Every number comes from a deterministic ledger built from the case data. The output is the weaknesses, decision points and signals to watch that the leadership team had not listed.

Test case: Vireon (fictional, Atenos's case material in `data/vireon/`).

## Run
Python 3.12+, standard library only.
```
uv venv .venv
.venv/Scripts/python.exe -I sim/ledger.py          # the world on the case date, every value with its source file
.venv/Scripts/python.exe -I sim/engine.py --move sea-all-in --rounds 3 --seed 1 --model haiku   # replays from runs/cache offline
.venv/Scripts/python.exe -I eval/baseline.py --move sea-all-in --seed 1 --model haiku          # single-prompt baseline
.venv/Scripts/python.exe -I eval/score.py runs/*/transcript.json                               # recall on eval/answer_key.json
```
New runs need `OPENROUTER_API_KEY` in `.env`. Recorded runs replay from `runs/cache/` with no key and no network.

## Check
`bash verify.sh` prints PASS or FAIL.

## Judge path
1. `bash verify.sh`: the ledger reproduces the case's own numbers (31% to 18% margin, EUR 6.2M, 4 price-protection requests).
2. Open `runs/sea-all-in-haiku-s1-r3/report.md`: each finding with its round, actors and the data rows behind it; decision points; tripwires; the play round by round.
3. (coming) Compare the simulation's findings with a single-prompt baseline, scored against `eval/answer_key.json`.
