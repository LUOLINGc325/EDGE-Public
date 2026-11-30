"""A finite-field rank witness for the only possible h40 balance, s=3/4."""
from finite_corner_system import eliminate
from spatial_vertical_transport import profile_names
from flint import nmod_poly
from functools import lru_cache
from collections import defaultdict
import os,sys
P=int(os.getenv('FP','1009'));I=next(j for j in range(P) if j*j%P==P-1);E=nmod_poly([0,1],P);O=nmod_poly([1],P);Z=nmod_poly([],P)
def cst(v):return nmod_poly([int(v)%P],P)
def bind0(R,f):return (R+f) if R else f
def cv(a,b,n,m):return [sum((a[j]*b[k-j] for j in range(max(0,k-len(b)+1),min(k+1,len(a))) if a[j] and b[k-j]),Z).truncate(m+1) for k in range(n+1)]
def inv(a,n,m):
    out=[a[0].inverse_series_trunc(m+1)]
    for k in range(1,n+1):out.append((-out[0]*sum((a[j]*out[k-j] for j in range(1,min(k+1,len(a))) if a[j] and out[k-j]),Z)).truncate(m+1))
    return out
def prepare(param):
    raw=eliminate();idx=13+profile_names.index('h40')
    def row(q):
        Q=defaultdict(int);ofs=0
        for a,c in q.to_dict().items():
            if any(f for j,f in enumerate(a[13:],13) if j!=idx) or (not param and a[idx]):continue
            j=a[0]-a[1];e,n,h=a[6:9];t=e+2*n+h-j;la=e;rh=h
            if t<0:rh-=t;la+=2*t;t=0
            if 5*t+3*la+rh+5*a[2]>8:continue
            m=tuple(map(int,(a[3],a[4],a[5],n-h,t,la,rh,a[2])));Q[m]=(Q[m]+int(c.p)*pow(int(c.q),-1,P)*I**a[9]*param**int(a[idx]))%P;ofs=min(ofs,m[3])
        return Q,ofs
    out=[]
    for num,den in raw:
        a,x=row(num);b,y=row(den);ofs=min(x,y)
        def pack(q):
            z=[]
            for t,v in q.items():
                if v:
                    m=list(t);m[3]-=ofs;z.append((tuple((j,s) for j,s in enumerate(m) if s),v))
            return z
        out.append((pack(a),pack(b)))
    return out
def jets(n,m,st,raw):
    @lru_cache(None)
    def powr(k,j):
        if j==1:return st[k][:n+1]
        return cv(powr(k,j//2),powr(k,j-j//2),n,m)
    @lru_cache(None)
    def term(xs):
        if not xs:return [O]+[Z]*n
        if len(xs)==1:return powr(*xs[0])
        return cv(term(xs[:-1]),powr(*xs[-1]),n,m)
    def val(row):
        agg=[Z]*(n+1)
        for key,c in row:
            for j,v in enumerate(term(key)):
                if v:agg[j]+=v*c
        return [p.truncate(m+1) for p in agg]
    return lambda j:cv(val(raw[j][0]),inv(val(raw[j][1]),n,m),n,m)
def equations(center,shape,geo,nmax,cut,raw):
    st=[[p] for p in [*shape,center,*geo]];terminal=[]
    for z in range(nmax+1):
        eval=jets(z,cut,st,raw);du,dv,cc=(eval(i) for i in range(3));terminal.append(cc[z])
        if z==nmax:break
        k,u,v,q,t,la,rho,w=st
        def mult(x,y):return cv(x,y,z,cut)
        def sm(x,a):return [q*a for q in x]
        def plus(*seq):return [sum(a,Z).truncate(cut+1) for a in zip(*seq)]
        def const(x,a):s=x[:];s[0]+=a;return s
        a=const(plus(sm(q,-2*I),sm(mult(t,la),-2),sm(mult(la,w),2*I)),2);den=inv(mult(q,plus(u,sm(k,-1))),z,cut)
        rates=[v,du,dv,None,sm(mult(t,a),-1),sm(mult(la,k),-1),mult(rho,plus(a,sm(k,-2))),plus(sm(mult(la,mult(w,w)),-I),sm(mult(t,q),2))]
        for j,rr in enumerate(rates):
            st[j].append((O if z==0 else Z) if j==3 else (mult(den,rr)[z]*pow(z+1,-1,P)).truncate(cut+1))
    return terminal
def linear(A,b):
    import sympy as s
    M=s.Matrix(A).inv_mod(P);return [int(n)%P for n in M*s.Matrix(b)]
def run(ell,ang):
    assert 2*(ell*ell+1)==(ang+2)**2
    c=cst(ell-I);base=[cst(-I*ell*ang),cst(-ang),cst(ang*(1+ell*ell)*(ang+2*ell*ell*pow(ang+2,-1,P)))];r0=prepare(0);r1=prepare(1)
    mat=[]
    for j in range(3):
        sh=base[:];sh[j]+=E;mat.append([int(w[1]) for w in equations(c,sh,(Z,Z,Z,Z),2,1,r0)])
    mat=[list(a) for a in zip(*mat)]
    def rec(par,ww):
        shape=base[:];phys=r1 if par else r0;geo=(E**5,E**3,E,E**5*ww)
        for power in range(1,9):
            Q=equations(c,shape,geo,2,power,phys);assert all(not p.truncate(power) for p in Q)
            corr=linear(mat,[-int(q[power]) for q in Q]);shape=[q+(E**power)*c for q,c in zip(shape,corr)]
        cs=equations(c,shape,geo,5,8,phys);assert all(not q for q in cs[:3]);assert all(not q.truncate(8) for q in cs[3:]);return [int(q[8]) for q in cs[3:]]
    b=rec(0,0);ab=rec(0,1);hb=rec(1,0);a=[(x-y)%P for x,y in zip(ab,b)];h=[(x-y)%P for x,y in zip(hb,b)]
    import sympy as s
    M=s.Matrix([a,b,h]).T;det=int(M.det())%P;print('section',ell,ang,'W,t,h40 columns',M.tolist(),'det',det,flush=True)
    if not det:
        U=M[:2,:2];d=linear(U.tolist(),[-v for v in h[:2]])[1];print('d/h40',d,'angular constant',d*pow(ang+2,8,P)*pow(ang**3,-1,P)%P,flush=True)
    return det
if __name__=='__main__':
    det=run(7,8);assert det!=0
    if P==1009:assert det==62
