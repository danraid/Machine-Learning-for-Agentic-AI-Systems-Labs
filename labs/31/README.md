# LAB-31 | Reusable predictive capabilities

**Prerequisites:** Python 3.12; install the pinned dependencies with `python -m pip install -r requirements.txt`. Original synthetic or explicitly illustrative fixtures only. No external API credentials.

## Exercise
Train a numerical model, serialise only its numeric parameters, register an immutable content-addressed capability and call it with new inputs. Reject unrecognised versions and invalid inputs. Avoid unsafe model deserialisation and distinguish this in-memory example from a durable registry.

## Procedure
1. Read the chapter and reconstruct the reference component in a separate scratch file.
2. Record the input schema, resource budget and assumptions.
3. Run `python -m unittest discover -s tests -p test_lab31.py -v` from the repository root.
4. Explain the outcome, identify failure cases, and extend one constraint while preserving the original test.

The tests validate the teaching component only. They are not scientific confirmation, production security certification or proof of a real LLM agent's capabilities.
