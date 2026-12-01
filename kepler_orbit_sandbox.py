#!/usr/bin/env python3
"""
Keplerian Two-Body Orbit & Hohmann Transfer Calculator (Pure Python)
Author: Astrid Bergström (@astridorbits) — https://astridbergstrom.com
"""

import math

MU_EARTH = 398600.4418  # km^3 / s^2
R_EARTH = 6371.0        # km


def circular_velocity(altitude_km: float) -> float:
    """Circular orbital speed (km/s) at a given altitude above Earth."""
    return math.sqrt(MU_EARTH / (R_EARTH + altitude_km))


def orbital_period_min(semi_major_axis_km: float) -> float:
    """Kepler's Third Law orbital period in minutes."""
    t_sec = 2.0 * math.pi * math.sqrt((semi_major_axis_km ** 3) / MU_EARTH)
    return t_sec / 60.0


def hohmann_transfer(alt1_km: float, alt2_km: float) -> dict:
    """Compute Hohmann transfer burns (km/s) and transfer time (min) between two circular orbits."""
    r1 = R_EARTH + alt1_km
    r2 = R_EARTH + alt2_km
    a_transfer = 0.5 * (r1 + r2)

    v1_circ = math.sqrt(MU_EARTH / r1)
    v2_circ = math.sqrt(MU_EARTH / r2)

    v_peri = math.sqrt(MU_EARTH * (2.0 / r1 - 1.0 / a_transfer))
    v_apo = math.sqrt(MU_EARTH * (2.0 / r2 - 1.0 / a_transfer))

    dv1 = abs(v_peri - v1_circ)
    dv2 = abs(v2_circ - v_apo)
    transfer_time_min = 0.5 * orbital_period_min(a_transfer)

    return {
        "r1_km": r1,
        "r2_km": r2,
        "dv1_km_s": round(dv1, 4),
        "dv2_km_s": round(dv2, 4),
        "total_dv_km_s": round(dv1 + dv2, 4),
        "transfer_time_min": round(transfer_time_min, 2),
    }


if __name__ == "__main__":
    print("LEO (400 km) -> GEO (35,786 km) Hohmann Transfer:")
    result = hohmann_transfer(400.0, 35786.0)
    for k, v in result.items():
        print(f"  {k}: {v}")
