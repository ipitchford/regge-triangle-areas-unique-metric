# Review summary (0.1.0-candidate)

Public, self-contained summary of the internal checking. It is internal AI-assisted review, not external peer review,
independent reproduction or formal verification.

## What was done

1. A Claude review panel in five roles (editor, methodology, domain, perspective and devil's advocate) read the first
   version. One agent wrote all five reports as a combined panel, so the roles are less independent than five separate
   reviewers. The reviewers recomputed the first-order table exactly (including the imaginary cycle points), rebuilt
   the 64 equi-area points from Gaifullin's description, reproduced the nonsingularity of the differential at all 64,
   and recounted the 176 tetrahedral and 1,072 one-edge matches. No mathematical error was found.
2. An AI-assisted adversarial review of the first version by Codex (model gpt-6-astra) searched for counterexamples and
   checked the proof independently: it recomputed the first-order table, checked all non-sign branch and apex choices,
   and confirmed the Chevalley step, the count, the transfer to area space, the Pachner formula, the tolerance estimate
   and the exceptional pair. It found no counterexample to the main theorem and raised wording and rigour points (listed
   below).
3. The scripts of the first version were replayed from a clean copy.
4. One revision round addressed all points and added the extension to complexes with maximal simplices of any
   dimension at least four (Theorem 1 as now stated), the numerical homotopy check, Remark 4 and the stability and
   exceptional-data section.
5. A re-review and a proof audit of all new and rewritten proofs (Claude), and a second Codex (gpt-6-astra) audit of
   the revised proofs, found no correctness issue; their minor items were applied. The factorisation
   det DH = 49152 q^2 (q - 2) was re-derived with SymPy.
6. Claim-to-output binding: every number in the paper was checked against the recorded outputs, and the descriptions
   of the scripts in Section 10 were checked against the code.

## Objections and how they were handled

| Objection | Disposition |
|---|---|
| "Connected triangulation" omitted edge-connectivity: two simplices sharing only a vertex have 64^2 solutions | Statements now require maximal simplices connected through shared edges (graph G_K); degree 64^s 2^c |
| "At a regular compatible point only two agreements" is false as worded: the equi-area point is regular with 1,072 | Now "generic compatible point", with the equi-area count stated in Section 6 |
| The first scripts relied on assert and passed under python -O with a corrupted table | Rewritten with explicit checks; a negative control exits 1 under -O |
| Quantifier in the separation lemma | "For each alternative branch, a suitable private edge"; the introduction shows that no single private edge works for all branches |
| Uniqueness depends on the existence of a geometry in the prescribed signature sector | Stated as conditional in the abstract, introduction and Section 9; neutral (2,2) signature excluded |
| Matching near ordinary geometries | Section 8: the ramification wall (Tuckey's right-angle configuration lies on it), where matching is ill-conditioned; numerical gaps reported |
| The background of the four-to-two Pachner move used in the literature | Shown to be the equi-area configuration, which is exceptional (176 solutions) |
| Gcd corollary needed a specialisation argument and a named coefficient field | Divisor argument over the function field of the compatible area variety |
| Explanation of the small real gaps in the homotopy check was too categorical | Rewritten as near-coincidences of branch values; the experiment does not isolate a single cause |
| Positioning and attribution | Method attributed to Gaifullin; new ingredient named; Tuckey, Barrett-Rocek-Williams, Asante-Brysiewicz, Asante-Dittrich-Haggard, Asante-Brysiewicz-Hatzel, Zhang and Gortler-Healy-Thurston cited at the statements used |

## Remaining limitations

- Generic data only: the exceptional set has measure zero but contains symmetric and quantised configurations of
  physical interest; its structure, and a test on quantised spin labels, were not attempted.
- Matching is ill-conditioned near the ramification locus, which contains right-angle Euclidean configurations.
- All triangle areas, including interior ones, are needed; reconstruction from boundary areas alone is not addressed.
- The result concerns classical metric configurations; it does not evaluate spin-foam amplitudes or count quantum
  states.
- The homotopy check is numerical evidence at 20 random cases with declared tolerances; the proof does not depend on it.
- The literature check covered the cited works and the citing works found on 2 December 2026; no wider search was run.
