# LAB-13 — Chronological forecasting

**Prerequisites:** Python 3.12 and `python -m pip install -r requirements.txt`. Data: original synthetic generator; no external dataset or API.

## Exercise
Generate a trend plus seasonal signal. Fit autoregression on historical lags and compare against a seasonal-naive baseline over a chronological test suffix using rolling one-step forecasts. Explain why observed previous test values are allowed only after their time of observation.

## Procedure
1. Implement or reproduce the reference functions in a separate scratch file.
2. Record the seed, split policy and algorithm parameters before execution.
3. Run `python -m unittest discover -s tests -p test_lab13.py -v` from the repository root.
4. Inspect the returned metrics and explain their units, scope and limitations. Repeat with development-only variations.

The tests establish executable teaching examples, not scientific confirmation or guarantees of superiority. Compare models only under equivalent information and evaluation conditions.
