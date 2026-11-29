# PROJECT-06 | Agent Failure Predictor

## Brief
Estimate failure risk from synthetic pre-execution signals, selecting an alert threshold by a declared asymmetric validation cost. Report test AUC, Brier score, false negatives, false positives and alert cost. Compare against an always-no-alert baseline. No real operational traces or sensitive data. Extension: quantify calibration under temporal shift.

## Reproducible delivery
- Linux, Python 3.12 and the pinned repository requirements. All observations are synthetic or fixed illustrative inputs; no external APIs or private data.
- Before implementation, define the task, permitted features, split policy, baseline, metrics, and resource budget. Keep held-out labels out of model fitting and policy selection.
- Implement the solution and document the architecture, assumptions, error handling and limitations. Do not copy the reference implementation before attempting the exercise.
- Run `python scripts/run_project.py 06` from the repository root to obtain a JSON receipt. Run `python -m unittest discover -s tests -p test_project06.py -v` for the acceptance checks. Inspect results rather than assuming improvement.
- Submit source, observed receipt, comparison with the declared baseline where applicable, one negative test, and a short limitations report. The reference implementation is a teaching baseline, not a completed scientific or production deployment.
