"""The single-prompt baseline: one strong red-team prompt over the WHOLE data room (more data than any actor sees).

Same output shape and the same 12-finding cap as the simulation's debrief, so recall compares like with like.
Usage: python -I eval/baseline.py --move sea-all-in --seed 1 --model haiku [--view god|leadership] [--as-of YYYY-MM-DD]

--view god (default): every fact and the whole ledger (the v1 prompt, byte for byte, so its cache replays).
--view leadership: only the board pack a real leadership meeting has (sim/visibility.py), and only the ledger parts
the board pack states (visibility.ledger_for). Same instructions otherwise.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from sim import llm, rag, visibility  # noqa: E402
from sim.data import set_as_of  # noqa: E402
from sim.engine import MODELS, RULES, _facts_block  # noqa: E402
from sim.ledger import baseline_state  # noqa: E402
from sim.moves import MOVES  # noqa: E402


def run(move_id: str | dict, seed: int, model_key: str = "haiku", view: str = "god", as_of: str | None = None,
        run_id: str | None = None) -> dict:
    """One baseline. `move_id`: a key of MOVES or a move dict {"id", "title", "text", "cites"}. `view`: "god" (all
    facts) or "leadership" (the board pack). `as_of`: hide data after that date (backtests). `run_id`: override."""
    set_as_of(as_of)
    move = MOVES[move_id] if isinstance(move_id, str) else move_id
    move_id = move_id if isinstance(move_id, str) else move.get("id", "custom")
    if view == "god":
        state, facts, header = baseline_state(), list(rag.facts()), "ALL FACTS"
    else:
        state = visibility.ledger_for(view)
        facts = [f for f in rag.facts() if visibility.visible(f, None, view)]
        header = "FACTS (the leadership team's board pack)" if view == "leadership" else f"FACTS ({view} view)"
    msgs = [
        {"role": "system", "content": "You are a senior strategy advisor running a rigorous pre-mortem and red team for a "
                                      "leadership team that has one meeting to decide. Consider competitors, customers, "
                                      "regulators, partners, and the company's own employees, sales teams and operations, "
                                      "and how their responses compound. " + RULES},
        {"role": "user", "content": f"MOVE: {move['title']}\n{move['text']}\n\nLEDGER:\n{json.dumps(state, separators=(',', ':'))}\n\n"
                                    f"{header}:\n{_facts_block(facts)}\n\n"
                                    "List the weaknesses, interactions and opportunities (at most 12, ranked by euro impact), "
                                    "decision points, tripwires in the case's instrument format, and how to strengthen the move.\n"
                                    'JSON: {"findings": [{"id": "F1", "finding": str, "kind": str, "actors": [str], '
                                    '"cites": [ids], "euro_impact": "low|medium|high"}], '
                                    '"decision_points": [{"decide": str, "by": str, "on_signal": str}], '
                                    '"tripwires": [{"question": str, "look_at": str, "holding": str, "weakened": str, '
                                    '"not_holding": str, "revisit_when": str}], "strengthen": [str]}'},
    ]
    debrief = llm.chat_json(msgs, model=MODELS[model_key], seed=seed, tag=f"baseline:{move_id}", max_tokens=12000)
    set_as_of(None)
    suffix = ("" if view == "god" else f"-{view}") + (f"-asof{as_of}" if as_of else "")
    run_id = run_id or f"baseline-{move_id}-{model_key}-s{seed}{suffix}"
    out = {"run_id": run_id, "move_id": move_id, "move": move, "seed": seed, "model": MODELS[model_key],
           "control_model": MODELS[model_key], "rounds": [], "debrief": debrief}
    if view != "god" or as_of:  # the god-view default writes exactly the v1 transcript
        out.update({"view": view, "as_of": as_of, "facts_given": [f["id"] for f in facts]})
    d = ROOT / "runs" / run_id
    d.mkdir(parents=True, exist_ok=True)
    (d / "transcript.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--move", default="sea-all-in", choices=list(MOVES))
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--model", default="haiku", choices=list(MODELS))
    ap.add_argument("--view", default="god", choices=["god", "leadership"])
    ap.add_argument("--as-of", default=None)
    ap.add_argument("--run-id", default=None)
    a = ap.parse_args()
    r = run(a.move, a.seed, a.model, a.view, a.as_of, a.run_id)
    print(f"runs/{r['run_id']}/transcript.json  findings: {len(r['debrief'].get('findings', []))}  spent: ${llm.spent_usd():.3f}")
