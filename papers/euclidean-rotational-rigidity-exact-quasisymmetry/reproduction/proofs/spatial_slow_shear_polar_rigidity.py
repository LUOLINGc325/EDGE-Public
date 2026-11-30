"""Original curl certificate for ordinary slow relative shear poles.

Use this proof directory on PYTHONPATH and Singular on PATH or in SINGULAR.
"""
from collections import defaultdict
from functools import lru_cache
from types import SimpleNamespace
from fractions import Fraction
from flint import fmpq,fmpq_mpoly_ctx
import sympy as sy
import sympy as s
from spatial_contact_certificate import physical_strain_rows,torsion_index as ti
from planar_axis_certificate import names,ia,w as old_w,relation
from spatial_homogeneous_certificate import build_system

def moving():
    def load():
        D,F,T=physical_strain_rows()
        F=(F+5*ia**2*old_w**2*D/3)%relation
        return [[(tuple(map(int,e)),str(c)) for e,c in q.to_dict().items()] for q in (D,F,T)]
    ctx=fmpq_mpoly_ctx.get(('z','iz','w','S','iS','b','a','r','o','d','c','e','f',*names[9:ti]))
    g=ctx.gens();z,iz,w,S,iS,b,a,r,o,d,c,e,f=g[:13];pr=g[13:];A=pr[0];zero=ctx.constant(0);one=ctx.constant(1)
    rel=b*b+a*a-1
    def red(p):
        dd=defaultdict(lambda:fmpq(0))
        for h,co in p.to_dict().items():
            ee=list(h)
            for i,j in [(0,1),(3,4)]:
                v=min(ee[i],ee[j]);ee[i]-=v;ee[j]-=v
            dd[tuple(ee)]+=co
        return ctx.from_dict(dd)%rel
    def derivative(p):
        zp=w-a*S
        rates=(2*z*zp,-2*iz*zp,A+w*w-z*z+2*z*b*S,r*S,-r*iS,o*a,-o*b,c-r*r+o*o,d-2*r*o,f-o*c-r*d,e-r*c+o*d,zero,zero)
        return red(sum((p.derivative(i)*v for i,v in enumerate(rates) if v),zero))
    def copy(row):
        lj=(a*S,S*(r*a-o*b),S*(c*a-d*b),S*(e*a-f*b));mj=(b*S,S*(r*b+o*a),S*(c*b+d*a),S*(e*b+f*a))
        accum=zero
        for E,n in row:
            p=(E[0]-E[1])//2;q=fmpq(n)*(z if p>=0 else iz)**abs(p)*w**E[2]
            for x,v in zip((*lj,*pr,*mj),(*E[3:7],*E[9:ti],*E[ti:])):
                if v:q*=x**v
            accum+=q
        return red(accum)
    def subst(p,**v):
        return red(p.compose(*(v.get(nm,x) for nm,x in zip(ctx.names(),g))))
    def get():
        D,F,T=map(copy,load());assert D.derivative(10)==-16*S*S
        C=red(subst(D,c=zero)*iS*iS/16)
        dD=derivative(D);assert dD.derivative(11)==-16*S*S
        E=red(subst(dD,c=C,e=zero)*iS*iS/16)
        ff=subst(F,c=C,e=E);assert ff.derivative(12)==16*S*S
        V=red(-subst(ff,f=zero)*iS*iS/16);tt=red(-subst(T,c=C,e=E,f=V)*iz*iS*iS/32)
        return C,E,V,tt
    return SimpleNamespace(get=get,names=names,ti=ti)

def angular(base):
    ctx=fmpq_mpoly_ctx.get(('z','iz','x','h','b','a','r','o','d',*base.names[9:base.ti]))
    gg=ctx.gens();z,iz,x,h,b,a,r,o,d=gg[:9];pr=gg[9:];zero=ctx.constant(0);one=ctx.constant(1);rel=b*b+a*a-1
    def red(p,depth=None):
        dd=defaultdict(lambda:fmpq(0))
        for k,cc in p.to_dict().items():
            if depth is not None and sum(k[2:4])+sum(k[6:9])>depth:continue
            ee=list(k);t=min(ee[0],ee[1]);ee[0]-=t;ee[1]-=t;dd[tuple(ee)]+=cc
        return ctx.from_dict(dd)%rel
    def trans(row,N):
        dd=defaultdict(lambda:fmpq(0))
        for k,cc in row.to_dict().items():
            sh=int(k[3]-k[4]);wh=int(k[2]+k[7]+k[8]+2*k[9]);xp=N-wh-sh;hp=N-wh;assert xp>=0 and hp>=0
            vals=(k[0],k[1],xp,hp,k[5],k[6],k[7],k[8],k[9],*k[13:]);dd[vals]+=cc
        return red(ctx.from_dict(dd))
    @lru_cache(None)
    def get():
        mc,me,mf,mt=base.get();C,F,T=[trans(q,N) for q,N in [(mc,2),(mf,3),(mt,4)]]
        W=1+(pr[0]-z*z)*h*h*x*x+2*z*b*h*h*x;Z=2*z*(1-a*h)
        field=(Z,-iz*iz*Z,-r*x,(r-W)*h,o*a,-o*b,C-r*r+o*o-r*W,d-2*r*o-o*W,F-o*C-r*d-2*d*W)
        return tuple(red(q) for q in field),T
    def deriv(q,field,depth=None):return red(sum((q.derivative(i)*v for i,v in enumerate(field)),zero),depth)
    def sym(poly):
        ss=sy.symbols(' '.join(ctx.names()));return sy.factor(sum(sy.Rational(str(c))*sy.prod(v**int(n) for v,n in zip(ss,k) if n) for k,c in poly.to_dict().items()))
    def comp(q,**kwargs):return red(q.compose(*(kwargs.get(n,x) for n,x in zip(ctx.names(),gg))))
    return ctx,gg,get,comp

def singular(source):
    from certificate_singular import run_singular
    output = run_singular(source, binary=None, options=('--no-stdlib', '-q'))
    return [line.strip() for line in output.splitlines() if line.strip() and not line.lstrip().startswith('//')]

def make(N):
    field,base=build_system(0);rr=fmpq_mpoly_ctx.get(('L','M','r','o','Y'));L,M,r,o,Y=rr.gens();zf=rr.constant(0);of=rr.constant(1)
    W=(zf,of,L,M,r,o,Y,zf,zf,zf,zf)
    flow=[field[i].compose(*W)-v*d for i,v,d in zip(range(2,7),(L,M,r,o,Y),(1,1,1,1,2))]
    C=base[0].compose(*W);forcing=sum((C.derivative(i)*f for i,f in enumerate(flow)),zf)+(5+2*r-4*L)*C
    pars=fmpq_mpoly_ctx.get(('a','b','c','d','v'));Z=pars.constant(0);O=pars.constant(1);gen=pars.gens()
    series=[[Z]*(N+1) for _ in range(5)];J=s.Matrix([[s.Rational(str(f.derivative(j).compose(*([zf]*5)))) for j in range(5)] for f in flow])
    def mult(a,b,k):
        return [sum((a[i]*b[n-i] for i in range(n+1) if a[i] and b[n-i]),Z) for n in range(k+1)]
    def entry(poly,k):
        @lru_cache(None)
        def powr(i,n):
            if n==1:return series[i][:k+1]
            return mult(powr(i,n//2),powr(i,n-n//2),k)
        out=Z
        for eg,co in poly.to_dict().items():
            terms=[(i,int(n)) for i,n in enumerate(eg) if n]
            if not terms:
                if not k:out+=co
                continue
            val=powr(*terms[0])
            for i,n in terms[1:]:val=mult(val,powr(i,n),k)
            out+=co*val[k]
        return out
    print('eigs',J.eigenvals(),flush=True)
    origin=[zf]*5
    rv=(J+s.eye(5)/2).nullspace()
    assert len(rv)==1 and all(rv[0][i]==0 for i in (0,1,3,4))
    assert C.derivative(2).compose(*origin)==-45*of/8
    eq=[];cross=Z;ng=0
    for k in range(1,N+1):
        B=-s.Rational(k,2)*s.eye(5)-J;rows=B.T.rref()[1];cols=B.rref()[1]
        rhs=[entry(f,k) for f in flow];free=[j for j in range(5) if j not in cols]
        for j in free:
            if k==1:series[j][k]=Z
            else:series[j][k]=gen[ng];ng+=1
        rhs=[v-sum((fmpq(str(B[i,j]))*series[j][k] for j in free),Z) for i,v in enumerate(rhs)]
        iv=B.extract(rows,cols).inv()
        for a,j in enumerate(cols):series[j][k]=sum((fmpq(str(iv[a,b]))*rhs[i] for b,i in enumerate(rows)),Z)
        eq.extend(q for i in range(5) if i not in rows and (q:=rhs[i]-sum((fmpq(str(B[i,j]))*series[j][k] for j in cols),Z)))
        pc=entry(C,k);ff=entry(forcing,k);
        if k==1:
            assert not pc
        if k<10:
            if pc:eq.append(pc)
        else:
            if ff:eq.append(ff)
            if k==10:cross=pc

    ordinary=series[0][2]**2+series[1][2]**2
    for tag,factor in [('forced',ordinary*cross),('both',ordinary)]:
        ee=[*eq,gen[-1]*factor-1];body='ring R=0,(a,b,c,d,v),dp;\nideal I='+','.join(str(f) for f in ee)+';\nideal G=std(I);G;quit;\n'

        # singular() accepts argv[1] as binary; use default lookup for this direct call.
        ans=singular(body)
        assert ans==['G[1]=1']
        print('basis',tag,[str(q)[:170] for q in ans[:12]],flush=True)

def verify():
    ctx,g,get,comp=angular(moving());field,T=get();z,iz,x,h,b,a,r,o,d=g[:9];p=dict(zip(ctx.names(),g))
    A,m,k1,h03,h12,h13=[p[n] for n in ('A','m','k1','h03','h12','h13')]
    chi=4*A*m-2*A*k1+2*h12-4
    lamb=(2*A*m-A*k1-3*h12)*h03+h13
    anomaly=3*lamb*iz**2*x**3*h/16
    RR=[*field[6:],T]
    def subset(row,fun):
        return ctx.from_dict({k:c for k,c in row.to_dict().items() if fun(tuple(map(int,k)))})
    for q,tail in zip(RR,[0,0,0,anomaly]):
        assert subset(q,lambda k:k[2]<2*k[1])==tail
    def face0(q):
        return subset(q,lambda k:not k[3] and k[2]+2*(k[0]-k[1])==0)
    K=chi*x*x*iz/16
    c0=4*r**4-4*r**3+4*r*r*o*o+fmpq(5,2)*r*r-2*r*o*o-4*r*o*d-fmpq(45,8)*r-fmpq(7,4)*o*o-o*d+d*d
    f0=(-2*r*r-r/2+K,-2*r*o-o+d,-2*r*d-5*o/2-9*d/2,c0+K*K+K*(-5*r*r+3*r-o*o-fmpq(15,4)))
    assert all(face0(q)==q0 for q,q0 in zip(RR,f0))
    rr,ang=sy.symbols('r a')
    term=4*rr**4-4*rr**3+4*rr**2*(ang*rr)**2+sy.Rational(5,2)*rr**2+2*rr*(ang*rr)**2-sy.Rational(45,8)*rr+(ang*rr)**2/4
    k=-3*rr/2
    assert sy.factor(term+k*k+k*(-5*rr**2+3*rr-(ang*rr)**2-sy.Rational(15,4)))==(ang**2+1)*rr**2*(16*rr**2+14*rr+1)/4
    u=Fraction
    def w1(k,s,l):
        return 2*s*(k[0]-k[1])+s*k[2]+(1-2*s)*k[3]-(s-l)*(k[4]+k[5])
    def w0(k,s,l):
        return 2*s*(k[0]-k[1])+l*k[2]+(1-l-s)*k[3]
    RR0=[comp(q,h12=A*k1-2*A*m+2) for q in RR];a0=comp(anomaly,h12=A*k1-2*A*m+2)
    for table,wt,vert,point,expected in [
      (RR,w1,[(0,0),(u(1,3),0),(u(1,3),u(1,3))],(u(1,3),u(1,7)),anomaly),
      (RR0,w0,[(0,0),(u(1,5),0),(u(1,3),u(1,3))],(u(9,35),u(1,7)),a0)]:
        for i,q in enumerate(table):
            kk=[tuple(map(int,k)) for k in q.to_dict()]
            assert all(min(wt(k,s,l) for k in kk)>=0 for s,l in vert)
            base=(lambda k:k[3] or k[4] or k[5]) if wt==w1 else (lambda k:any(k[:4]))
            value=subset(q,lambda k:wt(k,*point)==0 and base(k))
            assert value==(expected if i==3 else 0)
    print('physical faces, three vertex checks, extra term and angular terminal verified',flush=True)
    make(18)
if __name__=='__main__':verify()
