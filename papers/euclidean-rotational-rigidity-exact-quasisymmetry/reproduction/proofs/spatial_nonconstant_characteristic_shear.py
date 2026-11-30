"""Exact second normal variations at a nonconstant characteristic shear residue.

Run with the geometry product PYTHONPATH. The inputs are the physical curl rows.
"""
from spatial_characteristic_shear_chart import formal, through, reduce as chart_reduce
from spatial_vertical_transport import E as physical_E, sigma as physical_sigma, iz as physical_inv_z, profile_names
import sympy as sp
from flint import fmpq_mpoly_ctx,fmpq
from functools import lru_cache
from collections import defaultdict

C=fmpq_mpoly_ctx.get(('Kc','Uc','Vc','Z','Iz','I','f','fi','nf',*profile_names));Kc,Uc,Vc,Z,Iz,I,AA,AI,NF,*pr=C.gens();D=dict(zip(profile_names,pr));zero=C.constant(0);one=C.constant(1)
Q=fmpq
def red(p):
    out=defaultdict(lambda:Q(0))
    for k,v in p.to_dict().items():
        e=list(map(int,k));kk=min(e[3],e[4]);e[3]-=kk;e[4]-=kk;kk=min(e[6],e[7]);e[6]-=kk;e[7]-=kk;v*=(-1)**(e[5]//2);e[5]%=2;out[tuple(e)]+=v
    return C.from_dict(out)
GG=fmpq_mpoly_ctx.get(('t','k','u','v','z','iz','E','N','H','I',*profile_names));t,k,u,v,z,iz,E,N,H,S,*pp=GG.gens();ZG=GG.constant(0);PG=dict(zip(profile_names,pp))
@lru_cache(None)
def physical_band():
    U,V,T=formal(4);T=chart_reduce(-physical_sigma*physical_inv_z*T//(64*physical_E**2));return tuple(through(q,2) for q in (U,V,T))

@lru_cache(None)
def field(mode):
    arr=physical_band();rows=[]
    for q in arr:
        dt=defaultdict(lambda:Q(0))
        for ex,c in q.to_dict().items():
            p=list(map(int,ex));sig=p[2]+p[9];a=tuple([*p[2:6],*p[:2],*p[6:9],sig%2,*p[13:]]);dt[a]+=c*(-1)**(sig//2)
        rows.append(GG.from_dict(dt))
    U,V,T=rows
    flow=(t*(t-k)-2*z*E-(PG['A']-z*z)*E*E,v,U,V,2*z*(t-1+S*N),-2*iz*(t-1+S*N),-k*E,(u-k)*N,-(u+k)*H)
    def terms(q):
        aa=defaultdict(lambda:zero)
        for ex,c in q.to_dict().items():
            x=list(map(int,ex));m=c*I**x[9]
            for i,e in enumerate(x[10:]):
                val=pr[i]
                if profile_names[i]=='h12' and mode!='generic':
                    val=D['A']*(D['k1']-2*D['m'])+Q(41,16)
                    if mode=='critical':val+=Q(304,27)*AA**2*Z
                if e:m*=val**e
            aa[tuple(x[:9])]+=m
        return list(aa.items())
    return list(map(terms,(*flow,T)))

def jets(t0,initial,order=1,steps=5,mode="critical"):
    rows=field(mode);fac=Q((t0+2)**3,32*t0);base=[C.constant(Q(t0)),-2*one,8*one/Q(t0+4),zero,Z*fac,Iz/fac,zero,zero,zero];vars=[[[v]+[zero]*order]+[[zero]*(order+1) for j in range(steps)] for v in base]
    for index,values in initial.items():vars[index][0][1:]=values
    result=[]
    for n in range(steps+1):
        def mul(a,b):return [[sum((a[i][h]*b[j-i][k-h] for i in range(j+1) for h in range(k+1) if a[i][h] and b[j-i][k-h]),zero) for k in range(order+1)] for j in range(n+1)]
        @lru_cache(None)
        def mon(p):
            if not any(p):return [[one]+[zero]*order]+[[zero]*(order+1) for j in range(n)]
            if sum(p)==1:return vars[p.index(1)][:n+1]
            i=next(i for i,v in enumerate(p) if v);a=list(p);a[i]-=1
            return mul(vars[i],mon(tuple(a)))
        def coef(terms):
            val=[zero]*(order+1)
            for p,cc in terms:
                if p[6]+p[7]+p[8]>order:continue
                for j,f in enumerate(mon(p)[n]):
                    if f:val[j]+=cc*f
            return list(map(red,val))
        result.append(coef(rows[-1]));
        if n==steps:break
        coeffs=[coef(q) for q in rows[:-1]]
        for q,vv in zip(coeffs,vars):vv[n+1]=[v/Q(n+1) for v in q]
    return result

def project(rows):
    arg=list(C.gens());sol=[zero]*3;ls=list(rows);pivs=[]
    for i in range(3):
        j=next(j for j,q in enumerate(ls) if q.derivative(i));p=ls.pop(j);coef=p.derivative(i);cv=next(iter(coef.to_dict().values()));assert coef==C.constant(cv);p=p/cv;pivs.append((i,p));ls=[q-q.derivative(i)*p for q in ls]
    for i,p in reversed(pivs):arg[i]=zero;arg[i]=red(-p.compose(*arg));sol[i]=arg[i]
    return sol,list(map(red,ls))

def critical(t0):
    a=AA*Q(4*t0*(t0+4),3*(t0+2)**2);ia=AI*Q(3*(t0+2)**2,4*t0*(t0+4));init={1:[Kc],2:[Uc],3:[Vc],6:[one],7:[a],8:[ia]}
    q1=jets(t0,init,1,6);ss,res=project([q[1] for q in q1]);assert all(not q for q in res),res
    p2={i:[f,c] for i,f,c in zip((1,2,3),ss,(Kc,Uc,Vc))};p2.update({6:[one,zero],7:[a,NF],8:[ia,-NF*ia*ia]});q2=jets(t0,p2,2,6);vv,res=project([q[2] for q in q2]);pivot=res.pop(0);cf=red(pivot.derivative(8));assert len(cf)==1 and cf.degrees()[5]==1
    inv=-I/next(iter(cf.to_dict().values()));res=[red(q-red(q.derivative(8)*inv)*pivot) for q in res];assert all(not q.derivative(8) for q in res)
    return res

def leading_and_fractional():
    P=D['A']*D['k1']-2*D['A']*D['m']-D['h12']+Q(41,16)
    def normal(j,mode):
        init={1:[Kc],2:[Uc],3:[Vc],j:[one]}
        return project([q[1] for q in jets(2,init,1,6,mode)])
    _,re=normal(6,'generic');_,rn=normal(7,'generic');_,rh=normal(8,'generic')
    assert not any(re) and rn[0]==Q(1433056,124119)*I and rh[0]==red(rn[0]*Q(27,304)*P*Iz)
    ss,rh=normal(8,'zero');assert not any(rh)
    assert ss==[-Q(3,16)*Iz*I,Q(11,32)*Iz*I-I*D['m']**2/3+D['h03'],zero]
    p={i:[s0,c] for i,s0,c in zip((1,2,3),ss,(Kc,Uc,Vc))};p[8]=[one,zero]
    _,hh=project([q[2] for q in jets(2,p,2,6,'zero')]);assert hh[:2]==[-Q(42325,3530496)*Iz**2,-Q(19754545,116506368)*Iz**2]
    assert red(hh[1]*rn[0]-hh[0]*rn[1])==Q(334685,3640824)*I*Iz**2
    print('orders below and above one: exact linear and quadratic cofactors verified',flush=True)

def critical_real():
    eq=[];rho,x,y,c=sp.symbols('rho x y c')
    for tv in (1,2,3,4):
        for row in critical(tv):
            dct={str(C.from_dict({k:1})):sp.Rational(str(v)) for k,v in row.to_dict().items()}
            terms={'f^2','Iz','Iz^2*fi^2','I*f*m','Iz*f*h03','Iz^2*fi*h03','Iz^2*fi*h13','Iz^2*fi*A*m*h03','Iz^2*fi*A*k1*h03'}
            assert set(dct)<=terms
            z=dct.get('Iz^2*fi*h13',0);assert dct.get('Iz^2*fi*A*m*h03',0)==8*z and dct.get('Iz^2*fi*A*k1*h03',0)==-4*z
            eq.append(dct['f^2']*rho**2+dct['Iz']*rho+dct['Iz^2*fi^2']+dct['I*f*m']*rho**2*c+(dct.get('Iz*f*h03',0)*rho+dct.get('Iz^2*fi*h03',0))*x+z*y)
    A,v=sp.linear_eq_to_matrix(eq,(x,y,c));M=A.row_join(v)
    assert all(sp.expand(144*a+(4864*rho+1107)*b)==0 for a,b in zip(A[:,0],A[:,1]))
    from itertools import combinations
    for rows in combinations(range(len(eq)),3):
        m=sp.factor(M.extract(rows,(1,2,3)).det())
        if m:break
    mon=sp.Poly(m,rho).monic();assert mon==sp.Poly(rho**3*(rho+sp.Rational(4857201,134638592)),rho)
    r0=-sp.Rational(4857201,134638592);reduced=M.subs(rho,r0).rref()[0]
    assert reduced[:2,:]==sp.Matrix([[1,-sp.Rational(8414912,54435545),0,sp.Rational(35909286993,3664562566776320)],[0,0,1,sp.Rational(138793159028032,2621377950489)]])
    assert all(q==0 for q in reduced[2:,:]);print('order one: real profile contradiction at rho =',r0,flush=True)

if __name__=='__main__':leading_and_fractional();critical_real()
