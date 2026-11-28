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
from sim import data  # noqa: E402
from sim.data import set_as_of, today  # noqa: E402
from sim.actors import ACTORS  # noqa: E402
from sim.ledger import baseline_state  # noqa: E402
from sim.moves import ALL_MOVES, MOVES  # noqa: E402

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
    "hold": [],  # sim/moves.py REFERENCE_MOVES: the EUR 6M is not spent
}
# sim/moves.py PROBE_MOVES: same budget as sea-all-in (the US defence sentence carries no money)
MOVE_LEVERS["sea-all-in-defend"] = [dict(e) for e in MOVE_LEVERS["sea-all-in"]]
# Levers only Vireon's leadership moves (LEVERS "who" == "company"); an actor naming one is invalid.
COMPANY_LEVERS = {k for k, v in LEVERS.items() if v[1] == "company"}
ACTOR_LEVERS = set(LEVERS) - COMPANY_LEVERS
LEVER_RULES = ("Every lever describes Vireon's world (us_win_rate_pct is Vireon's win rate, volumes are Vireon's "
               "volumes). Name only levers your own reaction moves and omit the rest: never give a change of 0. "
               "A change is your TOTAL effect on that lever, as a level against a world where nobody reacts: if you "
               "named the lever before, the new change replaces your earlier one from its start month (it is not added), "
               "unless you set \"additional\": true for a separate new effect on top. Name each behaviour once, on one "
               "lever: deals Vireon loses are us_win_rate_pct or us_volume_change_pct, never both.")
LEVER_SCHEMA = ('"lever_effects": [{"lever": lever id from LEVERS, "change": signed number in the lever\'s unit, '
                '"start_month": int, "confidence": "low|medium|high", "cites": [fact ids]}]')
ACTOR_LEVER_SCHEMA = ('"lever_effects": [{"lever": lever id from LEVERS, "change": signed number in the lever\'s unit '
                      '(your total effect, a level), "start_month": int, "additional": false, '
                      '"confidence": "low|medium|high", "cites": [fact ids]}]')
# Market of each lever, for the untouched-market rule (an effect on a market the move does not touch must cite a fact
# tied to the move or a dated event, else control caps it).
LEVER_MARKET = {k: ("Southeast Asia" if k.startswith("sea_") or k == "sales_effort_sea_index" else "United States")
                for k in LEVERS}
# !!! UNGROUNDED ASSUMPTION (no data row) !!! Share of an uncited untouched-market effect that control keeps.
UNTOUCHED_CAP_SHARE = 0.5
WIN_VOLUME = ("us_win_rate_pct", "us_volume_change_pct")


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


def validate_effects(raw, rnd: int, allowed: set[str] | None = None,
                     level: bool = False) -> tuple[list[dict], list[dict]]:
    """Split an emitted lever_effects list into (valid, invalid). Valid: a LEVERS key (and in `allowed` if given),
    a numeric non-zero change, start_month an integer within the horizon, and today's value plus the change inside
    the lever's physical range (world.PHYSICAL: e.g. no volume change below -100%). start_month before the round's
    start is raised to it (noted as "start_month_raised"); a missing confidence becomes "medium"."""
    valid, invalid = [], []
    base = world.baseline_levers(data.as_of())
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
                elif level and not world.PHYSICAL[e["lever"]][0] <= base[e["lever"]][0] + chg <= world.PHYSICAL[e["lever"]][1]:
                    why = (f"impossible value: {base[e['lever']][0]:g} {chg:+g} is outside the physical range "
                           f"{world.PHYSICAL[e['lever']]}")
        if why:
            invalid.append({"raw": e, "reason": why})
            continue
        v = {"lever": e["lever"], "change": chg, "start_month": max(sm, first),
             "confidence": e.get("confidence") if e.get("confidence") in CONFIDENCE else "medium",
             "cites": [c for c in (e.get("cites") or []) if isinstance(c, str)]}
        if e.get("additional") is True:
            v["additional"] = True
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
               levers: dict | None = None, own: str = "") -> dict:
    facts = rag.search(actor["query"] + " " + move["title"], k=10, actor_id=actor["id"], view=view)
    typed = levers is not None
    lever_part = (f"\n\nLEVERS (the typed variables of Vireon's world; give a lever effect for each one your reaction "
                  f"really moves, relative to its value now; this round starts at month {ROUND_MONTHS * (rnd - 1)}, "
                  f"month 0 = December 2026, months 0 to {HORIZON_MONTHS - 1}; use [] if your reaction moves none). "
                  f"{LEVER_RULES}\n"
                  + levers_block(levers, ACTOR_LEVERS, month=ROUND_MONTHS * (rnd - 1))
                  + "\n\nVIREON'S OWN LEVERS (only Vireon's leadership moves these; you cannot):\n"
                  + levers_block(levers, COMPANY_LEVERS, month=ROUND_MONTHS * (rnd - 1))
                  + f"\n\nYOUR LEVER EFFECTS SO FAR (levels; restating one replaces it):\n{own or '(none)'}") if typed else ""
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
                                    + (", " + ACTOR_LEVER_SCHEMA if typed else "") + "}"},
    ]
    out = llm.chat_json(msgs, model=model, seed=seed, tag=f"actor:{actor['id']}:r{rnd}")
    res = {"actor_id": actor["id"], "actor_name": actor["name"], "side": actor["side"],
           "facts_given": [f["id"] for f in facts], **out}
    if typed:
        res["lever_effects"], res["lever_effects_invalid"] = validate_effects(out.get("lever_effects"), rnd, ACTOR_LEVERS,
                                                                              level=True)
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
    """Lever timelines through the play and the euro waterfall.

    Each player's effect on a lever is kept as its own 24-month contribution. An actor's effect is a level (its total
    effect vs a world where nobody reacts): restating the same lever replaces its earlier value from the new start
    month (latest wins) unless the effect is marked "additional". The move's and the company's effects are decisions
    relative to the value now, so they add. The levers are the baseline plus all contributions, clamped to
    world.lever_bounds() (data-derived; every hit is logged). Every effect group is valued as the change in 2-year
    gross margin it causes on top of everything before it, so the waterfall sums exactly to the total change vs the
    no-move world."""

    def __init__(self, as_of: str | None):
        self.as_of = as_of
        self.base = world.baseline_levers(as_of)
        self.contrib: dict[tuple[str, str], list[float]] = {}
        self.levers = {k: list(v) for k, v in self.base.items()}
        self.cap_log: list[dict] = []
        self.no_move = world.simulate(self.base, as_of)["gross_margin_2y_eur"]
        self.gm = self.no_move
        self.waterfall: list[dict] = []

    def _combine(self, contrib) -> tuple[dict, list[dict]]:
        raw = {k: list(v) for k, v in self.base.items()}
        for (_, lever), c in contrib.items():
            raw[lever] = [x + y for x, y in zip(raw[lever], c)]
        return world.clamp_levers(raw, self.as_of)

    def _with(self, actor_id: str, effects: list[dict], level: bool) -> tuple[dict, list[dict]]:
        contrib = {k: list(v) for k, v in self.contrib.items()}
        notes = []
        for e in effects:
            c = contrib.setdefault((actor_id, e["lever"]), [0.0] * HORIZON_MONTHS)
            s0 = max(0, min(HORIZON_MONTHS - 1, int(e.get("start_month", 0))))
            if level and not e.get("additional"):
                if any(c[s0:]):
                    notes.append({"lever": e["lever"], "replaced_level": round(c[-1], 4), "new_level": e["change"],
                                  "from_month": s0})
                for m in range(s0, HORIZON_MONTHS):
                    c[m] = float(e["change"])
            else:
                for m in range(s0, HORIZON_MONTHS):
                    c[m] += float(e["change"])
        return contrib, notes

    def standalone(self, actor_id: str, effect: dict) -> float:
        """Euros of one actor effect on its own: the state with this actor's contribution on that lever set to the
        effect's level, minus the state with that contribution removed (so a restated level is valued in full)."""
        rest = {k: v for k, v in self.contrib.items() if k != (actor_id, effect["lever"])}
        g0 = world.simulate(self._combine(rest)[0], self.as_of)["gross_margin_2y_eur"]
        self_c, cur = self.contrib, self.contrib
        self.contrib = rest
        try:
            with_e = self._with(actor_id, [dict(effect, additional=False)], True)[0]
        finally:
            self.contrib = cur
        del self_c
        return world.simulate(self._combine(with_e)[0], self.as_of)["gross_margin_2y_eur"] - g0

    def apply(self, rnd: int, actor_id: str, effects: list[dict], level: bool = False) -> list[dict]:
        drivers = []
        for lever in dict.fromkeys(e["lever"] for e in effects):
            self.contrib, notes = self._with(actor_id, [e for e in effects if e["lever"] == lever], level)
            self.levers, log = self._combine(self.contrib)
            self.cap_log = log
            g = world.simulate(self.levers, self.as_of)["gross_margin_2y_eur"]
            d = {"actor_id": actor_id, "lever": lever, "eur": round(g - self.gm, 2)}
            self.gm = g
            drivers.append(d)
            self.waterfall.append({"round": rnd, **d, **({"replaced": notes} if notes else {})})
        return drivers

    def own_text(self, actor_id: str) -> str:
        out = []
        for (aid, lever), c in self.contrib.items():
            if aid == actor_id and any(c):
                m0 = next(m for m, x in enumerate(c) if x)
                out.append(f"- {lever}: {_fmt(c[-1])} (from month {m0})")
        return "\n".join(out)

    def snapshot(self) -> dict:
        r = world.simulate(self.levers, self.as_of)
        top = sorted(self.waterfall, key=lambda w: -abs(w["eur"]))[:5]
        return {"gross_margin_2y_eur": round(r["gross_margin_2y_eur"], 2),
                "vs_no_move_eur": round(r["gross_margin_2y_eur"] - self.no_move, 2),
                "by_market_2y_eur": {k: round(v, 2) for k, v in r["by_market_2y_eur"].items()},
                "components_2y_eur": {k: round(v, 2) for k, v in r["components_2y_eur"].items()},
                "run_rate_month_23_eur": {k: round(v, 2) for k, v in r["run_rate_month_23_eur"].items()},
                "capped": [dict(x) for x in self.cap_log],
                "top_drivers": [{k: w[k] for k in ("actor_id", "lever", "eur")} for w in top]}


def _move_markets(move_effects: list[dict]) -> set[str]:
    return {LEVER_MARKET[e["lever"]] for e in move_effects}


def cap_untouched(applied: list[dict], reactions: list[dict], move: dict, touched: set[str]) -> list[dict]:
    """An actor's effect on a market the move does not touch keeps its full size only if it (or the actor's reaction)
    cites a fact the move cites or a dated event (events_log.csv); otherwise control keeps UNTOUCHED_CAP_SHARE of it.
    Mutates `applied`; returns the log."""
    move_cites = set(move.get("cites", []))
    react_cites = {a["actor_id"]: set(a.get("cites", []) or []) for a in reactions}
    log = []
    for e in applied:
        if LEVER_MARKET[e["lever"]] in touched:
            continue
        cites = set(e.get("cites", [])) | react_cites.get(e["actor_id"], set())
        if cites & move_cites or any(str(c).startswith("events_log.csv#") for c in cites):
            continue
        old = e["change"]
        e["change"] = old * UNTOUCHED_CAP_SHARE
        e["capped_untouched_market"] = old
        log.append({"actor_id": e["actor_id"], "lever": e["lever"], "named": old, "kept": e["change"],
                    "reason": f"{LEVER_MARKET[e['lever']]} is not touched by the move and the effect cites no fact of "
                              f"the move and no dated event; kept {UNTOUCHED_CAP_SHARE:g} of it (ASSUMPTION)"})
    return log


def guard_double_count(applied: list[dict], wt: "WorldTrack") -> tuple[list[dict], list[dict]]:
    """Per actor per round: us_win_rate_pct and us_volume_change_pct both shrink the same US volume. If an actor
    names both and they cite the same facts (overlapping cites, or none), keep only the one worth more euros on its
    own and log the dropped one."""
    kept, dropped = [], []
    by_actor: dict[str, list[dict]] = {}
    for e in applied:
        by_actor.setdefault(e["actor_id"], []).append(e)
    drop_ids = set()
    for aid, effs in by_actor.items():
        w = [e for e in effs if e["lever"] == WIN_VOLUME[0]]
        v = [e for e in effs if e["lever"] == WIN_VOLUME[1]]
        if not (w and v):
            continue
        a, b = w[0], v[0]
        ca, cb = set(a.get("cites", [])), set(b.get("cites", []))
        if not (ca & cb or (not ca and not cb)):
            continue
        ea, eb = wt.standalone(aid, a), wt.standalone(aid, b)
        lose, win, e_lose, e_win = (b, a, eb, ea) if abs(ea) >= abs(eb) else (a, b, ea, eb)
        drop_ids.add(id(lose))
        dropped.append({"actor_id": aid, "dropped": {k: lose[k] for k in ("lever", "change", "start_month")},
                        "dropped_eur_alone": round(e_lose, 2), "kept": {k: win[k] for k in ("lever", "change", "start_month")},
                        "kept_eur_alone": round(e_win, 2),
                        "reason": "win rate and volume named for the same behaviour (same cites): counted once"})
    kept = []
    for e in applied:
        if id(e) not in drop_ids:
            kept.append(e)
        elif any(wt.contrib.get((e["actor_id"], e["lever"]), [])):
            # the actor already holds a level on the dropped lever from an earlier round: reset it to 0 from this
            # effect's start month, so the behaviour is counted once (on the lever kept now)
            kept.append(dict(e, change=0.0, reset_by_double_count_guard=e["change"]))
    return kept, dropped


HOLD_RUN = "eng-hold-s{seed}"


def vs_hold(t: dict, hold: dict) -> dict:
    """move - hold, paired by seed, from the recorded final lever states re-simulated with the current world model:
    per round, at the end, by market, the month-23 run-rate, and the REV_PER_EUR sweep 1..5 (ungrounded constant)."""
    as_of = t.get("as_of")
    lm, lh = t["rounds"][-1]["world"]["levers"], hold["rounds"][-1]["world"]["levers"]
    rm, rh = world.simulate(lm, as_of), world.simulate(lh, as_of)
    sw = world.rev_sweep({"move": lm, "hold": lh}, as_of)
    per_round = [{"round": a["round"], "eur": round(world.simulate(a["world"]["levers"], as_of)["gross_margin_2y_eur"]
                                                    - world.simulate(b["world"]["levers"], as_of)["gross_margin_2y_eur"], 2)}
                 for a, b in zip(t["rounds"], hold["rounds"])]
    return {"hold_run_id": hold["run_id"], "seed": t["seed"],
            "move_minus_hold_2y_eur": round(rm["gross_margin_2y_eur"] - rh["gross_margin_2y_eur"], 2),
            "per_round": per_round,
            "by_market_2y_eur": {k: round(rm["by_market_2y_eur"][k] - rh["by_market_2y_eur"][k], 2) for k in rm["by_market_2y_eur"]},
            "run_rate_month_23_eur": {k: round(rm["run_rate_month_23_eur"][k] - rh["run_rate_month_23_eur"][k], 2)
                                      for k in rm["run_rate_month_23_eur"]},
            "run_rate_month_23_total_eur": round(rm["run_rate_month_23_total_eur"] - rh["run_rate_month_23_total_eur"], 2),
            "rev_per_eur_sweep": {str(v): round(sw["move"][v] - sw["hold"][v], 2) for v in sw["move"]}}


def _find_hold(t: dict) -> dict | None:
    p = ROOT / "runs" / HOLD_RUN.format(seed=t["seed"]) / "transcript.json"
    if t["move_id"] == "hold" or not p.exists():
        return None
    h = json.loads(p.read_text(encoding="utf-8"))
    same = all(h.get(k) == t.get(k) for k in ("model", "control_model", "as_of", "view", "typed")) and \
        len(h["rounds"]) == len(t["rounds"])
    return h if same else None


def _synthesis_facts(rounds: list[dict], limit: int = 60) -> str:
    """Typed debriefs only: the text of every fact the control findings cited (the sources a debrief finding may cite
    for its numbers), and the ledger keys, so the synthesis can check each number against its source."""
    ids = list(dict.fromkeys(c for r in rounds for f in r["control"].get("findings", []) or [] for c in f.get("cites", []) or []
                             if isinstance(c, str)))
    facts = [f for f in (rag.by_id(c) for c in ids) if f][:limit]
    return (f"FACTS CITED IN THE PLAY (cite these ids; take every number from them):\n{_facts_block(facts)}\n\n"
            f"LEDGER KEYS (cite as LEDGER:<key>): {', '.join(baseline_state())}\n\n")


def _drivers_text(waterfall: list[dict]) -> str:
    ranked = [w for w in sorted(waterfall, key=lambda w: -abs(w["eur"])) if w["eur"]][:8]
    cites = ("CITATIONS: cite only fact ids that appear in the findings above, exactly as written; for a ledger number "
             "cite LEDGER:<ledger key>. Never make up an id. Every number you write in a finding (a percentage, a count, "
             "a threshold) must appear in one of the facts that finding cites or in the ledger; if you cannot cite it, "
             "say it in words without the number.\n\n")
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
    move = ALL_MOVES[move_id] if isinstance(move_id, str) else move_id
    move_id = move_id if isinstance(move_id, str) else move.get("id", "custom")
    model = MODELS[model_key]
    control_model = MODELS[control_key or model_key]
    rounds: list[dict] = []
    wt = WorldTrack(as_of)
    move_effects, move_invalid = validate_effects(move.get("lever_effects", MOVE_LEVERS.get(move_id, [])), 1)
    wt.apply(0, MOVE_ID, move_effects)
    touched = _move_markets(move_effects)
    world_start = {"no_move_gross_margin_2y_eur": round(wt.no_move, 2), "move_lever_effects": move_effects,
                   "move_lever_effects_invalid": move_invalid, **wt.snapshot()}
    prev_gm = wt.gm
    for rnd in range(1, rounds_n + 1):
        levers_now = wt.levers if typed else None
        with ThreadPoolExecutor(max_workers=len(ACTORS)) as ex:
            reactions = list(ex.map(lambda a: actor_turn(a, move, rounds, rnd, model, seed, view, levers=levers_now,
                                                         own=wt.own_text(a["id"]) if typed else ""), ACTORS))
        control = (control_turn(move, rounds, reactions, rnd, rnd == rounds_n, control_model, seed, typed=True)
                   if typed else control_turn(move, rounds, reactions, rnd, rnd == rounds_n, control_model, seed))
        drivers = []
        if typed:
            control["untouched_market_capped"] = cap_untouched(control.get("applied", []), reactions, move, touched)
            control["applied"], control["double_count_dropped"] = guard_double_count(control.get("applied", []), wt)
            for a in ACTORS:
                drivers += wt.apply(rnd, a["id"], [e for e in control["applied"] if e["actor_id"] == a["id"]], level=True)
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
        w = {"levers": {k: [round(x, 9) for x in v] for k, v in wt.levers.items()},
             "gross_margin_2y_eur": snap["gross_margin_2y_eur"],
             "delta_vs_previous_round_eur": round(wt.gm - prev_gm, 2), "drivers": drivers,
             "vs_no_move_eur": snap["vs_no_move_eur"], "by_market_2y_eur": snap["by_market_2y_eur"],
             "components_2y_eur": snap["components_2y_eur"], "run_rate_month_23_eur": snap["run_rate_month_23_eur"],
             "capped": snap["capped"]}
        prev_gm = wt.gm
        rounds.append({"round": rnd, "reactions": reactions, "control": control, "company": company, "world": w})
        print(f"round {rnd}: {len(reactions)} reactions, {len(control.get('findings', []))} findings, "
              f"2y margin vs no move EUR {w['vs_no_move_eur'] / 1e6:+.2f}M", file=sys.stderr)
    debrief = (synthesis(move, rounds, control_model, seed, _synthesis_facts(rounds) + _drivers_text(wt.waterfall)) if typed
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
        "double_count_dropped": sum(len(r["control"].get("double_count_dropped", [])) for r in rounds),
        "untouched_market_capped": sum(len(r["control"].get("untouched_market_capped", [])) for r in rounds),
        "levers_capped_at_end": [dict(x) for x in wt.cap_log],
        "final_run_rate_month_23_eur": world.simulate(wt.levers, as_of)["run_rate_month_23_eur"],
        "assumptions": dict(world.ASSUMPTIONS), "ungrounded_engine_constants": {"UNTOUCHED_CAP_SHARE": UNTOUCHED_CAP_SHARE,
                                                                               "ROUND_MONTHS": ROUND_MONTHS},
        "lever_bounds": {k: list(v) for k, v in world.lever_bounds(as_of).items()}}
    run_id = run_id or f"{move_id}-{model_key}{'-' + control_key if control_key else ''}-s{seed}-r{rounds_n}"
    out = {"run_id": run_id, "move_id": move_id, "move": move, "seed": seed, "model": model, "control_model": control_model,
           "as_of": as_of, "view": view, "typed": typed, "world_start": world_start, "rounds": rounds,
           "waterfall": wt.waterfall, "world_summary": world_summary, "debrief": debrief}
    hold = _find_hold(out) if typed else None
    if hold:
        out["vs_hold"] = vs_hold(out, hold)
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
        if abs(g - ws["final_gross_margin_2y_eur"]) > 1:  # levers are stored rounded to 9 decimals
            bad.append(f"final levers recompute to {g:,.0f}, transcript says {ws['final_gross_margin_2y_eur']:,.0f}")
    bounds = world.lever_bounds(t.get("as_of"))
    for r in t["rounds"]:
        for k, v in r["world"]["levers"].items():
            lo, hi, _ = bounds[k]
            if min(v) < lo - 1e-6 or max(v) > hi + 1e-6:
                bad.append(f"round {r['round']}: {k} leaves its bound [{lo:g}, {hi:g}]")
        for e in r["control"].get("applied", []):
            if e["lever"] in COMPANY_LEVERS:
                bad.append(f"round {r['round']}: actor {e['actor_id']} moved company lever {e['lever']}")
        pair = {}
        for e in r["control"].get("applied", []):
            if e["lever"] in WIN_VOLUME and "reset_by_double_count_guard" not in e:
                pair.setdefault(e["actor_id"], []).append(e)
        for aid, es in pair.items():
            if len({e["lever"] for e in es}) == 2:
                ca, cb = (set(e.get("cites", [])) for e in es)
                if ca & cb or (not ca and not cb):
                    bad.append(f"round {r['round']}: {aid} still counts win rate and volume for the same cites")
    if "vs_hold" in t:
        h = t["vs_hold"]
        if abs(sum(x["eur"] for x in h["per_round"][-1:]) - h["move_minus_hold_2y_eur"]) > 1:
            bad.append("vs_hold: last round != final move - hold")
    if ws["lever_effects_valid_pct"] is None or ws["lever_effects_valid_pct"] < min_valid_pct:
        bad.append(f"lever effects valid {ws['lever_effects_valid_pct']}% < {min_valid_pct}%")
    return bad


def selftest() -> int:
    """The typed round loop with a scripted fake LLM (no network, no spend): latest-wins levels, "additional",
    an impossible value rejected, the win x volume guard (incl. resetting an earlier level), the untouched-market
    cap, the data-bound clamp, and check_transcript on the result."""
    import shutil
    ev = "events_log.csv#2026-10-22-26"

    def fake(msgs, model=None, seed=0, tag="", max_tokens=0, **kw):
        if tag.startswith("actor:"):
            aid, rnd = tag.split(":")[1], int(tag.split(":")[2][1:])
            effs = {"sea_customers": [{"lever": "sea_volume_change_pct", "change": -4, "start_month": 0, "cites": ["x.csv#a"]}],
                    "sea_competitor": [{"lever": "sea_volume_change_pct", "change": -2, "start_month": 3, "additional": True,
                                        "cites": [ev]}] if rnd == 2 else [],
                    "us_customers": [{"lever": "us_win_rate_pct", "change": -3, "start_month": 0, "cites": [ev]},
                                     {"lever": "us_volume_change_pct", "change": -6, "start_month": 0, "cites": [ev]}],
                    "us_competitor": [{"lever": "us_volume_change_pct", "change": -150, "start_month": 0, "cites": [ev]},
                                      {"lever": "us_win_rate_pct", "change": -30, "start_month": 0, "cites": ["y.csv#b"]}],
                    "harbor_ridge": [{"lever": "hr_effort_index", "change": -8, "start_month": 0,
                                      "cites": ["incentive_plan_2027.csv#x"]}]}.get(aid, [])
            return {"reaction": aid, "why": "", "cites": [], "effects_on_vireon": [], "early_signal": "", "assumptions": [],
                    "lever_effects": effs}
        if tag.startswith("control:"):
            return {"world_update": "", "chains": [], "findings": [], "surprise": None}
        if tag.startswith("company:"):
            return {"options": [{"response": "stay", "pros": "", "cons": "", "lever_effects": []}],
                    "chosen": {"option": 1, "response": "stay", "why": "", "change_course_if": ""}, "cites": []}
        return {"findings": [], "decision_points": [], "tripwires": [], "strengthen": []}

    real = llm.chat_json
    llm.chat_json = fake
    rid = "eng-selftest"
    try:
        t = run("sea-all-in", 3, 1, "haiku", run_id=rid, typed=True)
    finally:
        llm.chat_json = real
        shutil.rmtree(ROOT / "runs" / rid, ignore_errors=True)
    lv, r1 = t["rounds"][-1]["world"]["levers"], t["rounds"][0]
    lo = world.lever_bounds()["us_win_rate_pct"][0]
    resets = [e for r in t["rounds"] for e in r["control"]["applied"] if "reset_by_double_count_guard" in e]
    tests = {
        "latest wins, 'additional' adds: SEA volume -4 then -2 on top = -6": lv["sea_volume_change_pct"][-1] == -6.0,
        "-150% volume rejected as impossible": any("impossible" in e["reason"] for a in r1["reactions"]
                                                    for e in a["lever_effects_invalid"]),
        "win x volume on the same cites counted once per round": [len(r["control"]["double_count_dropped"])
                                                                  for r in t["rounds"]] == [1, 1, 1],
        "an earlier level on the dropped lever is reset": bool(resets),
        "untouched-market effect without a dated cite halved (HR effort 100 - 8 x 0.5 = 96)": lv["hr_effort_index"][-1] == 96.0,
        "win rate clamped at its data bound": abs(lv["us_win_rate_pct"][-1] - lo) < 1e-6,
        "bound hit logged with its source": any(c["lever"] == "us_win_rate_pct" and c["source"]
                                                for c in t["world_summary"]["levers_capped_at_end"]),
        "check_transcript passes": not check_transcript(t, min_valid_pct=0),
    }
    for k, ok in tests.items():
        print(("ok   " if ok else "FAIL ") + k)
    print("ok" if all(tests.values()) else "FAIL")
    return 0 if all(tests.values()) else 1


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--move", default="sea-all-in", choices=list(ALL_MOVES))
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
    ap.add_argument("--selftest", action="store_true", help="the typed round loop with a fake LLM (offline) and exit")
    a = ap.parse_args()
    if a.selftest:
        sys.exit(selftest())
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
