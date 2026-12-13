"""Verify all piece selections and order hypotheses used by the dyadic calculation."""
from fractions import Fraction as F
from test_profile import *
from dyadic import B, S
assert __debug__
for a in wt:assert a>B('.2') and a<B('1.00001')
assert all(G[0][i-1]>G[0][i] for i in range(1,C))
assert G[0][0]<B('.101')
for i in range(1,C):assert G[0][i-1]*wt[i-1]>G[0][i]*wt[i]
for rate in ['4.25','8.5','17']:
    q=(-B(rate)*eta).exp();y=q
    prev=G[0][0]**2*wt[0]*q
    for j in range(1,C):
        y*=q
        u=G[0][j]**2*wt[j]*y
        assert prev>u
        prev=u
step=F(27987,100000*16420)
for den,limit in [(F('.130655'),N+1),(F('.05'),N+1)]:
    for j in range(limit):
        t=step*j/den
        if den==F('.05') and t>=F('2.9'):break
        for z in (B(t.numerator)/t.denominator,eta*j/B(den),eta/B(den)*j):
            for cut in (1,2):
                assert (t<=cut and z.h<=cut*S) or (t>cut and z.l>cut*S)
from test_abel import V,bounds,W
assert all(x<100 for x in V)
assert all(x<B('.314') for x in bounds)
assert sum(W)<B('.05')
print('weights, monotonicity, Dickman branches and Abel cuts verified')
