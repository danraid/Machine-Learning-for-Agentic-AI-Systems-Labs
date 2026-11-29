# PROJECT-04 | Agentic AutoML

## Brief
Implement a deterministic, bounded experiment orchestrator. Compare Ridge, polynomial Ridge, Random Forest and gradient boosting using a fixed validation partition and an explicit candidate budget. Record every attempted candidate and its outcome, select by validation MAE, then evaluate the selected model and fixed Ridge comparator on a shared test partition. This is a bounded orchestration proxy, not a live LLM or general AutoML benchmark. Extension: enforce wall-time budgets and separate experiment receipts.

## Reproducible delivery
- Linux, Python 3.12 and the pinned repository requirements. All observations are synthetic or fixed illustrative inputs; no external APIs or private data.
- Before implementation, define the task, permitted features, split policy, baseline, metrics, and resource budget. Keep held-out labels out of model fitting and policy selection.
- Implement the solution and document the architecture, assumptions, error handling and limitations. Do not copy the reference implementation before attempting the exercise.
- Run `python scripts/run_project.py 04` from the repository root to obtain a JSON receipt. Run `python -m unittest discover -s tests -p test_project04.py -v` for the acceptance checks. Inspect results rather than assuming improvement.
- Submit source, observed receipt, comparison with the declared baseline where applicable, one negative test, and a short limitations report. The reference implementation is a teaching baseline, not a completed scientific or production deployment.
