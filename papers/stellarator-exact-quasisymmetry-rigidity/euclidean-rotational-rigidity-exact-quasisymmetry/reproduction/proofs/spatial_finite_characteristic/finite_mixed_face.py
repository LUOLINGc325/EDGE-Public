"""Exact all-profile Frobenius system on the single weighted exceptional divisor."""
from spatial_vertical_transport import ring as rawring
from flint import fmpq, fmpq_mpoly_ctx
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
import ast,os,time
import sympy as sp
from finite_singular import sg
ctx=fmpq_mpoly_ctx.get(('h','n','d','b','i'));h,n0,d,b,i=ctx.gens();Z=ctx.constant(0);O=ctx.constant(1)
NMAX=int(os.getenv('FN','8'))
def red(p):return p%(i*i+1)
def cv(a,b,n):return [red(sum((a[j]*b[k-j] for j in range(max(0,k-len(b)+1),min(k+1,len(a))) if a[j] and b[k-j]),Z)) for k in range(n+1)]
def inv(a,n):
    A=a[0];ia=red(A.compose(h,n0,d,b,-i));N=red(A*ia);assert N.is_constant();ia/=next(iter(N.to_dict().values()));x=[ia]
    for k in range(1,n+1):x.append(red(-ia*sum((a[j]*x[k-j] for j in range(1,min(k+1,len(a))) if a[j] and x[k-j]),Z)))
    return x
def inputdata():
    def get(l,s):
        pp=ast.literal_eval(Path('corner-full-'+l+'-'+s+'.json').read_text())
        return [(tuple((k,int(x)) for k,x in enumerate((p[3],p[4],p[5],p[7]+p[6]//2,p[8]+p[6]//2)) if x),fmpq(c)*i**p[9]) for p,c in pp]
    return [(get(l,'num'),get(l,'den')) for l in ('U','V','C')]
def jets(y,st,raw):
    @lru_cache(None)
    def power(k,e):
        if e==1:return st[k][:y+1]
        return cv(power(k,e//2),power(k,e-e//2),y)
    @lru_cache(None)
    def mon(m):
        if not m:return [O]+[Z]*y
        if len(m)==1:return power(*m[0])
        return cv(mon(m[:-1]),power(*m[-1]),y)
    def p(xs):
        out=[Z]*(y+1)
        for m,c in xs:
            for j,v in enumerate(mon(m)):
                if v:out[j]+=c*v
        return [red(q) for q in out]
    return lambda j:cv(p(raw[j][0]),inv(p(raw[j][1]),y),y)[y]
def run():
    w=sp.symbols('k u v');k,u,v=w;hh=k+u
    field=(v,hh*(2-k-hh)-v,-2*hh*k*k-2*hh*k-2*hh*v+4*hh-2*k**3-4*k*k-4*k*v-2*v);J=sp.Matrix(field).jacobian(w).subs({k:-2,u:2,v:0});assert J.charpoly().as_expr().factor()==(J.charpoly().gen-4)**2*(J.charpoly().gen-2)
    row=inputdata();k1=-d+i*h/16;k2=3*i*n0-3*b/2-i*h*d/64+h*h/512
    k=[-2*O];u=[2*O];v=[Z];q=[Z];g=[Z];st=[k,u,v,q,g];out=[]
    for f in range(1,NMAX+1):
        for arr in st:arr.append(Z)
        if f<=2:
            k[f]=(k1,k2)[f-1];u[f]=(d,b)[f-1];v[f]=2*f*k[f];g[f]=(h,Z)[f-1];q[f]=(Z,n0)[f-1]
        if f>=2:
            dr=lambda ss:[j*x for j,x in enumerate(ss)]
            a=[O*2]+[-2*i*x for x in q[1:]]
            def minus(*vs):return [red(x[0]-sum(x[1:],Z)) for x in zip(*vs)]
            gu=cv(g,minus(a,k,u),f)[f]-cv(a,dr(g),f)[f];g[f]+=gu/(2*(f-1))
            if f>2:
                qu=cv(q,minus(u,k),f)[f]-cv(a,dr(q),f)[f];q[f]+=qu/(2*(f-2))
                val=jets(f,st,row)
                R=(v[f]-cv(a,dr(k),f)[f],val(0)-cv(a,dr(u),f)[f],val(1)-cv(a,dr(v),f)[f])
                invmat=(2*f*sp.eye(3)-J).inv()
                for j,arr in enumerate(st[:3]):arr[f]+=red(sum((fmpq(str(c))*v for c,v in zip(list(invmat[j,:]),R)),Z))
        val=jets(f,st,row);p=val(2);print('mixed',f,len(p),flush=True)
        if f<4:assert not p
        else:
            # Normalize by the constant factor used in the eliminated C.
            p=red(i*p)/(2**39);out.append(p);Path(f'mixed-q{f}.dat').write_text(repr([(tuple(map(int,m)),str(c)) for m,c in p.to_dict().items()]))
    if NMAX<5:return
    f=[str(red(x.compose(O,n0,d,b,i))).replace('^','^') for x in out]
    src='ring R=(0,i),(d,b,n,inv),dp;minpoly=i2+1;option(redSB);ideal I='+','.join(f)+',inv*n-1;ideal G=std(I);G;dim(G);vdim(G);quit;'
    Path('mixed-face.sing').write_text(src);print(sg(src),flush=True)
if __name__=='__main__':run()
