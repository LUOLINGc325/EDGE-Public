"""Exact local multiplicities of the two outer H orbits, with all physical perturbations zero."""
from finite_corner_system import eliminate
from flint import fmpq,fmpq_mpoly_ctx
from finite_singular import sg
from pathlib import Path
import sys
R=fmpq_mpoly_ctx.get(('x','k','u','v'));x,k,u,v=R.gens();O=R.constant(1);Z=R.constant(0)
def cv(q):
    dd=[{},{}]
    for m,c in q.to_dict().items():
        a,b,h=m[6:9];j=m[0]-m[1]
        if a or b or j!=h:continue
        assert not any(m[13:]) and not m[2]
        sig=int(h+m[9]);key=tuple(map(int,(h,*m[3:6])));phase=sig%2;dd[phase][key]=dd[phase].get(key,0)+c*(-16)**int(h)*(-1)**(sig//2)
    return tuple(R.from_dict(d) for d in dd)
def go():
    rows=[]
    for (a,b),p in zip(eliminate(),(1,0,1)):
        n=cv(a)[p];d=cv(b)[p if len(b)>1 else (0 if b.is_constant() else p)]
        assert d.is_constant() and d;rows.append(n/d.leading_coefficient())
    U,V,C=rows;rate=(x*(2-k-u),v,U,V);N=int(sys.argv[1]) if len(sys.argv)>1 else 5;fs=[]
    for j in range(N+1):
        print('poly',j,len(C),flush=True);fs.append(C.compose(O,k-2,u+3,v))
        if j<N:C=sum((a*C.derivative(i) for i,a in enumerate(rate)),Z)
    use='ring R=0,(k,u,v),ds;option(redSB);ideal I='+','.join(str(z) for z in fs)+';ideal B=std(I);B;dim(B);vdim(B);reduce(v^3,B);reduce(v^4,B);quit;'
    out=sg(use);Path('finite_Hpure.sing').write_text(use);assert 'B[3]=v3' in out and out.strip().splitlines()[-4:]==['0','3','0','0'];print(out,flush=True)
if __name__=='__main__':go()
