"""Exact scope of the conic's normal two-jet and its rank certificate."""
import ast,os
os.environ['FD']='2';os.environ['FN']='5'
from finite_conic_normal import *
def audit():
    raw=ast.literal_eval(Path('conic-7-8-d2-n5.dat').read_text());qs=[spoly(ctx.from_dict({k:fmpq(c) for k,c in p})).expand() for p in raw];d,t,l,p,w,amp=S.symbols('d T L P W A');un=S.symbols('K U V')
    lin=[q.coeff(d,1) for q in qs];quad=[q.coeff(d,2) for q in qs];A,Y=S.linear_eq_to_matrix(lin,un);G=A[:3,:].inv();normal=dict(zip(un,[S.expand(v) for v in G*Y[:3,:]]));q=S.Matrix([x.xreplace(normal).expand() for x in quad]);q=q[3:,:]-A[3:,:]*G*q[:3,:];s=S.Matrix(lin[3:])-A[3:,:]*G*S.Matrix(lin[:3]);alpha=[S.expand(S.cancel(x/(w*l))) for x in s];assert all(a and not a.free_symbols for a in alpha)
    q=[S.Poly(S.expand(x/a),t,l,p) for x,a in zip(q,alpha)];allowed={(1,1,0),(0,2,0),(0,1,1)};assert all(set(v.monoms())==allowed for v in q)
    for v in q:
        assert not (S.cancel(v.coeff_monomial(l*p)/w)).free_symbols
        aa=v.coeff_monomial(l*l);assert not S.cancel(aa.subs(w,0)/amp).free_symbols
    M=S.Matrix([[S.expand(v.coeff_monomial(t*l)-q[0].coeff_monomial(t*l)),S.expand((v.coeff_monomial(l*l)-q[0].coeff_monomial(l*l)).subs(w,0)/amp)] for v in q[1:]])
    assert M[0,0]==-S.Rational(1507106250,4051436767)-S.I*S.Rational(7020000,578776681)
    det=S.factor(M.det(),extension=S.I);assert det!=0
    print('independent conic obstructions after W column; determinant',det,flush=True)
if __name__=='__main__':audit()
