"""Cold rebuild without cached constraints. Only the canonical product modules are imported."""
from pathlib import Path
from tempfile import TemporaryDirectory
import os,sys,shutil,subprocess
base=Path(__file__).resolve().parent
with TemporaryDirectory(prefix='qs-regular-trace-') as root:
    run=Path(root)
    for name in ['verify.py','physical_rows.py','strong_quartic.py','fixed_unconditional.py']:
        shutil.copyfile(base/name,run/name)
    def go(name,*args):
        p=subprocess.run([sys.executable,'-u',str(run/name),*args],cwd=run,text=True,capture_output=True,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'))
        if p.returncode:print(p.stdout+p.stderr,file=sys.stderr);raise SystemExit(p.returncode)
        print(p.stdout.strip(),flush=True)
    go('verify.py');go('physical_rows.py')
    for family in ['generic','isotropic']:
        go('strong_quartic.py','6',family)
        for mode in [family,'null_'+family,'qzero_'+family]:go('fixed_unconditional.py',mode)
        for mode in [family,'null_'+family]:go('fixed_unconditional.py',mode,'singular_q')
    go('fixed_unconditional.py','rzero')
