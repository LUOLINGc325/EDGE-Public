"""Check tail and band masks used for the signed middle-band representative."""
from fractions import Fraction as F
from math import ceil,floor
from pathlib import Path
t=(Path(__file__).resolve().parent/'test_rates.txt').read_text().splitlines()
vals=lambda s:list(map(F,s.split()))
E=vals(t[0]); columns=vals(t[4])
assert len(E)==184 and E[-1]==F('.26228') and len(columns)==18
end=vals('.269 .271 .273 .27450 .27560')
colptr=(0,4,9,13,16,18)
mid=vals('.52990 .53155 .53210')
def thresholds(P):
    P=max(F('.52986'),F(ceil(P*10**8),10**8))
    if P<=F('.529934'):return F('.419854'),F(1)
    b=F('.300118')+4*(P-F('.5'))
    g=1-2*b
    lam=min(F('.129597')-F(71,26)*(P-F('.530')),
            F('.114992')-F(35,11)*(P-F('.53528')),g-F('.000020'))
    return b,F(floor((g-F('.000010')+lam)*10**10),10**10)
deltas=[]
for k,e in enumerate(E[1:]):
    for j,V in enumerate(end):
        r=e+V+F('.00004')
        if not mid[0]<r<=mid[-1]:continue
        R=min(next(u for u in mid if u>=r),V+F('.26232'))
        b=F('.30006')+4*(R-F('.5'))
        L=1-2*b+F('.12348')+F('2.65')*(mid[-1]-R)-F('.000010')
        assert L>F('.225') and b<F('.446')
        assert (4*b-1)/3<L and F('.250085')+F('3.5')*(R-F('.5'))+2*b-1<L
        for c in range(colptr[j],colptr[j+1]):
            beta,ell=thresholds(e+columns[c])
            assert beta<b and ell>F('.225')
            deltas.append((b-beta,ell-F('.225'),L-F('.225'),k,j,c))
assert deltas
print('middle-band cells',len(deltas))
for i,s in enumerate(('b_R-beta','ell-.225','L_R-.225')):
    d=min(deltas,key=lambda z:z[i])
    print(s,'min',d[i],float(d[i]),'witness (k,j,c)',d[3:])
print('On every constrained column u<.225 forces w<beta<b_R and 2u+w<=2beta, hence W_R.')
print('On every constrained column u>=.225 the base 2C_R matches because w<b_R.')
print('Result conditional on true-angle cancellation outside the constrained suffix.')

# The affine majorant for L0 gives a lower bound on 1-2I-L0.
def margins(p):
    b=F('.300118')+4*(p-F('.5'))
    g=1-2*b
    g0=g-F('.000014')
    I=F('.25005')+F('3.5')*(p-F('.5'))
    Lupper=g+F('.129245')-903*(p-F('.53'))/359
    return 11*g0-1, 1-2*I-Lupper, 2*g0-(2*g-F('.000030')), 1-b-(2*g-F('.000030')+b-g0)
left,right=map(margins,vals('.529892 .53788'))
bounds=tuple(map(min,zip(left,right)))
assert min(bounds)>0 and bounds[1]==F(183573,359000000)
print('Endpoint minima',*bounds)
