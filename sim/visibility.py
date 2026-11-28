"""Who can see which fact. Owned by the asymmetry lane. Stub: everyone sees everything (view "god").

visible(fact, actor_id, view) -> bool
  view "god":        True for every fact (today's behaviour; the god-view baseline).
  view "silo":       public facts + the actor's own silo (to be defined by the asymmetry lane, frozen before results).
  view "leadership": the board pack a leadership team actually has in the meeting (actor_id is None).
"""
from __future__ import annotations


def visible(fact: dict, actor_id: str | None, view: str) -> bool:
    return True
