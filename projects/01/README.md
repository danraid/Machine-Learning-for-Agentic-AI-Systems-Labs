# PROJECT-01 | Sales Forecasting

## Brief
Design a rolling one-step demand forecast for a synthetic retail series with weekly seasonality, trend and a known-in-advance promotion flag. Compare a trained model against seasonal naive; use only past observations to construct lags. Evaluate the chronological test suffix once. Deliver a demand forecast receipt and analyse errors by promotion status. Extension: compare rolling-origin model selection and interval coverage.

## Reproducible delivery
- Linux, Python 3.12 and the pinned repository requirements. All observations are synthetic or fixed illustrative inputs; no external APIs or private data.
- Before implementation, define the task, permitted features, split policy, baseline, metrics, and resource budget. Keep held-out labels out of model fitting and policy selection.
- Implement the solution and document the architecture, assumptions, error handling and limitations. Do not copy the reference implementation before attempting the exercise.
- Run `python scripts/run_project.py 01` from the repository root to obtain a JSON receipt. Run `python -m unittest discover -s tests -p test_project01.py -v` for the acceptance checks. Inspect results rather than assuming improvement.
- Submit source, observed receipt, comparison with the declared baseline where applicable, one negative test, and a short limitations report. The reference implementation is a teaching baseline, not a completed scientific or production deployment.
