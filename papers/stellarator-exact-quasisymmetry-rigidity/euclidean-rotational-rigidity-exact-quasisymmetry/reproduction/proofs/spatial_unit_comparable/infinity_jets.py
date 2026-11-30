from infinity_chart import *
from functools import lru_cache,reduce
from sympy.polys.fields import field
from sympy import QQ
from itertools import combinations
import sys
bb=int(sys.argv[1]);N=int(sys.argv[2]) if len(sys.argv)>2 else 5
A,ell,free1,free2=S.symbols('A ell a b')
if bb==2:pv=S.Rational(9,4);aval=-S.Rational(11,64)
else:
    pv=S.Rational(sys.argv[3]) if len(sys.argv)>3 else P
    aval=(9-4*pv)/8
hh=2+2*bb;nc=hh*(hh-2)
def sc(ex,degree=0):
    ex=S.expand(ex.subs({qq:T**bb*A,P:pv}));return S.cancel(ex/T**degree)
vv=(A,H,nn,mm)
kn=sc(K.subs(K,k0+qq*nn));speed=T-kn
G=[S.expand((H+2*T-2-bb*speed)*A),sc(dhs),sc(dnq,bb),sc(dmq),sc(cq,bb)]
mass=[speed,speed,A*speed,T**bb*A*speed,0]
center={A:aval,H:hh,nn:nc,mm:0,T:0}
def fs(q):return S.factor(q)
fixed=[S.sympify(v).subs(center) for v in mass]
J=S.Matrix(G).jacobian(vv).subs(center).applyfunc(fs)
ind=(S.diag(*(fixed[:4]))*ell).col_join(S.zeros(1,4))-J
mins=[fs(ind.extract(rows,range(4)).det()) for rows in combinations(range(5),4)]
expected=(4*P-9)*(ell+1)*(ell+2) if bb==1 else (ell+2)*(ell+3)
ratio=S.cancel(reduce(S.gcd,mins)/expected)
assert ratio.is_Rational and ratio!=0
if bb==1: assert any(S.cancel(m/expected).is_Rational and S.cancel(m/expected) for m in mins)
print('indicial',bb,S.factor(expected),flush=True)
assert all(not fs(r) for r in S.Matrix(G).subs(center))
RF,sp,aa,bbb=field('P,a,b',QQ);zero=RF.zero;one=RF.one
def cast(v):return RF.from_expr(S.sympify(v))
def mul(a,b,n):return [sum((a[j]*b[k-j] for j in range(max(0,k-len(b)+1),min(k+1,len(a))) if a[j] and b[k-j]),zero) for k in range(n+1)]
def prep(expr):
    if not expr:return []
    poly=S.Poly(expr,*vv,T,P)
    rows=[]
    for mons,co in poly.terms():
        *state,et,ep=mons
        rows.append((tuple((i,m) for i,m in enumerate(state) if m),et,cast(co)*sp**ep))
    return rows
def jet(st,n,rows):
    @lru_cache(None)
    def pw(i,j):
        if j==1:return st[i][:n+1]
        return mul(pw(i,j//2),pw(i,j-j//2),n)
    @lru_cache(None)
    def mon(mm):
        if not mm:return [one]+[zero]*n
        if len(mm)==1:return pw(*mm[0])
        return mul(mon(mm[:-1]),pw(*mm[-1]),n)
    return [[sum((c*mon(m)[j-et] for m,et,c in row if et<=j),zero) for j in range(n+1)] for row in rows]
rows=list(map(prep,G+mass[:4]));st=[[cast(a)] for a in (aval,hh,nc,0)];constraints=[];fct=0;dens=[]
for n in range(1,N+1):
    for st0 in st:st0.append(zero)
    co=jet(st,n,rows);rhs=[c0[n] for c0 in co[:5]]
    for i in range(4):
        dy=[j*a for j,a in enumerate(st[i])];rhs[i]-=mul(co[5+i],dy,n)[n]
    M=ind.subs(ell,n);cols=list(M.rref()[1]);picks=list(M[:,cols].T.rref()[1]);null=[j for j in range(4) if j not in cols]
    block=M.extract(picks,cols);dens.append(fs(block.det()))
    for j in null:
        st[j][n]=(aa,bbb)[fct];fct+=1
    rhs=[r-sum((cast(M[i,j])*st[j][n] for j in null if M[i,j]),zero) for i,r in enumerate(rhs)]
    inv=block.inv().applyfunc(fs)
    for j,c2 in enumerate(cols):st[c2][n]=sum((cast(inv[j,l])*rhs[r2] for l,r2 in enumerate(picks) if inv[j,l] and rhs[r2]),zero)
    for i,y in enumerate(rhs):
        if i in picks:continue
        v0=y-sum((cast(M[i,j])*st[j][n] for j in cols if M[i,j] and st[j][n]),zero)
        if v0:
            num=fs(v0.numer.as_expr());den=fs(v0.denom.as_expr());constraints.append(num)
            print('n',n,'det',dens[-1],'null',null,'res',str(num)[:1500],'den',den,flush=True)
    if constraints:
        gs=S.groebner(constraints,P,free1,free2)
        if gs==S.groebner([1],P,free1,free2):
            assert n==(4 if bb==1 else 1)
            print('Verified infinity order',bb,'at Taylor degree',n,flush=True);break
        if all(not q.has(free1,free2) for q in constraints): print('GCD',fs(reduce(S.gcd,constraints)),flush=True)
else:
    raise AssertionError('terminal conditions did not become coprime')
