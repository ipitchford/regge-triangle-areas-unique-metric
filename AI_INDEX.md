# AI index: When triangle areas determine the metric of a four-dimensional Regge complex (v0.1.0-candidate)

Machine-oriented map of claims, evidence and limits. Human readers should start with [README.md](README.md) ("What
this is about") and the paper [manuscript.pdf](manuscript.pdf) (source [manuscript.tex](manuscript.tex); Section 1
states the problem, what was known, what is new and a roadmap; Section 9 interprets the result for discrete gravity and
states its limits; Section 10 describes the computations; the AI-use statement is at the end).
DOI 10.5281/zenodo.24748164 (concept 10.5281/zenodo.24748163).
Status: unrefereed candidate; internal AI-assisted review (Claude panel; Codex gpt-6-astra adversarial review and proof
audit), exact certificates and a numerical homotopy check only.

## Notation

K is a finite abstract simplicial complex whose maximal simplices all have dimension at least four; E and F are its
edges and triangles; x_e is the signed squared length of edge e (complex coordinates on C^E). For a triangle with edge
values a, b, c, H_t = 2(ab+bc+ca) - a^2 - b^2 - c^2 (16 times the squared area; Gaifullin's S is H/16). The area map is
H_K = (H_t) : C^E -> C^F. "Generic compatible data": every point of a nonempty Zariski open subset of the closure of the
image that lies in the image. G_K joins two maximal simplices when they share an edge; s = number of components of G_K
consisting of a single four-simplex, c = number of other components. The equi-area point is all x_e = 1, H = (3,...,3).

## Claims and where they are proved

| ID | Claim | Location | Status / evidence |
|---|---|---|---|
| T1 | Generic degree of H_K is 64^s 2^c; the fibre consists of independent choices of one of 64 local solutions per isolated four-simplex and of x or -x per other component | Theorem 1, Section 4 | written proof (uses Gaifullin's Lemmas 2.2, 2.5 and Theorems 1.2, 2.1) |
| T1-pair | If maximal simplices L, R share an edge e, then for generic compatible data the only pairs of area-preserving assignments on L and R agreeing on e are (x_L, x_R) and (-x_L, -x_R) | Theorem 1, Section 4 | written proof; numerical support at 15 cases, results/homotopy_check.txt |
| UNIQ | On a complex with at least two maximal simplices, all connected through shared edges, generic compatible area data from a Euclidean (or fixed-convention Lorentzian) assignment determine it uniquely | Theorem 1 with the signature remark, Sections 2 and 9 | written argument; conditional on existence of a geometry in the sector; neutral (2,2) excluded |
| L2 | Separation lemma: for every equi-area point u other than +-1 there is an apex edge a with d[f_u]_b/dx_a(1) nonzero for every base edge b | Lemma 2, Section 3, Table 2 | written proof; exact rational certificate, results/certificate.txt |
| TAB2 | First-order responses (6,1,1,1,1,-2)/9; (-2,1,1,1,1,-2)/9; (6,1,1,1,1,6)/9; (3,2,-1,-1,2,-1)/9; (-2,-3,-3,-7,-3,-2)/25; orbit sizes 12, 8, 6, 24, 12; with +-1 they exhaust the 64 points | Table 2 | results/certificate.txt |
| FIB | 64 distinct equi-area points (52 real, 12 imaginary), H = (3,...,3), DH nonsingular at all 64 | Section 3 | results/certificate.txt |
| R3 | Computational second proof of the pair statement: of 4,096 pairs, 1,072 agree on one designated edge at the equi-area point and exactly two survive at first order, for 2, 3 and 4 shared vertices | Remark 3 | results/independent_derivative_check.txt (SymPy, written independently) |
| R4 | In dimension five, 18 of the 20 triangle areas determine all squared edge lengths up to sign; 17 do not (second root 2(x_4i + x_5i) - x_45) | Remark 4, Section 5 | written proof; elimination identity in results/independent_derivative_check.txt |
| C5 | gcd(P_{L,e}(T), P_{R,e}(T)) = T^2 - x_e^2 over the function field of the compatible area variety of L u R | Corollary 5, Section 6 | written proof |
| PACH | Four-to-two Pachner move: h_i + (a_i - b_i)^2 = -q^2 + 2 S_i q, and q = (h_i - h_j + (a_i - b_i)^2 - (a_j - b_j)^2) / (2(S_i - S_j)) for S_i != S_j; the symmetric background is the equi-area point (176 solutions) | Section 7, equation (4) | written derivation; identity in results/independent_derivative_check.txt; 176 in results/certificate.txt |
| TOL | Pointwise matching tolerance for a pair of four-simplices: 4 Lambda eta < delta_e suffices | Section 8 | written argument; local, degenerates near the ramification locus |
| WALL | For squared lengths (1,...,1,q), det DH = 49152 q^2 (q - 2); the wall q = 2 is a nondegenerate right-angle configuration | Section 8 | SymPy factorisation by the lead; hand check of the column |
| EXC | Exceptional glued pair: q = 3/2 and q = 5/2 give the same areas (H = 15/4 on the three triangles at edge 04, 3 elsewhere); both Gram matrices positive definite | Section 8 | results/certificate.txt (leading minors 1, 3/4, 1/2, 21/64 and 1, 3/4, 1/2, 5/64) |
| HOM | 20 homotopy cases (3 complex and 2 real seeds; overlap a vertex, an edge, a triangle, a tetrahedron): 64 distinct endpoints per simplex, residual below 2e-59; in the 15 cases with a shared edge exactly two matches on every shared edge, both the sign pair | Section 10 | results/homotopy.json, results/homotopy_check.txt (numerical, declared tolerances; not part of the proof) |

## Limits

- Generic data only; the exceptional set contains the symmetric Pachner background (176 solutions), the exact
  Euclidean pair of Section 8 and Zhang's continuously flexible Lorentzian simplices.
- Matching is ill-conditioned near the ramification locus, which contains right-angle configurations.
- All triangle areas are required, interior ones included. Neutral (2,2) signature is not fixed by a sign convention.
- Classical metric configurations only; no statement about spin-foam amplitudes or quantum state counts.
- Assurance: Claude review panel (one agent, five roles), Codex gpt-6-astra adversarial review and audit of the
  revised proofs (AI-assisted), clean replays. Not peer review, independent reproduction or formal verification.

## Replay

See [README.md](README.md#replay-about-25-minutes-on-one-core). Exit 0 for all three runs; outputs compared by
[tools/compare_outputs.py](tools/compare_outputs.py) (exact outputs byte-identical; homotopy diagnostics with declared
tolerances; all match counts exact). Negative controls: [tools/negative_controls.py](tools/negative_controls.py).
Details: [REPLAY_RECEIPT.md](REPLAY_RECEIPT.md), [ENVIRONMENT.txt](ENVIRONMENT.txt).

## Credits

Gaifullin for the 64 solutions, the degree-two theorem and the local-branch method; Tuckey and Barrett-Rocek-Williams
for the examples; Asante and Brysiewicz for the matching algorithm, the count 176 and the numerical monodromy; Asante,
Dittrich and Haggard for non-metricity and the Pachner background; Zhang for flexible Lorentzian simplices. Full list:
[refs.bib](refs.bib), [PRIOR_ART.md](PRIOR_ART.md); review: [REVIEW_SUMMARY.md](REVIEW_SUMMARY.md).
