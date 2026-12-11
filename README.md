# Satellite Orbit Calculator

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Platform](https://img.shields.io/badge/Platform-Terminal-lightgrey)

Calculate satellite orbits around Earth — velocity, period, orbits per day and orbit class (LEO / MEO / GEO / HEO).

## Features

- Orbital velocity and period from any altitude (`v = √(GM/r)`)
- Orbit classification: LEO, MEO, GEO, HEO
- Famous satellites built in: ISS, Hubble, GPS, Starlink, geostationary, the Moon
- Computes the geostationary altitude (~35,786 km) from first principles

## How to Run

```bash
python3 satellite_orbit_calculator.py --demo
python3 satellite_orbit_calculator.py --satellite iss
python3 satellite_orbit_calculator.py --satellite geo
python3 satellite_orbit_calculator.py --altitude 550
```

## Example Output

```
=== Satellite Orbit Calculator — Demo ===
Geostationary altitude (computed): 35,793 km (known value ≈ 35,786 km)

ISS at 420 km altitude
  Orbital velocity : 7.66 km/s (27,580 km/h)
  Orbital period   : 92.8 minutes (1.55 hours)
  Orbits per day   : 15.51
  Classification   : LEO — Low Earth Orbit

Geostationary satellite at 35,786 km altitude
  Orbital velocity : 3.07 km/s
  Orbital period   : 1436.0 minutes (23.93 hours)
  Orbits per day   : 1.00
  Classification   : GEO — Geostationary Orbit
```

## Author

**Shabd Vyas** — Junior AI Engineer
