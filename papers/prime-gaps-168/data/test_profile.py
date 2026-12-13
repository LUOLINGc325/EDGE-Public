"""Radial test data for the 37-point tuple, in physical units."""
from pathlib import Path
from flint import arb,ctx
assert __debug__
ctx.prec=192
N=16384
L=2*N
C=15000
eta=arb(27987)/(100000*16420)
rho=arb(2624989)/10**7
cap=arb(130655)/10**6
h=eta/rho
pi2=arb.pi()**2/12
def cumulative(t):
    if t<=1:return t
    if t<=2:return t*(2-t.log())-1
    assert t<3
    y=t-1
    return t*(1-t.log()+t.log()*y.log()+(-y).polylog(2)+pi2)+y*(2-y.log())-1
D=[cumulative(eta*j/cap)*cap/eta for j in range(N+1)]
wt=[y-x for x,y in zip(D,D[1:])]
assert min(wt)>arb('.2') and max(wt)<arb('1.00001')
G=[[] for _ in range(5)]
for j in range(N):
    u=h*(2*j+1)/2
    g=(arb('.015')/(1+u/100)+arb('.985')/(1+150*u))*(-3*u).exp()
    for a,z in enumerate([1,u**2,u**3,u**4,(u/(u+arb('.04')))**2]):
        G[a].append(g*z)
norm=[sum(x*x*w for w,x in zip(wt[:C],A)).sqrt() for A in G]
G=[[x/n for x in A] for A,n in zip(G,norm)]
nodes=[list(map(int,v.split())) for v in Path(__file__).with_name("test_nodes.txt").read_text().splitlines()]
assert all(len(x)==6 for x in nodes) and nodes[0][0]==0 and nodes[-1][0]==N-1
H=[]
for (j,*x),(k,*y) in zip(nodes,nodes[1:]):
    assert j<k
    for t in range(j,k):H.append([arb((k-t)*a+(t-j)*b)/((k-j)*10**10) for a,b in zip(x,y)])
H.append([arb(y)/10**10 for y in nodes[-1][1:]])
assert len(H)==N
