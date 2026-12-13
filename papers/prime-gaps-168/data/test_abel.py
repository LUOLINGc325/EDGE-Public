"""test independent weighted Abel bound for frequency differences >=1250."""
from flint import ctx,arb
ctx.prec=160
L=32768; C=15000; S=29334
delta=arb(27987)/(100000*16420)
assert S*delta<arb('.499999')<(S+1)*delta
rho=arb(2624989)/10**7
h=delta/rho
def cumulative(x):
    if x<=1:return x
    if x<=2:return x*(2-x.log())-1
    assert x<3
    y=x-1
    return x*(1-x.log()+x.log()*y.log()+(-y).polylog(2)+pi2)+y*(2-y.log())-1
pi2=arb.pi()**2/12
r=delta/arb(".130655")
D=[cumulative(r*j)/r for j in range(C+1)]
wt=[y-x for x,y in zip(D,D[1:])]
u=[h*(2*j+1)/2 for j in range(C)]
g=[(arb('.015')/(1+v/100)+arb('.985')/(1+150*v))*(-3*v).exp() for v in u]
n=sum(v*v*w for v,w in zip(g,wt)).sqrt()
G=[v*w/n for v,w in zip(g,wt)]
V=[];z=arb(0)
for v in G:
    z+=v
    V.append(z)
assert max(V)<100
A=[(-17*delta*(j+1)).exp() for j in range(C)]
W=[x*((17*delta)**2+(40*arb.pi()/L)**2).sqrt()/D[i+1] for i,x in enumerate(A)]
assert ((17*delta)**2+(40*arb.pi()/L)**2).sqrt()>arb("8.5")*delta*(arb("12.75")*delta*C).exp()
W[-1]=(-arb("4.25")*delta*C).exp()/D[C]
assert sum(W)<arb('.05')
def cut(x,y):
    return x if x<y else y
def freq(i):
    return G[0]/(arb.pi()*i/L).sin() if i else arb(1000)
bounds=[]
for i in range(0,625,25):
    M=freq(i)
    N=freq(1250-i-25)
    b=G[0]*freq(1226)+sum(q*cut(v,M)*cut(v,N) for q,v in zip(W,V))
    bounds.append(b)
print('tail',max(bounds),sum(W))
assert max(bounds)<arb('.319')
