from lower_normal import *
import sympy as S2
def prove():
 D,F=lower()
 cache={}
 d1=D
 f1=F
 for j in range(3,9):
  d1=theta(d1)
  if j>3:f1=theta(f1)
  a=d1.derivative(3+j);b=d1.derivative(12+j);c=f1.derivative(3+j);e=f1.derivative(12+j)
  den=red(a*e-b*c)
  assert den==-256*t**4*J
  assert a==-16*t*t*l[0] and b==-16*t*t*n[0] and c==b and e==-a
  p0=red(a*l[j]+b*n[j]-d1);q0=red(c*l[j]+e*n[j]-f1)
  cache[j]=(red(e*p0-b*q0),red(a*q0-c*p0),den)
 # reduced V6 fixes h22, vertically independent from t,N unknown small jets
 V=f.residue('strong',f.rows('strong'),lambda p:p%f.y**7,4)
 sy=S2.symbols('tt '+' '.join(ns[21:33])); tt=sy[0]
 ev=[1,tt,2,2,4,12,0,0,0,0,*sy[1:]]
 ev[10+6]=-80*tt*tt+ev[10]*ev[12]-2*ev[10]*ev[11];ev[10+10]=ev[10+7]*(ev[10]*ev[12]-2*ev[10]*ev[11]+3*ev[10+6])
 vc=S2.factor(sum(S2.Rational(str(c))*prod(v**int(k)for k,v in zip(e,ev)) for e,c in V.to_dict().items() if e[0]==6))
 h22v=S2.factor(S2.solve(vc,sy[10])[0])
 print('h22',h22v,flush=True)
 vb=S2.Poly(h22v,*sy).terms()
 h22b=sum((fmpq(str(co))*prod(v**int(k)for k,v in zip(ex,(t,*pars[:12]))) for ex,co in vb),z0)
 pK=list(gen);pK[idx('h13')]=h03*(A*k-2*A*m+3*h12)
 c0=list(gen)
 for j in range(9):c0[3+j]=O*(2*factorial(j));c0[12+j]=z0
 c0[idx('h12')]=-80*t*t+A*k-2*A*m
 c0[idx('h22')]=h22b
 allrn=os.getenv('ROWS','4_0_3').split(',')
 for rn in allrn:
  band,ph=read(rn)
  ph=red(ph.compose(*pK))
  for j in reversed(range(3,9)):
   if not ph.derivative(3+j) and not ph.derivative(12+j):continue
   ph=substitute_pair(ph,3+j,12+j,*cache[j])
   while ph and not(ph%J):ph=ph/J
   ph=strip(ph)
  assert not any(ph.derivative(i) for i in (*range(6,12),*range(15,21)))
  aa=D.derivative(5)
  assert aa==-16*t*t*l[0] and not D.derivative(5).derivative(5)
  ph=substitute_pair(ph,5,11,aa*l[2]-D,z0,aa)
  ph=red(ph.compose(*pK))
  while ph and not(ph%J):ph=ph/J
  while ph and not(ph%l[0]):ph=ph/l[0]
  ph=strip(ph)
  sta=stats(ph);print(rn,'bands after lower rows',sta,flush=True)
  if rn=='4_0_3':assert [i for i,_ in sta]==[6]
  if not sta:continue
  i=sta[0][0];p=S.from_dict({e:co for e,co in ph.to_dict().items()if int(e[0])==i})/y**i
  cval=red(p.compose(*c0))
  print('central',rn,i,str(cval.factor()),flush=True)
  if rn=='4_0_3':assert cval==-fmpq(2**48,3)*t*t*(36*t*t+1)*(2332*t*t-5)
  open('central_'+rn+'.raw','w').write(str(cval))
  open('lead_'+rn+'.raw','w').write(str(p))
if __name__=='__main__':prove()
