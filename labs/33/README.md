# LAB-33 | Distributed training and CPU infrastructure

**Prerequisites:** Linux, Python 3.12 and pinned dependencies (`python -m pip install -r requirements.txt`). Original synthetic or explicitly illustrative fixtures only. No external API credentials.

## Exercise
Fit ordinary least squares from sufficient statistics calculated by two or more actual CPU worker processes. Compare with a serial reduction. Explain the assumptions, numerical stability limitations and communication cost. GPU execution is an extension requiring appropriate hardware, not part of this test.

## Procedure
1. Read the corresponding chapter and document the input/output contract and assumptions.
2. Reproduce the reference component in a separate scratch implementation.
3. Run `python -m unittest discover -s tests -p test_lab33.py -v` from the repository root.
4. Explain the measured or observed outputs, reproduce failure cases, and extend one constraint without relaxing the reference checks.

Tests validate the teaching component only, not scientific confirmation, security certification or deployed agent capabilities.
