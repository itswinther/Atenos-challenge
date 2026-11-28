"""ML on the CRM history: reaction probabilities fitted on real rows, not elicited from an LLM.

Two standard-library logistic regressions, each with a 1,000-draw bootstrap for 90% intervals:
  win   : P(closed US deal is won) ~ US price position at the close month (price_vs_local_competitors, which includes
          the US surcharge) + US duty at the close month by product line + segment + product line.
          Rows: us_pipeline_deals.csv; price: price_position_monthly.csv; duty: us_duty_rate_eu_dosing_pumps_monthly.csv
          (pumps) and tariff_schedule.csv (separators).
  win_price: the same without duty (price and duty are collinear in the history; the policy uses this one).
  lapse : P(US service contract lapses) ~ discount_requested + annual value.  Rows: us_service_contract_renewals.csv.
Time-split check: fit on deals closed up to 2026-06, test on later ones, log loss vs the train base rate.
A coefficient whose 90% interval spans zero is reported "not calibrated" (kill criterion 7).

`python -I sim/calibrate.py [--draws N] [--out PATH]` prints the JSON report (and writes it with --out).
"""
from __future__ import annotations

import json
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sim.data import num, table  # noqa: E402

RIDGE = 1.0  # L2 penalty on standardised non-intercept coefficients (keeps rare-event fits finite)
SPLIT_MONTH = "2026-06"  # time split: train on closes <= this month, test on later ones
PUMP_LINES = ("Dosing pumps", "Process pumps")
# price_position_monthly.csv has US rows for "Dosing pumps" and "Separators" only. Process pumps sit on the same US
# pump price list (contract: us_pump_surcharge_pct, "the US pump price list"), so they use the Dosing pumps row.
PRICE_ROW_FOR = {"Dosing pumps": "Dosing pumps", "Process pumps": "Dosing pumps", "Separators": "Separators"}


# ---------- logistic regression (Newton / IRLS, ridge) ----------
def _sig(z: float) -> float:
    if z >= 0:
        return 1.0 / (1.0 + math.exp(-z))
    e = math.exp(z)
    return e / (1.0 + e)


def _solve(a: list[list[float]], b: list[float]) -> list[float]:
    n = len(b)
    m = [row[:] + [b[i]] for i, row in enumerate(a)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(m[r][c]))
        m[c], m[p] = m[p], m[c]
        piv = m[c][c] or 1e-12
        for r in range(n):
            if r != c:
                f = m[r][c] / piv
                if f:
                    for k in range(c, n + 1):
                        m[r][k] -= f * m[c][k]
    return [m[i][n] / (m[i][i] or 1e-12) for i in range(n)]


def fit_logit(x: list[list[float]], y: list[int], ridge: float = RIDGE, w0: list[float] | None = None,
              iters: int = 25) -> list[float]:
    """x rows include a leading 1.0 for the intercept; the intercept is not penalised."""
    k = len(x[0])
    w = list(w0) if w0 else [0.0] * k
    for _ in range(iters):
        g = [0.0] * k
        h = [[0.0] * k for _ in range(k)]
        for xi, yi in zip(x, y):
            p = _sig(sum(a * b for a, b in zip(w, xi)))
            d = p - yi
            s = p * (1 - p)
            for i in range(k):
                g[i] += d * xi[i]
                si = s * xi[i]
                hi = h[i]
                for j in range(i, k):
                    hi[j] += si * xi[j]
        for i in range(k):
            for j in range(i):
                h[i][j] = h[j][i]
        for i in range(1, k):
            g[i] += ridge * w[i]
            h[i][i] += ridge
        step = _solve(h, g)
        w = [a - b for a, b in zip(w, step)]
        if max(abs(s) for s in step) < 1e-7:
            break
    return w


def log_loss(x: list[list[float]], y: list[int], w: list[float]) -> float:
    eps = 1e-12
    tot = 0.0
    for xi, yi in zip(x, y):
        p = min(1 - eps, max(eps, _sig(sum(a * b for a, b in zip(w, xi)))))
        tot -= yi * math.log(p) + (1 - yi) * math.log(1 - p)
    return tot / len(y)


def _standardise(rows: list[list[float]]) -> tuple[list[list[float]], list[float], list[float]]:
    k = len(rows[0])
    mu = [sum(r[i] for r in rows) / len(rows) for i in range(k)]
    sd = [math.sqrt(sum((r[i] - mu[i]) ** 2 for r in rows) / len(rows)) or 1.0 for i in range(k)]
    return [[1.0] + [(r[i] - mu[i]) / sd[i] for i in range(k)] for r in rows], mu, sd


def _to_raw(w: list[float], mu: list[float], sd: list[float]) -> list[float]:
    """Coefficients on the raw feature scale: [intercept, b1, ...]."""
    b = [w[i + 1] / sd[i] for i in range(len(mu))]
    return [w[0] - sum(b[i] * mu[i] for i in range(len(mu)))] + b


def _q(vals: list[float], q: float) -> float:
    s = sorted(vals)
    i = q * (len(s) - 1)
    lo, hi = int(math.floor(i)), int(math.ceil(i))
    return s[lo] + (s[hi] - s[lo]) * (i - lo)


def fit_with_bootstrap(names: list[str], feats: list[list[float]], y: list[int], draws: int, seed: int) -> dict:
    xs, mu, sd = _standardise(feats)
    w = fit_logit(xs, y)
    raw = _to_raw(w, mu, sd)
    rng = random.Random(seed)
    n = len(y)
    boot = []
    for _ in range(draws):
        idx = [rng.randrange(n) for _ in range(n)]
        wb = fit_logit([xs[i] for i in idx], [y[i] for i in idx], w0=w, iters=8)
        boot.append(_to_raw(wb, mu, sd))
    coefs = {}
    for j, nm in enumerate(["intercept"] + names):
        col = [b[j] for b in boot]
        lo, hi = _q(col, 0.05), _q(col, 0.95)
        coefs[nm] = {"coef": round(raw[j], 5), "ci90": [round(lo, 5), round(hi, 5)],
                     "calibrated": nm == "intercept" or not (lo <= 0 <= hi)}
    return {"n": n, "positives": sum(y), "features": names, "coefficients": coefs,
            "log_loss_in_sample": round(log_loss(xs, y, w), 4),
            "bootstrap_draws": [[round(v, 6) for v in b] for b in boot], "feature_means": dict(zip(names, mu))}


def time_split(names: list[str], feats: list[list[float]], y: list[int], months: list[str]) -> dict:
    tr = [i for i, m in enumerate(months) if m <= SPLIT_MONTH]
    te = [i for i, m in enumerate(months) if m > SPLIT_MONTH]
    xs_tr, mu, sd = _standardise([feats[i] for i in tr])
    w = fit_logit(xs_tr, [y[i] for i in tr])
    xs_te = [[1.0] + [(feats[i][k] - mu[k]) / sd[k] for k in range(len(mu))] for i in te]
    y_tr, y_te = [y[i] for i in tr], [y[i] for i in te]
    base = sum(y_tr) / len(y_tr)
    ll_model = log_loss(xs_te, y_te, w)
    ll_base = log_loss([[1.0]] * len(te), y_te, [math.log(base / (1 - base))])
    return {"train": f"closed <= {SPLIT_MONTH}", "n_train": len(tr), "n_test": len(te),
            "train_base_rate": round(base, 4), "test_rate": round(sum(y_te) / len(y_te), 4),
            "log_loss_model": round(ll_model, 4), "log_loss_base_rate": round(ll_base, 4),
            "model_beats_base_rate": ll_model < ll_base}


# ---------- feature construction from the CRM ----------
def _price_index() -> dict[tuple[str, str], float]:
    return {(r["month"], r["product_line"]): num(r["price_vs_local_competitors"]) for r in table("price_position_monthly")
            if r["market"] == "United States"}


def _surcharge() -> dict[tuple[str, str], float]:
    return {(r["month"], r["product_line"]): num(r["us_surcharge_pct"]) for r in table("price_position_monthly")
            if r["market"] == "United States"}


def us_duty(month: str, product_line: str) -> float:
    """US duty in a month (YYYY-MM) for a product line, from the CSVs as of the case date."""
    if product_line in PUMP_LINES:
        for r in table("us_duty_rate_eu_dosing_pumps_monthly"):
            if r["month"] == month:
                return num(r["effective_duty_rate_pct"])
        group = "Dosing and process pumps (EU-made)"
    else:
        group = "Process equipment: separators (EU-made)"
    day = month + "-15"
    for r in table("tariff_schedule"):
        if r["country"] == "United States" and r["product_group"] == group:
            if (not r["effective_from"] or r["effective_from"] <= day) and (not r["effective_to"] or day <= r["effective_to"]):
                return num(r["tariff_pct"])
    raise KeyError((month, product_line))


WIN_FEATURES = ["price_vs_local_idx", "us_duty_pct", "seg_water_utility", "pl_process_pumps", "pl_separators"]


def win_rows() -> tuple[list[list[float]], list[int], list[str]]:
    price = _price_index()
    feats, y, months = [], [], []
    for r in table("us_pipeline_deals"):
        if r["outcome"] not in ("won", "lost"):
            continue
        m, pl = r["closed_on"][:7], r["product_line"]
        feats.append([price[(m, PRICE_ROW_FOR[pl])], us_duty(m, pl), float(r["segment"] == "Water utility"),
                      float(pl == "Process pumps"), float(pl == "Separators")])
        y.append(int(r["outcome"] == "won"))
        months.append(m)
    return feats, y, months


WIN_PRICE_FEATURES = ["price_vs_local_idx", "seg_water_utility", "pl_process_pumps", "pl_separators"]


def _corr(a: list[float], b: list[float]) -> float:
    ma, mb = sum(a) / len(a), sum(b) / len(b)
    cov = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    return cov / math.sqrt(sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))


LAPSE_FEATURES = ["discount_requested", "annual_value_eur_100k"]


def lapse_rows() -> tuple[list[list[float]], list[int], list[str]]:
    feats, y, months = [], [], []
    for r in table("us_service_contract_renewals"):
        if r["outcome"] not in ("renewed at list price", "lapsed"):
            continue  # "not yet due" / "in negotiation" are unresolved
        feats.append([float(r["discount_requested"] == "yes"), num(r["annual_value_eur"]) / 1e5])
        y.append(int(r["outcome"] == "lapsed"))
        months.append(r["anniversary_date"][:7])
    return feats, y, months


def calibrate(draws: int = 1000, seed: int = 7) -> dict:
    wf, wy, wm = win_rows()
    lf, ly, lm = lapse_rows()
    win = fit_with_bootstrap(WIN_FEATURES, wf, wy, draws, seed)
    win["time_split"] = time_split(WIN_FEATURES, wf, wy, wm)
    # Price and duty move together in the US history (both stepped up in 2025), so the full model cannot split them.
    # The policy uses the price-only model: customers see the price (Vireon invoices duty paid), not the duty.
    pf = [[r[0], r[2], r[3], r[4]] for r in wf]
    win_price = fit_with_bootstrap(WIN_PRICE_FEATURES, pf, wy, draws, seed + 2)
    win_price["time_split"] = time_split(WIN_PRICE_FEATURES, pf, wy, wm)
    win["corr_price_duty"] = round(_corr([r[0] for r in wf], [r[1] for r in wf]), 3)
    lapse = fit_with_bootstrap(LAPSE_FEATURES, lf, ly, draws, seed + 1)
    lapse["time_split"] = time_split(LAPSE_FEATURES, lf, ly, lm)
    # observed rates the lapse rule also carries, straight from the rows
    req = [yy for f, yy in zip(lf, ly) if f[0] == 1.0]
    noreq = [yy for f, yy in zip(lf, ly) if f[0] == 0.0]
    lapse["observed"] = {"lapse_rate_discount_requested": [sum(req), len(req)],
                         "lapse_rate_no_request": [sum(noreq), len(noreq)]}
    surcharge = _surcharge()
    cur = max(m for m, _ in surcharge)
    return {"win": win, "win_price": win_price, "lapse": lapse, "draws": draws, "seed": seed, "ridge": RIDGE,
            "case_month": cur,
            "current": {"price_vs_local_idx_separators": _price_index()[(cur, "Separators")],
                        "price_vs_local_idx_pumps": _price_index()[(cur, "Dosing pumps")],
                        "us_surcharge_pumps_pct": surcharge[(cur, "Dosing pumps")],
                        "us_surcharge_separators_pct": surcharge[(cur, "Separators")],
                        "us_duty_pumps_pct": us_duty(cur, "Dosing pumps"),
                        "us_duty_separators_pct": us_duty(cur, "Separators")},
            "sources": ["us_pipeline_deals.csv", "price_position_monthly.csv", "us_duty_rate_eu_dosing_pumps_monthly.csv",
                        "tariff_schedule.csv", "us_service_contract_renewals.csv"]}


def summary(rep: dict) -> dict:
    """The report without bootstrap draws (for printing and evidence)."""
    out = json.loads(json.dumps(rep))
    for m in ("win", "win_price", "lapse"):
        out[m].pop("bootstrap_draws", None)
    return out


def win_prob(coefs: list[float], feats: list[float]) -> float:
    return _sig(coefs[0] + sum(a * b for a, b in zip(coefs[1:], feats)))


def best_response_surcharge(rep: dict, grid: range = range(0, 31)) -> dict:
    """Stretch (item 8): the US separator surcharge that maximises expected margin per quote, from the calibrated
    win_price model. Margin per quote at surcharge s (Vireon invoices duty paid at list, so revenue, commission and duty
    all scale with list): M(s) = (1 + s) * (net_revenue - duty_at_15pct) - cost_of_goods_ex_duty, summed over the 11
    open separator orders (us_separator_orders_open.csv) as the typical quote mix. P(win | s) from win_price at the
    separator features, with the price index moved by idx * s. Point estimate plus the 90% interval over the bootstrap
    draws. This is Vireon's own best response; the competitor side needs competitor price levers from the engine."""
    rows = table("us_separator_orders_open")
    nr = sum(num(r["net_revenue_eur"]) for r in rows)
    duty = sum(num(r["duty_at_15pct_eur"]) for r in rows)
    cogs = sum(num(r["cost_of_goods_ex_duty_eur"]) for r in rows)
    wp = rep["win_price"]
    idx0 = rep["current"]["price_vs_local_idx_separators"]
    seg = wp["feature_means"]["seg_water_utility"]

    def best(b: list[float]) -> tuple[int, float, float]:
        vals = []
        for s in grid:
            p = _sig(b[0] + b[1] * idx0 * (1 + s / 100) + b[2] * seg + b[4] * 1.0)
            vals.append((p * ((1 + s / 100) * (nr - duty) - cogs), s, p))
        v, s, p = max(vals)
        return s, v, p
    point = [wp["coefficients"][k]["coef"] for k in ["intercept"] + wp["features"]]
    s0, v0, p0 = best(point)
    pz = _sig(point[0] + point[1] * idx0 + point[2] * seg + point[4])
    vz = pz * ((nr - duty) - cogs)
    boot = [best(b)[0] for b in wp["bootstrap_draws"]]
    return {"best_surcharge_pct": s0, "ci90_pct": [_q(boot, 0.05), _q(boot, 0.95)],
            "p_win_at_best": round(p0, 4), "p_win_at_0": round(pz, 4),
            "expected_margin_per_quote_mix_eur": {"at_best": round(v0), "at_0": round(vz)},
            "grid_pct": [grid.start, grid.stop - 1], "orders": len(rows),
            "cites": ["us_separator_orders_open.csv", "sim/calibrate.py#win_price"]}


if __name__ == "__main__":
    if "--best-response" in sys.argv:
        p = Path(sys.argv[sys.argv.index("--best-response") + 1])
        print(json.dumps(best_response_surcharge(json.loads(p.read_text(encoding="utf-8"))), indent=1))
        sys.exit(0)
    draws = int(sys.argv[sys.argv.index("--draws") + 1]) if "--draws" in sys.argv else 1000
    rep = calibrate(draws)
    if "--out" in sys.argv:
        p = Path(sys.argv[sys.argv.index("--out") + 1])
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(rep), encoding="utf-8")
    print(json.dumps(summary(rep), indent=1))
