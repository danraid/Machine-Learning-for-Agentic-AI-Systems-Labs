# LAB-18 — Explainability and uncertainty

**Prerequisites:** Python 3.12 and `python -m pip install -r requirements.txt`. Data: original synthetic generator; no external dataset or API.

## Exercise
Fit a regression model on a training split, calculate permutation importance on development/calibration data and construct split-conformal intervals from absolute calibration residuals. Use an untouched test set to report empirical coverage. Explain exchangeability and why importance is not causation.

## Procedure
1. Implement or reproduce the reference functions in a separate scratch file.
2. Record the seed, split policy and algorithm parameters before execution.
3. Run `python -m unittest discover -s tests -p test_lab18.py -v` from the repository root.
4. Inspect the returned metrics and explain their units, scope and limitations. Repeat with development-only variations.

The tests establish executable teaching examples, not scientific confirmation or guarantees of superiority. Compare models only under equivalent information and evaluation conditions.
