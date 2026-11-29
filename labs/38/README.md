# LAB-38 | Predictive routing of models and skills

**Prerequisites:** Linux, Python 3.12 and pinned dependencies (`python -m pip install -r requirements.txt`). Original synthetic or explicitly illustrative fixtures only. No external API credentials.

## Exercise
Generate synthetic request features and measured-by-construction per-route loss and cost proxies. Train regressors to estimate route utility on training observations only. Choose the route with lowest predicted loss-plus-cost on new requests. Compare with a fixed route chosen on validation data. No live agent traces are used.

## Procedure
1. Read the corresponding chapter and document the input/output contract and assumptions.
2. Reproduce the reference component in a separate scratch implementation.
3. Run `python -m unittest discover -s tests -p test_lab38.py -v` from the repository root.
4. Explain the measured or observed outputs, reproduce failure cases, and extend one constraint without relaxing the reference checks.

Tests validate the teaching component only, not scientific confirmation, security certification or deployed agent capabilities.
