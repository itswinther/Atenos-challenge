"""Compare the alternatives under common random numbers: same seeds, same actors, same rounds, only the move changes.

Per move: the debrief findings, which items of the frozen answer key its plays face (eval/score.py, judge only; the
key is never shown to the simulator), the recurring responses per actor (eval/ensemble.py clustering), and, when
the transcripts carry `world` / `waterfall` (sim/contract.py), the two-year gross margin per round. Then one LLM call
writes "how to strengthen each" from the debriefs, citing finding and strengthen ids; uncited or unknown ids are
dropped and counted.

Run ids: cmp-<move>-s<seed>. Usage:
  python -I eval/compare.py --moves sea-all-in,us-all-in,split,staged --n 3 --rounds 3 [--workers 4] [--no-score] [--rerun]
  --typed runs typed plays (actors emit lever effects, the engine prices each round; run ids end in -typed).
  --seeds 1,3,4 picks explicit seeds instead of 1..n (e.g. to keep a full common-random-numbers set when one play failed).
Writes runs/cmp-summary/summary-n<n>-r<rounds>.json (or summary-s<seeds>-r<rounds>.json) and .md (the comparison table).
"""
from __future__ import annotations

import argparse
import json
import statistics
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from sim import llm  # noqa: E402
from sim.contract import RUN_PREFIX  # noqa: E402
from sim.moves import MOVES  # noqa: E402
from eval import ensemble  # noqa: E402

PRE = RUN_PREFIX["compare"]


def score_plays(plays: list[dict]) -> dict:
    from eval.score import KEY, score
    with ThreadPoolExecutor(max_workers=4) as ex:
        res = list(ex.map(lambda t: score(t["debrief"].get("findings", []), t["run_id"]), plays))
    per_item = {k["id"]: 0 for k in KEY["items"]}
    matched = []
    for t, r in zip(plays, res):
        ids = {f.get("id") or f"F{i + 1}" for i, f in enumerate(t["debrief"].get("findings", []))}
        m = sorted({i["key_id"] for i in r["items"] if i.get("finding_id") in ids and i.get("key_id") in per_item})
        matched.append(m)
        for k in m:
            per_item[k] += 1
    return {"per_play": [{"run_id": t["run_id"], "recall": r["recall"], "n_key": r["n_key"], "matched": m}
                         for t, r, m in zip(plays, res, matched)],
            "per_item_plays": per_item, "n_key": len(KEY["items"]), "judge": res[0].get("judge") if res else None}


def strengthen(summaries: dict[str, dict], plays: dict[str, list[dict]]) -> dict:
    """One LLM call: how to strengthen each move, citing debrief ids (<run_id>:F<n> or <run_id>:S<n>)."""
    ctx, valid = {}, set()
    for mid, ts in plays.items():
        rows = []
        for t in ts:
            d = t["debrief"]
            for i, f in enumerate(d.get("findings", [])):
                fid = f"{t['run_id']}:{f.get('id') or f'F{i + 1}'}"
                valid.add(fid)
                rows.append({"id": fid, "finding": f.get("finding", ""), "euro_impact": f.get("euro_impact", "")})
            for i, s in enumerate(d.get("strengthen", [])):
                sid = f"{t['run_id']}:S{i + 1}"
                valid.add(sid)
                rows.append({"id": sid, "strengthen": s})
        top = [{"actor": a["actor_name"], "response": x["label"], "plays": f"{x['count']} of {x['n_plays']}"}
               for a in summaries[mid]["actors"] for x in a["types"][:2]]
        ctx[mid] = {"title": MOVES[mid]["title"], "move": MOVES[mid]["text"], "debriefs": rows, "recurring_responses": top}
    msgs = [
        {"role": "system", "content": "You advise a leadership team comparing strategic alternatives that were each "
                                      "rehearsed several times in a war-game. Use only the debriefs given; cite the ids "
                                      "you rely on, exactly as written. Do not invent numbers. Answer with one JSON object only."},
        {"role": "user", "content": f"ALTERNATIVES AND THEIR DEBRIEFS:\n{json.dumps(ctx, ensure_ascii=False)}\n\n"
                                    "For each alternative: its biggest weakness across the plays, then 2 to 4 concrete ways "
                                    "to strengthen it (what to change in the move, at most 30 words each), each citing the "
                                    "debrief ids it rests on. Then one sentence: which alternative holds up best across the "
                                    "plays and why, citing ids.\n"
                                    'JSON: {"moves": {"<move id>": {"biggest_weakness": str, "weakness_cites": [ids], '
                                    '"strengthen": [{"change": str, "cites": [ids]}]}}, "overall": str, "overall_cites": [ids]}'},
    ]
    out = llm.chat_json(msgs, model=llm.CHEAP, seed=0, temperature=0.0, tag="cmp-strengthen", max_tokens=6000)
    invalid = []

    def keep(cs):
        good = [c for c in cs or [] if c in valid]
        invalid.extend(c for c in cs or [] if c not in valid)
        return good
    res = {}
    for mid in plays:
        m = (out.get("moves") or {}).get(mid, {})
        items = [{"change": s.get("change", ""), "cites": keep(s.get("cites"))} for s in m.get("strengthen", [])]
        res[mid] = {"biggest_weakness": m.get("biggest_weakness", ""), "weakness_cites": keep(m.get("weakness_cites")),
                    "strengthen": [s for s in items if s["cites"]],
                    "dropped_uncited": sum(1 for s in items if not s["cites"])}
    return {"moves": res, "overall": out.get("overall", ""), "overall_cites": keep(out.get("overall_cites")),
            "invalid_cites": invalid}


def _last_world(ts: list[dict], key: str) -> list[float]:
    """Last-round world value per play, only when the engine wrote it (sim/contract.py)."""
    out = []
    for t in ts:
        w = t["rounds"][-1].get("world") if t.get("rounds") else None
        if isinstance(w, dict) and isinstance(w.get(key), (int, float)):
            out.append(float(w[key]))
    return out


def _range(v: list[float]) -> str:
    return f"EUR {statistics.median(v) / 1e6:.2f}M [{min(v) / 1e6:.2f}, {max(v) / 1e6:.2f}]" if v else "n/a"


def to_markdown(r: dict) -> str:
    seeds = ", ".join(str(s) for s in r["seeds"])
    L = [f"# Alternatives compared under common random numbers", "",
         f"Each move played on seeds {seeds}, {r['rounds']} rounds, same 8 actors, actor and control model `{r['model']}`. "
         "Only the move changes. Euros come from the deterministic world model when the engine writes it; recall is on the "
         f"frozen answer key (written for the SEA proposal; judge `{r.get('judge')}`). World model at summary time: "
         + ("**STUB (sim/world.py returns zeros); any euro below is not a result**" if r.get("world_model_stub") else "real")
         + ".", "",
         "| Move | Plays | Findings per play | Key items faced (recall per seed) | Key items, plays that face each | "
         "Top recurring responses | 2-year gross margin, last round (median [min, max]) | vs no move, last round |",
         "|---|---|---|---|---|---|---|---|"]
    for mid, m in r["moves"].items():
        sc = m.get("score")
        rec = ", ".join(str(p["recall"]) for p in sc["per_play"]) + f" of {sc['n_key']}" if sc else "not scored"
        items = ", ".join(f"{k} {v}/{len(m['plays'])}" for k, v in sc["per_item_plays"].items() if v) if sc else ""
        top = sorted(((x["count"], a["actor_name"].split(" (")[0], x["label"]) for a in m["summary"]["actors"]
                      for x in a["types"]), key=lambda z: -z[0])[:3]
        tops = "<br>".join(f"{n} of {len(m['plays'])}: {who}: {lab}" for n, who, lab in top)
        eur = _range(m["euro_last_round"]) if m["euro_last_round"] else "n/a (no world field in transcripts)"
        vsn = _range(m.get("euro_vs_no_move_last_round") or []) if m.get("euro_vs_no_move_last_round") else "n/a"
        nf = sum(1 for f in r.get("failed") or [] if f["move_id"] == mid)
        L.append(f"| {mid} | {len(m['plays'])}{f' (+{nf} failed)' if nf else ''} | {m['findings_per_play']:.1f} | {rec} | {items or '-'} | {tops} | {eur} | {vsn} |")
    for f in r.get("failed") or []:
        L += ["", f"**Failed play, left out of the table:** {f['move_id']} seed {f['seed']}: {f['error'][:200]}"]
    st = r.get("strengthen")
    if st:
        L += ["", "## How to strengthen each (one LLM call over the debriefs; every line cites them)", ""]
        for mid, s in st["moves"].items():
            L.append(f"### {mid}: {MOVES[mid]['title']}")
            L.append(f"- **Biggest weakness:** {s['biggest_weakness']} ({', '.join(s['weakness_cites']) or 'no valid cite'})")
            L += [f"- {x['change']} ({', '.join(x['cites'])})" for x in s["strengthen"]]
            if s["dropped_uncited"]:
                L.append(f"- ({s['dropped_uncited']} suggestion(s) dropped: no valid citation)")
            L.append("")
        L.append(f"**Across the plays:** {st['overall']} ({', '.join(st['overall_cites']) or 'no valid cite'})")
        L.append(f"\nInvalid citations dropped: {len(st['invalid_cites'])}.")
    L += ["", "## Per move: euros per round and recurring findings", ""]
    for mid, m in r["moves"].items():
        L.append(f"### {mid}")
        e = m["summary"]["euros"]
        if e:
            L += [f"- Round {x['round']}: median EUR {x['median'] / 1e6:.2f}M [{x['min'] / 1e6:.2f}, {x['max'] / 1e6:.2f}] over {x['n']} plays"
                  for x in e["per_round"]]
            L += [f"- Driver {d['actor_id']} / {d['lever']}: EUR {d['median_eur'] / 1e6:.2f}M ({d['plays']} plays)" for d in e["top_drivers"][:5]]
        else:
            L.append("- Euros per round: n/a (transcripts carry no `world` field yet)")
        for x in m["summary"]["findings"]["themes"][:6]:
            L.append(f"- Finding in {x['count']} of {x['n_plays']} plays: {x['label']}")
        L.append("")
    return "\n".join(L) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--moves", default=",".join(MOVES))
    ap.add_argument("--n", type=int, default=3, help="seeds 1..n, the same for every move")
    ap.add_argument("--seeds", default=None, help="explicit seeds, e.g. 1,3,4 (overrides --n)")
    ap.add_argument("--rounds", type=int, default=3)
    ap.add_argument("--model", default="haiku")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--no-score", action="store_true")
    ap.add_argument("--out-json", default=None)
    ap.add_argument("--rerun", action="store_true", help="ignore finished transcripts on disk (use after an engine upgrade)")
    ap.add_argument("--typed", action="store_true", help="typed plays with euros per round (run ids cmp-<move>-s<seed>-typed)")
    a = ap.parse_args()
    ensemble.REUSE_DISK = not a.rerun
    ensemble.TYPED = a.typed
    sfx = ensemble.TYPED_SUFFIX if a.typed else ""
    moves = [m.strip() for m in a.moves.split(",") if m.strip()]
    for m in moves:
        if m not in MOVES:
            sys.exit(f"unknown move {m}; known: {list(MOVES)}")
    seeds = [int(x) for x in a.seeds.split(",")] if a.seeds else list(range(1, a.n + 1))
    before = llm.spent_usd()
    print(f"compare {moves} x seeds {seeds}: spent before ${before:.3f}", file=sys.stderr)
    specs = [(m, 0, s, a.rounds, a.model, f"{PRE}{m}-s{s}{sfx}", False) for m in moves for s in seeds]
    all_plays = ensemble.run_plays(specs, a.workers)
    plays = {m: [t for t in all_plays if t["move_id"] == m] for m in moves}
    llm.set_run(f"{PRE}summary")
    from sim import world
    stub = bool(world.simulate(world.baseline_levers()).get("stub"))
    res = {"world_model_stub": stub, "moves": {}, "seeds": seeds, "rounds": a.rounds, "model": all_plays[0]["model"], "judge": None}
    for m in moves:
        ts = plays[m]
        summ = ensemble.summarize(m, ts)
        sc = None if a.no_score else score_plays(ts)
        if sc:
            res["judge"] = sc["judge"]
        last = _last_world(ts, "gross_margin_2y_eur")
        vs = _last_world(ts, "vs_no_move_eur")
        res["moves"][m] = {"plays": [t["run_id"] for t in ts], "summary": summ, "score": sc,
                           "findings_per_play": statistics.mean(len(t["debrief"].get("findings", [])) for t in ts),
                           "euro_last_round": last, "euro_vs_no_move_last_round": vs}
    res["failed"] = list(ensemble.FAILED)
    res["strengthen"] = strengthen({m: res["moves"][m]["summary"] for m in moves}, plays)
    res["spent_usd_before"], res["spent_usd_after"] = round(before, 4), round(llm.spent_usd(), 4)
    out = Path(a.out_json) if a.out_json else ROOT / "runs" / f"{PRE}summary" / (f"summary-s{'-'.join(map(str, seeds))}-r{a.rounds}{sfx}.json" if a.seeds else f"summary-n{a.n}-r{a.rounds}{sfx}.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    md = to_markdown(res)
    out.with_suffix(".md").write_text(md, encoding="utf-8")
    print(md)
    print(f"wrote {out} and {out.with_suffix('.md')}; spent ${before:.3f} -> ${llm.spent_usd():.3f}", file=sys.stderr)


if __name__ == "__main__":
    main()
