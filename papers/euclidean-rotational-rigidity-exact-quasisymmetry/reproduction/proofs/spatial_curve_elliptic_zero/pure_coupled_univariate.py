"""Reduce the first physical row at the elliptic coupled quartic to univariate gcds."""
from pathlib import Path
from math import floor
import sympy as s
q,r,T,g,H,m,M=s.symbols('q r T g H m M');t2=s.Rational(119795,231616)
rows={}
for line in Path('pure_coupled_linalg.txt').read_text().splitlines():
 key,val=line.split(' ',1)
 if key not in ('E30','E31','E41','E51'):continue
 a=[s.sympify(k) for k in val.split(' | ')];assert not a[0] and not a[1]
 vv=s.expand(a[4]+m*a[2]+m*m*a[3]);dic={}
 for term in s.Add.make_args(vv):
  ex=term.as_powers_dict();i,j,k,t=[int(ex[z]) for z in (g,H,T,m)];c=term/(g**i*H**j*T**k*m**t)
  # m=g*M; H=q/(g*T); g^3=r*q/T. Keep the single residual power of g per row.
  degree=i+t-j;aa,bb=divmod(degree,3);cc,ee=divmod(k-j-aa,2);dic.setdefault(bb,0);dic[bb]+=c*q**(j+aa)*r**aa*t2**cc*T**ee*M**t
 assert len(dic)==1;rows[key]=s.factor(next(iter(dic.values())));print(key,'T powers',s.degree(s.fraction(rows[key])[0],T),flush=True)
val51=rows['E51'];rr=s.factor(s.solve(val51,r)[0]);print('r(q)',rr,flush=True)
assert rr==q*(29688*q-239590)/(22266*q*q-187329*q+718770) or s.cancel(rr-q*(29688*q-239590)/(22266*q*q-187329*q+718770))==0
rn,rd=s.fraction(rr);print('r units',s.gcd(rn,rd),flush=True)
def red(x):
 a,b=s.fraction(s.cancel(x));a=s.rem(a,T*T-t2,T);b=s.rem(b,T*T-t2,T);return s.factor(a*s.invert(b,T*T-t2,T)) if b.has(T) else s.factor(a/b)
# E41 has a unit coefficient of m^2 as soon as g != 0; E31 coefficient of m reduces to -11g.
mm2=red(s.solve(rows['E41'],M*M)[0].subs(r,rr));print('mm2',str(mm2)[:130],flush=True)
m31=s.collect(rows['E31'].expand(),M);m31=red((m31.coeff(M,2)*mm2+m31.coeff(M,1)*M+m31.coeff(M,0)).subs(r,rr))
# Handle denominators containing M only if generated algebraically; none occur.
mm=red(s.solve(m31,M)[0]);print('mm',str(mm)[:150],flush=True)
q1=s.factor(s.fraction(red(mm2-mm*mm))[0]);q2=s.factor(s.fraction(red(rows['E30'].subs(M,mm).subs(r,rr)))[0]);
print('q1 factors',[(s.degree(f,q),e) for f,e in s.factor_list(q1)[1]],'q2 factors',[(s.degree(f,q),e) for f,e in s.factor_list(q2)[1]],flush=True)
gcd=s.gcd(q1,q2);print('GCD',s.factor(gcd),flush=True)

assert s.Poly(q1,q).degree()==6 and s.Poly(q2,q).degree()==8 and gcd==1
allowed=q*(14844*q-119795)*(7422*q*q-62443*q+239590)
for val in (mm,mm2,red(rows['E30'].subs(M,mm).subs(r,rr))):
    den=s.fraction(val)[1]
    for ff,ee in s.factor_list(den)[1]:
        if ff.has(q): assert s.rem(allowed,ff,q)==0
assert s.factor(s.diff(m31,M)) and not s.gcd(rn,rd).has(q)
