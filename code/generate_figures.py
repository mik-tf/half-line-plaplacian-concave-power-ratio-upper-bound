"""Generate publication-quality figures for the half-line p-Laplacian concave ratio paper."""

import math
import sys
from pathlib import Path
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common  # noqa: E402

PAPER_DIR = Path(__file__).resolve().parent.parent
FIG_DIR = PAPER_DIR / "figures"

# Okabe-Ito colorblind-safe palette
C_BLUE = "#0072B2"
C_ORANGE = "#D55E00"
C_GREEN = "#009E73"
C_PURPLE = "#CC79A7"
C_SKY = "#56B4E9"
C_GRAY = "#4D4D4D"


def setup_style() -> None:
    plt.rcParams.update(
        {
            "font.family": "serif",
            "font.size": 10,
            "axes.labelsize": 10.5,
            "axes.titlesize": 11,
            "legend.fontsize": 9,
            "xtick.labelsize": 9.5,
            "ytick.labelsize": 9.5,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "figure.dpi": 200,
        }
    )


def save_both(fig: plt.Figure, stem: str) -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG_DIR / f"{stem}.png", dpi=300, bbox_inches="tight")
    fig.savefig(FIG_DIR / f"{stem}.pdf", bbox_inches="tight")
    plt.close(fig)


def make_fig1_finite_vs_halfline(airy: dict) -> None:
    Ls = np.array([0.25, 0.4, 0.6, 0.85, 1.15, 1.5, 2.0, 2.7, 3.5, 4.5, 6.0, 8.0, 11.0, 15.0])
    r_D = []
    r_N = []
    for L in Ls:
        h = min(0.015, float(L) / 220.0)
        l1d, l2d = common.find_first_two_eigenvalues(2.0, lambda x: x, bc="D", L=float(L), h=h)
        l1n, l2n = common.find_first_two_eigenvalues(2.0, lambda x: x, bc="N", L=float(L), h=h)
        r_D.append(l2d / l1d)
        r_N.append(l2n / l1n)

    airy_d = airy["dirichlet_float"]
    airy_n = airy["neumann_float"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0), constrained_layout=True)

    # Panel A: Dirichlet
    ax1.plot(Ls, r_D, color=C_BLUE, lw=2.0, marker="o", ms=3.5, label=r"Finite box $R_{[0,L]}(x)$")
    ax1.axhline(airy_d, color=C_ORANGE, ls="--", lw=1.6, label=rf"Airy limit $|a_2|/|a_1| \approx {airy_d:.4f}$")
    ax1.axhline(4.0, color=C_GRAY, ls=":", lw=1.2, label=r"Free Dirichlet ratio $4$")
    ax1.fill_between(Ls, airy_d, np.maximum(r_D, airy_d), color=C_ORANGE, alpha=0.16)
    ax1.annotate(
        r"Exceeds Airy for small $L$",
        xy=(0.85, r_D[3]),
        xytext=(3.2, 3.25),
        arrowprops=dict(arrowstyle="->", color=C_ORANGE, lw=1.0),
        fontsize=9,
        color=C_ORANGE,
    )
    ax1.set_title("Dirichlet $u(0) = 0$ ($p = 2, V(x) = x$)")
    ax1.set_xlabel("Truncation wall $L$")
    ax1.set_ylabel(r"Ratio $\lambda_2/\lambda_1$")
    ax1.set_xlim(0.0, 15.5)
    ax1.set_ylim(1.4, 4.35)
    ax1.legend(loc="upper right", frameon=True, framealpha=0.9)

    # Panel B: Neumann
    ax2.plot(Ls, r_N, color=C_BLUE, lw=2.0, marker="o", ms=3.5, label=r"Finite box $R_{[0,L]}(x)$")
    ax2.axhline(airy_n, color=C_ORANGE, ls="--", lw=1.6, label=rf"Airy limit $|a'_2|/|a'_1| \approx {airy_n:.4f}$")
    ax2.axhline(9.0, color=C_GRAY, ls=":", lw=1.2, label=r"Free mixed ratio $9$")
    ax2.fill_between(Ls, airy_n, np.maximum(r_N, airy_n), color=C_ORANGE, alpha=0.16)
    ax2.annotate(
        r"Exceeds Airy for small $L$",
        xy=(0.85, r_N[3]),
        xytext=(3.4, 7.1),
        arrowprops=dict(arrowstyle="->", color=C_ORANGE, lw=1.0),
        fontsize=9,
        color=C_ORANGE,
    )
    ax2.set_title("Neumann $u'(0) = 0$ ($p = 2, V(x) = x$)")
    ax2.set_xlabel("Truncation wall $L$")
    ax2.set_ylabel(r"Ratio $\lambda_2/\lambda_1$")
    ax2.set_xlim(0.0, 15.5)
    ax2.set_ylim(2.6, 9.6)
    ax2.legend(loc="upper right", frameon=True, framealpha=0.9)

    save_both(fig, "fig1_finite_vs_halfline")


def make_fig2_concave_chord_and_flanks() -> None:
    p = 2.0
    alpha = 1.0
    G_fn = lambda y: math.sqrt(y)
    L = 32.0
    h = 0.015
    l1, l2 = common.find_first_two_eigenvalues(p, lambda x: G_fn(x), bc="D", L=L, h=h)
    xs, u1, _ = common.integrate_mode_clean(p, lambda x: G_fn(x), "D", L, l1, mode_index=1, h=h)
    _, u2, _ = common.integrate_mode_clean(p, lambda x: G_fn(x), "D", L, l2, mode_index=2, h=h)
    F = (u2 ** 2) / l2 - (u1 ** 2) / l1

    # Find interior crossings where |F| is non-negligible (avoid far-tail rounding crossings)
    crossings = []
    for i in range(5, len(xs)):
        if xs[i] > 10.0:
            break
        if F[i - 1] * F[i] <= 0.0 and (abs(F[i - 1]) > 1e-5 or abs(F[i]) > 1e-5):
            t = abs(F[i - 1]) / (abs(F[i - 1]) + abs(F[i]) + 1e-30)
            crossings.append(float(xs[i - 1] + t * (xs[i] - xs[i - 1])))
            if len(crossings) == 2:
                break

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0), constrained_layout=True)

    # Panel A: Lobe density difference F(x)
    mask_plot = xs <= 14.0
    xp = xs[mask_plot]
    Fp = F[mask_plot]
    ax1.axhline(0.0, color=C_GRAY, lw=1.0)
    ax1.plot(xp, Fp, color=C_BLUE, lw=2.0, label=r"$F(x) = u_2^2/\lambda_2 - u_1^2/\lambda_1$")
    ax1.fill_between(xp, 0.0, Fp, where=(Fp >= 0.0), color=C_GREEN, alpha=0.20, label=r"$F \geq 0$ flank")
    ax1.fill_between(xp, 0.0, Fp, where=(Fp < 0.0), color=C_ORANGE, alpha=0.20, label=r"$F < 0$ core")

    if len(crossings) >= 2:
        a, b = crossings[0], crossings[1]
        ax1.plot([a, b], [0.0, 0.0], "o", color=C_GRAY, ms=5.0, zorder=5)
        ax1.annotate("$a$", xy=(a, 0.0), xytext=(a - 0.55, 0.032),
                     arrowprops=dict(arrowstyle="->", color=C_GRAY, lw=0.9), fontsize=10)
        ax1.annotate("$b$", xy=(b, 0.0), xytext=(b + 0.55, 0.032),
                     arrowprops=dict(arrowstyle="->", color=C_GRAY, lw=0.9), fontsize=10)
    elif len(crossings) == 1:
        b = crossings[0]
        a = 0.0
        ax1.plot([b], [0.0], "o", color=C_GRAY, ms=5.0, zorder=5)
        ax1.annotate("$b$", xy=(b, 0.0), xytext=(b - 0.9, 0.042),
                     arrowprops=dict(arrowstyle="->", color=C_GRAY, lw=0.9), fontsize=10)
    else:
        raise RuntimeError("Failed to detect interior crossing of F(x) for Figure 2")

    ax1.set_title(r"Normalized density difference $F(x)$ ($V(x) = \sqrt{x}$)")
    ax1.set_xlabel("$x$")
    ax1.set_ylabel("$F(x)$")
    ax1.set_xlim(0.0, 14.0)
    ax1.legend(loc="lower right", frameon=True, framealpha=0.9)

    # Panel B: Concave chord alignment
    ys = np.linspace(0.0, 10.0, 400)
    Gs = np.sqrt(ys)
    ya = a
    yb = b
    if ya < 0.05:
        ya = 0.0
    s = (math.sqrt(yb) - math.sqrt(ya)) / (yb - ya)
    d = math.sqrt(ya) - s * ya
    Ls_line = s * ys + d

    ax2.plot(ys, Gs, color=C_BLUE, lw=2.1, label=r"Concave $G(y) = \sqrt{y}$")
    ax2.plot(ys, Ls_line, color=C_ORANGE, ls="--", lw=1.8, label=r"Chord $L_{\mathrm{sec}}(y) = sy + d$")
    ax2.fill_between(ys, Ls_line, Gs, where=(Gs >= Ls_line), color=C_ORANGE, alpha=0.15,
                     label=r"Interior ($F<0$): $G \geq L_{\mathrm{sec}}$")
    ax2.fill_between(ys, Gs, Ls_line, where=(Gs < Ls_line), color=C_GREEN, alpha=0.15,
                     label=r"Exterior ($F\geq 0$): $G \leq L_{\mathrm{sec}}$")
    ax2.plot([ya, yb], [math.sqrt(ya), math.sqrt(yb)], "o", color=C_GRAY, ms=5.0, zorder=5)
    if ya > 0.0:
        ax2.annotate(r"$(h(a), V(a))$", xy=(ya, math.sqrt(ya)), xytext=(ya + 0.5, math.sqrt(ya) - 0.55),
                     arrowprops=dict(arrowstyle="->", color=C_GRAY, lw=0.9), fontsize=9)
    else:
        ax2.annotate(r"$(0, 0)$", xy=(0.0, 0.0), xytext=(1.1, 0.25),
                     arrowprops=dict(arrowstyle="->", color=C_GRAY, lw=0.9), fontsize=9)
    ax2.annotate(r"$(h(b), V(b))$", xy=(yb, math.sqrt(yb)), xytext=(yb - 2.3, math.sqrt(yb) + 0.55),
                 arrowprops=dict(arrowstyle="->", color=C_GRAY, lw=0.9), fontsize=9)

    ax2.set_title("Concave chord sign alignment $(V - s h - d)F \\leq 0$")
    ax2.set_xlabel("$y = h(x)$")
    ax2.set_ylabel("$V$")
    ax2.set_xlim(-0.2, 10.0)
    ax2.set_ylim(-0.15, 4.85)
    ax2.legend(loc="lower right", frameon=True, framealpha=0.9, fontsize=8.5)

    save_both(fig, "fig2_concave_chord_and_flanks")


def make_fig3_power_ratio_sweep(airy: dict) -> None:
    ps = np.array([1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 3.0])
    models = [
        ("Linear $x$ (sharp bound)", lambda x: x, 35.0, C_BLUE, "-", "o"),
        (r"$x^{0.6}$", lambda x: x ** 0.6, 55.0, C_ORANGE, "--", "s"),
        (r"$\min(x, 1.5 + 0.1x)$", lambda x: min(x, 1.5 + 0.1 * x), 70.0, C_GREEN, "-.", "^"),
        (r"$\log(1 + x)$", lambda x: math.log1p(x), 75.0, C_PURPLE, ":", "d"),
    ]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0), constrained_layout=True)

    for ax, bc, title, airy_val, airy_lbl in [
        (ax1, "D", r"Dirichlet $u(0) = 0$ ($\alpha = 1$)", airy["dirichlet_float"], r"$|a_2|/|a_1|$"),
        (ax2, "N", r"Neumann $u'(0) = 0$ ($\alpha = 1$)", airy["neumann_float"], r"$|a'_2|/|a'_1|$"),
    ]:
        for label, V_fn, L_dom, color, ls, mk in models:
            ratios = []
            for p in ps:
                l1, l2 = common.find_first_two_eigenvalues(float(p), V_fn, bc=bc, L=L_dom, h=0.025)
                ratios.append(l2 / l1)
            ax.plot(ps, ratios, color=color, ls=ls, lw=1.9, marker=mk, ms=4.0, label=label)

        ax.plot([2.0], [airy_val], "o", color=C_ORANGE, ms=6.0, zorder=6)
        xy_text = (2.15, 1.59) if bc == "D" else (2.25, 3.08)
        ax.annotate(
            rf"{airy_lbl} $\approx {airy_val:.4f}$",
            xy=(2.0, airy_val),
            xytext=xy_text,
            arrowprops=dict(arrowstyle="->", color=C_ORANGE, lw=1.0),
            fontsize=9,
            color=C_GRAY,
        )
        ax.set_title(title)
        ax.set_xlabel("Exponent $p$")
        ax.set_ylabel(r"Ratio $\lambda_{2,p}/\lambda_{1,p}$")
        ax.set_xlim(1.2, 3.05)
        ax.set_ylim((1.15, 2.05) if bc == "D" else (1.45, 5.05))
        ax.legend(loc="upper left", frameon=True, framealpha=0.9, fontsize=8.5)

    save_both(fig, "fig3_power_ratio_sweep")


def main() -> int:
    setup_style()
    airy = common.exact_airy_ratios()
    make_fig1_finite_vs_halfline(airy)
    make_fig2_concave_chord_and_flanks()
    make_fig3_power_ratio_sweep(airy)
    print("Generated 3 publication figures (PNG + PDF) in figures/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
