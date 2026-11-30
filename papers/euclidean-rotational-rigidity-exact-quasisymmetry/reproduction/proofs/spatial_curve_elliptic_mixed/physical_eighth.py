"""Rebuild and project the eighth-weight physical rows in three critical charts."""
from pathlib import Path
import gzip, os, sys, subprocess
import sympy as s
import spatial_curve_polar_faces as polar
root=Path(polar.__file__).resolve().parent
source=root/'spatial_curve_critical_seventh'
sys.path.insert(0,str(source))
from raw_fourth import build
from exact_reduce import get
import coupled_next, coupled_roots

def run():
    rows=build()
    assert not rows[0]
    for degree,(j,k) in [(2,(1,0)),(4,(0,3))]:
        with gzip.open(f'fourthFull_{degree}_{j}_{k}.txt.gz','wt') as destination:
            destination.write(str(rows[degree-1][j,k]))
    del rows
    get();coupled_roots.check();coupled_next.main()
    A,m,H,M0,h40=s.symbols('A m H M0 h40')
    hrows=[-3663*A-5346*H-131*M0**2+510*M0*m-379*m**2,
           169919436*A-238400360*H-49718085*M0**2+54587950*M0*m-4869865*m**2,
           1135146277265147265089955441843*A-172857134640744536750469798624*H+9552075869459249143960000420*m**2]
    env=os.environ.copy();env['PYTHONPATH']=os.pathsep.join((str(source),str(root)))
    for mode,expected in zip(('z1','z2','coupled'),hrows):
        subprocess.run([sys.executable,'-P',str(Path(__file__).with_name('critical_eighth.py')),mode,'2'],env=env,check=True,stdout=subprocess.DEVNULL)
        a,b=[s.sympify(Path(f'jet_{mode}_{key}2.raw').read_text().replace('^','**')) for key in ('T','Q')]
        p=a.diff(h40);assert p and not p.free_symbols;num=s.factor((b-a*b.diff(h40)/p)/expected);assert not num.free_symbols and num!=0
        print('physical H row',mode,expected,flush=True)
if __name__=='__main__':run()
