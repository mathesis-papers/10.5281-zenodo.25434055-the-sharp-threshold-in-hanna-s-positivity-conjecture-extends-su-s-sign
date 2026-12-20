# The sharp threshold in Hanna's positivity conjecture extends Su's sign analysis

**Authors:** Haobo Ma, Wenlin Zhang

Extending Su’s analysis of a related series (23 November 2026, Proposition 10), we correct the threshold in Hanna’s conjecture (OEIS A281186, revision 10, Comments) by comparing two real endpoints. All coefficients are nonnegative exactly for t ≥ τ, where τ is the unique solution of exp(τ−1) = 2τ above 1. The same threshold holds for every positive real power of the solution. At the proposed endpoint 8/3, the first negative coefficient occurs in degree 720.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25434056](https://doi.org/10.5281/zenodo.25434056)
- Concept DOI: [https://doi.org/10.5281/zenodo.25434055](https://doi.org/10.5281/zenodo.25434055)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [hanna-a281186-real-exponent-refutation](https://mathesis-omega-research.apps.chrono-ai.fun/papers/hanna-a281186-real-exponent-refutation?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). The sharp threshold in Hanna's positivity conjecture extends Su's sign analysis. Mathesis, version 2. https://doi.org/10.5281/zenodo.25434056

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/3edfd529a05b4ce8bd3ac066904fe2c56ad0035c/D5/S1/Recurrence/Algebraic/HannaRealExponentPositivityRefutation.lean) | No public receipt |
| Proposition (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/3edfd529a05b4ce8bd3ac066904fe2c56ad0035c/D5/S1/Recurrence/Algebraic/HannaRealExponentPositivityRefutation.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/3edfd529a05b4ce8bd3ac066904fe2c56ad0035c/D5/S1/Recurrence/Algebraic/HannaRealExponentPositivityRefutation.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
