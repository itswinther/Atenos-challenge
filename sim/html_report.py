"""One static, offline HTML debrief per transcript: the page a leadership team reads at the table.

No scripts, no fonts, no images, no external requests: inline CSS and inline SVG only. Works with transcripts that
have the engine's `world` / `waterfall` fields (euro waterfall and margin by round) and with older ones without them.

Usage: python -I sim/html_report.py runs/<run_id>/transcript.json            # writes runs/<run_id>/report.html
       python -I sim/html_report.py runs/<run_id>/transcript.json --check    # render in memory and check only
       python -I sim/html_report.py --selftest                               # synthetic world/waterfall fields
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

CSS = """
:root{--ink:#16181d;--muted:#5b616e;--line:#d9dce3;--bg:#ffffff;--panel:#f5f6f8;--pos:#17803d;--neg:#b42318;
--hold:#e7f5ec;--weak:#fdf3dc;--nothold:#fde8e6;--accent:#1f4fbf}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.5 -apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
main{max-width:1040px;margin:0 auto;padding:28px 20px 60px}
h1{font-size:30px;line-height:1.2;margin:4px 0 8px}
h2{font-size:22px;margin:40px 0 12px;padding-bottom:6px;border-bottom:2px solid var(--ink)}
h3{font-size:19px;margin:24px 0 8px}
.eyebrow{font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);font-weight:600}
.meta{color:var(--muted);font-size:14px}
.move{background:var(--panel);border-left:4px solid var(--accent);padding:14px 18px;margin:16px 0}
.stats{display:flex;flex-wrap:wrap;gap:12px;margin:18px 0}
.stat{border:1px solid var(--line);border-radius:6px;padding:10px 16px;min-width:150px}
.stat b{display:block;font-size:26px;line-height:1.1}
.stat span{font-size:13px;color:var(--muted)}
.finding{border:1px solid var(--line);border-radius:6px;padding:12px 16px;margin:10px 0}
.finding .head{font-size:14px;color:var(--muted);margin-bottom:4px}
.tag{display:inline-block;font-size:12px;font-weight:600;text-transform:uppercase;letter-spacing:.04em;
padding:1px 7px;border-radius:3px;margin-right:6px;background:var(--panel);color:var(--ink)}
.tag.high{background:#fde8e6;color:var(--neg)}.tag.medium{background:#fdf3dc;color:#8a5a00}
.tag.opportunity{background:#e7f5ec;color:var(--pos)}.tag.human{background:#e6edfb;color:var(--accent)}
code{font:12.5px/1.4 Consolas,Menlo,monospace;background:var(--panel);border:1px solid var(--line);border-radius:3px;
padding:0 4px;white-space:nowrap}
.cites{font-size:13px;color:var(--muted);margin-top:6px;line-height:1.9}
table{border-collapse:collapse;width:100%;font-size:15px;margin:8px 0}
th,td{border:1px solid var(--line);padding:8px 10px;vertical-align:top;text-align:left}
th{background:var(--panel);font-size:13px;text-transform:uppercase;letter-spacing:.04em;color:var(--muted)}
td.hold{background:var(--hold)}td.weak{background:var(--weak)}td.nothold{background:var(--nothold)}
td.num{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}
.pos{color:var(--pos)}.neg{color:var(--neg)}
ul.plain{padding-left:20px}ul.plain li{margin:6px 0}
.actor{margin:10px 0 10px 0;padding-left:12px;border-left:3px solid var(--line)}
.actor .who{font-weight:600}.actor .side{color:var(--muted);font-size:13px;margin-left:6px}
.box{background:var(--panel);padding:10px 14px;border-radius:6px;margin:10px 0}
.opt{padding:8px 12px;border:1px solid var(--line);border-radius:6px;margin:6px 0}
.opt.chosen{border:2px solid var(--accent);background:#f3f6fd}
.small{font-size:14px;color:var(--muted)}
details{margin:6px 0}summary{cursor:pointer;font-weight:600}
svg text{font-family:-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
@media print{h2{break-after:avoid}.finding,.opt{break-inside:avoid}}
"""


def e(x) -> str:
    return escape(str(x if x is not None else ""))


def cites(ids) -> str:
    ids = [i for i in (ids or []) if i]
    return " ".join(f"<code>{e(i)}</code>" for i in ids) if ids else "<span>no citation</span>"


def eur(x: float, sign: bool = False) -> str:
    s = f"{abs(x):,.0f}".replace(",", " ")
    return ("+" if x > 0 else "−" if x < 0 else "") * sign + ("−" if x < 0 and not sign else "") + "EUR " + s


def short_eur(x: float) -> str:
    a = abs(x)
    s = f"{a / 1e6:.2f}M" if a >= 1e6 else f"{a / 1e3:.0f}k" if a >= 1e3 else f"{a:.0f}"
    return ("+" if x > 0 else "−" if x < 0 else "") + "EUR " + s


def waterfall_svg(rows: list[dict], max_rows: int = 16) -> str:
    """Horizontal waterfall: one bar per (round, actor, lever) step from the no-move baseline to the total."""
    agg: dict[tuple, float] = {}
    for r in rows:
        k = (r.get("round", 0), r.get("actor_id", "?"), r.get("lever", "?"))
        agg[k] = agg.get(k, 0.0) + float(r.get("eur", 0) or 0)
    items = [(f"R{k[0]}  {k[1]} · {k[2]}", v) for k, v in agg.items()]
    if len(items) > max_rows:
        keep = sorted(range(len(items)), key=lambda i: -abs(items[i][1]))[:max_rows - 1]
        rest = [items[i] for i in range(len(items)) if i not in keep]
        items = [items[i] for i in sorted(keep)] + [(f"other steps ({len(rest)})", sum(v for _, v in rest))]
    total = sum(v for _, v in items)
    cum, bars = 0.0, []
    for label, v in items:
        bars.append((label, cum, cum + v, v))
        cum += v
    bars.append(("Total vs no-move", 0.0, total, total))
    lo = min([0.0] + [min(a, b) for _, a, b, _ in bars])
    hi = max([0.0] + [max(a, b) for _, a, b, _ in bars])
    span = (hi - lo) or 1.0
    W, LW, VW, RH = 960, 330, 120, 30
    PW = W - LW - VW - 20
    x = lambda v: LW + 10 + (v - lo) / span * PW
    H = RH * len(bars) + 30
    out = [f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Euro waterfall" '
           f'xmlns="http://www.w3.org/2000/svg">',
           f'<line x1="{x(0):.1f}" y1="4" x2="{x(0):.1f}" y2="{H - 22}" stroke="#16181d" stroke-width="1.5"/>',
           f'<text x="{x(0):.1f}" y="{H - 6}" font-size="12" text-anchor="middle" fill="#5b616e">0 = no-move baseline</text>']
    for i, (label, a, b, v) in enumerate(bars):
        y = 6 + i * RH
        last = i == len(bars) - 1
        color = "#16181d" if last else ("#17803d" if v >= 0 else "#b42318")
        x0, x1 = sorted((x(a), x(b)))
        out.append(f'<text x="{LW}" y="{y + 18}" font-size="14" text-anchor="end" fill="#16181d"'
                   f'{" font-weight=\"700\"" if last else ""}>{e(label)}</text>')
        out.append(f'<rect x="{x0:.1f}" y="{y + 4}" width="{max(x1 - x0, 1.5):.1f}" height="{RH - 10}" fill="{color}" rx="2"/>')
        if not last and i + 1 < len(bars):
            out.append(f'<line x1="{x(b):.1f}" y1="{y + RH - 6}" x2="{x(b):.1f}" y2="{y + RH + 4}" stroke="#9aa0ab" '
                       f'stroke-dasharray="2,2"/>')
        out.append(f'<text x="{W - 10}" y="{y + 18}" font-size="14" text-anchor="end" fill="{color}"'
                   f'{" font-weight=\"700\"" if last else ""}>{e(short_eur(v))}</text>')
    out.append("</svg>")
    return "\n".join(out)


def world_table(t: dict) -> str:
    rows = [(r["round"], r["world"]) for r in t.get("rounds", []) if isinstance(r.get("world"), dict)]
    if not rows:
        return ""
    L = ["<table><tr><th>Round</th><th>Gross margin, 2 years</th><th>Change vs previous round</th><th>Biggest drivers</th></tr>"]
    for rnd, w in rows:
        d = float(w.get("delta_vs_previous_round_eur", 0) or 0)
        drv = sorted(w.get("drivers", []) or [], key=lambda x: -abs(float(x.get("eur", 0) or 0)))[:3]
        drv_s = "; ".join(f"{e(x.get('actor_id', ''))} · {e(x.get('lever', ''))} {e(short_eur(float(x.get('eur', 0) or 0)))}"
                          for x in drv)
        L.append(f"<tr><td>{e(rnd)}</td><td class='num'>{e(eur(float(w.get('gross_margin_2y_eur', 0) or 0)))}</td>"
                 f"<td class='num {'pos' if d > 0 else 'neg' if d < 0 else ''}'>{e(eur(d, sign=True))}</td><td>{drv_s}</td></tr>")
    L.append("</table>")
    return "\n".join(L)


def render(t: dict) -> str:
    from sim.export import owner_for
    d = t.get("debrief", {}) or {}
    mv = t.get("move", {}) or {}
    rounds = t.get("rounds", [])
    human = any(r.get("company", {}).get("chosen_by") == "human" for r in rounds)
    wf = t.get("waterfall") or []
    meta = [f"run <code>{e(t.get('run_id', ''))}</code>", f"{len(rounds)} rounds", f"actor model {e(t.get('model', ''))}",
            f"control model {e(t.get('control_model', ''))}", f"seed {e(t.get('seed', ''))}"]
    if t.get("view"):
        meta.append(f"view {e(t['view'])}")
    if t.get("as_of"):
        meta.append(f"data as of {e(t['as_of'])}")
    if human:
        meta.append("responses picked by the leadership team (live seat)")
    H = ["<!doctype html><html lang='en'><head><meta charset='utf-8'>",
         "<meta name='viewport' content='width=device-width, initial-scale=1'>",
         f"<title>Counterplay debrief: {e(mv.get('title', t.get('move_id', '')))}</title><style>{CSS}</style></head><body><main>",
         "<div class='eyebrow'>Counterplay · strategic response simulation · debrief</div>",
         f"<h1>{e(mv.get('title', t.get('move_id', '')))}</h1>", f"<div class='meta'>{' · '.join(meta)}</div>",
         f"<div class='move'><b>The move.</b> {e(mv.get('text', ''))}<div class='cites'>{cites(mv.get('cites'))}</div></div>"]
    stats = [(len(d.get("findings", [])), "findings"), (len(d.get("decision_points", [])), "decision points"),
             (len(d.get("tripwires", [])), "tripwires to watch"),
             (sum(len(r.get("reactions", [])) for r in rounds), "actor reactions played")]
    stat_html = "".join(f"<div class='stat'><b>{e(n)}</b><span>{e(lbl)}</span></div>" for n, lbl in stats)
    if wf:
        tot = sum(float(w.get("eur", 0) or 0) for w in wf)
        stat_html = (f"<div class='stat'><b class='{'pos' if tot >= 0 else 'neg'}'>{e(short_eur(tot))}</b>"
                     f"<span>gross margin vs no-move, 2 years</span></div>") + stat_html
    H.append(f"<div class='stats'>{stat_html}</div>")
    if wf or world_table(t):
        H.append("<p class='small'>The euros compare plans and show how effects compound. They are not a forecast.</p>")
        H.append("<h2>Where the euros go</h2>")
        if wf:
            H.append("<p class='small'>Each bar is one actor's move on one lever in one round, computed by the deterministic "
                     "ledger. Green adds gross margin, red takes it away; the black bar is the total against not moving.</p>")
            H.append(waterfall_svg(wf))
        H.append(world_table(t))

    H.append("<h2>Findings</h2>")
    for f in d.get("findings", []):
        kind, imp = str(f.get("kind", "")), str(f.get("euro_impact", ""))
        H.append(f"<div class='finding'><div class='head'><b>{e(f.get('id', ''))}</b> &nbsp;"
                 f"<span class='tag {e(kind)}'>{e(kind)}</span><span class='tag {e(imp)}'>{e(imp)} euro impact</span>"
                 f"first seen in round {e(f.get('first_round', '?'))} · actors: {e(', '.join(f.get('actors', []) or []))}</div>"
                 f"{e(f.get('finding', ''))}<div class='cites'>Data: {cites(f.get('cites'))}</div></div>")

    if d.get("decision_points"):
        H.append("<h2>Decision points</h2><table><tr><th>Decide</th><th>Owner</th><th>By</th><th>On signal</th></tr>")
        for p in d["decision_points"]:
            o = owner_for(p.get("decide", ""))
            H.append(f"<tr><td>{e(p.get('decide', ''))}</td><td>{e(o['name'])}<div class='small'>{e(o['role'])}</div></td>"
                     f"<td>{e(p.get('by', ''))}</td><td>{e(p.get('on_signal', ''))}</td></tr>")
        H.append("</table>")
    if d.get("tripwires"):
        H.append("<h2>Tripwires to watch</h2><table><tr><th>Question and where to look</th><th>Holding</th>"
                 "<th>Weakened</th><th>Not holding</th><th>Revisit when</th></tr>")
        for w in d["tripwires"]:
            H.append(f"<tr><td><b>{e(w.get('question', ''))}</b><div class='small'>{e(w.get('look_at', ''))}</div></td>"
                     f"<td class='hold'>{e(w.get('holding', ''))}</td><td class='weak'>{e(w.get('weakened', ''))}</td>"
                     f"<td class='nothold'>{e(w.get('not_holding', ''))}</td><td>{e(w.get('revisit_when', ''))}</td></tr>")
        H.append("</table>")
    if d.get("strengthen"):
        H.append("<h2>How to strengthen the move</h2><ul class='plain'>" +
                 "".join(f"<li>{e(s)}</li>" for s in d["strengthen"]) + "</ul>")

    H.append("<h2>The play, round by round</h2>")
    for r in rounds:
        c, co = r.get("control", {}) or {}, r.get("company", {}) or {}
        H.append(f"<h3>Round {e(r.get('round'))}</h3>")
        if isinstance(r.get("world"), dict):
            w = r["world"]
            dlt = float(w.get("delta_vs_previous_round_eur", 0) or 0)
            H.append(f"<div class='box'><b>Ledger after this round:</b> gross margin over 2 years "
                     f"{e(eur(float(w.get('gross_margin_2y_eur', 0) or 0)))} "
                     f"(<span class='{'pos' if dlt > 0 else 'neg' if dlt < 0 else ''}'>{e(eur(dlt, sign=True))}</span> vs the previous round)</div>")
        H.append(f"<details open><summary>What {len(r.get('reactions', []))} actors did</summary>")
        for a in r.get("reactions", []):
            lev = a.get("lever_effects") or []
            lev_s = ("<div class='small'>Levers: " + "; ".join(
                f"{e(x.get('lever', ''))} {e(x.get('change', ''))} from month {e(x.get('start_month', ''))}" for x in lev)
                + "</div>") if lev else ""
            H.append(f"<div class='actor'><span class='who'>{e(a.get('actor_name', a.get('actor_id', '')))}</span>"
                     f"<span class='side'>{e(a.get('side', ''))}</span><div>{e(a.get('reaction', ''))}</div>{lev_s}"
                     f"<div class='cites'>{cites(a.get('cites'))}</div></div>")
        H.append("</details>")
        H.append(f"<div class='box'><b>World update.</b> {e(c.get('world_update', ''))}")
        if c.get("chains"):
            H.append("<ul class='plain'>" + "".join(
                f"<li><b>{e(' → '.join(ch.get('steps', []) or []))}</b>: {e(ch.get('description', ''))}</li>"
                for ch in c["chains"]) + "</ul>")
        if c.get("surprise"):
            H.append(f"<p><b>Surprise for the next round:</b> {e(c['surprise'].get('event', ''))} "
                     f"<span class='small'>(plausible because: {e(c['surprise'].get('plausible_because', ''))})</span></p>")
        H.append("</div>")
        ch = co.get("chosen", {}) or {}
        who = ("<span class='tag human'>picked by the team</span>" if co.get("chosen_by") == "human"
               else "<span class='tag'>picked by the model</span>")
        H.append(f"<p><b>Vireon's options</b> {who}</p>")
        listed = False
        for i, o in enumerate(co.get("options", []) or [], 1):
            sel = o.get("response") == ch.get("response")
            listed |= sel
            H.append(f"<div class='opt{' chosen' if sel else ''}'><b>{i}.</b> {e(o.get('response', ''))}"
                     f"<div class='small'><span class='pos'>+</span> {e(o.get('pros', ''))}<br>"
                     f"<span class='neg'>−</span> {e(o.get('cons', ''))}</div></div>")
        if not listed and ch.get("response"):
            H.append(f"<div class='opt chosen'><b>Own response.</b> {e(ch.get('response', ''))}</div>")
        H.append(f"<p class='small'><b>Why:</b> {e(ch.get('why', ''))}<br><b>Change course if:</b> "
                 f"{e(ch.get('change_course_if', ''))}</p>")
    H.append("<p class='small' style='margin-top:40px'>Every citation is a row in the Vireon case data "
             "(<code>data/vireon/csv/</code>); LEDGER ids are numbers computed by the deterministic ledger.</p>")
    H.append("</main></body></html>")
    return "\n".join(H)


OFFLINE_BAD = [r"<script", r"<link\b", r"<img\b", r"<iframe", r"@import", r"url\(", r"\bsrc\s*=", r"href\s*=\s*['\"]?(https?:|//)"]


def check_offline(html: str) -> list[str]:
    return [p for p in OFFLINE_BAD if re.search(p, html, re.I)]


def write_html(t: dict, path: Path) -> Path:
    html = render(t)
    bad = check_offline(html)
    if bad:
        raise ValueError(f"page would make external requests: {bad}")
    path.write_text(html, encoding="utf-8")
    return path


def _check(t: dict, expect_svg: bool) -> str:
    html = render(t)
    errs = check_offline(html)
    if ("<svg" in html) != expect_svg:
        errs.append(f"svg present={('<svg' in html)}, expected {expect_svg}")
    for f in t.get("debrief", {}).get("findings", []):
        if escape(str(f.get("finding", ""))) not in html:
            errs.append(f"finding {f.get('id')} missing")
    for r in t.get("rounds", []):
        if f"<h3>Round {r['round']}</h3>" not in html:
            errs.append(f"round {r['round']} missing")
    if errs:
        raise SystemExit(f"FAIL {t.get('run_id')}: {errs}")
    return html


def selftest(preview: Path | None = None) -> None:
    """Synthetic world/waterfall fields (contract shape) on a tiny transcript, plus a transcript without them."""
    base = {"run_id": "selftest", "move_id": "x", "move": {"title": "T <&>", "text": "m", "cites": []}, "seed": 1,
            "model": "m", "control_model": "m", "debrief": {"findings": [{"id": "F1", "finding": "a <b> & c", "cites": ["x.csv#1"]}],
                                                           "decision_points": [{"decide": "Brno hours", "by": "2026-12-05", "on_signal": "s"}],
                                                           "tripwires": [], "strengthen": []},
            "rounds": [{"round": 1, "reactions": [{"actor_id": "a", "actor_name": "A", "reaction": "r", "cites": []}],
                        "control": {"world_update": "w"}, "company": {"options": [{"response": "o"}], "chosen": {"response": "o"}}}]}
    _check(base, expect_svg=False)
    w = json.loads(json.dumps(base))
    w["rounds"][0]["world"] = {"gross_margin_2y_eur": 1.0e7, "delta_vs_previous_round_eur": -3.2e5,
                               "drivers": [{"actor_id": "harbor_ridge", "lever": "hr_effort_index", "eur": -3.2e5}]}
    w["waterfall"] = [{"round": 1, "actor_id": "harbor_ridge", "lever": "hr_effort_index", "eur": -3.2e5},
                      {"round": 1, "actor_id": "company", "lever": "us_price_protection_accounts", "eur": 1.1e5}] + \
                     [{"round": 2, "actor_id": f"a{i}", "lever": "us_win_rate_pct", "eur": 1000.0 * (i - 10)} for i in range(20)]
    html = _check(w, expect_svg=True)
    if preview:
        preview.parent.mkdir(parents=True, exist_ok=True)
        preview.write_text(html, encoding="utf-8")
    assert "other steps" in html and "Total vs no-move" in html, "waterfall merge/total missing"
    print("selftest OK: renders with and without world/waterfall, escapes text, no external requests")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("transcript", nargs="?")
    ap.add_argument("--check", action="store_true", help="render in memory and check; write nothing")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--preview", default=None, help="with --selftest: write the synthetic waterfall page here")
    a = ap.parse_args()
    if a.selftest:
        selftest(Path(a.preview) if a.preview else None)
    if a.transcript:
        t = json.loads(Path(a.transcript).read_text(encoding="utf-8"))
        if a.check:
            _check(t, expect_svg=bool(t.get("waterfall")))
            print(f"html OK for {t['run_id']}: offline, every finding and round present")
        else:
            p = write_html(t, Path(a.transcript).with_name("report.html"))
            print(f"wrote {p}")
