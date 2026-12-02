# Replay receipt (0.1.0-candidate)

Release replay by the Evidence Press publication agent, 2 December 2026, from a fresh copy of `code/` and
`requirements.txt` (the copy was the working directory), on macOS (Apple silicon), using
`uv run --no-project --python /opt/homebrew/bin/python3.12 --with numpy==2.3.5 --with mpmath==1.3.0 --with sympy==1.14.0
python -I -B -O ...`. The interpreter and package versions were printed by the same `uv run` selection in the same run
directory: CPython 3.12.11, numpy 2.3.5, mpmath 1.3.0, sympy 1.14.0.

| Run | Command | Result |
|---|---|---|
| 1 | `code/certificate.py` | exit 0, "certificate: ALL CHECKS PASSED"; output byte-identical to `results/certificate.txt` |
| 2 | `code/independent_derivative_check.py` | exit 0, "ALL CHECKS PASSED"; 1072 equal values and 2 first-order survivors for 2, 3 and 4 shared vertices; byte-identical |
| 3 | `code/homotopy_check.py --output results/homotopy.json` | exit 0, "homotopy_check: ALL CHECKS PASSED", 20 cases, failures []; both outputs byte-identical on this platform |

All three outputs also compare equal under `tools/compare_outputs.py` (policy below).

Negative controls (`tools/negative_controls.py`, run locally under the same interpreter and in CI): the comparator
rejects (a) a per-shared-edge match count in `homotopy.json` changed from 2 to 3, (b) "1,072 pairs agree on one
designated edge" changed to 1,073 in `certificate.txt`, (c) "2 with equal first derivatives" changed to 3 in
`independent_derivative_check.txt`, (d) a `min_false_gap` doubled, which exceeds the relative tolerance 1e-3, and
(e) a `max_residual` raised to 1e-39, above the threshold 1e-40. It accepts a copy in which only the environment fields
were changed and the separation and gap diagnostics moved by a relative 1e-5. `code/certificate.py` with the expected
count 1072 replaced by 1073 exits 1 under `python -O` ("certificate: FAILED").

Comparison policy: `certificate.txt` and `independent_derivative_check.txt` byte-identical; in `homotopy.json` and
`homotopy_check.txt` the environment fields `"python"`, `"numpy"`, `"mpmath"` are ignored, every `"max_residual"` must be
below 1e-40, `"min_separation_left"`, `"min_separation_right"` and `"min_false_gap"` are compared with relative
tolerance 1e-3, and everything else exactly. The homotopy diagnostics come from floating-point path tracking, so their
last digits may differ on another platform (for example Linux CI); the match counts may not. Continuous integration
(`.github/workflows/replay.yml`) reruns all three commands under `python -O` on Linux with Python 3.12 and the pinned
packages, compares under this policy, and repeats the negative controls.

Changes after the approved candidate: only the title-page date line of `manuscript.tex`, which now carries the DOI.
The PDF was rebuilt in a new empty directory with pdflatex three times under `-halt-on-error` (exit 0 on every pass; no
errors, no undefined references, no overfull boxes; 11 pages as before); its text differs from the approved PDF only by
the DOI line. The code and every file in `results/` are byte-identical to the approved candidate.
