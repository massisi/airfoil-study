"""Example: find the stiffness of a spring from made-up measurements.

Reads data/example.csv, fits a straight line and saves results/example.png.
Copy this file as a starting point for your own analysis.
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.optimize import curve_fit

import plotstyle


def line(force, slope, offset):
    return slope * force + offset


# 1. Read the data
data = pd.read_csv(plotstyle.DATA / "example.csv")
force = data["force_N"]
extension = data["extension_mm"]
uncertainty = data["extension_uncertainty_mm"]

# 2. Fit a line, taking the measurement uncertainty into account
best, covariance = curve_fit(
    line, force, extension, sigma=uncertainty, absolute_sigma=True
)
slope, offset = best
slope_uncertainty = np.sqrt(covariance[0, 0])

# A stiffer spring stretches less, so stiffness is 1 / slope
stiffness = 1 / slope
stiffness_uncertainty = stiffness * slope_uncertainty / slope
print(f"Stiffness: {stiffness:.3f} ± {stiffness_uncertainty:.3f} N/mm")

# 3. Draw the chart
plotstyle.apply()
fig, ax = plt.subplots()
ax.errorbar(force, extension, yerr=uncertainty, fmt="o", label="Measured", zorder=3)
ax.plot(force, line(force, slope, offset), label="Straight-line fit")
ax.set_title("Spring stretch grows in step with load (made-up data)")
ax.set_xlabel(plotstyle.label("Force", "N"))
ax.set_ylabel(plotstyle.label("Extension", "mm"))
ax.set_xlim(left=0)
ax.set_ylim(bottom=0)
ax.legend()
plotstyle.save(fig, "example")
