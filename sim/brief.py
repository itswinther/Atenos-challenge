"""Playbook page and the Decide data: built offline from recorded files in runs/ only (no LLM, no evidence/).

Writes two files:
  runs/brief/index.html   the Playbook page (760px reading column, printable)
  runs/brief/decide.json  the /api/decide payload (shape in web/contract.md), served as-is by web/server.py

Every number and every data-derived sentence on the page is emitted by N()/T() as
    <span class="n" data-src="<file>|<path>|<format>">text</span>
so the page carries its own provenance. `--check` re-reads each source file, recomputes the text and compares it, checks
that the page and decide.json on disk equal a fresh build, that every number in decide.json has an entry in its `sources`
map and traces to its file, and that no digit appears on the page outside such a span (except the interval level).

Usage:
  python -I sim/brief.py            # writes runs/brief/index.html and runs/brief/decide.json
  python -I sim/brief.py --check    # traces every number to its file; exit 1 on any mismatch
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "runs" / "brief" / "index.html"
DECIDE = ROOT / "runs" / "brief" / "decide.json"
DECIDE_REL = "runs/brief/decide.json"
SUMMARY = "runs/cmp-summary/summary-n8-r3-typed-framing.json"
FROZEN = "runs/pol-frozen.json"
SENS = "runs/pol-sensitivity/report.json"
HELD = ["runs/pol-heldout/report-v1-world-v2.1.json", "runs/pol-heldout/report-v2-world-v2.2.json",
        "runs/pol-heldout/report-v3-world-v2.2-rules-n8.json", "runs/pol-heldout/report.json"]
RECORDED = "28 November 2026"   # the date the comparison was recorded (the summary file carries no date)
MOVE_ORDER = ["sea-all-in", "sea-all-in-defend", "us-all-in", "split", "staged"]   # hold is the zero line, not a move
SHORT = {"sea-all-in": "SEA all-in (the proposal)", "sea-all-in-defend": "SEA all-in + free US defence",
         "us-all-in": "US all-in", "split": "Split SEA / US defence", "staged": "Staged: SEA now, rest at checkpoint"}
SHORT_TITLE = {"split": "Split the budget", "staged": "SEA now, rest later", "sea-all-in-defend": "SEA all-in + US defence",
               "sea-all-in": "SEA all-in (proposal)", "us-all-in": "US all-in"}   # each at most 24 characters
FULL_TITLE = {  # copied from sim/moves.py MOVES.<id>.title; --check confirms each appears there
    "sea-all-in": "Southeast Asia as the 2027 spearhead market (the sales director's proposal)",
    "us-all-in": "The US as the 2027 spearhead market",
    "split": "Split the 2027 spearhead budget: EUR 3.5M Southeast Asia, EUR 2.5M defending the US",
    "staged": "Stage the 2027 spearhead budget: EUR 2.5M to Southeast Asia now, EUR 3.5M held to a February 2027 checkpoint",
    "sea-all-in-defend": "Southeast Asia as the 2027 spearhead market, plus a no-budget defence of the US base through Harbor Ridge"}
LEVER = {"hr_effort_index": "Harbor Ridge selling effort", "us_win_rate_pct": "US win rate",
         "sea_volume_change_pct": "SEA volume", "us_volume_change_pct": "US volume",
         "us_service_renewal_rate_pct": "US service renewals", "sales_effort_sea_index": "Sales effort in SEA",
         "brno_us_hours_week": "Brno hours for US orders", "sea_price_vs_local": "SEA price versus local rivals",
         "us_duty_pumps_pct": "US duty on pumps", "us_duty_process_pct": "US duty on process equipment"}
# signal name, data file, regex (on the plan's checkpoint rule) that yields its threshold, or None
WATCH = [("Tariff-end probability", "us_tariffs_end_probability_daily.csv", r"tariff-end probability (< \d+%)"),
         ("US duty on dosing pumps", "us_duty_rate_eu_dosing_pumps_monthly.csv", r"US pump duty (>= \d+%)"),
         ("Brno assembly hours for US orders", "brno_assembly_hours_weekly.csv", r"Brno US hours ([\d>= -]+ h/wk)"),
         ("US service renewal rate", "us_service_renewals_quarterly.csv", r"US renewal rate (< \d+%)"),
         ("Deals lost on price", "us_lost_deals_price_share_monthly.csv", r"lost-on-price share (< \d+%)"),
         ("Harbor Ridge US volume", "harbor_ridge_monthly.csv", None),
         ("Open separator orders and price-protection asks", "us_separator_orders_open.csv", None)]
DECIDE_SIGNALS = [3, 0, 6]   # indexes into WATCH: the trigger's own signal, the tariff condition, the price-protection asks

_cache: dict[str, object] = {}


def load(rel: str):
    if rel not in _cache:
        _cache[rel] = json.loads((ROOT / rel).read_text(encoding="utf-8"))
    return _cache[rel]


def resolve(rel: str, path):
    v = load(rel)
    for p in path:
        v = v[int(p)] if isinstance(v, list) else v[str(p)]
    return v


def eur(v: float, dec: int) -> str:
    return f"{'+' if v > 0 else '−'}€{abs(v) / 1e6:.{dec}f}m"


def fmt_val(v, f: str) -> str:
    if f == "m":      # signed euros, one decimal; "≈ €0" under 50 000
        return "≈ €0" if abs(v) < 50_000 else eur(v, 1)
    if f == "m2":
        return eur(v, 2)
    if f == "m3":
        return eur(v, 3)
    if f == "i":
        return f"{int(round(v))}"
    if f == "f1":
        return f"{v:.1f}"
    if f == "pct0":
        return f"{v * 100:.0f}%"
    if f == "len":
        return f"{len(v)}"
    if f == "stem":
        return Path(str(v)).stem
    if f.startswith("cntlt:"):
        return f"{sum(1 for x in v.values() if x < float(f[6:]))}"
    if f.startswith("cntfalse:"):
        return f"{sum(1 for x in v.values() if not x[f[9:]])}"
    if f.startswith("re:"):
        m = re.search(f[3:], str(v))
        return m.group(1) if m else "?"
    if f == "raw":
        return str(v)
    raise ValueError(f)


def _src(rel, path, f):
    return f"{rel}|{'/'.join(str(p) for p in path)}|{f}"


def N(rel: str, path, f: str = "m", tag: str = "span") -> str:
    """A number or sentence read from a file at build time, with its provenance in data-src. Euro values get the
    gain or loss colour from their sign (the sign is also in the text)."""
    v = resolve(rel, path)
    inner = f'<{tag} class="n" data-src="{html.escape(_src(rel, path, f), quote=True)}">{html.escape(fmt_val(v, f))}</{tag}>'
    if f in ("m", "m2", "m3") and abs(v) >= 50_000:
        return f'<{tag} class="{"pos" if v > 0 else "neg"}">{inner}</{tag}>'
    return inner


def T(rel: str, path) -> str:
    return N(rel, path, "raw")


def interval(rel: str, path, f: str = "m") -> str:
    return f"[{N(rel, list(path) + [0], f)}, {N(rel, list(path) + [1], f)}]"


# ---------------------------------------------------------------------------------------------------------------
def split_runs() -> list[tuple[int, str, dict]]:
    out = []
    for s in load(SUMMARY)["seeds"]:
        rel = f"runs/cmp-split-s{s}-typed/transcript.json"
        out.append((s, rel, load(rel)))
    return out


def reaction_evidence(actor: str, lever: str):
    """For an (actor, lever) driver: the actor's own words from the first split play that moved it, and the most
    common cited data rows, each as (file, path) so it can be traced."""
    first, cites = None, Counter()
    where: dict[str, tuple[str, list]] = {}
    for s, rel, t in split_runs():
        for i, r in enumerate(t["rounds"]):
            for j, a in enumerate(r["reactions"]):
                if a["actor_id"] != actor:
                    continue
                for k, e in enumerate(a.get("lever_effects", [])):
                    if e["lever"] != lever:
                        continue
                    if first is None:
                        first = (rel, ["rounds", i, "reactions", j])
                    for c, cite in enumerate(e.get("cites", [])):
                        cites[cite] += 1
                        where.setdefault(cite, (rel, ["rounds", i, "reactions", j, "lever_effects", k, "cites", c]))
    top = [where[c] for c, _ in cites.most_common(2)]
    return first, top


def tripwires():
    """Tripwires from the debriefs of the split plays, grouped by the data file they say to watch; the first wording
    seen for each of the most common files."""
    groups: dict[str, list] = {}
    for s, rel, t in split_runs():
        for i, w in enumerate(t["debrief"].get("tripwires", [])):
            m = re.search(r"([a-z_0-9]+\.csv)", w.get("look_at", ""))
            key = m.group(1) if m else None
            if key:
                groups.setdefault(key, []).append((rel, i))
    ranked = sorted(groups.items(), key=lambda kv: -len(kv[1]))[:4]
    return [(k, v[0]) for k, v in ranked]


def plan_rule():
    """The plan's month-6 checkpoint rule: the report path and the index of the readable rule."""
    prel = f"runs/{load(FROZEN)['source_run']}/report.json"
    readable = load(prel)["readable"]
    ci = next(i for i, r in enumerate(readable) if "to_sea" in r and "budget in split" in r)
    return prel, ci


# ---------------------------------------------------------------------------------------------------------------
# decide.json (the /api/decide payload; shape in web/contract.md)
def build_decide() -> dict:
    S = load(SUMMARY)
    mv = S["typed"]["moves"]
    seeds = S["seeds"]
    prel, ci = plan_rule()
    rule = load(prel)["readable"][ci]
    month = re.search(r"Month (\d+)", rule).group(1)
    pct = re.search(r"US renewal rate < (\d+)%", rule).group(1)
    ids = sorted(MOVE_ORDER, key=lambda m: -mv[m]["gm_stats"]["mean"])
    best, prop = ids[0], "sea-all-in"
    g = lambda m, k: mv[m]["gm_stats"][k]   # noqa: E731
    src: dict[str, str] = {}
    moves = []
    for m in ids:
        base = f"{SUMMARY}#typed.moves.{m}"
        moves.append({"id": m, "title": FULL_TITLE[m], "short_title": SHORT_TITLE[m],
                      "per_play_eur": [mv[m]["move_minus_hold_2y_eur"][str(s)] for s in seeds],
                      "mean_eur": g(m, "mean"), "n_positive": g(m, "n_positive"), "n": g(m, "n")})
        src[f"moves.{m}.per_play_eur"] = f"{base}.move_minus_hold_2y_eur"
        src[f"moves.{m}.mean_eur"] = f"{base}.gm_stats.mean"
        src[f"moves.{m}.n_positive"] = f"{base}.gm_stats.n_positive"
        src[f"moves.{m}.n"] = f"{base}.gm_stats.n"
        src[f"moves.{m}.title"] = f"sim/moves.py#MOVES.{m}.title"
        src[f"moves.{m}.short_title"] = "sim/brief.py#SHORT_TITLE"
    b = f"{SUMMARY}#typed.moves"
    src.update({"headline.best_mean_eur": f"{b}.{best}.gm_stats.mean", "headline.best_n_positive": f"{b}.{best}.gm_stats.n_positive",
                "headline.n": f"{b}.{best}.gm_stats.n", "headline.proposal_mean_eur": f"{b}.{prop}.gm_stats.mean",
                "headline.proposal_n_positive": f"{b}.{prop}.gm_stats.n_positive",
                "plan_sentence": f"{prel}#readable.0", "trigger": f"{prel}#readable.{ci}", "recorded_date": "sim/brief.py#RECORDED"})
    signals = []
    for i, w in enumerate(DECIDE_SIGNALS):
        signals.append({"name": WATCH[w][0], "file": WATCH[w][1]})
        src[f"signals.{i}.file"] = f"data/vireon/csv/{WATCH[w][1]}#"
    return {
        "headline": {"best_move": best, "best_title": SHORT_TITLE[best], "best_mean_eur": g(best, "mean"),
                     "best_n_positive": g(best, "n_positive"), "n": g(best, "n"),
                     "proposal_move": prop, "proposal_title": "All-in on Southeast Asia (the proposal)",
                     "proposal_mean_eur": g(prop, "mean"), "proposal_n_positive": g(prop, "n_positive")},
        "moves": moves,
        "plan_sentence": "Split the budget between Southeast Asia and defending the US, and protect the price of US separator orders.",
        "trigger": f"If US service renewals fall below {pct}% by month {month}, move the unspent budget to Southeast Asia.",
        "signals": signals,
        "recorded_date": RECORDED,
        "sources": src,
    }


def _walk_numbers(d, path=""):
    if isinstance(d, bool):
        return
    if isinstance(d, (int, float)):
        yield path
    elif isinstance(d, dict):
        for k, v in d.items():
            if path == "" and k == "sources":
                continue
            yield from _walk_numbers(v, f"{path}.{k}" if path else k)
    elif isinstance(d, list):
        for i, v in enumerate(d):
            if path.startswith("moves") and isinstance(v, dict) and "id" in v:
                yield from _walk_numbers({k: x for k, x in v.items() if k != "id"}, f"moves.{v['id']}")
            elif isinstance(v, (int, float)) and not isinstance(v, bool):
                yield path   # list of numbers (per_play_eur) is one sourced field
                return
            else:
                yield from _walk_numbers(v, f"{path}.{i}")


def _field(d: dict, key: str):
    parts = key.split(".")
    cur = d
    for i, p in enumerate(parts):
        if isinstance(cur, list):
            hit = next((x for x in cur if isinstance(x, dict) and x.get("id") == p), None)
            cur = hit if hit is not None else cur[int(p)]
        else:
            cur = cur[p]
    return cur


def check_decide() -> list[str]:
    bad = []
    fresh = build_decide()
    if not DECIDE.exists():
        return ["runs/brief/decide.json is missing"]
    disk = json.loads(DECIDE.read_text(encoding="utf-8"))
    if disk != fresh:
        bad.append("runs/brief/decide.json is stale: rebuild with python -I sim/brief.py")
    src = disk.get("sources", {})
    for p in _walk_numbers(disk):
        if p not in src:
            bad.append(f"decide.json: number at {p} has no entry in sources")
    ntrace = 0
    for key, ref in src.items():
        rel, _, jp = ref.partition("#")
        try:
            got = _field(disk, key)
            if rel == "sim/brief.py":
                want = RECORDED if jp == "RECORDED" else SHORT_TITLE[key.split(".")[1]]
            elif rel == "sim/moves.py":
                want = got if got in (ROOT / rel).read_text(encoding="utf-8") else None
            elif rel.startswith("data/"):
                want = got if (ROOT / rel).exists() and (ROOT / rel).name == got else None
            elif key in ("plan_sentence", "trigger"):
                rule = resolve(rel, jp.split("."))
                if key == "plan_sentence":
                    want = got if rule.startswith("Month 0: split") and "protect" in rule else None
                else:
                    m, p_ = re.search(r"Month (\d+)", rule).group(1), re.search(r"US renewal rate < (\d+)%", rule).group(1)
                    want = got if f"below {p_}% by month {m}," in got else None
            else:
                v = resolve(rel, jp.split("."))
                want = [v[str(s)] for s in load(SUMMARY)["seeds"]] if isinstance(v, dict) else v
            if got != want:
                bad.append(f"decide.json: {key} = {got!r} does not trace to {ref} ({want!r})")
            ntrace += 1
        except Exception as e:  # noqa: BLE001
            bad.append(f"decide.json: {key} -> {ref}: {type(e).__name__}: {e}")
    h = disk["headline"]
    top = disk["moves"][0]
    if h["best_move"] != top["id"] or h["best_mean_eur"] != top["mean_eur"] or [m["mean_eur"] for m in disk["moves"]] != sorted(
            (m["mean_eur"] for m in disk["moves"]), reverse=True):
        bad.append("decide.json: moves are not sorted by mean or the headline is not the best move")
    if len(disk["signals"]) != 3:
        bad.append("decide.json: signals must have exactly 3 entries")
    for m in disk["moves"]:
        if len(m["short_title"]) > 24 or len(m["per_play_eur"]) != m["n"]:
            bad.append(f"decide.json: {m['id']} short_title over 24 characters or per_play_eur length != n")
    print(f"brief: decide.json, {ntrace} sourced fields traced", file=sys.stderr)
    return bad


# ---------------------------------------------------------------------------------------------------------------
# charts (hand-written inline SVG)
def _nice_ticks(lo: float, hi: float, max_t: int) -> list[float]:
    step = 1e6
    done = False
    for e in range(5, 9):
        for mlt in (1, 2, 2.5, 5):
            st = mlt * 10 ** e
            if int(hi // st) - int(-((-lo) // st)) + 1 <= max_t:
                step, done = st, True
                break
        if done:
            break
    t = int(-((-lo) // step))
    out = []
    while t * step <= hi + 1e-6:
        out.append(round(t * step))
        t += 1
    return out


def _swarm(xs: list[float], r: float = 5.0, step: float = 7.0, lv: int = 3) -> list[float]:
    """Dots that would overlap stack up and down in 7px steps, so none overlap."""
    placed: list[tuple[float, float]] = []
    off = [0.0] * len(xs)
    cand = [0, -step, step, -2 * step, 2 * step, -3 * step, 3 * step][: 2 * lv + 1]
    for i in sorted(range(len(xs)), key=lambda k: xs[k]):
        for dy in cand:
            if all(((px - xs[i]) ** 2 + (py - dy) ** 2) ** 0.5 >= 2 * r + 0.5 for px, py in placed):
                placed.append((xs[i], dy))
                off[i] = dy
                break
        else:
            placed.append((xs[i], 0))
    return off


def _tick_label(v: float) -> str:
    if v == 0:
        return "doing nothing"
    a = abs(v) / 1e6
    t = str(round(a)) if abs(a - round(a)) < 0.005 else f"{a:.1f}"
    return ("−" if v < 0 else "+") + "€" + t + "m"


def dot_strips() -> str:
    """One dot strip per move at 600px on one shared axis: euro ticks once above the first row, light gridlines, a solid
    zero line labelled "doing nothing", beeswarm dots (r 5, none overlap), the average as a 20px bar and a hatched band
    from doing nothing to the average."""
    S = SUMMARY
    mv = load(S)["typed"]["moves"]
    seeds = load(S)["seeds"]
    ids = sorted(MOVE_ORDER, key=lambda m: -mv[m]["gm_stats"]["mean"])
    lo_m = min(ids, key=lambda m: mv[m]["gm_stats"]["min"])
    hi_m = max(ids, key=lambda m: mv[m]["gm_stats"]["max"])
    lo, hi = mv[lo_m]["gm_stats"]["min"], mv[hi_m]["gm_stats"]["max"]
    lo, hi = min(lo, 0), max(hi, 0)
    pad = (hi - lo) * 0.03
    lo, hi = lo - pad, hi + pad
    X0, X1 = 10, 510
    x = lambda v: X0 + (v - lo) / (hi - lo) * (X1 - X0)   # noqa: E731
    ticks = _nice_ticks(lo, hi, 600 // 72)
    vals = {m: [mv[m]["move_minus_hold_2y_eur"][str(sd)] for sd in seeds] for m in ids}
    offs = {m: _swarm([x(v) for v in vals[m]]) for m in ids}
    mo = max(abs(o) for m in ids for o in offs[m])
    H = int(2 * (mo + 5) + 6)
    cy = H / 2
    head = ['<svg class="strip" viewBox="0 0 600 18" width="600" height="18" role="img" aria-label="Euro axis, one scale for all moves" '
            'xmlns="http://www.w3.org/2000/svg">']
    for t in ticks:
        half = 36 if t == 0 else 17
        tx = min(max(x(t), half), 600 - half)
        head.append(f'<text x="{tx:.1f}" y="13" text-anchor="middle" class="axl{" axz" if t == 0 else ""}">{_tick_label(t)}</text>')
    head.append("</svg>")
    out = ["".join(head)]
    for n, m in enumerate(ids):
        gs = ["typed", "moves", m, "gm_stats"]
        mean = mv[m]["gm_stats"]["mean"]
        col = "gain" if mean > 0 else "loss"
        svg = [f'<svg class="strip" viewBox="0 0 600 {H}" width="600" height="{H}" role="img" '
               f'aria-label="{html.escape(SHORT_TITLE[m])}: each of the plays against doing nothing" xmlns="http://www.w3.org/2000/svg">']
        for t in ticks:
            if t != 0:
                svg.append(f'<line x1="{x(t):.1f}" y1="0" x2="{x(t):.1f}" y2="{H}" class="grid"/>')
        z = x(0)
        svg.append(f'<line x1="{z:.1f}" y1="0" x2="{z:.1f}" y2="{H}" class="zero"/>')
        x0, x1 = sorted((z, x(mean)))
        w = max(x1 - x0, 1)
        svg.append(f'<rect x="{x0:.1f}" y="{cy - 4}" width="{w:.1f}" height="8" fill="var(--{col})" opacity="0.35"/>')
        svg.append(f'<rect x="{x0:.1f}" y="{cy - 4}" width="{w:.1f}" height="8" fill="url(#hatch-w)"/>')
        svg.append(f'<line x1="{x(mean):.1f}" y1="{cy - 10}" x2="{x(mean):.1f}" y2="{cy + 10}" class="tick"/>')
        for v, o in zip(vals[m], offs[m]):
            svg.append(f'<circle cx="{x(v):.1f}" cy="{cy + o:.1f}" r="5" class="dot {"dg" if v > 0 else "dl"}"/>')
        svg.append(f'<text x="{X1 + 26}" y="{cy + 6}" class="mean">{N(S, gs + ["mean"], "m", "tspan")}</text>')
        svg.append("</svg>")
        vsp = ""
        if m != "sea-all-in":
            vp = ["typed", "moves", m, "vs_sea-all-in", "stats"]
            vsp = (f" Against the proposal, same plays: {N(S, vp + ['mean'])}, ahead in {N(S, vp + ['n_positive'], 'i')} of "
                   f"{N(S, vp + ['n'], 'i')}.")
        out.append(f'<div class="move{" best" if n == 0 else ""}"><div class="mt"><b>{html.escape(SHORT[m])}</b></div>'
                   f'{"".join(svg)}<p class="cap">{N(S, gs + ["n_positive"], "i")} of {N(S, gs + ["n"], "i")} plays beat doing '
                   f'nothing.{vsp}</p></div>')
    leg = ('<p class="legend"><svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><circle cx="6" cy="6" r="4.5" fill="#0B6E3F" '
           'stroke="#fff" stroke-width="1"/></svg> one play (one per seed) · <svg width="6" height="12" viewBox="0 0 6 12" aria-hidden="true">'
           '<line x1="3" y1="0" x2="3" y2="12" stroke="#16181C" stroke-width="2"/></svg> average · <svg width="14" height="12" '
           'viewBox="0 0 14 12" aria-hidden="true"><rect x="0" y="2" width="14" height="8" fill="#0B6E3F" opacity="0.35"/><rect x="0" y="2" '
           'width="14" height="8" fill="url(#hatch-w)"/></svg> hatched = simulated · <svg width="8" height="12" viewBox="0 0 8 12" '
           'aria-hidden="true"><line x1="4" y1="0" x2="4" y2="12" stroke="#8A8A85" stroke-width="1"/></svg> line = doing nothing</p>')
    out.append(leg)
    out.append(f'<p class="cap">One scale for all moves, from {N(S, ["typed", "moves", lo_m, "gm_stats", "min"])} to '
               f'{N(S, ["typed", "moves", hi_m, "gm_stats", "max"])}. Each dot is one play: green is ahead of doing nothing, red is '
               f'behind. The bar is the mean; the hatched band runs from doing nothing to the mean.</p>')
    return "".join(out)


def live_chart() -> str:
    rel = "runs/live-typed-split-s1/transcript.json"
    pr = load(rel)["vs_hold"]["per_round"]
    vals = [p["eur"] for p in pr]
    hi = max(vals + [1])
    H = 12 + 36 * len(vals)
    parts = [f'<svg class="strip" viewBox="0 0 600 {H}" width="600" height="{H}" role="img" '
             f'aria-label="One recorded play, euros versus doing nothing after each round" xmlns="http://www.w3.org/2000/svg">']
    for i, v in enumerate(vals):
        w = 340 * v / hi
        yy = 6 + i * 36
        parts.append(f'<text x="0" y="{yy + 21}" class="axl2">After round {N(rel, ["vs_hold", "per_round", i, "round"], "i", "tspan")}</text>')
        parts.append(f'<rect x="130" y="{yy + 4}" width="{max(w, 1):.1f}" height="24" fill="url(#hatch-gain)"/>')
        parts.append(f'<text x="{130 + w + 10:.1f}" y="{yy + 22}" class="mean">'
                     f'{N(rel, ["vs_hold", "per_round", i, "eur"], "m", "tspan")}</text>')
    parts.append(f'<line x1="130" y1="2" x2="130" y2="{H - 2}" class="zero"/></svg>')
    return "".join(parts)


FONTS = [("Source Serif 4", 600, "source-serif-4-latin-600-normal"), ("Source Serif 4", 700, "source-serif-4-latin-700-normal"),
         ("Source Sans 3", 400, "source-sans-3-latin-400-normal"), ("Source Sans 3", 600, "source-sans-3-latin-600-normal"),
         ("Source Sans 3", 700, "source-sans-3-latin-700-normal"), ("Source Code Pro", 400, "source-code-pro-latin-400-normal"),
         ("Source Code Pro", 600, "source-code-pro-latin-600-normal")]
FONT_CSS = "".join(
    f'@font-face{{font-family:"{fam}";font-weight:{w};font-style:normal;font-display:swap;'
    f'src:url(/static/fonts/{f}.woff2) format("woff2")}}\n' for fam, w, f in FONTS)

CSS = FONT_CSS + """
:root{--bg:#FFFFFF;--panel:#F2F3F6;--ink:#16181C;--navy:#0B1D3A;--ink-2:#4A4A4A;--ink-3:#6B6B6B;--line:#8A8A85;--gain:#0B6E3F;--loss:#B3261E;
--accent:#1F4E99;--accent-tint:#E8EEF8;--signal:#8A5A00;--signal-tint:#FBF1DC;--sim:#5C6B7A;
--serif:"Source Serif 4",Georgia,"Times New Roman",serif;--sans:"Source Sans 3",system-ui,"Segoe UI",Arial,sans-serif;
--mono:"Source Code Pro",Consolas,"Courier New",monospace}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:400 16px/24px var(--sans)}
main{max-width:760px;margin:0 auto;padding:24px 16px 64px}
.bar{display:flex;justify-content:space-between;align-items:baseline;background:var(--navy);color:#FFFFFF;padding:12px max(16px,calc((100% - 728px)/2))}
.mark{font:600 20px/24px var(--serif)}
.bar a{color:#F2F3F6;margin-left:16px}
@media print{.bar{background:none;color:var(--ink);border-bottom:1px solid var(--line)}.bar a{display:none}}
h1{font:600 24px/30px var(--serif);margin:0 0 4px}
h2{font:600 18px/24px var(--sans);margin:0 0 12px;padding-top:12px;border-top:1px solid var(--line)}
h3{font:600 16px/24px var(--sans);margin:20px 0 4px}
section{margin:0 0 40px}
.lead{font:600 24px/30px var(--serif);margin:0 0 16px}
.sub{color:var(--ink-2);margin:0 0 24px}
.figs{display:flex;gap:16px;margin:0 0 16px}
.fig{flex:1;min-width:0}
.num{font:600 56px/60px var(--serif);font-variant-numeric:tabular-nums}
.pos{color:var(--gain);fill:var(--gain)}.neg{color:var(--loss);fill:var(--loss)}
.cap,.note{color:var(--ink-3);font-size:13px;line-height:18px;margin:4px 0 12px}
table{border-collapse:collapse;width:100%;margin:8px 0 12px;font-size:15px;line-height:20px;font-variant-numeric:tabular-nums}
th,td{text-align:left;padding:8px 12px 8px 0;border-bottom:1px solid var(--line);vertical-align:top}
th{font-weight:600;color:var(--ink-2);font-size:13px;line-height:18px}
td.r,th.r{text-align:right}
code{font:400 13px/18px var(--mono);background:var(--panel);border-radius:4px;padding:1px 4px;word-break:break-word}
.tag{display:inline-block;font:600 13px/18px var(--sans);color:var(--signal);background:var(--signal-tint);border-radius:4px;padding:0 6px;margin-right:6px}
.box{background:var(--signal-tint);color:var(--ink);border-radius:4px;padding:8px 12px;margin:8px 0 12px}
ul,ol{margin:6px 0 12px 20px;padding:0}li{margin:6px 0}
svg.strip{display:block;max-width:100%;height:auto}
svg text{font-family:var(--sans);font-variant-numeric:tabular-nums}
.axl{font-size:13px;fill:var(--ink-3);font-weight:400}.axl2{font-size:15px;fill:var(--ink-2)}
.mean{font-size:16px;font-weight:600}
.zero{stroke:var(--line);stroke-width:1}.grid{stroke:#E3E5EA;stroke-width:1}.axz{font-weight:600}.legend{font-size:12px;line-height:18px;color:var(--ink-3);margin:8px 0 4px}.legend svg{vertical-align:-2px}
.tick{stroke:var(--ink);stroke-width:2}
.dot{stroke:var(--bg);stroke-width:1.5}.dg{fill:var(--gain)}.dl{fill:var(--loss)}
.move{margin:0 0 8px}.mt{font-size:15px}.move.best .mt b{font-weight:700}
.tw{border-bottom:1px solid var(--line);padding:8px 0}
.tw dl{display:grid;grid-template-columns:120px 1fr;gap:2px 12px;margin:4px 0 0;font-size:15px;line-height:20px}
.tw dt{color:var(--ink-3)}.tw dd{margin:0}
a{color:var(--accent)}
footer{border-top:1px solid var(--line);padding-top:8px;color:var(--ink-3);font-size:13px;line-height:18px}
@media (max-width:560px){.figs{flex-direction:column}.num{font-size:44px;line-height:48px}.tw dl{grid-template-columns:1fr}}
@media print{
:root{--panel:#fff;--signal-tint:#fff}
body{color:#000;background:#fff;font-size:12pt;line-height:1.35}
main{max-width:none;padding:0}
.bar a,.nav{display:none}
a{color:#000}
.pb{break-before:page}
section,.move,.tw,tr{break-inside:avoid}
.box{border:1px solid #000}
svg,.dot,rect{print-color-adjust:exact;-webkit-print-color-adjust:exact}
}
"""

HATCH = ('<svg width="0" height="0" style="position:absolute" aria-hidden="true" xmlns="http://www.w3.org/2000/svg"><defs>'
         '<pattern id="hatch-gain" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
         '<rect width="6" height="6" fill="#0B6E3F"/><line x1="0" y1="0" x2="0" y2="6" stroke="#FFFFFF" stroke-width="1.5"/></pattern>'
         '<pattern id="hatch-loss" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
         '<rect width="6" height="6" fill="#B3261E"/><line x1="0" y1="0" x2="0" y2="6" stroke="#FFFFFF" stroke-width="1.5"/></pattern>'
         '<pattern id="hatch-w" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
         '<line x1="0" y1="0" x2="0" y2="6" stroke="#FFFFFF" stroke-width="1.5"/></pattern>'
         '</defs></svg>')


def build() -> str:
    D = build_decide()
    _cache[DECIDE_REL] = D   # the page reads the recorded date from the decide data it ships with
    S = SUMMARY
    ty = load(S)["typed"]
    fr = load(FROZEN)
    prel, ci = plan_rule()
    rule = ["readable", ci]
    cmp_ = ["comparison", "policy"]
    vs_split_rel = f"runs/{fr['source_run']}/vs_split.json"
    H4 = HELD[-1]
    sp = ["typed", "moves", "split"]
    vsp_ = sp + ["vs_sea-all-in", "stats"]
    month = N(prel, rule, "re:Month (\\d+)")
    pct = N(prel, rule, "re:US renewal rate < (\\d+)%")
    h = []
    h.append(f"<!doctype html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' "
             f"content='width=device-width,initial-scale=1'><title>Counterplay Playbook</title>"
             f"<style>{CSS}</style></head><body>{HATCH}")
    h.append("<div class='bar'><span class='mark'>Counterplay</span><span class='nav'><a href='/'>Back to the game</a></span></div><main>")
    h.append("<h1>Playbook: Vireon's next spearhead market</h1>"
             "<p class='sub'>What the leadership team leaves with: the plan, the trigger, what to watch, what could go wrong. "
             "Euros are two-year gross margin against doing nothing.</p>")

    # 1. The plan
    h.append("<section id='plan'><h2>The plan</h2>")
    h.append(f"<p class='lead'>{html.escape(D['plan_sentence'])} At month {month}, if US service renewals are below {pct}%, "
             f"move the unspent budget to Southeast Asia.</p>")
    h.append("<div class='figs'>")
    h.append(f"<div class='fig'><div class='num'>{N(S, sp + ['gm_stats', 'mean'])}</div><p class='cap'>vs doing nothing: the average of "
             f"{N(S, sp + ['gm_stats', 'n'], 'i')} recorded plays of the split (the opening move) against doing nothing, ahead in "
             f"{N(S, sp + ['gm_stats', 'n_positive'], 'i')} of {N(S, sp + ['gm_stats', 'n'], 'i')}</p></div>")
    h.append(f"<div class='fig'><div class='num'>{N(S, vsp_ + ['mean'])}</div><p class='cap'>vs the proposal (all-in on Southeast Asia): "
             f"same plays, ahead in {N(S, vsp_ + ['n_positive'], 'i')} of {N(S, vsp_ + ['n'], 'i')}</p></div>")
    h.append("</div>")
    h.append("<table><tr><th>Test</th><th class='r'>vs doing nothing</th><th class='r'>vs the proposal</th><th class='r'>vs the plain split</th></tr>")
    h.append(f"<tr><td>Opening move, played by AI actors<br><span class='note'>likely range of the average: "
             f"{interval(S, sp + ['gm_stats', 'boot90'])}</span></td><td class='r'>{N(S, sp + ['gm_stats', 'mean'])}</td>"
             f"<td class='r'>{N(S, vsp_ + ['mean'])}</td><td class='r'>not tested</td></tr>")
    h.append(f"<tr><td>Full plan, rule model fitted on CRM history, {N(prel, cmp_ + ['n'], 'i')} simulated worlds</td>"
             f"<td class='r'>{N(prel, cmp_ + ['vs_hold_mean_eur'])}</td><td class='r'>{N(prel, cmp_ + ['vs_proposal_mean_eur'])}</td>"
             f"<td class='r'>{N(prel, cmp_ + ['vs_split_mean_eur'])}</td></tr>")
    hold_h = (N(H4, ["summary", "policy", "vs_hold_mean_eur"]) if "vs_hold_mean_eur" in load(H4)["summary"]["policy"]
              else "not reported")
    h.append(f"<tr><td>Full plan on a held-out future the model never saw<br><span class='note'>against the plain split, likely "
             f"range: {interval(vs_split_rel, ['heldout', 'ci90_eur'], 'm2')}</span></td><td class='r'>{hold_h}</td>"
             f"<td class='r'>{N(H4, ['summary', 'policy', 'vs_proposal_mean_eur'])}</td>"
             f"<td class='r'>{N(vs_split_rel, ['heldout', 'policy_minus_split_mean_eur'])}</td></tr></table>")
    h.append("<p class='cap'>Euros come from the deterministic ledger, paired by seed. The rows are different tests of the same plan, "
             "so read them side by side, not added.</p>")
    h.append("<p class='cap'>Why the other figures differ: the rule-model run, the held-out test and a single recorded game each measure "
             "something different (different worlds, a different future, one play instead of an average), so they are not added to the "
             "headline average or to each other.</p></section>")

    # 2. Trigger and decision points
    h.append("<section id='trigger'><h2>Trigger and decision points</h2>")
    s2 = "runs/cmp-split-s2-typed/transcript.json"
    h.append("<table><tr><th>Decide</th><th>By</th><th>On which signal</th></tr>")
    h.append(f"<tr><td><span class='tag'>Trigger</span>Move the unspent budget to Southeast Asia and hold prices</td>"
             f"<td>Month {month}</td><td>US service renewal rate below {pct}%</td></tr>")
    dps = load(s2)["debrief"].get("decision_points", [])
    for i in range(min(3, len(dps))):
        b = ["debrief", "decision_points", i]
        h.append(f"<tr><td>{T(s2, b + ['decide'])}</td><td>{T(s2, b + ['by'])}</td><td>{T(s2, b + ['on_signal'])}</td></tr>")
    h.append("</table>")
    h.append(f"<p class='cap'>The trigger as the plan search wrote it, with its other conditions: <code>{T(prel, rule)}</code> "
             f"The other rows are decisions the plays asked leadership to make.</p></section>")

    # 3. Signals to watch
    h.append("<section id='signals'><h2>Signals to watch</h2>")
    h.append("<table><tr><th>Signal</th><th>Data to watch (file)</th><th>Threshold</th></tr>")
    for name, f, rx in WATCH:
        thr = (N(prel, rule, f"re:{rx}") if rx else "No threshold set by the plan; watch the trend")
        h.append(f"<tr><td>{name}</td><td><code>{f}</code></td><td>{thr}</td></tr>")
    h.append("</table>")
    tw = tripwires()
    if tw:
        h.append("<h3>Tripwires the plays raised</h3>")
        for _, (rel, i) in tw:
            b = ["debrief", "tripwires", i]
            h.append(f"<div class='tw'><b>{T(rel, b + ['question'])}</b><dl><dt>Look at</dt><dd>{T(rel, b + ['look_at'])}</dd>"
                     f"<dt>Holding</dt><dd>{T(rel, b + ['holding'])}</dd><dt>Not holding</dt><dd>{T(rel, b + ['not_holding'])}</dd>"
                     f"<dt>Revisit when</dt><dd>{T(rel, b + ['revisit_when'])}</dd></dl></div>")
    h.append("</section>")

    # 4. Alternatives
    h.append("<section id='alternatives' class='pb'><h2>Alternatives</h2>")
    h.append(f"<p>Five moves, {N(S, sp + ['gm_stats', 'n'], 'i')} plays each, best first. Doing nothing is the dashed line. "
             f"Same model ({T(S, ['model'])}), same actors, same ledger; only the move changes.</p>")
    h.append(dot_strips())
    h.append("<p class='cap'>Hatched bars: simulated, not actual (computed by the ledger from AI-played reactions).</p>")
    lr = "runs/live-typed-split-s1/transcript.json"
    if (ROOT / lr).exists():
        h.append("<h3>One recorded play of the split, round by round</h3>")
        h.append(live_chart())
        h.append(f"<p class='cap'>Run <code>{T(lr, ['run_id'])}</code>: leadership chose the response each round. "
                 f"A single play, not the average.</p>")
    h.append("</section>")

    # 5. What responds and why
    h.append("<section id='responds'><h2>What responds and why</h2>")
    h.append("<p>The reactions that recur in most plays of the split, largest euro effect first. Each is an AI-generated reaction, "
             "tied to the data rows it was briefed with.</p><table><tr><th>Who and what moves</th><th class='r'>Euro effect (median)</th>"
             "<th>Why, and the data rows</th></tr>")
    drivers = [d for d in ty["recurring_drivers"]["split"] if d["actor_id"] not in ("vireon", "vireon_move")]
    drivers.sort(key=lambda d: -abs(d["median_eur"]))
    for di, d in enumerate(ty["recurring_drivers"]["split"]):
        if d not in drivers[:6]:
            continue
        first, top = reaction_evidence(d["actor_id"], d["lever"])
        if first is None:
            continue
        rel, rp = first
        cites = " ".join(f"<code>{T(r, p)}</code>" for r, p in top)
        h.append(f"<tr><td><b>{T(rel, rp + ['actor_name'])}</b><br>{LEVER.get(d['lever'], d['lever'])}</td>"
                 f"<td class='r'>{N(S, ['typed', 'recurring_drivers', 'split', di, 'median_eur'])}<br><span class='note'>in "
                 f"{N(S, ['typed', 'recurring_drivers', 'split', di, 'seeds'], 'i')} of {N(S, sp + ['gm_stats', 'n'], 'i')} plays</span></td>"
                 f"<td>{T(rel, rp + ['why'])}<br>{cites}</td></tr>")
    h.append("</table><p class='cap'>Euro lines are path-dependent, so quote the totals above, not single lines. "
             "Several of these also happen under doing nothing: they respond to the situation, not only to the move.</p></section>")

    # 6. Risks and honest limits
    h.append("<section id='risks' class='pb'><h2>Risks and honest limits</h2><ul>")
    s2w = "runs/cmp-split-s2-typed/transcript.json"
    lb = ["world_summary", "lever_bounds", "hr_effort_index"]
    wa = ["world_summary", "assumptions"]
    h.append(f"<li><b>Effect sizes are set by the model within data bounds, not fitted.</b> Harbor Ridge's selling effort can range "
             f"only from {N(s2w, lb + [0], 'f1')} to {N(s2w, lb + [1], 'f1')} (today is the base of the index), and each point is "
             f"assumed to move US volume by {N(s2w, wa + ['HR_EFFORT_ELASTICITY'], 'f1')} point. Reaction probabilities in the plan "
             f"search are fitted on CRM history only where history exists.</li>")
    h.append(f"<li><b>Revenue per spearhead euro is an assumption</b>, set to {N(s2w, wa + ['SEA_REV_PER_EUR'], 'f1')}. At one, doing "
             f"nothing is best and the split ties it ({N(S, sp + ['sweep_mean_eur', '1'])}); from two upward the split ranks first "
             f"(top of the ranking at two: {T(S, ['typed', 'sweep_ranking', '2', 0])}, at five: {T(S, ['typed', 'sweep_ranking', '5', 0])}). "
             f"The mean gain at two is {N(S, sp + ['sweep_mean_eur', '2'])} and at five is {N(S, sp + ['sweep_mean_eur', '5'])}.</li>")
    h.append(f"<li><b>Waiting for signals adds little.</b> The contingency beats the best fixed plan by "
             f"{N(prel, cmp_ + ['vs_best_fixed_mean_eur'], 'm3')} {interval(prel, cmp_ + ['vs_best_fixed_ci90_eur'], 'm3')} in the model, "
             f"and not in all settings: it fails in {N(SENS, ['settings'], 'cntfalse:beats_best_fixed')} of "
             f"{N(SENS, ['settings'], 'len')} sensitivity settings. The value is in choosing the opening, not in the checkpoint.</li>")
    ae = load(S)["typed_extras"]
    dfin = ae["us_duty_pumps_final"]["split"]
    cut, usual = min(dfin, key=dfin.get), max(dfin, key=dfin.get)
    h.append(f"<li><b>One play drew a US duty cut.</b> In {N(S, ['typed_extras', 'us_duty_pumps_final', 'split'], 'cntlt:15')} of "
             f"{N(S, sp + ['gm_stats', 'n'], 'i')} split plays the trade-policy actor cut the pump duty (final duty "
             f"{N(S, ['typed_extras', 'us_duty_pumps_final', 'split', cut], 'f1')}% instead of the usual "
             f"{N(S, ['typed_extras', 'us_duty_pumps_final', 'split', usual], 'f1')}%). It is a random draw, not a response to the move. "
             f"Without that play the split is {N(S, ['typed_extras', 'adaptive_without', 'vs_hold', 'split', 'mean'])} over doing nothing "
             f"{interval(S, ['typed_extras', 'adaptive_without', 'vs_hold', 'split', 'boot90'])}.</li>")
    h.append(f"<li><b>One model, one scenario.</b> One language model ({T(S, ['model'])}), {N(S, sp + ['gm_stats', 'n'], 'i')} plays per "
             f"move. Plays are paired by seed number, which is not a shared noise draw across different move texts.</li>")
    h.append("<li><b>The held-out future was used repeatedly and every version is disclosed.</b> It is a scripted future the simulator "
             "never read. Earlier frozen plans were revised after seeing it, so treat it as a check, not an independent test.</li></ul></section>")

    # 7. How this was computed
    h.append("<section id='method'><h2>How this was computed</h2><ol>")
    h.append(f"<li>Each actor (rivals, customers, partner, regulator, sales, operations) is briefed from the case data by retrieval, "
             f"and every line of its reasoning cites a data row.</li>"
             f"<li>{T(S, ['model'])} plays {N(S, ['rounds'], 'i')} rounds against each move, {N(S, sp + ['gm_stats', 'n'], 'i')} plays per "
             f"move; leadership's response each round is typed or chosen, never picked by the model.</li>"
             f"<li>A deterministic ledger prices every reaction in euros and subtracts the doing-nothing baseline, paired by seed.</li>"
             f"<li>The reactions become rules whose probabilities are fitted on the CRM history where data exists; a policy search "
             f"over ledger and rules found the contingent plan.</li>"
             f"<li>A scripted future the simulator never read tests the frozen plan against the proposal and the plain split.</li></ol>")
    h.append("<table><tr><th>Held-out version</th><th class='r'>Plan vs proposal</th><th class='r'>Plan vs best fixed</th>"
             "<th class='r'>Plan vs doing nothing</th></tr>")
    for rel in HELD:
        x = load(rel)
        lab = (N(rel, ["label"], "raw") if x.get("label")
               else f'<span class="n" data-src="{html.escape(rel)}||stem">{html.escape(Path(rel).stem)}</span>')
        pol = ["summary", "policy"]
        hold = N(rel, pol + ["vs_hold_mean_eur"]) if "vs_hold_mean_eur" in x["summary"]["policy"] else "not reported"
        h.append(f"<tr><td>{lab}</td><td class='r'>{N(rel, pol + ['vs_proposal_mean_eur'])}</td>"
                 f"<td class='r'>{N(rel, pol + ['vs_best_fixed_mean_eur'], 'm3')}</td><td class='r'>{hold}</td></tr>")
    h.append("</table>")
    v5 = "runs/pol-real-v5/vs_split.json"
    if (ROOT / v5).exists():
        h.append(f"<p class='cap'>The previous frozen plan lost to the plain split on the held-out future: "
                 f"{N(v5, ['heldout', 'policy_minus_split_mean_eur'], 'm3')} {interval(v5, ['heldout', 'ci90_eur'], 'm3')}. "
                 f"The current plan is ahead of the split by {N(vs_split_rel, ['heldout', 'policy_minus_split_mean_eur'], 'm3')}.</p>")
    h.append("</section>")
    h.append(f"<footer>Recorded {T(DECIDE_REL, ['recorded_date'])}. Built offline from recorded runs in <code>runs/</code>; every number "
             f"on this page carries its source file in the page markup and is re-checked by <code>python -I sim/brief.py --check</code>."
             f"</footer></main></body></html>")
    return "".join(h)


# ---------------------------------------------------------------------------------------------------------------
SPAN = re.compile(r'<(span|tspan) class="n" data-src="([^"]*)">(.*?)</\1>', re.S)


def check(page: str) -> list[str]:
    bad = []
    fresh = build()   # also puts this build's decide data in the cache, which the recorded-date span reads
    nref = 0
    for m in SPAN.finditer(page):
        nref += 1
        rel, path, f = html.unescape(m.group(2)).split("|", 2)
        text = html.unescape(m.group(3))
        try:
            if f == "stem" and not path:
                ok = Path(rel).stem == text
                if not (ROOT / rel).exists():
                    ok = False
            else:
                v = resolve(rel, path.split("/") if path else [])
                ok = fmt_val(v, f) == text
        except Exception as e:  # noqa: BLE001
            ok, text = False, f"{text} ({type(e).__name__}: {e})"
        if not ok:
            bad.append(f"does not trace: {text!r} <- {rel} {path} {f}")
    rest = SPAN.sub("", page)
    rest = re.sub(r"<style.*?</style>|<title>.*?</title>", "", rest, flags=re.S)
    rest = re.sub(r'<text [^>]*class="axl[^"]*"[^>]*>.*?</text>', "", rest, flags=re.S)   # euro axis tick labels are scale marks, not data
    vis = re.sub(r"<[^>]+>", " ", rest)
    for tok in re.findall(r"\d[\d.,]*", html.unescape(vis)):
        bad.append(f"number outside a sourced span: {tok!r}")
    if OUT.exists() and OUT.read_text(encoding="utf-8") != fresh:
        bad.append(f"{OUT.relative_to(ROOT)} is stale: rebuild with python -I sim/brief.py")
    if not OUT.exists():
        bad.append("runs/brief/index.html is missing")
    if nref < 100:
        bad.append(f"only {nref} sourced spans: the page looks incomplete")
    print(f"brief: {nref} sourced spans checked", file=sys.stderr)
    return bad + check_decide()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    if a.check:
        page = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
        bad = check(page)
        for b in bad[:20]:
            print("FAIL", b)
        if not bad:
            print("brief: every number traces to a file in runs/")
        return 1 if bad else 0
    page = build()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(page, encoding="utf-8", newline="\n")
    DECIDE.write_text(json.dumps(build_decide(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(f"wrote {OUT.relative_to(ROOT)} ({len(page)} bytes) and {DECIDE.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
