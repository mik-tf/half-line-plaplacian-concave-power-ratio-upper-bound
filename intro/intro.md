---
title: "Why curved walls lower the eigenvalue ratio: An introduction to half-line eigenvalue ratios for concave potentials"
description: "A plain-language introduction to the paper: why bending potential walls downward compresses the ratio between the first two energy levels of a half-line quantum well, and how to prove it without artificial boundaries."
author: "Michaël Perreault"
date: "2026-12-31"
format: "article"
mainfont: "Latin Modern Roman"
mainfontoptions: "SmallCapsFont=Latin Modern Roman Caps"
sansfont: "Latin Modern Sans"
monofont: "Latin Modern Mono"
greekfont: "cmunrm.otf"
greekfontoptions: "BoldFont=cmunbx.otf,ItalicFont=cmunti.otf,BoldItalicFont=cmunbi.otf"
toc: false
header_footer_policy: "all"
footer: "© 2026 Michaël Perreault · CC BY 4.0"
pageof: true
date_footer: "YYYY-MM-DD"
header-includes:
  - \usepackage{float}
  - \floatplacement{figure}{H}
header_title: "Why curved walls lower the ratio"
---

**Abstract.** Picture a quantum particle trapped against an impenetrable wall on one side and held back by an unbounded rising potential slope on the other. When the slope rises along a straight ramp, the ratio between the second energy level and the ground energy hits an exact classical constant made from Airy functions. Bend the ramp downward in a concave curve so it grows more gently at large distances, and the ratio always drops. The paper proves that this drop holds across the entire family of nonlinear power-law operators ($1 < p < \infty$), for any nondecreasing concave transformation of a power ramp $x^\alpha$ with $G(0) = 0$ and $G(\infty) = \infty$, and whether the wave is pinned to zero or free to level off at the wall. It accompanies the research paper that contains the complete proofs and formal checks.

**Keywords.** Half-line eigenvalue ratios; concave potentials; Airy functions; p-Laplacian; Sturm-Liouville comparison.

*Version 1.0.1, 2026-12-31. DOI: [10.5281/zenodo.25822310](https://doi.org/10.5281/zenodo.25822310). This text is licensed under CC BY 4.0.*

# The half-line drum and its tones {#sec.tones}

Imagine a vibrating string stretched from zero out to infinity, held up by an elastic restoring force that grows without bound as you move away from the origin. Unlike a guitar string pinned at two pegs, there is no far peg here: the wave fades away on its own because the restoring wall keeps rising to infinity. Qualitatively, higher eigenvalues correspond to higher standing-wave pitches (for $p = 2$, the energy $\lambda$ is proportional to frequency squared).

At the left endpoint $x = 0$, there are two natural ways to set the boundary. You can pin the string down so its height is zero ($u(0) = 0$, the *Dirichlet* condition), or you can mount the end on a frictionless vertical rod so it stays horizontal there ($u'(0) = 0$, the *Neumann* condition). Each setup produces a discrete ladder of pure standing waves with energies $0 < \lambda_1 < \lambda_2 < \dots$.

We care about the energy ratio $\lambda_2 / \lambda_1$ between the second mode and the first. Scale the restoring potential by any positive constant and both $\lambda_1$ and $\lambda_2$ change, yet for a pure power ramp $h(x) = x^\alpha$ ($\alpha > 0$) the ratio stays fixed. When $p = 2$ and $\alpha = 1$, a linear ramp $V(x) = c x$ gives the classic Airy energy ratios:
$$\frac{\lambda_2}{\lambda_1} = \frac{|a_2|}{|a_1|} \approx 1.7484 \quad (\text{pinned at } 0), \qquad \frac{\lambda_2}{\lambda_1} = \frac{|a'_2|}{|a'_1|} \approx 3.1883 \quad (\text{flat at } 0).$$

# Bending the ramp downward {#sec.bending}

Now suppose we replace the pure power ramp $x^\alpha$ with $V(x) = G(x^\alpha)$, where $G$ starts at $G(0) = 0$, never decreases, climbs to infinity, and is *concave*. Concavity means the curve bends downward: every straight chord connecting two points on the graph lies below the curve between those two points and above the curve outside them. Familiar examples are $G(y) = y^{0.6}$, $G(y) = \log(1 + y)$, or a ramp that switches to a gentler slope after a knee. Even a sudden step jump right next to $x = 0$ is allowed.

The main theorem of the paper proves that bending the ramp downward in this way never increases the ratio $\lambda_2 / \lambda_1$:
$$\frac{\lambda_{2,p}(G(x^\alpha))}{\lambda_{1,p}(G(x^\alpha))} \le \frac{\lambda_{2,p}(x^\alpha)}{\lambda_{1,p}(x^\alpha)},$$
with equality only when $G$ is a straight line through the origin, $V(x) = c x^\alpha$. And the inequality holds not only for the usual linear wave operator ($p = 2$), but for every nonlinear $p$-Laplacian with $1 < p < \infty$, under both left boundary conditions.

# Why putting a far wall breaks the proof {#sec.wall}

A standard trick in half-line analysis is to chop off $(0, \infty)$ at a large finite point $L$, pin the wave to zero at $x = L$, prove a comparison on $[0, L]$, and then let $L \to \infty$. That works when proving bounds that already hold uniformly on every finite box $[0, L]$.

For *upper* bounds on concave potentials, the finite-wall trick points the wrong way. If you hold a linear ramp fixed and shrink the box $[0, L]$, the potential becomes negligible compared with the tight confinement of the box. The wave behaves like a free particle in a box of length $L$, whose energy ratios at $p = 2$ are $4$ (pinned at $0$) and $9$ (flat at $0$). Both numbers are far above the Airy limits $1.7484$ and $3.1883$, as Figure \ref{fig:intro_wall} shows. Any comparison method that tries to bound every finite box $[0, L]$ uniformly by the Airy ceiling runs into the free-box limit and fails.

![Finite-interval ratio on $[0, L]$ for the linear potential $V(x) = x$ at $p = 2$ under Dirichlet (left) and Neumann (right) conditions. As $L$ shrinks, the ratio rises above the half-line Airy limits toward $4$ and $9$, showing why finite-wall truncation fails in reverse.\label{fig:intro_wall}](../figures/fig1_finite_vs_halfline.png){width=96%}

<!-- audio-description
Figure 1 displays two side-by-side line plots of the eigenvalue ratio against truncation length L from 0 to 15.5 for V(x) = x at p = 2. Left panel (Dirichlet): the finite-box curve decreases from 3.998 at L = 0.25 down to the dashed orange Airy limit at 1.7484, with an orange shaded excess region and arrow. Right panel (Neumann): the curve decreases from 8.986 at L = 0.25 down to the dashed orange Airy limit at 3.1883.
-->

Notice how the finite-wall curve rises steadily above the dashed Airy benchmark throughout the left side of both panels as the box shrinks. We therefore prove the comparison on the half-line, using finite boxes only to derive identities that survive as the wall moves to infinity.

# How the direct half-line proof works {#sec.mechanism}

To avoid the finite-wall trap, the proof works directly on the full half-line $(0, \infty)$. Instead of varying the wall $L$, we blend the given potential $V$ with a reference ramp $c x^\alpha$ along a half-infinite strip $t \in [0, 1]$, $c \ge \delta > 0$:
$$Q_{t,c}(x) = t V(x) + c x^\alpha.$$
At $t = 0$, the ratio is the exact reference value $R(x^\alpha)$ regardless of $c$. When $c$ grows large, concavity keeps $G(y) \le C(1 + y)$ bounded by a linear ramp, so the eigenvalue bracketing bounds above and below both converge uniformly to $R(x^\alpha)$ as $c \to \infty$ across $t \in [0, 1]$. If any potential ever exceeded $R(x^\alpha)$, the strip would have to attain a maximum with $t > 0$ and $c \ge \delta$ (possibly along $c = \delta$ or $t = 1$).

At that hypothetical maximum, taking one-sided derivatives in $c$ and $t$ compares the weighted energy densities of the second mode $u_2$ and the first mode $u_1$ through the difference $F(x) = |u_2(x)|^p / \lambda_2 - |u_1(x)|^p / \lambda_1$, yielding the $h$-moment sign $X = \int_0^\infty h F\,dx \le 0$ and the $V$-moment sign $Y = \int_0^\infty V F\,dx \ge 0$. Because $\lambda_2 > \lambda_1$ and both modes are normalized, the total integral of $F$ is negative. Meanwhile, a phase-plane flux comparison shows that $|u_2/u_1|$ decreases on the first lobe and increases on the second, so $F$ can change sign at most twice, in the pattern $+, -, +$ (possibly missing one or both outer $+$ flanks).

![Left: the normalized density difference $F(x)$ for $V(x) = \sqrt{x}$ ($p = 2$, Dirichlet), shaded orange on its negative core and green on its positive right flank past crossing $b$. Right: the concave potential $G(y) = \sqrt{y}$ and the secant chord $s y + d$ through $(0, 0)$ and $(h(b), V(b))$, illustrating $(V - s h - d) F \le 0$ pointwise.\label{fig:intro_chord}](../figures/fig2_concave_chord_and_flanks.png){width=96%}

<!-- audio-description
Figure 2 displays two side-by-side plots for V(x) = sqrt(x) under Dirichlet conditions at p = 2. Left panel: F(x) dips negative on a core region shaded orange and crosses zero at b to a positive right flank shaded green. Right panel: G(y) = sqrt(y) and the dashed orange secant line L_sec(y) = sy + d intersect at (0, 0) and (h(b), V(b)), with G above L_sec on the interior and below L_sec on the exterior.
-->

Figure \ref{fig:intro_chord} illustrates the pointwise sign alignment at the heart of the contradiction for $V(x) = \sqrt{x}$ (which has a single right crossing $b$, so $d = 0$ and $(V - s h) F \le 0$ everywhere). For any non-proportional concave transform $G$, when $F$ has a right flank we draw the straight chord $s y + d$ through the crossing heights (or through $(0, 0)$ when no left flank exists); concavity and monotonicity give $s \ge 0$ and $d \ge 0$, forcing $(V - s h - d) F \le 0$ pointwise. If $d > 0$, then $d \int_0^\infty F\,dx < 0$ already forces $Y < 0$; if $d = 0$, a ramp that is not proportional to the reference must differ from the chord on an open interval, and since $F$ vanishes at most twice on $(0, \infty)$, the product $(V - s h) F$ is strictly negative on a set of positive measure, forcing $Y < 0$. When only a left positive flank exists ($a > 0$), monotonicity compares $V$ with the constant level $V(a) > 0$, while if $F < 0$ everywhere on $(0, \infty)$, positivity $V > 0$ directly forces $Y < 0$ against $Y \ge 0$. Sending $\delta \to 0$ and bounding the tail exponentially to pass polynomial moments to $(1, 0)$ closes both the inequality and uniqueness.

# Scope {#sec.scope}

The theorem covers all power exponents $\alpha > 0$, all nonlinear exponents $1 < p < \infty$, both Dirichlet and Neumann left boundary conditions, and every finite nondecreasing concave transform $G$ with $G(0) = 0$ and $G(\infty) = \infty$. Potentials that are non-monotone, bounded at infinity, or built from non-power base functions lie outside the scope of this result.

# Concluding remarks {#sec.concluding}

By shifting the optimization from finite truncated boxes to a two-parameter strip directly on $(0, \infty)$, the half-line ratio upper bound bypasses the free-box ceilings ($2^p$ and $3^p$, or $4$ and $9$ at $p = 2$). Concave bending always lowers the fundamental spectral ratio strictly below its pure power-law benchmark, with pure power ramps as the unique maximizers.

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to Mark S. Ashbaugh and Rafael D. Benguria, whose foundational comparison methods for Sturm-Liouville eigenvalue ratios in *Optimal bounds for ratios of eigenvalues of one-dimensional Schrödinger operators with Dirichlet boundary conditions and positive potentials* and *Optimal lower bound for the gap between the first two eigenvalues of one-dimensional Schrödinger operators with symmetric single-well potentials* [AB89a; AB89b] are the starting point of the half-line ratio analysis in this work.

# Use of AI {#sec.ai .unnumbered}

ChatGPT (OpenAI), Gemini (Google), Grok (xAI) and Qwen (Alibaba) were used in December 2026, under the author's direction, for drafting, figures and checks.

# Read the research paper {#sec.read .unnumbered}

*Sharp Half-Line p-Laplacian Eigenvalue Ratio Upper Bounds for Concave Power-Transformed Potentials Under Dirichlet and Neumann Conditions*, Michaël Perreault. Research paper, version 1.0, 2026-12-30 (in the same archive as this text). It contains the full proofs, the Lean 4 formalization (`concave_moment_strict`, `left_only_strict`, and `strip_max_exclusion`), and the numerical verification suite.

# References {#sec.refs .unnumbered}

- **[AB89a]** M. S. Ashbaugh, R. D. Benguria, *Optimal bounds for ratios of eigenvalues of one-dimensional Schrödinger operators with Dirichlet boundary conditions and positive potentials*, Comm. Math. Phys. **124** (1989), no. 3, 403-415, doi:10.1007/BF01219657.
- **[AB89b]** M. S. Ashbaugh, R. D. Benguria, *Optimal lower bound for the gap between the first two eigenvalues of one-dimensional Schrödinger operators with symmetric single-well potentials*, Proc. Amer. Math. Soc. **105** (1989), no. 2, 419-424, doi:10.1090/S0002-9939-1989-0942630-X.
- **[HK06]** M. Horváth, M. Kiss, *A bound for ratios of eigenvalues of Schrödinger operators with single-well potentials*, Proc. Amer. Math. Soc. **134** (2006), no. 5, 1425-1434, doi:10.1090/S0002-9939-05-08100-1.
- **[Hua99]** M.-J. Huang, *On the eigenvalue ratio for vibrating strings*, Proc. Amer. Math. Soc. **127** (1999), no. 6, 1805-1813, doi:10.1090/S0002-9939-99-05015-7.
