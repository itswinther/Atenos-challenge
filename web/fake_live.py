"""Stub with the same signatures as the live-play API (sim/live.py: new_game, play_round, outcome).

No network, no sim imports. Used by web/server.py until the real API exists, and by the verify.sh self-test.
Assumed shapes (the real API should match, or web/game_api.py must map them):
  new_game(move_id, seed) -> state (opaque object)
  play_round(state, pick=None, free_text=None) -> dict   (same keys as sim/live.py: round, done, reactions, world_update,
      surprise, euros_vs_hold_eur, options, options_full; the last call returns {"done": True, "outcome": {...}})
  outcome(state) -> {"waterfall", "total_vs_no_move_eur", "move_minus_hold_eur", "per_round_vs_hold_eur", "debrief": {"findings"}}
"""
from __future__ import annotations

import os
import time

TOTAL_ROUNDS = 3
ACTOR_NAMES = {
    "harbor_ridge": "Harbor Ridge (US distributor)",
    "us_competitor": "Tallgrass Pump Works and other US local makers",
    "sea_competitor": "Regional pump makers in Southeast Asia",
    "customers": "US and SEA customers",
    "sales_org": "Vireon sales organisation",
    "brno": "Brno plant",
}


def new_game(move_id: str, seed: int):
    return {"move": move_id, "seed": seed, "round": 0, "log": [], "euro": 0.0}


def play_round(state, pick=None, free_text=None):
    delay = float(os.environ.get("FAKE_LIVE_DELAY", "0.2"))
    if state["round"] >= TOTAL_ROUNDS:
        if pick is None and not free_text:
            raise ValueError("a response is needed for the last round")
        state["log"].append(free_text or f"option {pick}")
        return {"done": True, "outcome": outcome(state)}
    if state["round"] > 0:
        if pick is None and not free_text:
            raise ValueError("a response is needed")
        state["log"].append(free_text or f"option {pick}")
    time.sleep(delay)
    state["round"] += 1
    r = state["round"]
    state["euro"] += 150_000.0 * (r - 1.5)
    reactions = [{"actor_id": k, "actor_name": v, "side": "outside" if k.endswith("competitor") else "inside",
                  "reaction": f"Round {r}: {v} reacts to {state['move']} (fake text).",
                  "cites": [f"data/vireon/csv/crm_deals.csv#{10 * r + i}"]} for i, (k, v) in enumerate(ACTOR_NAMES.items())]
    return {"round": r, "reactions": reactions, "world_update": f"Fake world update {r}.", "surprise": "Fake surprise.",
            "euros_vs_hold_eur": state["euro"],
            "options": [f"Option {i} for round {r}" for i in (1, 2, 3)],
            "options_full": [{"response": f"Option {i} for round {r}", "pros": "pro", "cons": "con"} for i in (1, 2, 3)],
            "done": False}


def outcome(state):
    w = [{"round": r, "actor_id": a, "lever": "us_price", "eur": 40_000.0 * r * (1 if a != "brno" else -1)}
         for r in (1, 2, 3) for a in ("harbor_ridge", "brno")]
    return {"waterfall": w, "total_vs_no_move_eur": sum(x["eur"] for x in w), "move_minus_hold_eur": state["euro"],
            "per_round_vs_hold_eur": [150_000.0 * (r - 1.5) * r for r in (1, 2, 3)],
            "debrief": {"findings": [{"finding": "Fake finding.", "kind": "risk", "euro_impact": "-"}]}}
