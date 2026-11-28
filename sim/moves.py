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
}
