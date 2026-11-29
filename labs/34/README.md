# LAB-34 | Experiment tracking and model registry

**Prerequisites:** Linux, Python 3.12 and pinned dependencies (`python -m pip install -r requirements.txt`). Original synthetic or explicitly illustrative fixtures only. No external API credentials.

## Exercise
Use SQLite to persist immutable model receipts, including training configuration, metrics, parameters and a digest. Reopen the database and verify the receipt. Deliberately tamper with a stored body and reject it. A checksum is not a signature against a database administrator.

## Procedure
1. Read the corresponding chapter and document the input/output contract and assumptions.
2. Reproduce the reference component in a separate scratch implementation.
3. Run `python -m unittest discover -s tests -p test_lab34.py -v` from the repository root.
4. Explain the measured or observed outputs, reproduce failure cases, and extend one constraint without relaxing the reference checks.

Tests validate the teaching component only, not scientific confirmation, security certification or deployed agent capabilities.
