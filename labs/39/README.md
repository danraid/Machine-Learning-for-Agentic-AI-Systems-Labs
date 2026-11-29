# LAB-39 | Predicting failures, costs and quality

**Prerequisites:** Linux, Python 3.12 and pinned dependencies (`python -m pip install -r requirements.txt`). Original synthetic or explicitly illustrative fixtures only. No external API credentials.

## Exercise
Fit a failure-probability classifier and two regressors for cost and quality proxies from independently generated synthetic traces. Evaluate on a separate test partition, reporting failure AUC and Brier score plus cost and quality MAE. Do not equate synthetic units with actual money or production quality.

## Procedure
1. Read the corresponding chapter and document the input/output contract and assumptions.
2. Reproduce the reference component in a separate scratch implementation.
3. Run `python -m unittest discover -s tests -p test_lab39.py -v` from the repository root.
4. Explain the measured or observed outputs, reproduce failure cases, and extend one constraint without relaxing the reference checks.

Tests validate the teaching component only, not scientific confirmation, security certification or deployed agent capabilities.
