"""Exact normal variations at the stationary comparable characteristic shear residue.

Run with the geometry product PYTHONPATH. The inputs are the physical curl rows.
"""
from spatial_characteristic_shear_chart import formal, through, reduce as chart_reduce
from spatial_vertical_transport import E as physical_E, sigma as physical_sigma, iz as physical_inv_z, profile_names
import sympy as sp
from flint import fmpq_mpoly_ctx,fmpq
from functools import lru_cache
from collections import defaultdict

C=fmpq_mpoly_ctx.get(('Kc','Uc','Vc','Z','Iz','I','f','fi','nf','G','X','N','H','P',*profile_names));Kc,Uc,Vc,Z,Iz,I,AA,AI,NF,GA,XN,NN,HN,PN,*pr=C.gens();D=dict(zip(profile_names,pr));zero=C.constant(0);one=C.constant(1)
Q=fmpq
def red(p):
    out=defaultdict(lambda:Q(0))
    for k,v in p.to_dict().items():
        e=list(map(int,k));kk=min(e[3],e[4]);e[3]-=kk;e[4]-=kk;kk=min(e[6],e[7]);e[6]-=kk;e[7]-=kk;v*=(-1)**(e[5]//2);e[5]%=2;out[tuple(e)]+=v
    return C.from_dict(out)
GG=fmpq_mpoly_ctx.get(('t','k','u','v','z','iz','E','N','H','I',*profile_names));t,k,u,v,z,iz,E,N,H,S,*pp=GG.gens();ZG=GG.constant(0);PG=dict(zip(profile_names,pp))
@lru_cache(None)
def physical_band():
    U,V,T=formal(6);T=chart_reduce(-physical_sigma*physical_inv_z*T//(64*physical_E**2));return tuple(through(q,4) for q in (U,V,T))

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
                    if mode=='freeP':val-=PN
                if profile_names[i]=='h13' and mode=='half':val=((64*D['A']*D['k1']-128*D['A']*D['m']+123)*D['h03']+Q(7655,672768)*AI)/16
                if e:m*=val**e
            aa[tuple(x[:9])]+=m
        return list(aa.items())
    return list(map(terms,(*flow,T)))

def jets(t0,initial,order=1,steps=5,mode='freeP'):
    rows=field(mode);fac=1 if t0==-2 else Q((t0+2)**3,32*t0);base=[C.constant(Q(t0)),-2*one,8*one/Q(t0+4),zero,Z*fac,Iz/fac,zero,zero,zero];vars=[[[v]+[zero]*order]+[[zero]*(order+1) for j in range(steps)] for v in base]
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

def relation(p):
 d=defaultdict(lambda:Q(0))
 for ex,c in p.to_dict().items():
  g=list(map(int,ex));k=min(g[11],g[12]);g[10]+=2*k;g[11]-=k;g[12]-=k;d[tuple(g)]+=c
 return C.from_dict(d)

from sympy.polys.fields import field as make_field
from sympy import QQ
import sympy as s
from collections import defaultdict

K,T=make_field('t',QQ);z0=K.zero;u0=8/(T+4);q0=T*(T+2)

def spec(q,tj=0):
 # (coefficient monomial, e,n,h, K,U,V): rational in t. Constant z is left as Laurent weight.
 out=defaultdict(lambda:K.zero)
 for k,c in q.to_dict().items():
  k=list(map(int,k));u=(k[4]-k[5],k[9],*k[10:]);re=K(QQ(int(c.numerator),int(c.denominator)))*T**k[0]*(-2)**k[1]*u0**k[2]
  if k[3]:continue
  out[(u,tuple(k[6:9]))]+=re
 return {k:v for k,v in out.items() if v}

def linear_transport():
 # Reconstruct the zero-P chart in the physical polynomial ring GG for linear variations only.
 raw=physical_band();rows=[]
 for p in raw:
  dt=defaultdict(lambda:Q(0))
  for ex,c in p.to_dict().items():
   e=list(map(int,ex));sg=e[2]+e[9];idx=tuple([*e[2:6],*e[:2],*e[6:9],sg%2,*e[13:]]);dt[idx]+=c*(-1)**(sg//2)
  t,k,u,v,z,iz,E,N,H,sg,*pp=GG.gens();Img=list(GG.gens());Img[10+profile_names.index('h12')]=PG['A']*(PG['k1']-2*PG['m'])+Q(41,16)-PG['h12'];rows.append(GG.from_dict(dt).compose(*Img))
 U,V,C0=rows;t,k,u,v,z,iz,E,N,H,sg,*pp=GG.gens();nil=GG.constant(0);one=GG.constant(1);tag=(0,0,*([0]*len(pp)));none=(0,0,0)
 def const(q):
  x={key:v for key,v in spec(q).items() if key[1]==none};assert set(x)<=set([(tag,none)]),list(x)[:5];return x.get((tag,none),K.zero)
 def modes(q,j):return {m:a for (m,i),a in spec(q.derivative(j)).items() if i==none}
 td=t*(t-k)-2*z*E-(PG['A']-z*z)*E*E
 b=[[const(p.derivative(j)) for j in (1,2,3)] for p in [v,U,V]];up=-8/(T+4)**2;b[1][0]+=up*T
 c=[const(C0.derivative(j)) for j in (1,2,3)];fields=(v,U,V)
 for j,eig in [(6,K(2)),(8,2-u0)]:
  sources=[modes(q,j) for q in fields];tdj=modes(td,j)
  for mf,val in tdj.items():sources[1][mf]=sources[1].get(mf,K.zero)-up*val
  scalar=modes(C0,j)
  if j==8:
   # N/H=-3*P*t*(t+4)^2/[608*z*(t+2)] with the h12 slot denoting P.
   ratio=-3*T*(T+4)**2/(608*(T+2));iP=2+profile_names.index('h12')
   for out,p0 in zip([*sources,scalar],[*fields,C0]):
    for kk,val in modes(p0,7).items():
     idx=list(kk);idx[0]-=1;idx[iP]+=1;idx=tuple(idx);out[idx]=out.get(idx,K.zero)+ratio*val
  mm=set(scalar)|set.union(*map(set,sources));pass
  def step(row,ls):
   nr=[q0*h.diff(T)+sum(row[i]*b[i][a] for i in range(3)) for a,h in enumerate(row)]
   ns={key:q0*ls.get(key,K.zero).diff(T)+(2*key[0]*(T-1)+eig)*ls.get(key,K.zero)+sum(row[i]*sources[i].get(key,K.zero) for i in range(3)) for key in mm};return nr,ns
  rows0=[];row,ls=c.copy(),scalar.copy()
  for it in range(4):rows0.append((row,ls));row,ls=step(row,ls)
  mat=[a[:] for a,b0 in rows0[:3]];rhs=[[-h.get(x,K.zero) for x in mm] for a,h in rows0[:3]];keys=list(mm)
  for i in range(3):
   jj=next(j for j in range(i,3) if mat[j][i]);mat[i],mat[jj]=mat[jj],mat[i];rhs[i],rhs[jj]=rhs[jj],rhs[i];pv=mat[i][i];mat[i]=[x/pv for x in mat[i]];rhs[i]=[x/pv for x in rhs[i]]
   for jj in range(3):
    if jj==i:continue
    m=mat[jj][i];mat[jj]=[x-m*y for x,y in zip(mat[jj],mat[i])];rhs[jj]=[x-m*y for x,y in zip(rhs[jj],rhs[i])]
  for n,key in enumerate(keys):
   a=[rhs[i][n] for i in range(3)];pass
   assert sum(c[i]*a[i] for i in range(3))+scalar.get(key,K.zero)==0
   for i in range(3):
    assert q0*a[i].diff(T)+(2*key[0]*(T-1)+eig)*a[i]==sum(b[i][k]*a[k] for k in range(3))+sources[i].get(key,K.zero)

def groups(q):
    out=defaultdict(dict)
    for ex,c in q.to_dict().items():
        v=list(map(int,ex));key=tuple(v[9:13]);v[9:13]=[0]*4;out[key][tuple(v)]=c
    return {k:C.from_dict(v) for k,v in out.items()}

def universal(mode,depth):
    init={0:GA,1:Kc,2:Uc,3:Vc,6:XN,7:NN,8:HN};series=[[],[],[]];res=[]
    for n in range(1,depth+1):
        vals={i:[v]+[zero]*(n-1) for i,v in init.items()};vals.update({i:[*g,c] for i,g,c in zip((1,2,3),series,(Kc,Uc,Vc))})
        ss,rr=project([q[n] for q in jets(-2,vals,n,6,mode)]);res.append([groups(relation(q)) for q in rr]);
        for a,b in zip(series,ss):a.append(b)
    return res

def cols(rows,key):return [r.get(key,zero) for r in rows]
def det(a,b):return red(a[0]*b[1]-a[1]*b[0])

def leading():
    trans=universal('freeP',2);r1,r2,r3=universal('zero',3);assert not any(r1)
    assert trans[0][0]=={(0,0,0,1):-4*Iz*I*PN}
    Qp=64*D['A']*D['h03']*D['k1']-128*D['A']*D['h03']*D['m']+123*D['h03']-16*D['h13']
    en=cols(r2,(0,1,1,0));a=cols(r2,(1,0,1,0));b=cols(r3,(1,0,0,2));n2=cols(r2,(0,0,2,0));xe=cols(r2,(0,2,0,0));xh=cols(r2,(0,1,0,1));h3=cols(r3,(0,0,0,3))
    assert set.union(*(set(q) for q in r2))=={(0,0,2,0),(0,1,0,1),(0,1,1,0),(0,2,0,0),(1,0,1,0)}
    assert a[0]==Q(304,3)*I and det(a,n2)==29184*I
    assert det(cols(trans[1],(1,0,1,0)),cols(trans[1],(0,0,2,0)))==29184*I
    assert det(a,xe)==-Q(140467,18)*I*Iz and det(a,en)==0 and det(a,xh)==1387*I*Iz**2*Qp
    assert det(b,h3)==-Q(114825,134217728)*I*Iz**5 and det(xh,b)==Q(9855,131072)*Iz**4*Qp
    assert all(not q or all(int(e[4])==2 for e in q.to_dict()) for q in b)
    for q in xh:
        assert not (q%Qp)
    for q in h3:
        assert all(int(e[4]) in (2,3) for e in q.to_dict())
    for q in xe:
        assert all(int(e[4]) in (0,1) for e in q.to_dict())
    print('six stationary leading minors and both physical normal supports verified',flush=True)
    return b,xh,h3

def halfp(q):
    vals=list(C.gens());i=C.names().index('h13');vals[i]=((64*D['A']*D['k1']-128*D['A']*D['m']+123)*D['h03']+Q(7655,672768)*AI)/16
    return red(q.compose(*vals))

def half_center(cols0):
    b,xh,h3=cols0;Y=I*AA*Iz;U=-I*Iz/48+I*D['m']**2-3*D['h03'];assert all(not red(U*v+Y*halfp(w)+halfp(q)) for v,w,q in zip(b,xh,h3));return U,Y
def unit_inv(q):
    assert len(q)==1,q
    k,v=next(iter(q.to_dict().items()));assert not any(k[:3]) and not any(k[8:]),q
    return red(Iz**int(k[3])*Z**int(k[4])*(-I)**int(k[5])*AI**int(k[6])*AA**int(k[7])/v)

def fourth(cols0):
    g0,y0=half_center(cols0);N=4;series=[[zero]*N for i in range(4)];terms={0:[g0,GA,zero,zero],6:[zero,y0,XN,zero],7:[zero,zero,red(y0*y0),red(2*y0*XN)],8:[one,zero,zero,zero]}
    for n in range(1,N+1):
        v={i:ts[:n] for i,ts in terms.items()};v.update({i:[*series[i][:n-1],h] for i,h in zip((1,2,3),(Kc,Uc,Vc))});q=jets(-2,v,n,6,'half');sol,res=project([p[n] for p in q]);
        for i,f in zip((1,2,3),sol):series[i][n-1]=f
        if n<4:assert not any(res)
    for j in [9,10]:
        ii=next(i for i,q in enumerate(res) if q.derivative(j));pv=res.pop(ii);c=red(pv.derivative(j));assert c==({9:-Q(15,2048)*Iz**2,10:-Q(7655,65536)*Iz**2*AI}[j]);ci=unit_inv(c);res=[red(q-red(q.derivative(j)*ci)*pv) for q in res]
    for q,c0 in zip(res,(Q(3843145,4133486592),Q(19215725,3100114944))):
        assert all(int(e[4])-int(e[3])<=4 for e in q.to_dict());highest=C.from_dict({e:c for e,c in q.to_dict().items() if int(e[4])-int(e[3])==4});assert highest==c0*Iz**4
    print('half-order resonance: fourth physical coefficient 3843145/(4133486592 z^4)',flush=True)

if __name__=='__main__':
    linear_transport();print('complete first normal variations checked in Q(t)',flush=True)
    fourth(leading())
