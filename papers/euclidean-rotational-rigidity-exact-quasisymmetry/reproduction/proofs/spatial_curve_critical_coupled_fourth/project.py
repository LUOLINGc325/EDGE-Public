"""All pivots before the two coprime uncoupled scalar rows are constants or m."""
from pathlib import Path
import sympy as s

names='x c A m d H M0 k2 P2 h40 h50 h41 h32 h23 h14 h05 u v amp'.split()
sy=s.symbols(' '.join(names))
g=dict(zip(names,sy))
c,A,m,H,k2,P2,h40=g['c'],g['A'],g['m'],g['H'],g['k2'],g['P2'],g['h40']

def source(row,i):
    return s.sympify(Path(f'jet_coupled_{row}{i}.raw').read_text().replace('^','**'),locals=g)

def check():
    t,q=source('T',2),source('Q',2)
    assert t.diff(h40).is_Rational and t.diff(h40)!=0
    hu=s.solve(t,h40)[0];qx=s.expand(q.subs(h40,hu))
    assert qx.diff(H).is_Rational and qx.diff(H)!=0
    hs=s.solve(qx,H)[0]
    sub={H:hs,h40:s.factor(hu.subs(H,hs))}
    def coeff(row,i,j):
        return s.factor(s.expand(source(row,i).subs(sub,simultaneous=True)).coeff(c,j))
    sh=s.Symbol('S')
    rows=[s.expand(coeff(n,3,1).subs(k2,sh-P2)) for n in ('T','Q')]
    assert all(not r.has(P2) for r in rows)
    assert rows[0].subs(m,0).is_Rational and rows[0].subs(m,0)!=0
    am=s.Matrix([[r.diff(A),r.diff(sh)]for r in rows]);b=s.Matrix([-r.subs({A:0,sh:0})for r in rows])
    det=s.factor(am.det());assert s.cancel(det/m**2).is_Rational and det!=0
    pv=[s.factor(z) for z in am.inv()*b]
    oo={A:pv[0],k2:pv[1]-P2}
    vals=[]
    for i,j in [(4,0),(5,1)]:
        num,den=s.fraction(s.cancel(coeff('T',i,j).subs(oo,simultaneous=True)))
        assert not(num.free_symbols-{m}) and all(q0==m for q0,e in s.factor_list(den)[1])
        poly=s.Poly(num,m).clear_denoms()[1].primitive()[1]
        r=poly.set_modulus(101)
        assert poly.degree()==r.degree()==6
        print('third y^'+str(6+i)+' modulo 101:',r.as_expr(),flush=True)
        vals.append(r)
    assert vals[0].gcd(vals[1]).degree()==0
    print('The preserved sixth degrees and gcd=1 exclude the coupled critical shear centre.',flush=True)

if __name__=='__main__':check()
