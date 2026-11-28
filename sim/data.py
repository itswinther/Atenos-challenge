"""Loads the Vireon case CSVs. Every file name and column the simulation reads is named here, so a new case costs one edit."""
from __future__ import annotations

import csv
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV_DIR = ROOT / "data" / "vireon" / "csv"
CASE_DATE = "2026-11-23"  # "Today in the case" (data/vireon/csv/README.md)


_AS_OF: str | None = None  # None = the case date with every row (today's behaviour)


def set_as_of(date: str | None) -> None:
    """Hide everything not known on `date` (YYYY-MM-DD). None restores the full case. Backtests use this."""
    global _AS_OF
    _AS_OF = date


def as_of() -> str | None:
    return _AS_OF


def today() -> str:
    """The simulation's 'now': the as-of date, else the case date."""
    return _AS_OF or CASE_DATE


@lru_cache(maxsize=None)
def _raw(name: str) -> tuple[dict, ...]:
    path = CSV_DIR / f"{name}.csv"
    if not path.exists():
        raise FileNotFoundError(f"{path} missing: the Vireon CSVs belong in data/vireon/csv/")
    with path.open(encoding="utf-8", newline="") as f:
        return tuple(csv.DictReader(f))


def _known_on(name: str, rows: tuple[dict, ...], date: str) -> tuple[dict, ...]:
    """Rows (and column values) known on `date`. Owned by the backtest lane; identity until it lands."""
    return rows


@lru_cache(maxsize=None)
def _table_as_of(name: str, date: str | None) -> tuple[dict, ...]:
    rows = _raw(name)
    return rows if date is None else _known_on(name, rows, date)


def table(name: str) -> tuple[dict, ...]:
    """Rows of data/vireon/csv/<name>.csv as dicts, filtered to the as-of date when one is set."""
    return _table_as_of(name, _AS_OF)


def num(value: str) -> float | None:
    value = (value or "").strip()
    return float(value) if value else None


def cite(name: str, key: str = "") -> str:
    """A citation string an actor or report can carry: file and row key."""
    return f"{name}.csv" + (f"#{key}" if key else "")
