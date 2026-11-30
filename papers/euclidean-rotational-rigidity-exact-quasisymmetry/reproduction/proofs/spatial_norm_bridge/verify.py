"""Rebuild the algebraic-norm obstructions from the original curl equations."""
import argparse
from pathlib import Path
import subprocess
import sys
import tempfile


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("region", nargs="?", choices=("special", "slow", "equal", "single"), default="special")
    args = parser.parse_args()
    directory = Path(__file__).resolve().parent
    jobs = [("norm_bridge_" + name, ()) for name in ("D", "special", "static_primary", "fourier", "static_gate")]
    if args.region == "slow":
        jobs += [
            ("norm_slow_D", ()),
            ("norm_bridge_slow_family", ("1",)),
            ("norm_bridge_slow_vanishing_face", ()),
            ("norm_bridge_slow_integer_modes", ("2",)),
            ("norm_bridge_integer_gate", ("static",)),
            ("norm_bridge_zero_integer", ("3",)),
            ("norm_constant_slow_face", ()),
        ]
    if args.region == "equal":
        jobs = [("norm_equal_divisor_certificate", ())]
    if args.region == "single":
        jobs = [("norm_equal_single_certificate", ())]
    with tempfile.TemporaryDirectory(prefix="qs-algebraic-norm-") as work:
        for name, options in jobs:
            source = directory / (name + ".py")
            subprocess.run([sys.executable, str(source), *options], check=True, cwd=work)
    print("Verified algebraic-norm exclusion:", args.region)
