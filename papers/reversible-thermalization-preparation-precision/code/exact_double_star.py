"""Exact identities for the uniform double-star theorem; not a general proof."""
from fractions import Fraction as F
from pathlib import Path
import json
import sympy as sp

checks=0
def check(x):
    global checks
    assert bool(x)
    checks+=1

p,q,x=sp.symbols('p q x')
n=p+q+2
mu=(2*q-p+1)/n
A=1+mu; B=2-mu; z=(3*p*q+2*p+2*q+1)/n
M=sp.Matrix([[A,-A,0,0],[-p*A,p*A+z,-z,0],[0,-z,z+q*B,-q*B],[0,0,-B,B]])
expected=x*(x-1)*(x-(3*p*q+3*p+3*q+3)/n)*(x-(9*p*q+6*p+6*q+3)/n)
check(sp.factor(M.charpoly(x).as_expr()-expected)==0)
check(sp.simplify((p+1+4*q)/n-mu**2-(9*p*q+5*p+5*q+1)/n**2)==0)

for P in range(1,13):
    for Q in range(1,13):
        N=P+Q+2; D=9*P*Q+5*P+5*Q+1
        MU=F(2*Q-P+1,N); g=F(N*N,2*D)
        cl=g*(1+MU)/N; cr=g*(2-MU)/N; cb=g*F(3*P*Q+2*P+2*Q+1,N*N)
        check(min(cl,cr,cb)>0)
        check(2*(P*cl+Q*cr+cb)==1)
        J=[F(-1)]*P+[F(0),F(1)]+[F(2)]*Q
        U=P; V=P+1
        edges=[(i,U,cl) for i in range(P)]+[(V,i,cr) for i in range(P+2,N)]+[(U,V,cb)]
        lj=[F(0) for _ in J]
        for i,j,c in edges:
            lj[i]+=N*c*(J[i]-J[j]);lj[j]+=N*c*(J[j]-J[i])
        check(all(lj[i]==g*(J[i]-MU) for i in range(N)))
        s=[F(Q+1,N) if i<=U else -F(P+1,N) for i in range(N)]
        h=[F(0)]*N;h[U]=F(1);h[V]=F(-1)
        check(all(J[i]-MU==-3*s[i]+h[i] for i in range(N)))
        check((3*P*Q+3*P+3*Q+3)>N)
        check((9*P*Q+6*P+6*Q+3)>N)
        if P>2*Q+1:check(0<1+MU<1)
        if Q>2*P+1:check(0<2-MU<1)

P,Q=4,1;N=7;D=62;MU=F(-1,7);g=F(49,124)
check(g*(1+MU)/N==F(3,62))
check(g*(2-MU)/N==F(15,124))
check(g*F(3*P*Q+2*P+2*Q+1,N*N)==F(23,124))
check(g*(1+MU)==F(21,62))
out={'status':'all_assertions_passed','checks':checks,'symbolic_identities':2,'parameter_pairs':144,'range':'1 <= p,q <= 12','example':{'p':4,'q':1,'Gamma_con':'49/124','nominal_Gamma':'7','full_gap_at_visible_optimizer':'21/62','critical_coefficient':'124/49','nominal_coefficient':'1/7'},'scope':'Exact symbolic quotient characteristic polynomial and rational finite checks; not a substitute for the all-design cyclic-space proof or formal verification.'}
dest=Path(__file__).resolve().parents[1]/'results'/'exact_double_star.json'
dest.parent.mkdir(parents=True,exist_ok=True)
dest.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
