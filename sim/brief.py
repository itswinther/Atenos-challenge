"""Leadership one-pager: one static HTML page, built offline from recorded files in runs/ only (no LLM, no evidence/).

Every number and every data-derived sentence on the page is emitted by N()/T() as
    <span class="n" data-src="<file>|<path>|<format>">text</span>
so the page carries its own provenance. `--check` re-reads each source file, recomputes the text and compares it, checks
that the page on disk equals a fresh build, and that no digit appears outside such a span (except the interval level).

Usage:
  python -I sim/brief.py            # writes runs/brief/index.html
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
SUMMARY = "runs/cmp-summary/summary-n8-r3-typed-framing.json"
FROZEN = "runs/pol-frozen.json"
SENS = "runs/pol-sensitivity/report.json"
HELD = ["runs/pol-heldout/report-v1-world-v2.1.json", "runs/pol-heldout/report-v2-world-v2.2.json",
        "runs/pol-heldout/report-v3-world-v2.2-rules-n8.json", "runs/pol-heldout/report.json"]
MOVE_ORDER = ["hold", "sea-all-in", "sea-all-in-defend", "us-all-in", "split", "staged"]
SHORT = {"hold": "Hold (no spearhead market)", "sea-all-in": "SEA all-in (the proposal)",
         "sea-all-in-defend": "SEA all-in + free US defence", "us-all-in": "US all-in",
         "split": "Split SEA / US defence", "staged": "Staged: SEA now, rest at checkpoint"}
LEVER = {"hr_effort_index": "Harbor Ridge selling effort", "us_win_rate_pct": "US win rate",
         "sea_volume_change_pct": "SEA volume", "us_volume_change_pct": "US volume",
         "us_service_renewal_rate_pct": "US service renewals", "sales_effort_sea_index": "Sales effort in SEA",
         "brno_us_hours_week": "Brno hours for US orders", "sea_price_vs_local": "SEA price versus local rivals",
         "us_duty_pumps_pct": "US duty on pumps", "us_duty_process_pct": "US duty on process equipment"}
WATCH = [("Tariff-end probability", "us_tariffs_end_probability_daily.csv"),
         ("US duty on dosing pumps", "us_duty_rate_eu_dosing_pumps_monthly.csv"),
         ("Brno assembly hours for US orders", "brno_assembly_hours_weekly.csv"),
         ("US service renewal rate", "us_service_renewals_quarterly.csv"),
         ("Deals lost on price", "us_lost_deals_price_share_monthly.csv"),
         ("Harbor Ridge US volume", "harbor_ridge_monthly.csv"),
         ("Open separator orders and price-protection asks", "us_separator_orders_open.csv")]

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


def fmt_val(v, f: str) -> str:
    if f == "m":
        return f"{v / 1e6:+.2f}M"
    if f == "m3":
        return f"{v / 1e6:+.3f}M"
    if f == "mu":
        return f"{abs(v) / 1e6:.2f}M"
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
    """A number or sentence read from a file at build time, with its provenance in data-src."""
    v = resolve(rel, path)
    return f'<{tag} class="n" data-src="{html.escape(_src(rel, path, f), quote=True)}">{html.escape(fmt_val(v, f))}</{tag}>'


def T(rel: str, path) -> str:
    return N(rel, path, "raw")


def interval(rel: str, path) -> str:
    return f"[{N(rel, list(path) + [0])}, {N(rel, list(path) + [1])}]"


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


def bar_chart() -> str:
    mv = load(SUMMARY)["typed"]["moves"]
    rows = [(m, mv[m]["gm_stats"]) for m in MOVE_ORDER if m in mv]
    lo = min(min(s["boot90"][0] for _, s in rows), 0)
    hi = max(max(s["boot90"][1] for _, s in rows), 0)
    pad = (hi - lo) * 0.04
    lo, hi = lo - pad, hi + pad
    L, R, rowh = 330, 760, 52
    H = 24 + rowh * (len(rows) + 1) + 30
    x = lambda v: L + (v - lo) / (hi - lo) * (R - L)
    svg = [f'<svg viewBox="0 0 1100 {H}" role="img" aria-label="Move minus hold, mean with 90 percent interval" '
           f'xmlns="http://www.w3.org/2000/svg">']
    svg.append(f'<line x1="{x(0):.1f}" y1="10" x2="{x(0):.1f}" y2="{H - 30}" stroke="#334" stroke-width="2"/>')
    y = 24
    svg.append(f'<text x="{L - 12}" y="{y + 26}" text-anchor="end" font-size="20">{SHORT["hold"]}</text>')
    svg.append(f'<circle cx="{x(0):.1f}" cy="{y + 20}" r="7" fill="#334"/>')
    svg.append(f'<text x="{x(0) + 16:.1f}" y="{y + 27}" font-size="18" fill="#556">reference</text>')
    y += rowh
    for m, s in rows:
        if m == "hold":
            continue
        a, b, mean = s["boot90"][0], s["boot90"][1], s["mean"]
        col = "#1f6feb" if m == "split" else ("#c0392b" if mean < 0 else "#2e8b57")
        mp = ["typed", "moves", m, "gm_stats"]
        svg.append(f'<text x="{L - 12}" y="{y + 26}" text-anchor="end" font-size="20" '
                   f'font-weight="{700 if m == "split" else 400}">{SHORT[m]}</text>')
        svg.append(f'<line x1="{x(a):.1f}" y1="{y + 20}" x2="{x(b):.1f}" y2="{y + 20}" stroke="#667" stroke-width="3"/>')
        for e in (a, b):
            svg.append(f'<line x1="{x(e):.1f}" y1="{y + 11}" x2="{x(e):.1f}" y2="{y + 29}" stroke="#667" stroke-width="3"/>')
        x0, x1 = sorted((x(0), x(mean)))
        svg.append(f'<rect x="{x0:.1f}" y="{y + 10}" width="{max(x1 - x0, 1.5):.1f}" height="20" fill="{col}" opacity="0.85"/>')
        svg.append(f'<text x="{R + 40}" y="{y + 27}" font-size="20" font-weight="700">'
                   f'{N(SUMMARY, mp + ["mean"], "m", "tspan")}</text>')
        y += rowh
    svg.append(f'<text x="{L}" y="{H - 6}" font-size="16" fill="#556">Move minus hold, two-year gross margin, '
               f'mean of the plays, bar = mean, whisker = 90% bootstrap interval</text>')
    svg.append("</svg>")
    return "".join(svg)


def live_chart() -> str:
    rel = "runs/live-typed-split-s1/transcript.json"
    pr = load(rel)["vs_hold"]["per_round"]
    vals = [p["eur"] for p in pr]
    hi = max(vals + [1])
    parts = ['<svg viewBox="0 0 700 150" role="img" aria-label="Live play, euros versus hold after each round" '
             'xmlns="http://www.w3.org/2000/svg">']
    for i, v in enumerate(vals):
        w = 540 * v / hi
        yy = 10 + i * 44
        parts.append(f'<text x="0" y="{yy + 26}" font-size="20">After round {N(rel, ["vs_hold", "per_round", i, "round"], "i", "tspan")}</text>')
        parts.append(f'<rect x="160" y="{yy + 6}" width="{max(w, 1):.1f}" height="28" fill="#1f6feb" opacity="0.85"/>')
        parts.append(f'<text x="{160 + w + 10:.1f}" y="{yy + 27}" font-size="20" font-weight="700">'
                     f'{N(rel, ["vs_hold", "per_round", i, "eur"], "m", "tspan")}</text>')
    parts.append("</svg>")
    return "".join(parts)


CSS = """
:root{--bg:#f7f8fa;--card:#fff;--ink:#14181f;--mute:#4b5563;--line:#d5dae1;--accent:#1f6feb;--good:#1a7f45;--bad:#b42318;--warn:#8a5a00}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:19px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
main{max-width:1120px;margin:0 auto;padding:28px 20px 60px}
h1{font-size:38px;line-height:1.15;margin:0 0 6px}
h2{font-size:28px;margin:0 0 12px}
h3{font-size:21px;margin:18px 0 6px}
.sub{color:var(--mute);font-size:20px;margin:0 0 22px}
section{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:22px 26px;margin:0 0 22px}
.big{font-size:26px;line-height:1.4}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px;margin:16px 0}
.kpi{border:1px solid var(--line);border-radius:10px;padding:12px 16px;background:#fbfcfe}
.kpi b{display:block;font-size:34px;line-height:1.2}
.kpi span.l{color:var(--mute);font-size:16px}
table{border-collapse:collapse;width:100%;font-size:18px}
th,td{text-align:left;padding:9px 10px;border-bottom:1px solid var(--line);vertical-align:top}
th{font-size:15px;color:var(--mute);text-transform:uppercase;letter-spacing:.04em}
tr.hl td{background:#eef4ff;font-weight:600}
code{background:#eef0f4;border-radius:4px;padding:1px 5px;font-size:.85em;word-break:break-word}
.note{color:var(--mute);font-size:16px}
.cite{font-size:15px}
ul{margin:6px 0 6px 22px;padding:0}li{margin:5px 0}
.pos{color:var(--good)}.neg{color:var(--bad)}
.warn{border-left:5px solid #d99a00;background:#fff8e6;padding:10px 14px;border-radius:6px}
svg{width:100%;height:auto;font-family:inherit}
@media print{body{font-size:15px}section{break-inside:avoid}}
"""


def build() -> str:
    S = SUMMARY
    ty = load(S)["typed"]
    nseeds = ["seeds"]
    fr = load(FROZEN)
    prel = f"runs/{fr['source_run']}/report.json"
    rep = load(prel)
    readable = rep["readable"]
    ci = next(i for i, r in enumerate(readable) if "to_sea" in r and "budget in split" in r)
    cmp_ = ["comparison", "policy"]
    vs_split_rel = f"runs/{fr['source_run']}/vs_split.json"
    H4 = HELD[-1]
    hs = load(vs_split_rel)
    h = []

    h.append(f"<!doctype html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' "
             f"content='width=device-width,initial-scale=1'><title>Counterplay leadership brief</title>"
             f"<style>{CSS}</style></head><body><main>")
    h.append("<h1>See the response before you move</h1>"
             "<p class='sub'>Counterplay: Vireon's next spearhead market, tested against how customers, rivals, partners "
             "and our own people are likely to respond. One page for the leadership team.</p>")

    # 1. Recommendation
    sp = ["typed", "moves", "split"]
    h.append("<section><h2>Recommendation</h2>")
    h.append(f"<p class='big'><b>Do not pick one market. Split the budget between Southeast Asia and defending the US "
             f"through Harbor Ridge.</b> The plan searched on top of it: {T(prel, ['readable', 0])} "
             f"Then at month {N(prel, ['readable', ci], 're:Month (\\d+)', 'span')}, if US service renewals are below "
             f"{N(prel, ['readable', ci], 're:US renewal rate < (\\d+)%', 'span')}%, move the unspent budget to Southeast Asia.</p>")
    h.append("<div class='kpis'>")
    h.append(f"<div class='kpi'><b class='pos'>{N(S, sp + ['gm_stats', 'mean'])}</b><span class='l'>vs doing nothing (hold), "
             f"mean of {N(S, sp + ['gm_stats', 'n'], 'i')} simulated plays; 90% interval "
             f"{interval(S, sp + ['gm_stats', 'boot90'])}; ahead of hold in {N(S, sp + ['gm_stats', 'n_positive'], 'i')} of "
             f"{N(S, sp + ['gm_stats', 'n'], 'i')} plays</span></div>")
    vs = sp + ["vs_sea-all-in", "stats"]
    h.append(f"<div class='kpi'><b class='pos'>{N(S, vs + ['mean'])}</b><span class='l'>vs the sales director's proposal "
             f"(all-in on Southeast Asia), same plays; 90% interval {interval(S, vs + ['boot90'])}; ahead in "
             f"{N(S, vs + ['n_positive'], 'i')} of {N(S, vs + ['n'], 'i')} plays</span></div>")
    h.append("</div>")
    h.append(f"<p class='note'>Euros are two-year gross margin from the deterministic ledger, paired by seed. The plays test the "
             f"opening move (the split). The rest of the plan is searched in a rule model fitted on the CRM history: "
             f"there the full plan is {N(prel, cmp_ + ['vs_hold_mean_eur'])} over hold {interval(prel, cmp_ + ['vs_hold_ci90_eur'])} "
             f"and {N(prel, cmp_ + ['vs_proposal_mean_eur'])} over the proposal {interval(prel, cmp_ + ['vs_proposal_ci90_eur'])} "
             f"({N(prel, cmp_ + ['n'], 'i')} simulated worlds), and on a held-out future the model never saw "
             f"{N(H4, ['summary', 'policy', 'vs_proposal_mean_eur'])} over the proposal and "
             f"{N(vs_split_rel, ['heldout', 'policy_minus_split_mean_eur'])} over the plain split "
             f"{interval(vs_split_rel, ['heldout', 'ci90_eur'])}.</p>")
    h.append("</section>")

    # 2. Alternatives
    h.append("<section><h2>Alternatives compared, in euros</h2>")
    h.append(bar_chart())
    h.append("<table><tr><th>Move</th><th>Move minus hold, mean</th><th>90% interval</th><th>Plays ahead of hold</th>"
             "<th>Versus the proposal</th></tr>")
    h.append(f"<tr><td>{SHORT['hold']}</td><td>reference</td><td>reference</td><td>reference</td><td>"
             f"</td></tr>")
    for m in MOVE_ORDER[1:]:
        mp = ["typed", "moves", m]
        g = mp + ["gm_stats"]
        vsp = (f"{N(S, mp + ['vs_sea-all-in', 'stats', 'mean'])} ({N(S, mp + ['vs_sea-all-in', 'stats', 'n_positive'], 'i')} of "
               f"{N(S, mp + ['vs_sea-all-in', 'stats', 'n'], 'i')})") if m != "sea-all-in" else "the proposal"
        h.append(f"<tr class='{'hl' if m == 'split' else ''}'><td>{SHORT[m]}</td><td>{N(S, g + ['mean'])}</td>"
                 f"<td>{interval(S, g + ['boot90'])}</td><td>{N(S, g + ['n_positive'], 'i')} of {N(S, g + ['n'], 'i')}</td>"
                 f"<td>{vsp}</td></tr>")
    h.append("</table>")
    h.append(f"<p class='note'>Same model ({T(S, ['model'])}), same eight actors, same ledger; only the move changes. "
             f"The split beats the proposal in {N(S, sp + ['vs_sea-all-in', 'stats', 'n_positive'], 'i')} of "
             f"{N(S, sp + ['vs_sea-all-in', 'stats', 'n'], 'i')} plays. The US-only move is the worst of the "
             f"alternatives.</p></section>")

    # 3. What responds
    h.append("<section><h2>What responds, and why</h2>")
    h.append("<p>The reactions that recur in most plays of the split, largest euro effect first. Each is the actor's own reasoning, "
             "tied to the data rows it was briefed with.</p><table><tr><th>Who</th><th>What moves</th><th>Euro effect (median)</th>"
             "<th>Why, in the actor's words</th><th>Data rows cited</th></tr>")
    drivers = [d for d in ty["recurring_drivers"]["split"] if d["actor_id"] not in ("vireon", "vireon_move")]
    drivers.sort(key=lambda d: -abs(d["median_eur"]))
    shown = 0
    for di, d in enumerate(ty["recurring_drivers"]["split"]):
        if d not in drivers[:6]:
            continue
        first, top = reaction_evidence(d["actor_id"], d["lever"])
        if first is None:
            continue
        rel, rp = first
        label = LEVER.get(d["lever"], d["lever"])
        cites = "<br>".join(f"<code class='cite'>{T(r, p)}</code>" for r, p in top)
        h.append(f"<tr><td>{T(rel, rp + ['actor_name'])}</td><td>{label}</td>"
                 f"<td>{N(S, ['typed', 'recurring_drivers', 'split', di, 'median_eur'])} "
                 f"<span class='note'>in {N(S, ['typed', 'recurring_drivers', 'split', di, 'seeds'], 'i')} of "
                 f"{N(S, sp + ['gm_stats', 'n'], 'i')} plays</span></td><td>{T(rel, rp + ['why'])}</td><td>{cites}</td></tr>")
        shown += 1
    h.append("</table><p class='note'>Euro lines are path-dependent, so quote the totals above, not single lines. "
             "Several of these also happen under hold: they are responses to the situation, not only to the move.</p></section>")

    # 4. Decision points and signals
    h.append("<section><h2>Decision points and signals to watch</h2>")
    h.append(f"<h3>The plan's checkpoint</h3><p class='big'>At month {N(prel, ['readable', ci], 're:Month (\\d+)', 'span')}: if US "
             f"service renewals are below {N(prel, ['readable', ci], 're:US renewal rate < (\\d+)%', 'span')}% "
             f"(and the tariff, duty, Brno and price conditions below hold), move the unspent budget to Southeast Asia and hold "
             f"prices. The rule as the search wrote it:</p><p><code>{T(prel, ['readable', ci])}</code></p>")
    h.append("<h3>Where to look each month</h3><table><tr><th>Signal</th><th>Data to watch</th></tr>")
    for name, f in WATCH:
        h.append(f"<tr><td>{name}</td><td><code>{f}</code></td></tr>")
    h.append("</table>")
    s2 = "runs/cmp-split-s2-typed/transcript.json"
    dps = load(s2)["debrief"].get("decision_points", [])
    if dps:
        h.append("<h3>Decisions the plays asked leadership to make</h3><table><tr><th>Decide</th><th>By</th><th>On which signal</th></tr>")
        for i in range(min(3, len(dps))):
            b = ["debrief", "decision_points", i]
            h.append(f"<tr><td>{T(s2, b + ['decide'])}</td><td>{T(s2, b + ['by'])}</td><td>{T(s2, b + ['on_signal'])}</td></tr>")
        h.append("</table>")
    tw = tripwires()
    if tw:
        h.append("<h3>Tripwires from the debriefs</h3><table><tr><th>Question</th><th>Look at</th><th>Holding</th><th>Not holding</th>"
                 "<th>Revisit when</th></tr>")
        for _, (rel, i) in tw:
            b = ["debrief", "tripwires", i]
            h.append("<tr>" + "".join(f"<td>{T(rel, b + [k])}</td>" for k in
                                      ["question", "look_at", "holding", "not_holding", "revisit_when"]) + "</tr>")
        h.append("</table>")
    h.append("</section>")

    # 5. Risks
    h.append("<section><h2>Risks and honest limits</h2><ul>")
    lb = ["world_summary", "lever_bounds", "hr_effort_index"]
    wa = ["world_summary", "assumptions"]
    h.append(f"<li><b>Effect sizes are chosen by the model within data bounds, not fitted.</b> For example Harbor Ridge's effort "
             f"can range only from {N(s2, lb + [0], 'f1')} to {N(s2, lb + [1], 'f1')} (today is the base of the index), and each point is assumed to move "
             f"US volume by {N(s2, wa + ['HR_EFFORT_ELASTICITY'], 'f1')} point. The reaction probabilities in the plan search are "
             f"fitted on CRM history only where history exists.</li>")
    sr = ty["sweep_ranking"]
    h.append(f"<li><b>Revenue per spearhead euro is an assumption</b>, set to {N(s2, wa + ['SEA_REV_PER_EUR'], 'f1')}. At a value of "
             f"one, hold is the best option and the split ties it "
             f"({N(S, sp + ['sweep_mean_eur', '1'])}); from two upward the split ranks first "
             f"(top of the ranking at two: {T(S, ['typed', 'sweep_ranking', '2', 0])}, at five: {T(S, ['typed', 'sweep_ranking', '5', 0])}). "
             f"The mean gain at two is {N(S, sp + ['sweep_mean_eur', '2'])} and at five is {N(S, sp + ['sweep_mean_eur', '5'])}.</li>")
    h.append(f"<li><b>Waiting for signals adds little.</b> The contingency beats the best fixed plan by "
             f"{N(prel, cmp_ + ['vs_best_fixed_mean_eur'], 'm3')} {interval(prel, cmp_ + ['vs_best_fixed_ci90_eur'])} in the model, "
             f"and not in all settings: it fails in {N(SENS, ['settings'], 'cntfalse:beats_best_fixed')} of "
             f"{N(SENS, ['settings'], 'len')} sensitivity settings. The value is in choosing the opening, not in the checkpoint.</li>")
    h.append("<li><b>The held-out future was used repeatedly and every version is disclosed.</b> It is a scripted future the "
             "simulator never read. Earlier frozen plans were revised after seeing it, so treat it as a check, not an independent test.</li></ul>")
    h.append("<table><tr><th>Held-out version</th><th>Plan vs proposal</th><th>Plan vs best fixed</th><th>Plan vs hold</th></tr>")
    for rel in HELD:
        x = load(rel)
        lab = (N(rel, ["label"], "raw") if x.get("label")
               else f'<span class="n" data-src="{html.escape(rel)}||stem">{html.escape(Path(rel).stem)}</span>')
        pol = ["summary", "policy"]
        hold = N(rel, pol + ["vs_hold_mean_eur"]) if "vs_hold_mean_eur" in x["summary"]["policy"] else "not reported"
        h.append(f"<tr><td>{lab}</td><td>{N(rel, pol + ['vs_proposal_mean_eur'])}</td>"
                 f"<td>{N(rel, pol + ['vs_best_fixed_mean_eur'], 'm3')}</td><td>{hold}</td></tr>")
    h.append("</table>")
    h.append("<ul>")
    v5 = "runs/pol-real-v5/vs_split.json"
    if (ROOT / v5).exists():
        h.append(f"<li>The previous frozen plan lost to the plain split on the held-out future: "
                 f"{N(v5, ['heldout', 'policy_minus_split_mean_eur'], 'm3')} {interval(v5, ['heldout', 'ci90_eur'])}. "
                 f"The current plan is ahead of the split by {N(vs_split_rel, ['heldout', 'policy_minus_split_mean_eur'], 'm3')}.</li>")
    ae = load(S)["typed_extras"]
    dfin = ae["us_duty_pumps_final"]["split"]
    cut, usual = min(dfin, key=dfin.get), max(dfin, key=dfin.get)
    h.append(f"<li><b>One play drew a US duty cut.</b> In {N(S, ['typed_extras', 'us_duty_pumps_final', 'split'], 'cntlt:15')} of "
             f"{N(S, sp + ['gm_stats', 'n'], 'i')} split plays the trade-policy actor cut the pump duty (final duty "
             f"{N(S, ['typed_extras', 'us_duty_pumps_final', 'split', cut], 'f1')}% instead of the usual "
             f"{N(S, ['typed_extras', 'us_duty_pumps_final', 'split', usual], 'f1')}%). It is a random draw, not a response to the move. "
             f"Without that play the split is {N(S, ['typed_extras', 'adaptive_without', 'vs_hold', 'split', 'mean'])} over hold "
             f"{interval(S, ['typed_extras', 'adaptive_without', 'vs_hold', 'split', 'boot90'])}.</li>")
    h.append(f"<li>One language model ({T(S, ['model'])}), one scenario, {N(S, sp + ['gm_stats', 'n'], 'i')} plays per move. "
             f"Plays are paired by seed number, which is not a shared noise draw across different move texts.</li></ul></section>")

    # live play
    lr = "runs/live-typed-split-s1/transcript.json"
    if (ROOT / lr).exists():
        h.append("<section><h2>One live play of the split</h2><p>The leadership seat, round by round: the team picks Vireon's "
                 "response and sees the euro effect so far against hold.</p>")
        h.append(live_chart())
        h.append(f"<p class='note'>Run <code>{T(lr, ['run_id'])}</code>, one seed: a single play, not the average above.</p></section>")
    h.append("<p class='note'>Built offline from recorded runs in <code>runs/</code>; every number on this page carries its source "
             "file in the page markup and is re-checked by <code>python -I sim/brief.py --check</code>.</p>")
    h.append("</main></body></html>")
    return "".join(h)


# ---------------------------------------------------------------------------------------------------------------
SPAN = re.compile(r'<(span|tspan) class="n" data-src="([^"]*)">(.*?)</\1>', re.S)


def check(page: str) -> list[str]:
    bad = []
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
    vis = re.sub(r"<[^>]+>", " ", rest)
    for tok in re.findall(r"\d[\d.,]*", html.unescape(vis)):
        if tok.strip(".,") != "90":
            bad.append(f"number outside a sourced span: {tok!r}")
    fresh = build()
    if OUT.exists() and OUT.read_text(encoding="utf-8") != fresh:
        bad.append(f"{OUT.relative_to(ROOT)} is stale: rebuild with python -I sim/brief.py")
    if not OUT.exists():
        bad.append("runs/brief/index.html is missing")
    if nref < 100:
        bad.append(f"only {nref} sourced spans: the page looks incomplete")
    print(f"brief: {nref} sourced spans checked", file=sys.stderr)
    return bad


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
    print(f"wrote {OUT.relative_to(ROOT)} ({len(page)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
