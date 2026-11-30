"""A finite-degree witness for the possible exceptional cubic forcing parameters."""
from math import comb
from flint import nmod_mpoly_ctx
from spatial_null_cubic_sections import frozen_system,section_forms
from spatial_null_endpoint_sections import hilbert_data


def main():
    prime=1009
    system=frozen_system()
    rates,equation=system
    assert all(e[7]<=1 for velocity in rates for e in velocity)
    assert all(e[7]<=2 for e in equation)
    rows=section_forms(system,5,2)
    _,numerator=hilbert_data(('W','L','r','b','u'),rows)
    cumulative=0; first=None
    for i,n in enumerate(numerator):
        cumulative+=n
        if cumulative==102 and sum(numerator[i+1:])==0:
            first=i;break
    assert first is not None
    ring=nmod_mpoly_ctx.get(('W','L','r','b'),prime)
    W,L,r,b=ring.gens();u=3*W+5*L+7*r+11*b
    restricted=[p.compose(W,L,r,b,u) for p in rows]
    dim,h=hilbert_data(('W','L','r','b'),restricted)
    assert dim==0
    last=max(i for i,n in enumerate(h) if n)
    degree=first
    assert sum(numerator[:degree+1])==102 and last<degree
    # Vanishing in the four-variable quotient in one degree implies vanishing in all higher degrees.
    print('first postulation degree',first,'last degree after a second linear section',last,
          'certifying degrees',degree,last+1)
    ra=comb(degree+4,4)-102;rb=comb(last+4,3)
    print('square minor sizes',ra,rb,'exceptional polynomial degree at most',10*(ra+rb))
if __name__=='__main__':main()
