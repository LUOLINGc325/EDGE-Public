"""Exclude every possible half-integral clock germ by the fourth original curl."""
from collections import defaultdict
from functools import reduce
from math import prod
from pathlib import Path
import sys

sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
product=HERE.parent
sys.path.insert(0,str(product))
from flint import fmpq,fmpq_poly
from linear_series import C,G,names,zero,one,a,ia,r,red,data
import actual_series
import differential_weight


def normalized(f):
    """Substitute L1=-ia^2/[16(r-1)], d_j=1/(r+j), retaining the exact denominator."""
    slots=[names.index('L1'),*[names.index(f'd{k}') for k in range(1,10)]]
    degrees=[int(f.degrees()[j]) for j in slots]
    factors=[r-1,*[r+k for k in range(1,10)]]
    groups=defaultdict(dict)
    for exponent,co in f.to_dict().items():
        e=list(map(int,exponent))
        powers=tuple(e[j] for j in slots)
        for j in slots:e[j]=0
        e[names.index('ia')]+=2*powers[0]
        groups[powers][tuple(e)]=co*fmpq(-1,16)**powers[0]
    den=prod((g**d for g,d in zip(factors,degrees) if d),start=one)
    num=red(sum((C.from_dict(row)*prod(g**(d-p) for g,d,p in zip(factors,degrees,powers) if d>p)
                for powers,row in groups.items()),zero))
    common=num.gcd(den)
    return num//common,den//common


def primitive(f):
    """Remove a unit power of a and a univariate content whose roots are integers."""
    if not f:return f
    terms=f.to_dict()
    power=min(int(e[0])-int(e[1]) for e in terms)
    coeff=defaultdict(fmpq)
    for e,c in terms.items():
        v=list(map(int,e))
        v[0],v[1]=v[0]-v[1]-power,0
        coeff[tuple(v)]+=c
    f=C.from_dict({e:c for e,c in coeff.items() if c})
    if not f:return f
    j=names.index('r')
    groups=defaultdict(dict)
    for e,c in f.to_dict().items():
        v=list(map(int,e));n=v[j];v[j]=0
        groups[tuple(v)][n]=c
    polys=[fmpq_poly([p.get(j,0) for j in range(max(p)+1)]) for p in groups.values()]
    content=reduce(lambda g,h:g.gcd(h),polys)
    if content.degree()>0:
        for factor,multiplicity in content.factor()[1]:
            assert factor.degree()==1
            root=-factor[0]/factor[1]
            assert int(root.denominator)==1,(root,multiplicity)
        f=f//sum((c*r**j for j,c in enumerate(content.coeffs()) if c),zero)
    terms=f.to_dict()
    return f/terms[max(terms)]


def eliminate(source,row,name):
    slot=names.index(name)
    assert not source.derivative(slot).derivative(slot) and not row.derivative(slot).derivative(slot)
    return primitive(source.derivative(slot)*row-row.derivative(slot)*source)


def main():
    rows=data();weights=(1,3,4,5,6,7)
    index=((1,0),(2,0),(2,1),(2,2),(2,4))
    coeff={(band,j):normalized(red(rows[j].v.at(band-weights[j]))) for band,j in index}
    polynomials=[primitive(coeff[key][0]) for key in index]
    first=polynomials[0]
    assert first.derivative(names.index('l1'))==-fmpq(3,8)*(r+1)
    stage1=[eliminate(first,f,'l1') for f in polynomials[1:]]
    second=stage1[0]
    assert second.derivative(names.index('l2'))==-(r+1)*(r+2)/16
    stage2=[eliminate(second,f,'l2') for f in stage1[1:]]
    third=stage2[0]
    assert third.derivative(names.index('n1'))==-(r+1)/72
    a3,a4=(eliminate(third,f,'n1') for f in stage2[1:])
    assert a4-a3==fmpq(3,4)*a**6*(r-1)
    assert differential_weight.bounds()==(4,6,7,8,9,10)
    print("The normalized fourth-minus-third residual is 3*a^6*(r-1)/4. All scalar factors "
          "removed by the calculation have integral roots.",flush=True)
    for q in (1,2):actual_series.check(q,coeff)
    print("Every finite nonzero-curvature double-zero half-branch is excluded.",flush=True)

if __name__=='__main__':
    main()
