"""Cold fractional-power-free comparison of elliptic zero fibres in an isolated directory."""
from pathlib import Path
from tempfile import TemporaryDirectory
import os,subprocess,sys,shutil
base=Path(__file__).resolve().parent
with TemporaryDirectory(prefix='elliptic-mixed-') as work:
    target=Path(work)
    for name in ('physical_eighth.py','critical_eighth.py','mixed_elliptic_series.py','mixed_elliptic_count.py','coupled_mixed_integer.py','mixed_profiles.py'):
        shutil.copyfile(base/name,target/name)
    def go(name,*args):
        cmd=[sys.executable,str(target/name),*args];res=subprocess.run(cmd,cwd=target,capture_output=True,text=True,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'))
        if res.returncode:print(res.stdout+res.stderr,file=sys.stderr);sys.exit(res.returncode)
        return res.stdout
    print(go('mixed_profiles.py'),flush=True)
    print(go('physical_eighth.py'),flush=True)
    for kind in ('weak1','weak2','coupled'):
        (target/f'mixed_series_{kind}.log').write_text(go('mixed_elliptic_series.py',kind));print('physical residues',kind,flush=True)
    print(go('mixed_elliptic_count.py'),flush=True)
    print(go('coupled_mixed_integer.py'),flush=True)
