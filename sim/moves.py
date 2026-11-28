"""Strategic moves to test, written from the case data (each cites where it comes from)."""
from __future__ import annotations

MOVES = {
    "sea-all-in": {
        "title": "Southeast Asia as the 2027 spearhead market (the sales director's proposal)",
        "text": "Invest next year's EUR 6 million spearhead market budget in Southeast Asia, building on the Singapore team, and "
                "do not make the US the spearhead market this year. Budget: sales team expansion in Singapore, Jakarta and "
                "Ho Chi Minh City EUR 2.5M; distributor partnerships and service network EUR 1.5M; marketing and regional trade "
                "fairs EUR 1.2M; application engineering for local water utilities EUR 0.8M. Revisit if the effective US duty "
                "rate on EU dosing-pump imports falls below 5%.",
        "cites": ["decisions.csv#spearhead-southeast-asia", "spearhead_budget.csv#Total"],
    },
    "us-all-in": {
        "title": "The US as the 2027 spearhead market",
        "text": "Invest the EUR 6 million spearhead budget in the US instead: answer the tariff and win back share through "
                "Harbor Ridge and Vireon's own presence. Keep Southeast Asia on its current Singapore team.",
        "cites": ["decisions.csv#spearhead-southeast-asia"],
    },
    "split": {
        "title": "Split the 2027 spearhead budget: EUR 3.5M Southeast Asia, EUR 2.5M defending the US",
        "text": "Split next year's EUR 6 million spearhead market budget instead of naming one spearhead market. Southeast "
                "Asia gets EUR 3.5M: sales team expansion in Singapore and Jakarta EUR 1.2M; distributor partnerships and "
                "service network EUR 1.5M; application engineering for local water utilities EUR 0.8M. The US gets EUR 2.5M "
                "to defend the existing base through Harbor Ridge: an answer to the four open separator customers who asked "
                "for price protection, joint selling with Harbor Ridge on deals being lost on price, and keeping US lifecycle "
                "service contracts renewing at list price.",
        "cites": ["spearhead_budget.csv#Total", "spearhead_budget.csv#Distributor partnerships and service network",
                  "spearhead_budget.csv#Application engineering for local water utilities",
                  "events_log.csv#2026-10-22-26", "us_lost_deals_price_share_monthly.csv#last8",
                  "us_service_renewals_quarterly.csv#all"],
    },
    "staged": {
        "title": "Stage the 2027 spearhead budget: EUR 2.5M to Southeast Asia now, EUR 3.5M held to a February 2027 checkpoint",
        "text": "Commit EUR 2.5M of next year's EUR 6 million spearhead market budget to Southeast Asia now: distributor "
                "partnerships and service network EUR 1.5M, application engineering for local water utilities EUR 0.8M, "
                "regional trade fairs EUR 0.2M. Hold the other EUR 3.5M until a leadership checkpoint at the end of February "
                "2027, then release it on three named instruments. If the effective US duty rate on EU dosing-pump imports is "
                "below 6% (15.1% on 2026-11-04), or the probability that US tariffs end within 12 months is 70% or more (31% "
                "on 2026-11-15), or the share of lost US deals lost on price is below 25% (30% in October), the EUR 3.5M goes "
                "to the US through Harbor Ridge. Otherwise it goes to Southeast Asia for sales team expansion in Singapore, "
                "Jakarta and Ho Chi Minh City.",
        "cites": ["spearhead_budget.csv#Total", "spearhead_budget.csv#Distributor partnerships and service network",
                  "spearhead_budget.csv#Application engineering for local water utilities",
                  "instruments.csv#us-duty-rate", "instruments.csv#tariffs-end-probability", "instruments.csv#lost-on-price",
                  "events_log.csv#2026-11-04-31", "events_log.csv#2026-11-15-33"],
    },
}

# Reference moves: not candidates (eval/compare.py and others iterate MOVES), but the engine plays them the same way.
# "hold" is the paired baseline for every euro claim: move - hold with the same seed cancels the reactions that the
# tariff and the competitors cause whatever Vireon does with its budget.
REFERENCE_MOVES = {
    "hold": {
        "title": "Hold: no spearhead market in 2027, the EUR 6M spearhead budget not spent",
        "text": "Name no spearhead market for 2027 and do not spend next year's EUR 6 million spearhead market budget. "
                "Business as usual otherwise: Southeast Asia continues with the current sales and service team in "
                "Singapore, the US continues through the distributor Harbor Ridge, and the current US price policy (a 12% "
                "surcharge on the US pump price list, separator list prices held) and the Brno assembly plan for US "
                "separator orders stay as they are.",
        "cites": ["decisions.csv#spearhead-southeast-asia", "spearhead_budget.csv#Total",
                  "company_profile.csv#Southeast Asia", "company_profile.csv#United States",
                  "spearhead_market_comparison.csv#Price position against local competitors",
                  "decisions.csv#hold-us-prices", "decisions.csv#brno-assembly"],
    },
}

# Probe moves: built to test one claim, kept out of MOVES so the recorded candidate set (and its offline checks) stays
# as it is. "sea-all-in-defend" = the sea-all-in text and budget unchanged (EUR 6M SEA, EUR 0 US), plus the split's
# US-defence sentence worded as actions with no budget. If it closes the gap to split, split's lead is the wording
# (the concession to Harbor Ridge), not the allocation (evidence/critic-split-1725.md, point 4).
PROBE_MOVES = {
    "sea-all-in-defend": {
        "title": "Southeast Asia as the 2027 spearhead market, plus a no-budget defence of the US base through Harbor Ridge",
        "text": MOVES["sea-all-in"]["text"] + " With no spearhead budget, defend the existing US base through Harbor "
                "Ridge: an answer to the four open separator customers who asked for price protection, joint selling with "
                "Harbor Ridge on deals being lost on price, and keeping US lifecycle service contracts renewing at list "
                "price.",
        "cites": MOVES["sea-all-in"]["cites"] + ["events_log.csv#2026-10-22-26", "us_lost_deals_price_share_monthly.csv#last8",
                                                 "us_service_renewals_quarterly.csv#all"],
    },
}
ALL_MOVES = {**MOVES, **REFERENCE_MOVES, **PROBE_MOVES}
