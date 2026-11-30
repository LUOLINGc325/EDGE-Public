"""Rebuild finite-characteristic exclusions from physical curl rows in temporary directories."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory


def verify(region):
    here = Path(__file__).resolve().parent
    entrypoints = {
        "upper": "finite_characteristic_certificate.py",
        "critical": "finite_critical_certificate.py",
        "bounded": "finite_nonpositive_certificate.py",
    }
    entries = (entrypoints[region],) if region in entrypoints else (
        "finite_positive_all_certificate.py", "finite_Houter_certificate.py",
        "finite_Hzero_certificate.py", "finite_nonpositive_certificate.py",
    )
    env = dict(os.environ)
    env["PYTHONPATH"] = os.pathsep.join(filter(None, (str(here.parent), env.get("PYTHONPATH"))))
    with TemporaryDirectory(prefix="qs-finite-characteristic-") as scratch:
        for source in here.glob("finite_*.py"):
            shutil.copy2(source, scratch)
        for entry in entries:
            args = [sys.executable, entry]
            if entry in ("finite_positive_all_certificate.py", entrypoints["upper"], entrypoints["critical"]):
                args.append("--cold")
            subprocess.run(args, cwd=scratch, env=env, check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("region", nargs="?", choices=("all","upper","critical","bounded"), default="all")
    verify(parser.parse_args().region)
