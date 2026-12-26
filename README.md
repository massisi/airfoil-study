# Airfoil analysis study

**Goal:** Compute real airfoils and compare them against published low-speed data.

**Headline result:** the one number that sums it up, with its unit and uncertainty.

![Main result](results/example.png)

The full story is in the [one-page report](docs/report.md).

## Plan

- **Smallest version that counts as done:** Completion of the milestones
- **Checked against:** UIUC test data - Volume 2 for NACA 2414 and S1223, Volume 3 for the other three.
- **Limits:** €0 and no time limit (working when possible)

Milestones:

- [ ] Read about Reynolds number, lift and drag coefficients, and stall
- [ ] Install XFLR5 and reproduce a simple NACA 4-digit polar
- [ ] Run 5 airfoils at 3 Reynolds numbers; plot Cl, Cd, Cm and Cl/Cd
- [ ] Overlay published UIUC wind-tunnel data and quantify the differences
- [ ] Summary

## What is where

| Folder | Contents |
|---|---|
| `cad` | 3D models and drawings |
| `code` | Python scripts and notebooks |
| `data` | Measurements and downloaded data |
| `docs` | The report, notes and photos |
| `results` | Charts and tables made by the code |

## Run it

You need [uv](https://docs.astral.sh/uv/) and Python 3.13.

```
uv sync
uv run python code/example.py
```
