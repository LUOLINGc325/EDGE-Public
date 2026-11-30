"""Cold rebuild of the final two-value bridge. The fixed raw fourth-order restriction comes from the main stationary certificate."""
from pathlib import Path
from tempfile import TemporaryDirectory
import os,shutil,subprocess,sys
base=Path(__file__).resolve().parent
with TemporaryDirectory(prefix='qs-short-mixed-') as work:
    dst=Path(work)
    runs=[('verify.py',),('physical_rows.py',),('common_strong.py',),('strong_quartic.py','1','generic'),('strong_quartic.py','1','isotropic'),('half_ideal.py',),('half_short.py',)]
    for name, *args in runs:
        shutil.copyfile(base/name,dst/name)
        p=subprocess.run([sys.executable,'-u',str(dst/name),*args],cwd=dst,capture_output=True,text=True,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'))
        if p.returncode:print(p.stdout+p.stderr,file=sys.stderr);sys.exit(p.returncode)
        print(p.stdout.strip(),flush=True)
