# LAB-05 — Information and losses

**Prerequisites:** Python 3.12; prior chapters. **Data:** original synthetic fixtures only; no external dataset.

## Exercise
Calculate binary entropy in bits, binary cross entropy in nats, and mean squared error. Explain the difference between uncertainty and prediction loss. Test confident wrong predictions. Extend to multiclass cross entropy.

## Run and assess
Implement the functions in a separate scratch file before reading the reference solution. Run from repository root: `python -m unittest discover -s tests -p test_lab05.py -v`.

Expected conceptual outcome: A fair Bernoulli variable has one bit of entropy.

## Reflection
Describe assumptions, edge cases, and how the instrument differs from a production library. Tests verify the reference implementation, not a scientific finding.
