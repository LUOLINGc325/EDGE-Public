"""Transverse equations at a regular point of the N-face ordinary conic."""
from finite_corner_system import eliminate
from spatial_vertical_transport import profile_names
from flint import fmpq_mpoly_ctx,fmpq
from functools import lru_cache
from collections import defaultdict
from pathlib import Path
import os,time,sympy as S
deg=int(os.getenv('FD','1'));nmax=int(os.getenv('FN','5'));ell0=int(os.getenv('ELL','7'));ang0=int(os.getenv('OCT','8'))
ctx=fmpq_mpoly_ctx.get(('d','i','K','U','V','T','L','P','W',*profile_names));allv=ctx.gens();ed,i,K,U,V,T,L,P,W,*pars=allv;Z=ctx.constant(0);O=ctx.constant(1)
@lru_cache(None)
def cst(v):return ctx.constant(fmpq(v))
def red(p):return (p%(ed**(deg+1)))%(i*i+1)
def C(v):return v if hasattr(v,'to_dict') else cst(v)
def mul(a,b):return red(a*b)
def invc(x):
    b=red(x.compose(Z,*allv[1:]));assert all(sum(c)==c[1] for c in b.to_dict())
    if not b:return 1/0
    rr=red(b.compose(*[( -v if ind==1 else v) for ind,v in enumerate(allv)]));N=red(b*rr);assert N.is_constant()
    inv=rr/next(iter(N.to_dict().values()));v=red(1-inv*x);t=O;s=O
    for _ in range(deg):t=red(t*v);s+=t
    return red(inv*s)
def conv(a,b,n):
    return [red(sum((a[j]*b[k-j] for j in range(max(0,k-len(b)+1),min(k+1,len(a))) if a[j] and b[k-j]),Z)) for k in range(n+1)]
def inverse(a,n):
    u=invc(a[0]);out=[u]
    for k in range(1,n+1):out.append(-mul(u,sum((a[j]*out[k-j] for j in range(1,min(k+1,len(a))) if a[j] and out[k-j]),Z)))
    return out

def conversion(q):
    terms=defaultdict(lambda:Z);mind=0
    for m,c in q.to_dict().items():
        a,b,h=map(int,m[6:9]);j=int(m[0]-m[1]);base=a+2*b+h-j;la=a;rho=h
        if base<0:rho-=base;la+=2*base;base=0
        assert la>=0
        if base+la+rho>deg:continue
        key=tuple(map(int,(m[3],m[4],m[5],b-h,base,la,rho,m[2])));co=c*i**int(m[9])
        for p,s in zip(pars,m[13:]):
            if s:co*=p**int(s)
        terms[key]+=co;mind=min(mind,b-h)
    return [(k,red(c)) for k,c in terms.items() if c],mind

@lru_cache(None)
def data():
    out=[]
    for num,den in eliminate():
        a,aa=conversion(num);b,bb=conversion(den);ofs=-min(aa,bb)
        def pack(xs):return [(tuple((j,e+(ofs if j==3 else 0)) for j,e in enumerate(k) if e+(ofs if j==3 else 0)),v) for k,v in xs]
        out.append((pack(a),pack(b)))
    return out

def jexp(n,st):
    @lru_cache(None)
    def power(k,e):
        if e==0:return [O]+[Z]*n
        if e==1:return st[k][:n+1]
        return conv(power(k,e//2),power(k,e-e//2),n)
    @lru_cache(None)
    def mon(m):
        if len(m)==1:return power(*m[0])
        if not m:return [O]+[Z]*n
        return conv(mon(m[:-1]),power(*m[-1]),n)
    def row(terms):
        out=[Z]*(n+1)
        for monom,coeff in terms:
            arr=mon(monom)
            for j,x in enumerate(arr):
                if x:out[j]+=coeff*x
        return [red(p) for p in out]
    def ratio(num,den):return conv(row(num),inverse(row(den),n),n)
    return ratio
def calculation():
    J=ell0**2+1;assert (ang0+2)**2==2*J
    q0=ell0-i;k0=-i*ell0*ang0;u0=-ang0;v0=ang0*J*(ang0+fmpq(2*ell0**2,ang0+2));st=[[k0+ed*K],[u0+ed*U],[cst(v0)+ed*V],[q0],[ed*T],[ed*L],[ed*P],[W]];contr=[];physical=data()
    for n in range(nmax+1):
        ev=jexp(n,st);du,dv,cons=(ev(*row) for row in physical);contr.append(cons[n]);print(n,'row terms',len(cons[n]),flush=True)
        if n==nmax:break
        k,u,v,q,t,la,rho,w=st
        def cv(a,b):return conv(a,b,n)
        def m3(a,b,c):return cv(cv(a,b),c)
        def assign(a,b=1):return [red(s*b) for s in a]
        def add(*vs):return [red(sum(sa,Z)) for sa in zip(*vs)]
        def add0(v,a):v=v[:];v[0]+=a;return v
        uq=cv(q,add(u,assign(k,-1)));den=inverse(uq,n);a=add0(add(assign(q,-2*i),assign(cv(t,la),-2),assign(cv(la,w),2*i)),2)
        rr=[v,du,dv,None,assign(cv(t,a),-1),assign(cv(la,k),-1),cv(rho,add(a,assign(k,-2))),add(assign(cv(la,add0(cv(w,w),pars[0])),-i),assign(cv(t,q),2))]
        for l,rate in enumerate(rr):
            if l==3:st[l].append(O if n==0 else Z);continue
            st[l].append(cv(den,rate)[n]/(n+1))
    return contr

def spoly(q):
    names=S.symbols(' '.join(ctx.names()));syms=list(names);syms[1]=S.I
    return sum(S.Rational(str(c))*S.prod([v**int(s) for v,s in zip(syms,l) if s]) for l,c in q.to_dict().items())

def transverse(cs):
    store=Path(f'conic-{ell0}-{ang0}-d{deg}-n{nmax}.dat');store.write_text(repr([[(tuple(map(int,m)),str(c)) for m,c in x.to_dict().items()] for x in cs]));un=S.symbols('K U V');d=S.Symbol('d');lin=[spoly(x).expand().coeff(d,1) for x in cs];A,B=S.linear_eq_to_matrix(lin,un);assert A[:3,:].rank()==3
    sol=[S.factor(p) for p in A[:3,:].inv()*B[:3,:]]
    print('normal core solution',sol,flush=True)
    for n,x in enumerate(lin[3:],3):print('obstruction',n,S.factor(S.expand(x.subs(dict(zip(un,sol)))),extension=S.I),flush=True)

def second(cs):
    if deg<2:return
    un=S.symbols('K U V');d=S.Symbol('d');t,l,p,w=S.symbols('T L P W')
    pvars=[spoly(x) for x in cs]
    one=[x.expand().coeff(d,1) for x in pvars];two=[x.expand().coeff(d,2) for x in pvars]
    A,B=S.linear_eq_to_matrix(one,un);G=A[:3,:].inv();normal=dict(zip(un,[S.expand(v) for v in G*B[:3,:]]))
    two=S.Matrix([S.expand(x.xreplace(normal)) for x in two]);vv=two[3:,:]-A[3:,:]*G*two[:3,:]
    first=S.Matrix(one[3:])-A[3:,:]*G*S.Matrix(one[:3]);alpha=[S.expand(x).coeff(w).coeff(l) for x in first]
    rel=[]
    for j,x in enumerate(vv):
        x=S.expand(x/alpha[j]);f=S.Poly(x,t,l,p);print('quadratic',j+3,[(m,S.factor(c,extension=S.I)) for m,c in f.terms()],flush=True);rel.append(x)
    for j,x in enumerate(rel[1:],4):
        f=S.Poly(S.expand(x-rel[0]),t,l,p);print('kill W',j,[(m,S.factor(c,extension=S.I)) for m,c in f.terms()],flush=True)
if __name__=='__main__':
    cs=calculation();transverse(cs);second(cs)
