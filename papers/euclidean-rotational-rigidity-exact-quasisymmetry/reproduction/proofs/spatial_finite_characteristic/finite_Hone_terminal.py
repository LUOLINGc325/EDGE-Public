"""Full weighted sixth-order physical test of the two possible inner exponents of H alpha=1."""
from finite_corner_system import eliminate
from spatial_vertical_transport import profile_names
from flint import fmpq,fmpq_mpoly_ctx
from functools import lru_cache
from collections import defaultdict
from pathlib import Path
import sympy as S,sys,os
names=('e','i','K','J',*[s for s in profile_names if s not in ('A','k1','h30','h40')]);R=fmpq_mpoly_ctx.get(names);E,I,K,J,*ps=R.gens();Z=R.constant(0);O=R.constant(1);pr=dict(zip(names[4:],ps));pr.update(A=Z,h30=Z,h40=Z,k1=4*pr['m']-fmpq(57,22)*K)
def red(f,m):return (f%E**(m+1))%(I*I+1)
def cv(a,b,n,m):
    return [red(sum((a[j]*b[k-j] for j in range(max(0,k-len(b)+1),min(k+1,len(a))) if a[j] and b[k-j]),Z),m) for k in range(n+1)]
def inv0(v,m):
    raw=v.compose(Z,*R.gens()[1:]);assert all(sum(t)==t[1] for t in raw.to_dict());co=raw.compose(E,-I,*R.gens()[2:]);norm=(raw*co)%(I*I+1);assert norm.is_constant() and norm
    iv=co/norm.leading_coefficient();q=red(1-iv*v,m);t=O;out=O
    for j in range(m):t=red(t*q,m);out+=t
    return red(iv*out,m)
def inv(a,n,m):
    init=inv0(a[0],m);out=[init]
    for j in range(1,n+1):out.append(red(-init*sum((a[k]*out[j-k] for k in range(1,min(j+1,len(a)))),Z),m))
    return out
@lru_cache(None)
def prepare():
    raw=eliminate();out=[]
    for num,den in raw:
        tables=[]
        for poly in (num,den):
            parts=defaultdict(lambda:Z)
            for m,c in poly.to_dict().items():
                a,b,h=map(int,m[6:9]);p=int(m[0]-m[1]);la=3*a+4*b+2*h-2*p
                if 2*la+m[2]>6:continue
                er=p-a-b-h;ex=p-a-2*b;assert la>=0
                val=R.constant(c)*(fmpq(-16)**ex)*I**int((m[9]+er+ex)%4)
                for n,q in zip(profile_names,m[13:]):
                    if q:val*=pr[n]**int(q)
                if val:parts[tuple(map(int,(*m[3:6],er,ex,la,m[2])))]+=val
            tables.append({q:red(z,6) for q,z in parts.items() if red(z,6)})
        ar=-min(0,*(w[3] for t in tables for w in t));ax=-min(0,*(w[4] for t in tables for w in t))
        def wrap(d):
            out=[]
            for ws,c in d.items():
                l=list(ws);l[3]+=ar;l[4]+=ax;out.append((tuple((j,v) for j,v in enumerate(l) if v),c))
            return out
        out.append(tuple(wrap(tab) for tab in tables))
    return out
def valrows(n,m,st):
    @lru_cache(None)
    def pw(j,e):
        if e==1:return st[j][:n+1]
        return cv(pw(j,e//2),pw(j,e-e//2),n,m)
    @lru_cache(None)
    def term(t):
        if not t:return [O]+[Z]*n
        if len(t)==1:return pw(*t[0])
        return cv(term(t[:1]),term(t[1:]),n,m)
    def get(d):
        arr=[Z]*(n+1)
        for mon,c in d:
            for j,b in enumerate(term(mon)):
                if b:arr[j]+=b*c
        return [red(z,m) for z in arr]
    return [cv(get(a),inv(get(b),n,m),n,m) for a,b in prepare()]
def equations(r0,shape,geo,nmax,m):
    st=[[z] for z in (*shape,O*r0,*geo)];cc=[]
    for j in range(nmax+1):
        du,dv,c=valrows(j,m,st);cc.append(c[j])
        if j==nmax:break
        k,u,v,r,x,la,w=st
        def prod(a,b):return cv(a,b,j,m)
        def sm(z,s):return [red(v*s,m) for v in z]
        def sumv(*ls):return [red(sum(t,Z),m) for t in zip(*ls)]
        def const(a,c):s=a[:];s[0]+=c;return s
        l2=prod(la,la);rx=inv(prod(r,x),j,m);tl=prod(prod(l2,la),rx);a=const(sumv(sm(r,2),sm(prod(la,w),2*I),sm(tl,-fmpq(1,8))),2)
        dr=prod(r,sumv(u,sm(k,-1)));iv=inv(dr,j,m);dx=prod(x,sumv(a,sm(k,-1),sm(u,-1)));dw=sumv(sm(prod(la,prod(w,w)),-I),sm(prod(l2,inv(x,j,m)),I/8))
        for l,q in enumerate((v,du,dv,None,dx,sm(prod(la,k),-1),dw)):
            st[l].append((O if not j else Z) if l==3 else prod(iv,q)[j]/(j+1))
    return cc
def coef(z,j):
    return R.from_dict({(0,*m[1:]):c for m,c in z.to_dict().items() if m[0]==j})
def det(a):
    return red(a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])-a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])+a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]),0)
def rec(r0):
    fn=Path(f'far-hone6-{r0}.txt');base=[Z,O*(r0+2),Z];mat=[]
    for j in range(3):
        q=base[:];q[j]+=E;mat.append([coef(x,1) for x in equations(r0,q,(O*(r0+2),Z,Z),2,1)])
    mat=[list(a) for a in zip(*mat)];iv=inv0(det(mat),0);T=r0*(r0+2);la=fmpq(16,3)*E**2;b=la*(K+E*(I*r0/3+J))/T;xx=red((r0+2)*(1+2*T*b*b)*inv0(1-2*b+2*T*b*b,6),6);geo=(xx,la,E);sh=base[:]
    for j in range(1,7):
        rows=equations(r0,sh,geo,2,j);assert all(not red(t,j-1) for t in rows);src=[-coef(t,j) for t in rows];co=[]
        for l in range(3):
            zz=[a[:] for a in mat]
            for k in range(3):zz[k][l]=src[k]
            co.append(red(iv*det(zz),0))
        sh=[s+E**j*d for s,d in zip(sh,co)]
    out=equations(r0,sh,geo,6,6);assert all(not z for z in out[:3]);assert all(not red(z,5) for z in out[3:]),[(j,red(z,5)) for j,z in enumerate(out[3:])]
    eq=[coef(z,6) for z in out[3:]];fn.write_text('\n'.join(str(z) for z in eq));print('section',r0,[(len(z),z.total_degree()) for z in eq],flush=True);return eq
if __name__=='__main__':
    for rr in sys.argv[1:] or (1,2,3):rec(fmpq(rr))
