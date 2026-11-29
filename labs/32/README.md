# LAB-32 | Containerisation and computational isolation

**Prerequisites:** Linux, Python 3.12 and pinned dependencies (`python -m pip install -r requirements.txt`). Docker is required; run `docker build -t agentic-ml-lab32:ci labs/32` before testing. Original synthetic or explicitly illustrative fixtures only. No external API credentials.

## Exercise
Build and run the fixed synthetic numeric worker in a container. Inspect the actual configuration before execution: non-root user, read-only filesystem, no network, dropped capabilities, no-new-privileges, CPU, memory and process bounds. Explain why this local demonstration is not a security certification.

## Procedure
1. Read the corresponding chapter and document the input/output contract and assumptions.
2. Reproduce the reference component in a separate scratch implementation.
3. Run `python -m unittest discover -s tests -p test_lab32.py -v` from the repository root.
4. Explain the measured or observed outputs, reproduce failure cases, and extend one constraint without relaxing the reference checks.

Tests validate the teaching component only, not scientific confirmation, security certification or deployed agent capabilities.
