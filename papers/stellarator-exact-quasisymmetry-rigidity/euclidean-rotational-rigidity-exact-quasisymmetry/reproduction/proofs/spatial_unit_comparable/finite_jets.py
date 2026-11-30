from unit_chart import *
from functools import lru_cache
from sympy.polys.fields import field
from sympy import QQ
import os,sys
half=S.Rational(1,2)
symX,pr,fr,fr2=S.symbols('X P a b')
fixed=sys.argv[1] if len(sys.argv)>1 else 'generic';N=int(sys.argv[2]) if len(sys.argv)>2 else 5
fixedX=S.Rational(fixed) if fixed!='generic' else None
fixedP=S.Rational(sys.argv[3]) if len(sys.argv)>3 else None
RF,sx,sp,sa,sb=field('X,P,a,b',QQ)
one=RF.one;zero=RF.zero
def to(f):
    return RF.from_expr(f)
def simp(f):return S.factor(f)
def vecp(f):return [S.factor(a) for a in f]
H0=x-4*E-t/2+x*t*(p-2)
G=[a.compose(v,H0,k,x,t,E,p,Z) for a in [F[0],F[2],F[3],F[4],F[5],C]]
Xsym=symX if fixedX is None else fixedX
warg=(V,S.Integer(0),K,X,T,EE,P,S.Integer(0))
cen={V:0,K:-2,X:Xsym,T:0,EE:(Xsym-2)/4}
Gsym=S.Matrix([sym(a) for a in G]);
if fixedP is not None:Gsym=Gsym.subs(P,fixedP)
J=Gsym.jacobian((V,K,X,T,EE)).subs(cen)
J=J.applyfunc(simp);L=J[-1,:];J=J[:-1,:]
assert Gsym.subs(cen).applyfunc(simp)==S.zeros(6,1)
def mul(a,b,n):
    out=[]
    for k0 in range(n+1):
        z=zero
        for j in range(max(0,k0-len(b)+1),min(k0+1,len(a))):
            if a[j] and b[k0-j]:z+=a[j]*b[k0-j]
        out.append(z)
    return out
rows=[]
for pol in G:
    ls=[]
    for mm,co in pol.to_dict().items():
        ev,eh,ek,ex,et,ee,ep,eb=map(int,mm)
        assert not eh and not eb
        ls.append((tuple((i,j) for i,j in enumerate((ev,ek,ex,et,ee)) if j),to(S.Rational(str(co)))*(to(fixedP) if fixedP is not None else sp)**ep))
    rows.append(ls)
def jets(st,n):
    @lru_cache(None)
    def pw(i,j):
        if j==1:return st[i][:n+1]
        return mul(pw(i,j//2),pw(i,j-j//2),n)
    @lru_cache(None)
    def mon(m):
        if not m:return [one]+[zero]*n
        if len(m)==1:return pw(*m[0])
        return mul(mon(m[:-1]),pw(*m[-1]),n)
    return [sum((co*mon(m)[n] for m,co in row),zero) for row in rows]
st=[[to(S.sympify(u))] for u in (0,-2,Xsym,0,(Xsym-2)/4)]
constraints=[];dens=[];nf=0
for n in range(1,N+1):
    for s0 in st:s0.append(zero)
    vs0=jets(st,n)
    mat=(2*n*S.eye(5)-J).col_join(L);rhs=vs0[:-1]+[-vs0[-1]]
    if n==1:
        mat=S.Matrix([[0,0,0,1,0]]).col_join(mat);rhs=[one]+rhs
    order=[0,1,2,3,4];cols=[order[z] for z in mat[:,order].rref()[1]]
    null=[z for z in range(5) if z not in cols]
    picks=list(mat[:,cols].T.rref()[1]);block=mat.extract(picks,cols)
    det=simp(block.det());dens.append(det)
    print('n',n,'det',det,'free',null,flush=True)
    if null:
        assert len(null)==1 and nf<=1;st[null[0]][n]=(sa,sb)[nf];nf+=1
    rhs=[y-sum((to(mat[i,j])*st[j][n] for j in null),zero) for i,y in enumerate(rhs)]
    inv=block.inv().applyfunc(simp)
    for j,c2 in enumerate(cols):
        st[c2][n]=sum((to(inv[j,l])*rhs[r2] for l,r2 in enumerate(picks) if inv[j,l] and rhs[r2]),zero)
    for i,y in enumerate(rhs):
        if i in picks:continue
        d0=y-sum((to(mat[i,j])*st[j][n] for j in cols if mat[i,j] and st[j][n]),zero)
        if d0:
            nn=S.factor(d0.numer.as_expr());dd=S.factor(d0.denom.as_expr());constraints.append(nn)
            print('res',n,'factors',[(str(g) if len(str(g))<80 else (str(S.Poly(g,symX,pr,fr,fr2).degree_list()),len(S.Poly(g,symX,pr,fr,fr2).terms())),i) for g,i in S.factor_list(nn)[1]],'den',dd,flush=True)
    if constraints and fixed!='generic':
        gl=S.groebner(constraints,pr,fr,fr2,symX,order='grevlex')
        if gl==S.groebner([1],pr,fr,fr2,symX,order='grevlex'):
            print('Verified finite X=',fixed,'at Taylor degree',n,flush=True)
            break
else:
    if fixed!='generic':raise AssertionError('finite specialization retained')
if fixed=='generic':
    first=constraints[0];eliminants=[]
    for item in constraints[1:]:
        if S.rem(item,first,pr):eliminants.append(S.resultant(first,item,pr))
    fraction=S.cancel(S.gcd_list(eliminants)/(symX**15*(symX-6)**3*(symX-4)**10))
    assert fraction.is_Rational and fraction
    piv=S.factor_list(S.prod(dens))[1]
    assert {str(f) for f,i in piv}=={'X','X - 4','X - 6','X - 8','X - 10','X - 12'}
    print('Verified generic X elimination and all exceptional pivot values.')
else:
    assert all(S.Poly(w,pr,fr,fr2).total_degree()==0 for w in dens),dens
