# UI ↔ logic contract (Proven Play web demo)

The orchestrator owns this file. Builders code against it and never change it on their own; they report problems to the orchestrator. Brief: `docs/parallax/brief.md`, section 10.

Euros are plain numbers in EUR (floats, not millions). The UI formats them as `+€2.9m`, `−€0.9m` or `≈ €0` (|x| < 50 000). The minus is U+2212.

## GET /api/config (existing; `cap_reached` added Sun 03:30: true once the demo cap forced the server offline)
```json
{"moves": [{"id": "split", "title": "Split the 2027 spearhead budget: EUR 3.5M Southeast Asia, EUR 2.5M defending the US"}],
 "live": true, "offline": false, "api": "real", "cap_usd": 2.0, "spent_usd": 0.0, "max_text": 300,
 "per_ip_hour": 20, "total_rounds": 3, "replay": {"move": "split", "seed": 1, "picks": [2, 1, 1]},
 "running": 0, "queued": 0}
```
The exact `moves` items are whatever the server already returns (id + title at least). The UI reads them as given.

## GET /api/decide (NEW; logic serves `runs/brief/decide.json` as-is, built by `sim/brief.py`)
```json
{
  "headline": {
    "best_move": "split", "best_title": "Split the budget", "best_mean_eur": 2800000.0,
    "best_n_positive": 7, "n": 8,
    "proposal_move": "sea-all-in", "proposal_title": "All-in on Southeast Asia (the proposal)",
    "proposal_mean_eur": -1308499.22, "proposal_n_positive": 3
  },
  "moves": [
    {"id": "split", "title": "<full title>", "short_title": "Split the budget",
     "per_play_eur": [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0], "mean_eur": 2800000.0, "n_positive": 7, "n": 8}
  ],
  "plan_sentence": "Split the budget (EUR 3.5M SEA / 2.5M US), add a 10% US separator surcharge with the 4 asking accounts protected.",
  "trigger": "If US service renewals fall below 80% by month 6, move the unspent budget to Southeast Asia.",
  "signals": [{"name": "US service renewal rate", "file": "us_service_contract_renewals.csv"}],
  "recorded_date": "28 November 2026",
  "sources": {"headline.best_mean_eur": "runs/cmp-summary/summary-n8-r3-typed-framing.json#typed.moves.split.gm_stats.mean"}
}
```
- `moves` lists the 6 moves including `sea-all-in-defend`, but not `hold`, sorted by `mean_eur`, best first.
- `per_play_eur` comes from `typed.moves.<id>.move_minus_hold_2y_eur` in seed order 1 to 8.
- `signals` has exactly 3 entries.
- Every number has an entry in `sources`. The example values above are placeholders; the real values come from the data.
- Error: 404 `{"error": "decide.json not built"}`.

## POST /api/game, POST /api/game/<id>/round, GET /api/game/<id> (existing; one addition per round)
The game object is unchanged: `id, move, seed, mode ("live"|"replay"), status ("idle"|"queued"|"running"|"error"|"done"), rounds[], rounds_done, total_rounds, options, responses, queue_position, elapsed_s, actors, outcome, error, finished, replay_picks`.

Each item of `rounds[]` keeps its existing fields and gains the ones marked NEW:
```json
{
  "round": 1,
  "reactions": [
    {"actor_id": "harbor_ridge", "actor_name": "Harbor Ridge (US distributor)", "side": "outside: partner",
     "reaction": "<full text>", "cites": ["events_log.csv#2026-10-22-26"],
     "why": "<text>",
     "early_signal": "<text>",
     "lever_effects": [{"lever": "hr_effort_index", "lever_label": "Harbor Ridge selling effort", "change": 15.0}]}
  ],
  "world_update": "<text>",
  "surprise": "<event text>",
  "surprise_detail": {"event": "<text>", "plausible_because": "<text>", "cites": ["us_tariffs_end_probability_daily.csv#monthly"]},
  "chains": [{"steps": ["harbor_ridge", "us_customers", "sales_org"], "description": "<text>", "cites": ["..."]}],
  "round_waterfall": [{"actor_id": "harbor_ridge", "lever": "hr_effort_index", "lever_label": "Harbor Ridge selling effort", "eur": 1898912.28}],
  "euro_vs_hold": 2884499.02,
  "options": [{"response": "<≤160 chars>", "pros": "<text>", "cons": "<text>"}]
}
```
The NEW fields are `why`, `early_signal`, `lever_effects`, `surprise_detail`, `chains` and `round_waterfall`.

Added Sun 02:30 (critic run 1, finding 2: the board's columns must add up):
- `hold_round_eur` (float or null): this round's change in the doing-nothing (hold) run on the same seed. Each round's arithmetic is `sum(round_waterfall[].eur) - hold_round_eur = euro_vs_hold(this round) - euro_vs_hold(previous round)`. That is exact for the recorded game: R1 −0.85m − (−3.73m) = +2.88m, R2 +1.16m, R3 +0.94m.
- `hold_source`: the hold run id, or `"implied"` when no hold run exists (stub API) and the value closes the arithmetic.
- `round_waterfall` of round N > 1 now also holds the company (`vireon`) rows of round N−1. These come from the response picked after round N−1, which is shown in round N's Vireon cell.

- `reactions[].cites`: the full list, no longer cut to 6.
- `round_waterfall`: this round's rows only. That means rows with `round == N` from the engine waterfall, actor reactions only. The Vireon move rows of round 0 and company rows are included with their own `actor_id`: `vireon_move` or `vireon`.
- `lever_label`: from one server-side map, which is the single source of lever names. The UI never keeps its own map.
- The outcome (`outcome`, after round 3) is unchanged: `rows, move_sum_eur, hold_baseline_eur, hold_rows, reconciles, vs_hold_eur, per_round, findings`. It gains a `lever_label` on each row. It also gains `final_response_eur`: the euros of the response picked after the last round, which has no board column. The UI shows the final response's effect as `vs_hold_eur` − the last round's `euro_vs_hold`, so the line always closes. `final_response_eur` is the row sum, for the Vireon Total cell.

## Static and pages
- `GET /`: `web/index.html`.
- `GET /static/<name>`: files in `web/`, limited to `app.js` and `app.css`. `GET /static/fonts/<name>`: files in `web/fonts/` ending in `.woff2` or `.txt`. No other paths; reject `..`. Content types: `application/javascript`, `text/css`, `font/woff2`, `text/plain`.
- `GET /playbook` and `GET /brief`: `runs/brief/index.html`.
