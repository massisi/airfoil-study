# Airfoil analysis study

**Goal:** Compute real airfoils and compare them against published low-speed data.

**Headline result:** XFLR5 overestimates the best lift-to-drag ratio (Cl/Cd) in all 15 cases, by 5–26% (13% on average). It is reliable for comparing airfoils, but too optimistic about efficiency.

![Main result](results/E387_Re200k.png)

The full story is in the [two page summary](docs/Airfoil_summary.pdf).

## Plan

- **Smallest version that counts as done:** Completion of the milestones
- **Checked against:** UIUC test data - Volume 1 for S1223, Volume 2 for NACA 2414, Volume 3 for SD7037, SD7062 and E387.
- **Limits:** €0 and no time limit (working when possible)

Milestones:

- [x] Read about Reynolds number, lift and drag coefficients, and stall
- [x] Install XFLR5 and reproduce a simple NACA 4-digit polar
- [x] Run 5 airfoils at 3 Reynolds numbers; plot Cl, Cd, Cm and tabulate best Cl/Cd
- [x] Overlay published UIUC wind-tunnel data and quantify the differences
- [x] Summary

## What is where

| Folder | Contents |
|---|---|
| `code` | Python scripts and notebooks |
| `data` | Measurements and downloaded data |
| `docs` | The report, notes and photos |
| `results` | Charts and tables made by the code |

## Run it

You need [uv](https://docs.astral.sh/uv/) and Python 3.13.

```
uv sync
uv run python -m jupyterlab
```
Open code/airfoil_plots.ipynb and click Run > Run All Cells. The first run needs internet to download the UIUC data.

## Credits
The files in data/published are © UIUC Applied Aerodynamics Group and are shared under the license in that folder.