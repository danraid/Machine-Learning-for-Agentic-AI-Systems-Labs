# LAB-03 — Probability and statistics

**Prerequisites:** Python 3.12; prior chapters. **Data:** original synthetic fixtures only; no external dataset.

## Exercise
Simulate Bernoulli trials with a seeded RNG. Calculate sample mean, unbiased variance and standard error. Compare estimates with theoretical p and p(1-p); repeat with increasing sample size. Discuss sampling variation rather than claiming exact convergence.

## Run and assess
Implement the functions in a separate scratch file before reading the reference solution. Run from repository root: `python -m unittest discover -s tests -p test_lab03.py -v`.

Expected conceptual outcome: The sample mean estimates p; the sample variance divides by n-1.

## Reflection
Describe assumptions, edge cases, and how the instrument differs from a production library. Tests verify the reference implementation, not a scientific finding.
