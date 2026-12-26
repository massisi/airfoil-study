"""The chart style shared by all projects.

In a script or notebook inside the code folder:

    import plotstyle
    plotstyle.apply()
    ...
    ax.set_xlabel(plotstyle.label("Force", "N"))
    plotstyle.save(fig, "my-chart")

Change the look here and every chart in the project follows.
"""

from pathlib import Path

import matplotlib.pyplot as plt
from cycler import cycler

PROJECT = Path(__file__).resolve().parent.parent
DATA = PROJECT / "data"
RESULTS = PROJECT / "results"

# Used in this order. Neighbouring colours stay distinct for colour-blind readers.
# Four of them look pale on white, so with several lines, name each one.
COLORS = [
    "#257de0",  # blue
    "#f47230",  # orange
    "#00b894",  # aqua
    "#f2a600",  # yellow
    "#ee7fac",  # pink
    "#008a17",  # green
    "#6a4ce2",  # violet
    "#ec4647",  # red
]
TEXT = "#191919"
GREY = "#666666"

MM = 1 / 25.4  # matplotlib measures figures in inches


def apply():
    """Switch the style on. Call once, before making a chart."""
    plt.rcParams.update(
        {
            # Size: fits the text width of an A4 page
            "figure.figsize": (160 * MM, 100 * MM),
            "figure.constrained_layout.use": True,
            "savefig.dpi": 200,
            # Font: comes with matplotlib, so charts look the same on any computer
            "font.family": "DejaVu Sans",
            "font.size": 10,
            "axes.titlesize": 12,
            "axes.titleweight": "bold",
            "axes.titlelocation": "left",
            "axes.titlepad": 10,
            # Colours
            "axes.prop_cycle": cycler(color=COLORS),
            "text.color": TEXT,
            "axes.labelcolor": TEXT,
            "axes.edgecolor": "#c2c2c2",
            "xtick.color": GREY,
            "ytick.color": GREY,
            # Lines, points and error bars
            "lines.linewidth": 2,
            "lines.markersize": 6,
            "errorbar.capsize": 3,
            # Light grid behind the data, no box around it
            "axes.grid": True,
            "axes.axisbelow": True,
            "grid.color": "#e7e7e7",
            "grid.linewidth": 0.8,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "legend.frameon": False,
        }
    )


def label(quantity, unit):
    """Axis label with its unit: label("Force", "N") gives "Force (N)"."""
    return f"{quantity} ({unit})"


def save(fig, name):
    """Save a chart as a PNG picture in the results folder."""
    RESULTS.mkdir(exist_ok=True)
    path = RESULTS / f"{name}.png"
    fig.savefig(path)
    print("Saved", path.relative_to(PROJECT))
    return path
