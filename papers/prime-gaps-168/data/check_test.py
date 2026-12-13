"""Main radial term, lower projection and exterior tail."""
from test_rates import *
from test_moment import check
k=check(here/'test_moments.txt',here/'test_poly.txt')/(I+F(2,D))
assert I>F('1.25110471078178')
j=sum(F(v-2,D)/(I+F(2,D)) for v in V)-bound(X,(N+36)*eta)
tailprice=root(bound(Y,(N+36)*eta)*bound(F('.22'),X)*F('3.5'))
assert j>1+F(4400162947670,10**15)
assert k>F(2915043686316,10**15)
assert tailprice<F(4945419242,10**15)
assert F('.2375')+X<F('.5') and F('.22')+(N+36)*eta<F('.5')
assert (1-F('.2375'))/F('.22')<F('3.5')
print('j-1, k lower, tail upper in 1e-15',floor((j-1)*10**15),floor(k*10**15),ceil(tailprice*10**15))
assert 3*F('.0000004')-1+F('1.5')*F('.665')+F('.00405')/2<F('-.00047')
