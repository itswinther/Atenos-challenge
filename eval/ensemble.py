"""Ensemble rehearsal: "how often and how widely". N cheap plays of one move, plus a paraphrase control.

Plays: seeds 1..N on the move's own text (para 0), plus `--paras` meaning-preserving rewordings of the move text
(PARAPHRASES below, written by hand; the title stays the same so every actor retrieves the same facts) played on
`--para-seeds` seeds each. If the paraphrased plays show the same response types as the seed plays, the responses
come from the move, not from its wording.

Then, per actor, one cheap LLM call (temperature 0) groups that actor's reactions across all plays and rounds into
response types; each type lists the reaction ids it covers, so every count can be checked against the transcripts.
One more call does the same for the debrief findings. Output: recurrence per actor ("Harbor Ridge pushes competitor
pumps: 7 of 10 plays"), recurrence of findings, the spread, and, when the engine writes them, the euros per round.

Plays run in parallel threads; each play is cached (LLM disk cache, and a finished transcript is reused).
Run ids: ens-<move>-p<para>-s<seed>; for para 0 an existing cmp-<move>-s<seed> play (same text, seed, rounds and
model, see eval/compare.py) is reused instead of a duplicate.

Usage: python -I eval/ensemble.py --move sea-all-in --n 3 --paras 2 --para-seeds 1 --rounds 3 [--workers 4]
       [--rerun] [--out-json runs/ens-<move>/summary-....json] [--out-md ...]
"""
from __future__ import annotations

import argparse
import json
import statistics
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from sim import llm  # noqa: E402
from sim.actors import ACTORS  # noqa: E402
from sim.contract import RUN_PREFIX  # noqa: E402
from sim.moves import ALL_MOVES, MOVES  # noqa: E402

PRE = RUN_PREFIX["ensemble"]
CMP = RUN_PREFIX["compare"]
REUSE_DISK = True  # --rerun sets False: replay every play through the engine (after an engine upgrade); LLM cache still applies
TYPED = False  # --typed: actors emit lever effects and the engine prices every round in euros (sim/world.py); run ids get "-typed"
TYPED_SUFFIX = "-typed"

# Meaning-preserving rewordings of each move's text: same amounts, same uses, same conditions, other words and order.
PARAPHRASES: dict[str, list[str]] = {
    "sea-all-in": [
        "Make Southeast Asia the spearhead market for 2027 and put the whole EUR 6 million spearhead budget there, "
        "growing from the existing Singapore team; the US is not the spearhead market this year. The money goes to: "
        "EUR 2.5M for more sales staff in Singapore, Jakarta and Ho Chi Minh City; EUR 1.5M for distributor partnerships "
        "and the service network; EUR 1.2M for marketing and regional trade fairs; EUR 0.8M for application engineering "
        "for local water utilities. The decision is revisited if the effective US duty on EU dosing-pump imports drops "
        "below 5%.",
        "Next year's spearhead budget of EUR 6 million is spent in Southeast Asia, not the US. Uses: application "
        "engineering for local water utilities (EUR 0.8M), marketing and trade fairs in the region (EUR 1.2M), "
        "distributor partnerships plus service network (EUR 1.5M), and sales team expansion in Singapore, Jakarta and Ho "
        "Chi Minh City (EUR 2.5M), building on the Singapore team. Trigger to revisit: the effective US duty rate on "
        "EU-made dosing pumps falls under 5%.",
    ],
    "us-all-in": [
        "Put the whole EUR 6 million spearhead budget into the US: respond to the tariff and win share back through "
        "Harbor Ridge and Vireon's own presence there. Southeast Asia stays as it is, run by the current Singapore team.",
        "Make the US the 2027 spearhead market with all EUR 6 million: meet the tariff head-on and regain share, both "
        "through Harbor Ridge and through Vireon's own US presence. No extra money for Southeast Asia beyond the existing "
        "Singapore team.",
    ],
    "split": [
        "Do not name a single spearhead market: divide the EUR 6 million budget. EUR 3.5M goes to Southeast Asia (EUR "
        "1.2M sales expansion in Singapore and Jakarta, EUR 1.5M distributor partnerships and service network, EUR 0.8M "
        "application engineering for local water utilities). EUR 2.5M goes to holding the US base with Harbor Ridge: "
        "respond to the four open separator customers asking for price protection, sell jointly with Harbor Ridge where "
        "deals are lost on price, and keep US lifecycle service contracts renewing at list.",
        "The 2027 spearhead budget (EUR 6M) is split two ways. US, EUR 2.5M, to defend the installed base via Harbor "
        "Ridge: an answer for the four open separator accounts that requested price protection, joint selling on "
        "price-lost deals, and list-price renewals of lifecycle service contracts. Southeast Asia, EUR 3.5M: EUR 0.8M "
        "application engineering for local water utilities, EUR 1.5M distributor partnerships and service network, EUR "
        "1.2M sales team expansion in Singapore and Jakarta.",
    ],
    "staged": [
        "Spend EUR 2.5M of the EUR 6 million spearhead budget in Southeast Asia now (EUR 1.5M distributor partnerships "
        "and service network, EUR 0.8M application engineering for local water utilities, EUR 0.2M regional trade "
        "fairs) and keep EUR 3.5M in reserve until a leadership checkpoint at the end of February 2027. At that "
        "checkpoint the reserve goes to the US through Harbor Ridge if any one of three instruments has moved: effective "
        "US duty on EU dosing-pump imports under 6% (15.1% on 2026-11-04), probability of US tariffs ending within 12 "
        "months at 70% or more (31% on 2026-11-15), or lost-on-price share of lost US deals under 25% (30% in October). "
        "If none has moved, the reserve funds sales team expansion in Singapore, Jakarta and Ho Chi Minh City.",
        "Two stages. Now: EUR 2.5M to Southeast Asia, for distributor partnerships and the service network (EUR 1.5M), "
        "application engineering for local water utilities (EUR 0.8M) and regional trade fairs (EUR 0.2M). End of "
        "February 2027: leadership decides where the remaining EUR 3.5M goes. It goes to the US via Harbor Ridge if the "
        "effective US duty on EU dosing pumps is below 6% (it was 15.1% on 2026-11-04), or the market puts 70% or more "
        "on US tariffs ending within 12 months (31% on 2026-11-15), or fewer than 25% of lost US deals are lost on price "
        "(30% in October); otherwise to sales team expansion in Singapore, Jakarta and Ho Chi Minh City.",
    ],
}


def move_variant(move_id: str, para: int) -> dict:
    """para 0 = the move's own text (same prompts as engine runs of MOVES[move_id]); para k = PARAPHRASES[move_id][k-1]."""
    base = ALL_MOVES[move_id]  # includes the reference move "hold" (sim/moves.py REFERENCE_MOVES)
    if para == 0:
        return dict(base, id=move_id)
    return dict(base, id=f"{move_id}-p{para}", text=PARAPHRASES[move_id][para - 1])


def label(para: int, seed: int) -> str:
    return f"p{para}s{seed}"


def _load_if_same(path: Path, move: dict, seed: int, rounds: int, model_key: str) -> dict | None:
    if not path.exists():
        return None
    try:
        t = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return None
    from sim.engine import MODELS
    same = (t.get("move", {}).get("text") == move["text"] and t.get("move", {}).get("title") == move["title"]
            and t.get("seed") == seed and len(t.get("rounds", [])) == rounds and t.get("model") == MODELS[model_key]
            and t.get("view", "god") == "god" and not t.get("as_of") and bool(t.get("typed")) == TYPED)
    return t if same else None


def play(move_id: str, para: int, seed: int, rounds: int, model_key: str = "haiku", run_id: str | None = None,
         reuse_cmp: bool = True) -> dict:
    """One play, reused from disk when the same play exists, else run through sim/engine.py (LLM cache applies)."""
    from sim import engine
    move = move_variant(move_id, para)
    sfx = TYPED_SUFFIX if TYPED else ""
    run_id = run_id or f"{PRE}{move_id}-p{para}-s{seed}{sfx}"
    candidates = [ROOT / "runs" / run_id / "transcript.json"]
    if para == 0 and reuse_cmp:
        candidates.insert(0, ROOT / "runs" / f"{CMP}{move_id}-s{seed}{sfx}" / "transcript.json")
    for c in candidates if REUSE_DISK else []:
        t = _load_if_same(c, move, seed, rounds, model_key)
        if t is not None:
            return t
    # Spend label (sim/llm.set_run is per process: with parallel workers the per-run label is approximate, but every
    # line from this process is still lane 4's). Not part of the cache key.
    llm.set_run(run_id)
    if not TYPED:
        return engine.run(move if para else move_id, rounds, seed, model_key, run_id=run_id)
    if para:  # the paraphrase's id is "<move>-p<k>", so give it the move's own budget levers explicitly
        move = dict(move, lever_effects=engine.MOVE_LEVERS.get(move_id, []))
    return engine.run(move if para else move_id, rounds, seed, model_key, run_id=run_id, typed=True)


MAX_USD: float | None = None  # stop starting new plays once global spend rose this much since START_USD (conservative:
START_USD = 0.0               # other lanes' spend counts too); a skipped play is recorded in FAILED as "budget stop"
FAILED: list[dict] = []  # plays that raised (e.g. an actor reply unparsable on all 3 cached tries); reported, never hidden


def run_plays(specs: list[tuple], workers: int = 4) -> list[dict]:
    """specs: [(move_id, para, seed, rounds, model_key, run_id or None)]. Parallel threads; order kept.
    A play that raises is left out and recorded in FAILED (move, para, seed, error) so the tables can say so."""
    def one(s):
        t0 = time.time()
        if MAX_USD is not None and llm.spent_usd() - START_USD > MAX_USD:
            FAILED.append({"move_id": s[0], "para": s[1], "seed": s[2], "error": f"budget stop: spend rose more than ${MAX_USD}"})
            print(f"  play {s[0]} p{s[1]} s{s[2]} SKIPPED: budget stop", file=sys.stderr)
            return None
        try:
            t = play(*s)
        except (ValueError, RuntimeError) as e:
            FAILED.append({"move_id": s[0], "para": s[1], "seed": s[2], "error": str(e)[:300]})
            print(f"  play {s[0]} p{s[1]} s{s[2]} FAILED: {str(e)[:200]}", file=sys.stderr)
            return None
        print(f"  play {t['run_id']}: {time.time() - t0:.0f} s, spent so far ${llm.spent_usd():.3f}", file=sys.stderr)
        return t
    with ThreadPoolExecutor(max_workers=max(1, workers)) as ex:
        return [t for t in ex.map(one, specs) if t is not None]


def play_label(t: dict) -> str:
    mid = t.get("move", {}).get("id", t.get("move_id", ""))
    para = int(mid.rsplit("-p", 1)[1]) if "-p" in mid and mid.rsplit("-p", 1)[1].isdigit() else 0
    return label(para, t["seed"])


# ---------- clustering ----------

def cluster_actor(actor_id: str, plays: list[dict]) -> dict:
    """Group one actor's reactions across plays and rounds into response types (one LLM call, temperature 0)."""
    items = []
    for t in plays:
        for r in t["rounds"]:
            for a in r["reactions"]:
                if a["actor_id"] == actor_id:
                    items.append({"id": f"{play_label(t)}.r{r['round']}", "reaction": a.get("reaction", "")})
    name = next((a["name"] for a in ACTORS if a["id"] == actor_id), actor_id)
    msgs = [
        {"role": "system", "content": "You analyse many plays of a strategy war-game. Group one actor's reactions into "
                                      "response types: distinct concrete things the actor does (e.g. 'pushes competitor "
                                      "pumps to price-sensitive accounts'). One reaction can show several types. Use only "
                                      "the reactions given. Answer with one JSON object only."},
        {"role": "user", "content": f"ACTOR: {name}\nREACTIONS (id = play.round):\n{json.dumps(items, ensure_ascii=False)}\n\n"
                                    "Give 3 to 8 response types, most frequent first. For each: a label of at most 10 "
                                    "words with the actor as subject, one sentence of description, and the ids of every "
                                    "reaction that shows it.\n"
                                    'JSON: {"types": [{"label": str, "description": str, "reaction_ids": [ids]}]}'},
    ]
    out = llm.chat_json(msgs, model=llm.CHEAP, seed=0, temperature=0.0, tag=f"ens-cluster:{actor_id}", max_tokens=4000)
    valid = {i["id"] for i in items}
    n_plays = len({p.split(".")[0] for p in valid})
    types = []
    for ty in out.get("types", []):
        ids = [i for i in ty.get("reaction_ids", []) if i in valid]
        plays_with = sorted({i.split(".")[0] for i in ids})
        if not plays_with:
            continue
        first = {}
        for i in ids:
            p, r = i.split(".")
            first[p] = min(first.get(p, 99), int(r[1:]))
        types.append({"label": ty.get("label", ""), "description": ty.get("description", ""), "reaction_ids": sorted(ids),
                      "plays": plays_with, "count": len(plays_with), "n_plays": n_plays,
                      "first_round_median": statistics.median(first.values()),
                      "invalid_ids": [i for i in ty.get("reaction_ids", []) if i not in valid]})
    types.sort(key=lambda x: -x["count"])
    covered = {i for ty in types for i in ty["reaction_ids"]}
    return {"actor_id": actor_id, "actor_name": name, "n_plays": n_plays, "n_reactions": len(items),
            "reactions_uncovered": sorted(valid - covered), "types": types}


def cluster_findings(plays: list[dict]) -> dict:
    """Group the debrief findings of all plays into recurring themes (one LLM call, temperature 0)."""
    items = []
    for t in plays:
        for i, f in enumerate(t["debrief"].get("findings", [])):
            items.append({"id": f"{play_label(t)}.{f.get('id') or f'F{i + 1}'}", "finding": f.get("finding", ""),
                          "euro_impact": f.get("euro_impact", "")})
    msgs = [
        {"role": "system", "content": "You analyse the debriefs of many plays of a strategy war-game. Group findings that "
                                      "state the same mechanism (same actors or levers, same direction) into themes. Same "
                                      "topic is not enough. Use only the findings given. Answer with one JSON object only."},
        {"role": "user", "content": f"FINDINGS (id = play.finding):\n{json.dumps(items, ensure_ascii=False)}\n\n"
                                    "Give the themes, most frequent first (at most 15). For each: a label of at most 15 "
                                    "words and the ids of every finding in it.\n"
                                    'JSON: {"themes": [{"label": str, "finding_ids": [ids]}]}'},
    ]
    out = llm.chat_json(msgs, model=llm.CHEAP, seed=0, temperature=0.0, tag="ens-cluster:findings", max_tokens=6000)
    valid = {i["id"] for i in items}
    n_plays = len({i.split(".")[0] for i in valid})
    themes = []
    for th in out.get("themes", []):
        ids = [i for i in th.get("finding_ids", []) if i in valid]
        pl = sorted({i.split(".")[0] for i in ids})
        if pl:
            themes.append({"label": th.get("label", ""), "finding_ids": sorted(ids), "plays": pl, "count": len(pl),
                           "n_plays": n_plays})
    themes.sort(key=lambda x: -x["count"])
    return {"n_plays": n_plays, "n_findings": len(items), "themes": themes}


# ---------- euros (only when the engine writes world / waterfall, see sim/contract.py) ----------

def euros(plays: list[dict]) -> dict | None:
    rows = [t for t in plays if t["rounds"] and all(isinstance(r.get("world"), dict) for r in t["rounds"])]
    if not rows:
        return None
    n_rounds = min(len(t["rounds"]) for t in rows)
    per_round = []
    for i in range(n_rounds):
        v = [t["rounds"][i]["world"].get("gross_margin_2y_eur") for t in rows]
        v = [x for x in v if isinstance(x, (int, float))]
        vs = [t["rounds"][i]["world"].get("vs_no_move_eur") for t in rows]
        vs = [x for x in vs if isinstance(x, (int, float))]
        if v:
            per_round.append({"round": i + 1, "n": len(v), "median": statistics.median(v), "min": min(v), "max": max(v),
                              "vs_no_move_median": statistics.median(vs) if vs else None})
    drivers: dict[tuple, list[float]] = {}
    for t in rows:
        agg: dict[tuple, float] = {}
        for w in t.get("waterfall") or []:
            k = (w.get("actor_id", "?"), w.get("lever", "?"))
            agg[k] = agg.get(k, 0.0) + float(w.get("eur", 0.0) or 0.0)
        for k, e in agg.items():
            drivers.setdefault(k, []).append(e)
    top = sorted(({"actor_id": k[0], "lever": k[1], "plays": len(v), "median_eur": statistics.median(v)}
                  for k, v in drivers.items()), key=lambda d: -abs(d["median_eur"]))[:8]
    return {"plays_with_world": len(rows), "per_round": per_round, "top_drivers": top}


# ---------- summary ----------

def spread(actors: list[dict], findings: dict, seed_labels: set, para_labels: set) -> dict:
    per_actor = {}
    for a in actors:
        ty = a["types"]
        per_actor[a["actor_id"]] = {
            "n_types": len(ty),
            "modal_share": round(ty[0]["count"] / a["n_plays"], 2) if ty else 0.0,
            "singleton_types": sum(1 for x in ty if x["count"] == 1),
            "types_in_majority": sum(1 for x in ty if x["count"] * 2 > a["n_plays"]),
        }
    # Paraphrase control: of the types recurring in a majority of seed plays, how many also appear in a paraphrase play?
    robust = None
    if para_labels:
        major = [(a["actor_id"], x) for a in actors for x in a["types"]
                 if len(set(x["plays"]) & seed_labels) * 2 > len(seed_labels)]
        held = [m for m in major if set(m[1]["plays"]) & para_labels]
        robust = {"majority_types_in_seed_plays": len(major), "also_in_paraphrase_plays": len(held),
                  "not_in_any_paraphrase": [f"{a}: {x['label']}" for a, x in major if not set(x["plays"]) & para_labels]}
    th = findings["themes"]
    return {"per_actor": per_actor, "paraphrase_control": robust,
            "finding_themes": len(th), "finding_themes_in_majority": sum(1 for x in th if x["count"] * 2 > findings["n_plays"]),
            "finding_themes_singleton": sum(1 for x in th if x["count"] == 1)}


def summarize(move_id: str, plays: list[dict], workers: int = 8) -> dict:
    labels = [play_label(t) for t in plays]
    seed_labels = {l for l in labels if l.startswith("p0")}
    para_labels = set(labels) - seed_labels
    ids = [a["id"] for a in ACTORS]
    with ThreadPoolExecutor(max_workers=workers) as ex:
        fut_f = ex.submit(cluster_findings, plays)
        actors = list(ex.map(lambda i: cluster_actor(i, plays), ids))
        findings = fut_f.result()
    return {"move_id": move_id, "move_title": ALL_MOVES[move_id]["title"], "plays": [t["run_id"] for t in plays],
            "labels": labels, "seed_plays": sorted(seed_labels), "paraphrase_plays": sorted(para_labels),
            "model": plays[0]["model"] if plays else None, "actors": actors, "findings": findings,
            "spread": spread(actors, findings, seed_labels, para_labels), "euros": euros(plays)}


def _eur(x: float) -> str:
    return f"EUR {x / 1e6:.2f}M"


def to_markdown(s: dict) -> str:
    L = [f"# Ensemble rehearsal: {s['move_title']}", "",
         f"{len(s['plays'])} plays (`{s['model']}`): seed plays {', '.join(s['seed_plays'])}; paraphrase plays "
         f"{', '.join(s['paraphrase_plays']) or 'none'}. Runs: {', '.join('`' + p + '`' for p in s['plays'])}."
         + ("".join(f" **Failed play (left out):** {f['move_id']} p{f['para']} s{f['seed']}: {f['error'][:160]}."
                    for f in s.get("failed") or [])), "",
         "## How often each response recurs, per actor", "",
         "| Actor | Response type | Plays | Seed plays | Paraphrase plays | Median first round |", "|---|---|---|---|---|---|"]
    sp, pp = set(s["seed_plays"]), set(s["paraphrase_plays"])
    for a in s["actors"]:
        for x in a["types"]:
            L.append(f"| {a['actor_name']} | {x['label']} | {x['count']} of {x['n_plays']} | {len(set(x['plays']) & sp)}/{len(sp)} "
                     f"| {len(set(x['plays']) & pp)}/{len(pp)} | {x['first_round_median']:g} |")
    L += ["", "## Recurring findings across debriefs", "", "| Theme | Plays | Finding ids |", "|---|---|---|"]
    for x in s["findings"]["themes"]:
        L.append(f"| {x['label']} | {x['count']} of {x['n_plays']} | {', '.join(x['finding_ids'])} |")
    sd = s["spread"]
    L += ["", "## Spread", "", "| Actor | Types | Modal type share | Types in a majority of plays | Types in one play only |",
          "|---|---|---|---|---|"]
    for a in s["actors"]:
        p = sd["per_actor"][a["actor_id"]]
        L.append(f"| {a['actor_name']} | {p['n_types']} | {p['modal_share']:.0%} | {p['types_in_majority']} | {p['singleton_types']} |")
    L.append(f"\nFinding themes: {sd['finding_themes']} ({sd['finding_themes_in_majority']} in a majority of plays, "
             f"{sd['finding_themes_singleton']} in one play only).")
    if sd["paraphrase_control"]:
        pc = sd["paraphrase_control"]
        L.append(f"\nParaphrase control: {pc['also_in_paraphrase_plays']} of {pc['majority_types_in_seed_plays']} response "
                 f"types that recur in a majority of seed plays also appear in a paraphrase play."
                 + (f" Not seen under a paraphrase: {'; '.join(pc['not_in_any_paraphrase'])}." if pc["not_in_any_paraphrase"] else ""))
    e = s["euros"]
    L += ["", "## Two-year gross margin per round", ""]
    if s.get("world_model_stub"):
        L.append("World model at summary time: **STUB** (sim/world.py returns zeros); any euro here is not a result.")
        L.append("")
    if not e:
        L.append("n/a: these transcripts have no `world` field (engine without the world model).")
    else:
        L += ["| Round | Plays | Median | Min | Max | Median vs no move |", "|---|---|---|---|---|---|"]
        L += [f"| {r['round']} | {r['n']} | {_eur(r['median'])} | {_eur(r['min'])} | {_eur(r['max'])} | "
              f"{_eur(r['vs_no_move_median']) if r.get('vs_no_move_median') is not None else 'n/a'} |" for r in e["per_round"]]
        if e["top_drivers"]:
            L += ["", "Largest drivers (waterfall, median over the plays where they occur):", ""]
            L += [f"- {d['actor_id']} / {d['lever']}: {_eur(d['median_eur'])} ({d['plays']} plays)" for d in e["top_drivers"]]
    return "\n".join(L) + "\n"


def selftest() -> int:
    """Offline checks: paraphrases keep every number of the move; euros() and the markdown work with and without the
    engine's world / waterfall fields."""
    import re
    ok = True

    def nums(s: str) -> set:
        return {n for n in re.findall(r"\d+(?:[.-]\d+)*", s) if not re.fullmatch(r"20[2-3]\d", n)}
    for mid, ps in PARAPHRASES.items():
        for k, p in enumerate(ps, 1):
            a, b = nums(MOVES[mid]["text"]), nums(p)
            good = a == b
            ok &= good
            print(f"{'ok  ' if good else 'FAIL'} paraphrase {mid}-p{k} keeps the move's numbers"
                  + ("" if good else f": missing {sorted(a - b)}, extra {sorted(b - a)}"))
    bare = {"rounds": [{"round": 1, "reactions": []}], "debrief": {"findings": []}}
    good = euros([bare]) is None
    worlds = [{"rounds": [{"round": 1, "world": {"gross_margin_2y_eur": v}}, {"round": 2, "world": {"gross_margin_2y_eur": v - d}}],
               "waterfall": [{"round": 1, "actor_id": "harbor_ridge", "lever": "hr_effort_index", "eur": -d}]}
              for v, d in ((10e6, 1e6), (12e6, 3e6), (11e6, 2e6))]
    e = euros(worlds + [bare])
    good &= (e is not None and e["plays_with_world"] == 3 and e["per_round"][1]["median"] == 9e6
             and e["per_round"][1]["min"] == 9e6 - 0 and e["top_drivers"][0]["median_eur"] == -2e6)
    s = {"move_title": "t", "model": "m", "plays": ["a"], "seed_plays": ["p0s1"], "paraphrase_plays": [], "actors": [],
         "findings": {"themes": [], "n_plays": 1}, "euros": e,
         "spread": {"per_actor": {}, "paraphrase_control": None, "finding_themes": 0, "finding_themes_in_majority": 0,
                    "finding_themes_singleton": 0}}
    good &= "EUR 9.00M" in to_markdown(s) and "n/a" in to_markdown(dict(s, euros=None))
    ok &= good
    print(f"{'ok  ' if good else 'FAIL'} euros per round with and without world/waterfall fields")
    return 0 if ok else 1


def main() -> None:
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    ap = argparse.ArgumentParser()
    ap.add_argument("--move", default="sea-all-in", choices=list(MOVES))
    ap.add_argument("--n", type=int, default=3, help="seed plays on the move's own text (seeds 1..n)")
    ap.add_argument("--paras", type=int, default=2, help="paraphrases to play (0..len(PARAPHRASES[move]))")
    ap.add_argument("--para-seeds", type=int, default=1, help="seeds per paraphrase (1..k)")
    ap.add_argument("--rounds", type=int, default=3)
    ap.add_argument("--model", default="haiku")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--out-json", default=None)
    ap.add_argument("--out-md", default=None)
    ap.add_argument("--rerun", action="store_true", help="ignore finished transcripts on disk (use after an engine upgrade)")
    ap.add_argument("--typed", action="store_true", help="typed plays with euros per round (run ids end in -typed)")
    a = ap.parse_args()
    global REUSE_DISK, TYPED
    REUSE_DISK = not a.rerun
    TYPED = a.typed
    paras = min(a.paras, len(PARAPHRASES.get(a.move, [])))
    specs = [(a.move, 0, s, a.rounds, a.model, None) for s in range(1, a.n + 1)]
    specs += [(a.move, p, s, a.rounds, a.model, None) for p in range(1, paras + 1) for s in range(1, a.para_seeds + 1)]
    before = llm.spent_usd()
    print(f"ensemble {a.move}: {len(specs)} plays, spent before ${before:.3f}", file=sys.stderr)
    plays = run_plays(specs, a.workers)
    llm.set_run(f"{PRE}summary-{a.move}")
    s = summarize(a.move, plays)
    s["failed"] = list(FAILED)
    from sim import world
    s["world_model_stub"] = bool(world.simulate(world.baseline_levers()).get("stub"))
    s["spent_usd_before"], s["spent_usd_after"] = round(before, 4), round(llm.spent_usd(), 4)
    out_json = Path(a.out_json) if a.out_json else ROOT / "runs" / f"{PRE}{a.move}" / f"summary-n{a.n}-p{paras}x{a.para_seeds}-r{a.rounds}{TYPED_SUFFIX if TYPED else ''}.json"
    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(s, ensure_ascii=False, indent=1), encoding="utf-8")
    md = to_markdown(s)
    out_md = Path(a.out_md) if a.out_md else out_json.with_suffix(".md")
    out_md.write_text(md, encoding="utf-8")
    print(md)
    print(f"wrote {out_json} and {out_md}; spent ${before:.3f} -> ${llm.spent_usd():.3f}", file=sys.stderr)


if __name__ == "__main__":
    main()
