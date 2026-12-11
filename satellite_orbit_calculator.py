#!/usr/bin/env python3
"""Satellite Orbit Calculator — orbital velocity, period & orbit class.

Circular-orbit physics: v = √(GM/r), T = 2π√(r³/GM).
Stdlib only. `python3 satellite_orbit_calculator.py --demo` for a demo.
"""
import argparse
import math

G = 6.67430e-11
EARTH_MASS = 5.972e24
EARTH_RADIUS_KM = 6371.0
MU = G * EARTH_MASS  # m³/s²

FAMOUS = {
    "iss": ("ISS", 420), "hubble": ("Hubble Space Telescope", 540),
    "gps": ("GPS satellite", 20200), "geo": ("Geostationary satellite", 35786),
    "starlink": ("Starlink satellite", 550), "moon": ("Moon", 384400),
}


def orbit(altitude_km):
    if altitude_km < 0:
        raise ValueError("Altitude must be >= 0")
    r_m = (EARTH_RADIUS_KM + altitude_km) * 1000
    v = math.sqrt(MU / r_m)                 # m/s
    period_s = 2 * math.pi * math.sqrt(r_m ** 3 / MU)
    return v, period_s


def classify(altitude_km):
    if altitude_km < 2000:
        return "LEO — Low Earth Orbit"
    if altitude_km < 35786:
        return "MEO — Medium Earth Orbit"
    if abs(altitude_km - 35786) < 500:
        return "GEO — Geostationary Orbit"
    return "HEO — High Earth Orbit"


def show(altitude_km, label="Satellite"):
    v, period_s = orbit(altitude_km)
    mins = period_s / 60
    orbits_day = 86400 / period_s
    print(f"\n{label} at {altitude_km:,} km altitude")
    print(f"  Orbital velocity : {v / 1000:.2f} km/s ({v * 3.6:,.0f} km/h)")
    print(f"  Orbital period   : {mins:.1f} minutes ({period_s / 3600:.2f} hours)")
    print(f"  Orbits per day   : {orbits_day:.2f}")
    print(f"  Classification   : {classify(altitude_km)}")
    return v, period_s


def geostationary_altitude():
    # T = 86164 s (sidereal day); r = (GM T² / 4π²)^(1/3)
    t = 86164
    r_m = (MU * t ** 2 / (4 * math.pi ** 2)) ** (1 / 3)
    return r_m / 1000 - EARTH_RADIUS_KM


def demo():
    print("=== Satellite Orbit Calculator — Demo ===")
    print(f"Geostationary altitude (computed): {geostationary_altitude():,.0f} km "
          f"(known value ≈ 35,786 km)")
    for key, (label, alt) in FAMOUS.items():
        show(alt, label)
    print("\nAltitude sweep:")
    print(f"{'Altitude km':>12}{'Velocity km/s':>16}{'Period':>12}{'Class':>8}")
    for alt in (300, 1000, 10000, 20000, 35786):
        v, p = orbit(alt)
        print(f"{alt:>12,}{v / 1000:>16.2f}{p / 60:>11.1f} min{classify(alt).split(' —')[0]:>8}")


def main():
    ap = argparse.ArgumentParser(description="Calculate satellite orbits around Earth.")
    ap.add_argument("--altitude", type=float, help="Altitude above Earth in km")
    ap.add_argument("--satellite", help="Famous satellite: iss, hubble, gps, geo, starlink, moon")
    ap.add_argument("--demo", action="store_true", help="Run a non-interactive demo")
    args = ap.parse_args()
    if args.demo:
        demo()
    elif args.satellite:
        key = args.satellite.lower()
        if key not in FAMOUS:
            ap.error(f"Unknown satellite {args.satellite!r}; choose from {', '.join(FAMOUS)}")
        label, alt = FAMOUS[key]
        show(alt, label)
    elif args.altitude is not None:
        show(args.altitude)
    else:
        ap.print_help()
        print("\nTip: try --demo")


if __name__ == "__main__":
    main()
