# See the response before you move

Entry for the Atenos challenge at the Aaltoes Prompt Strategy Hackathon (2026-11-28 to 29). Work in progress.

A strategic move is played against the actors who will answer it (competitors, the distributor, customers, the company's own sales team and plants) over several rounds. Every number comes from a deterministic ledger built from the case data. The output is the weaknesses, decision points and signals to watch that the leadership team had not listed.

Test case: Vireon (fictional, Atenos's case material in `data/vireon/`).

## Run
Python 3.12+, standard library only.
```
uv venv .venv
.venv/Scripts/python.exe -I sim/ledger.py          # the world on the case date, every value with its source file
```

## Check
`bash verify.sh` prints PASS or FAIL.

## Judge path
1. `bash verify.sh`: the ledger reproduces the case's own numbers (31% to 18% margin, EUR 6.2M, 4 price-protection requests).
2. (coming) Open the recorded run's report: each weakness, the round it appeared in, the actor and the data row behind it.
3. (coming) Compare the simulation's findings with a single-prompt baseline, scored against `eval/answer_key.json`.
