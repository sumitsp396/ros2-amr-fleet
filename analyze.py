"""Recalculate timing summaries and drive estimates using the Python standard library."""
from pathlib import Path
import csv
from statistics import mean, stdev
from math import pi, sin, cos, radians

def drive(diameter_mm, acceleration, mass=25, slope=5, rpm=94):
    radius = diameter_mm / 2000
    angle = radians(slope)
    resistance = mass * 9.81 * (sin(angle) + 0.02 * cos(angle))
    torque = (resistance + mass * acceleration) * radius / 2
    return torque, 25 / torque, 2 * pi * radius * rpm / 60

if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    with (root / "makespan.csv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 3 and {r["seed"] for r in rows} == {"1", "2", "3"}
    for method in ("nearest", "hungarian", "auction"):
        seconds = [float(r[method]) for r in rows]
        rates = [5 * 3600 / t for t in seconds]
        print(f"{method:10} {mean(seconds):.1f} +/- {stdev(seconds):.1f} s, "
              f"{mean(rates):.1f} +/- {stdev(rates):.1f} tasks/h")
    for diameter, accel in [(150, 0), (150, 0.5), (160, 0), (160, 0.4)]:
        torque, ratio, speed = drive(diameter, accel)
        print(f"{diameter} mm at {accel:.1f} m/s^2: {torque:.3f} Nm/wheel, "
              f"{ratio:.2f}x torque ratio, {speed:.3f} m/s")
    with (root / "components.csv").open(encoding="utf-8") as f:
        total = sum(int(row["Line amount (INR)"]) for row in csv.DictReader(f))
    print(f"Parts estimate in INR: {total:,} for one, {3 * total:,} for three")
