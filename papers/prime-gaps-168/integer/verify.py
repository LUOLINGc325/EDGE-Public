"""Check the integer computations using a read-only input directory."""
import argparse, hashlib, os, shutil, subprocess, sys, tempfile
from pathlib import Path
top=Path(__file__).resolve().parent
record=top/'results'
args=argparse.ArgumentParser()
args.add_argument('source',type=Path,help='path to the reproduction directory')
args.add_argument('--full',action='store_true',help='regenerate FFT, exact matrix, interval tables and final checks')
args.add_argument('--workers',type=int,default=4)
a=args.parse_args()
assert __debug__ and a.workers>=1
source=a.source.resolve()
def digest(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def manifest(path,root):
    for row in path.read_text().splitlines():
        d,name=row.split('  ')
        assert digest(root/name)==d,(name,d)
manifest(record/'frozen.sha256',source)
env=dict(os.environ,NUM_WORKERS=str(a.workers),OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1')
env.pop('PYTHONOPTIMIZE',None)
python=[sys.executable,'-B','-u']
with tempfile.TemporaryDirectory() as temp:
    work=Path(temp);sub=work/'integer'
    for f in top.iterdir():
        if f.suffix in ('.py','.cpp'):shutil.copyfile(f,work/f.name)
    def run(cmd,cwd):
        print('running',cmd[3] if cmd[0]==sys.executable else cmd[0],flush=True)
        subprocess.run(cmd,cwd=cwd,check=True,env=env)
    def py(script,*extra):run(python+[script,*extra],sub)
    run(python+['assemble.py',source],work)
    for name in ['settle.py','tables.py','boundaries.py']:
        shutil.copyfile(work/name,sub/name)
    py('../pair_int.py')
    py('../supports.py')
    py('test_gram.py')
    assert digest(sub/'test_gram.txt')=='9cba7d1ce5de0d39ae54889135d3c92d1bb9188e362d555f35a3da7cd864f082'
    py('boundaries.py')
    py('check_cuts.py')
    rows=record/'rows.txt'
    if a.full:
        py('fixed_input.py')
        manifest(record/'fixed.sha256',sub)
        run(['g++','-O3','-std=c++20','-march=native','-fsanitize=signed-integer-overflow','-fno-sanitize-recover=all','../fixed.cpp','-o','fixed'],sub)
        py('../launch.py')
        assert rows.read_bytes()==(sub/'rows.txt').read_bytes()
        rows=sub/'rows.txt'
        py('tables.py')
        manifest_lines=(record/'tables.sha256').read_text().splitlines()
        assert len(manifest_lines)==213
        for row in manifest_lines:
            d,name=row.split('  ')
            assert digest(sub/name)==d
        for name in ('bilinear_hg','linear_guards','shift_guards','check_windows','check_rows','audit_upper','check_upper','check_shift_int','check_pair_int'):
            py(name+'.py')
    assert digest(rows)=='863cd353edd2972f1199c8f406e6d2f9678b2123e4a9dd1df999a0d7937aa676'
    py('settle.py',str(rows))
    print('mode:', 'full reconstruction' if a.full else 'ledger, Gram, minorant and parameters only (stored FFT rows and table bounds)')
