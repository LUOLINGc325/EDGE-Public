"""Unit-forcing proof for each fixed profile, including the P=1 tangent directions."""
import sys
from flint import fmpq,fmpq_mat
import unit_field as B
import unit_lie as J
import unit_lift as U
from tangent import tangent,K,X,Y,Z,A,m,k1,P,H,h04,zero

def linear_resonance(rows):
    matrix=[]
    for row in rows:
        entries=[]
        for i in (6,7,5,8):  # u,v,E,varying second angular coordinate
            terms={e:c for e,c in row.derivative(i).to_dict().items() if not any(e[4:9])}
            images=list(B.ctx.gens());images[12]=(40+16*B.A*B.k1-32*B.A*B.m)/16
            entries.append(B.red(B.ctx.from_dict(terms).compose(*images)))
        matrix.append(entries)
    a,b=matrix[:2]
    first=B.red(a[0]*b[1]-a[1]*b[0]);assert first
    for c in matrix[2:]:
        for j in (2,3):
            assert not B.red(first*c[j]+(b[0]*c[1]-b[1]*c[0])*a[j]+(a[1]*c[0]-a[0]*c[1])*b[j])

def resonance(rows):
    q=tangent(rows)[:3];slopes=[f.derivative(0) for f in q]
    det=slopes[0].derivative(1)*slopes[1].derivative(2)-slopes[0].derivative(2)*slopes[1].derivative(1)
    assert det==fmpq(961376769,1702720)
    factors=(fmpq(189377,268),fmpq(2230,67),fmpq(1))
    force=sum((f*g for f,g in zip(q,factors)),zero)
    assert force==-fmpq(528525,34304)*Z**2
    elimination=slopes[0]*q[1]-slopes[1]*q[0]
    edge=elimination.compose(X,Y,zero,A,m,k1,P,H,h04)
    assert edge==fmpq(6231145725,24604304)*Y**3
    print('P=1: generic linear columns vanish. At (2,1), slope determinant',det,'and rows',force,edge)

def verification(mode):
    field,residual=B.build()
    rows=list(J.evolve(field,residual,4))
    samples=U.parse([J.sample(row,2,1) for row in rows]);
    if mode=='resonance':
        linear_resonance(rows);resonance(samples);return
    obs=U.lift(samples,order=B.order)[1]
    assert all(not v for v in obs[:4]);p=U.P.num;T=401*p*p+5479*p-3180
    assert obs[4].num==-fmpq(21141,1993250)*p*T and obs[4].den==(p-1)**3
    assert obs[5].den==(p-1)**4
    r=obs[5].num%T
    assert r==fmpq(1417176,89969007725275)*(81201608904774*p-45296448135619)
    assert r.gcd(T)==1
    print('P != 1: eliminated fourth residual',obs[4]);print('Fifth numerator modulo T',r,'with gcd 1.')

if __name__=='__main__':verification(sys.argv[1])
