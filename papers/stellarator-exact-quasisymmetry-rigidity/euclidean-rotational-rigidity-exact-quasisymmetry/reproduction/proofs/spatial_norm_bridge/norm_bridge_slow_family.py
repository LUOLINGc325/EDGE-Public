"""Weak-curvature generic angular expansion for J=C+B z^(-1/4)+D/z, chi=24D."""
from spatial_contact_certificate import physical_strain_rows,torsion_index
from planar_axis_certificate import names
from flint import fmpq,fmpq_mpoly_ctx
from functools import lru_cache
from collections import defaultdict
import sys
R=fmpq_mpoly_ctx.get(('l','n','s','W','C','ic','B','d',*names[9:torsion_index]))
l,n,s,w,C,b,B,dd,*pp=R.gens();zero=R.constant(0);one=R.constant(1);N=3
P=dict(zip(names[9:torsion_index],pp));eps=s**4;J=C+B*s+dd*eps
def tr(f):return R.from_dict({m:c for m,c in f.to_dict().items() if m[2]<=N})
def rd(f):return tr(tr(f)%(l*l+n*n-J))%(C*b-1)
def mul(a,*args):
    for z in args:a=rd(a*z)
    return a
def cf(f,j):return R.from_dict({(*m[:2],0,*m[3:]):c for m,c in f.to_dict().items() if m[2]==j})
def inv(f):
    o=cf(f,0);assert o==C or o==8*C
    g=b if o==C else b/8;dg=rd((o-f)*g);return rd(sum((mul(g,mul(one,*([dg]*i))) for i in range(N+1)),zero))
def jets(th):
    K=mul(-s*J.derivative(2)/4,inv(J));p=w-eps*l
    rr=mul(K,p)
    rates=(rd(mul(rr,l)-mul(th,n)),rd(mul(rr,n)+mul(th,l)),rd(-s*p/2),rd(-1-w*w+2*eps*(n+w*l)+P['A']*eps*eps))
    diff=lambda f:rd(sum((mul(y,f.derivative(i)) for i,y in enumerate(rates)),zero))
    blocks=[]
    for f in (l,n):
        zz=[f]
        for j in range(3):zz.append(rd(diff(zz[-1])+mul(2*j*p,zz[-1])))
        blocks.append(zz)
    return blocks
def row(q,mx,js):
    out=zero
    hp=2+12*dd-2*P['A']*P['m']+P['A']*P['k1']
    for m,c in q.to_dict().items():
        wgt=(m[0]-m[1])//2+m[2];ys=[]
        for ii,grp in enumerate((m[3:7],m[torsion_index:torsion_index+4])):
            for j,ex in enumerate(grp):wgt+=j*ex;ys.extend([js[ii][j]]*int(ex))
        j=4*(mx-wgt);assert j>=0
        if j>N:continue
        f=c*s**int(j)*w**int(m[2])
        for a,ex in zip(pp,m[9:torsion_index]):
            if ex:f*= (hp if a==P['h12'] else a)**int(ex)
        out+=mul(f,*ys)
    return rd(out)
def go():
    D,F,T=physical_strain_rows();EJ=-s*J.derivative(2)/4
    Pi=rd(8*J+(eps*eps-16*eps*EJ)*n)
    th=mul(-inv(Pi),row(D,2,jets(zero)))
    print('theta',[(j,len(cf(th,j)),str(cf(th,j))[:150])for j in range(N+1)],flush=True)
    assert row(D,2,jets(th))==0
    for q,mx in ((F,3),(T,5)):
        f=row(q,mx,jets(th))
        for j in range(N+1):
            g=cf(f,j)
            if g:
                f0=B*(5*w*w-2 if mx==3 else 5*w**4-60*w*w+12)
                assert j==1 and not g%f0 and (g//f0).is_constant()
                print('row',mx,'first',j,'coefficient',g,flush=True);break
if __name__=='__main__':
    if len(sys.argv)>1:N=int(sys.argv[1])
    go()
