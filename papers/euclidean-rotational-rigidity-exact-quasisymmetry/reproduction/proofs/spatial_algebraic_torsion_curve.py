"""Newton coefficients ruling out a 2D phase with torsion algebraic over curvature."""
from fractions import Fraction
from collections import defaultdict
from functools import lru_cache
from math import prod
import sympy as s
from flint import fmpq_mpoly_ctx, fmpq
from spatial_contact_certificate import physical_strain_rows, torsion_index as ti
from planar_axis_certificate import names, ia, relation, w as physical_w
from spatial_homogeneous_certificate import build_system

ctx=fmpq_mpoly_ctx.get(('z','iz','w','l','il','v','y','t',*('M'+str(i) for i in range(6)),*names[9:ti]));g=ctx.gens();z,iz,w,l,il,v,y,t=g[:8];ms=g[8:14];pr=g[14:];A=pr[0];zero=ctx.constant(0)
def red(poly):
    d=defaultdict(lambda:fmpq(0))
    for k,c in poly.to_dict().items():
        q=list(map(int,k));a=min(q[0],q[1]);q[0]-=a;q[1]-=a;a=min(q[3],q[4]);q[3]-=a;q[4]-=a;d[tuple(q)]+=c
    return ctx.from_dict({k:c for k,c in d.items() if c})
def der(poly,yval=y):
    rate=(2*z*(w-l),-2*iz*(w-l),A+w*w-z*z+2*z*ms[0],v,-il*il*v,yval,t,zero,*[2*(w-l)*m for m in ms[1:]],zero)
    return red(sum((poly.derivative(i)*a for i,a in enumerate(rate) if a),zero))
def copy(row):
    mj=[ms[0]]
    for _ in range(3):mj.append(der(mj[-1]))
    acc=zero
    for e,c in row:
        ze=(e[0]-e[1])//2;term=fmpq(c)*(z if ze>=0 else iz)**abs(ze)*w**e[2]
        for v,ex in zip((l,g[5],y,t),e[3:7]):
            if ex:term*=v**ex
        for v,ex in zip(pr,e[9:ti]):
            if ex:term*=v**ex
        for v,ex in zip(mj,e[ti:]):
            if ex:term*=v**ex
        acc+=term
    return red(acc)
@lru_cache(None)
def field_and_constraints():
    draw,fraw,traw=physical_strain_rows()
    fraw=(fraw+5*ia**2*physical_w**2*draw/3)%relation
    D,F,T=(copy(tuple((tuple(map(int,e)),str(c)) for e,c in row.to_dict().items())) for row in (draw,fraw,traw))
    assert D.derivative(6)==-16*l
    P=red((D+16*l*y)*il/16)
    imgs=list(g)
    imgs[6],imgs[7]=P,der(P,P)
    return P,red(F.compose(*imgs)),red(T.compose(*imgs))

b,c0,c1,c7,u=s.symbols('b c0 c1 c7 u',nonzero=True)
symbolic_profile=s.symbols(' '.join(names[9:ti]));profile=dict(zip(names[9:ti],symbolic_profile)); zj=b**-4
M=[c0*int(j==0)+(-1)**j*c1*b**4+s.Rational(-7,4)**j*c7*b**7 for j in range(6)]
def part(q,K,N,py,pv):
    g=0
    for e,a in q.to_dict().items():
        j=int(e[2]+e[5]);k=int(e[3]-e[4]+e[5])
        if (N-j,K-k+N-j)!=(py,pv):continue
        x=s.Rational(str(a))*zj**int(e[0]-e[1])*u**int(e[5])
        for a,n in zip((*M,*symbolic_profile),e[8:]):
            if n:x*=a**int(n)
        g+=x
    return s.factor(g)
def rate(p):return s.factor(-b*p.diff(b)/2)
def verify():
    wscale=(2,3,4)
    lscale=(1,1,2)
    syms=s.symbols('m0:6')
    Z=s.Symbol('Z',nonzero=True)
    scratch=[0,0]
    def head(q,k,n):
        result=0
        for e,a in q.to_dict().items():
            j=int(e[2]+e[5]);ll=int(e[3]-e[4]+e[5]);delta_y=n-j;delta_v=k-ll+delta_y
            assert delta_y>=0 and delta_v>=0
            if delta_y==0:
                assert delta_v in (0,2,4)
                if delta_v==0:
                    result+=s.Rational(str(a))*Z**int(e[0]-e[1])*u**int(e[5])*prod(o**int(nn) for o,nn in zip((*syms,*symbolic_profile),e[8:]) if nn)
        return s.factor(result)
    P,F,T=field_and_constraints()
    p0,f0,t0=[head(q,k,n) for q,k,n in zip((P,F,T),lscale,wscale)]
    n0=6*syms[0]*u**3-8*syms[0]*u**2+9*syms[0]*u-4*syms[1]*u**2-2*syms[1]*u-28*syms[1]-8*syms[2]*u-44*syms[2]-16*syms[3]
    assert s.expand(p0+u*(2*u-1)/2)==0
    assert s.expand(f0+8*n0)==0
    assert s.expand(t0-2*f0+4*Z*u*(32*u**3-32*u**2+20*u-45))==0

    rows=[[part(q,k,n,yy,vv) for yy,vv in ((0,0),(1,0),(0,2),(0,4))]
          for q,k,n in zip((P,F,T),lscale,wscale)]
    p,f,t=rows
    H=[s.factor(q-2*r) for q,r in zip(t,f)]
    pivot=s.factor(H[0].diff(u).subs(u,0))
    assert pivot==180/b**4
    tests=[]
    for idx,delta in [(1,-1),(2,0)]:
        ui=s.factor(-H[idx].subs(u,0)/pivot)
        residual_f=s.factor(f[0].diff(u).subs(u,0)*ui+f[idx].subs(u,0))
        residual_d=s.factor(rate(ui)+delta*ui-(p[0].diff(u).subs(u,0)-1)*ui-p[idx].subs(u,0))
        tests.append((residual_f,residual_d))
    yy=2*(327*b**11*c7-24*b**8*c1+40*b**4*(c0-profile['m'])-216)/b**4
    vv=-7*b**8*(637*b**6*c7**2+200*b**3*c1*c7+4*c1**2)/45
    assert s.expand(tests[0][0]-yy)==0 and tests[0][1]==0 and s.expand(tests[1][1]-vv)==0

    chi=s.Symbol('chi')
    spec={c1:0,c7:0,profile['h12']:(chi+2*profile['A']*profile['k1']-4*profile['A']*profile['m']+4)/2}
    p,f,H=[[s.factor(v.subs(spec)) for v in q] for q in (p,f,H)]
    def term(q,U2,U4):
        return s.factor(q[3].subs(u,0)+q[2].diff(u).subs(u,0)*U2+q[0].diff(u,2).subs(u,0)*U2**2/2+q[0].diff(u).subs(u,0)*U4)
    U2=s.factor(-H[2].subs(u,0)/pivot)
    U4=s.factor(-term(H,U2,0)/pivot)
    g4=s.factor(rate(U4)-2*U2**2-(term(p,U2,U4)-U4-U2**2))
    assert U2==-b**4*chi/24 and U4==b**8*chi**2/12960
    assert g4==-7*b**8*chi**2/25920 and s.expand(tests[1][0].subs(spec))==0
    for q in (p,f,H):
        assert all(q[i].subs({u:0,chi:0})==0 for i in (0,2,3))
    print('Verified the full Laurent support and the origin, y, v^2 and v^4 bands of the physical scalar equations.')

def directions():
    W,L,R=s.symbols('W L R')
    f,cc=build_system(0)
    def val(f,w,l):
     return sum(s.Rational(str(v))*w**int(e[1])*l**int(e[2])*R**int(e[4]) for e,v in f.to_dict().items() if not any(e[j] for j in [0,3,5,6,7,8,9,10]))
    for w,l,unit in [(1,L,'W'),(0,1,'L')]:
     f0=s.factor(val(cc[0],w,l));rr=s.factor(val(f[4],w,l)-R*(1 if unit=='W' else R))
     if unit=='W':
        ll=s.factor(val(f[2],w,l)-L); d=lambda q:s.expand(ll*q.diff(L)+rr*q.diff(R))
        jets=[f0]
        for j in range(3):jets.append(d(jets[-1]))
        G=[y.as_expr() for y in s.groebner(jets,R,L,order='lex').polys]
        assert s.expand(G[0]-(-32*L**4/3+12*L**3-10*L**2/3+L+R))==0 and G[1]==L**5-L**4
     else:
        assert s.gcd(f0,s.expand(rr*f0.diff(R)))==1

if __name__=='__main__':
    directions()
    verify()
