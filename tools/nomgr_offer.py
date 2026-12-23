#!/usr/bin/env python3
"""Write an EmmasThreads package or commission as NOMGR vouchers and offers.

Field names match Voucher and Offer in bcroner/NOMGR's NOMGR.hpp. NOMGR counts value in
whole milligrams of gold, so a dollar price needs a gold price, given in USD per troy ounce.
NOMGR's own 2-SAT trade check cannot test that both sides of a trade are worth the same
(trade_check.hpp says so), so balanced() does it here.

  python3 tools/nomgr_offer.py package --tier 10k --gold 3600.41
  python3 tools/nomgr_offer.py commission --title "Hip-zip skirt" --usd 185 --gold 3600.41 --slot 7

SPDX-License-Identifier: AGPL-3.0-or-later"""
import argparse, json, math, sys

MG_PER_OZT = 31103.4768
TIERS = {"10k": 1e4, "1m": 1e6, "100m": 1e8, "10b": 1e10, "1t": 1e12}
NAMES = {"10k": "$10.0K studio", "1m": "$1.00M atelier", "100m": "$100M regional factories",
         "10b": "$10.0B brand house", "1t": "$1.00T fiber-to-fashion"}

def milligrams(usd, gold_usd_per_ozt):
    """Whole milligrams of gold worth at least `usd`. Rounds up so the maker is never short."""
    if not (usd > 0 and gold_usd_per_ozt > 0 and math.isfinite(usd) and math.isfinite(gold_usd_per_ozt)):
        raise ValueError("prices must be positive numbers")
    return math.ceil(usd / gold_usd_per_ozt * MG_PER_OZT)

def voucher(vid, title, description, mg, months=0):
    """months > 0 makes it a monthly subscription. interval_type 'month' is a placeholder:
    NOMGR.hpp has the field but does not define its codes yet."""
    return {"id": vid, "title": title, "description": description, "media_url": "",
            "subscription_interval": 1 if months else 0, "interval_type": "month" if months else "",
            "intervals": months, "gold_milligram_value": mg}

def offer(oid, gives, mg):
    return {"id": oid, "gives": gives, "receives": [], "gives_gold_milligram_value": sum(v["gold_milligram_value"] for v in gives),
            "receives_gold_milligram_value": mg}

def package(tier, gold, first_id=1):
    """Upfront package and one month of supply. The supply is a separate offer so it can be declined."""
    usd = TIERS[tier]
    up, mo = milligrams(usd, gold), milligrams(usd / 3, gold)
    a = voucher(first_id, f"EmmasThreads {NAMES[tier]}", "Machines, tools and plans in the tier's bill of materials", up)
    b = voucher(first_id + 1, f"EmmasThreads {NAMES[tier]}, one month", "Cloth, trim, power, software, upkeep, new equipment", mo, 1)
    return [offer(first_id, [a], up), offer(first_id + 1, [b], mo)]

def commission(title, usd, gold, slot):
    """One made-to-measure piece. The voucher id is the maker's work slot, so selling the same
    slot twice gives two offers with one unit id, which NOMGR's trade check rejects."""
    mg = milligrams(usd, gold)
    return [offer(slot, [voucher(slot, title, "Made to measure; measurements go to the maker, not the public offer", mg)], mg)]

def balanced(offers):
    return all(o["gives_gold_milligram_value"] == o["receives_gold_milligram_value"] for o in offers)

def main():
    p = argparse.ArgumentParser(description="EmmasThreads to NOMGR"); s = p.add_subparsers(dest="kind", required=True)
    a = s.add_parser("package"); a.add_argument("--tier", choices=TIERS, required=True)
    b = s.add_parser("commission"); b.add_argument("--title", required=True); b.add_argument("--usd", type=float, required=True); b.add_argument("--slot", type=int, required=True)
    for x in (a, b):
        x.add_argument("--gold", type=float, required=True, help="USD per troy ounce, today's price")
    n = p.parse_args()
    out = package(n.tier, n.gold) if n.kind == "package" else commission(n.title, n.usd, n.gold, n.slot)
    json.dump(out, sys.stdout, indent=1); print()
    return 0 if balanced(out) else 1

if __name__ == "__main__":
    sys.exit(main())
