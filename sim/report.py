"""Markdown debrief from a transcript: findings with the round and the data rows behind them."""
from __future__ import annotations

from pathlib import Path


def _c(ids) -> str:
    return ", ".join(f"`{i}`" for i in (ids or [])) or "no citation"


def _m(x: float) -> str:
    return f"{x / 1e6:+,.2f}M"


def _euros(t: dict) -> list[str]:
    """'Euros, round by round': 2-year gross margin per round (sim/world.py, net of spearhead spend), the drivers,
    and the waterfall of which actor's move moved the euros. Empty for transcripts without a world model."""
    ws, w0 = t.get("world_summary"), t.get("world_start")
    if not ws or not w0:
        return []
    L = ["", "## Euros, round by round", "",
         "Gross margin over the next 24 months, net of the spearhead spend and the Harbor Ridge rebate, from the "
         "deterministic world model (`sim/world.py`): every lever effect an actor named and control applied, in play "
         "order. Each line of the waterfall is what that effect adds on top of everything before it, so the lines sum "
         "to the total change vs the no-move world.", "",
         "| Stage | 2-year gross margin (EUR) | vs previous | vs no move |", "|---|---:|---:|---:|",
         f"| No move | {ws['no_move_gross_margin_2y_eur']:,.0f} | | |",
         f"| The move itself | {w0['gross_margin_2y_eur']:,.0f} | {_m(w0['vs_no_move_eur'])} | {_m(w0['vs_no_move_eur'])} |"]
    for r in t["rounds"]:
        w = r.get("world")
        if w:
            L.append(f"| After round {r['round']} | {w['gross_margin_2y_eur']:,.0f} | {_m(w['delta_vs_previous_round_eur'])} "
                     f"| {_m(w['gross_margin_2y_eur'] - ws['no_move_gross_margin_2y_eur'])} |")
    wf = t.get("waterfall", [])
    if wf:
        L += ["", "**Waterfall** (round 0 = the move's own budget):", "", "| Round | Who | Lever | EUR |", "|---:|---|---|---:|"]
        L += [f"| {x['round']} | {x['actor_id']} | `{x['lever']}` | {x['eur']:+,.0f} |" for x in wf]
        L.append(f"| | **Total** | | **{sum(x['eur'] for x in wf):+,.0f}** |")
        by_actor: dict[str, float] = {}
        for x in wf:
            by_actor[x["actor_id"]] = by_actor.get(x["actor_id"], 0.0) + x["eur"]
        L += ["", "By actor: " + "; ".join(f"{k} {_m(v)}" for k, v in sorted(by_actor.items(), key=lambda kv: kv[1]))]
    if t.get("typed"):
        L += ["", f"Lever effects: {ws['lever_effects_valid']} valid, {ws['lever_effects_invalid']} invalid "
                  f"({ws['lever_effects_valid_pct']}% valid); control tried {ws['control_lever_mismatches']} effect(s) no "
                  "actor named or larger than named (rejected or capped)."]
    else:
        L += ["", "This run used the v1 prompts (no typed lever effects): only the move's own budget is priced."]
    if t.get("typed") and "double_count_dropped" in ws:
        L += ["", f"Guards: {ws['double_count_dropped']} win-rate/volume double count(s) dropped; "
                  f"{ws['untouched_market_capped']} effect(s) on a market the move does not touch capped (no fact of the "
                  f"move and no dated event cited); levers held at a data bound at the end: "
                  + (", ".join(f"`{c['lever']}` at {c['bound']} ({c['source']})" for c in ws.get("levers_capped_at_end", []))
                     or "none") + "."]
    rr = ws.get("final_run_rate_month_23_eur")
    if rr:
        L += ["", "Still earning in month 23 (monthly gross margin when the 24-month sum stops): "
                  + "; ".join(f"{k} EUR {v:,.0f}" for k, v in rr.items()) + "."]
    h = t.get("vs_hold")
    if h:
        L += ["", f"### Against holding the budget (`{h['hold_run_id']}`, same seed {h['seed']})", "",
              "The hold play faces the same tariff and competitors with the EUR 6M unspent, so reactions the move did not "
              "cause cancel out. This is the number to compare moves by.", "",
              "| | move - hold (EUR) |", "|---|---:|"]
        L += [f"| after round {x['round']} | {x['eur']:+,.0f} |" for x in h["per_round"]]
        L += [f"| by market: {k} | {v:+,.0f} |" for k, v in h["by_market_2y_eur"].items()]
        L.append(f"| month-23 run-rate (per month) | {h['run_rate_month_23_total_eur']:+,.0f} |")
        L += ["", "Spearhead revenue per euro (`SEA_REV_PER_EUR` = `US_REV_PER_EUR`, no data row) swept: "
                  + "; ".join(f"{k}: {v / 1e6:+.2f}M" for k, v in h["rev_per_eur_sweep"].items())
                  + (". The sign holds across 1..5." if len({v > 0 for v in h["rev_per_eur_sweep"].values()}) == 1
                     else ". The sign flips inside 1..5: the conclusion rests on that assumption.")]
    a = ws.get("assumptions") or {}
    if a:
        L += ["", "Assumptions in the world model (not in the case data; swept in the evidence): "
                  + ", ".join(f"`{k}` = {v:g}" for k, v in a.items()) + "."]
    return L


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
    L += _euros(t)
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
