# PROJECT-05 | Intelligent Agent Router

## Brief
Train per-route utility regressors using synthetic fully observed routing outcomes. Respect a hard request-specific cost cap and choose the feasible route with lowest predicted loss-plus-cost. Compare against a validation-selected fixed priority policy under identical caps. Preserve abstentions in the denominator. Extension: examine partial feedback and routing under distribution shift.

## Reproducible delivery
- Linux, Python 3.12 and the pinned repository requirements. All observations are synthetic or fixed illustrative inputs; no external APIs or private data.
- Before implementation, define the task, permitted features, split policy, baseline, metrics, and resource budget. Keep held-out labels out of model fitting and policy selection.
- Implement the solution and document the architecture, assumptions, error handling and limitations. Do not copy the reference implementation before attempting the exercise.
- Run `python scripts/run_project.py 05` from the repository root to obtain a JSON receipt. Run `python -m unittest discover -s tests -p test_project05.py -v` for the acceptance checks. Inspect results rather than assuming improvement.
- Submit source, observed receipt, comparison with the declared baseline where applicable, one negative test, and a short limitations report. The reference implementation is a teaching baseline, not a completed scientific or production deployment.
