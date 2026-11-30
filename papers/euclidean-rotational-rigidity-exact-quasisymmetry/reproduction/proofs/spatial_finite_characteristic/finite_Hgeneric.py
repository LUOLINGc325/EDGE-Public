"""All-x linear differential normals of the finite H trajectories."""
from finite_corner_system import eliminate
from spatial_vertical_transport import profile_names
from flint import fmpq,fmpq_mpoly_ctx
from collections import defaultdict
from functools import lru_cache
import sympy as S
from pathlib import Path
import sys
G=fmpq_mpoly_ctx.get(('x','i'));gx,gi=G.gens();g0=G.constant(0);g1=G.constant(1)
x=S.Symbol('x');I=S.I
def rec(q):return q%(gi*gi+1)
def sym(q):return S.factor(sum(S.Rational(str(c))*x**int(k[0])*I**int(k[1]) for k,c in rec(q).to_dict().items()),extension=I)
def bld(ax):
    a=fmpq(str(ax));axes=(-2+a*gx,2+(1-a)*gx,a*gx*(2-gx),gx)
    @lru_cache(None)
    def pw(i,d):return axes[i]**int(d)
    def part(q):
        out=defaultdict(lambda:g0)
        for m,c in q.to_dict().items():
            aa,b,h=map(int,m[6:9]);j=int(m[0]-m[1]);tt=aa+2*b+h-j;la=aa
            if tt<0:b-=tt;h-=tt;la+=2*tt;tt=0
            if la+b>1 or (la+b==1 and tt>2):continue
            key=(tt,la,b,int(m[2]),*[name for name,e in zip(profile_names,m[13:]) for j in range(int(e))])
            axis=gi**int((m[9]+h)%4)*int((-16)**h)*c
            for j,po in enumerate((*m[3:6],h)):axis*=pw(j,int(po))
            out[key]+=axis
        return {z:sym(q) for z,q in out.items() if rec(q)}
    raw=eliminate();base=(0,0,0,0)
    den=[part(b) for n,b in raw]
    assert all(set(d)<={base,(0,0,1,0)} for d in den),den
    dd=[d[base] for d in den]
    c0=[part(num) for num,d in raw]
    sources={}
    tags=sorted(set().union(*c0))
    for t in tags:
        if t==base:continue
        sources[t]=[S.cancel((ci.get(t,0)-ci.get(base,0)*di.get(t,0)/d)/d) for ci,di,d in zip(c0,den,dd)]
    grad=S.Matrix([[part(num.derivative(i)).get(base,0)/d for i in (3,4,5)] for (num,den),d in zip(raw,dd)])
    grad,lc=grad[:2,:],grad[-1,:]
    zs=S.Matrix([-2+ax*x,2+(1-ax)*x,ax*x*(2-x)])
    A=x*(2-x);J=S.Matrix([[0,0,1]]).col_join(grad)+zs.diff(x)*S.Matrix([[x,x,0]])
    return zs,J,lc,sources
def norm(a):
    zs,J,lc,sources=bld(a);A=x*(2-x);k,u,v=zs;norm=lambda h:S.factor(h,extension=I);delta=lambda z:z.applyfunc(lambda w:norm(A*w.diff(x)))
    row=[lc]
    for j in range(2):row.append((delta(row[-1])+row[-1]*J).applyfunc(norm))
    M=S.Matrix.vstack(*row);pivs=M.rref()[1];inds=M.T.rref()[1];piv=list(pivs);sub=M.extract(inds,piv).inv()
    print('rank',a,piv,inds,flush=True)
    sol={};null=[j for j in range(3) if j not in piv]
    sources.setdefault((1,1,0,0),[0,0,0]);sources.setdefault((0,1,0,1),[0,0,0]);sources.setdefault((0,0,1,0),[0,0,0])
    alltags=[*sources]
    if null:
        c=M[:,null[0]];sol['free']=S.Matrix([1 if j in null else 0 for j in range(3)])
        for j,y in zip(piv,-sub*c.extract(inds,[0])):sol['free'][j]=norm(y)
        print('free',a,sol['free'].T,flush=True)
    for tag in alltags:
        tt,la,q,w,*pr=tag
        if q and (tt or w or pr):continue
        if la==0 and q==0:continue
        U,V,F=sources[tag]
        dx=(2*I*x if tag==(0,1,0,1) else -2*x if tag==(1,1,0,0) else -2*I*x if tag==(0,0,1,0) else 0)
        force=S.Matrix([0,U,V])-zs.diff(x)*dx;f0=u-k if q else -k-2*tt
        qq=[norm(F)]
        for j in range(2):qq.append(norm(A*S.diff(qq[-1],x)+f0*qq[-1]+(row[j]*force)[0]))
        src=S.Matrix(qq);h=S.zeros(3,1)
        for j,y in zip(piv,-sub*src.extract(inds,[0])):h[j]=norm(y)
        lhs=(M*h+src).applyfunc(norm);defect=(delta(h)+f0*h-J*h-force).applyfunc(norm)
        if null:
            defect=(defect-sol['free']*defect[null[0]]).applyfunc(norm)
        assert all(S.expand(v)==0 for v in lhs)
        if a==S.Rational(1,2) and q:assert any(S.expand(v)!=0 for v in defect)
        else:assert all(S.expand(v)==0 for v in defect)
        print('source',a,tag,'compatibility',not any(S.expand(v)!=0 for v in defect),flush=True)
        sol[tag]=h
    if null:
        f=sol['free'];hd=(J*f-delta(f)).applyfunc(norm);rate=hd[null[0]]
        assert (hd-rate*f).applyfunc(norm)==S.zeros(3,1)
        print('free angular speed',a,norm(rate/A),flush=True)
    return sol
if __name__=='__main__':
    for c in sys.argv[1:] or ('1/2','1','0'):norm(S.Rational(c))
