---
title: "Sharp Half-Line p-Laplacian Eigenvalue Ratio Upper Bounds for Concave Power-Transformed Potentials Under Dirichlet and Neumann Conditions"
description: "For the half-line p-Laplacian with exponents p strictly above 1 and either Dirichlet u(0) = 0 or Neumann u'(0) = 0 boundary condition, we prove that lambda_{2,p}(G(x^alpha))/lambda_{1,p}(G(x^alpha)) is maximized by x^alpha whenever G is nondecreasing, concave, G(0) = 0, and unbounded, with uniqueness up to scaling."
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
header_title: "Half-line concave p-Laplacian ratio bounds"
---

Michaël Perreault, ORCID 0009-0003-0017-7658, Independent researcher.

**Abstract.** Fix $\alpha > 0$, $1 < p < \infty$, and $h(x) = x^\alpha$ on $[0, \infty)$. Let $V(x) = G(h(x))$, where $G : [0, \infty) \to [0, \infty)$ is finite, nondecreasing, concave, $G(0) = 0$ (permitting a right-trace jump $G(0^+) > 0$), and $\lim_{y \to \infty} G(y) = \infty$. For the first two eigenvalues $0 < \lambda_{1,p}(V) < \lambda_{2,p}(V)$ of $-(|u'|^{p-2}u')' + V(x)|u|^{p-2}u = \lambda|u|^{p-2}u$ on $(0, \infty)$ under either Dirichlet $u(0) = 0$ or Neumann $u'(0) = 0$, we prove that $\lambda_{2,p}(V)/\lambda_{1,p}(V) \le \lambda_{2,p}(x^\alpha)/\lambda_{1,p}(x^\alpha)$, with equality if and only if $V(x) = c x^\alpha$ ($c > 0$). At $\alpha = 1$ and $p = 2$, the sharp ceilings are the Airy zero ratios $|a_2|/|a_1| = 1.74840104686512817\dots$ (Dirichlet) and $|a'_2|/|a'_1| = 3.18828032051225960\dots$ (Neumann). Because finite-interval Dirichlet truncation on $[0, L]$ drives the ratio toward $2^p$ or $3^p$ ($4$ or $9$ at $p = 2$) as $L \to 0^+$, the finite-wall method fails in reverse; we close the bound directly on $(0, \infty)$ via half-line strip maximization, $p$-angle shooting derivatives, Riccati lobe monotonicity, concave chord moment inequalities across all flank patterns, a $\delta \to 0$ passage, and exponential tail-moment rigidity. Core finite-measure chord, left-flank, and strip-exclusion lemmas are formally verified in Lean 4.

**Keywords.** p-Laplacian, eigenvalue ratio, half-line Sturm-Liouville, concave potential, Airy zeros, Dirichlet boundary condition, Neumann boundary condition.

**MSC 2020.** 34L15 (primary); 34B24, 34B40, 35P30 (secondary).

*Version 1.0.1, 2026-12-31. DOI: [10.5281/zenodo.25822310](https://doi.org/10.5281/zenodo.25822310). Research paper. The text is licensed under CC BY 4.0; the accompanying code is MIT-licensed.*

```{=latex}
\newtheorem{proposition}[theorem]{Proposition}
\theoremstyle{remark}
\newtheorem{remark}[theorem]{Remark}
```

# Introduction {#sec.intro}

## Main result {#sec.main}

For $1 < p < \infty$, write $\phi_p(s) = |s|^{p-2}s$ for $s \ne 0$ and $\phi_p(0) = 0$, and let $q = p/(p-1)$ be the conjugate exponent. On the half-line $(0, \infty)$, consider the one-dimensional $p$-Laplacian eigenvalue problem
$$-\bigl(\phi_p(u')\bigr)' + V(x)\phi_p(u) = \lambda\,\phi_p(u) \qquad \text{on } (0, \infty), \tag{1}$$
subject to either the Dirichlet left boundary condition $u(0) = 0$ or the Neumann left boundary condition $u'(0) = 0$, with $u$ lying in the weighted energy space $W^{1,p}_V(0, \infty)$ (defined in Section \ref{sec.variational}).

Fix $\alpha > 0$ and set $h(x) = x^\alpha$ on $[0, \infty)$. Suppose $V(x) = G(h(x))$ where $G : [0, \infty) \to [0, \infty)$ satisfies:

1. $G$ is finite, nondecreasing, and concave on $[0, \infty)$;
2. $G(0) = 0$, where a right-trace endpoint jump $G(0^+) = \lim_{y \to 0^+} G(y) \ge 0$ is permitted and its right trace is used in (1) on $(0, \infty)$;
3. $\lim_{y \to \infty} G(y) = \infty$.

Under these hypotheses, the spectrum of (1) below infinity begins with simple, isolated discrete eigenvalues $0 < \lambda_{1,p}(V) < \lambda_{2,p}(V)$, and we define the fundamental spectral ratio
$$R(V) = \frac{\lambda_{2,p}(V)}{\lambda_{1,p}(V)}. \tag{2}$$

```{=latex}
\begin{theorem}[Sharp half-line concave power-transformed upper bound]\label{thm:main}
```

Fix $\alpha > 0$ and $1 < p < \infty$, and let $V(x) = G(x^\alpha)$ satisfy hypotheses 1--3 above. Under either the Dirichlet condition $u(0) = 0$ or the Neumann condition $u'(0) = 0$,
$$\frac{\lambda_{2,p}(V)}{\lambda_{1,p}(V)} \le \frac{\lambda_{2,p}(x^\alpha)}{\lambda_{1,p}(x^\alpha)}, \tag{3}$$
with equality if and only if $V(x) = c x^\alpha$ for some $c > 0$. In particular, for $\alpha = 1$ and $p = 2$, the sharp upper bounds are the Airy zero ratios
$$\begin{aligned}
\frac{\lambda_{2,2}(V)}{\lambda_{1,2}(V)} &\le \frac{|a_2|}{|a_1|} = 1.74840104686512817\dots \quad (\text{Dirichlet}), \\
\frac{\lambda_{2,2}(V)}{\lambda_{1,2}(V)} &\le \frac{|a'_2|}{|a'_1|} = 3.18828032051225960\dots \quad (\text{Neumann}),
\end{aligned} \tag{4}$$
where $a_k$ and $a'_k$ denote the $k$-th negative zeros of $\mathrm{Ai}$ and $\mathrm{Ai}'$.

```{=latex}
\end{theorem}
```

<!-- statement
id: thm.main
label: PROVED
-->

Notice that hypothesis 1 allows arbitrarily slow unbounded growth such as $G(y) = \log(1 + y)$, piecewise linear concave knees such as $G(y) = \min(y, 1.5 + 0.1y)$, and endpoint jumps $G(0^+) > 0$ (where $V(x) = G(0^+) + G_0(x^\alpha)$ for $x > 0$ with $G_0(0^+) = 0$ strictly lowers the ratio below $R(x^\alpha)$). In all cases with $V$ not identically proportional to $x^\alpha$ on $(0, \infty)$, inequality (3) is strict.

## Why finite-interval truncation fails in reverse {#sec.obstruction}

A natural first attempt to prove (3) is to truncate $(0, \infty)$ to $[0, L]$ with an auxiliary Dirichlet condition $u(L) = 0$, prove the upper bound on $[0, L]$, and pass $L \to \infty$. That strategy succeeds for lower bounds that hold uniformly on every finite box $[0, L]$.

For *concave upper bounds*, however, no uniform sharp half-line ceiling can hold on $[0, L]$ for every $L > 0$. Fix $V(x) = x^\alpha$ ($\alpha > 0$) and $1 < p < \infty$, and shrink $L \to 0^+$. Rescaling $y = x/L$ maps $[0, L]$ to $[0, 1]$ with potential $L^{p+\alpha} y^\alpha \to 0$, driving the finite-box ratio to the free-interval ceiling:
$$\lim_{L \to 0^+} \frac{\lambda_{2,p}([0, L]; x^\alpha)}{\lambda_{1,p}([0, L]; x^\alpha)} = \begin{cases} 2^p & \text{if } u(0) = 0, \\ 3^p & \text{if } u'(0) = 0, \end{cases} \tag{5}$$
which equals $4$ (Dirichlet) and $9$ (Neumann) when $p = 2$. Both limits strictly exceed the half-line Airy maxima $|a_2|/|a_1| \approx 1.7484$ and $|a'_2|/|a'_1| \approx 3.1883$. Furthermore, interpolating $V$ against a fixed slope $c x$ controls only the directional derivative against $V - c x$ and does not yield the sign separation needed for a secant contradiction. Figure \ref{fig:finite_vs_halfline} illustrates this finite-wall exceedance at $p = 2, \alpha = 1$.

![Finite-interval eigenvalue ratio $R_{[0,L]}(x) = \lambda_{2,2}([0,L]; x)/\lambda_{1,2}([0,L]; x)$ versus truncation wall $L$ for $p = 2$ under Dirichlet (left) and Neumann (right) left boundary conditions. As $L \to 0^+$, the ratio exceeds the dashed Airy half-line limit (shaded orange) and approaches the free-box values $4$ and $9$.\label{fig:finite_vs_halfline}](figures/fig1_finite_vs_halfline.png){width=94%}

<!-- audio-description
Figure 1 shows two side-by-side plots of the finite-box ratio lambda_2/lambda_1 versus truncation wall L from 0 to 15.5 for V(x) = x at p = 2. Left panel (Dirichlet): the blue curve falls monotonically from just below 4 at L = 0.25 toward the dashed orange Airy limit 1.7484, with the excess region above 1.7484 shaded translucent orange and marked by an attached arrow. Right panel (Neumann): the blue curve falls from just below 9 at L = 0.25 toward the dashed orange Airy limit 3.1883, well below the dotted free mixed ratio 9.
-->

To avoid finite-box boundary artifacts, Theorem \ref{thm:main} is proved directly on $(0, \infty)$ by maximizing $R(t V + c h)$ on the half-infinite strip $(t, c) \in [0, 1] \times [\delta, \infty)$. Along the edge $t = 0$, dilation gives $R(c h) = R(h)$ identically, while as $c \to \infty$, concavity bounds $G(y) \le C(1 + y)$ and $c^{p/(p+\alpha)}$ level scaling force $R(tV + ch) \to R(h)$ uniformly in $t$.

## Prior work {#sec.prior}

Classical eigenvalue ratio and gap comparisons on bounded intervals were established by Ashbaugh and Benguria [AB89a; AB89b] for Dirichlet Schrödinger operators with nonnegative and single-well potentials, and extended to convex potentials on finite intervals by Lavine [Lav94] and to vibrating strings with concave density on fixed intervals by Huang [Hua99]. For single-well potentials, Horváth and Kiss [HK05; HK06] proved $\lambda_n / \lambda_m \le (n/m)^2$ on bounded intervals and on the full real line, which upon reflection to $(0, \infty)$ yields only the weak upper bounds $4$ (Dirichlet) and $9$ (Neumann) that lie far above the Airy maxima already surpassed on small finite truncations.

Benguria and Linde [BL06] studied Dirichlet eigenvalue bounds on bounded Euclidean domains relative to balls, where radial symmetry and domain radius play the central role rather than unbounded half-line potentials. To our knowledge, no prior work establishes the sharp half-line concave power-transformed bound (3) across all $1 < p < \infty$ and both Dirichlet and Neumann left conditions, nor resolves equality rigidity for slow unbounded growth.

# Half-line variational framework and truncation limits {#sec.variational}

Let $Q : (0, \infty) \to [0, \infty)$ be nondecreasing with $\lim_{x \to \infty} Q(x) = \infty$, and define the weighted Sobolev space
$$W^{1,p}_Q(0, \infty) = \Bigl\{ u \in W^{1,p}_{\mathrm{loc}}([0, \infty)) : \int_0^\infty \bigl(|u'(x)|^p + Q(x)|u(x)|^p\bigr)\,dx < \infty \Bigr\}, \tag{6}$$
together with the Dirichlet subspace $W^{1,p}_{Q,0}(0, \infty) = \{ u \in W^{1,p}_Q(0, \infty) : u(0) = 0 \}$. Let $\mathcal{W}_Q$ denote $W^{1,p}_{Q,0}(0, \infty)$ in the Dirichlet case and $W^{1,p}_Q(0, \infty)$ in the Neumann case. On $[0, L]$, let $\mathcal{W}_Q(L)$ denote $\{u \in W^{1,p}(0, L) : u(0) = u(L) = 0\}$ (Dirichlet) or $\{u \in W^{1,p}(0, L) : u(L) = 0\}$ (Neumann), extended by zero to $(0, \infty)$.

```{=latex}
\begin{lemma}[Variational eigenvalues, simplicity, and truncation convergence]\label{lem:variational}
```

Let $Q : (0, \infty) \to [0, \infty)$ be nondecreasing with $\lim_{x \to \infty} Q(x) = \infty$. Then:

1. The embedding $\mathcal{W}_Q \hookrightarrow L^p(0, \infty)$ is compact. The ground-state energy
   $$\lambda_{1,p}(Q) = \inf_{u \in \mathcal{W}_Q \setminus \{0\}} \frac{\int_0^\infty \bigl(|u'|^p + Q|u|^p\bigr)\,dx}{\int_0^\infty |u|^p\,dx}$$
   is attained by a strictly positive normalized eigenfunction $u_1 \in C^1([0, \infty)) \cap \mathcal{W}_Q$ solving (1) weakly on $(0, \infty)$, unique up to sign, with $\phi_p(u_1')$ locally absolutely continuous on $(0, \infty)$ and satisfying the left boundary condition $u_1(0) = 0$ (Dirichlet) or $u_1'(0) = 0$ (Neumann).
2. The second variational eigenvalue is characterized by nodal splitting,
   $$\lambda_{2,p}(Q) = \inf_{x_0 \in (0, \infty)} \max\bigl\{\lambda_{1,p}^{\mathrm{bc}}(Q; (0, x_0)),\; \lambda_{1,p}^{\mathrm{D}}(Q; (x_0, \infty))\bigr\}, \tag{7}$$
   where $\lambda_{1,p}^{\mathrm{bc}}(Q; (0, x_0))$ carries the left boundary condition at $0$ and Dirichlet $u(x_0) = 0$, and $\lambda_{1,p}^{\mathrm{D}}(Q; (x_0, \infty))$ is the Dirichlet ground state on $(x_0, \infty)$. The infimum is uniquely attained at the single interior zero $x_0$ of the second eigenfunction $u_2$, which is simple, satisfies $\lambda_{1,p}(Q) < \lambda_{2,p}(Q)$, and obeys $u_2 > 0$ on $(0, x_0)$ and $u_2 < 0$ on $(x_0, \infty)$ (up to overall sign).
3. As $L \to \infty$, the truncated Dirichlet-at-$L$ eigenvalues $\lambda_{k,p}(Q; L)$ ($k \in \{1, 2\}$) decrease monotonically to $\lambda_{k,p}(Q)$, and the $L^p$-normalized truncated eigenfunctions $u_{k,L}$ (oriented by $u_{1,L} > 0$ near $0$ and $u_{2,L} > 0$ on $(0, x_{0,L})$) converge to $u_k$ strongly in $W^{1,p}_{\mathrm{loc}}([0, \infty))$ and $C^1_{\mathrm{loc}}([0, \infty))$ (with $u_{k,L}' \to u_k'$ uniformly on compact intervals).

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.variational
label: PROVED
-->

*Proof of Lemma \ref{lem:variational}.* Choose $R_* > 0$ such that $Q(x) \ge 1$ for $x \ge R_*$. On any bounded set in $\mathcal{W}_Q$, the integral $\int_{R_*}^\infty |u|^p\,dx \le \int_{R_*}^\infty Q|u|^p\,dx$ is bounded uniformly, and integrating $u(x) = u(y) - \int_x^y u'(s)\,ds$ between $x \in [0, R_*+1]$ and $y \in [R_*, R_*+1]$ controls $\|u\|_{L^p(0, R_*+1)}$ by $\|u\|_{L^p(R_*, R_*+1)} + \|u'\|_{L^p(0, R_*+1)}$. Hence bounded subsets of $\mathcal{W}_Q$ are bounded in $W^{1,p}(0, R)$ for every $R > 0$. Because $\int_R^\infty |u|^p\,dx \le Q(R)^{-1}\int_R^\infty Q|u|^p\,dx \to 0$ uniformly on bounded subsets as $R \to \infty$, Rellich-Kondrachov compactness on $(0, R)$ together with this tail tightness establishes compact embedding $\mathcal{W}_Q \hookrightarrow L^p(0, \infty)$.

Direct minimization on the $L^p$-unit sphere produces a minimizer $u_1$, which we may replace by $|u_1| \in \mathcal{W}_Q$ with the same Rayleigh quotient; standard Euler-Lagrange regularity gives $\phi_p(u_1') \in W^{1,1}_{\mathrm{loc}}([0, \infty))$ (hence $u_1 \in C^1([0, \infty))$) solving (1) weakly. If an eigenfunction $u$ satisfies $u(a) = u'(a) = 0$ at some $a \ge 0$, then on any compact interval containing $a$, the auxiliary energy $E(x) = |u(x)|^p + |\phi_p(u'(x))|^q$ satisfies $E'(x) = [p + q(Q(x) - \lambda)]\phi_p(u(x))u'(x)$ almost everywhere, hence $|E'(x)| \le C_a E(x)$ by Young's inequality ($p^{-1} + q^{-1} = 1$), so two-sided Gronwall comparison forces $u \equiv 0$. Consequently $u_1 > 0$ on $(0, \infty)$ (either $u_1(0) = 0, u_1'(0) > 0$ under Dirichlet, or $u_1(0) > 0, u_1'(0) = 0$ under Neumann). If $v$ is any nonnegative eigenfunction at eigenvalue $\mu$, then $v > 0$ on $(0, \infty)$ by Gronwall and $\mu \ge \lambda_{1,p}(Q)$ by minimization; conversely, testing the weak equation for $v$ with $w^p / (v + \varepsilon)^{p-1}$ for any nonnegative compactly supported cutoff $w \in \mathcal{W}_Q$ ($w(0) = 0$ in Dirichlet, no vanishing constraint at $0$ in Neumann) and applying Young's inequality yields $\int_0^\infty |w'|^p\,dx \ge \int_0^\infty (\mu - Q) w^p \bigl(v/(v + \varepsilon)\bigr)^{p-1}\,dx$ (where the Picone remainder is nonnegative). Sending $\varepsilon \to 0^+$ on the support of $w$ and taking $w = \eta_R u_1$ along expanding cutoffs gives $\mu \le \lambda_{1,p}(Q)$, hence $\mu = \lambda_{1,p}(Q)$, and the Picone remainder on any fixed compact interval tends to zero, forcing equality in Young ($u_1' = (u_1/v)v'$) and scalar proportionality $u_1 = c v$. This establishes simplicity of $\lambda_{1,p}(Q)$.

Here $\lambda_{2,p}(Q)$ denotes the Lusternik-Schnirelman minimax value $\inf_{\gamma(K) \ge 2} \max_{u \in K} (\int_0^\infty (|u'|^p + Q|u|^p)\,dx)$ over symmetric compact subsets $K$ of the $L^p$-unit sphere of $\mathcal{W}_Q$ of Krasnoselskii genus at least $2$. For each $x_0 \in (0, \infty)$, let $f_-(x_0) = \lambda_{1,p}^{\mathrm{bc}}(Q; (0, x_0))$ and $f_+(x_0) = \lambda_{1,p}^{\mathrm{D}}(Q; (x_0, \infty))$. Zero extension of ground states and strict positivity on each open component show that $f_-$ is strictly decreasing and $f_+$ is strictly increasing. As $x_0 \to 0^+$, $f_-(x_0) \to \infty$ by the one-dimensional Poincaré inequality on $(0, x_0)$ (for $u(0) = 0$ or $u(x_0) = 0$), while $f_+(x_0) \ge Q(x_0) \to \infty$ as $x_0 \to \infty$. For moving endpoints $x_n \to x_0$, testing from inside with cutoffs vanishing near the moving Dirichlet boundary while retaining the left trace at $0$ in the Neumann case gives upper semicontinuity, while compactness and vanishing trace on the Dirichlet boundary give lower semicontinuity, so both $f_-$ and $f_+$ are continuous. Hence there is a unique balancing node $x_0 \in (0, \infty)$ with $f_-(x_0) = f_+(x_0) =: \mu_*$. Gluing the normalized ground states on $(0, x_0)$ and $(x_0, \infty)$ with opposite signs and rescaling the right lobe so that $\phi_p(u')$ matches across $x_0$ yields a $C^1$ eigenfunction $u_2$ at eigenvalue $\mu_*$ with unique interior zero $x_0$ and strict inequality $\mu_* > \lambda_{1,p}(Q)$ (since $u_2$ changes sign). Every symmetric compact set $K$ of genus at least $2$ intersects the hyperplane $\{u \in \mathcal{W}_Q : u(x_0) = 0\}$ (otherwise the continuous odd map $u \mapsto u(x_0)/|u(x_0)|$ into $\{\pm 1\}$ would imply $\gamma(K) = 1$); splitting a point of intersection at $x_0$ shows its Rayleigh quotient is at least $\min\{f_-(x_0), f_+(x_0)\} = \mu_*$, so $\lambda_{2,p}(Q) \ge \mu_*$. Conversely, normalizing the two-dimensional subspace spanned by $u_2^+$ and $u_2^-$ gives a genus-$2$ sphere on which the Rayleigh quotient never exceeds $\max\{f_-(x_0), f_+(x_0)\} = \mu_*$, proving $\lambda_{2,p}(Q) = \mu_*$ and (7). Moreover, if $v$ is any eigenfunction at eigenvalue $\mu$ with at least one interior zero $z$, splitting at $z$ gives $\mu \ge \max\{f_-(z), f_+(z)\} \ge \mu_*$, with equality forcing $z = x_0$ and $v$ proportional to the glued mode $u_2$ on each side; hence $\lambda_{2,p}(Q)$ is simple. Likewise $\lambda_{2,p}(Q)$ is isolated in the spectrum: any sequence of eigenvalues $\mu_n \to \lambda_{2,p}(Q)$ has normalized eigenfunctions converging in $C^1_{\mathrm{loc}}$ by the compactness argument below, whose zeros stay uniformly bounded by the final-lobe quotient bound and whose simple zeros and fixed left boundary data eventually permit only a single interior node, forcing $\mu_n = \lambda_{2,p}(Q)$.

Finally, extending $\mathcal{W}_Q(L)$ functions by zero gives nested subspaces $\mathcal{W}_Q(L_1) \subset \mathcal{W}_Q(L_2) \subset \mathcal{W}_Q$ for $L_1 < L_2$, so $\lambda_{k,p}(Q; L)$ is nonincreasing in $L$ and bounded below by $\lambda_{k,p}(Q)$. Testing the Rayleigh quotient (and two disjoint lobe trials from $u_2$ in (7)) with compactly supported cutoffs $\eta_L u_k$ forces $\lim_{L \to \infty} \lambda_{k,p}(Q; L) = \lambda_{k,p}(Q)$ ($k = 1, 2$). With $\|u_{k,L}\|_{L^p(0, L)} = 1$, the energy bound $\int_0^L (|u_{k,L}'|^p + Q|u_{k,L}|^p)\,dx \le \lambda_{k,p}(Q; L)$ bounds $\|u_{k,L}'\|_{L^p}$ and anchors $\|u_{k,L}\|_{L^p(0, R)}$ uniformly on compact $[0, R]$, while the equation $(\phi_p(u_{k,L}'))' = (Q - \lambda_{k,p}(Q; L))\phi_p(u_{k,L})$ bounds $(\phi_p(u_{k,L}'))'$ in $L^1_{\mathrm{loc}}([0, \infty))$ (and in $L^\infty$ on bounded subintervals). Together with uniform $L^q$ control of $\phi_p(u_{k,L}')$, Arzelà-Ascoli yields uniform convergence of $\phi_p(u_{k,L}')$ on compact intervals; continuous inversion by $\phi_q$ gives convergence $u_{k,L} \to u_k$ in $C^1_{\mathrm{loc}}([0, \infty))$ ($u_{k,L}' \to u_k'$ in $C^0_{\mathrm{loc}}$) and $W^{1,p}_{\mathrm{loc}}([0, \infty))$ along subsequences. Tightness from $\int_R^\infty |u_{k,L}|^p \le Q(R)^{-1}\lambda_{k,p}(Q; L)$ preserves unit $L^p$ mass in the limit, so every subsequential limit is a normalized eigenfunction at $\lambda_{k,p}(Q)$, which by simplicity and our fixed initial sign orientation must equal $u_k$. $\square$

The reference potentials $c h(x) = c x^\alpha$ satisfy an exact dilation symmetry that fixes the edge value of our strip optimization.

```{=latex}
\begin{lemma}[Power-law dilation invariance]\label{lem:dilation}
```

For every $\alpha > 0$, $1 < p < \infty$, and $c > 0$, the eigenvalues of $c h(x) = c x^\alpha$ obey
$$\lambda_{k,p}(c x^\alpha) = c^{p/(p+\alpha)} \lambda_{k,p}(x^\alpha) \qquad (k = 1, 2), \tag{8}$$
under both Dirichlet and Neumann conditions at $x = 0$. Consequently, $R(c x^\alpha) = R(x^\alpha)$ for all $c > 0$.

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.dilation
label: PROVED
-->

*Proof of Lemma \ref{lem:dilation}.* Set $x = \beta y$ with $\beta = c^{-1/(p+\alpha)} > 0$ and $\tilde{u}(y) = u(\beta y)$. Since $\tilde{u}(0) = u(0)$ and $\tilde{u}'(0) = \beta u'(0)$, both left boundary conditions are preserved. In the Rayleigh quotient, $\int_0^\infty |u'(x)|^p\,dx = \beta^{1-p} \int_0^\infty |\tilde{u}'(y)|^p\,dy$, $\int_0^\infty c x^\alpha |u(x)|^p\,dx = c \beta^{1+\alpha} \int_0^\infty y^\alpha |\tilde{u}(y)|^p\,dy$, and $\int_0^\infty |u(x)|^p\,dx = \beta \int_0^\infty |\tilde{u}(y)|^p\,dy$. Because $c \beta^{p+\alpha} = 1$, every Rayleigh quotient scales by $\beta^{-p} = c^{p/(p+\alpha)}$, establishing (8) and $R(c x^\alpha) = R(x^\alpha)$. $\square$

# Strip maximization and p-angle derivative formulas {#sec.strip}

Fix $\delta > 0$ and consider the two-parameter potential family
$$Q_{t,c}(x) = t V(x) + c h(x) = t G(x^\alpha) + c x^\alpha, \qquad (t, c) \in [0, 1] \times [\delta, \infty). \tag{9}$$
Because $G$ is concave, finite, and nonnegative on $[0, \infty)$ with $G(0) = 0$, the secant slope $(G(y) - G(1))/(y - 1)$ for $y > 1$ is bounded above by $G(1)$ (and for $0 \le y \le 1$, $G(y) \le G(1)$ by monotonicity). Hence there exists $C > 0$ such that
$$0 \le G(y) \le C(1 + y) \qquad \text{for all } y \ge 0. \tag{10}$$
Consequently, for every $(t, c) \in [0, 1] \times [\delta, \infty)$, the energy space $\mathcal{W}_{Q_{t,c}}$ coincides with $\mathcal{W}_{h}$ as a set, with equivalent norms on compact parameter subsets.

```{=latex}
\begin{lemma}[Strip bracketing, uniform escape, and strip maximizer]\label{lem:escape}
```

Write $R(t, c) = R(Q_{t,c})$ for $(t, c) \in [0, 1] \times [\delta, \infty)$ and $R_0 = R(h)$. Then:

1. $R(t, c)$ is continuous on $[0, 1] \times [\delta, \infty)$ and satisfies $R(0, c) = R_0$ for all $c \ge \delta$.
2. Uniformly for $t \in [0, 1]$,
   $$\lim_{c \to \infty} R(t, c) = R_0. \tag{11}$$
3. Suppose $R(t_0, c_0) > R_0$ for some $(t_0, c_0) \in [0, 1] \times [\delta, \infty)$, and suppose one-sided partial derivatives $D_c^+ R(t, c)$ and $D_t^- R(t, c)$ exist for $t \in (0, 1]$, $c \ge \delta$. Then there exists a strip maximizer $(t_*, c_*)$ with $t_* \in (0, 1]$ and $c_* \ge \delta$ such that
   $$D_c^+ R(t_*, c_*) \le 0 \qquad \text{and} \qquad D_t^- R(t_*, c_*) \ge 0. \tag{12}$$

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.escape
label: PROVED
-->

*Proof.* By (10), $c h(x) \le Q_{t,c}(x) \le (c + C)h(x) + t C$ for all $x > 0$ and $(t, c) \in [0, 1] \times [\delta, \infty)$. Monotonicity of variational eigenvalues in the potential gives
$$c^{p/(p+\alpha)} \lambda_{k,p}(h) \le \lambda_{k,p}(Q_{t,c}) \le (c + C)^{p/(p+\alpha)} \lambda_{k,p}(h) + C \qquad (k = 1, 2).$$
Taking ratios yields
$$\frac{c^{p/(p+\alpha)} \lambda_{2,p}(h)}{(c + C)^{p/(p+\alpha)} \lambda_{1,p}(h) + C} \le R(t, c) \le \frac{(c + C)^{p/(p+\alpha)} \lambda_{2,p}(h) + C}{c^{p/(p+\alpha)} \lambda_{1,p}(h)},$$
whose left and right bounds are independent of $t \in [0, 1]$ and converge to $R_0 = \lambda_{2,p}(h)/\lambda_{1,p}(h)$ as $c \to \infty$, proving (11). Continuity of $\lambda_{k,p}(Q_{t,c})$ follows from upper semicontinuity of variational infima together with uniform tail bounds from $c h \ge \delta h$ and local Sobolev compactness. Since $R(0, c) = R_0$ by Lemma \ref{lem:dilation}, any point with $R(t_0, c_0) > R_0$ guarantees an $\varepsilon = (R(t_0, c_0) - R_0)/2 > 0$ and a cutoff $M > c_0$ from (11) above which $R(t, c) \le R_0 + \varepsilon$. Maximizing $R$ on the compact rectangle $[0, 1] \times [\delta, M]$ produces $(t_*, c_*)$ with $R(t_*, c_*) \ge R(t_0, c_0) > R_0$ (forcing $t_* > 0$) and $c_* < M$ (leaving $c_*$ free to increase in $[\delta, M]$), so the right $c$-derivative at $(t_*, c_*)$ is $\le 0$ and the left $t$-derivative is $\ge 0$, proving (12). This compact-rectangle exclusion step is verified formally as `strip_max_exclusion` in Lean 4. $\square$

Next we compute the directional parameter derivatives of $\lambda_{k,p}(Q_{t,c})$ via generalized polar $p$-angle shooting on finite truncations $[0, L]$ passed to $L \to \infty$. Let $S_p(\theta)$ be the unique solution of $(|S'|^{p-2}S')' + (p-1)|S|^{p-2}S = 0$ with $S_p(0) = 0$ and $S_p'(0) = 1$, and define the flux-polar angle pair $(S_p, C_p)$ by $C_p(\theta) = \phi_p(S_p'(\theta))$, so that
$$S_p'(\theta) = \phi_q(C_p(\theta)), \qquad C_p'(\theta) = -(p - 1)\phi_p(S_p(\theta)), \qquad |S_p(\theta)|^p + |C_p(\theta)|^q = 1. \tag{13}$$

```{=latex}
\begin{lemma}[Generalized polar p-angle derivatives on the half-line]\label{lem:pangle}
```

Fix $\delta > 0$ and $(t_*, c_*) \in (0, 1] \times [\delta, \infty)$. Let $u_1, u_2$ be the $L^p$-normalized eigenfunctions of $Q = Q_{t_*,c_*}$ with eigenvalues $\lambda_1 < \lambda_2$, and define the normalized energy-density difference
$$F(x) = \frac{|u_2(x)|^p}{\lambda_2} - \frac{|u_1(x)|^p}{\lambda_1} \qquad (x \ge 0). \tag{14}$$
Then $F, h F, V F \in L^1(0, \infty)$ with $\int_0^\infty F(x)\,dx = \lambda_2^{-1} - \lambda_1^{-1} < 0$, and the directional derivatives of $\log R(t, c)$ satisfy
$$D_c^+ \log R(t_*, c_*) = \int_0^\infty h(x) F(x)\,dx, \qquad D_t^- \log R(t_*, c_*) = \int_0^\infty V(x) F(x)\,dx. \tag{15}$$
In particular, at any strip maximizer $(t_*, c_*)$ from Lemma \ref{lem:escape}, setting $X = \int_0^\infty h F\,dx$ and $Y = \int_0^\infty V F\,dx$ yields $X \le 0$ and $Y \ge 0$.

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.pangle
label: PROVED
-->

*Proof.* On any truncated interval $[0, L]$ ($L > 0$), write the $k$-th solution of $-\bigl(\phi_p(u')\bigr)' + Q \phi_p(u) = \lambda \phi_p(u)$ in flux-polar coordinates $u(x) = r(x) S_p(\theta(x))$, $\phi_p(u'(x)) = r(x)^{p-1} C_p(\theta(x))$ with $r(x) > 0$. Differentiating $u$ and $\phi_p(u')$ and using (13) gives
$$\frac{r'}{r} S_p + S_p'(\theta' - 1) = 0, \qquad \frac{r'}{r} C_p - \phi_p(S_p)\theta' = \frac{Q - \lambda}{p - 1}\phi_p(S_p). \tag{16}$$
Multiplying the first equation by $C_p$, the second by $S_p$, and subtracting eliminates $r'/r$ via $|S_p|^p + |C_p|^q = 1$:
$$\theta'(x) = |C_p(\theta)|^q + \frac{\lambda - Q(x)}{p - 1}|S_p(\theta)|^p, \qquad \frac{r'(x)}{r(x)} = S_p'(\theta)\phi_p(S_p(\theta))\left(1 + \frac{Q(x) - \lambda}{p - 1}\right). \tag{17}$$
Since $p > 1$ and $q > 1$, the functions $|S_p(\theta)|^p$ and $|C_p(\theta)|^q$ are everywhere $C^1$ in $\theta$ with derivatives $\pm p \phi_p(S_p) S_p'$, so the right-hand side of $\theta'$ is $C^1$ in $(\theta, \lambda, t, c)$ and locally bounded and measurable in $x$ (using the right trace of $Q$ on $(0, \infty)$). Differentiating (17) with respect to a scalar parameter $\tau$ (denoting $\dot{f} = \partial_\tau f$) gives
$$\dot{\theta}' = -p\,\frac{r'}{r}\,\dot{\theta} + \frac{\dot{\lambda} - \dot{Q}}{p - 1}|S_p|^p \implies \bigl(r^p \dot{\theta}\bigr)' = \frac{|u|^p}{p - 1}(\dot{\lambda} - \dot{Q}). \tag{18}$$
At a Dirichlet truncation eigenvalue $\lambda_{k,p}(Q; L)$, the initial angle $\theta(0) = 0$ (Dirichlet) or $\theta(0) = \pi_p/2$ (Neumann, where $\pi_p = 2\pi/(p\sin(\pi/p))$) and terminal angle $\theta(L) = k \pi_p$ for both left conditions are fixed, so $\dot{\theta}(0) = \dot{\theta}(L) = 0$. Furthermore, differentiating in $\lambda$ at fixed $Q$ gives $\partial_\lambda \theta(L) = ((p-1)r(L)^p)^{-1} \int_0^L |u|^p\,dx > 0$, so by the implicit function theorem $\lambda_{k,p}(Q_{t,c}; L)$ is $C^1$ in $(t, c)$ with exact partial derivatives
$$\begin{aligned}
\frac{\partial}{\partial c}\log \lambda_{k,p}(Q_{t,c}; L) &= \frac{\int_0^L h |u_{k,L}|^p\,dx}{\lambda_{k,p}(Q_{t,c}; L) \int_0^L |u_{k,L}|^p\,dx}, \\
\frac{\partial}{\partial t}\log \lambda_{k,p}(Q_{t,c}; L) &= \frac{\int_0^L V |u_{k,L}|^p\,dx}{\lambda_{k,p}(Q_{t,c}; L) \int_0^L |u_{k,L}|^p\,dx}.
\end{aligned} \tag{19}$$

To pass (19) to $(0, \infty)$ and justify parameter continuity on any compact box $B = [0, 1] \times [\delta, M]$ ($M > c_*$), proceed in three steps:

1. *Uniform energy bounds and turning radius.* Testing $\lambda_{1,p}(Q_{t,c}; L)$ and $\lambda_{2,p}(Q_{t,c}; L)$ with two fixed compactly supported functions of disjoint supports inside $(0, L_0)$ gives a uniform upper bound $\Lambda_0$ for all $(t, c) \in B$ and $L \ge L_0$, while the confining lower potential $\delta h$ bounds $\lambda_{1,p}(Q_{t,c}; L) \ge \lambda_{1,p}(\delta h) > 0$ away from zero. Choose $R_0 \ge 1$ large enough that $\delta x^\alpha - \Lambda_0 \ge 1$ for all $x \ge R_0$, and take $L > \max(L_0, R_0)$. No nodal lobe of $u_{k,L}$ can lie entirely in $[R_0, L]$ (its Rayleigh quotient would exceed $\Lambda_0 + 1$), so the interior node of $u_{2,L}$ stays inside $(0, R_0)$ and the normalized $L^p(0, L)$ mass forces $\int_0^{R_0} |u_{k,L}|^p\,dx$ to remain bounded below, while the uniform energy bound $\|u_{k,L}'\|_{L^p} \le \Lambda_0^{1/p}$ yields a uniform pointwise bound $\sup_{(t,c)\in B, L > \max(L_0, R_0)} |u_{k,L}(R_0)| \le C_0$.
2. *Uniform exponential tail decay.* On $[R_0, L]$ ($L > \max(L_0, R_0)$), $|u_{k,L}|$ has constant sign and solves $-(\phi_p(u'))' + (Q_{t,c} - \lambda_{k,p})\phi_p(u) = 0$ with $Q_{t,c} - \lambda_{k,p} \ge 1$ and $u_{k,L}(L) = 0$. Comparing against the barrier $w(x) = C_0 e^{-\kappa(x - R_0)}$ with $(p - 1)\kappa^p = 1$, which solves $-(\phi_p(w'))' + w^{p-1} = 0$, yields $|u_{k,L}(x)| \le C_0 e^{-\kappa(x - R_0)}$ on $[R_0, L]$ uniformly for all $(t, c) \in B$ and $L > \max(L_0, R_0)$.
3. *Limit of integrated derivatives and parameter continuity.* Integrating (19) along $[c_*, c_* + \eta]$ or $[t_* - \eta, t_*]$ before letting $L \to \infty$, the uniform tail bound together with $h(x) = x^\alpha$ and $V(x) \le C(1 + x^\alpha)$ provides an $L^1(0, \infty)$ exponential dominating bound across $B$. By Lemma \ref{lem:variational}, $u_{k,L} \to u_k$ in $W^{1,p}_{\mathrm{loc}} \cap C^1_{\mathrm{loc}}$ for each fixed $(t, c) \in B$, so dominated convergence passes both $x$-integrals to $(0, \infty)$ and yields exact integral difference identities for $\log R(t_*, c_* + \eta) - \log R(t_*, c_*)$ and $\log R(t_*, c_*) - \log R(t_* - \eta, c_*)$ on $(0, \infty)$. Finally, for any $(t_n, c_n) \to (t, c)$ in $B$, Lemma \ref{lem:escape} gives $\lambda_{k,p}(Q_{t_n, c_n}) \to \lambda_{k,p}(Q_{t,c})$, the uniform energy and flux bounds of Lemma \ref{lem:variational} together with tightness from $\delta h$ identify every subsequential normalized mode limit with $u_k(Q_{t,c})$, and the uniform exponential tail bound passes the moments $\int_0^\infty h |u_k|^p\,dx$ and $\int_0^\infty V |u_k|^p\,dx$ continuously on $B$. Dividing the integral identities by $\eta \to 0^+$ therefore yields (15).

Taken together, Steps 1--3 justify both directional derivative formulas in (15) directly on $(0, \infty)$ without relying on unbounded-domain $C^1$ stability near finite walls. Since $\|u_1\|_p = \|u_2\|_p = 1$ and $\lambda_1 < \lambda_2$, we also have $\int_0^\infty F\,dx = \lambda_2^{-1} - \lambda_1^{-1} < 0$. $\square$

# Riccati lobe monotonicity and concave chord exclusion {#sec.lobe}

Fix $(t_*, c_*) \in (0, 1] \times [0, \infty)$ (allowing $c_* = 0$, i.e., $Q = t_* V$, and $Q = V$ when $(t_*, c_*) = (1, 0)$, as well as $c_* \ge \delta$) and write $Q = Q_{t_*, c_*}$. Normalize $u_1 > 0$ on $(0, \infty)$ and $u_2 > 0$ on $(0, x_0)$, $u_2 < 0$ on $(x_0, \infty)$, where $x_0$ is the unique interior zero of $u_2$. We establish that $F$ has the sign sequence $+, -, +$ with possible missing positive flanks, and satisfies $F(x) \ne 0$ outside isolated zeros on $(0, \infty)$.

```{=latex}
\begin{lemma}[Half-line Riccati lobe monotonicity]\label{lem:riccati}
```

For any $(t_*, c_*) \in (0, 1] \times [0, \infty)$, on the first lobe $(0, x_0)$, the ratio $u_2(x)/u_1(x)$ is strictly decreasing from $u_2(0)/u_1(0) \in (0, \infty)$ (Neumann) or $u_2'(0)/u_1'(0) \in (0, \infty)$ (Dirichlet) down to $0$ at $x_0$. On the second lobe $(x_0, \infty)$, $|u_2(x)|/u_1(x) = -u_2(x)/u_1(x)$ is strictly increasing. Consequently, the density difference $F(x) = |u_2(x)|^p/\lambda_2 - |u_1(x)|^p/\lambda_1$ changes sign at most twice on $(0, \infty)$ and vanishes at most once on $(0, x_0)$ and at most once on $(x_0, \infty)$ (with $F(x_0) = -u_1(x_0)^p/\lambda_1 < 0$): on $(0, \infty)$ either

1. two crossings $0 < a < b < \infty$ with $F \ge 0$ on $(0, a] \cup [b, \infty)$ and $F \le 0$ on $[a, b]$ ($F \ne 0$ on $(0, \infty) \setminus \{a, b\}$);
2. a single right crossing $0 < b < \infty$ with $F \le 0$ on $(0, b]$ and $F \ge 0$ on $[b, \infty)$ ($F \ne 0$ on $(0, \infty) \setminus \{b\}$);
3. a single left crossing $0 < a < \infty$ with $F \ge 0$ on $(0, a]$ and $F \le 0$ on $(a, \infty)$ ($F \ne 0$ on $(0, \infty) \setminus \{a\}$); or
4. $F < 0$ on $(0, \infty)$ (no crossing on $(0, \infty)$).

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.riccati
label: PROVED
-->

*Proof.* On any subinterval where $u_i \ne 0$, define the Riccati flux quotient $z_i = \phi_p(u_i')/\phi_p(u_i)$. Because $(u_2/u_1)' = (u_2' u_1 - u_2 u_1')/u_1^2$ and $(-u_2/u_1)' = (-u_2/u_1)(u_2'/u_2 - u_1'/u_1)$, while $\phi_p$ is strictly increasing, the sign of $(|u_2|/u_1)'$ agrees with $\mathrm{sgn}(z_2 - z_1)$ on both the positive lobe $(0, x_0)$ and the negative lobe $(x_0, \infty)$: $z_2 < z_1$ implies $|u_2|/u_1$ is strictly decreasing, and $z_2 > z_1$ implies $|u_2|/u_1$ is strictly increasing.

Differentiating $z_i = \phi_p(u_i') \phi_p(u_i)^{-1}$ using (1) yields the Riccati equation
$$z_i'(x) = Q(x) - \lambda_i - (p - 1)|z_i(x)|^q. \tag{20}$$
Whenever $z_1(x) = z_2(x)$ at an interior point $x$, subtracting (20) gives
$$(z_2 - z_1)'(x) = \lambda_1 - \lambda_2 < 0. \tag{21}$$
Hence $z_2 - z_1$ can cross zero at most once on any interval where both remain finite, and only from positive to negative!

On the first lobe $(0, x_0)$, we compare from $x = 0$:

- Under Neumann conditions $u_1'(0) = u_2'(0) = 0$ with $u_i(0) > 0$, we have $z_1(0) = z_2(0) = 0$, and integrating (20) from $0$ gives $(z_2 - z_1)'(0^+) = \lambda_1 - \lambda_2 < 0$, so $z_2(x) < z_1(x)$ for small $x > 0$.
- Under Dirichlet conditions $u_i(0) = 0$ with $u_i'(0) > 0$, write both modes in the $p$-angle coordinates (17) with $\theta_1(0) = \theta_2(0) = 0$ and $\theta_i'(0) = 1$. Subtracting (17) for $\theta_2$ and $\theta_1$, the angle difference $D(x) = \theta_2(x) - \theta_1(x)$ solves
  $$D'(x) = A(x) D(x) + \frac{\lambda_2 - \lambda_1}{p - 1}|S_p(\theta_2(x))|^p, \qquad D(0) = 0, \tag{22}$$
  where $A(x)$ is the bounded divided difference of $\theta \mapsto |C_p(\theta)|^q + \frac{\lambda_1 - Q(x)}{p-1}|S_p(\theta)|^p$ between $\theta_1(x)$ and $\theta_2(x)$ on any small interval $[0, x_1]$. Multiplying (22) by the positive integrating factor $\exp\bigl(-\int_0^x A(s)\,ds\bigr)$ shows $D(x) > 0$ (i.e., $\theta_2(x) > \theta_1(x)$) for all small $x > 0$, because $\lambda_2 > \lambda_1$ and $|S_p(\theta_2(x))|^p > 0$ on $(0, x_1]$. In $p$-angle coordinates, $Z(\theta) = C_p(\theta)/\phi_p(S_p(\theta))$ satisfies $Z'(\theta) = -(p - 1)/|S_p(\theta)|^p < 0$ on $(0, \pi_p)$ by (13), so $z_2(x) = Z(\theta_2(x)) < Z(\theta_1(x)) = z_1(x)$ for small $x > 0$.

By (21), $z_2 - z_1$ can never cross upward from negative to positive on $(0, x_0)$, so $z_2(x) < z_1(x)$ holds on the entire first lobe $(0, x_0)$. Therefore $|u_2|/u_1 = u_2/u_1$ decreases strictly from its positive limit at $0$ to $0$ at $x_0$.

On the second lobe $(x_0, \infty)$, let $u_{1,L}, u_{2,L}$ be the truncated modes on $[0, L]$ for large $L > x_{0,L}$. Near $L$, both $u_{1,L}(L) = u_{2,L}(L) = 0$ with $u_{1,L}'(L) < 0$ and $u_{2,L}'(L) > 0$. Reversing orientation via $\tilde{x} = L - x$, the modes $\tilde{u}_1(\tilde{x}) = u_{1,L}(L - \tilde{x})$ and $\tilde{u}_2(\tilde{x}) = -u_{2,L}(L - \tilde{x})$ both satisfy $\tilde{u}_i(0) = 0$ and $\tilde{u}_i'(0) > 0$ on $[0, L - x_{0,L})$ with $\lambda_{2,L} > \lambda_{1,L}$. Applying the same Dirichlet $p$-angle comparison from $\tilde{x} = 0$ shows $\tilde{z}_2(\tilde{x}) < \tilde{z}_1(\tilde{x})$ for small $\tilde{x} > 0$, hence $z_{2,L}(x) = -\tilde{z}_2(L - x) > -\tilde{z}_1(L - x) = z_{1,L}(x)$ near $x = L$. At any rightmost crossing $x_* \in (x_{0,L}, L)$ where $z_{2,L}(x_*) = z_{1,L}(x_*)$ with $z_{2,L} > z_{1,L}$ on $(x_*, L)$, we would have $(z_{2,L} - z_{1,L})'(x_*) \ge 0$, contradicting (21). Hence $z_{2,L}(x) > z_{1,L}(x)$ on the entire second lobe $(x_{0,L}, L)$. Since $u_2'(x_0) < 0$, $C^1_{\mathrm{loc}}$ convergence gives $x_{0,L} \to x_0$ and passing $L \to \infty$ via Lemma \ref{lem:variational} yields $z_2(x) \ge z_1(x)$ on $(x_0, \infty)$; moreover, equality at any interior point $x \in (x_0, \infty)$ is ruled out because $x$ would be a local minimum of $z_2 - z_1$ with $(z_2 - z_1)'(x) = 0$, contradicting (21). Thus $z_2(x) > z_1(x)$ on $(x_0, \infty)$, so $|u_2|/u_1$ is strictly increasing on $(x_0, \infty)$.

Finally, write $F(x) = u_1(x)^p \bigl( (|u_2(x)|/u_1(x))^p / \lambda_2 - 1/\lambda_1 \bigr)$. Because $|u_2|/u_1$ is strictly decreasing on $(0, x_0)$ and strictly increasing on $(x_0, \infty)$, while $F(x_0) = -u_1(x_0)^p/\lambda_1 < 0$, $F$ can cross zero at most once on $(0, x_0)$ (from $+$ to $-$, at a point $a > 0$) and at most once on $(x_0, \infty)$ (from $-$ to $+$, at a point $b > x_0$), remaining nonzero elsewhere on $(0, \infty)$. If $|u_2|/u_1 \le (\lambda_2/\lambda_1)^{1/p}$ near $0$ (including equality at $x = 0$ under Neumann, since $|u_2|/u_1$ decreases strictly for $x > 0$) and does not rise above it on $(x_0, \infty)$, then $F < 0$ on all of $(0, \infty)$. This gives precisely alternatives 1--4. $\square$

We now combine the moment signs $M_0 = \int_0^\infty F\,dx < 0$, $X = \int_0^\infty h F\,dx \le 0$, and $Y = \int_0^\infty V F\,dx \ge 0$ with concavity and monotonicity of $G$ to rule out every non-proportional $V$.

```{=latex}
\begin{lemma}[Concave chord moment exclusion]\label{lem:chord}
```

Let $h(x) = x^\alpha$ ($\alpha > 0$) and $V(x) = G(h(x))$ satisfy hypotheses 1--3 of Theorem \ref{thm:main}, and suppose $F \in L^1(0, \infty)$ satisfies $h F, V F \in L^1(0, \infty)$, $M_0 = \int_0^\infty F\,dx < 0$, $X = \int_0^\infty h F\,dx \le 0$, one of the four sign patterns in Lemma \ref{lem:riccati}, and $F \ne 0$ almost everywhere on $(0, \infty)$ in Cases 1 and 2. If $V$ is not identically $c h$ ($c > 0$) on $(0, \infty)$, then
$$Y = \int_0^\infty V(x) F(x)\,dx < 0. \tag{23}$$

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.chord
label: PROVED
-->

*Proof.* Note first that because $G : [0, \infty) \to [0, \infty)$ is concave, nondecreasing, $G(0) = 0$, and $\lim_{y \to \infty} G(y) = \infty$, there exists $y_1 > 0$ with $G(y_1) > 0$. Concavity between $0$ and $y_1$ gives $G(y) \ge (y/y_1) G(y_1) > 0$ for $0 < y < y_1$, and monotonicity gives $G(y) \ge G(y_1) > 0$ for $y \ge y_1$, so $V(x) > 0$ for every $x > 0$. We check each of the four sign patterns of Lemma \ref{lem:riccati}:

- **Case 1 (two crossings $0 < a < b < \infty$).** Set $y_a = h(a) > 0$ and $y_b = h(b) > y_a$, and form the secant chord $L_{\mathrm{sec}}(y) = s y + d$ through $(y_a, G(y_a))$ and $(y_b, G(y_b))$, with slope $s = (G(y_b) - G(y_a))/(y_b - y_a) \ge 0$ by monotonicity and intercept $d = G(y_a) - s y_a \ge 0$ by concavity through $(0, 0)$ (since $G(y_a) \ge (y_a/y_b) G(y_b) + (1 - y_a/y_b) G(0) = (y_a/y_b) G(y_b)$). By concavity of $G$ on $[0, \infty)$, $G(y) \ge L_{\mathrm{sec}}(y)$ on $[y_a, y_b]$ (where $F \le 0$) and $G(y) \le L_{\mathrm{sec}}(y)$ on $[0, y_a] \cup [y_b, \infty)$ (where $F \ge 0$). Thus
  $$\bigl(V(x) - s h(x) - d\bigr) F(x) \le 0 \qquad \text{for all } x > 0. \tag{24}$$
  Integrating (24) gives $Y \le s X + d M_0 \le 0$. If $d > 0$, then $d M_0 < 0$ already forces $Y < 0$. If $d = 0$, then $G$ cannot coincide with $s y$ on all of $(0, \infty)$ because $V \ne s h$ on $(0, \infty)$; since $G$ and $s y$ are continuous on $(0, \infty)$ and $F \ne 0$ almost everywhere on $(0, \infty)$, the strict inequality $(V - s h) F < 0$ holds on a set of positive measure, forcing $Y < s X \le 0$.
- **Case 2 (right crossing only, $0 < b < \infty$).** Apply the same chord construction with $y_a = 0$ and $y_b = h(b) > 0$, giving $s = G(y_b)/y_b > 0$ and $d = G(0) = 0$. Concavity again gives $G(y) \ge s y$ on $[0, y_b]$ (where $F \le 0$) and $G(y) \le s y$ on $[y_b, \infty)$ (where $F \ge 0$), so $(V - s h)F \le 0$ everywhere on $(0, \infty)$ and strictly negative on a set of positive measure since $V \ne s h$ on $(0, \infty)$ and $F \ne 0$ almost everywhere. Hence $Y < s X \le 0$.
- **Case 3 (left crossing only, $0 < a < \infty$).** Because $V$ is nondecreasing on $(0, \infty)$ and $V(x) > 0$ for all $x > 0$, we have $V(a) > 0$ and $(V(x) - V(a)) F(x) \le 0$ on $(0, \infty)$ (since $V(x) \le V(a)$ on $(0, a]$ where $F \ge 0$, and $V(x) \ge V(a)$ on $(a, \infty)$ where $F \le 0$), yielding $Y \le V(a) M_0 < 0$.
- **Case 4 ($F < 0$ on $(0, \infty)$, covering a missing left flank as well as $a = 0$).** Since $V > 0$ on $(0, \infty)$, $F \le 0$ on $(0, \infty)$, and $\int_0^\infty F\,dx < 0$, we immediately have $Y = \int_0^\infty V F\,dx < 0$.

Under the explicit measurable positive-measure mismatch hypothesis when $d = 0$, Cases 1 and 2 are formally verified in Lean 4 as `concave_moment_strict`, and Case 3 (including the stronger $a = 0$ endpoint statement on $[0, \infty)$) is verified as `left_only_strict`. $\square$

Figure \ref{fig:concave_chord} illustrates the mechanism of Lemma \ref{lem:chord} for $V(x) = \sqrt{x}$ ($G(y) = \sqrt{y}$, $\alpha = 1$, $p = 2$, Dirichlet condition).

![Geometric mechanism of the concave chord exclusion for $V(x) = \sqrt{x}$ ($p = 2$, Dirichlet). Left: normalized density difference $F(x)$ shaded green on $F \ge 0$ and orange on $F < 0$. Right: concave $G(y) = \sqrt{y}$ versus its secant chord $L_{\mathrm{sec}}(y)$, showing $(V - s h - d)F \le 0$ pointwise.\label{fig:concave_chord}](figures/fig2_concave_chord_and_flanks.png){width=94%}

<!-- audio-description
Figure 2 has two panels for V(x) = sqrt(x) at p = 2 under Dirichlet boundary conditions. Left panel: F(x) dips negative on a core region shaded translucent orange and crosses zero at the marked point b to a positive right flank shaded translucent green. Right panel: G(y) = sqrt(y) (blue solid) and the dashed orange secant line L_sec(y) = sy + d intersect at (0, 0) and (h(b), V(b)), with G >= L_sec on the interior shaded orange and G <= L_sec on the exterior shaded green.
-->

Notice that the secant alignment in Lemma \ref{lem:chord} requires no smoothness beyond continuity of $G$ on $(0, \infty)$, so it applies identically to corners such as $\min(y, 1.5 + 0.1 y)$ and right-trace endpoint jumps $G(0^+) > 0$. It remains to remove the auxiliary regularization $\delta h$ and settle equality rigidity at $(1, 0)$.

# Passage to delta = 0, equality rigidity, and Airy specialization {#sec.rigidity}

We now complete the proof of Theorem \ref{thm:main} by passing $\delta \to 0$, proving equality rigidity at $(t, c) = (1, 0)$, and evaluating the $\alpha = 1, p = 2$ Airy maxima.

*Proof of Theorem \ref{thm:main}.* First assume $V$ is not of the form $c x^\alpha$ ($c > 0$) on $(0, \infty)$. For any $\delta > 0$, if $R(V + \delta h) > R(h)$, then Lemma \ref{lem:escape} yields a strip maximizer $(t_*, c_*)$ with $t_* \in (0, 1]$ and $c_* \ge \delta$ satisfying $X \le 0$ and $Y \ge 0$ by Lemma \ref{lem:pangle}. Since $t_* > 0$, the potential $Q_{t_*, c_*} = t_* V + c_* h$ inherits the hypotheses of Lemma \ref{lem:riccati}, so $F$ obeys one of the four sign patterns. Lemma \ref{lem:chord} then forces $Y < 0$, contradicting $Y \ge 0$. Hence
$$R(V + \delta h) \le R(h) \qquad \text{for every } \delta > 0. \tag{25}$$

To pass $\delta \to 0^+$, fix $k \in \{1, 2\}$. Because $V(x) + \delta h(x) \ge V(x)$, variational monotonicity gives $\lambda_{k,p}(V + \delta h) \ge \lambda_{k,p}(V)$. Conversely, for any $\varepsilon > 0$, Lemma \ref{lem:variational} gives compactly supported trials: a single cutoff $\eta_L u_1$ for $k = 1$, and zero-extended cutoffs of the two disjoint lobes of $u_2$ (which lie in $\mathcal{W}_V$, though generally not $C^1$ across the boundary of the cutoff) for $k = 2$, whose Rayleigh quotients on $V$ lie within $\varepsilon/2$ of $\lambda_{k,p}(V)$. Since $h$ is bounded on each compact support, choosing $\delta > 0$ small enough ensures $\lambda_{k,p}(V + \delta h) \le \lambda_{k,p}(V) + \varepsilon$. Hence $\lim_{\delta \to 0^+} \lambda_{k,p}(V + \delta h) = \lambda_{k,p}(V)$ for $k = 1, 2$, even when $G(y)$ grows arbitrarily slowly (such as $\log(1 + y)$). Passing $\delta \to 0^+$ in (25) establishes $R(V) \le R(h)$.

To prove equality rigidity, suppose $R(V) = R(h)$ while $V$ is not identically $c h$ ($c > 0$) on $(0, \infty)$. Consider $Q_{t,c} = t V + c h$ on $U = [1 - \varepsilon_0, 1] \times [0, \varepsilon_0]$ with $0 < \varepsilon_0 < 1/2$. All $(t, c) \in U$ are bounded below by the confining potential $(1 - \varepsilon_0)V$, whose positive ground state bounds $\lambda_{1,p}(Q_{t,c}; L)$ away from zero, while fixed compactly supported trial functions yield a uniform upper bound $\Lambda_0$ across $(t, c) \in U$ and large $L$. Because $V(x) \to \infty$, there exists a uniform turning radius $R_0 \ge 1$ such that
$$(1 - \varepsilon_0) V(x) - \Lambda_0 \ge 1 \qquad \text{for all } x \ge R_0. \tag{26}$$
Since no final lobe can sit inside $[R_0, L]$ with Rayleigh quotient below $\Lambda_0$, the interior node of $u_{2,L}$ stays inside $(0, R_0)$ and the uniform derivative bound gives a uniform constant $C_1$ with $|u_{k,L}(R_0)| \le C_1$ for all $(t, c) \in U$ and large $L$. Comparing against $C_1 e^{-\kappa(x - R_0)}$ with $(p - 1)\kappa^p = 1$ yields the uniform exponential tail decay $|u_{k,L}(x)| \le C_1 e^{-\kappa(x - R_0)}$ on $[R_0, L]$. Consequently $h |u_{k,L}|^p$ and $V |u_{k,L}|^p$ are uniformly dominated by an $L^1(0, \infty)$ exponential bound across $U$ and large $L$.

Along $t = 1, c \to 0^+$, monotonicity $V + c h \ge V$ and compactly supported trials give $\lambda_{k,p}(V + c h) \to \lambda_{k,p}(V)$ as $c \to 0^+$; together with tightness from $(1 - \varepsilon_0)V$, local flux compactness, and simplicity of $\lambda_{k,p}(V)$, normalized modes converge $u_k(V + c h) \to u_k(V)$ in $C^1_{\mathrm{loc}}([0, \infty))$, so dominated convergence renders the moments $\int_0^\infty h |u_k(V + ch)|^p\,dx$ continuous down to $c = 0$. Passing $L \to \infty$ in the integrated $p$-angle formula (19) on $[0, \eta]$ at $t = 1$, dividing by $\eta \to 0^+$, and using (25) ($R(V + c h) \le R(h) = R(V)$ for $c > 0$) establishes
$$D_c^+ \log R(V + c h)\big|_{c = 0} = \int_0^\infty h(x) F_V(x)\,dx \le 0, \tag{27}$$
where $F_V$ is the density difference (14) for $V$. Meanwhile, along $c = 0$ with $t \in [1 - \varepsilon_0, 1]$, we may apply the already proved inequality (since $t G$ also satisfies hypotheses 1--3 for every $t > 0$) to obtain $R(t V) \le R(h) = R(V)$. As $t \to 1^-$, $t V \le V$ and $(1 - t)V$ relative form comparison against $(1 - \varepsilon_0)V$ (together with tightness and flux compactness) yield $\lambda_{k,p}(t V) \to \lambda_{k,p}(V)$ and $u_k(t V) \to u_k(V)$ in $C^1_{\mathrm{loc}}([0, \infty))$. Passing $L \to \infty$ in the integrated $t$-equation (19) on $[1 - \eta, 1]$ at $c = 0$ and letting $\eta \to 0^+$ via dominated convergence gives
$$D_t^- \log R(t V)\big|_{t = 1} = \int_0^\infty V(x) F_V(x)\,dx \ge 0. \tag{28}$$
Applying Lemma \ref{lem:riccati} and Lemma \ref{lem:chord} directly to $Q = V$ (since $M_0 < 0$, $X_V \le 0$, $F_V \ne 0$ almost everywhere on $(0, \infty)$, and $V$ is not proportional to $h$) forces $\int_0^\infty V F_V\,dx < 0$, contradicting (28). Thus $R(V) = R(h)$ occurs if and only if $V = c h$ for some $c > 0$.

Finally, at $\alpha = 1$ and $p = 2$, the reference equation $-u'' + x u = \lambda u$ is solved in terms of the recessive Airy function $u(x) = \mathrm{Ai}(x - \lambda)$ (since $\mathrm{Bi}(x - \lambda)$ grows superexponentially as $x \to \infty$). Under Dirichlet $u(0) = 0$, $\mathrm{Ai}(-\lambda) = 0$ gives $\lambda_{k,2}(x) = |a_k|$, so $R(x) = |a_2|/|a_1| \approx 1.74840104686512817$, and under Neumann $u'(0) = 0$, $\mathrm{Ai}'(-\lambda) = 0$ gives $\lambda_{k,2}(x) = |a'_k|$, so $R(x) = |a'_2|/|a'_1| \approx 3.18828032051225961$. This completes the proof of Theorem \ref{thm:main}. $\square$

# Formal verification and numerical checks {#sec.checks}

## Lean 4 verification {#sec.lean}

The directory `lean/` contains a standalone Lean 4 project (`leanprover/lean:v4.36.0`, Mathlib `v4.36.0`) whose proof module `lean/HalfLineConcave/Basic.lean` builds with zero `sorry`, zero `native_decide`, and only the standard axioms `[propext, Classical.choice, Quot.sound]`, verified by `lake env lean AxiomsCheck.lean`, `lake env leanchecker HalfLineConcave.Basic`, and `lean-challenge-check` against the statement-stub file `lean/Challenge.lean`:

- `HalfLineConcave.concave_moment_strict`: derives nonnegativity of the concave chord slope $s \ge 0$ and intercept $d \ge 0$, the pointwise alignment $(G(h x) - (s h(x) + d)) F(x) \le 0$ for both two-crossing and right-only flank patterns, and strict negativity $\int G(h) F \, d\mu < 0$ whenever $d > 0$ or strict mismatch holds on a measurable set of positive measure.
- `HalfLineConcave.left_only_strict`: proves $\int_{[0, \infty)} Q F \, dx < 0$ for every $a \ge 0$ (including $a = 0$ via nullity of $\{0\}$) from monotonicity and positivity of $Q = G \circ h$ on $(0, \infty)$.
- `HalfLineConcave.strip_max_exclusion`: proves via compact-rectangle maximization on $[0, 1] \times [\delta, M]$ and one-sided slope limits that any violation $R(t_0, c_0) > R_0$ forces a point $(t_*, c_*)$ with $t_* > 0$, $c_* \ge \delta$, $X(t_*, c_*) \le 0$, and $Y(t_*, c_*) \ge 0$ (instantiated in Lemma \ref{lem:escape} for $\log R$ and $\log R_0$, or equivalently by scaling $X, Y$ by $R > 0$).

The analytic spectral and ODE arguments of Sections \ref{sec.variational}--\ref{sec.rigidity} (variational existence, nodal splitting, $p$-angle shooting derivatives, Riccati lobe monotonicity, and $\delta \to 0$ exponential tail passage) are proved in prose in this paper and are not formalized in Lean 4.

## Pure-Python numerical checks {#sec.numerics}

The scripts in `code/` provide independent pure-Python verification using `mpmath` (`dps = 50`), `numpy`, and `matplotlib` (with zero `scipy` dependency) via fixed-step RK4 shooting on $(0, L)$. These finite-range calculations are consistency checks and not part of any proof. Table \ref{tab:checks} summarizes the 18-triple sweep across $(\alpha, p, \mathrm{bc}) \in \{0.5, 1.0, 1.5\} \times \{1.5, 2.0, 2.5\} \times \{\mathrm{D}, \mathrm{N}\}$ and three representative concave transforms $G_1(y) = y^{0.6}$, $G_2(y) = \log(1 + y)$, and $G_3(y) = \min(y, 1.5 + 0.1 y)$.

| $\alpha$ | $p$ | BC | $R(x^\alpha)$ | $R(G_1(x^\alpha))$ | $R(G_2(x^\alpha))$ | $R(G_3(x^\alpha))$ |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| $0.5$ | $1.5$ | D | $1.344800$ | $1.216654$ | $1.211504$ | $1.088702$ |
| $0.5$ | $1.5$ | N | $1.801678$ | $1.493166$ | $1.529532$ | $1.493073$ |
| $0.5$ | $2.0$ | D | $1.391217$ | $1.237858$ | $1.233129$ | $1.087126$ |
| $0.5$ | $2.0$ | N | $2.085789$ | $1.637336$ | $1.706852$ | $1.721475$ |
| $0.5$ | $2.5$ | D | $1.424308$ | $1.252561$ | $1.249707$ | $1.091409$ |
| $0.5$ | $2.5$ | N | $2.341198$ | $1.757799$ | $1.865410$ | $1.952562$ |
| $1.0$ | $1.5$ | D | $1.614338$ | $1.404264$ | $1.359705$ | $1.206605$ |
| $1.0$ | $1.5$ | N | $2.470117$ | $1.947596$ | $1.969705$ | $1.789447$ |
| $1.0$ | $2.0$ | D | $1.748401$ | $1.465841$ | $1.404175$ | $1.205998$ |
| $1.0$ | $2.0$ | N | $3.188280$ | $2.311246$ | $2.378235$ | $2.140702$ |
| $1.0$ | $2.5$ | D | $1.853090$ | $1.510506$ | $1.439723$ | $1.203985$ |
| $1.0$ | $2.5$ | N | $3.939449$ | $2.649464$ | $2.791102$ | $2.533474$ |
| $1.5$ | $1.5$ | D | $1.824068$ | $1.565726$ | $1.477815$ | $1.346899$ |
| $1.5$ | $1.5$ | N | $2.992297$ | $2.348677$ | $2.336165$ | $2.125693$ |
| $1.5$ | $2.0$ | D | $2.062582$ | $1.680281$ | $1.542298$ | $1.375054$ |
| $1.5$ | $2.0$ | N | $4.172202$ | $2.974769$ | $2.979321$ | $2.635829$ |
| $1.5$ | $2.5$ | D | $2.265649$ | $1.768104$ | $1.593957$ | $1.392154$ |
| $1.5$ | $2.5$ | N | $5.552285$ | $3.612354$ | $3.683952$ | $3.219684$ |

: RK4 half-line shooting check across all 18 triples $(\alpha, p, \mathrm{bc})$ with $G_1(y) = y^{0.6}$, $G_2(y) = \log(1 + y)$, and $G_3(y) = \min(y, 1.5 + 0.1 y)$. Every concave-transformed ratio lies strictly below $R(x^\alpha)$.\label{tab:checks}

At $\alpha = 1$ and $p = 2$, a separate RK4 check at $L = 35$ with requested step $h = 0.015$ matches the 50-digit `mpmath` Airy values $|a_2|/|a_1| = 1.74840104686512817\dots$ and $|a'_2|/|a'_1| = 3.18828032051225960\dots$ to within $2.42 \times 10^{-9}$ and $2.76 \times 10^{-9}$ (Table \ref{tab:checks} uses $L = 35, h = 0.02$ for the $x^\alpha$ reference, $L = 55, h = 0.025$ for $G_1$, and $L = 75, h = 0.025$ for $G_2$ and $G_3$).

Additional boundary-hypothesis checks in the Python suite confirm strict ratio compression for right-trace endpoint jumps ($0.5$, $2.0$, and $5.0$), dilation invariance across amplitude scales ($0.25$, $1.0$, and $4.0$), extreme nonlinear exponents ($1.2$ and $4.0$) and power exponents ($0.25$ and $2.5$), as well as negative total mass and bounded crossing counts for flank profiles. Figure \ref{fig:power_sweep} illustrates the dependence of the eigenvalue ratio on the operator exponent at unit power.

![Eigenvalue ratio $\lambda_{2,p}(V)/\lambda_{1,p}(V)$ versus $p \in [1.25, 3.0]$ at $\alpha = 1$ under Dirichlet (left) and Neumann (right) conditions. All concave curves ($x^{0.6}$, $\min(x, 1.5 + 0.1x)$, $\log(1 + x)$) remain strictly below the pure linear reference $x$, which passes through the Airy ratios at $p = 2$.\label{fig:power_sweep}](figures/fig3_power_ratio_sweep.png){width=94%}

<!-- audio-description
Figure 3 shows two side-by-side plots of lambda_{2,p}/lambda_{1,p} versus exponent p from 1.25 to 3.0 for alpha = 1. Left panel (Dirichlet) and right panel (Neumann) each display four curves: solid blue (linear x, highest and monotonically increasing), dashed orange (x^0.6), dash-dotted green (min(x, 1.5+0.1x)), and dotted purple (log(1+x)), with all three concave curves lying strictly below the linear reference across p in [1.25, 3.0]. An orange dot at p = 2 marks the exact Airy ratio on the blue reference curve with an attached arrow label.
-->

Across all sampled values of $p \in [1.25, 3.0]$, the concave transforms remain well below the pure linear ceiling; under Dirichlet conditions, the piecewise-linear knee $G_3(y) = \min(y, 1.5 + 0.1 y)$ even dips slightly from $1.206605$ at $p = 1.5$ to $1.203985$ at $p = 2.5$ while still obeying the universal bound. These sweeps corroborate the analytical strip-maximization proof across both left boundary conditions.

# Concluding remarks {#sec.concluding}

By replacing finite-interval truncations with direct half-line strip maximization on $(0, \infty)$, the upper bound $\lambda_{2,p}(G(x^\alpha))/\lambda_{1,p}(G(x^\alpha)) \le \lambda_{2,p}(x^\alpha)/\lambda_{1,p}(x^\alpha)$ bypasses the finite-box ceilings $2^p$ and $3^p$ ($4$ and $9$ at $p = 2$) and holds unconditionally across all $\alpha > 0$, all $1 < p < \infty$, and both Dirichlet and Neumann conditions at the origin, with strict inequality except for pure power multiples $c x^\alpha$. Potentials that are non-monotone, bounded at infinity, or not built from a fixed power $x^\alpha$ lie outside the scope of Theorem \ref{thm:main}.

# Code and data {#sec.code}

This archive contains the Lean 4 project in `lean/`, the pure-Python verification and figure scripts in `code/`, archived logs and checksums in `results/`, publication figures in `figures/`, and a companion introduction in `intro/`. The code and data are archived at https://github.com/mik-tf/half-line-plaplacian-concave-power-ratio-upper-bound (DOI: 10.5281/zenodo.25822310).

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to Mark S. Ashbaugh and Rafael D. Benguria, whose foundational comparison methods for Sturm-Liouville eigenvalue ratios in *Optimal bounds for ratios of eigenvalues of one-dimensional Schrödinger operators with Dirichlet boundary conditions and positive potentials* and *Optimal lower bound for the gap between the first two eigenvalues of one-dimensional Schrödinger operators with symmetric single-well potentials* [AB89a; AB89b] are the starting point of the half-line ratio analysis in this work.

# Use of AI {#sec.ai .unnumbered}

ChatGPT (OpenAI), Gemini (Google), Grok (xAI) and Qwen (Alibaba) were used in December 2026, under the author's direction, for exploratory computation, derivations, Lean 4 formalization, code, checks, literature search and drafting.

# References {#sec.refs .unnumbered}

- **[AB89a]** M. S. Ashbaugh, R. D. Benguria, *Optimal bounds for ratios of eigenvalues of one-dimensional Schrödinger operators with Dirichlet boundary conditions and positive potentials*, Comm. Math. Phys. **124** (1989), no. 3, 403-415, doi:10.1007/BF01219657.
- **[AB89b]** M. S. Ashbaugh, R. D. Benguria, *Optimal lower bound for the gap between the first two eigenvalues of one-dimensional Schrödinger operators with symmetric single-well potentials*, Proc. Amer. Math. Soc. **105** (1989), no. 2, 419-424, doi:10.1090/S0002-9939-1989-0942630-X.
- **[BL06]** R. D. Benguria, H. Linde, *A second eigenvalue bound for the Dirichlet Schrödinger operator*, Comm. Math. Phys. **267** (2006), no. 3, 741-755, doi:10.1007/s00220-006-0041-1, arXiv:math-ph/0511032.
- **[HK05]** M. Horváth, M. Kiss, *A bound for ratios of eigenvalues of Schrödinger operators on the real line*, Discrete Contin. Dyn. Syst., Suppl. (2005), 403-409, https://math.bme.hu/~horvath/publikaciok/ratiosofeigenvaluesrealline.pdf.
- **[HK06]** M. Horváth, M. Kiss, *A bound for ratios of eigenvalues of Schrödinger operators with single-well potentials*, Proc. Amer. Math. Soc. **134** (2006), no. 5, 1425-1434, doi:10.1090/S0002-9939-05-08100-1.
- **[Hua99]** M.-J. Huang, *On the eigenvalue ratio for vibrating strings*, Proc. Amer. Math. Soc. **127** (1999), no. 6, 1805-1813, doi:10.1090/S0002-9939-99-05015-7.
- **[Lav94]** R. Lavine, *The eigenvalue gap for one-dimensional convex potentials*, Proc. Amer. Math. Soc. **121** (1994), no. 3, 815-821, doi:10.2307/2160281.
