"""Characteristic slow shear at w=infinity, directly from the three physical rows.
All coefficient arithmetic and Groebner bases are over characteristic zero.
"""
from functools import lru_cache
import sympy as sp
from flint import fmpq, fmpq_mpoly_ctx
from spatial_slow_shear_polar_rigidity import singular
from spatial_slow_shear_zero_profile_rigidity import (joint,jc,double_limit,coefficient,linear_step,physical,comp,
    A,mp,k1,h12,h13,h03,x,h,zi,H12,ctx,PARS,CH,jp,L,M,R,O,D,V,J0)

def check_basis(names,eq,expected):
    source='ring R=0,('+','.join(names)+'),dp;ideal I='+','.join(str(q).replace('inv','t') for q in eq)+';ideal G=std(I);G;quit;'
    result=singular(source)
    assert result==expected,result

def weights():
 F,T=physical();La=(2*A*mp-A*k1-3*h12)*h03+h13;ba=3*La*h*x**3*zi**2/16;rows=[*F[6:],T-ba];nom,prof=joint();imgs=dict(zip(ctx.names()[9:],PARS));imgs['h12']=(CH+2*jp['A']*jp['k1']-4*jp['A']*jp['m']+4)/2
 for i,q in enumerate(rows):
  out=J0
  for e,co in q.to_dict().items():
   k=list(map(int,e));j=k[1]-k[0];ns=k[4]+k[5];assert k[3]>=ns and k[2]>=2*j
   if k[2]!=2*j:continue
   a=k[3]-ns;assert not a%2
   val=co*V**j*(L*L+M*M)**(a//2)*M**k[4]*L**k[5]*R**k[6]*O**k[7]*D**k[8]
   for y,n in zip(PARS,k[9:]):
    if n:val*=y**n
   out+=val
  out=out.compose(*jc.gens()[:7],*(imgs[t] for t in ctx.names()[9:]));assert not (out-nom[i]-(prof*(L*L+M*M)*V**2 if i==3 else J0)),out-nom[i]
  s0=comp(q,h12=H12)
  assert all(int(k[3])+int(k[0])-int(k[1])>=0 for k in s0.to_dict())
 print('full-profile exceptional monomial and both universal weight bounds',flush=True)
@lru_cache(None)
def equation():
 c=fmpq_mpoly_ctx.get(('l','s0','r','b','d','v','a','chi','P','I'));l,t,r,b,d,v,a,ch,par,I=c.gens();z=c.constant(0)
 arr,_=joint();images=(l,I*t,r,-I*b,-I*d,v,ch,*([z]*(len(jc.gens())-7)))
 ra,ba,da,term=[(q.compose(*images)*f)%(I*I+1) for q,f in zip(arr,(1,I,I,1))]
 assert not any(q.derivative(9) for q in (ra,ba,da,term))
 field=[(r-1)*l-b*t,(r-1)*t-b*l,ra,ba,da,(-2*r-2+2*l)*v,(-5-2*r+4*l)*a];last=term+(l*l-t*t)*v*v*par+a
 return c,field,last

def check_graph():
 c,field,last=equation();x=sp.Symbol('x');rate=-x*(1+2*x);r=-x/(1+4*x);b=r+2*x;d=rate*sp.diff(b,x)+(2*r+1)*b
 image=[x,x,r,b,d,0,0,0,0,0]
 for pol,expected in zip([*field,last],[rate*sp.diff(t,x) for t in image[:7]]+[0]):
    actual=sum(sp.Rational(str(v))*sp.prod(m**int(i) for m,i in zip(image,e) if i) for e,v in pol.to_dict().items())
    assert not sp.cancel(actual-expected)
 print('exact homogeneous null graph',flush=True)

def origin(kind,maxord):
 c,_,_=equation();l,t,r,b,d,v,a,ch,P,i=c.gens();cz=c.constant(0);co=c.constant(1);nom0,_=joint();isdouble=kind=='double';nom=[double_limit(q) for q in nom0] if isdouble else nom0
 imgs=(l,i*l,r,-i*b,-i*d,v,ch,*([cz]*(len(jc.gens())-7)))
 ra,ba,da,term=[(q.compose(*imgs)*f)%(i*i+1) for q,f in zip(nom,(1,i,i,1))]
 field=[(-r-3-b)*l if isdouble else (r-1-b)*l,ra,ba,da,(-2*r-2+2*l)*v,(-5-2*r+(0 if isdouble else 4*l))*a];last=term+a
 rc=fmpq_mpoly_ctx.get(('C','D','V','A','g','inv'));AA,BB,V,A,G,iv=rc.gens();z=rc.constant(0);one=rc.constant(1)
 allv=[[z]*(maxord+1) for j in range(10)];allv[7][0]=G;idx=(0,2,3,4);st=[allv[j] for j in idx];origin=[cz]*10;J=sp.Matrix([[sp.Rational(str(q.derivative(j).compose(*origin))) for j in idx] for q in field[:4]])
 assert last.derivative(2).compose(*origin)==c.constant(fmpq(-45,8))
 eq=[];free=iter([z,one,AA,BB] if not isdouble else [z,AA,one,BB])
 for n in range(1,maxord+1):
  for ix,fr,kr,row in [(5,V if kind=='half' else z,4,field[4]),(6,A,10,field[5])]:
   p=coefficient(row,n,allv,z)
   if n==kr:
    if p:eq.append(p)
    allv[ix][n]=fr
   else:allv[ix][n]=p/fmpq(kr-n,2)
  rhs=[coefficient(row,n,allv,z) for row in field[:4]];B0=-sp.Rational(n,2)*sp.eye(4)-J
  eq.extend(v for v in linear_step(B0,rhs,st,n,free,z) if v)
  val=coefficient(last,n,allv,z)
  if val:eq.append(val)
  if isdouble and n==12:assert val==rc.constant(fmpq(-215,132))
 aft=6 if isdouble else 2; assert st[0][aft].is_constant() and st[0][aft],st[0][aft]

 extra=[V*iv-1] if kind=='half' else []
 expected=['G[1]=A','G[2]=D','G[3]=432372C-11165A+3458976'] if kind=='homogeneous' else ['G[1]=1']
 check_basis(('C','D','V','A','g','t'),[*eq,*extra],expected)
 print('origin',kind,'order',maxord,flush=True)

@lru_cache(None)
def shape():
 c,field,last=equation();pc=fmpq_mpoly_ctx.get(('slow','fast','r','b','d','u','a','g','p'));ys,yf,r,b,d,u,a,g,p=pc.gens();z=pc.constant(0);gg=pc.gens()
 def cv(q):
  dt={}
  for ex,co in q.to_dict().items():
   e=list(map(int,ex));assert not e[9] and e[5]>=e[7],(e,co)
   dt[tuple([*e[:7],e[5]-e[7],*e[8:9]])]=co
  return pc.from_dict(dt).compose((ys+yf)/2,(yf-ys)/2,*gg[2:])
 l=(ys+yf)/2
 fields=[(r-1+b)*ys,(r-1-b)*yf,*map(cv,field[2:5]),(-2*r-2+2*l)*u,(-5-2*r+4*l)*a]
 return pc,fields,cv(last)
def transport_wall(kind,order):
 pc,field,C=shape();pp=pc.gens();cz=pc.constant(0);rc=fmpq_mpoly_ctx.get(('F','C','A','g','p','inv'));F,c,A,g,p,iv=rc.gens();z=rc.constant(0);one=rc.constant(1)
 early={'both':(one,F),'fast':(z,one),'only':(z,z)}[kind]
 cen=[0,0,-1,1,-1,24,0];ss=[[rc.constant(k)]+[z]*order for k in [*cen,0,0]];ss[7][0]=g;ss[8][0]=p;inds=(2,3,4,5);ori=[pc.constant(k) for k in [*cen,0,0]];M=sp.Matrix([[sp.Rational(str(f.derivative(j).compose(*ori))) for j in inds] for f in field[2:6]])
 eq=[]
 for n in range(1,order+1):
  for ix,U,free in ((0,2,early[0]),(1,6,early[1]),(6,6,A)):
   val=coefficient(field[ix],n,ss,z)
   if n==U:
    if val:eq.append(val)
    ss[ix][n]=free
   else:ss[ix][n]=val/fmpq(U-n,2)
  B=-sp.Rational(n,2)*sp.eye(4)-M;rhs=[coefficient(q,n,ss,z) for q in field[2:6]]
  eq.extend(x for x in linear_step(B,rhs,ss[2:6],n,iter([c]),z) if x)
  val=coefficient(C,n,ss,z)
  if val:eq.append(val)

 check_basis(('F','C','A','g','p','t'),[*eq,iv*g-1],['G[1]=1'])
 print('nonzero curvature-profile wall',kind,'order',order,flush=True)

def second_wall(maxord):
 c,old,C=equation();l,t,r,b,d,v,a,ch,P,i=c.gens();imgs=(l,l+t,r,b,d,v,a,ch,P,i)
 ff=[old[0],old[1]-old[0],*old[2:]]; ff=[q.compose(*imgs) for q in ff];C=C.compose(*imgs)
 cen=list(map(fmpq,('-1/2',0,'-1/2','-3/2',0,0,0)));rc=fmpq_mpoly_ctx.get(('V','H','A','g','p','inv'));V,H,A,G,PP,iv=rc.gens();z=rc.constant(0);one=rc.constant(1)
 ss=[[rc.constant(x)]+[z]*maxord for x in [*cen,0,0,0]];ss[7][0]=G;ss[8][0]=PP
 center=[c.constant(x) for x in [*cen,0,0,0]]
 J=sp.Matrix([[sp.Rational(str(q.derivative(j).compose(*center))) for j in range(5)] for q in ff[:5]])
 t0=J.charpoly().gen; assert sp.factor(J.charpoly().as_expr()-(t0-1)*(t0+3)*(4*t0**3+12*t0**2-t0-12)/4)==0
 rows=[];forc=[]
 for n in range(1,maxord+1):
  for ix,rval,fr in [(5,-2,V),(6,-6,A)]:
   q=coefficient(ff[ix],n,ss,z)
   if n==-rval:
    if q:rows.append(q)
    ss[ix][n]=fr
   else:ss[ix][n]=q/fmpq(-n-rval)
  rhs=[coefficient(q,n,ss,z) for q in ff[:5]];B0=-n*sp.eye(5)-J;freetarget=ss[:5]
  if n==3:
   assert B0.nullspace()[0][1]!=0;rhs=[q-fmpq(str(B0[i,1]))*H for i,q in enumerate(rhs)];ss[1][n]=H
   Bm=B0[:,[0,2,3,4]];rs=Bm.T.rref()[1];inv=Bm.extract(rs,range(4)).inv()
   for i,j in enumerate((0,2,3,4)):ss[j][n]=sum((fmpq(str(inv[i,k]))*rhs[v] for k,v in enumerate(rs)),z)
   rr=[rhs[i]-sum((fmpq(str(B0[i,j]))*ss[j][n] for j in (0,2,3,4)),z) for i in range(5) if i not in rs];rows+=list(filter(bool,rr))
  else:
   assert B0.det();linear_step(B0,rhs,freetarget,n,iter([]),z)
  val=coefficient(C,n,ss,z)
  if val:rows.append(val)


 for amplitude in (V,H,A):
    check_basis(('V','H','A','g','p','t'),[*rows,iv*amplitude-1],['G[1]=1'])
 print('three independent second-wall saturations at order',maxord,flush=True)

if __name__=='__main__':
 weights();check_graph()
 origin('homogeneous',18);origin('half',20);origin('double',24)
 transport_wall('both',16);transport_wall('fast',27);second_wall(12)
