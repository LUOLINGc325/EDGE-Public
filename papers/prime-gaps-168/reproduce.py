"""Verify the bound with the integer calculation. Run from the manuscript directory."""
import hashlib, os, subprocess, sys
from fractions import Fraction as F
from pathlib import Path
if not __debug__:
    raise RuntimeError("Python assertions must be enabled")
here=Path(__file__).resolve().parent
src=here/'data'
calc=here/'integer'
def sha(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()
def check(index,base):
    for line in index.read_text().splitlines():
        key,name=line.split('  ',1)
        assert sha(base/name)==key,name
assert sha(here/'paper.md')=='b9295405534c6a976c2182c90509aa6321cd305c00e3092e361a99c1a8ef117c'
check(here/'MANIFEST.sha256',here)
check(here/'inputs.sha256',here)
# Equations (3.12), (3.13) and (5.4). All bounds are rational.
s0=F('.499999')
def split(max_s,width,cap):
    a=F('.19')-width-4*(max_s-F('.5'))
    b=(s0-F('.19'))/2-2*(max_s-F('.5'))
    assert a>cap and b>cap
    return a,b
assert max(F('.519721'),F('.519510'))-s0==F('.019722')
assert 1-F('1.5')*F('.6002')==F('.0997')<F('.100')
assert split(F('.5170004'),F('.019722'),F('.100'))==(F('.1022764'),F('.1209987'))
assert (F('.53788')+F('.0000504')-s0)/3<F('.013')
assert min(split(F('.510'),F('.013'),F('.1301')))==F('.1349995')
assert F('.129255')-F(903,359)*(F('.52986')-F('.530'))+F('.000006')<F('.1301')
assert F('.129532')<F('.1301')
assert 4400162947670+2915417086536-843792896960==6471787137246
assert 6471787137246-2*3228498463789==14790209668
print('version and common divisor thresholds verified',flush=True)
env=dict(os.environ)
env.pop('PYTHONOPTIMIZE',None)
subprocess.run([sys.executable,'-B','-u',str(calc/'verify.py'),str(src),*sys.argv[1:]],env=env,check=True)
