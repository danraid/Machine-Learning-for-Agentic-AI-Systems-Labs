# LAB-19 — Leakage, bias and generalisation

**Prerequisites:** Python 3.12 and `python -m pip install -r requirements.txt`. Data: original synthetic generator; no external dataset or API.

## Exercise
Use a synthetic binary task with a group variable. Compare a clean model against an explicitly invalid feature that copies the target, then evaluate the clean model by group. The leaked comparator is an intentionally invalid diagnostic, never a valid baseline. Discuss sample sizes, distribution shift and fairness limitations.

## Procedure
1. Implement or reproduce the reference functions in a separate scratch file.
2. Record the seed, split policy and algorithm parameters before execution.
3. Run `python -m unittest discover -s tests -p test_lab19.py -v` from the repository root.
4. Inspect the returned metrics and explain their units, scope and limitations. Repeat with development-only variations.

The tests establish executable teaching examples, not scientific confirmation or guarantees of superiority. Compare models only under equivalent information and evaluation conditions.
