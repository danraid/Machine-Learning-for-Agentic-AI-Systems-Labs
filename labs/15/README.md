# LAB-15 — Reproducible experiments

**Prerequisites:** Python 3.12 and `python -m pip install -r requirements.txt`. Data: original synthetic generator; no external dataset or API.

## Exercise
Run a fixed estimator under five predefined dataset and split seeds. Preserve each assigned run and report mean and sample standard deviation; record deterministic data and split digests. Discuss why seeds on synthetic data do not establish population inference.

## Procedure
1. Implement or reproduce the reference functions in a separate scratch file.
2. Record the seed, split policy and algorithm parameters before execution.
3. Run `python -m unittest discover -s tests -p test_lab15.py -v` from the repository root.
4. Inspect the returned metrics and explain their units, scope and limitations. Repeat with development-only variations.

The tests establish executable teaching examples, not scientific confirmation or guarantees of superiority. Compare models only under equivalent information and evaluation conditions.
