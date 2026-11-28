"""The live seat: the leadership team takes Vireon's chair and picks each response, round by round.

After each round the terminal shows what every actor did, the world update, the surprise for the next round and the
three responses the model drafted. The team picks 1, 2 or 3, or types its own response. The play then continues
from the team's choice (the actors in the next round react to it).

Usage:
  python -I sim/live.py --move sea-all-in --rounds 3 --seed 1               # interactive
  python -I sim/live.py --move sea-all-in --rounds 3 --seed 1 --script 1,3,2  # demo / test: picks given up front
Writes runs/rit-live-<move>-s<seed>/ (transcript.json, report.md, report.html, export/). Replays from the LLM cache
when the same picks were played before, so a rehearsed demo runs with no network.
"""
from __future__ import annotations

import argparse
import shutil
import sys
import textwrap
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sim import engine, llm  # noqa: E402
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

    def capture(self, orig):
        def control_turn(*a, **k):
            out = orig(*a, **k)
            reactions = k.get("reactions", a[2] if len(a) > 2 else [])
            self.round_view = {"reactions": reactions, "control": out}
            return out
        return control_turn

    def show_round(self, rnd: int) -> None:
        rule(f"Round {rnd}: how the world answered")
        for r in self.round_view.get("reactions", []):
            print(f"  {r.get('actor_name', r.get('actor_id'))} [{r.get('side', '')}]")
            print(wrap(r.get("reaction", "")))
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


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--move", default="sea-all-in", choices=list(MOVES))
    ap.add_argument("--rounds", type=int, default=3)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--model", default="haiku", choices=list(engine.MODELS))
    ap.add_argument("--script", default=None, help="comma-separated picks, e.g. 1,3,2 (non-interactive)")
    ap.add_argument("--run-id", default=None)
    a = ap.parse_args()
    script = [x.strip() for x in a.script.split(",")] if a.script is not None else None
    run_id = a.run_id or f"{RUN_PREFIX['ritual']}live-{a.move}-s{a.seed}"
    seat = Seat(script)
    before = llm.spent_usd()
    rule(f"Counterplay live seat: {MOVES[a.move]['title']}")
    print(wrap(MOVES[a.move]["text"], "  "))
    show_ledger()
    orig = engine.control_turn
    engine.control_turn = seat.capture(orig)
    try:
        t = engine.run(a.move, a.rounds, a.seed, a.model, run_id=run_id, choose=seat.choose)
    finally:
        engine.control_turn = orig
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
