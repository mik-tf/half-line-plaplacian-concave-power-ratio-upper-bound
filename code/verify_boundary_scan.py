"""Adversarial boundary-hypothesis scan for Theorem 1 (concave power-transformed upper bound)."""

import math
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common  # noqa: E402


_TRAPZ = getattr(np, "trapezoid", getattr(np, "trapz", None))


def compute_flank_moments(p: float, alpha: float, G_fn, bc: str, L: float = 50.0, h: float = 0.015) -> dict:
    """Compute F = |u2|^p/l2 - |u1|^p/l1, M0 = int F, X = int h F, Y = int V F, and sign crossings."""
    V_fn = lambda x: G_fn(x ** alpha)
    h_fn = lambda x: x ** alpha
    l1, l2 = common.find_first_two_eigenvalues(p, V_fn, bc=bc, L=L, h=h, bisect_steps=46)
    xs, u1, _ = common.integrate_mode_clean(p, V_fn, bc, L, l1, mode_index=1, h=h)
    _, u2, _ = common.integrate_mode_clean(p, V_fn, bc, L, l2, mode_index=2, h=h)
    F = (np.abs(u2) ** p) / l2 - (np.abs(u1) ** p) / l1
    hx = np.array([h_fn(float(x)) for x in xs])
    Vx = np.array([V_fn(float(x)) for x in xs])
    M0 = float(_TRAPZ(F, xs))
    X = float(_TRAPZ(hx * F, xs))
    Y = float(_TRAPZ(Vx * F, xs))
    # Count sign changes of F outside x=0 (where F(0)=0 under D)
    crossings = []
    start = 2 if bc == "D" else 1
    for i in range(start, len(xs)):
        if F[i - 1] * F[i] < 0.0:
            crossings.append(0.5 * float(xs[i - 1] + xs[i]))
    return {"l1": l1, "l2": l2, "R": l2 / l1, "M0": M0, "X": X, "Y": Y, "crossings": crossings}


def _require(cond: bool, msg: str) -> None:
    if not cond:
        print(f"VERIFICATION ERROR: {msg}", file=sys.stderr)
        raise SystemExit(1)


def main() -> int:
    print("=== Adversarial Boundary-Hypothesis Scan ===")

    # 1. Endpoint jump G(0+) > 0 with G(0) = 0 (right trace j + x used in ODE on (0, inf))
    l1_d_ref, l2_d_ref = common.find_first_two_eigenvalues(2.0, lambda x: x, bc="D", L=35.0, h=0.02)
    l1_n_ref, l2_n_ref = common.find_first_two_eigenvalues(2.0, lambda x: x, bc="N", L=35.0, h=0.02)
    for jump in [0.5, 2.0, 5.0]:
        for bc, l1_b, l2_b in [("D", l1_d_ref, l2_d_ref), ("N", l1_n_ref, l2_n_ref)]:
            r_ref = l2_b / l1_b
            r_exact_shift = (l2_b + jump) / (l1_b + jump)
            l1_j, l2_j = common.find_first_two_eigenvalues(
                2.0, lambda x, j=jump: j + x, bc=bc, L=35.0, h=0.02
            )
            r_j = l2_j / l1_j
            _require(r_j < r_ref, f"Jump failed strict drop for jump={jump}, bc={bc}")
            _require(abs(r_j - r_exact_shift) < 1e-6, f"Jump shift mismatch for jump={jump}, bc={bc}")
            print(f"[jump] G(0+)={jump:.1f}, bc={bc}: R={r_j:.6f} (shift={r_exact_shift:.6f}) < ref={r_ref:.6f}")

    # 2. Pure affine proportionality V = c * x^alpha (equality case)
    for c_scale in [0.25, 1.0, 4.0]:
        for bc in ["D", "N"]:
            l1_ref, l2_ref = common.find_first_two_eigenvalues(2.0, lambda x: x, bc=bc, L=35.0, h=0.02)
            l1_c, l2_c = common.find_first_two_eigenvalues(2.0, lambda x, c=c_scale: c * x, bc=bc, L=35.0, h=0.02)
            rel_diff = abs((l2_c / l1_c) - (l2_ref / l1_ref))
            _require(rel_diff < 5e-4, f"Dilation invariance mismatch for c={c_scale}, bc={bc}")
            print(f"[dilation] c={c_scale:.2f}, bc={bc}: R={l2_c/l1_c:.6f}, ref={l2_ref/l1_ref:.6f}, diff={rel_diff:.2e}")

    # 3. Near-singular p -> 1+ and large p (p = 1.2, 4.0)
    for p in [1.2, 4.0]:
        for bc in ["D", "N"]:
            l1_ref, l2_ref = common.find_first_two_eigenvalues(p, lambda x: x, bc=bc, L=35.0, h=0.02)
            l1_g, l2_g = common.find_first_two_eigenvalues(p, lambda x: math.sqrt(x), bc=bc, L=55.0, h=0.025)
            r_ref = l2_ref / l1_ref
            r_g = l2_g / l1_g
            _require(r_g < r_ref, f"Extreme p={p}, bc={bc} failed strict drop")
            print(f"[extreme p] p={p:.1f}, bc={bc}: R(sqrt(x))={r_g:.6f} < R(x)={r_ref:.6f}")

    # 4. Small and large power alpha (alpha = 0.25, 2.5)
    for alpha in [0.25, 2.5]:
        for bc in ["D", "N"]:
            L_use = 85.0 if alpha == 0.25 else 25.0
            l1_ref, l2_ref = common.find_first_two_eigenvalues(2.0, lambda x, a=alpha: x ** a, bc=bc, L=L_use, h=0.025)
            l1_g, l2_g = common.find_first_two_eigenvalues(
                2.0, lambda x, a=alpha: math.log1p(x ** a), bc=bc, L=95.0 if alpha == 0.25 else 55.0, h=0.025
            )
            r_ref = l2_ref / l1_ref
            r_g = l2_g / l1_g
            _require(r_g < r_ref, f"Extreme alpha={alpha}, bc={bc} failed strict drop")
            print(f"[extreme alpha] alpha={alpha:.2f}, bc={bc}: R(log(1+x^a))={r_g:.6f} < R(x^a)={r_ref:.6f}")

    # 5. Lobe sign pattern and moment checks on h(x) = x at p = 2, bc = D/N
    for bc in ["D", "N"]:
        res_lin = compute_flank_moments(2.0, 1.0, lambda y: y, bc=bc, L=35.0, h=0.015)
        res_sqrt = compute_flank_moments(2.0, 1.0, lambda y: math.sqrt(y), bc=bc, L=50.0, h=0.02)
        _require(res_lin["M0"] < 0.0, f"Linear M0 non-negative for bc={bc}")
        _require(res_sqrt["M0"] < 0.0, f"Sqrt M0 non-negative for bc={bc}")
        _require(len(res_sqrt["crossings"]) <= 2, f"Too many sqrt crossings for bc={bc}")
        _require(abs(res_sqrt["Y"]) < 1e-3, f"Sqrt Y far from 0 for bc={bc}")
        print(
            f"[flanks] bc={bc} linear: M0={res_lin['M0']:.4f}, X={res_lin['X']:.4e}, crossings={[round(c,3) for c in res_lin['crossings']]}"
        )
        print(
            f"[flanks] bc={bc} sqrt:   M0={res_sqrt['M0']:.4f}, X={res_sqrt['X']:.4f}, Y={res_sqrt['Y']:.4e}, crossings={[round(c,3) for c in res_sqrt['crossings']]}"
        )
    res_knee = compute_flank_moments(2.0, 1.0, lambda y: min(y, 1.5 + 0.1 * y), bc="D", L=65.0, h=0.025)
    _require(res_knee["M0"] < 0.0 and len(res_knee["crossings"]) <= 2, "Knee flank check failed")
    print(
        f"[flanks] bc=D knee:   M0={res_knee['M0']:.4f}, X={res_knee['X']:.4f}, Y={res_knee['Y']:.4f}, crossings={[round(c,3) for c in res_knee['crossings']]}"
    )

    print("BOUNDARY SCAN ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
