# Laboratory delivery programme

M1 bounded terminal state: LAB-01 to LAB-08 contain instructions, executable solutions and independent tests. CI runs all implemented labs in chapter order and emits per-lab source/test hashes and observed logs. Planned entries remain planned. No model-generated arbitrary code is executed. Remaining LAB-09 to LAB-42 and PROJECT-01 to PROJECT-08 are subsequent implementation work; do not mark as complete on inventory alone. All examples use original synthetic data.

M2 terminal state: LAB-09 to LAB-19 implemented and independently executed, alongside LAB-01 to LAB-08. Dependencies are pinned; CI limits numerical library threads. Teaching results are not scientific benchmarks. No completion status without observed test evidence.

M3 terminal state: LAB-20 to LAB-31 have executable components and per-lab observed test results. Deterministic planners, dispatchers and explanation stubs are explicitly distinguished from live LLM agents. LAB-27 must exercise the actual official SDK stdio round-trip. No generated arbitrary code or paid model calls. All lab data are synthetic. CI validation remains authoritative; LAB-32 to LAB-42 and projects remain pending.

M4 terminal state: all 42 chapter-linked labs have instructions, executable solutions and observed independent test results. LAB-32 tests actual container settings and non-root read-only execution; LAB-33 runs two CPU processes; LAB-35 exercises real loopback HTTP. LAB-38 to LAB-41 use synthetic proxies, not empirical LLM architecture comparisons. LAB-42 runs constrained prompt-to-prediction end-to-end. GPU and hostile-code isolation remain outside the test scope. The eight integrative projects remain a separate milestone. CI evidence, not file existence, determines completion.
