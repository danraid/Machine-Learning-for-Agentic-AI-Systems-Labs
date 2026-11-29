# LAB-02 — Linear algebra

**Prerequisites:** Python 3.12; prior chapters. **Data:** original synthetic fixtures only; no external dataset.

## Exercise
Implement dot products, matrix-vector multiplication and Euclidean norms. Verify shape mismatches. Explain why matrix dimensions constrain feature transforms. Extend to matrix multiplication and compare with NumPy.

## Run and assess
Implement the functions in a separate scratch file before reading the reference solution. Run from repository root: `python -m unittest discover -s tests -p test_lab02.py -v`.

Expected conceptual outcome: dot([1,2],[3,4]) = 11; matvec([[1,2],[3,4]],[2,1]) = [4,10].

## Reflection
Describe assumptions, edge cases, and how the instrument differs from a production library. Tests verify the reference implementation, not a scientific finding.
