"""Check the strong-point triangular rows and their shared weak/coupled profile constraints."""
import sympy as s
from math import prod
import spatial_curve_strong_zero_contact as contact
import spatial_curve_strong_zero_series as js
A,m,u,v,hS,h30,h04,h22,B=s.symbols('A m u v hS h30 h04 h22 B');q=s.Rational
vec=[s.Symbol(str(z)) for z in js.G];params={'A':A,'k1':u+2*m,'m':m,'h12':hS+A*u,'h03':0,'h13':0,'h30':h30,'h04':h04,'h22':h22}
for key,value in zip(js.pro,js.pars):vec[js.G.index(value)]=params.get(key,s.Symbol(key))
vec[js.G.index(js.W0)]=B;vec[js.G.index(js.U[0])]=0;vec[js.G.index(js.M0)]=v
rows=[]
for data in contact.profile_constraints()[:3]:
    expr=sum(q(str(c))*prod(p**int(k) for p,k in zip(vec,e) if k)for e,c in data.to_dict().items())
    rows.append(s.factor(s.rem(expr,B**2+A/2,B)))
assert rows[0].diff(h30)==24
h30s=A*(-24*A*u-20*hS+29)/24
assert s.expand(rows[0].subs(h30,h30s))==0
for mode,Z,hs in [('weak1',-q(1,36),q(20,9)),('weak2',q(5,2332),-q(100,583)),('coupled',-q(3711,231616),-q(145,16))]:
    if mode=='coupled':
        h22s=3*A**2*u**2+6*A*h04-q(443,16)*A*u+3*h30s*u+q(2433,16)*Z+q(66565,1024)
        h04s=-(6385984*A*u*u-3192992*m-123728440*u+1279717841/A)/38315904; vs=m+q(50028219,5587736)/A
    else:
        h22s=3*A**2*u**2+6*A*h04-(240*Z+q(1,2))*A*u+3*h30s*u+6288*Z**2+18*Z-q(1,2)
        if mode=='weak1':h04s=-(1728*A*u*u-864*m+5520*u+67/A)/10368;vs=m-q(11,96)/A
        else:h04s=-(40221104704*A*u*u-20110552352*m-64074358480*u+362101695761/A)/241326628224;vs=m+q(66337401,34494944)/A
    eq=[s.cancel(rows[1]/B),rows[2]]
    eq=[s.expand(x.subs(h22,h22s).subs(h30,h30s).subs(hS,hs)) for x in eq]
    mat,rs=s.linear_eq_to_matrix(eq,[v,h04]);ratio=s.cancel(mat.det()/A**2);assert ratio and not ratio.free_symbols
    assert all(s.expand(x.subs({v:vs,h04:h04s}))==0 for x in eq)
    print('strong/contact match',mode,'det/A^2',ratio)
