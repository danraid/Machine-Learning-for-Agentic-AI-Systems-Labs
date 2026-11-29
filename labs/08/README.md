# LAB-08 — Linear and logistic regression

**Prerequisites:** Python 3.12; prior chapters. **Data:** original synthetic fixtures only; no external dataset.

## Exercise
Fit one-feature ordinary least squares and logistic regression using gradient descent. Evaluate on separate synthetic inputs. Compare numerical predictions with probabilities and discuss why thresholding is not calibration. Extend to multivariate designs.

## Run and assess
Implement the functions in a separate scratch file before reading the reference solution. Run from repository root: `python -m unittest discover -s tests -p test_lab08.py -v`.

Expected conceptual outcome: Linear regression returns a continuous value; logistic regression returns a probability.

## Reflection
Describe assumptions, edge cases, and how the instrument differs from a production library. Tests verify the reference implementation, not a scientific finding.
