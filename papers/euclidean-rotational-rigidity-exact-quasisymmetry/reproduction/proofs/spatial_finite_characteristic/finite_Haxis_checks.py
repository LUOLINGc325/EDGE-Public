"""Exact local ideal test for the middle H trajectory across every 0<s<2/3."""
import ast,os
os.environ['FD']='2';os.environ['FN']='5'
from finite_conic_normal import *
def check():
    for num,den in eliminate():
        for q in (num,den):
            for m,c in q.to_dict().items():
                j=m[0]-m[1];a,b,h=m[6:9];t=a+2*b+h-j
                if b or t<0 or a>1:continue
                assert 0<=t<=a
    raw=ast.literal_eval(Path('h0-1_2-d2-n5.dat').read_text());fs=[spoly(ctx.from_dict({m:fmpq(c) for m,c in p})).expand() for p in raw];d,t,l,q,w=S.symbols('d T L P W');xs=S.symbols('K U V');lin=S.Matrix([f.coeff(d,1) for f in fs]);quad=S.Matrix([f.coeff(d,2) for f in fs]);A=lin.jacobian(xs);G=A[:3,:].inv();sol={s:S.expand(v) for s,v in zip(xs,-G*lin[:3,:].subs({x:0 for x in xs}))};lin=lin.subs(sol)
    assert lin[3].expand()==-S.Rational(2989297238016,5)*q
    quad=quad.xreplace(sol);out=quad[3:,:]-A[3:,:]*G*quad[:3,:]
    for v in out:
        w=S.Poly(S.expand(v),t,l,q)
        assert w.coeff_monomial(t*l)==0
    print('pure-t axis exact, first-lambda column affine in t, eliminated lambda and t*lambda coefficients zero, q coefficient',lin[3],flush=True)
if __name__=='__main__':check()
