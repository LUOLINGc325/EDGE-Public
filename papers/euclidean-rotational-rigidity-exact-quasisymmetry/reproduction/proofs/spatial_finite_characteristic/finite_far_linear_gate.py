"""Exact all-profile row-space proof forcing c=0 on b=O(lambda), and its first vanishing-W coefficient."""
import os
os.environ['INNER_QUIET']='1'
from finite_inner_end_fast import *
from sympy.polys.matrices import DomainMatrix
def main():
    P,W,G=S.symbols('P W G');h,k=S.symbols('h30 h40');K1,M=S.symbols('k1 m');cols=[]
    for r in (1,2,3):
        qq,sol=ana('far',r)
        assert S.simplify(qq[0].diff(P)/W)!=0
        rows=[S.expand(q.subs(P,2*S.I*W/3+2*G/r)) for q in qq];cols.extend(rows)
        if r==1:
            x=S.factor(qq[0].subs({h:0,k:0,P:2*G/r}).diff(W).subs(W,0),extension=S.I)
            assert S.expand(x-S.diff(x,G)*(G+S.Rational(22,57)*(K1-4*M)))==0
            print('minimum first W coefficient K=-22*(k1-4m)/57',flush=True)
    vs=sorted(set().union(*(p.free_symbols for p in cols)),key=str);polys=[S.Poly(v,*vs,extension=S.I).as_dict() for v in [*cols,W*W]];mon=sorted(set().union(*(set(d) for d in polys)))
    mat=S.Matrix([[d.get(v,0) for v in mon] for d in polys]);d=DomainMatrix.from_Matrix(mat).to_field();D=DomainMatrix.from_Matrix(mat[:-1,:]).to_field();r1=d.rank();r2=D.rank();print('c^2 row in Gaussian-rational row space',r1,r2,'monomials',len(mon),flush=True);assert r1==r2
if __name__=='__main__':main()
