# LAB-35 | Model serving and prediction APIs

**Prerequisites:** Linux, Python 3.12 and pinned dependencies (`python -m pip install -r requirements.txt`). Original synthetic or explicitly illustrative fixtures only. No external API credentials.

## Exercise
Expose a fixed illustrative linear predictor through a local HTTP JSON API. Exercise the real network round trip on loopback; reject unexpected fields, wrong routes, excessive body size and nonfinite inputs. Explain how authentication, deployment and rate limiting remain outside this lab.

## Procedure
1. Read the corresponding chapter and document the input/output contract and assumptions.
2. Reproduce the reference component in a separate scratch implementation.
3. Run `python -m unittest discover -s tests -p test_lab35.py -v` from the repository root.
4. Explain the measured or observed outputs, reproduce failure cases, and extend one constraint without relaxing the reference checks.

Tests validate the teaching component only, not scientific confirmation, security certification or deployed agent capabilities.
