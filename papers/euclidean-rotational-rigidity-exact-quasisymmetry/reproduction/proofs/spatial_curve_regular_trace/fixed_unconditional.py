"""Two-parameter exact elimination. The arithmetic is Q[q,H], factored via FLINT."""
from pathlib import Path
import sys
from flint import fmpq as Q,fmpq_mpoly as Poly,fmpq_mpoly_ctx
R=fmpq_mpoly_ctx.get(('q','H'));q0,H0=R.gens();one=R.constant(1);zero=R.constant(0)
class F:
    def __init__(self,a=0,b=1):
        if isinstance(a,F):self.n,self.d=a.n,a.d;return
        a=a if isinstance(a,Poly) else R.constant(a);b=b if isinstance(b,Poly) else R.constant(b)
        g=a.gcd(b);a=a//g;b=b//g;n=b.leading_coefficient();self.n=a/n;self.d=b/n
    def __neg__(self):return F(-self.n,self.d)
    def __add__(self,w):
        w=F(w);return F(self.n*w.d+w.n*self.d,self.d*w.d)
    __radd__=__add__
    def __sub__(self,w):return self+-F(w)
    def __rsub__(self,w):return F(w)+-self
    def __mul__(self,w):
        w=F(w);return F(self.n*w.n,self.d*w.d)
    __rmul__=__mul__
    def __truediv__(self,w):
        w=F(w);return F(self.n*w.d,self.d*w.n)
    def __rtruediv__(self,w):return F(w)/self
    def __pow__(self,n):
        if n<0:return F(self.d**(-n),self.n**(-n))
        return F(self.n**n,self.d**n)
mode=sys.argv[1];iso='isotropic' in mode;family='isotropic' if iso else 'generic';q=F(q0);H=F(H0);G=F(H0)
if mode=='rzero':
    q=F(-2);G=F(H0);hs=3*(q+1)-Q(5,4);a3=(16*G+Q(1,2))*G**2/(16*G+Q(1,4));V=-4*G;M=V+(256*G-69)/74;un=[G,16*G+Q(1,4),16*G+Q(1,2)]
elif mode.startswith('qzero'):
    q=F(0);H=F(4);g=G;x=(4 if iso else 8)*G**2;Tf=g+x/2;v=F(Q(1,2)) if iso else F(0);j=F(4) if iso else F(0);un=[G]
elif mode.startswith('null'):
    if iso:
        H=4/G;x=4*G;Tf=G;g=-G;v=F(Q(1,2));j=-2*H*(-1+H/8);un=[G]
    else:
        H=(4*G-1)/(G**2-Q(1,8));x=H*G**2;Tf=G;g=G-x/2;v=H/8-Q(1,2);un=[G,4*G-1,G**2-Q(1,8)]
else:
    un=[q,H]
    if not iso:
        den=8*q*(q+2)+4*H-H**2;del0=(2*q+4-H)/(8*q**2);x=H*(q+2)*(2*q+4-H)**2/(8*q**3*den)
        Tf=x/(q+2)+del0;g=-q*x/(2*(q+2))+del0;v=q*x/(q+2)+2*q*del0;un +=[q+2,den,2*q+4-H]
    else:
        g=(4-2*q-H)/(8*q**2);x=H*g**2;Tf=g+x/2;v=2*q*(g+x/4)+Q(1,2);j=-2*H*(q**2*(g+x/4)-1+H/8);un.append(4-2*q-H)
u=q+1;hs=3*u-Q(5,4)
# With fixed q=5/16 we saturate common nonunit profiles by the fact v_f*J_f=0.
# Other q use just the universally valid raw zF2 equation.
if mode=='rzero':pass
elif len(sys.argv)>2 and sys.argv[2]=='singular_q':
    sc=q0*16-5;un.extend([H]);
    def specialize(f):return F(f.n%sc,f.d%sc)
    H,x,Tf,g,v,hs,q=map(specialize,(H,x,Tf,g,v,hs,q));j=specialize(j) if iso else F(0);un=[specialize(f) for f in un]
    fixed=-8*q*v+16*q**2*(2*q+1)*Tf-(33*q-3)*H
    m=F(q0)
else:
    theta=(8*q*v-16*q**2*(2*q+1)*Tf+(33*q-3)*H)/((10-32*q)*H);m=v+H*theta;un.extend([10-32*q])
if mode=='rzero':k2=-8/a3;kt=4*G/a3;kv=4*V/a3;km=4*M/a3
else:k2=-8*H**3/x;kt=4*H**2*g/x;kv=4*H**2*v/x;km=4*H**2*m/x
if not iso:j=4*(kt**2/k2+2)
D1=5*kt/48+kv/12+(-Q(2,3)*kv**2-km**2/2)/k2+7*j/6-4*hs+Q(11,3)
kd=16*(3*k2/256+9*kt/16-kv*hs/2+25*kv/16+3*km/16+3*j/2-3*km**2/(2*k2)+2*hs-Q(19,2))
units=[p.n for p in un if not p.n.is_constant()]
def strip(p):
    for h in units:
        while not p%h:p=p//h
    return p/p.leading_coefficient()
polys=[strip(D1.n)]; sing=len(sys.argv)>2 and sys.argv[2]=='singular_q'
if sing:polys.insert(0,strip(fixed.n))
base=Path(__file__).parent;raw=(base/f'constraints_{family}.txt').read_text().splitlines();W=fmpq_mpoly_ctx.get(('k','t','v','j','m','h','d'))
print('source',mode,'special',sing,flush=True)
for i in (3,4,5,6):
    rr=Poly(raw[i-1].split(' ',1)[1],W);acc=F(0)
    for e,c in rr.to_dict().items():
        a,b,d,pj,f,l,n=e;assert (a-b-d-f-n)%2==0
        acc+=k2**((a-b-d-f-n)//2)*kt**b*kv**d*km**f*hs**l*kd**n*j**pj*c
    polys.append(strip(acc.n));print('D',i,'deg',polys[-1].degrees(),flush=True)
    if mode.startswith('qzero') or mode=='rzero':
        rf=polys[0]
        for p in polys[1:]:rf=rf.gcd(p)
    else:
        elim=0 if sing else 1
        if len(polys)==2:rf=polys[0].resultant(polys[1],elim);continue
        if i==3:rf=polys[0].resultant(polys[1],elim)
        rf=rf.gcd(polys[0].resultant(polys[-1],elim))
        # For fixed q 5/16, fixed has no m, so also eliminate among the m-bearing rows.
        if sing:rf=rf.gcd(polys[1].resultant(polys[-1],0))
    fac=rf.factor()[1];print('gcd',i,[(str(f) if len(f.to_dict())<15 else '<deg'+str(f.degrees())+'>',e) for f,e in fac],flush=True)
    if all(any(unit%f==0 for unit in units) for f,e in fac):print('no admissible candidate',flush=True);break
else:
    for f,e in rf.factor()[1]:
        if any(not unit%f for unit in units):continue
        if sing or mode.startswith('qzero') or mode=='rzero':raise AssertionError((mode,f))
        assert f.degrees()[0]==1;spec=polys[0]%f
        for p in polys[1:]:spec=spec.gcd(p%f)
        print('remaining fiber',f,spec.factor()[1],flush=True)
        for g,e0 in spec.factor()[1]:
            assert any((unit%f)%g==0 for unit in units)
