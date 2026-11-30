import sympy as s
v,g,B,Z,A,s3,s2,s1,s0=s.symbols('v g B Z A s3 s2 s1 s0')
x=v*v+B;N=v+g;P=Z*v**4+s3*v**3+s2*v**2+s1*v+s0
M2x=s.expand(x*(P+N*P.diff(v)/2)-(2*v*N+N*N)*P-A*x*x+1)
c5,c4=M2x.coeff(v,5),M2x.coeff(v,4)
sol=s.solve([c5,c4],[s3,s2],dict=True)[0]; print('5,4',sol)
M2x=M2x.subs(sol).expand();P=P.subs(sol)
print('c3',s.factor(M2x.coeff(v,3)))
rem=s.rem(N*N*P+1,x,v).as_poly(v)
print('slope',list(map(s.factor,rem.all_coeffs())))
print('slope determinant',s.factor(s.det(s.Matrix([j.diff(h) for j in rem.all_coeffs() for h in [s1,s0]]).reshape(2,2))))
print('slope sols',{k:s.factor(q) for k,q in s.solve(rem.all_coeffs(),[s1,s0],dict=True)[0].items()})
H=s.symbols('H',nonzero=True); bb=H-g**2
geo={k:s.factor(q.subs(B,bb)) for k,q in s.solve(rem.all_coeffs(),[s1,s0],dict=True)[0].items()};print('linear',geo)
x=x.subs(B,bb);P=s.cancel(P.subs(B,bb).subs(geo));M2x=s.cancel(M2x.subs(B,bb).subs(geo));Jnum=s.cancel(M2x**2+4*(2*v+g)**2*P)
JJ=s.div(Jnum,x*x,v);raw=s.rem(JJ[1],x,v);assert not s.cancel(raw)
ext=s.div(JJ[1],x,v)[0];para=list(map(s.factor,s.Poly(ext,v).all_coeffs()));print('Jpole',para)
# Degree-two coefficient on M^2/w^2 in true arclength agrees with coupled center.
a3=M2x.expand().coeff(v,3)/2
print('Mlead',s.factor(a3));print('Jlead',s.factor(JJ[0].expand().coeff(v,2)/4));
