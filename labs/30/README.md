# LAB-30 | Independent validation component

**Prerequisites:** Python 3.12; install the pinned dependencies with `python -m pip install -r requirements.txt`. Original synthetic or explicitly illustrative fixtures only. No external API credentials.

## Exercise
Separate model training from a validator that owns held-out labels. Use immutable evaluation receipts and compare against a training-only baseline. Enforce row identity and prediction length. This is an independent functional component, not evidence of independence between deployed agents.

## Procedure
1. Read the chapter and reconstruct the reference component in a separate scratch file.
2. Record the input schema, resource budget and assumptions.
3. Run `python -m unittest discover -s tests -p test_lab30.py -v` from the repository root.
4. Explain the outcome, identify failure cases, and extend one constraint while preserving the original test.

The tests validate the teaching component only. They are not scientific confirmation, production security certification or proof of a real LLM agent's capabilities.
