# Sharp Half-Line p-Laplacian Eigenvalue Ratio Upper Bounds for Concave Power-Transformed Potentials Under Dirichlet and Neumann Conditions

Michaël Perreault, ORCID [0009-0003-0017-7658](https://orcid.org/0009-0003-0017-7658), Independent researcher.

Version 1.0.1, 2026-12-31. (DOI: [10.5281/zenodo.25822310](https://doi.org/10.5281/zenodo.25822310))

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25822310.svg)](https://doi.org/10.5281/zenodo.25822310)

This paper proves the sharp upper bound on the ratio of the first two eigenvalues of the one-dimensional `p`-Laplacian (`1 < p < infinity`) on the half-line `(0, infinity)` for concave power-transformed potentials `V(x) = G(x^alpha)`, under either Dirichlet (`u(0) = 0`) or Neumann (`u'(0) = 0`) left boundary conditions.

## Main result

Fix `alpha > 0`, `1 < p < infinity`, and `h(x) = x^alpha` on `[0, infinity)`. Let `V(x) = G(h(x))`, where `G : [0, infinity) -> [0, infinity)` is finite, nondecreasing, concave, `G(0) = 0` (permitting a right-trace jump `G(0^+) > 0`), and `G(y) -> infinity` as `y -> infinity`. Under either Dirichlet `u(0) = 0` or Neumann `u'(0) = 0`, the first two eigenvalues `0 < lambda_{1,p}(V) < lambda_{2,p}(V)` satisfy

```text
lambda_{2,p}(V) / lambda_{1,p}(V) <= lambda_{2,p}(x^alpha) / lambda_{1,p}(x^alpha),
```

with equality if and only if `V(x) = c x^alpha` for some `c > 0`. For `alpha = 1` and `p = 2`, the sharp maxima are the Airy zero ratios `|a_2| / |a_1| = 1.74840104686512817...` (Dirichlet) and `|a'_2| / |a'_1| = 3.18828032051225960...` (Neumann).

Unlike convex lower bounds, finite-interval Dirichlet truncation on `[0, L]` fails in reverse for concave upper bounds because shrinking `L` drives the ratio toward `2^p` or `3^p` (`4` or `9` at `p = 2`), exceeding the half-line Airy limits. The proof operates directly on `(0, infinity)` via half-line strip maximization on `[0, 1] x [delta, infinity)`, `p`-angle shooting derivatives, Riccati lobe monotonicity, concave chord moment inequalities across all flank patterns, a `delta -> 0` passage, and exponential tail-moment rigidity.

## Contents

| Path | What it is |
|:--|:--|
| `paper.md`, `half-line-plaplacian-concave-power-ratio-upper-bound.pdf` | the research paper |
| `intro/intro.md`, `intro/intro.pdf` | an introduction for non-specialists |
| `lean/` | Lean 4 project on Mathlib v4.36.0 (`HalfLineConcave` and `Challenge.lean`) |
| `code/` | pure-Python verification scripts (`numpy`, `mpmath`, `matplotlib`) and figure generator |
| `figures/` | the three publication figures, as PDF and PNG |
| `results/` | archived outputs of the checks, boundary scan, Lean build, and file checksums |
| `PROVENANCE.md` | how the paper was made and what has not been done |

## Verification

```text
pip install -r code/requirements.txt
make check      # pure-Python verification and boundary scan
make figures    # redraws the figures
make pdf        # compiles PDFs with mdtexpdf
make lean       # builds the Lean 4 formalization and runs leanchecker
```

The Lean 4 project builds with zero `sorry`, zero custom axioms, and passes `leanchecker` and `lean-challenge-check` for the three core structural theorems (`concave_moment_strict`, `left_only_strict`, and `strip_max_exclusion`). The analytic spectral-theoretic steps are proved in full in the paper. The numerical checks in `code/` test finite parameter grids and are not part of any mathematical proof.

## Cite as

Michaël Perreault, *Sharp Half-Line p-Laplacian Eigenvalue Ratio Upper Bounds for Concave Power-Transformed Potentials Under Dirichlet and Neumann Conditions*, research paper, version 1.0.1, 2026. See `CITATION.cff`.

## Licenses

The text and figures are licensed under CC BY 4.0 (`LICENSE-paper.md`). The code and the Lean project are licensed under the MIT License (`LICENSE`).
