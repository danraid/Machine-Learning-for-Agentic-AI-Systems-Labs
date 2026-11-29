# LAB-04 — Gradient descent

**Prerequisites:** Python 3.12; prior chapters. **Data:** original synthetic fixtures only; no external dataset.

## Exercise
Minimise f(w)=(w-3)^2 with its analytical derivative. Record the loss trajectory. Compare learning rates 0.1 and 1.1 and explain divergence; add a stopping tolerance.

## Run and assess
Implement the functions in a separate scratch file before reading the reference solution. Run from repository root: `python -m unittest discover -s tests -p test_lab04.py -v`.

Expected conceptual outcome: The minimum is w=3; the derivative is 2(w-3).

## Reflection
Describe assumptions, edge cases, and how the instrument differs from a production library. Tests verify the reference implementation, not a scientific finding.
