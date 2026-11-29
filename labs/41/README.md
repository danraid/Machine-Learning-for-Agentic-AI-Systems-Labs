# LAB-41 | Benchmarking predictive agentic architectures

**Prerequisites:** Linux, Python 3.12 and pinned dependencies (`python -m pip install -r requirements.txt`). Original synthetic or explicitly illustrative fixtures only. No external API credentials.

## Exercise
Compare two deterministic orchestration strategies over matched synthetic requests. Each receives identical observable features and a fixed maximum number of model fits. Record task failures, held-out errors, fit counts, and workflow steps. These strategies are engineering proxies, not evidence about real LLM-only or multi-agent systems.

## Procedure
1. Read the corresponding chapter and document the input/output contract and assumptions.
2. Reproduce the reference component in a separate scratch implementation.
3. Run `python -m unittest discover -s tests -p test_lab41.py -v` from the repository root.
4. Explain the measured or observed outputs, reproduce failure cases, and extend one constraint without relaxing the reference checks.

Tests validate the teaching component only, not scientific confirmation, security certification or deployed agent capabilities.
