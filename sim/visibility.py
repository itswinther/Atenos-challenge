"""Who can see which fact. Owned by the asymmetry lane.

visible(fact, actor_id, view) -> bool
  view "god":        True for every fact (the v1 behaviour; cached runs and the god-view baseline stay identical).
  view "silo":       public facts + the facts of the actor's own silos (sim/actors.py, key "silos").
  view "leadership": public facts + the board pack a leadership team actually has in the meeting (actor_id ignored).

Every fact gets a set of tags, from its file (and, for events_log, from its category). A fact is visible in "silo"
when its tags meet {"public"} | actor silos, and in "leadership" when they meet {"public", "leadership"}. The tag
"leadership" doubles as a silo: the sales director and the COO sit on the leadership team, so sales_org and
operations carry it as well. The board pack is what the case background PDF hands the leadership team (company
profile, markets at a glance, the spearhead proposal, the US tariff brief, the decisions-and-signals table).

FILE MAP (file -> tags: reason)
  tariff_schedule                -> public: published tariff rates.
  dosing_pump_market_annual      -> public: market research figures.
  us_tariffs_end_probability_daily -> public: a public prediction market.
  company_profile                -> public: annual-report-level company facts (also in the board pack).
  sites                          -> public: office and plant locations.
  spearhead_budget               -> leadership: the proposal's budget table.
  spearhead_market_comparison    -> leadership: the proposal's "markets at a glance".
  decisions                      -> leadership: the team's own decision log.
  assumptions                    -> leadership: the team's own tracker.
  instruments                    -> leadership: the team's own tracker.
  instrument_readings            -> leadership: the team's own tracker (the readings as recorded, e.g. Brno 410 "holding").
  incentive_plan_2027            -> leadership, sales_org: approved by leadership, it is the sales org's pay
                                    (row "Distributor rebate" also harbor_ridge: its own contract terms).
  revenue_margin_monthly         -> leadership: the revenue and margin summary.
  meetings                       -> leadership: the team's own meetings.
  follow_ups                     -> leadership: the team's own follow-ups.
  people                         -> leadership: the team itself.
  us_separator_orders_open       -> sales_org, harbor_ridge, us_customers, operations: the order book (customers know
                                    their own orders, Brno assembles them). Leadership has only the tariff brief's
                                    totals (follow-up "list the open US orders" is still in progress).
  brno_assembly_hours_weekly     -> operations: the Brno weekly staffing plan (leadership has only the Oct reading).
  us_service_renewals_quarterly  -> operations: the services report (leadership has the recorded readings).
  us_service_contract_renewals   -> operations, us_customers: contract-level renewals; customers know their own.
  us_lost_deals_price_share_monthly -> sales_org, harbor_ridge: the joint pipeline, monthly.
  us_pipeline_deals              -> sales_org, harbor_ridge: the joint pipeline, deal level.
  harbor_ridge_monthly           -> harbor_ridge, sales_org: the distributor's volumes, rebate and commission.
  headcount_monthly              -> operations, sales_org: HR headcount by site, circulated to line managers.
  price_position_monthly         -> sales_org, harbor_ridge: price benchmarking done by sales.
  (any other file)               -> no tags: visible only in "god" (check() fails if a fact is unclassified).

EVENTS_LOG BY CATEGORY (category -> tags: reason)
  tariff, market                 -> public: government announcements, the prediction market.
  competitor                     -> public: competitors' announcements (price rises, a new plant, a service centre).
  pricing, marketing             -> public: published price lists, trade-fair presence.
  decision, meeting, reading     -> leadership: the team's own decisions, meetings and tracker readings.
  distributor                    -> harbor_ridge, sales_org, us_customers, leadership: Harbor Ridge's report on price
                                    protection (the board pack's US tariff brief quotes it).
  orders                         -> sales_org, harbor_ridge, us_customers, operations: order pull-forwards.
  people                         -> operations: hiring freeze and Brno resignations (HR and plant).

Silos with no files of their own (us_competitor, sea_competitor, sea_customers, trade_policy) see public facts only:
the case has no private data about them.

ledger_for(view) gives the computed ledger a viewer may see: "god" and "silo" the whole of sim.ledger.baseline_state();
"leadership" only the parts the board pack states (the US tariff brief's 11 orders, margins and four price-protection
requests, the Q3 renewal reading, the public tariff-end probability), not the Brno weekly hours, the instrument drift
or the internal month-to-date lost-on-price share.

Usage: python -I sim/visibility.py --check   (every fact classified; god sees all; prints counts per view and actor)
       python -I sim/visibility.py --sha     (sha256 of this file, for the freeze record)
"""
from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path

PUBLIC, LEAD = "public", "leadership"

FILE_TAGS: dict[str, frozenset[str]] = {k: frozenset(v) for k, v in {
    "tariff_schedule": {PUBLIC},
    "dosing_pump_market_annual": {PUBLIC},
    "us_tariffs_end_probability_daily": {PUBLIC},
    "company_profile": {PUBLIC},
    "sites": {PUBLIC},
    "spearhead_budget": {LEAD},
    "spearhead_market_comparison": {LEAD},
    "decisions": {LEAD},
    "assumptions": {LEAD},
    "instruments": {LEAD},
    "instrument_readings": {LEAD},
    "incentive_plan_2027": {LEAD, "sales_org"},
    "revenue_margin_monthly": {LEAD},
    "meetings": {LEAD},
    "follow_ups": {LEAD},
    "people": {LEAD},
    "us_separator_orders_open": {"sales_org", "harbor_ridge", "us_customers", "operations"},
    "brno_assembly_hours_weekly": {"operations"},
    "us_service_renewals_quarterly": {"operations"},
    "us_service_contract_renewals": {"operations", "us_customers"},
    "us_lost_deals_price_share_monthly": {"sales_org", "harbor_ridge"},
    "us_pipeline_deals": {"sales_org", "harbor_ridge"},
    "harbor_ridge_monthly": {"harbor_ridge", "sales_org"},
    "headcount_monthly": {"operations", "sales_org"},
    "price_position_monthly": {"sales_org", "harbor_ridge"},
}.items()}

EVENT_TAGS: dict[str, frozenset[str]] = {k: frozenset(v) for k, v in {
    "tariff": {PUBLIC}, "market": {PUBLIC}, "competitor": {PUBLIC}, "pricing": {PUBLIC}, "marketing": {PUBLIC},
    "decision": {LEAD}, "meeting": {LEAD}, "reading": {LEAD},
    "distributor": {"harbor_ridge", "sales_org", "us_customers", LEAD},
    "orders": {"sales_org", "harbor_ridge", "us_customers", "operations"},
    "people": {"operations"},
}.items()}

ROW_EXTRA: dict[str, frozenset[str]] = {"incentive_plan_2027.csv#Distributor rebate": frozenset({"harbor_ridge"})}

LEADERSHIP_LEDGER_KEYS = ("case_date", "us_separators_at_5pct", "us_separators_at_15pct", "service_renewals",
                          "tariffs_end_probability_pct")

_CAT = re.compile(r"category: ([a-z_]+)")


def tags(fact: dict) -> frozenset[str]:
    fid = fact["id"]
    file = fid.split(".csv", 1)[0]
    if file == "events_log":
        m = _CAT.search(fact.get("text", ""))
        base = EVENT_TAGS.get(m.group(1), frozenset()) if m else frozenset()
    else:
        base = FILE_TAGS.get(file, frozenset())
    return base | ROW_EXTRA.get(fid, frozenset())


def silos(actor_id: str | None) -> frozenset[str]:
    if actor_id is None:
        return frozenset()
    from sim.actors import by_id
    return frozenset(by_id(actor_id).get("silos", ()))


def visible(fact: dict, actor_id: str | None, view: str) -> bool:
    if view == "god":
        return True
    t = tags(fact)
    if view == "silo":
        return bool(t & ({PUBLIC} | silos(actor_id)))
    if view == "leadership":
        return bool(t & {PUBLIC, LEAD})
    raise ValueError(f"unknown view {view!r} (sim/contract.py VIEWS)")


def ledger_for(view: str) -> dict:
    from sim.ledger import baseline_state
    state = baseline_state()
    if view == "leadership":
        return {k: state[k] for k in LEADERSHIP_LEDGER_KEYS if k in state}
    return state


def sha256() -> str:
    return hashlib.sha256(Path(__file__).read_bytes()).hexdigest()


def check() -> int:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from sim import rag
    from sim.actors import ACTORS
    fs = rag.facts()
    bad = [f["id"] for f in fs if not tags(f)]
    ok = not bad and all(visible(f, a["id"], "god") for f in fs for a in ACTORS)
    ok = ok and all("silos" in a for a in ACTORS)
    print(f"{'ok  ' if not bad else 'FAIL'} every fact classified ({len(fs)} facts; unclassified: {bad[:5]})")
    print(f"     leadership view: {sum(visible(f, None, 'leadership') for f in fs)} facts; "
          f"public: {sum(PUBLIC in tags(f) for f in fs)}")
    for a in ACTORS:
        print(f"     silo {a['id']:<15} {sum(visible(f, a['id'], 'silo') for f in fs):>3} facts  silos={sorted(a.get('silos', []))}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    if "--sha" in sys.argv:
        print(sha256())
        sys.exit(0)
    sys.exit(check())
