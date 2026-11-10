"""Measurement repeatability from repeat readings, and the noise it puts on a rate.

What it computes
    From pairs of readings taken at the same CML on the same day: the standard
    deviation of the difference between two readings and of a single reading, the two
    sigma noise on a two point corrosion rate for several intervals, and the interval
    needed before a given true rate exceeds that noise.

Standard followed
    API 510, 11th Edition (2022), 7.1.1.1: a corrosion rate is the difference between
    two thickness readings divided by the time between them. 7.1.2 cautions about the
    statistical variation in thickness readings taken in short interval. The noise
    calculation itself is ordinary statistics, not a code formula.

Units
    Thickness in mm, intervals in years, rates in mm/yr.

Limits
    Same day pairs capture gauge and technician scatter only. Readings years apart
    also differ in instrument, calibration and exact position, so the real floor is
    higher. Two sigma is a convention, not a guarantee. Pairs are synthetic.
"""
# Twelve CMLs, each read twice on the same day by two technicians (mm). Synthetic.
repeat_pairs = [(9.42, 9.31), (11.08, 11.20), (7.95, 7.86), (10.30, 10.52), (8.61, 8.48),
                (12.14, 12.09), (9.87, 10.05), (6.73, 6.58), (10.96, 10.81), (8.20, 8.37),
                (11.55, 11.47), (9.02, 9.19)]
from statistics import stdev

differences = [a - b for a, b in repeat_pairs]
sd_difference = stdev(differences)       # mm, two readings
sd_reading = sd_difference / 2 ** 0.5    # mm, one reading
print(f"one reading: +/- {2 * sd_reading:.2f} mm (2 sigma)")

# A two point rate is a difference of two readings over time.
for gap in (1, 2, 5, 10):   # years between the two readings
    rate_noise = 2 * sd_difference / gap
    print(f"{gap:>2} yr apart: +/- {rate_noise:.3f} mm/yr")

RATE = 0.05   # mm/yr, the rate you are trying to see
years_needed = 2 * sd_difference / RATE
print(f"{RATE} mm/yr needs {years_needed:.1f} years")
import math

assert len(repeat_pairs) == 12
mean = sum(differences) / 12
by_hand = math.sqrt(sum((d - mean) ** 2 for d in differences) / 11)
assert abs(sd_difference - by_hand) < 1e-12
assert abs(sd_reading * math.sqrt(2) - sd_difference) < 1e-12
assert abs(years_needed * RATE - 2 * sd_difference) < 1e-12
assert 5.85 < years_needed < 5.95
