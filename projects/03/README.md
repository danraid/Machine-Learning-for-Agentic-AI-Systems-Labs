# PROJECT-03 | Anomaly Detection

## Brief
Train an Isolation Forest on normal synthetic sensor readings. Set a score threshold using a clean calibration window and a declared 5% nominal alert rate; evaluate on a later mixed window with labels hidden from the detector. Report false-positive rate, recall and precision, not just accuracy. Extension: compare a robust z-score detector.

## Reproducible delivery
- Linux, Python 3.12 and the pinned repository requirements. All observations are synthetic or fixed illustrative inputs; no external APIs or private data.
- Before implementation, define the task, permitted features, split policy, baseline, metrics, and resource budget. Keep held-out labels out of model fitting and policy selection.
- Implement the solution and document the architecture, assumptions, error handling and limitations. Do not copy the reference implementation before attempting the exercise.
- Run `python scripts/run_project.py 03` from the repository root to obtain a JSON receipt. Run `python -m unittest discover -s tests -p test_project03.py -v` for the acceptance checks. Inspect results rather than assuming improvement.
- Submit source, observed receipt, comparison with the declared baseline where applicable, one negative test, and a short limitations report. The reference implementation is a teaching baseline, not a completed scientific or production deployment.
