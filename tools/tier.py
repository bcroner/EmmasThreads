#!/usr/bin/env python3
"""Check a tier file: upfront budget, monthly budget, labour and circuit loading.
Standard library only. Based on tools/tier.py in bcroner/SophiesBakeries.
SPDX-License-Identifier: AGPL-3.0-or-later"""
import json, sys

def load(path="data/tier-10k.json"):
    with open(path) as f:
        return json.load(f)

def upfront(d, price="now"):
    items = sum(i["qty"] * i[price] for i in d["items"])
    gadgets = sum(q * p for _, q, p, _ in d["gadgets"])
    tax = (items + gadgets) * d["sales_tax"]
    total = items + gadgets + tax
    return {"items": items, "gadgets": gadgets, "tax": tax, "total": total, "margin": d["ceiling_usd"] - total}

def work(d):
    return {k: v for k, v in d["work"].items() if not k.startswith("_")}

def hours(d):
    return sum(w["hours"] * w["make"] for w in work(d).values())

def materials(d):
    return sum(w["materials"] * w["make"] for w in work(d).values())

def kwh_day(d, runs):
    return sum(d["appliances"][a][0] * d["appliances"][a][1] * (t1 - t0) for _, a, t0, t1 in runs) / 1000

def electricity(d):
    s = d["schedules"].values()
    return sum(kwh_day(d, x["runs"]) * x["weight"] for x in s) / sum(x["weight"] for x in s) * d["days_worked_per_month"]

def reserve(d):
    """Straight-line replacement at list price plus tax, per month."""
    y = sum(i["qty"] * i["list"] / i["life_y"] for i in d["items"]) + sum(q * p / life for _, q, p, life in d["gadgets"])
    return y * (1 + d["sales_tax"]) / 12

def overhead(d):
    return {"electricity": electricity(d) * d["kwh_usd"], **d["monthly_other"], "replacement reserve": reserve(d)}

def monthly(d):
    r = {"cloth, trim and thread": materials(d), **overhead(d)}
    r["left for new equipment (bot fund)"] = d["ceiling_usd"] * d["monthly_fraction"] - sum(r.values())
    return r

def floor_price(d, name):
    """Price at which a piece pays for its materials, its maker and its share of overhead."""
    w = work(d)[name]
    return w["materials"] + w["hours"] * (d["wage_for_pricing"] + sum(overhead(d).values()) / hours(d))

def check_circuits(d, runs, merge=False):
    """Return (peak watts per circuit, problems). merge=True puts everything on one circuit.
    Continuous load uses maximum watts times duty for thermostat-controlled heat."""
    c = d["circuit"]; cap = c["volts"] * c["amps"]; peaks, bad = {}, []
    runs = [("one" if merge else ck, a, t0, t1) for ck, a, t0, t1 in runs]
    for ck in sorted({r[0] for r in runs}):
        mine = [r for r in runs if r[0] == ck]
        for t in sorted({r[2] for r in mine}):
            on = [r for r in mine if r[2] <= t < r[3]]
            w = sum(d["appliances"][r[1]][0] for r in on)
            peaks[ck] = max(peaks.get(ck, 0), w)
            if w > cap:
                bad.append(f"circuit {ck} at {t:05.2f} h: {' + '.join(r[1] for r in on)} = {w} W > {cap} W")
            cont = sum(d["appliances"][r[1]][0] * (d["appliances"][r[1]][1] if r[1] in ("press", "iron") else 1)
                       for r in on if r[3] - r[2] >= c["continuous_hours"])
            if cont > cap * c["continuous_fraction"]:
                bad.append(f"circuit {ck} at {t:05.2f} h: continuous load {cont:.0f} W > {cap*c['continuous_fraction']:.0f} W")
    return peaks, bad

def main():
    d = load(*sys.argv[1:2])
    print(f"{d['tier']} tier, revision {d['revision']}, priced {d['priced_on']}\n\nUPFRONT")
    for label, p in (("list prices", "list"), ("found prices", "now")):
        u = upfront(d, p)
        print(f"  {label:14s} items {u['items']:9,.2f}  gadgets {u['gadgets']:8,.2f}  tax {u['tax']:7,.2f}  total {u['total']:9,.2f}  margin {u['margin']:9,.2f}")
    print("\nMONTHLY (allowance %.2f)" % (d["ceiling_usd"] * d["monthly_fraction"]))
    m = monthly(d)
    for k, v in m.items():
        print(f"  {k:58s}{v:9,.2f}")
    print(f"\nSAMPLE MONTH: {hours(d):.0f} of {d['hours_month']} hours on pieces")
    for k, w in work(d).items():
        print(f"  {w['make']:3d} x {k:40s} floor price {floor_price(d, k):7,.2f}")
    print("\nCIRCUITS")
    fail = upfront(d)["margin"] < 0 or min(m.values()) < 0 or hours(d) > d["hours_month"]
    for name, s in d["schedules"].items():
        peaks, bad = check_circuits(d, s["runs"]); fail |= bool(bad)
        print(f"  {name}: {kwh_day(d, s['runs']):.1f} kWh/day, peaks {peaks}, {'OK' if not bad else bad}")
        print(f"    same day on ONE circuit: {len(check_circuits(d, s['runs'], True)[1])} overloads")
    print(f"  electricity {electricity(d):.0f} kWh/month")
    return int(fail)

if __name__ == "__main__":
    sys.exit(main())
