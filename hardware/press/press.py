#!/usr/bin/env python3
"""First sizing of the open T-shirt press: platen mass, warm-up time and clamp force.
SPDX-License-Identifier: AGPL-3.0-or-later"""

IN = 0.0254
AL_DENSITY, AL_CP = 2700.0, 897.0          # aluminium: kg/m3, J/(kg K)

def platen(w_in=16, l_in=20, t_in=0.75):
    area = w_in * l_in * IN ** 2
    return {"area_m2": area, "mass_kg": area * t_in * IN * AL_DENSITY}

def warmup_s(mass, watts=1440, start=20, target=160, useful=0.85):
    """Lumped estimate; `useful` is an assumed share of heat that stays in the platen."""
    return mass * AL_CP * (target - start) / (watts * useful)

def force_n(area, kpa):
    return area * kpa * 1000

if __name__ == "__main__":
    p = platen()
    print(f"platen {p['area_m2']:.4f} m2, {p['mass_kg']:.1f} kg")
    print(f"warm-up to 160 C at 1,440 W: {warmup_s(p['mass_kg'])/60:.0f} min")
    for k in (10, 20, 40):
        print(f"{k} kPa over the whole platen: {force_n(p['area_m2'], k)/1000:.1f} kN")
