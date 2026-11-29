# PROJECT-02 | Customer Churn

## Brief
Build an entirely synthetic subscription churn classification pipeline. Train on one partition, select a decision threshold on validation data using F1, then report test AUC, Brier score, precision, recall and confusion matrix. No customer data or protected attributes. Extension: examine calibration and asymmetric intervention costs without tuning on test.

## Reproducible delivery
- Linux, Python 3.12 and the pinned repository requirements. All observations are synthetic or fixed illustrative inputs; no external APIs or private data.
- Before implementation, define the task, permitted features, split policy, baseline, metrics, and resource budget. Keep held-out labels out of model fitting and policy selection.
- Implement the solution and document the architecture, assumptions, error handling and limitations. Do not copy the reference implementation before attempting the exercise.
- Run `python scripts/run_project.py 02` from the repository root to obtain a JSON receipt. Run `python -m unittest discover -s tests -p test_project02.py -v` for the acceptance checks. Inspect results rather than assuming improvement.
- Submit source, observed receipt, comparison with the declared baseline where applicable, one negative test, and a short limitations report. The reference implementation is a teaching baseline, not a completed scientific or production deployment.
