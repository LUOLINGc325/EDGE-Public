"""Detect every invariant component of a polarized normal obstruction."""
from finite_mixed_W import decode,Path,rr,pp,G,zero,one
from functools import lru_cache
import sympy as S
r,p=rr.n,pp.n;t=r*(r+2);B=p*p+2*t;D=B-2*p;Dr=t*(p*p-4*p+6*t);Dp=2*p*(r+1)*(p*p-2*p+4*t)
def mat(f):return f.derivative(0)*Dr+f.derivative(1)*Dp
def inv(f):
    if not f or f.is_constant():return f
    f//=f.gcd(f.derivative(0)).gcd(f.derivative(1));return f.gcd(mat(f))
def run(files):
    exact={'mixed-W-0.txt':((p,),(D,)),'mixed-lag-h40.txt':((B,),(p,)),'mixed-wsol-h40.txt':((B,D),(p,))}
    for fn in files:
        q=decode(Path(fn).read_text());print(fn,flush=True)
        for txt,pol in [('num',q.n),('den',q.d)]:
            z=inv(pol);factors=tuple(f for f,m in z.factor()[1]);allowed=exact[fn][int(txt=='den')]
            assert len(factors)==len(allowed) and all(any(not f%v and not v%f for v in allowed) for f in factors)
            print(txt,[(str(f) if len(f)<=30 else 'terms='+str(len(f)),m) for f,m in z.factor()[1]],flush=True)
if __name__=='__main__':
    assert not (mat(t*D)*p-3*t*D*Dp)
    run(['mixed-W-0.txt','mixed-lag-h40.txt','mixed-wsol-h40.txt'])
