"""Loads the Vireon case CSVs. Every file name and column the simulation reads is named here, so a new case costs one edit."""
from __future__ import annotations

import csv
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV_DIR = ROOT / "data" / "vireon" / "csv"
CASE_DATE = "2026-11-23"  # "Today in the case" (data/vireon/csv/README.md)


@lru_cache(maxsize=None)
def table(name: str) -> tuple[dict, ...]:
    """Rows of data/vireon/csv/<name>.csv as dicts. Raises with a readable message if missing."""
    path = CSV_DIR / f"{name}.csv"
    if not path.exists():
        raise FileNotFoundError(f"{path} missing: the Vireon CSVs belong in data/vireon/csv/")
    with path.open(encoding="utf-8", newline="") as f:
        return tuple(csv.DictReader(f))


def num(value: str) -> float | None:
    value = (value or "").strip()
    return float(value) if value else None


def cite(name: str, key: str = "") -> str:
    """A citation string an actor or report can carry: file and row key."""
    return f"{name}.csv" + (f"#{key}" if key else "")
