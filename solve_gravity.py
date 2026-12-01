"""Verification script for Problem 8-2 (Gravity Station Reductions & Anomalies).

Computes theoretical gravity, free-air correction, Bouguer correction,
and free-air / Bouguer gravity anomalies for both (a) a land station and
(b) an ocean-surface station, comparing IGF 1967 and GRS 1980 formulas.
"""

import math
from dataclasses import dataclass


@dataclass(frozen=True)
class StationData:
    latitude_deg: float = 48.1195
    longitude_deg: float = 12.1878
    elevation_m: float = 487.9
    observed_mgal: float = 980717.39
    crust_density_gcc: float = 2.67
    seawater_density_gcc: float = 1.03


def theoretical_gravity_igf67_sin2(lat_deg: float) -> float:
    """IGF 1967 (sin^2 phi and sin^2 2*phi form used in Lillie)."""
    phi = math.radians(lat_deg)
    return 978031.85 * (
        1.0 + 0.0053024 * math.sin(phi) ** 2 - 0.0000058 * math.sin(2 * phi) ** 2
    )


def theoretical_gravity_igf67_sin4(lat_deg: float) -> float:
    """IGF 1967 (Chebyshev sin^2 phi and sin^4 phi form)."""
    phi = math.radians(lat_deg)
    s2 = math.sin(phi) ** 2
    return 978031.85 * (1.0 + 0.005278895 * s2 + 0.000023462 * s2 ** 2)


def theoretical_gravity_grs80(lat_deg: float) -> float:
    """GRS 1980 normal gravity on the reference ellipsoid."""
    phi = math.radians(lat_deg)
    s2 = math.sin(phi) ** 2
    return 978032.67715 * (1.0 + 0.0052790414 * s2 + 0.0000232718 * s2 ** 2)


def solve(station: StationData, g_t: float, bouguer_coeff: float = 0.04193) -> dict[str, float]:
    """Compute part (a) and part (b) values for a given theoretical gravity."""
    fac = 0.3086 * station.elevation_m
    bc_land = -bouguer_coeff * station.crust_density_gcc * station.elevation_m
    fa_land = station.observed_mgal - g_t + fac
    ba_land = fa_land + bc_land

    fa_ocean = station.observed_mgal - g_t
    bc_marine = (
        bouguer_coeff
        * (station.crust_density_gcc - station.seawater_density_gcc)
        * station.elevation_m
    )
    ba_ocean = fa_ocean + bc_marine

    return {
        "g_t": g_t,
        "fac": fac,
        "bc_land": bc_land,
        "fa_land": fa_land,
        "ba_land": ba_land,
        "fa_ocean": fa_ocean,
        "bc_marine": bc_marine,
        "ba_ocean": ba_ocean,
    }


def main() -> None:
    station = StationData()
    models = {
        "IGF 1967 (Lillie sin2/sin2-2phi)": theoretical_gravity_igf67_sin2(station.latitude_deg),
        "IGF 1967 (sin2/sin4)": theoretical_gravity_igf67_sin4(station.latitude_deg),
        "GRS 1980 (Somigliana)": theoretical_gravity_grs80(station.latitude_deg),
    }

    for label, g_t in models.items():
        res = solve(station, g_t)
        print(f"=== {label} ===")
        print(f"  a-i)   Theoretical gravity g_t : {res['g_t']:.2f} mGal")
        print(f"  a-ii)  Free-air correction FAC : +{res['fac']:.2f} mGal")
        print(f"  a-iii) Bouguer correction BC   : {res['bc_land']:.2f} mGal")
        print(f"  a-iv)  Free-air anomaly FA     : {res['fa_land']:.2f} mGal")
        print(f"  a-v)   Bouguer anomaly BA      : {res['ba_land']:.2f} mGal")
        print(f"  b-1)   Ocean Free-air anomaly  : {res['fa_ocean']:.2f} mGal")
        print(f"  b-2)   Marine Bouguer corr.    : +{res['bc_marine']:.2f} mGal")
        print(f"  b-3)   Ocean Bouguer anomaly   : {res['ba_ocean']:.2f} mGal\n")


if __name__ == "__main__":
    main()
