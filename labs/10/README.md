# LAB-10 — Gradient boosting

**Prerequisites:** Python 3.12 and `python -m pip install -r requirements.txt`. Data: original synthetic generator; no external dataset or API.

## Exercise
Compare scikit-learn gradient boosting, XGBoost and LightGBM on the same synthetic regression problem and identical held-out rows. Keep estimator count fixed; compare MAE. Investigate learning rate through a separate validation split, not the held-out test.

## Procedure
1. Implement or reproduce the reference functions in a separate scratch file.
2. Record the seed, split policy and algorithm parameters before execution.
3. Run `python -m unittest discover -s tests -p test_lab10.py -v` from the repository root.
4. Inspect the returned metrics and explain their units, scope and limitations. Repeat with development-only variations.

The tests establish executable teaching examples, not scientific confirmation or guarantees of superiority. Compare models only under equivalent information and evaluation conditions.
