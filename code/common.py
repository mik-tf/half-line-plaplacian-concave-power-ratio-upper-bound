"""Shared pure-Python/NumPy/mpmath solvers for half-line p-Laplacian eigenvalues.

Zero SciPy dependency: uses mpmath (dps=50) for exact Airy reference ratios
and fixed-step RK4 shooting on (0, L) for Dirichlet u(0) = 0 and
Neumann u'(0) = 0 boundary conditions across 1 < p < inf.
"""

import math
import mpmath as mp
import numpy as np

mp.mp.dps = 50


_TRAPZ = getattr(np, "trapezoid", getattr(np, "trapz", None))


def exact_airy_ratios() -> dict:
    """Return 50-digit and 30-digit Airy ratios for Dirichlet and Neumann."""
    a1 = abs(mp.airyaizero(1))
    a2 = abs(mp.airyaizero(2))
    ap1 = abs(mp.airyaizero(1, 1))
    ap2 = abs(mp.airyaizero(2, 1))
    d_ratio = a2 / a1
    n_ratio = ap2 / ap1
    return {
        "a1": a1,
        "a2": a2,
        "ap1": ap1,
        "ap2": ap2,
        "dirichlet_mp": d_ratio,
        "neumann_mp": n_ratio,
        "dirichlet_str30": mp.nstr(d_ratio, 30),
        "neumann_str30": mp.nstr(n_ratio, 30),
        "dirichlet_float": float(d_ratio),
        "neumann_float": float(n_ratio),
    }


def _signed_pow(val: float, exp: float) -> float:
    if val == 0.0:
        return 0.0
    return math.copysign(abs(val) ** exp, val)


def shoot_zeros_rk4(
    p: float, V_fn, bc: str, L: float, lam: float, h: float = 0.025, stop_at: int | None = None
) -> int:
    """Count interior zeros of u on (0, L] under Dirichlet ('D') or Neumann ('N') at 0."""
    q = p / (p - 1.0)
    nsteps = max(1, int(round(L / h)))
    step_h = L / nsteps
    u, phi = (0.0, 1.0) if bc == "D" else (1.0, 0.0)
    zeros = 0
    for step in range(nsteps):
        x = step * step_h

        def rhs(xx: float, uu: float, pp: float) -> tuple[float, float]:
            du = _signed_pow(pp, q - 1.0)
            dp = (V_fn(xx) - lam) * _signed_pow(uu, p - 1.0)
            return du, dp

        k1u, k1p = rhs(x, u, phi)
        k2u, k2p = rhs(x + 0.5 * step_h, u + 0.5 * step_h * k1u, phi + 0.5 * step_h * k1p)
        k3u, k3p = rhs(x + 0.5 * step_h, u + 0.5 * step_h * k2u, phi + 0.5 * step_h * k2p)
        k4u, k4p = rhs(x + step_h, u + step_h * k3u, phi + step_h * k3p)
        u_new = u + (step_h / 6.0) * (k1u + 2.0 * k2u + 2.0 * k3u + k4u)
        phi_new = phi + (step_h / 6.0) * (k1p + 2.0 * k2p + 2.0 * k3p + k4p)
        if u * u_new < 0.0:
            zeros += 1
        elif u_new == 0.0 and u != 0.0:
            zeros += 1
        if stop_at is not None and zeros >= stop_at:
            return zeros
        # Rescale if growing exponentially in the forbidden tail to avoid overflow
        scale = max(abs(u_new), abs(phi_new))
        if scale > 1e6:
            # Keep homogeneous scaling: u -> c u, phi -> c^{p-1} phi
            c = 1e-4 / abs(u_new) if abs(u_new) >= 1.0 else 1e-4 / (abs(phi_new) ** (1.0 / (p - 1.0)))
            u_new *= c
            phi_new *= c ** (p - 1.0)
        u, phi = u_new, phi_new
    return zeros


def find_first_two_eigenvalues(
    p: float,
    V_fn,
    bc: str = "D",
    L: float = 40.0,
    h: float = 0.02,
    bisect_steps: int = 38,
) -> tuple[float, float]:
    """Compute (lambda_1, lambda_2) on [0, L] with Dirichlet truncation at L."""
    roots = []
    lo_prev = 0.0
    for k in (1, 2):
        lo = lo_prev
        hi = max(1.0, lo_prev + 1.0)
        if shoot_zeros_rk4(p, V_fn, bc, L, lo, h=h, stop_at=k) >= k:
            raise RuntimeError(f"Low bracket already has >= {k} zeros at lambda={lo}")
        while shoot_zeros_rk4(p, V_fn, bc, L, hi, h=h, stop_at=k) < k and hi < 1e4:
            hi *= 1.8
        if shoot_zeros_rk4(p, V_fn, bc, L, hi, h=h, stop_at=k) < k:
            raise RuntimeError(f"Failed to bracket eigenvalue k={k} up to lambda={hi}")
        for _ in range(bisect_steps):
            mid = 0.5 * (lo + hi)
            if shoot_zeros_rk4(p, V_fn, bc, L, mid, h=h, stop_at=k) >= k:
                hi = mid
            else:
                lo = mid
        val = 0.5 * (lo + hi)
        roots.append(val)
        lo_prev = val
    return roots[0], roots[1]


def integrate_mode_rk4(
    p: float,
    V_fn,
    bc: str,
    L: float,
    lam: float,
    h: float = 0.01,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Integrate mode u and flux phi on [0, L] without normalizing."""
    q = p / (p - 1.0)
    nsteps = max(1, int(round(L / h)))
    step_h = L / nsteps
    xs = np.linspace(0.0, L, nsteps + 1)
    us = np.zeros(nsteps + 1)
    phis = np.zeros(nsteps + 1)
    u, phi = (0.0, 1.0) if bc == "D" else (1.0, 0.0)
    us[0], phis[0] = u, phi
    for step in range(nsteps):
        x = step * step_h

        def rhs(xx: float, uu: float, pp: float) -> tuple[float, float]:
            du = _signed_pow(pp, q - 1.0)
            dp = (V_fn(xx) - lam) * _signed_pow(uu, p - 1.0)
            return du, dp

        k1u, k1p = rhs(x, u, phi)
        k2u, k2p = rhs(x + 0.5 * step_h, u + 0.5 * step_h * k1u, phi + 0.5 * step_h * k1p)
        k3u, k3p = rhs(x + 0.5 * step_h, u + 0.5 * step_h * k2u, phi + 0.5 * step_h * k2p)
        k4u, k4p = rhs(x + step_h, u + step_h * k3u, phi + step_h * k3p)
        u = u + (step_h / 6.0) * (k1u + 2.0 * k2u + 2.0 * k3u + k4u)
        phi = phi + (step_h / 6.0) * (k1p + 2.0 * k2p + 2.0 * k3p + k4p)
        us[step + 1] = u
        phis[step + 1] = phi
        if abs(u) > 1e6 or abs(phi) > 1e6:
            # Stop divergence beyond effective support
            us[step + 2 :] = 0.0
            phis[step + 2 :] = 0.0
            break
    # Truncate at the last zero before exponential blowup if shooting slightly overshoots
    # For k=1 (no interior zero) find first sign flip near L; for k=2 find second sign flip.
    return xs, us, phis


def integrate_mode_clean(
    p: float,
    V_fn,
    bc: str,
    L: float,
    lam: float,
    mode_index: int,
    h: float = 0.01,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Integrate mode_index (1 or 2) cleanly, clamping at the turning-region minimum."""
    xs, us, phis = integrate_mode_rk4(p, V_fn, bc, L, lam, h=h)
    # Count interior nodes (mode_index - 1) first, then find where |u| stops decaying
    # in the classically forbidden region V(x) > lam (or hits an artificial zero).
    nodes_seen = 0
    past_nodes_idx = 1
    for i in range(1, len(xs)):
        if us[i - 1] * us[i] <= 0.0 and us[i - 1] != 0.0:
            nodes_seen += 1
            if nodes_seen == mode_index - 1:
                past_nodes_idx = i + 1
                break
    if mode_index == 1:
        past_nodes_idx = 1

    cut_idx = len(xs) - 1
    for i in range(past_nodes_idx, len(xs)):
        if us[i - 1] * us[i] <= 0.0 and us[i - 1] != 0.0:
            cut_idx = i
            break
        if V_fn(float(xs[i])) > lam and abs(us[i]) > abs(us[i - 1]) and abs(us[i - 1]) < 0.05 * np.max(np.abs(us[:i])):
            cut_idx = i - 1
            break
    if cut_idx < len(xs) - 1:
        us[cut_idx + 1 :] = 0.0
        phis[cut_idx + 1 :] = 0.0
    # Normalize in L^p using trapezoidal rule
    integrand = np.abs(us) ** p
    norm_p = float(_TRAPZ(integrand, xs))
    if norm_p > 0.0:
        scale = norm_p ** (1.0 / p)
        us = us / scale
        phis = phis / (scale ** (p - 1.0))
    return xs, us, phis
