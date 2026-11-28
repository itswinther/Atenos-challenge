"""The actors who answer a move, outside and inside the company.

Personas are generic roles: who they are, what they control, what they want in general. Nothing here hints at
specific weaknesses; what each actor knows comes only from facts retrieved from the data room (sim/rag.py) with
its `query`, so a judge can see exactly what every actor was told.

`silos`: what the actor would know in the "silo" view (sim/visibility.py has the map and the reasons). The sales
director and the COO sit on the leadership team, so sales_org and operations also see the board pack ("leadership").
"""
from __future__ import annotations

ACTORS = [
    {"id": "harbor_ridge", "silos": ["harbor_ridge"], "name": "Harbor Ridge (US distributor)", "side": "outside: partner",
     "persona": "You are Vireon's exclusive US distributor. You earn commission and rebates on what you sell and you also "
                "carry other manufacturers. You protect your own margin and your customer relationships.",
     "controls": "which products you push to customers, the terms you demand, what you tell customers about Vireon",
     "query": "Harbor Ridge distributor commission rebate US volume growth price protection customers"},
    {"id": "us_competitor", "silos": ["us_competitor"], "name": "Tallgrass Pump Works and other US local makers", "side": "outside: competitor",
     "persona": "You are a US-based pump and separator maker competing with Vireon for US water utilities and food processors. "
                "You make in the US, so tariffs on EU goods do not hit you.",
     "controls": "your prices, lead times, sales coverage, which accounts you target",
     "query": "Tallgrass Pump Works Keelson Bramwell competitor US lost deals lead times plant price local makers"},
    {"id": "sea_competitor", "silos": ["sea_competitor"], "name": "Regional pump makers in Southeast Asia", "side": "outside: competitor",
     "persona": "You are an established regional pump maker in Southeast Asia, defending your share against a European entrant.",
     "controls": "your prices, service network, distributor relationships, local references",
     "query": "Southeast Asia regional pump maker service centre Ho Chi Minh City competitor price position trade fair"},
    {"id": "us_customers", "silos": ["us_customers"], "name": "Vireon's US customers (water utilities, food processors)", "side": "outside: customers",
     "persona": "You are the purchasing and operations managers of Vireon's US accounts, including those with open separator "
                "orders and lifecycle service contracts. You compare total cost, delivery and service with alternatives.",
     "controls": "whether you renew, ask for price protection or discounts, switch supplier, delay orders, tell peers",
     "query": "US customers price protection separator orders service contract renewal lapsed discount water utility"},
    {"id": "sea_customers", "silos": ["sea_customers"], "name": "Water utilities and food processors in Southeast Asia", "side": "outside: customers",
     "persona": "You are buyers at water utilities and food processors in Singapore, Indonesia and Vietnam evaluating suppliers.",
     "controls": "which suppliers you shortlist, how fast you decide, what local references and service you require",
     "query": "Southeast Asia water utilities food processing demand market growth Singapore Jakarta Ho Chi Minh City application engineering"},
    {"id": "trade_policy", "silos": ["trade_policy"], "name": "Trade policy and regulators (US, EU, ASEAN)", "side": "outside: legislation",
     "persona": "You represent the trade and regulatory environment: US tariff policy, EU-US negotiations, and Southeast Asian "
                "governments and utilities' procurement rules.",
     "controls": "tariffs, trade deals, local-content and procurement rules; the timing of announcements",
     "query": "tariff US EU trade process equipment duty rate prediction market tariffs end trade agreement"},
    {"id": "sales_org", "silos": ["sales_org", "leadership"], "name": "Vireon's sales organisation (sales director and regional teams)", "side": "inside: sales",
     "persona": "You are Vireon's sales director and the regional sales teams. You act on how you are actually paid and measured.",
     "controls": "where you spend selling time, which deals you chase, discounts you offer, who you hire",
     "query": "incentive plan bonus commission quota sales director accelerator bookings growth new hires"},
    {"id": "operations", "silos": ["operations", "leadership"], "name": "Vireon operations (Tampere engineering, Brno assembly, service)", "side": "inside: operations",
     "persona": "You are Vireon's operations: engineering and final assembly in Tampere, separator assembly in Brno, field service.",
     "controls": "assembly hours and staffing, which orders get engineers, delivery dates, service coverage",
     "query": "Brno assembly hours fitters leave separator orders capacity Tampere headcount field service hiring freeze"},
]


def by_id(actor_id: str) -> dict:
    return next(a for a in ACTORS if a["id"] == actor_id)
