"""Strategic Response Simulation: the brief's six steps over several rounds.

Round r: (2) actors react, each from its own retrieved, cited facts -> (3) a control step updates the world, names the
chains between reactions, records findings and injects a grounded surprise -> (4) Vireon's leadership responds ->
(5) next round. After the last round: (6) synthesis into findings, decision points, tripwires and reaction rules.

Usage: python -I sim/engine.py --move sea-all-in --rounds 3 --seed 1 [--model haiku|sonnet]
Writes runs/<run_id>/transcript.json and report.md. Replays from the LLM cache when the run was recorded before.
"""
from __future__ import annotations

import argparse
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sim import llm, rag  # noqa: E402
from sim.data import set_as_of, today  # noqa: E402
from sim.actors import ACTORS  # noqa: E402
from sim.ledger import baseline_state  # noqa: E402
from sim.moves import MOVES  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
MODELS = {"haiku": llm.CHEAP, "sonnet": llm.STRONG}

RULES = ("Use only the facts given. Cite the fact ids you rely on, exactly as written (e.g. events_log.csv#2026-05-14-13). "
         "Anything not in the facts is an assumption: say so in the assumptions list. Do not invent numbers. "
         "Be brief: at most 60 words per text field. Answer with one JSON object and nothing else.")


def _facts_block(facts: list[dict]) -> str:
    return "\n".join(f"[{f['id']}] {f['text']}" for f in facts)


def _history_block(rounds: list[dict]) -> str:
    if not rounds:
        return "(this is the first round)"
    out = []
    for r in rounds:
        out.append(f"--- Round {r['round']} ---")
        for a in r["reactions"]:
            out.append(f"{a['actor_name']}: {a.get('reaction', '')}")
        c = r["control"]
        out.append(f"World update: {c.get('world_update', '')}")
        if c.get("surprise"):
            out.append(f"Surprise: {c['surprise'].get('event', '')}")
        out.append(f"Vireon's response: {r['company'].get('chosen', {}).get('response', '')}")
    return "\n".join(out)


def actor_turn(actor: dict, move: dict, rounds: list[dict], rnd: int, model: str, seed: int, view: str = "god") -> dict:
    facts = rag.search(actor["query"] + " " + move["title"], k=10, actor_id=actor["id"], view=view)
    msgs = [
        {"role": "system", "content": f"You play {actor['name']} ({actor['side']}) in a strategic response simulation of "
                                      f"Vireon, an industrial pump and separator maker. {actor['persona']} You control: "
                                      f"{actor['controls']}. Stay in role and act in your own interest. {RULES}"},
        {"role": "user", "content": f"Case date: 2026-11-23.\n\nVIREON'S MOVE: {move['title']}\n{move['text']}\n\n"
                                    f"WHAT HAS HAPPENED SO FAR:\n{_history_block(rounds)}\n\nYOUR FACTS:\n{_facts_block(facts)}\n\n"
                                    f"Round {rnd}: what do you do in the next three months in response, concretely (who, what, "
                                    "when)? Take the others' moves so far into account.\n"
                                    'JSON: {"reaction": str, "why": str, "cites": [fact ids], '
                                    '"effects_on_vireon": [{"metric": str, "direction": "up|down", "why": str}], '
                                    '"early_signal": "what Vireon could observe before this hits", "assumptions": [str]}'},
    ]
    out = llm.chat_json(msgs, model=model, seed=seed, tag=f"actor:{actor['id']}:r{rnd}")
    return {"actor_id": actor["id"], "actor_name": actor["name"], "side": actor["side"],
            "facts_given": [f["id"] for f in facts], **out}


def control_turn(move: dict, rounds: list[dict], reactions: list[dict], rnd: int, last: bool, model: str, seed: int) -> dict:
    cited = sorted({c for a in reactions for c in a.get("cites", [])})
    facts = [f for f in (rag.by_id(c) for c in cited) if f]
    msgs = [
        {"role": "system", "content": "You are the control team of a strategic response simulation (a war-game umpire). You "
                                      "combine the actors' reactions into what actually happens to Vireon, find where "
                                      "reactions interact and compound, and expose weaknesses, interactions and "
                                      f"opportunities the leadership team would otherwise not see. {RULES}"},
        {"role": "user", "content": f"VIREON'S MOVE: {move['title']}\n{move['text']}\n\nLEDGER (computed from the case data; "
                                    f"the only source for current numbers):\n{json.dumps(baseline_state(), separators=(',', ':'))}\n\n"
                                    f"EARLIER ROUNDS:\n{_history_block(rounds)}\n\nROUND {rnd} REACTIONS:\n"
                                    + json.dumps([{k: a.get(k) for k in ('actor_id', 'reaction', 'why', 'cites', 'effects_on_vireon', 'early_signal')}
                                                  for a in reactions], ensure_ascii=False)
                                    + f"\n\nFACTS CITED:\n{_facts_block(facts)}\n\n"
                                    "1) How do these reactions combine? Name each chain where one actor's move triggers or "
                                    "amplifies another's. 2) What weaknesses, interactions or opportunities does this round "
                                    "expose for Vireon's move? 3) "
                                    + ("This is the last round: no surprise." if last else
                                       "Inject one surprise event for the next round that the facts make plausible (say which facts).")
                                    + '\nJSON: {"world_update": str, "chains": [{"steps": [actor ids], "description": str, "cites": [ids]}], '
                                    '"findings": [{"finding": str, "kind": "weakness|interaction|opportunity", "actors": [ids], '
                                    '"cites": [ids], "euro_impact": "low|medium|high"}], '
                                    '"surprise": {"event": str, "plausible_because": str, "cites": [ids]} or null}'},
    ]
    return llm.chat_json(msgs, model=model, seed=seed, tag=f"control:r{rnd}", max_tokens=12000)


def company_turn(move: dict, rounds: list[dict], rnd: int, model: str, seed: int) -> dict:
    msgs = [
        {"role": "system", "content": "You are Vireon's leadership team (CEO, CFO, CCO, COO, EVP Services, sales director). "
                                      "You want the most gross margin over the next two years at acceptable risk. " + RULES},
        {"role": "user", "content": f"OUR MOVE: {move['title']}\n{move['text']}\n\nLEDGER:\n"
                                    f"{json.dumps(baseline_state(), separators=(',', ':'))}\n\nSO FAR:\n{_history_block(rounds)}\n\n"
                                    f"After round {rnd}: list three possible responses (one can be 'stay the course'), then "
                                    "choose one and say what signal would make you change course.\n"
                                    'JSON: {"options": [{"response": str, "pros": str, "cons": str}], '
                                    '"chosen": {"response": str, "why": str, "change_course_if": str}, "cites": [ids]}'},
    ]
    return llm.chat_json(msgs, model=model, seed=seed, tag=f"company:r{rnd}")


def synthesis(move: dict, rounds: list[dict], model: str, seed: int) -> dict:
    findings = [dict(f, round=r["round"]) for r in rounds for f in r["control"].get("findings", [])]
    msgs = [
        {"role": "system", "content": "You write the debrief of a strategic response simulation for a leadership team that has "
                                      "one meeting to decide. Be concrete and short. " + RULES},
        {"role": "user", "content": f"MOVE: {move['title']}\n{move['text']}\n\nPLAY:\n{_history_block(rounds)}\n\n"
                                    f"FINDINGS BY ROUND:\n{json.dumps(findings, ensure_ascii=False)}\n\n"
                                    "Consolidate into at most 12 findings: merge duplicates, rank by euro impact, keep the round each first appeared in. "
                                    "Then give decision points (what to decide, by when, on which signal), tripwires in the "
                                    "case's instrument format, and how to strengthen the move.\n"
                                    'JSON: {"findings": [{"id": "F1", "finding": str, "kind": str, "first_round": int, '
                                    '"actors": [ids], "cites": [ids], "euro_impact": "low|medium|high"}], '
                                    '"decision_points": [{"decide": str, "by": str, "on_signal": str}], '
                                    '"tripwires": [{"question": str, "look_at": str, "holding": str, "weakened": str, '
                                    '"not_holding": str, "revisit_when": str}], "strengthen": [str]}'},
    ]
    return llm.chat_json(msgs, model=model, seed=seed, tag="synthesis", max_tokens=12000)


def run(move_id: str | dict, rounds_n: int, seed: int, model_key: str = "haiku", control_key: str | None = None,
        as_of: str | None = None, view: str = "god", run_id: str | None = None, choose=None) -> dict:
    """One play. `move_id`: a key of MOVES or a move dict {"id", "title", "text", "cites"}. `as_of`: hide data after
    that date (backtests). `view`: visibility view for actor retrieval (sim/contract.py VIEWS). `run_id`: override
    (use your lane's prefix from contract.RUN_PREFIX). `choose(options_json, round) -> dict`: replaces the LLM's
    choice of Vireon's response (human-in-the-loop); return {"response", "why", "change_course_if"}."""
    set_as_of(as_of)
    move = MOVES[move_id] if isinstance(move_id, str) else move_id
    move_id = move_id if isinstance(move_id, str) else move.get("id", "custom")
    model = MODELS[model_key]
    control_model = MODELS[control_key or model_key]
    rounds: list[dict] = []
    for rnd in range(1, rounds_n + 1):
        with ThreadPoolExecutor(max_workers=len(ACTORS)) as ex:
            reactions = list(ex.map(lambda a: actor_turn(a, move, rounds, rnd, model, seed, view), ACTORS))
        control = control_turn(move, rounds, reactions, rnd, rnd == rounds_n, control_model, seed)
        company = company_turn(move, rounds + [{"round": rnd, "reactions": reactions, "control": control,
                                                "company": {}}], rnd, control_model, seed)
        if choose is not None:
            company["chosen"] = choose(company, rnd)
            company["chosen_by"] = "human"
        rounds.append({"round": rnd, "reactions": reactions, "control": control, "company": company})
        print(f"round {rnd}: {len(reactions)} reactions, {len(control.get('findings', []))} findings", file=sys.stderr)
    debrief = synthesis(move, rounds, control_model, seed)
    run_id = run_id or f"{move_id}-{model_key}{'-' + control_key if control_key else ''}-s{seed}-r{rounds_n}"
    out = {"run_id": run_id, "move_id": move_id, "move": move, "seed": seed, "model": model, "control_model": control_model,
           "as_of": as_of, "view": view, "rounds": rounds, "debrief": debrief}
    set_as_of(None)
    d = ROOT / "runs" / run_id
    d.mkdir(parents=True, exist_ok=True)
    (d / "transcript.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    from sim.report import write_report
    write_report(out, d / "report.md")
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--move", default="sea-all-in", choices=list(MOVES))
    ap.add_argument("--rounds", type=int, default=3)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--model", default="haiku", choices=list(MODELS))
    ap.add_argument("--control", default=None, choices=list(MODELS))
    a = ap.parse_args()
    r = run(a.move, a.rounds, a.seed, a.model, a.control)
    print(f"runs/{r['run_id']}/report.md  findings: {len(r['debrief'].get('findings', []))}  spent so far: ${llm.spent_usd():.3f}")
