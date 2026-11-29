# LAB-06 — Exploratory data analysis

**Prerequisites:** Python 3.12; prior chapters. **Data:** original synthetic fixtures only; no external dataset.

## Exercise
Profile a synthetic numeric column: missingness, centre, spread, extrema. Identify how outliers alter mean relative to median. Document missing values without silently dropping records from counts. Extend to categorical frequencies.

## Run and assess
Implement the functions in a separate scratch file before reading the reference solution. Run from repository root: `python -m unittest discover -s tests -p test_lab06.py -v`.

Expected conceptual outcome: The profile reports all rows and non-missing rows separately.

## Reflection
Describe assumptions, edge cases, and how the instrument differs from a production library. Tests verify the reference implementation, not a scientific finding.
