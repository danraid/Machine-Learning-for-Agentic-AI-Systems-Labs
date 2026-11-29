# LAB-25 | Control plane and data plane

**Prerequisites:** Python 3.12; install the pinned dependencies with `python -m pip install -r requirements.txt`. Original synthetic or explicitly illustrative fixtures only. No external API credentials.

## Exercise
Separate validation of an ML job from numerical execution. The control plane accepts only a registered synthetic dataset and a restricted task; the data plane performs actual training and held-out evaluation. Test invalid requests before worker invocation.

## Procedure
1. Read the chapter and reconstruct the reference component in a separate scratch file.
2. Record the input schema, resource budget and assumptions.
3. Run `python -m unittest discover -s tests -p test_lab25.py -v` from the repository root.
4. Explain the outcome, identify failure cases, and extend one constraint while preserving the original test.

The tests validate the teaching component only. They are not scientific confirmation, production security certification or proof of a real LLM agent's capabilities.
