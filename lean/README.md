# Lean 4 Verification of Half-Line Concave Moment & Strip Exclusion Lemmas

This Lean 4 project (`leanprover/lean:v4.36.0`, Mathlib `v4.36.0`) formalises the three structural core lemmas of the half-line eigenvalue ratio upper bound:

1. `HalfLineConcave.concave_moment_strict`: derives nonnegativity of the concave chord slope and intercept, the pointwise chord sign `(G(h x) - (s * h x + d)) * F x <= 0` for two-crossing and right-only flank patterns, and strict negativity `int G(h) * F < 0` under positive intercept or strict chord mismatch.
2. `HalfLineConcave.left_only_strict`: proves `int_{[0, inf)} Q * F < 0` for the left-only positive flank case (`a >= 0`) from monotonicity and positivity of `Q = G o h`.
3. `HalfLineConcave.strip_max_exclusion`: proves that any violation `R(t_0, c_0) > R_0` on the half-infinite strip `[0, 1] x [delta, inf)` with constant `t = 0` edge and uniform escape at `c -> inf`, given functions `X` and `Y` satisfying the right `c`-derivative and left `t`-derivative hypotheses, yields a witness `(t_*, c_*)` (constructed in the proof as a strip maximizer, possibly on `c = delta` or `t = 1`) with `t_* > 0`, `X(t_*, c_*) <= 0`, and `Y(t_*, c_*) >= 0`.

`lean/Challenge.lean` states these three theorems cleanly using `sorry` placeholders so any auditor can inspect the statements and verify signature matching via `lake build` and `lean-challenge-check`, while `lean/HalfLineConcave/Basic.lean` contains the zero-`sorry` proofs.

## Build and audit

```bash
cd lean
lake exe cache get
lake build
lake env lean AxiomsCheck.lean
lake env leanchecker HalfLineConcave.Basic
```
