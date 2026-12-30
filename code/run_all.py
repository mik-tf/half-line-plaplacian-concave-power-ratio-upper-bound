"""Master verification runner for half-line p-Laplacian concave ratio upper bound."""

import subprocess
import sys
from pathlib import Path

CODE_DIR = Path(__file__).resolve().parent


def main() -> int:
    scripts = [
        "verify_airy_and_power.py",
        "verify_boundary_scan.py",
    ]
    for name in scripts:
        print(f"--- Running {name} ---")
        proc = subprocess.run([sys.executable, "-B", str(CODE_DIR / name)], check=False)
        if proc.returncode != 0:
            print(f"FAILED: {name} exited with {proc.returncode}")
            return proc.returncode
    print("\nALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
