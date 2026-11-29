# LAB-07 — Leakage-safe preprocessing

**Prerequisites:** Python 3.12; prior chapters. **Data:** original synthetic fixtures only; no external dataset.

## Exercise
Fit imputation and standardisation parameters on training data only. Apply unchanged parameters to held-out data; compare against an intentionally wrong fit on all data. Extend to multiple columns and categorical features.

## Run and assess
Implement the functions in a separate scratch file before reading the reference solution. Run from repository root: `python -m unittest discover -s tests -p test_lab07.py -v`.

Expected conceptual outcome: A held-out outlier must not alter fitted training statistics.

## Reflection
Describe assumptions, edge cases, and how the instrument differs from a production library. Tests verify the reference implementation, not a scientific finding.
