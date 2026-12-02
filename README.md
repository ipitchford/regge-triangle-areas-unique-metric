# When triangle areas determine the metric of a four-dimensional Regge complex

Version 0.1.0-candidate. DOI [10.5281/zenodo.24748164](https://doi.org/10.5281/zenodo.24748164) (all versions: [10.5281/zenodo.24748163](https://doi.org/10.5281/zenodo.24748163)).
Author: Anonymous. Text CC0-1.0; code MIT. **Unrefereed research candidate.**

## What this is about

Physicists who model space-time as a mesh of flat building blocks use four-dimensional simplices, the 4D analogues of
triangles and tetrahedra. In Regge calculus the shape of the mesh is described by the lengths of all its edges. Some
approaches to quantum gravity (spin foams, area Regge calculus) use the areas of the triangular faces instead, because
quantum theory makes areas come in discrete steps. The question is whether the areas pin down the shape.

For one four-simplex the answer is no. Its ten triangle areas allow 64 (complex) sets of squared edge lengths
(Gaifullin, 2014), and Tuckey's example, reported by Barrett, Rocek and Williams (1999), gives two genuine Euclidean
shapes with the same areas. Asante and Brysiewicz (2024) computed the 64 solutions numerically and proposed matching
neighbouring blocks on their shared edges; for two regular blocks glued along a tetrahedron they found 176 matched
solutions.

This package shows that gluing removes the ambiguity for generic area data that come from some actual edge assignment:

- Two four-simplices that share even one edge have exactly two solutions, x and -x. The flip x -> -x turns a Euclidean
  metric into a negative-definite one, so it is not a second Euclidean shape.
- In general, if the maximal simplices (all of dimension at least four) are joined whenever they share an edge, and
  this graph has s components consisting of a single four-simplex and c other components, the number of solutions is
  64^s * 2^c.
- So on a complex whose maximal simplices (at least two) are all connected through shared edges, a Euclidean (or
  fixed-convention Lorentzian) geometry, when one exists for the given areas, is uniquely determined by them.
- Also: each edge is recovered as the root of a quadratic common factor (Corollary 5); an explicit formula for the
  four-to-two Pachner move (Section 7); and a second proof of Gaifullin's higher-dimensional theorem that needs only
  18 of the 20 areas of a five-simplex (Remark 4).

In one line: 64 shapes for one block; 2 for any two blocks sharing an edge (Table 1 of the paper).

**Idea of the proof.** Near the perfectly symmetric block (all squared edge lengths equal) all 64 solutions are known
exactly. Wiggle one edge that belongs to only one of two glued blocks: every wrong solution of that block then moves
on the shared edge (an exact rational computation, Table 2), while the other block does not move, so wrong pairings
separate. Algebraic geometry turns "near the symmetric block" into "almost everywhere".

**Limits.** "Generic" excludes a measure-zero set that contains physically used configurations: the symmetric
background used by Asante, Dittrich and Haggard for the four-to-two move is exceptional (176 solutions); the paper gives
an exactly glued Euclidean pair with two metrics; and Zhang found Lorentzian simplices that flex continuously with all
areas fixed. Matching becomes ill-conditioned near right-angle configurations. Neutral (2,2) signature is not fixed by
a sign convention. All triangle areas, interior ones included, are needed. The result concerns classical metric
configurations; it does not evaluate spin-foam amplitudes or count quantum states. Assurance is internal AI-assisted
review and computational checks only (see [REVIEW_SUMMARY.md](REVIEW_SUMMARY.md)); this is not peer review.

**Credit.** Gaifullin for the 64 solutions, the degree-two theorem in higher dimensions and the local-branch method;
Tuckey and Barrett-Rocek-Williams for the examples; Asante and Brysiewicz for the matching algorithm, the count 176 and
the numerical monodromy; Asante, Dittrich and Haggard for non-metricity and the Pachner background; Zhang for flexible
Lorentzian simplices.

## Contents

| Path | What it is |
|---|---|
| `manuscript.pdf`, `manuscript.tex` | The paper (11 pages) |
| `code/certificate.py` | Exact rational certificate (Python standard library): the 64 equi-area points, Table 2, the counts 176 and 1,072, the exceptional pair |
| `code/independent_derivative_check.py` | Independently written SymPy check of the first-order separation (Remark 3), the Pachner identity and the Remark 4 elimination |
| `code/homotopy_check.py` | Numerical parameter-homotopy check at 20 random cases (NumPy and mpmath, declared tolerances) |
| `results/` | Recorded outputs of the three runs below and the recording environment (`interpreter.txt`) |
| `tools/compare_outputs.py` | Output comparator used by the replay and CI |
| `refs.bib` | Bibliography |
| `AI_INDEX.md` | Machine-oriented claim map |
| `PRIOR_ART.md`, `RESEARCH_GATES.json` | Positioning against the literature read; research-gate record |
| `REVIEW_SUMMARY.md` | Public summary of the internal review |
| `REPLAY_RECEIPT.md`, `ENVIRONMENT.txt` | Replay record and environment |
| `MANIFEST.sha256` | SHA-256 of every file |

## Replay (about 2.5 minutes on one core)

From the package root, with Python 3.12 and `pip install -r requirements.txt` (numpy==2.3.5, mpmath==1.3.0,
sympy==1.14.0):

```sh
python3 -I -B -O code/certificate.py > results/certificate.txt
python3 -I -B -O code/independent_derivative_check.py > results/independent_derivative_check.txt
python3 -I -B -O code/homotopy_check.py --output results/homotopy.json > results/homotopy_check.txt
python3 -I -B tools/compare_outputs.py <recorded results dir> <fresh results dir>
```

Each script exits 0 only if all its checks pass; none uses `assert`, so they are valid under `python -O`.
`certificate.txt` and `independent_derivative_check.txt` come from exact arithmetic and must be byte-identical. The
homotopy check is numerical with declared tolerances (60-digit residual below 1e-40, equality below 1e-30, false-pair
gap above 1e-12, distinctness above 1e-6); its match counts must agree exactly, while its float diagnostics depend on
the platform in the last digits. The comparator therefore ignores the environment fields `"python"`, `"numpy"`,
`"mpmath"`, requires every `"max_residual"` to be below 1e-40, compares `"min_separation_left"`,
`"min_separation_right"` and `"min_false_gap"` with relative tolerance 1e-3, and compares everything else exactly.
The homotopy check supports the theorem at random points; it is not part of the proof.

## Cite

Anonymous (2026). *When triangle areas determine the metric of a four-dimensional Regge complex*, version
0.1.0-candidate. Zenodo. https://doi.org/10.5281/zenodo.24748164
