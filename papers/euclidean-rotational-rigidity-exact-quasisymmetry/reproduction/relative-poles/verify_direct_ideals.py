"""Rebuild the frozen characteristic-zero ideal checks with Singular std(I).

Each process reads the accompanying proof sources and writes its work into a
temporary directory. The fast qga check compares the primary ideal and its
quotient dimension.
"""
import argparse
import os
from pathlib import Path
import subprocess
import sys
import tempfile


def run_checked(script, *args, work, env, **settings):
    subprocess.run([sys.executable, "-B", str(script), *args], cwd=work,
                   env={**env, **settings}, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chart", action="append", default=[], choices=["zero", "qab", "qgb", "gab", "qga"])
    selected = set(parser.parse_args().chart) or {"zero", "qab", "qgb", "gab", "qga"}
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    proofs = Path(__file__).resolve().parents[1] / "proofs"
    comparable = proofs / "spatial_unit_comparable"
    fast = proofs / "spatial_fast_characteristic"
    finite = proofs / "spatial_finite_characteristic"
    regular = (comparable / "regular_obstructions.py").read_text(encoding="utf-8")
    python_path = os.pathsep.join(str(p) for p in (proofs, comparable, fast, finite))
    old_path = os.environ.get("PYTHONPATH")
    if old_path:
        python_path += os.pathsep + old_path
    env = {**os.environ, "PYTHONPATH": python_path, "PYTHONDONTWRITEBYTECODE": "1",
           "QS_DIRECT_BASIS": "1"}
    env.pop("PYTHONOPTIMIZE", None)
    with tempfile.TemporaryDirectory(prefix="qs-direct-ideals-") as directory:
        work = Path(directory)
        if "zero" in selected:
            if regular.count("modStd(I,1)") != 1:
                raise ValueError("unexpected modular call in frozen zero chart")
            direct = work / "regular_direct.py"
            direct.write_text(regular.replace("modStd(I,1)", "std(I)"), encoding="utf-8")
            settings = {"QS_COMPARABLE_SCRATCH": directory}
            run_checked(comparable / "unit_chart.py", work=work, env=env, **settings)
            run_checked(direct, "zero", work=work, env=env, **settings)
        for chart, normalization, order in (("qab", "a", 9), ("qgb", "g", 9),
                                            ("gab", "a", 10), ("qga", "a", 12)):
            if chart in selected:
                run_checked(fast / "fast_wall_frobenius.py", chart, work=work, env=env,
                            FFNORMAL=normalization, FW=str(order), FNOGB="1")
                run_checked(fast / "fast_primary_ideals.py", chart, work=work, env=env)
    print("PASS direct characteristic-zero checks for " + ", ".join(sorted(selected)))


if __name__ == "__main__":
    main()
