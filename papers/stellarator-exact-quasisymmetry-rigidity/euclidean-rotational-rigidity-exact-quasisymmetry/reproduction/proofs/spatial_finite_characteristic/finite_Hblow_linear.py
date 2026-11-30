"""Projection of physical second H rows on the q-dominant blowup."""
import ast,os
os.environ['FD']='2';os.environ['FN']='5'
from finite_conic_normal import *
a,L,Q,V,W=(S.Symbol(j) for j in ('d','L','P','V','W'));xs=S.symbols('K U V');T=S.Symbol('T')
def calc(tag):
    raw=ast.literal_eval(Path(f'h0-{tag}-d2-n5.dat').read_text())
    fs=[spoly(ctx.from_dict({m:fmpq(c) for m,c in row})).expand() for row in raw]
    lin=S.Matrix([q.coeff(a,1) for q in fs]);M=lin.jacobian(xs);pivs=M.rref()[1];inds=M.T.rref()[1];sub=M.extract(inds,pivs).inv();src=lin.subs({xs[j]:0 for j in pivs})
    sol=dict(zip((xs[j] for j in pivs),[-S.expand(u) for u in sub*src.extract(inds,[0])]))
    quad=S.Matrix([q.coeff(a,2).xreplace(sol).expand().subs({Q:1,T:0}) for q in fs])
    hs=quad-M[:,list(pivs)]*sub*quad.extract(inds,[0]);hs=[S.expand(q) for q in hs if q]
    v0=S.I*(8 if tag=='0' else 1);v1,v2=S.symbols('v1 v2')
    pre=[S.expand(q.subs({V:v0+v1*L+v2*L**2})) for q in hs]
    j1=[q.coeff(L,1) for q in pre];s1=S.solve(j1[0],v1)[0];j1=[S.factor(q.subs(v1,s1),extension=S.I) for q in j1];j2=[S.expand(q.coeff(L,2).subs(v1,s1)) for q in pre];s2=S.solve(j2[0],v2)[0]
    if tag=='1':
        assert S.factor(S.gcd_list([S.factor(q.subs(L,0),extension=S.I) for q in hs]),extension=S.I)==V-S.I
        assert S.expand(j1[1]-S.Rational(9070970929152,7)*S.I*W)==0
        assert hs[0].diff(V).subs({V:v0,L:0})!=0
    print('branch',tag,'first',S.factor(s1,extension=S.I),[(S.factor(q,extension=S.I)) for q in j1],flush=True)
    print('second',[(S.factor(q.subs(v2,s2),extension=S.I)) for q in j2],flush=True)
    if tag=='1':
        for j,q in enumerate(hs):
            print('qform',j,S.factor(q.subs(L,0),extension=S.I),flush=True)
if __name__=='__main__':
    for tag in ('1','0'):calc(tag)
