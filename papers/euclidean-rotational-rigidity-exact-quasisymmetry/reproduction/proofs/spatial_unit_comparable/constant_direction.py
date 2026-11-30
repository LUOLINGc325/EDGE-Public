from unit_chart import exact,R
import sympy as s
from functools import reduce
F,C=exact();v,h,k,x,t,y,p,j=s.symbols('v h k x t y p j');vars=(v,h,k,x,t,y,p,j)
def E(f):return s.Poly.from_dict({tuple(m):s.Rational(str(c)) for m,c in f.to_dict().items()},vars).as_expr()
sp={k:t,v:0};u0=s.expand(E(F[1]).subs(sp));v0=s.expand(E(F[0]).subs(sp));c0=s.expand(E(C).subs(sp)+h*v0/2);assert s.degree(c0,h)<=1
L=s.Matrix([[s.diff(a,h),s.diff(a,x),a.subs({h:0,x:0})] for a in (v0,c0)]);assert not any(z.has(h,x) for z in L)
A,B,C0=L[:,0],L[:,1],L[:,2];d=lambda a,b:s.factor(s.Matrix.hstack(a,b).det());den=d(A,B);nx=-d(A,C0);nh=d(B,C0);print('v_h',A[0],'c_h',s.factor(A[1]),'Nx',nx,'D_y',s.factor(s.diff(den,y)),'gcd',s.factor(s.gcd(nx,s.diff(den,y))),flush=True)
def prim(w):return s.factor(s.fraction(s.cancel(w))[0]);
def root_data(w):return [(str(b),m) for b,m in s.factor_list(w)[1]]
H=nh/den;X=nx/den;aa=2*(t-1);D=lambda b:aa*y*s.diff(b,y)
qgeo=s.Poly(prim(D(X)-X*(-aa-H)),y);qdyn=s.Poly(prim(D(H)-u0.subs({h:H,x:X})),y)
print('qgeo',[(a,root_data(b)) for a,b in qgeo.terms()],flush=True)
print('qdyn',[(a,root_data(b)) for a,b in qdyn.terms()],flush=True)
from finite_singular import sg
def src(w):return str(s.Poly(w,*sorted(w.free_symbols,key=str),domain='QQ').clear_denoms(convert=True)[1].as_expr() if w.free_symbols else s.sign(w)).replace('**','^');
def gb(name,vars,pols):
 se='ring R=0,('+','.join(vars)+'),dp;option(redSB);ideal I='+','.join(src(hh) for hh in pols)+';ideal J=std(I);J;quit;'
 print(name,sg(se),flush=True)
ia=s.symbols('iv');gb('Y nonconstant regular',('t','p','iv'),[a for a in qgeo.all_coeffs()+qdyn.all_coeffs() if a]+[ia*nx*t*(t-1)-1]);gb('Y nonconstant singular',('t','p','iv'),[nx,den.subs(y,0),s.diff(den,y),ia*t*(t-1)-1]);
# y zero constant, and x constant.
hstar=-aa;flat={h:hstar,y:0};gb('Y=0, x constant',('p','x','t','iv'),[f.subs(flat) for f in [u0,v0,c0]]+[ia*x*t*(t-1)-1]);
# y zero and x variable: two linear equations define same line. For each row whose h pivot is nonzero,
# replace h by its affine function H(x); the compatibility ODE is a polynomial in x.
for n in range(2):
 ha=-L[n,2]/L[n,0]-L[n,1].subs(y,0)*x/L[n,0];qq=s.Poly(prim(s.diff(ha,x)*x*(-aa-ha)-u0.subs({y:0,h:ha})),x)
 gb('Y=0, varying x '+str(n),('p','t','iv'),[nx,den.subs(y,0),*(a for a in qq.all_coeffs() if a),ia*t*(t-1)*L[n,0]-1]);
print('h pivots gcd',s.gcd(L[0,0],L[1,0]),flush=True)

cs={t:-2}; ha=s.factor((-(L[0,1]*x+L[0,2])/L[0,0]).subs(cs)); aa0=-6;vel=aa0*y*s.diff(ha,y)+s.diff(ha,x)*x*(-aa0-ha);K=prim(vel-u0.subs({**cs,h:ha})); print('resonant -2',ha,s.factor(K),flush=True)
turn=s.factor(aa0*y*s.diff(K,y)+x*(-aa0-ha)*s.diff(K,x));print('resonant -2 common',s.factor(s.gcd(K,turn)),flush=True)
