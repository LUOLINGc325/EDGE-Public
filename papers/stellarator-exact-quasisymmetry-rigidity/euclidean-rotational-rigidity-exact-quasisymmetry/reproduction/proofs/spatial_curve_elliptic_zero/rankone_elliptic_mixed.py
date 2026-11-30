from math import prod
import sympy as s
import spatial_curve_strong_zero_contact as j
import spatial_curve_strong_zero_series as q
rows=j.profile_constraints();vec=[s.Symbol(str(x)) for x in q.G];A0,Z,hS,h22,h03=s.symbols('A0 Z hs h22 h03');sy={'A':0,'h30':0,'h12':hS,'h13':3*h03*hS,'h03':h03,'h22':h22}
for name,val in zip(q.pro,q.pars):vec[q.G.index(val)]=sy.get(name,s.Symbol(name))
for val in (q.W0,q.U[0]):vec[q.G.index(val)]=0
f=s.factor(sum(s.Rational(str(c))*prod(qv**int(ee) for qv,ee in zip(vec,e) if ee) for e,c in rows[2].to_dict().items()));print('strong F2',f)
q=s.Rational
for kind,Z,S in [('weak1',-q(1,36),q(20,9)),('weak2',q(5,2332),-q(100,583)),('coupled',-q(3711,231616),-q(145,16))]:
 C=(6288*Z**2+18*Z-q(1,2)) if kind!='coupled' else (q(2433,16)*Z+q(66565,1024));res=s.factor(f.subs({h22:C,hS:S})); assert res=={'weak1':-q(2,27),'weak2':q(13547066,339889),'coupled':q(47451491,57904)}[kind]; print(kind,res)
