# PROJECT-07 | Predictive Agent Memory

## Brief
Train a relevance predictor on synthetic memory metadata with request-disjoint partitions. Filter deleted and non-consented items before ranking, use a per-request token budget and compare with recency-only retrieval under identical restrictions. Report utility, selected token counts and policy violations. This is a synthetic retrieval-policy instrument, not evidence about live memory safety.

## Reproducible delivery
- Linux, Python 3.12 and the pinned repository requirements. All observations are synthetic or fixed illustrative inputs; no external APIs or private data.
- Before implementation, define the task, permitted features, split policy, baseline, metrics, and resource budget. Keep held-out labels out of model fitting and policy selection.
- Implement the solution and document the architecture, assumptions, error handling and limitations. Do not copy the reference implementation before attempting the exercise.
- Run `python scripts/run_project.py 07` from the repository root to obtain a JSON receipt. Run `python -m unittest discover -s tests -p test_project07.py -v` for the acceptance checks. Inspect results rather than assuming improvement.
- Submit source, observed receipt, comparison with the declared baseline where applicable, one negative test, and a short limitations report. The reference implementation is a teaching baseline, not a completed scientific or production deployment.
