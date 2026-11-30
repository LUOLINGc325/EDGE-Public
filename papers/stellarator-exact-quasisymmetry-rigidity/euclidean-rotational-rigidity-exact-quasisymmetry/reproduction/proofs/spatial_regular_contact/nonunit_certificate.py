"""Valuations of the angular forcing on each integral curve of the projective family."""
from pathlib import Path
from itertools import combinations
from fractions import Fraction
import json
from flint import fmpq,fmpq_mat
import general_global as G
from collections import defaultdict
from flint import fmpq_mpoly_ctx
coefficients=fmpq_mpoly_ctx.get(('k','A','m','k1','H','h04'))
variable,prof_A,prof_m,prof_k1,prof_H,prof_h04=coefficients.gens()
zero=coefficients.constant(0)
one=coefficients.constant(1)

def by_profile(poly):
    terms=defaultdict(dict)
    for e,c in poly.to_dict().items():
        terms[tuple(map(int,e[1:]))][(int(e[0]),0,0,0,0,0)]=c
    return {key:coefficients.from_dict(v) for key,v in terms.items()}


def checked_pivot(di):
    L,D,k=G.L,G.D,G.k; nonconstant=G.o
    # Remove factors depending on configuration alone and the two excluded constants k=0,1.
    # Remaining factors must be shown non-invariant for the physical field.
    fac=di.factor();print('pivot factors',[(g.degrees()[:3],n) for g,n in fac[1]])
    for g,n in fac[1]:
        if g.degrees()[2]>0 and g!=k and g!=k-1:nonconstant*=g
    dF=2*L*D*nonconstant.derivative(0)+D*(D+2*L)*nonconstant.derivative(1)+2*L*k*(k-1)*nonconstant.derivative(2)
    images=[coefficients.constant(1),coefficients.constant(5),variable,prof_A,prof_m,prof_k1,prof_H,prof_h04]
    p,q=(v.compose(*images) for v in (nonconstant,dF));assert p.degrees()[0]==nonconstant.degrees()[2] and q.degrees()[0]==dF.degrees()[2] and p.gcd(q)==1
    print('nonconstant pivot and tangent at (W,L)=(2,1)',p.degrees()[0],q.degrees()[0],'gcd 1')

def column_test(polys):
    # Eliminate all profile monomials by direct cross products over Q[k] at a numerical configuration.
    ds=[by_profile(p) for p in polys];zero_key=(0,)*5;ks=sorted(set().union(*(set(d) for d in ds))-{zero_key})
    common=zero
    for i,j in combinations(range(len(polys)),2):
        a,b=ds[i],ds[j];
        for m,p in enumerate(ks):
            u=a.get(p,zero)*b.get(zero_key,zero)-b.get(p,zero)*a.get(zero_key,zero);common=common.gcd(u) if common else u
            for e in ks[:m]:assert a.get(p,zero)*b.get(e,zero)==a.get(e,zero)*b.get(p,zero)
    assert common;return common/common.leading_coefficient()

def specialize(polys,C,t):
    w=1-2*t*t+C*t;l=t*t;D=4*l+w-1
    images=[coefficients.constant(l),coefficients.constant(D),variable,prof_A,prof_m,prof_k1,prof_H,prof_h04]
    out=[p.compose(*images) for p in polys];assert all(v.degrees()[0]==p.degrees()[2] for v,p in zip(out,polys));g=column_test(out)
    # k=0 or 1 drops columns of this rank test; original specialized rows exclude both.
    p0=out[0].compose(zero,*coefficients.gens()[1:]);eta=prof_m**2+3*prof_H;v=p0/eta**3;assert v.is_constant() and v
    p1=out[0].compose(one,*coefficients.gens()[1:]);assert p1.is_constant() and p1
    while not g%variable:g//=variable
    while not g%(variable-1):g//=variable-1
    # For finite c=(1-1/k)/(2t+C), multiply by (1-c(2t+C))^deg(g).
    ck=variable;den=1-(2*t+C)*ck; n=int(g.degrees()[0]);pull=zero
    for e,a in g.to_dict().items():pull+=den**(n-int(e[0]))*a
    assert g.to_dict().get((0,)*6) and pull.degrees()[0]==n
    pull*=den  # conservatively allow k=infinity at the chosen point.
    cond=out[0].compose(coefficients.constant(fmpq(-C,2*t)),*coefficients.gens()[1:]);assert cond
    return pull,cond

def check():
    di,polys=G.constraints();checked_pivot(di);print('global k-degrees',[p.degrees()[2] for p in polys])
    conditions=[]
    for C,t2 in ((3,3),(5,2),(7,2)):
        p,g=specialize(polys,C,1);q,_=specialize(polys,C,t2);gg=p.gcd(q);assert gg==variable-fmpq(1,C),str(gg);conditions.append(g);print('C',C,'sections',1,t2,'homogeneous remaining c',gg)
    support=sorted(set().union(*(v.to_dict() for v in conditions))-{(0,)*6});M=[[p.to_dict().get(e,0) for e in support+[(0,)*6]] for p in conditions];m0=fmpq_mat([a[:-1] for a in M]);m1=fmpq_mat(M);assert (m0.rank(),m1.rank())==(2,3)
    print('three fixed-profile equations',m0.rank(),m1.rank(),'contradiction')
if __name__=='__main__':check()
