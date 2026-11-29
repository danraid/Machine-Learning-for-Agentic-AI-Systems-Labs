# LAB-36 | Drift detection and retraining

**Prerequisites:** Linux, Python 3.12 and pinned dependencies (`python -m pip install -r requirements.txt`). Original synthetic or explicitly illustrative fixtures only. No external API credentials.

## Exercise
Simulate feature drift and concept drift. Fit a baseline on a historical training window; monitor the new window using a prespecified standardised mean-shift threshold. After delayed labels become available, train a replacement on a separate recent training window, compare models on validation data, and evaluate the selected model once on a later test window. Feature drift alone does not establish a performance change.

## Procedure
1. Read the corresponding chapter and document the input/output contract and assumptions.
2. Reproduce the reference component in a separate scratch implementation.
3. Run `python -m unittest discover -s tests -p test_lab36.py -v` from the repository root.
4. Explain the measured or observed outputs, reproduce failure cases, and extend one constraint without relaxing the reference checks.

Tests validate the teaching component only, not scientific confirmation, security certification or deployed agent capabilities.
