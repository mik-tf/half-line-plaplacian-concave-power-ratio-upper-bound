"""Verify 30-digit Airy ratios, finite-[0,L] inversion failure, and all 18 (alpha, p, bc) triples."""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common  # noqa: E402


def _require(cond: bool, msg: str) -> None:
    if not cond:
        print(f"VERIFICATION ERROR: {msg}", file=sys.stderr)
        raise SystemExit(1)


def main() -> int:
    airy = common.exact_airy_ratios()
    print("=== 1. Exact 30-digit Airy ratios (p = 2, alpha = 1) ===")
    print(f"Dirichlet |a_2|/|a_1|  = {airy['dirichlet_str30']}")
    print(f"Neumann   |a'_2|/|a'_1| = {airy['neumann_str30']}")

    # Check shooting convergence at (alpha=1, p=2) against exact Airy values
    d_shoot_l1, d_shoot_l2 = common.find_first_two_eigenvalues(2.0, lambda x: x, bc="D", L=35.0, h=0.015)
    n_shoot_l1, n_shoot_l2 = common.find_first_two_eigenvalues(2.0, lambda x: x, bc="N", L=35.0, h=0.015)
    d_shoot_r = d_shoot_l2 / d_shoot_l1
    n_shoot_r = n_shoot_l2 / n_shoot_l1
    d_err = abs(d_shoot_r - airy["dirichlet_float"])
    n_err = abs(n_shoot_r - airy["neumann_float"])
    print(f"Shooting check (p=2, alpha=1, D): R={d_shoot_r:.8f}, err={d_err:.2e}")
    print(f"Shooting check (p=2, alpha=1, N): R={n_shoot_r:.8f}, err={n_err:.2e}")
    _require(d_err < 1e-4 and n_err < 1e-4, f"Airy shooting error too large: D={d_err}, N={n_err}")

    print("\n=== 2. Finite-[0, L] Dirichlet-wall failure for concave upper bound (p=2, V(x)=x) ===")
    for bc, airy_ref in [("D", airy["dirichlet_float"]), ("N", airy["neumann_float"])]:
        free_limit = 4.0 if bc == "D" else 9.0
        for L_box in [0.5, 1.0, 2.0, 5.0, 15.0]:
            l1, l2 = common.find_first_two_eigenvalues(2.0, lambda x: x, bc=bc, L=L_box, h=min(0.01, L_box / 200.0))
            ratio = l2 / l1
            exceeds = ratio > airy_ref
            print(f"  bc={bc}, L={L_box:4.1f}: R_L(x)={ratio:.6f}, Airy={airy_ref:.6f}, free={free_limit:.1f}, exceeds_Airy={exceeds}")
            if L_box <= 1.0:
                _require(exceeds, f"Expected finite-box ratio at L={L_box} to exceed Airy limit")

    print("\n=== 3. 18-Triple Verification: (alpha, p, bc) x 3 concave transforms ===")
    alphas = [0.5, 1.0, 1.5]
    ps = [1.5, 2.0, 2.5]
    bcs = ["D", "N"]
    transforms = [
        ("y^0.6", lambda y: y ** 0.6),
        ("log(1+y)", lambda y: math.log1p(y)),
        ("min(y,1.5+0.1y)", lambda y: min(y, 1.5 + 0.1 * y)),
    ]

    all_ok = True
    case_count = 0
    for alpha in alphas:
        for p in ps:
            for bc in bcs:
                l1_ref, l2_ref = common.find_first_two_eigenvalues(
                    p, lambda x, a=alpha: x ** a, bc=bc, L=35.0, h=0.02
                )
                r_ref = l2_ref / l1_ref
                vals = []
                row_ok = True
                for g_name, g_fn in transforms:
                    L_dom = 75.0 if g_name != "y^0.6" else 55.0
                    l1_g, l2_g = common.find_first_two_eigenvalues(
                        p, lambda x, a=alpha, g=g_fn: g(x ** a), bc=bc, L=L_dom, h=0.025
                    )
                    r_g = l2_g / l1_g
                    vals.append((g_name, r_g))
                    case_count += 1
                    if not (r_g < r_ref):
                        row_ok = False
                if not row_ok:
                    all_ok = False
                summary = ", ".join(f"{name}={val:.6f}" for name, val in vals)
                status = "OK" if row_ok else "FAIL"
                print(f"  alpha={alpha:.1f}, p={p:.1f}, bc={bc}: ref={r_ref:.6f} | {summary} | {status}")

    print(f"\nVerified {case_count} concave-transformed cases across 18 (alpha, p, bc) triples: ALL PASS={all_ok}")
    _require(all_ok, "One or more concave-transformed comparisons failed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
