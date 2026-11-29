# LAB-37 | Security and tenant-scoped governance

**Prerequisites:** Linux, Python 3.12 and pinned dependencies (`python -m pip install -r requirements.txt`). Original synthetic or explicitly illustrative fixtures only. No external API credentials.

## Exercise
Use a trusted caller context to scope SQLite model records by tenant. Verify that a model ID in one tenant cannot be accessed through a different tenant context. Record both permitted and denied operations. This is a local authorisation model, not authentication or production multi-tenancy.

## Procedure
1. Read the corresponding chapter and document the input/output contract and assumptions.
2. Reproduce the reference component in a separate scratch implementation.
3. Run `python -m unittest discover -s tests -p test_lab37.py -v` from the repository root.
4. Explain the measured or observed outputs, reproduce failure cases, and extend one constraint without relaxing the reference checks.

Tests validate the teaching component only, not scientific confirmation, security certification or deployed agent capabilities.
