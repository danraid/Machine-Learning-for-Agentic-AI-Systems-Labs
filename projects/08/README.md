# PROJECT-08 | Prompt-to-Prediction Platform

## Brief
Integrate the controlled-language planner and numerical execution from LAB-42 with a durable SQLite-backed model registry. Serve predictions through a real loopback HTTP endpoint and verify them after restarting the registry. The exact plan fingerprint is required by the local CLI before training; it is not an authentication credential. Reject changed prompts, unknown models and corrupted receipts. This is a trusted local capstone, not unrestricted LLM interpretation or a production service. Extension: connect a validated LLM proposal adapter and a sandboxed worker.

## Reproducible delivery
- Linux, Python 3.12 and the pinned repository requirements. All observations are synthetic or fixed illustrative inputs; no external APIs or private data.
- Before implementation, define the task, permitted features, split policy, baseline, metrics, and resource budget. Keep held-out labels out of model fitting and policy selection.
- Implement the solution and document the architecture, assumptions, error handling and limitations. Do not copy the reference implementation before attempting the exercise.
- Run `python scripts/run_project.py 08` from the repository root to obtain a JSON receipt. Run `python -m unittest discover -s tests -p test_project08.py -v` for the acceptance checks. Inspect results rather than assuming improvement.
- Submit source, observed receipt, comparison with the declared baseline where applicable, one negative test, and a short limitations report. The reference implementation is a teaching baseline, not a completed scientific or production deployment.
