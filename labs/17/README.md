# LAB-17 — Hyperparameter optimisation

**Prerequisites:** Python 3.12 and `python -m pip install -r requirements.txt`. Data: original synthetic generator; no external dataset or API.

## Exercise
Build a small reproducible AutoML-style candidate search over regularisation values and a tree model, with shared development folds and an untouched test split. Explain why the best CV score is optimistic when used for selection. Extend the candidate space without tuning against test.

## Procedure
1. Implement or reproduce the reference functions in a separate scratch file.
2. Record the seed, split policy and algorithm parameters before execution.
3. Run `python -m unittest discover -s tests -p test_lab17.py -v` from the repository root.
4. Inspect the returned metrics and explain their units, scope and limitations. Repeat with development-only variations.

The tests establish executable teaching examples, not scientific confirmation or guarantees of superiority. Compare models only under equivalent information and evaluation conditions.
