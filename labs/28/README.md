# LAB-28 | Data and feature engineering agents

**Prerequisites:** Python 3.12; install the pinned dependencies with `python -m pip install -r requirements.txt`. Original synthetic or explicitly illustrative fixtures only. No external API credentials.

## Exercise
Build a deterministic feature-preparation component using a fitted imputer and scaler. Fit only on training rows. Verify that transforming a shifted held-out set does not modify fitted statistics. Treat this as a tool callable by a specialist agent, not a live LLM agent.

## Procedure
1. Read the chapter and reconstruct the reference component in a separate scratch file.
2. Record the input schema, resource budget and assumptions.
3. Run `python -m unittest discover -s tests -p test_lab28.py -v` from the repository root.
4. Explain the outcome, identify failure cases, and extend one constraint while preserving the original test.

The tests validate the teaching component only. They are not scientific confirmation, production security certification or proof of a real LLM agent's capabilities.
