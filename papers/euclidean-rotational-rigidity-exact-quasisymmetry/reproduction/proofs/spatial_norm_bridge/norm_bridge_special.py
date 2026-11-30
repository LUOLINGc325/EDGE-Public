"""Weak-curvature generic angle with J=C-1/(16z), including the actual angular speed from D."""
from spatial_contact_certificate import physical_strain_rows,torsion_index
from planar_axis_certificate import names
from flint import fmpq_mpoly_ctx,fmpq
from functools import lru_cache
import sys
R=fmpq_mpoly_ctx.get(('l','n','e','w','C','b',*names[9:torsion_index]))
l,n,e,w,C,b,*pp=R.gens();zero=R.constant(0);one=R.constant(1)
P=dict(zip(names[9:torsion_index],pp));N=2
def trunc(f):
    return R.from_dict({m:c for m,c in f.to_dict().items() if m[2]<=N})
def red(f):
    f=trunc(f)%(l*l+n*n-C+e/16)
    return trunc(f%(C*b-1))
def mul(a,*args):
    for y in args:a=red(a*y)
    return a
def coef(f,j):
    return R.from_dict({(*m[:2],0,*m[3:]):c for m,c in f.to_dict().items() if m[2]==j})
@lru_cache(None)
def base():
    J=C-e/16;ij=red(sum((b*(b*e/16)**j for j in range(N+1)),zero))
    return J,ij,red(e*ij/16)
def jets(theta):
    J,ij,K=base();p=w-e*l;rad=mul(K,p)
    rates=(red(rad*l-theta*n),red(rad*n+theta*l),red(-2*e*p),red(-1-w*w+2*e*(n+w*l)+P['A']*e*e))
    def d(f):
        return red(sum((mul(t,f.derivative(i)) for i,t in enumerate(rates)),zero))
    out=[]
    for f in (l,n):
        z=[f]
        for j in range(3):z.append(red(d(z[-1])+mul(2*j*p,z[-1])))
        out.append(z)
    return out
def row(q,mx,arrays):
    out=zero
    for m,c in q.to_dict().items():
        power=(m[0]-m[1])//2+m[2];terms=[]
        for i,grp in enumerate((m[3:7],m[torsion_index:torsion_index+4])):
            for t,ex in enumerate(grp):
                power+=t*ex
                if ex:terms.extend([arrays[i][t]]*int(ex))
        j=mx-power;assert j>=0
        if j>N:continue
        f=c*e**int(j)*w**int(m[2])
        for y,ex in zip(pp,m[9:torsion_index]):
            if ex:f*=y**int(ex)
        out+=mul(f,*terms)
    return red(out)
def go():
    D,F,T=physical_strain_rows();J,ij,K=base()
    theta=mul(-ij/8,row(D,2,jets(zero)))
    print('theta',[(j,len(coef(theta,j)),str(coef(theta,j))[:190]) for j in range(N+1)],flush=True)
    assert coef(theta,0)==2
    js=jets(theta);assert row(D,2,js)==0
    for q,mx in ((F,3),(T,5)):
        h=row(q,mx,js)
        assert not coef(h,0)
        if mx==3:
            chi=-2*P['A']*P['k1']+4*P['A']*P['m']+2*P['h12']-4
            assert coef(h,1)==(chi+fmpq(3,2))*(1+w*w)**2
        else:
            assert not coef(h,1)
        for j in range(N+1):
            f=coef(h,j);print('constraint',mx,j,len(f),str(f)[:650],flush=True)
if __name__=='__main__':
    if len(sys.argv)>1:N=int(sys.argv[1])
    go()
