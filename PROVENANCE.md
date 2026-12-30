# Provenance

Author model family: Gemini (Google)
Referee model family: ChatGPT (OpenAI), Grok (xAI), Qwen (Alibaba)
Priority auditor model family: ChatGPT (OpenAI)

This file records how the paper was made. The numerical checks can be repeated from `code/`, and the formal part from `lean/`.

## Commit log

| Date (UTC) | Commit | Milestone |
|---|---|---|
| 2026-12-30 | `26eeb5950` | Discovery scout, Stage 2 adversarial audit, pure-Python verification, Lean 4 formalization, manuscript, and companion introduction (version 1.0) |
| 2026-12-30 | `bd2acd714` | Seven-round ChatGPT referee convergence, Qwen MT-45 delta sign-off, writing review, and gate assessment |

## Authorship

- Idea and mathematical direction: Michaël Perreault.
- AI assistance: disclosed in the paper's `Use of AI` section using canonical product-family names (`ChatGPT (OpenAI)`, `Gemini (Google)`, `Grok (xAI)`, `Qwen (Alibaba)`), checked by independent cross-family referees.

## Unformalized-Prose Lemma Inventory

| Lemma / Result | Status (new or cited) | Why not in Lean/C99 | Checked by independent referee family |
|---|---|---|---|
| Lemma 1 (`lem:variational`: weighted Sobolev compactness, nodal characterization, truncation convergence) | new / cited | 1D $p$-Laplacian PDE regularity and nodal variational theory outside Mathlib | ChatGPT (OpenAI), Qwen (Alibaba) |
| Lemma 2 (`lem:dilation`: power-law scaling invariance) | new | Analytic Rayleigh quotient rescaling | ChatGPT (OpenAI), Qwen (Alibaba) |
| Lemma 3 (`lem:escape`, analytic bracketing and continuity) | new | Variational eigenvalue continuity and $c^{p/(p+\alpha)}$ bracketing (strip exclusion formalized as `strip_max_exclusion`) | ChatGPT (OpenAI), Qwen (Alibaba) |
| Lemma 4 (`lem:pangle`: generalized polar $p$-angle derivatives and tail decay) | new | ODE integrating factor on $[0, L]$ and uniform exponential tail comparison | ChatGPT (OpenAI), Qwen (Alibaba) |
| Lemma 5 (`lem:riccati`: half-line Riccati lobe monotonicity) | new | Riccati flux comparison and $p$-angle endpoint comparison on $(0, x_0)$ and $(x_0, \infty)$ | ChatGPT (OpenAI), Qwen (Alibaba) |
| Theorem 1 ($\delta \to 0$ passage, equality rigidity, Airy specialization) | new | Exponential tail-moment limit at $(1, 0)$ and Airy ODE reduction | ChatGPT (OpenAI), Qwen (Alibaba) |

## Cross-Family Adversarial Priority Audit

- Auditor model family: ChatGPT (OpenAI)
- Adjacent works audited (proof bodies and intermediate estimates checked): Ashbaugh and Benguria (1989, CMP 124 and PAMS 105), Horváth and Kiss (2006, PAMS 134), Lavine (1994, PAMS 121), Huang (1999, PAMS 127), Benguria and Linde (2006, CMP 267).
- Scope note: Inspected full proof bodies and intermediate estimates of the cited literature, not merely title/abstract keyword searches. Finite-interval bounds give $2^p$ and $3^p$ ($4$ and $9$ at $p = 2$) in reverse as $L \to 0^+$, and full-line single-well bounds give only $(n/m)^2$; no prior proof of the half-line concave power-transformed bound across $1 < p < \infty$ and both left boundary conditions was located.
- Verdict: CLEAR.

## Not done

- No human referee has examined the proof.
- The Lean 4 project formalizes the finite-measure concave chord inequality (`concave_moment_strict`), left-only flank exclusion (`left_only_strict`), and compact strip-maximum exclusion (`strip_max_exclusion`), while the analytic ODE and variational steps are proved on paper.
- The numerical checks test finite parameter grids only.
