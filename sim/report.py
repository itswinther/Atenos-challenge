"""Markdown debrief from a transcript: findings with the round and the data rows behind them."""
from __future__ import annotations

from pathlib import Path


def _c(ids) -> str:
    return ", ".join(f"`{i}`" for i in (ids or [])) or "no citation"


def write_report(t: dict, path: Path) -> None:
    d = t["debrief"]
    L = [f"# Counterplay debrief: {t['move']['title']}", "",
         f"Run `{t['run_id']}`: {len(t['rounds'])} rounds, actor model `{t['model']}`, control model `{t['control_model']}`, seed {t['seed']}.", "",
         "## Findings (ranked by euro impact)", ""]
    for f in d.get("findings", []):
        L.append(f"- **{f.get('id', '')} [{f.get('kind', '')}, {f.get('euro_impact', '')}, round {f.get('first_round', '?')}]** "
                 f"{f.get('finding', '')}  \n  Actors: {', '.join(f.get('actors', []))}. Data: {_c(f.get('cites'))}")
    L += ["", "## Decision points", ""]
    for p in d.get("decision_points", []):
        L.append(f"- **{p.get('decide', '')}** by {p.get('by', '')}, on signal: {p.get('on_signal', '')}")
    L += ["", "## Tripwires to watch", "", "| Question | Look at | Holding | Weakened | Not holding | Revisit when |", "|---|---|---|---|---|---|"]
    for w in d.get("tripwires", []):
        L.append("| " + " | ".join(str(w.get(k, "")).replace("|", "/") for k in
                                   ("question", "look_at", "holding", "weakened", "not_holding", "revisit_when")) + " |")
    L += ["", "## How to strengthen the move", ""] + [f"- {s}" for s in d.get("strengthen", [])]
    L += ["", "## The play, round by round", ""]
    for r in t["rounds"]:
        L.append(f"### Round {r['round']}")
        for a in r["reactions"]:
            L.append(f"- **{a['actor_name']}**: {a.get('reaction', '')} ({_c(a.get('cites'))})")
        c = r["control"]
        L.append(f"\n*World update:* {c.get('world_update', '')}")
        for ch in c.get("chains", []):
            L.append(f"- Chain {' -> '.join(ch.get('steps', []))}: {ch.get('description', '')}")
        if c.get("surprise"):
            L.append(f"\n*Surprise for next round:* {c['surprise'].get('event', '')} (plausible because: "
                     f"{c['surprise'].get('plausible_because', '')})")
        ch = r["company"].get("chosen", {})
        L.append(f"\n*Vireon responds:* {ch.get('response', '')}. Change course if: {ch.get('change_course_if', '')}\n")
    path.write_text("\n".join(L), encoding="utf-8")
