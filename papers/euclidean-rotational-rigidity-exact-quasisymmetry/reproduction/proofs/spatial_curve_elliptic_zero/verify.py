"""Rebuild the elliptic critical-zero tests from physical curl rows in a fresh directory."""
from pathlib import Path
from tempfile import TemporaryDirectory
import os, subprocess, sys, shutil
here=Path(__file__).resolve().parent
scripts=['rankone_elliptic_mixed.py','pure_coupled_quartic.py','pure_coupled_d.py','pure_coupled_reduce.py','pure_coupled_univariate.py']
with TemporaryDirectory(prefix='elliptic-zero-') as folder:
    dest=Path(folder)
    for name in scripts: shutil.copyfile(here/name,dest/name)
    for name in scripts:
        run=subprocess.run([sys.executable,name],cwd=dest,capture_output=True,text=True)
        if run.returncode: print(run.stdout+run.stderr,file=sys.stderr);sys.exit(run.returncode)
        print(name,'OK',run.stdout.strip().splitlines()[-1],flush=True)
