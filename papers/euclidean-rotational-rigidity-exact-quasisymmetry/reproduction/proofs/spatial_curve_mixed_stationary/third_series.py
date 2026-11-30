"""Original third curl through order five at the sole remaining secondary centre."""
from collections import defaultdict
from functools import lru_cache
from math import prod
from strong_contact import physical_centres, shared_centre
import sympy as s
from flint import fmpq,fmpq_mpoly_ctx
import spatial_curve_polar_faces as phys
A,m,K,v,H=s.symbols('A m k v h')
chi=fmpq(7,16);R=fmpq(1,128)
pp=lambda v:fmpq(str(v))
Hc,h04,h22,h40=s.symbols('H h04 h22 h40')
Rng=fmpq_mpoly_ctx.get(('B','k2','P2','du','dn'));B,k2,P2,du,dn=Rng.gens();O=Rng.constant(1);Z=Rng.constant(0)
def weight(e,d):
    profile_weights=[2,-2,-2,d,d,2,0,0,2,0,0,-2]
    return 2*e[0]+e[1]+sum((j+1)*e[2+j]+j*e[6+j] for j in range(4))+sum(a*b for a,b in zip(e[10:],profile_weights))

def make(raw,constants):
    terms=[(tuple(map(int,e)),c) for e,c in raw.to_dict().items() if not e[17] and not e[20]]
    pw=min(weight(e,-4) for e,c in terms)
    assert len({(sum(e[6:10])-e[0])%2 for e,c in terms})==1
    parts=defaultdict(lambda:Z)
    for e,c in terms:
        bp=weight(e,-4)-pw
        assert bp%6==0
        ndeg=sum(e[6:10])-e[0]
        cf=c*R**(ndeg//2)*B**(bp//6)
        for atom,exp in zip(constants,e[10:]):
            if exp:cf*=atom**exp
        pattern=tuple(i for i,num in enumerate(e[1:10]) for j in range(num))
        parts[e[0],pattern]+=cf
    return [(a,pat,co) for (a,pat),co in parts.items() if co]
def mul(a,b,N):
    return [sum((a[i]*b[j-i] for i in range(j+1)),Z) for j in range(N+1)]
def evaluate(N,U,E,W,pr):
    ll=[a-b for a,b in zip(W,U)]; nn=E.copy(); jets=[W,ll]
    for j in range(3):
        ll=mul(U,[(k*x) for k,x in enumerate(ll)],N);jets.append(ll)
    jets.append(nn)
    for j in range(3):
        nn=mul(U,[((k-1)*x) for k,x in enumerate(nn)],N);jets.append(nn)
    @lru_cache(None)
    def mon(pat):
        if not pat:return [O]+[Z]*N
        return mul(jets[pat[-1]],mon(pat[:-1]),N)
    return [sum((cf*mon(p)[N-j] for j,p,cf in row if j<=N),Z) for row in pr]
def check_higher(scaled):
    kk,mm=scaled
    hs,ms=shared_centre(s.Rational(7,16),s.Rational(1,128))
    cs=physical_centres()
    parsol={A:-1,m:mm,K:kk,v:mm-ms,H:hs}
    pconst=[-1,mm,kk+2*mm,None,None,cs[Hc].subs(parsol)-kk,hs-kk,0,
            cs[h40].subs(parsol),cs[h22].subs(parsol),0,cs[h04].subs(parsol)]
    constants=[(k2 if j==3 else P2) if val is None else pp(val)*O for j,val in enumerate(pconst)]
    pr=[make(row,constants) for row in phys.rows('finite')]
    assert [len(row) for row in pr]==[29,81,505]
    U=[chi*O];E=[O];W=[O]; eq={}
    for j in range(1,6):
        w=2*E[-1]+sum((W[k]*W[j-k]-U[k]*(j-k)*W[j-k] for k in range(1,j)),Z)
        if j==4:w-=B/R**2
        W.append(w/(chi*j-2))
        d,f,t=evaluate(j,U+[du],E+[dn],W,pr)
        md=[row.derivative(ix) for row in [d,f] for ix in [3,4]]
        a,b,c,e=md;det=a*e-b*c
        assert det and not det.derivative(3) and not det.derivative(4)
        d0=d-a*du-b*dn;f0=f-c*du-e*dn
        assert not any(p.derivative(k) for k in (3,4) for p in [d0,f0])
        uu=(b*f0-e*d0)/det;nn=(c*d0-a*f0)/det
        U.append(uu);E.append(nn)
        out=t-t.derivative(3)*du-t.derivative(4)*dn+t.derivative(3)*uu+t.derivative(4)*nn
        assert not out.derivative(3) and not out.derivative(4)
        if out:
            sx=s.symbols('B k2 P2 du dn')
            sp=s.factor(sum(s.Rational(str(c))*s.prod(x**j for x,j in zip(sx,ex) if j) for ex,c in out.to_dict().items()))
            eq[j]=sp
    assert set(eq)=={4,5}
    bb,kk,pp2=sx[:3]
    assert all(s.expand(s.diff(val,kk)-s.diff(val,pp2))==0 for val in eq.values())
    solutions=s.solve([q.subs(pp2,0) for q in eq.values()],[bb,kk],dict=True)
    assert len(solutions)==1
    bbval=solutions[0][bb]
    assert bbval==s.Rational(39779983874715706516798860004470801837269396711271587,
                             1151092418045614990551987121705655608368664365900000)
    assert bbval>0
    print('Physical third row gives b^6 =',bbval,'whereas b^6=-A^3<0.',flush=True)
