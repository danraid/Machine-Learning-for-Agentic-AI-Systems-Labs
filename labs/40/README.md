# LAB-40 | Predictive context and memory management

**Prerequisites:** Linux, Python 3.12 and pinned dependencies (`python -m pip install -r requirements.txt`). Original synthetic or explicitly illustrative fixtures only. No external API credentials.

## Exercise
Train a relevance predictor on synthetic candidate-memory metadata and labels. For each unseen request select at most three equal-size candidates, comparing predicted relevance with recency-only selection. Use request-disjoint splits; no held-out labels enter the ranker. Discuss privacy, retention policies and why relevance cannot override deletion.

## Procedure
1. Read the corresponding chapter and document the input/output contract and assumptions.
2. Reproduce the reference component in a separate scratch implementation.
3. Run `python -m unittest discover -s tests -p test_lab40.py -v` from the repository root.
4. Explain the measured or observed outputs, reproduce failure cases, and extend one constraint without relaxing the reference checks.

Tests validate the teaching component only, not scientific confirmation, security certification or deployed agent capabilities.
