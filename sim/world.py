"""Monthly world model: lever timelines -> gross margin in euros. Owned by the engine lane. STUB: signature is the
contract (sim/contract.py); the numbers below are placeholders so the policy lane can build against it today.
"""
from __future__ import annotations

from sim.contract import HORIZON_MONTHS, LEVERS


def baseline_levers(as_of: str | None = None) -> dict[str, list[float]]:
    return {k: [0.0] * HORIZON_MONTHS for k in LEVERS}


def simulate(levers: dict[str, list[float]], as_of: str | None = None) -> dict:
    """STUB: zero margin for every input. Replaced by the engine lane; keep the return keys."""
    by_month = [0.0] * HORIZON_MONTHS
    return {"gross_margin_by_month_eur": by_month, "gross_margin_2y_eur": sum(by_month), "by_market_2y_eur": {}, "stub": True}
