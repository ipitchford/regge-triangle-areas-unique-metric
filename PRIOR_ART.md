# Prior art and positioning (0.1.0-candidate)

Priority statements here are limited to the literature listed below. This file records what was read and how the
results relate to it; it is not a claim of historical priority.

## What was read

- Gaifullin, *Volume of a simplex as a multivalued algebraic function of the areas of its two-faces*, AMS Translations
  Series 2, vol. 234 (2014) 201-221, doi:10.1090/trans2/234/10. Sections 1-2 of arXiv 1310.3417v1 read in full (the
  64 solutions for one four-simplex, the degree-two theorem in dimension at least five, the equi-area fibre and the
  local-branch method); Sections 3-9 on integrality skimmed and not used. Theorem numbers in the paper follow the arXiv
  version.
- Asante and Brysiewicz, *Solving the area-length systems in discrete gravity using homotopy continuation*, Class.
  Quantum Grav. 41 (2024) 185006, doi:10.1088/1361-6382/ad6dcc (read in full): numerical computation of the 64
  solutions, numerical monodromy group, the matching algorithm and the 176 matched solutions for two regular simplices.
- Asante, Dittrich and Haggard, Class. Quantum Grav. 35 (2018) 135009, doi:10.1088/1361-6382/aac588 (read in full,
  Section IV.B in detail): non-metric area configurations and the four-to-two Pachner move background.
- Barrett, Rocek and Williams, Class. Quantum Grav. 16 (1999) 1373-1376, doi:10.1088/0264-9381/16/4/025 (read in full):
  Tuckey's example and the tetrahedron-sharing mismatch example.
- Read for the cited statements: Asante, Dittrich and Haggard, Phys. Rev. Lett. 125 (2020) 231301
  (doi:10.1103/PhysRevLett.125.231301); Asante, Brysiewicz and Hatzel, Acta Univ. Sapientiae Math. 17 (2025) 6
  (doi:10.1007/s44426-025-00006-y); Gortler, Healy and Thurston, Amer. J. Math. 132 (2010) 897-939
  (doi:10.1353/ajm.0.0132); Zhang, arXiv 2307.15817v3 (introduction, Theorems 1.2-1.5 and the proof of Theorem 1.2).
- Citing works checked on 2 December 2026 (Semantic Scholar citations of Asante-Brysiewicz 2024 and of Gaifullin, and
  an arXiv and web search): Barnhart, Brysiewicz, Burr and Yahl (arXiv 2609.23238) and Brysiewicz and Kim (arXiv
  2602.23505) on monodromy algorithms; Dittrich (arXiv 2610.15838) on area-metric gravity. None settles or overlaps the
  result.

## Closest work and what is new here

| Result | Closest earlier work | Relation |
|---|---|---|
| Generic degree 64^s 2^c of the area map of a complex; two simplices sharing one edge leave only the global sign (Theorem 1) | Gaifullin (64 for one simplex; degree 2 in dimension at least five); Asante-Brysiewicz (matching, 176 at the regular pair, remark on arbitrary data) | Not found in the works read |
| Separation lemma: a private edge moves every wrong branch on the shared edge (Lemma 2, Table 2) | Gaifullin's equi-area fibre and local branches | New ingredient, built on Gaifullin's method |
| Quadratic gcd reconstruction of each edge (Corollary 5) | Asante-Brysiewicz matching algorithm | Shows the algorithm returns exactly one sign pair on generic compatible data |
| Degree two in dimension five from 18 of 20 areas (Remark 4) | Gaifullin's degree-two theorem | Second proof of a known theorem, with fewer areas |
| Explicit formula for the four-to-two Pachner move (Section 7) | Asante-Dittrich-Haggard Section IV.B | Not found in the works read; their background shown to be exceptional |
| Exactly glued Euclidean pair with two metrics (Section 8) | Tuckey's one-simplex example (Barrett-Rocek-Williams) | Places Tuckey-type ambiguity inside a glued pair |

## Method

The local-branch analysis at the equi-area fibre is Gaifullin's. The new step is the first-order separation through a
single shared edge, computed exactly for each branch type, combined with a Chevalley-type argument that transfers the
statement from a neighbourhood of the symmetric simplex to a Zariski open set. Generic global rigidity of bar
frameworks (Gortler-Healy-Thurston) is an analogy, not an ingredient.
