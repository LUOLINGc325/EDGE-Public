"""Run one specialized exact proof from an empty working directory."""

import argparse
import os
from pathlib import Path
import subprocess
import sys
import tempfile


PROOFS = Path(__file__).resolve().parent / "proofs"

STRONG = [
    ("strong_phase.py",),
    *(("symmetric_rows.py", "strong", str(n)) for n in range(3)),
    ("reduce_sy.py", "strong", "2"),
    ("reduce_sy.py", "strong", "3"),
    ("strong_cleanup_t.py", "strong"),
    ("strong_chart.py", "2"),
    ("strong_high.py",),
    ("strong_corner.py",),
    ("@singular",),
    ("strong_exact_principal.py", "T9"),
    ("strong_exact_principal.py", "T8"),
    ("strong_b2.py",),
    ("strong_checks.py",),
    ("strong_fastfiber.py",),
]
WEAK = [
    ("fourth_zero.py",),
    ("asymmetric_checks.py",),
    *(("symmetric_rows.py", "weak", str(n)) for n in range(3)),
    *(("weak_chart.py", chart) for chart in ("generic", "minusone", "minustwo", "minusthree")),
    ("weak_certificate.py",),
]
PROCEDURES = {
    ("spatial_curve_critical_clock", "default"): [("verify.py",)],
    ("spatial_curve_critical_coupled_fourth", "default"): [("check.py",)],
    ("spatial_curve_critical_seventh", "default"): [("check.py",)],
    ("spatial_curve_elliptic_zero", "default"): [("verify.py",)],
    ("spatial_finite_characteristic", "critical"): [("verify.py", "critical")],
    ("spatial_finite_characteristic", "upper"): [("verify.py", "upper")],
    ("spatial_curve_primary_fixed", "default"): [("check.py",)],
    ("spatial_curve_quartic_four_simple", "strong"): STRONG,
    ("spatial_curve_quartic_four_simple", "weak"): WEAK,
    ("spatial_curve_quartic_slow_geometry", "default"): [
        ("curve_quartic_slow_half_certificate.py",),
        ("curve_quartic_slow_double_certificate.py",),
        ("curve_quartic_slow_simple_certificate.py",),
    ],
    ("spatial_curve_rational_bounded_strain", "default"): [
        ("curve_rational_bounded_norm.py",), ("curve_rational_bounded_six.py",),
    ],
    ("spatial_curve_rational_cayley", "default"): [
        ("curve_cayley_endpoint_indices.py",), ("../spatial_curve_primary_fixed/check.py",),
    ],
    ("spatial_curve_rational_cayley", "mixed-strong"): [("curve_mixed_strong_count.py",)],
    ("spatial_curve_regular_trace", "default"): [("cold.py",)],
    ("spatial_curve_regular_trace", "short"): [("short_cold.py",)],
    ("spatial_curve_strict_slow_fourth", "default"): [("check.py",)],
    ("spatial_curve_trace_pole_frequency", "default"): [("curve_mixed_trace_frequency.py",)],
    ("spatial_curve_weak_stationary_strain", "default"): [("curve_weak_strain_quartic.py",)],
}


def execute(script_root, command, work, env):
    if command == ("@singular",):
        response = subprocess.run([env.get("SINGULAR", "Singular"), "-q", "strong_corner.sing"],
                                  cwd=work, env=env, check=True, capture_output=True, text=True)
        (work / "strong_corner.out").write_text(response.stdout, encoding="utf-8")
        if "G[1]=1" not in response.stdout:
            raise ValueError("the strong-corner standard basis did not certify a unit ideal")
        return
    script = (script_root / command[0]).resolve()
    command_env = {**env, "PYTHONPATH": os.pathsep.join((str(script.parent), str(PROOFS)))}
    subprocess.run([sys.executable, "-B", "-P", "-u", str(script), *command[1:]],
                   cwd=work, env=command_env, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("proof", nargs="?", choices=sorted({key[0] for key in PROCEDURES}))
    parser.add_argument("variant", nargs="?", default="default")
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--work-directory", type=Path)
    options = parser.parse_args()
    if options.list:
        for proof, variant in PROCEDURES:
            print(proof, variant)
        return
    if (options.proof, options.variant) not in PROCEDURES:
        parser.error("choose a supported proof and variant with --list")
    if not __debug__:
        parser.error("run with Python assertions enabled")
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    env.pop("PYTHONOPTIMIZE", None)
    if options.proof == "spatial_curve_critical_clock":
        env.update(CUT="7", ROWS="4_0_3")
        env.pop("RAWDIR", None)
    source = PROOFS / options.proof
    with tempfile.TemporaryDirectory(prefix="qs-specialized-proof-") as temporary:
        directory = (options.work_directory or Path(temporary)).resolve()
        directory.mkdir(parents=True, exist_ok=True)
        for command in PROCEDURES[options.proof, options.variant]:
            execute(source, command, directory, env)
    print("PASS", options.proof, options.variant)


if __name__ == "__main__":
    main()
