"""The single-prompt baseline: one strong red-team prompt over the WHOLE data room (more data than any actor sees).

Same output shape and the same 12-finding cap as the simulation's debrief, so recall compares like with like.
Usage: python -I eval/baseline.py --move sea-all-in --seed 1 --model haiku
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from sim import llm, rag  # noqa: E402
from sim.engine import MODELS, RULES, _facts_block  # noqa: E402
from sim.ledger import baseline_state  # noqa: E402
from sim.moves import MOVES  # noqa: E402


def run(move_id: str, seed: int, model_key: str) -> dict:
    move = MOVES[move_id]
    msgs = [
        {"role": "system", "content": "You are a senior strategy advisor running a rigorous pre-mortem and red team for a "
                                      "leadership team that has one meeting to decide. Consider competitors, customers, "
                                      "regulators, partners, and the company's own employees, sales teams and operations, "
                                      "and how their responses compound. " + RULES},
        {"role": "user", "content": f"MOVE: {move['title']}\n{move['text']}\n\nLEDGER:\n{json.dumps(baseline_state(), separators=(',', ':'))}\n\n"
                                    f"ALL FACTS:\n{_facts_block(list(rag.facts()))}\n\n"
                                    "List the weaknesses, interactions and opportunities (at most 12, ranked by euro impact), "
                                    "decision points, tripwires in the case's instrument format, and how to strengthen the move.\n"
                                    'JSON: {"findings": [{"id": "F1", "finding": str, "kind": str, "actors": [str], '
                                    '"cites": [ids], "euro_impact": "low|medium|high"}], '
                                    '"decision_points": [{"decide": str, "by": str, "on_signal": str}], '
                                    '"tripwires": [{"question": str, "look_at": str, "holding": str, "weakened": str, '
                                    '"not_holding": str, "revisit_when": str}], "strengthen": [str]}'},
    ]
    debrief = llm.chat_json(msgs, model=MODELS[model_key], seed=seed, tag=f"baseline:{move_id}", max_tokens=12000)
    run_id = f"baseline-{move_id}-{model_key}-s{seed}"
    out = {"run_id": run_id, "move_id": move_id, "move": move, "seed": seed, "model": MODELS[model_key],
           "control_model": MODELS[model_key], "rounds": [], "debrief": debrief}
    d = ROOT / "runs" / run_id
    d.mkdir(parents=True, exist_ok=True)
    (d / "transcript.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--move", default="sea-all-in", choices=list(MOVES))
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--model", default="haiku", choices=list(MODELS))
    a = ap.parse_args()
    r = run(a.move, a.seed, a.model)
    print(f"runs/{r['run_id']}/transcript.json  findings: {len(r['debrief'].get('findings', []))}  spent: ${llm.spent_usd():.3f}")
