"""The live seat: the leadership team takes Vireon's chair and picks each response, round by round.

After each round the terminal shows what every actor did, the world update, the surprise for the next round and the
three responses the model drafted. The team picks 1, 2 or 3, or types its own response. The play then continues
from the team's choice (the actors in the next round react to it).

Usage:
  python -I sim/live.py --move sea-all-in --rounds 3 --seed 1               # interactive
  python -I sim/live.py --move sea-all-in --rounds 3 --seed 1 --script 1,3,2  # demo / test: picks given up front
  python -I sim/live.py --typed --move split --seed 1 --script 2,1,1 --run-id live-typed-split-s1
      # typed euro engine (world v2.2): after each round the euro effect so far versus hold (eng-hold-s<seed>)
Writes runs/rit-live-<move>-s<seed>/ (transcript.json, report.md, report.html, export/). Replays from the LLM cache
when the same picks were played before, so a rehearsed demo runs with no network.
"""
from __future__ import annotations

import argparse
import json
import shutil
import sys
import textwrap
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sim import engine, llm, world  # noqa: E402
from sim.contract import RUN_PREFIX  # noqa: E402
from sim.ledger import baseline_state  # noqa: E402
from sim.moves import MOVES  # noqa: E402

W = min(shutil.get_terminal_size((100, 30)).columns, 110)


def wrap(text: str, indent: str = "    ") -> str:
    return textwrap.fill(str(text or ""), W, initial_indent=indent, subsequent_indent=indent)


def rule(title: str = "") -> None:
    print(("== " + title + " ").ljust(W, "=") if title else "=" * W)


def eur(x: float) -> str:
    return f"EUR {x:,.0f}".replace(",", " ")


def meur(x: float) -> str:
    return f"EUR {x / 1e6:+.2f}M over 24 months"


def show_ledger() -> None:
    s = baseline_state()
    a, b = s["us_separators_at_5pct"], s["us_separators_at_15pct"]
    rule("Ledger today (computed from the case data)")
    print(f"  Open US separator orders: {a['orders']}, list value {eur(a['list_value_eur'])}")
    print(f"  Margin at 5% duty: {eur(a['margin_eur'])} ({a['margin_pct']}%)   at 15% duty: {eur(b['margin_eur'])} "
          f"({b['margin_pct']}%)")
    print(f"  Price-protection requests: {a['price_protection_requests']}   Brno US hours: {s['brno']['latest_hours_us']:.0f}"
          f"/week (need 400)   US service renewals: {s['service_renewals']['renewal_rate_pct']}%")


class Seat:
    """Holds what the round showed (captured from the engine's control step) and asks for the team's pick."""

    def __init__(self, script: list[str] | None):
        self.script = list(script) if script is not None else None
        self.round_view: dict = {}
        self.picks: list[dict] = []
        self.wt = None            # the engine's WorldTrack (typed runs)
        self.hold = None          # the hold reference run for this seed (typed runs)
        self.euro_log: list[dict] = []

    def capture(self, orig):
        def control_turn(*a, **k):
            out = orig(*a, **k)
            reactions = k.get("reactions", a[2] if len(a) > 2 else [])
            self.round_view = {"reactions": reactions, "control": out}
            return out
        return control_turn

    def vs_hold_eur(self, rnd: int) -> float | None:
        """Euro effect so far: 24-month gross margin of the current lever state minus the hold run's at the same round."""
        if self.wt is None or self.hold is None or rnd > len(self.hold["rounds"]):
            return None
        h = self.hold["rounds"][rnd - 1]["world"]["levers"]
        return world.simulate(self.wt.levers, None)["gross_margin_2y_eur"] - world.simulate(h, None)["gross_margin_2y_eur"]

    def hook_world(self, orig_init, orig_apply):
        seat = self

        def init(wt, *a, **k):
            orig_init(wt, *a, **k)
            seat.wt = wt

        def apply(wt, rnd, actor_id, effects, level=False):
            out = orig_apply(wt, rnd, actor_id, effects, level)
            if actor_id == engine.COMPANY_ID and rnd > 0:
                v = seat.vs_hold_eur(rnd)
                if v is not None:
                    seat.euro_log.append({"round": rnd, "after_response_eur": round(v, 2)})
                    print(f"\n  >> Round {rnd}: euro effect so far vs hold, after your response: {meur(v)}")
            return out
        return init, apply

    def show_round(self, rnd: int) -> None:
        rule(f"Round {rnd}: how the world answered")
        for r in self.round_view.get("reactions", []):
            print(f"  {r.get('actor_name', r.get('actor_id'))} [{r.get('side', '')}]")
            print(wrap(r.get("reaction", "")))
        v = self.vs_hold_eur(rnd)
        if v is not None:
            print(f"\n  >> Euro effect so far vs hold, after the world's reactions (before your response): {meur(v)}")
        c = self.round_view.get("control", {})
        print("\n  World update:")
        print(wrap(c.get("world_update", "")))
        for ch in c.get("chains", []):
            print(wrap(f"Chain {' -> '.join(ch.get('steps', []))}: {ch.get('description', '')}"))
        if c.get("surprise"):
            print("\n  Surprise coming next round:")
            print(wrap(c["surprise"].get("event", "")))

    def choose(self, company: dict, rnd: int) -> dict:
        self.show_round(rnd)
        opts = company.get("options", [])
        model_pick = company.get("chosen", {})
        rule(f"Round {rnd}: your response")
        for i, o in enumerate(opts, 1):
            print(f"  [{i}] {o.get('response', '')}")
            print(wrap(f"+ {o.get('pros', '')}", "        "))
            print(wrap(f"- {o.get('cons', '')}", "        "))
        print(wrap(f"(The model would pick: {model_pick.get('response', '')})", "  "))
        if self.script is not None:
            raw = self.script.pop(0) if self.script else "1"
            print(f"  scripted pick: {raw}")
        else:
            raw = input("  Pick 1-3, or type your own response: ").strip() or "1"
        if raw.isdigit() and 1 <= int(raw) <= len(opts):
            i = int(raw)
            resp = opts[i - 1].get("response", "")
            same = resp == model_pick.get("response")
            why = (model_pick.get("why", "") if same else
                   f"Picked by the leadership team in the live seat (option {i}). Pros: {opts[i - 1].get('pros', '')}")
            change = model_pick.get("change_course_if", "") if same else ""
            if self.script is None:
                change = input("  Change course if (enter to skip): ").strip() or change
            if not change:
                change = f"The risk in this option shows up: {opts[i - 1].get('cons', '')}"
            pick = {"response": resp, "why": why, "change_course_if": change, "option": i}
        else:
            change = "" if self.script is not None else input("  Change course if: ").strip()
            pick = {"response": raw, "why": "Typed by the leadership team in the live seat.",
                    "change_course_if": change or "(not stated by the team)", "option": 0}
        self.picks.append(pick)
        return pick


def show_outcome(t: dict) -> None:
    rule("Debrief")
    for f in t["debrief"].get("findings", [])[:6]:
        print(wrap(f"{f.get('id', '')} [{f.get('kind', '')}, {f.get('euro_impact', '')}] {f.get('finding', '')}", "  "))
    print("\n  Decision points:")
    for p in t["debrief"].get("decision_points", []):
        print(wrap(f"{p.get('decide', '')} (by {p.get('by', '')})"))
    if t.get("waterfall"):
        print("\n  Euro waterfall vs the no-move baseline:")
        for w in t["waterfall"]:
            print(f"    round {w.get('round')}  {w.get('actor_id', ''):<16} {w.get('lever', ''):<30} {eur(float(w.get('eur') or 0))}")
        print(f"    total {eur(sum(float(w.get('eur') or 0) for w in t['waterfall']))}")
    if t.get("vs_hold"):
        v = t["vs_hold"]
        rr = "   ".join(f"round {p['round']}: {meur(p['eur'])}" for p in v["per_round"])
        rule("Euros versus hold (the EUR 6M not spent), same seed")
        print(wrap(rr, "  "))
        print(wrap(f"Final: {meur(v['move_minus_hold_2y_eur'])}.  Month-23 run-rate vs hold: "
                   f"{eur(v['run_rate_month_23_total_eur'])} per month.  One play, one seed: the 8-seed comparison is in "
                   f"runs/brief/index.html.", "  "))


# ---- programmatic API for the typed live seat (used by web/) ---------------------------------------------------
"""LIVE SEAT API (typed euro engine, world v2.2). All state is plain JSON; the server holds it between requests.
  new_game(move_id, seed) -> state {"move_id","seed","picks":[],"round":0,"done":False,"run_id",...}
  play_round(state, pick=None, free_text=None) -> view dict; MUTATES `state` (also returned as view["state"]).
      First call (round 0) takes no pick and plays round 1. Every later call needs exactly one of pick (1-3, the
      response to the round just shown) or free_text (<= 300 chars), then plays the next round. After the 3rd round's
      pick the play finishes (view["done"] True, view["outcome"] filled; one closing synthesis LLM call).
  (also per round: "surprise_detail" {event,plausible_because,cites}, "round_waterfall" [{actor_id,lever,eur}] of the round)
  view: {"round","done","reactions":[{actor_id,actor_name,side,reaction,why,cites:[file#row],
         lever_effects:[{lever,change,start_month,confidence,cites}],early_signal}],"world_update","chains","surprise",
         "euros_vs_hold_eur" (after the reactions; None if no hold run for the seed),"options":[short strings],
         "options_full":[{response,pros,cons}],"model_pick":int,"state"}
  outcome(state) -> {"waterfall","total_vs_no_move_eur","move_minus_hold_eur","per_round_vs_hold_eur",
         "run_rate_month_23_vs_hold_eur","debrief","run_id"} (state must be done).
  Resumable: state = the picks so far; each call replays earlier rounds from the LLM cache ($0) and pays only for the
  new round. Free text is shown to the actors next round but has NO lever effects (the engine cannot map free text to
  levers), so its euros arrive only through the actors' reactions. Thread-safe: one patch, thread-local context.
  Use one run_id per game (state["run_id"]); give each game its own, e.g. state["run_id"] += "-" + game_id."""
import threading as _th

_CTX = _th.local()
_PATCH_LOCK = _th.Lock()
_PATCHED = False
FREE_TEXT_MAX = 300


class _NeedPick(Exception):
    pass


def _hold_for(seed: int) -> dict | None:
    root = Path(__file__).resolve().parent.parent / "runs"
    for name in (engine.HOLD_RUN.format(seed=seed), f"cmp-hold-s{seed}-typed"):
        p = root / name / "transcript.json"
        if p.exists():
            return json.loads(p.read_text(encoding="utf-8"))
    return None


def _install() -> None:
    global _PATCHED
    with _PATCH_LOCK:
        if _PATCHED:
            return
        o_ct, WT = engine.control_turn, engine.WorldTrack

        def control_turn(*a, **k):
            out = o_ct(*a, **k)
            ctx = getattr(_CTX, "ctx", None)
            if ctx is not None:
                ctx["reactions"] = k.get("reactions", a[2] if len(a) > 2 else [])
                ctx["control"] = out
            return out

        class Track(WT):
            def __init__(self, *a, **k):
                super().__init__(*a, **k)
                ctx = getattr(_CTX, "ctx", None)
                if ctx is not None:
                    ctx["wt"] = self

        engine.control_turn, engine.WorldTrack = control_turn, Track
        _PATCHED = True


def new_game(move_id: str, seed: int) -> dict:
    if move_id not in MOVES:
        raise ValueError(f"unknown move {move_id!r}; one of {list(MOVES)}")
    return {"move_id": move_id, "seed": int(seed), "picks": [], "round": 0, "done": False,
            "run_id": f"web-{move_id}-s{int(seed)}", "rounds_n": 3, "model": "haiku"}


def _make_pick(company: dict, pick, free_text) -> dict:
    opts = company.get("options", [])
    model_pick = company.get("chosen", {})
    if free_text is not None and str(free_text).strip():
        return {"response": str(free_text).strip()[:FREE_TEXT_MAX], "why": "Typed by a judge in the live seat.",
                "change_course_if": "(not stated)", "option": 0}
    i = int(pick)
    o = opts[i - 1]
    same = o.get("response") == model_pick.get("response")
    return {"response": o.get("response", ""),
            "why": model_pick.get("why", "") if same else f"Picked in the live seat (option {i}). Pros: {o.get('pros', '')}",
            "change_course_if": (model_pick.get("change_course_if", "") if same else "")
            or f"The risk in this option shows up: {o.get('cons', '')}", "option": i}


def play_round(state: dict, pick: int | None = None, free_text: str | None = None) -> dict:
    if state.get("done"):
        raise ValueError("game is finished; call outcome(state)")
    _install()
    if state["round"] > 0:
        if free_text is not None and str(free_text).strip():
            if len(str(free_text).strip()) > FREE_TEXT_MAX:
                raise ValueError(f"free_text is longer than {FREE_TEXT_MAX} characters")
        elif pick is None or not 1 <= int(pick) <= 3:
            raise ValueError("pick 1-3 or free_text is required after round 1")
    elif pick is not None or free_text:
        raise ValueError("round 1 takes no pick")
    earlier = list(state["picks"])
    new_picks: list[dict] = []
    ctx: dict = {}

    def choose(company: dict, rnd: int) -> dict:
        if rnd <= len(earlier):
            return earlier[rnd - 1]
        if rnd == state["round"]:                      # the response being given now
            p = _make_pick(company, pick, free_text)
            new_picks.append(p)
            return p
        ctx["company"], ctx["rnd"] = company, rnd
        raise _NeedPick()

    _CTX.ctx = ctx
    t = None
    try:
        try:
            t = engine.run(state["move_id"], state["rounds_n"], state["seed"], state["model"],
                           run_id=state["run_id"], choose=choose, typed=True)
        except _NeedPick:
            pass
    finally:
        _CTX.ctx = None
    state["picks"] = earlier + new_picks
    if t is not None:
        state["done"], state["round"] = True, state["rounds_n"]
        return {"round": state["rounds_n"], "done": True, "reactions": [], "options": [], "options_full": [],
                "euros_vs_hold_eur": None, "state": state, "outcome": outcome(state, t)}
    rnd, company = ctx["rnd"], ctx["company"]
    state["round"] = rnd
    hold = _hold_for(state["seed"])
    reactions = [{"actor_id": r.get("actor_id"), "actor_name": r.get("actor_name"), "side": r.get("side"),
                  "reaction": r.get("reaction"), "why": r.get("why"), "cites": r.get("cites", []),
                  "lever_effects": r.get("lever_effects", []), "early_signal": r.get("early_signal", "")}
                 for r in ctx.get("reactions", [])]
    eur_now = None
    if hold is not None and rnd <= len(hold["rounds"]) and ctx.get("wt") is not None:
        h = hold["rounds"][rnd - 1]["world"]["levers"]
        eur_now = round(world.simulate(ctx["wt"].levers, None)["gross_margin_2y_eur"]
                        - world.simulate(h, None)["gross_margin_2y_eur"], 2)
    ctl = ctx.get("control", {})
    sp = ctl.get("surprise") or {}
    wt = ctx.get("wt")
    # This round's euro rows as the engine has them now: the actors' rows of round `rnd` (the move's round-0 rows come
    # with round 1). The company's own row for this round only exists after the pick, so it is not here; the company's
    # rows of round rnd-1 (the response picked after the previous round, shown in this round's column) are, so the
    # column's rows sum to this round's change in euros_vs_hold_eur once the hold run's round is taken off.
    round_wf = [{"actor_id": w["actor_id"], "lever": w["lever"], "eur": w["eur"]} for w in (wt.waterfall if wt else [])
                if (w.get("round") == rnd and w.get("actor_id") != engine.COMPANY_ID) or (rnd == 1 and w.get("round") == 0)
                or (rnd > 1 and w.get("round") == rnd - 1 and w.get("actor_id") == engine.COMPANY_ID)]
    opts = company.get("options", [])
    mp = next((i + 1 for i, o in enumerate(opts) if o.get("response") == company.get("chosen", {}).get("response")), None)
    return {"round": rnd, "done": False, "reactions": reactions, "world_update": ctl.get("world_update", ""),
            "chains": ctl.get("chains", []), "surprise": sp.get("event", ""),
            "surprise_detail": {"event": sp.get("event", ""), "plausible_because": sp.get("plausible_because", ""),
                                "cites": sp.get("cites", [])} if sp else None,
            "round_waterfall": round_wf,
            "euros_vs_hold_eur": eur_now,
            "options": [str(o.get("response", ""))[:160] for o in opts],
            "options_full": [{"response": o.get("response", ""), "pros": o.get("pros", ""), "cons": o.get("cons", "")}
                             for o in opts],
            "model_pick": mp, "state": state}


def outcome(state: dict, t: dict | None = None) -> dict:
    if not state.get("done"):
        raise ValueError("game not finished")
    if t is None:
        p = Path(__file__).resolve().parent.parent / "runs" / state["run_id"] / "transcript.json"
        t = json.loads(p.read_text(encoding="utf-8"))
    v = t.get("vs_hold")
    if not v and _hold_for(state["seed"]) is not None:
        v = engine.vs_hold(t, _hold_for(state["seed"]))
    v = v or {}
    return {"waterfall": t.get("waterfall", []),
            "total_vs_no_move_eur": t["world_summary"]["total_change_eur"],
            "move_minus_hold_eur": v.get("move_minus_hold_2y_eur"),
            "per_round_vs_hold_eur": [p["eur"] for p in v.get("per_round", [])],
            "run_rate_month_23_vs_hold_eur": v.get("run_rate_month_23_total_eur"),
            "debrief": t.get("debrief", {}), "run_id": state["run_id"]}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--move", default="sea-all-in", choices=list(MOVES))
    ap.add_argument("--rounds", type=int, default=3)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--model", default="haiku", choices=list(engine.MODELS))
    ap.add_argument("--script", default=None, help="comma-separated picks, e.g. 1,3,2 (non-interactive)")
    ap.add_argument("--run-id", default=None)
    ap.add_argument("--typed", action="store_true", help="typed euro engine (world v2.2): euros after each round vs hold")
    a = ap.parse_args()
    script = [x.strip() for x in a.script.split(",")] if a.script is not None else None
    run_id = a.run_id or f"{RUN_PREFIX['ritual']}live-{a.move}-s{a.seed}"
    seat = Seat(script)
    before = llm.spent_usd()
    rule(f"Proven Play live seat: {MOVES[a.move]['title']}")
    print(wrap(MOVES[a.move]["text"], "  "))
    show_ledger()
    orig = engine.control_turn
    engine.control_turn = seat.capture(orig)
    WT = engine.WorldTrack
    o_init, o_apply = WT.__init__, WT.apply
    if a.typed:
        hp = Path(__file__).resolve().parent.parent / "runs" / engine.HOLD_RUN.format(seed=a.seed) / "transcript.json"
        seat.hold = json.loads(hp.read_text(encoding="utf-8")) if hp.exists() else None
        if seat.hold is None:
            print("  (no hold reference run for this seed: euros vs hold not shown)")
        WT.__init__, WT.apply = seat.hook_world(o_init, o_apply)
    try:
        t = engine.run(a.move, a.rounds, a.seed, a.model, run_id=run_id, choose=seat.choose, typed=a.typed)
    finally:
        engine.control_turn = orig
        WT.__init__, WT.apply = o_init, o_apply
    show_outcome(t)
    out = Path(__file__).resolve().parent.parent / "runs" / run_id
    from sim.export import export
    from sim.html_report import write_html
    export(t, out / "export")
    write_html(t, out / "report.html")
    rule()
    print(f"  runs/{run_id}/: transcript.json, report.md, report.html, export/   picks: "
          f"{[p['option'] for p in seat.picks]}   spend log grew by ${llm.spent_usd() - before:.3f} during this run (all lanes)")


if __name__ == "__main__":
    main()
