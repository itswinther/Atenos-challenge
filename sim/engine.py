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
from sim import llm, rag, world  # noqa: E402
from sim.contract import HORIZON_MONTHS, LEVERS  # noqa: E402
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


# ---- typed actions (sim/contract.py LEVERS) -------------------------------------------------------------------
ROUND_MONTHS = 3  # each round is "the next three months": round r starts at month 3 * (r - 1)
CONFIDENCE = ("low", "medium", "high")
COMPANY_ID = "vireon"
MOVE_ID = "vireon_move"
# The move's own levers (round 0). A custom move dict may carry its own "lever_effects". Request to MAIN: move
# these into sim/moves.py.
MOVE_LEVERS = {
    "sea-all-in": [{"lever": "sea_spend_eur_m", "change": 6.0, "start_month": 0, "confidence": "high",
                    "cites": ["spearhead_budget.csv#Total"]}],
    "us-all-in": [{"lever": "us_spend_eur_m", "change": 6.0, "start_month": 0, "confidence": "high",
                   "cites": ["spearhead_budget.csv#Total"]}],
    # the split and staged moves on main (sim/moves.py, another lane): their budget lines as stated in the move text
    "split": [{"lever": "sea_spend_eur_m", "change": 3.5, "start_month": 0, "confidence": "high",
               "cites": ["spearhead_budget.csv#Total"]},
              {"lever": "us_spend_eur_m", "change": 2.5, "start_month": 0, "confidence": "high",
               "cites": ["spearhead_budget.csv#Total"]}],
    # staged: EUR 2.5M to SEA now; the EUR 3.5M held to the Feb 2027 checkpoint (month 3) is a later company choice
    "staged": [{"lever": "sea_spend_eur_m", "change": 2.5, "start_month": 0, "confidence": "high",
                "cites": ["spearhead_budget.csv#Total"]}],
}
# Levers only Vireon's leadership moves (LEVERS "who" == "company"); an actor naming one is invalid.
COMPANY_LEVERS = {k for k, v in LEVERS.items() if v[1] == "company"}
ACTOR_LEVERS = set(LEVERS) - COMPANY_LEVERS
LEVER_RULES = ("Every lever describes Vireon's world (us_win_rate_pct is Vireon's win rate, volumes are Vireon's "
               "volumes). Name only levers your own reaction moves and omit the rest: never give a change of 0.")
LEVER_SCHEMA = ('"lever_effects": [{"lever": lever id from LEVERS, "change": signed number in the lever\'s unit, '
                '"start_month": int, "confidence": "low|medium|high", "cites": [fact ids]}]')


def _fmt(x: float) -> str:
    return f"{x:g}" if abs(x) < 1e6 else f"{x:.3g}"


def levers_block(levers: dict[str, list[float]], only: set[str] | None = None, month: int = 0) -> str:
    """The lever menu shown to a player: id, unit, who moves it, value at `month` (the round's start) and at the
    horizon end if it changes after that."""
    out = []
    month = max(0, min(HORIZON_MONTHS - 1, month))
    for k, (unit, who, meaning) in LEVERS.items():
        if only is not None and k not in only:
            continue
        v = levers[k]
        now = _fmt(v[month]) + (f" -> {_fmt(v[-1])} by month {len(v) - 1}" if abs(v[-1] - v[month]) > 1e-9 else "")
        out.append(f"- {k} ({unit}; moved by {who}): {meaning}. Now: {now}")
    return "\n".join(out)


def validate_effects(raw, rnd: int, allowed: set[str] | None = None) -> tuple[list[dict], list[dict]]:
    """Split an emitted lever_effects list into (valid, invalid). Valid: a LEVERS key (and in `allowed` if given),
    a numeric non-zero change, start_month an integer within the horizon. start_month before the round's start is
    raised to it (noted as "start_month_raised"); a missing confidence becomes "medium"."""
    valid, invalid = [], []
    if not isinstance(raw, list):
        return [], ([{"raw": raw, "reason": "lever_effects is not a list"}] if raw not in (None, "") else [])
    first = ROUND_MONTHS * (rnd - 1)
    for e in raw:
        why = None
        if not isinstance(e, dict):
            why = "not an object"
        elif e.get("lever") not in LEVERS:
            why = "unknown lever"
        elif allowed is not None and e["lever"] not in allowed:
            why = "lever not movable by this player (company levers are Vireon's)"
        else:
            try:
                chg = float(e.get("change"))
                sm = int(round(float(e.get("start_month", first))))
            except (TypeError, ValueError):
                why = "change or start_month not a number"
            else:
                if chg != chg or chg == 0:
                    why = "change is zero or NaN"
                elif not 0 <= sm < HORIZON_MONTHS:
                    why = "start_month outside the horizon"
        if why:
            invalid.append({"raw": e, "reason": why})
            continue
        v = {"lever": e["lever"], "change": chg, "start_month": max(sm, first),
             "confidence": e.get("confidence") if e.get("confidence") in CONFIDENCE else "medium",
             "cites": [c for c in (e.get("cites") or []) if isinstance(c, str)]}
        if sm < first:
            v["start_month_raised"] = sm
        valid.append(v)
    return valid, invalid


def reconcile_control(applied_raw, reactions: list[dict], rnd: int) -> tuple[list[dict], list[dict]]:
    """The control step may apply only levers an actor named this round, with the same sign and at most the named
    size (Snow Globe failure mode: control inventing moves). Returns (applied, mismatches). If control returned no
    "applied" list, every named effect is applied as the actor stated it."""
    named = {(a["actor_id"], e["lever"]): e for a in reactions for e in a.get("lever_effects", [])}
    if not isinstance(applied_raw, list):
        return [dict(e, actor_id=aid, applied_by="actor (control gave no applied list)") for (aid, _), e in named.items()], []
    applied, mismatches = [], []
    for e in applied_raw:
        if not isinstance(e, dict):
            mismatches.append({"raw": e, "reason": "not an object"})
            continue
        key = (e.get("actor_id"), e.get("lever"))
        if key not in named:
            mismatches.append({"raw": e, "reason": "control applied a lever this actor did not name"})
            continue
        ok, bad = validate_effects([{**named[key], **{k: e[k] for k in ("change", "start_month") if k in e}}], rnd)
        if bad:
            mismatches.append({"raw": e, "reason": bad[0]["reason"]})
            continue
        v, n = ok[0], named[key]
        if v["change"] * n["change"] < 0:
            mismatches.append({"raw": e, "reason": "control flipped the sign of the named effect"})
            continue
        if abs(v["change"]) > abs(n["change"]) + 1e-9:
            mismatches.append({"raw": e, "reason": f"control enlarged the effect; capped at the named {n['change']:g}"})
            v["change"] = n["change"]
        applied.append(dict(v, actor_id=key[0], why=str(e.get("why", ""))[:300]))
    return applied, mismatches


def actor_turn(actor: dict, move: dict, rounds: list[dict], rnd: int, model: str, seed: int, view: str = "god",
               levers: dict | None = None) -> dict:
    facts = rag.search(actor["query"] + " " + move["title"], k=10, actor_id=actor["id"], view=view)
    typed = levers is not None
    lever_part = (f"\n\nLEVERS (the typed variables of Vireon's world; give a lever effect for each one your reaction "
                  f"really moves, relative to its value now; this round starts at month {ROUND_MONTHS * (rnd - 1)}, "
                  f"month 0 = December 2026, months 0 to {HORIZON_MONTHS - 1}; use [] if your reaction moves none). "
                  f"{LEVER_RULES}\n"
                  + levers_block(levers, ACTOR_LEVERS, month=ROUND_MONTHS * (rnd - 1))
                  + "\n\nVIREON'S OWN LEVERS (only Vireon's leadership moves these; you cannot):\n"
                  + levers_block(levers, COMPANY_LEVERS, month=ROUND_MONTHS * (rnd - 1))) if typed else ""
    msgs = [
        {"role": "system", "content": f"You play {actor['name']} ({actor['side']}) in a strategic response simulation of "
                                      f"Vireon, an industrial pump and separator maker. {actor['persona']} You control: "
                                      f"{actor['controls']}. Stay in role and act in your own interest. {RULES}"},
        {"role": "user", "content": f"Case date: 2026-11-23.\n\nVIREON'S MOVE: {move['title']}\n{move['text']}\n\n"
                                    f"WHAT HAS HAPPENED SO FAR:\n{_history_block(rounds)}\n\nYOUR FACTS:\n{_facts_block(facts)}"
                                    f"{lever_part}\n\n"
                                    f"Round {rnd}: what do you do in the next three months in response, concretely (who, what, "
                                    "when)? Take the others' moves so far into account.\n"
                                    'JSON: {"reaction": str, "why": str, "cites": [fact ids], '
                                    '"effects_on_vireon": [{"metric": str, "direction": "up|down", "why": str}], '
                                    '"early_signal": "what Vireon could observe before this hits", "assumptions": [str]'
                                    + (", " + LEVER_SCHEMA if typed else "") + "}"},
    ]
    out = llm.chat_json(msgs, model=model, seed=seed, tag=f"actor:{actor['id']}:r{rnd}")
    res = {"actor_id": actor["id"], "actor_name": actor["name"], "side": actor["side"],
           "facts_given": [f["id"] for f in facts], **out}
    if typed:
        res["lever_effects"], res["lever_effects_invalid"] = validate_effects(out.get("lever_effects"), rnd, ACTOR_LEVERS)
    return res


def control_turn(move: dict, rounds: list[dict], reactions: list[dict], rnd: int, last: bool, model: str, seed: int,
                 typed: bool = False) -> dict:
    cited = sorted({c for a in reactions for c in a.get("cites", [])})
    facts = [f for f in (rag.by_id(c) for c in cited) if f]
    named = [{"actor_id": a["actor_id"], **{k: e[k] for k in ("lever", "change", "start_month", "confidence")}}
             for a in reactions for e in a.get("lever_effects", [])]
    lever_q = (" 4) Apply the lever effects: for each effect an actor named this round, decide whether it happens "
               "as stated, smaller, later, or not at all, given the other reactions. You may only apply a lever an "
               "actor named, with the same sign and at most the size it named; you never invent a lever effect."
               ) if typed else ""
    lever_in = f"\n\nLEVER EFFECTS NAMED THIS ROUND:\n{json.dumps(named, ensure_ascii=False)}" if typed else ""
    lever_out = (', "applied": [{"actor_id": str, "lever": str, "change": number, "start_month": int, "why": str}]'
                 if typed else "")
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
                                    + lever_in
                                    + f"\n\nFACTS CITED:\n{_facts_block(facts)}\n\n"
                                    "1) How do these reactions combine? Name each chain where one actor's move triggers or "
                                    "amplifies another's. 2) What weaknesses, interactions or opportunities does this round "
                                    "expose for Vireon's move? 3) "
                                    + ("This is the last round: no surprise." if last else
                                       "Inject one surprise event for the next round that the facts make plausible (say which facts).")
                                    + lever_q
                                    + '\nJSON: {"world_update": str, "chains": [{"steps": [actor ids], "description": str, "cites": [ids]}], '
                                    '"findings": [{"finding": str, "kind": "weakness|interaction|opportunity", "actors": [ids], '
                                    '"cites": [ids], "euro_impact": "low|medium|high"}], '
                                    '"surprise": {"event": str, "plausible_because": str, "cites": [ids]} or null'
                                    + lever_out + "}"},
    ]
    out = llm.chat_json(msgs, model=model, seed=seed, tag=f"control:r{rnd}", max_tokens=12000)
    if typed:
        out["applied"], out["lever_mismatches"] = reconcile_control(out.get("applied"), reactions, rnd)
    return out


def _world_block(world: dict | None) -> str:
    """What the leadership sees of the world model after a round: 2-year margin vs no move, the largest drivers."""
    if not world:
        return ""
    lines = [f"\n\nWORLD MODEL (computed from the case data and the lever effects so far; gross margin over 24 months "
             f"net of spearhead spend): EUR {world['gross_margin_2y_eur'] / 1e6:,.1f}M, "
             f"{world['vs_no_move_eur'] / 1e6:+,.1f}M vs no move. Largest drivers so far:"]
    for d in world["top_drivers"]:
        lines.append(f"- {d['actor_id']} / {d['lever']}: EUR {d['eur'] / 1e6:+,.2f}M")
    return "\n".join(lines)


def company_turn(move: dict, rounds: list[dict], rnd: int, model: str, seed: int, levers: dict | None = None,
                 world: dict | None = None) -> dict:
    typed = levers is not None
    company_levers = COMPANY_LEVERS
    lever_part = (f"{_world_block(world)}\n\nOUR LEVERS (give the lever effects of each option, relative to the value "
                  f"now; from month {ROUND_MONTHS * rnd} on at the earliest; [] for none; omit levers an option does not move, "
                  f"never a change of 0; the spend levers are the EUR 6M spearhead budget, so moving money between "
                  f"markets is a minus on one and a plus on the other):\n"
                  + levers_block(levers, company_levers, month=ROUND_MONTHS * rnd)) if typed else ""
    schema = ('JSON: {"options": [{"response": str, "pros": str, "cons": str, ' + LEVER_SCHEMA + '}], '
              '"chosen": {"option": 1|2|3, "response": str, "why": str, "change_course_if": str}, "cites": [ids]}'
              ) if typed else ('JSON: {"options": [{"response": str, "pros": str, "cons": str}], '
                               '"chosen": {"response": str, "why": str, "change_course_if": str}, "cites": [ids]}')
    msgs = [
        {"role": "system", "content": "You are Vireon's leadership team (CEO, CFO, CCO, COO, EVP Services, sales director). "
                                      "You want the most gross margin over the next two years at acceptable risk. " + RULES},
        {"role": "user", "content": f"OUR MOVE: {move['title']}\n{move['text']}\n\nLEDGER:\n"
                                    f"{json.dumps(baseline_state(), separators=(',', ':'))}\n\nSO FAR:\n{_history_block(rounds)}"
                                    f"{lever_part}\n\n"
                                    f"After round {rnd}: list three possible responses (one can be 'stay the course'), then "
                                    "choose one and say what signal would make you change course.\n" + schema},
    ]
    out = llm.chat_json(msgs, model=model, seed=seed, tag=f"company:r{rnd}")
    if typed:
        for o in out.get("options", []) or []:
            if isinstance(o, dict):
                o["lever_effects"], o["lever_effects_invalid"] = validate_effects(o.get("lever_effects"), rnd + 1,
                                                                                  company_levers)
    return out


def company_effects(company: dict) -> tuple[list[dict], str]:
    """The lever effects of Vireon's chosen response: the chosen option's (by number, or by matching text)."""
    ch = company.get("chosen", {}) or {}
    opts = [o for o in company.get("options", []) or [] if isinstance(o, dict)]
    i = ch.get("option")
    try:
        i = int(i)
    except (TypeError, ValueError):
        i = None
    if i is None or not 1 <= i <= len(opts):
        i = next((k + 1 for k, o in enumerate(opts) if o.get("response") == ch.get("response")), None)
    if i is None:
        return [], "own response with no lever effects (typed by the team or not matched to an option)"
    return list(opts[i - 1].get("lever_effects", [])), f"option {i}"


def synthesis(move: dict, rounds: list[dict], model: str, seed: int, drivers_text: str = "") -> dict:
    findings = [dict(f, round=r["round"]) for r in rounds for f in r["control"].get("findings", [])]
    msgs = [
        {"role": "system", "content": "You write the debrief of a strategic response simulation for a leadership team that has "
                                      "one meeting to decide. Be concrete and short. " + RULES},
        {"role": "user", "content": f"MOVE: {move['title']}\n{move['text']}\n\nPLAY:\n{_history_block(rounds)}\n\n"
                                    f"FINDINGS BY ROUND:\n{json.dumps(findings, ensure_ascii=False)}\n\n"
                                    + drivers_text +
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


class WorldTrack:
    """Lever timelines through the play and the euro waterfall: every effect group is applied in play order and its
    euro value is the change in 2-year gross margin it causes on top of everything before it, so the waterfall sums
    exactly to the total change vs the no-move world (compounding shows up as later moves being worth more or less)."""

    def __init__(self, as_of: str | None):
        self.as_of = as_of
        self.levers = world.baseline_levers(as_of)
        self.no_move = world.simulate(self.levers, as_of)["gross_margin_2y_eur"]
        self.gm = self.no_move
        self.waterfall: list[dict] = []

    def apply(self, rnd: int, actor_id: str, effects: list[dict]) -> list[dict]:
        drivers = []
        for lever in dict.fromkeys(e["lever"] for e in effects):
            self.levers = world.apply_effects(self.levers, [e for e in effects if e["lever"] == lever])
            g = world.simulate(self.levers, self.as_of)["gross_margin_2y_eur"]
            d = {"actor_id": actor_id, "lever": lever, "eur": round(g - self.gm, 2)}
            self.gm = g
            drivers.append(d)
            self.waterfall.append({"round": rnd, **d})
        return drivers

    def snapshot(self) -> dict:
        r = world.simulate(self.levers, self.as_of)
        top = sorted(self.waterfall, key=lambda w: -abs(w["eur"]))[:5]
        return {"gross_margin_2y_eur": round(r["gross_margin_2y_eur"], 2),
                "vs_no_move_eur": round(r["gross_margin_2y_eur"] - self.no_move, 2),
                "by_market_2y_eur": {k: round(v, 2) for k, v in r["by_market_2y_eur"].items()},
                "components_2y_eur": {k: round(v, 2) for k, v in r["components_2y_eur"].items()},
                "top_drivers": [{k: w[k] for k in ("actor_id", "lever", "eur")} for w in top]}


def _drivers_text(waterfall: list[dict]) -> str:
    ranked = [w for w in sorted(waterfall, key=lambda w: -abs(w["eur"])) if w["eur"]][:8]
    cites = ("CITATIONS: cite only fact ids that appear in the findings above, exactly as written; for a ledger number "
             "cite LEDGER:<ledger key>. Never make up an id.\n\n")
    if not ranked:
        return cites
    return (cites + "EURO DRIVERS (from the deterministic world model, largest first; the report prints the euro amounts, so "
            "do not quote euro figures in findings):\n"
            + "\n".join(f"- round {w['round']}: {w['actor_id']} moves {w['lever']} ({'gain' if w['eur'] > 0 else 'loss'})"
                        for w in ranked) + "\n\n")


def normalize_ledger_cites(debrief: dict) -> list[list[str]]:
    """Rewrite a debrief citation that names an existing ledger key without the LEDGER: prefix ("instrument_drift",
    "ledger.us_separators_at_5pct") to "LEDGER:<key>". Ids that are facts, or that name no ledger key, stay as they
    are (a made-up id still fails the trace). Returns the [old, new] pairs, recorded in the transcript."""
    keys = set(baseline_state())
    done = []
    for f in debrief.get("findings", []) or []:
        out = []
        for c in f.get("cites", []) or []:
            k = c.split(".", 1)[1] if isinstance(c, str) and c.lower().startswith("ledger.") else c
            if isinstance(c, str) and not rag.by_id(c) and not c.startswith("LEDGER:") and k in keys:
                done.append([c, f"LEDGER:{k}"])
                c = f"LEDGER:{k}"
            out.append(c)
        f["cites"] = out
    return done


def run(move_id: str | dict, rounds_n: int, seed: int, model_key: str = "haiku", control_key: str | None = None,
        as_of: str | None = None, view: str = "god", run_id: str | None = None, choose=None, typed: bool = False) -> dict:
    """One play. `move_id`: a key of MOVES or a move dict {"id", "title", "text", "cites"[, "lever_effects"]}. `as_of`:
    hide data after that date (backtests). `view`: visibility view for actor retrieval (sim/contract.py VIEWS).
    `run_id`: override (use your lane's prefix from contract.RUN_PREFIX). `choose(options_json, round) -> dict`:
    replaces the LLM's choice of Vireon's response (human-in-the-loop); return {"response", "why",
    "change_course_if"[, "option": 1-3]}; the chosen option's lever effects are applied. `typed=True` (new runs) adds lever effects; the default `typed=False` replays the
    v1 prompts (no lever effects; recorded v1 runs replay from the cache) and still computes the move's euros."""
    set_as_of(as_of)
    move = MOVES[move_id] if isinstance(move_id, str) else move_id
    move_id = move_id if isinstance(move_id, str) else move.get("id", "custom")
    model = MODELS[model_key]
    control_model = MODELS[control_key or model_key]
    rounds: list[dict] = []
    wt = WorldTrack(as_of)
    move_effects, move_invalid = validate_effects(move.get("lever_effects", MOVE_LEVERS.get(move_id, [])), 1)
    wt.apply(0, MOVE_ID, move_effects)
    world_start = {"no_move_gross_margin_2y_eur": round(wt.no_move, 2), "move_lever_effects": move_effects,
                   "move_lever_effects_invalid": move_invalid, **wt.snapshot()}
    prev_gm = wt.gm
    for rnd in range(1, rounds_n + 1):
        levers_now = wt.levers if typed else None
        with ThreadPoolExecutor(max_workers=len(ACTORS)) as ex:
            reactions = list(ex.map(lambda a: actor_turn(a, move, rounds, rnd, model, seed, view, levers=levers_now),
                                    ACTORS))
        control = (control_turn(move, rounds, reactions, rnd, rnd == rounds_n, control_model, seed, typed=True)
                   if typed else control_turn(move, rounds, reactions, rnd, rnd == rounds_n, control_model, seed))
        drivers = []
        if typed:
            for a in ACTORS:
                drivers += wt.apply(rnd, a["id"], [e for e in control.get("applied", []) if e["actor_id"] == a["id"]])
        company = company_turn(move, rounds + [{"round": rnd, "reactions": reactions, "control": control,
                                                "company": {}}], rnd, control_model, seed,
                               **({"levers": wt.levers, "world": wt.snapshot()} if typed else {}))
        if choose is not None:
            company["chosen"] = choose(company, rnd)
            company["chosen_by"] = "human"
        if typed:
            effs, how = company_effects(company)
            company["lever_effects"], company["lever_effects_from"] = effs, how
            drivers += wt.apply(rnd, COMPANY_ID, effs)
        snap = wt.snapshot()
        w = {"levers": {k: [round(x, 4) for x in v] for k, v in wt.levers.items()},
             "gross_margin_2y_eur": snap["gross_margin_2y_eur"],
             "delta_vs_previous_round_eur": round(wt.gm - prev_gm, 2), "drivers": drivers,
             "vs_no_move_eur": snap["vs_no_move_eur"], "by_market_2y_eur": snap["by_market_2y_eur"],
             "components_2y_eur": snap["components_2y_eur"]}
        prev_gm = wt.gm
        rounds.append({"round": rnd, "reactions": reactions, "control": control, "company": company, "world": w})
        print(f"round {rnd}: {len(reactions)} reactions, {len(control.get('findings', []))} findings, "
              f"2y margin vs no move EUR {w['vs_no_move_eur'] / 1e6:+.2f}M", file=sys.stderr)
    debrief = (synthesis(move, rounds, control_model, seed, _drivers_text(wt.waterfall)) if typed
               else synthesis(move, rounds, control_model, seed))
    if typed:
        debrief["cites_normalized"] = normalize_ledger_cites(debrief)
    named = [e for r in rounds for a in r["reactions"] for e in a.get("lever_effects", [])]
    named += [e for r in rounds for o in r["company"].get("options", []) or [] if isinstance(o, dict)
              for e in o.get("lever_effects", [])]
    bad = [e for r in rounds for a in r["reactions"] for e in a.get("lever_effects_invalid", [])]
    bad += [e for r in rounds for o in r["company"].get("options", []) or [] if isinstance(o, dict)
            for e in o.get("lever_effects_invalid", [])]
    world_summary = {
        "no_move_gross_margin_2y_eur": round(wt.no_move, 2), "final_gross_margin_2y_eur": round(wt.gm, 2),
        "total_change_eur": round(wt.gm - wt.no_move, 2), "waterfall_sum_eur": round(sum(x["eur"] for x in wt.waterfall), 2),
        "lever_effects_valid": len(named), "lever_effects_invalid": len(bad),
        "lever_effects_valid_pct": round(100 * len(named) / (len(named) + len(bad)), 1) if named or bad else None,
        "control_lever_mismatches": sum(len(r["control"].get("lever_mismatches", [])) for r in rounds),
        "assumptions": dict(world.ASSUMPTIONS)}
    run_id = run_id or f"{move_id}-{model_key}{'-' + control_key if control_key else ''}-s{seed}-r{rounds_n}"
    out = {"run_id": run_id, "move_id": move_id, "move": move, "seed": seed, "model": model, "control_model": control_model,
           "as_of": as_of, "view": view, "typed": typed, "world_start": world_start, "rounds": rounds,
           "waterfall": wt.waterfall, "world_summary": world_summary, "debrief": debrief}
    set_as_of(None)
    d = ROOT / "runs" / run_id
    d.mkdir(parents=True, exist_ok=True)
    (d / "transcript.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    from sim.report import write_report
    write_report(out, d / "report.md")
    return out


def check_transcript(t: dict, min_valid_pct: float = 80.0) -> list[str]:
    """Checks of a typed run's euros: a world state per round with the contract keys, the waterfall sums to the total
    change vs no move within EUR 1, the drivers of each round sum to its delta, the world model recomputes the final
    margin from the recorded levers, and at least `min_valid_pct` of the emitted lever effects are valid."""
    bad = []
    if not t.get("typed"):
        return ["not a typed run (run with typed=True / --typed)"]
    no_move = world.simulate(world.baseline_levers(t.get("as_of")), t.get("as_of"))["gross_margin_2y_eur"]
    ws = t["world_summary"]
    if abs(ws["no_move_gross_margin_2y_eur"] - no_move) > 1:
        bad.append(f"no-move margin {ws['no_move_gross_margin_2y_eur']:,.0f} != world model {no_move:,.0f}")
    wsum = sum(w["eur"] for w in t["waterfall"])
    if abs(wsum - ws["total_change_eur"]) > 1:
        bad.append(f"waterfall sums to {wsum:,.2f}, total change is {ws['total_change_eur']:,.2f}")
    prev = t["world_start"]["gross_margin_2y_eur"]
    for r in t["rounds"]:
        w = r.get("world") or {}
        miss = [k for k in ("levers", "gross_margin_2y_eur", "delta_vs_previous_round_eur", "drivers") if k not in w]
        if miss:
            bad.append(f"round {r['round']}: world lacks {miss}")
            continue
        if set(w["levers"]) != set(LEVERS) or any(len(v) != HORIZON_MONTHS for v in w["levers"].values()):
            bad.append(f"round {r['round']}: levers are not {len(LEVERS)} x {HORIZON_MONTHS} months")
        if abs(w["gross_margin_2y_eur"] - prev - w["delta_vs_previous_round_eur"]) > 1:
            bad.append(f"round {r['round']}: delta does not match the margins")
        if abs(sum(d["eur"] for d in w["drivers"]) - w["delta_vs_previous_round_eur"]) > 1:
            bad.append(f"round {r['round']}: drivers do not sum to the round's delta")
        if any(d["actor_id"] not in {a["id"] for a in ACTORS} | {COMPANY_ID} for d in w["drivers"]):
            bad.append(f"round {r['round']}: a driver is not an actor or the company")
        prev = w["gross_margin_2y_eur"]
    if t["rounds"]:
        last = t["rounds"][-1]["world"]["levers"]
        g = world.simulate(last, t.get("as_of"))["gross_margin_2y_eur"]
        if abs(g - ws["final_gross_margin_2y_eur"]) > 1:  # levers are stored rounded to 4 decimals
            bad.append(f"final levers recompute to {g:,.0f}, transcript says {ws['final_gross_margin_2y_eur']:,.0f}")
    if ws["lever_effects_valid_pct"] is None or ws["lever_effects_valid_pct"] < min_valid_pct:
        bad.append(f"lever effects valid {ws['lever_effects_valid_pct']}% < {min_valid_pct}%")
    return bad


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--move", default="sea-all-in", choices=list(MOVES))
    ap.add_argument("--rounds", type=int, default=3)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--model", default="haiku", choices=list(MODELS))
    ap.add_argument("--control", default=None, choices=list(MODELS))
    ap.add_argument("--typed", action="store_true",
                    help="v2.1 prompts with typed lever effects (the default replays the recorded v1 prompts)")
    ap.add_argument("--run-id", default=None)
    ap.add_argument("--view", default="god", choices=["god", "silo", "leadership"],
                    help="visibility view for actor retrieval (sim/contract.py VIEWS)")
    ap.add_argument("--check", default=None, metavar="TRANSCRIPT", help="check a typed run's euros and exit")
    a = ap.parse_args()
    if a.check:
        problems = check_transcript(json.loads(Path(a.check).read_text(encoding="utf-8")))
        for p in problems:
            print("FAIL " + p)
        print("ok" if not problems else "FAIL")
        sys.exit(1 if problems else 0)
    r = run(a.move, a.rounds, a.seed, a.model, a.control, view=a.view, run_id=a.run_id, typed=a.typed)
    ws = r["world_summary"]
    print(f"runs/{r['run_id']}/report.md  findings: {len(r['debrief'].get('findings', []))}  2y margin vs no move: "
          f"EUR {ws['total_change_eur'] / 1e6:+.2f}M  spent so far: ${llm.spent_usd():.3f}")
