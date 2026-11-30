"""Exact normal residual of the bounded-norm middle orbit at t=0."""
import sympy as S
from finite_Hgeneric import bld,x,I
from finite_corner_system import eliminate

def go():
    a=S.Rational(1,2);p=2
    zs,J,lc,sources=bld(a);vel=x*(2-x)
    mat=lambda A:A.applyfunc(S.factor);row=[lc]
    for j in range(2):row.append(mat(vel*row[-1].diff(x)+row[-1]*J))
    M=S.Matrix.vstack(*row);print('det M(2)',M.subs(x,p).det(),flush=True)
    assert M.subs(x,p).det()
    k,u,v=zs
    for tag in ((1,1,0,0),(0,1,0,1),(0,0,1,0)):sources.setdefault(tag,[0,0,0])
    middle=False
    for tag,ss in sources.items():
        tt,la,q,w,*pp=tag
        if la+q!=1:continue
        U,V,F=ss
        dx=(2*I*x if tag==(0,1,0,1) else -2*x if tag==(1,1,0,0) else -2*I*x if tag==(0,0,1,0) else 0)
        force=S.Matrix([0,U,V])-zs.diff(x)*dx;rate=u-k if q else -k-2*tt
        src=[S.factor(F)];eta=force
        for j in range(2):src.append(S.factor(vel*S.diff(src[-1],x)+rate*src[-1]+(row[j]*eta)[0]))
        h=mat(-M.inv()*S.Matrix(src));defect=mat(vel*h.diff(x)+rate*h-J*h-force)
        if q:
            if tt:continue
            assert not w and not pp
            middle=True
            print('middle q shape defect at x=2',list(defect.subs(x,p)),flush=True)
            assert list(defect.subs(x,p))==[1251*I/92,-261*I/23,477*I/23]
        else:assert all(S.expand(v)==0 for v in defect), (tag,defect)
    assert middle
    for f,d in eliminate():
        for pol in (f,d):
            for m in pol.to_dict():
                aa,b,h=m[6:9];j=m[0]-m[1];tt=aa+2*b+h-j
                if tt<0:aa+=2*tt;b-=tt;h-=tt;tt=0
                assert min(aa,b,h,tt)>=0
                if aa+b==1:assert tt<=2
    print('analytic physical lambda,q,t,x chart, all linear lambda sources tangent, q obstruction a unit',flush=True)
if __name__=='__main__':go()
