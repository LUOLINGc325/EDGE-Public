"""Input for the weighted Helmert moments. Use the directory containing test_nodes.txt."""
from test_profile import *
from flint import acb
delta=eta
G=[v[:C] for v in G]
wt=wt[:C]
cs=D[1:C+1]
def row(f,A):
    out=[]
    for a in A:
        if a.is_zero():out.append('0');continue
        s=a.str(37,radius=False)
        assert abs(a-arb(s))<abs(a)*arb('1e-34')
        out.append(s)
    print(*out,file=f)
assert all(G[0][j-1]>G[0][j] for j in range(1,C))
assert G[0][0]<arb('.101')
assert all(sum(x*w for x,w in zip(A,wt))<123 for A in G)
assert all(arb('.1')<w<arb('1.00001') for w in wt)
nvec=[arb(0) for _ in G]
with open('test.dat','w') as f:
    for j in range(L):
        v=arb.pi()*2*j/L
        row(f,[(v.cos() if j not in (8192,24576) else arb(0)),
               (v.sin() if j not in (0,16384) else arb(0))])
    for A in G:row(f,[x*w for w,x in zip(wt,A)])
    for r,R in enumerate(H):
        vals=R
        row(f,vals)
        for i,y in enumerate(vals):nvec[i]+=y*y/L
assert sum((37 if i else 1)*x.sqrt() for i,x in enumerate(nvec))<15

def row(f,A):
    for z in A:
        ss=[]
        for x in (z.real,z.imag):
            s=x.str(35,radius=False) if abs(x)>arb('1e-30') else '0'
            assert abs(x-arb(s))<arb('1e-30')
            ss.append(s)
        print(*ss,file=f)
for k in range(-2,21):
    v=[(acb((-17 if k>=0 else arb("4.25")*k)*delta,arb.pi()*2*max(0,k)/L)*(j+1)).exp() for j in range(C)]
    assert sum(w*x*x*abs(y) for w,x,y in zip(wt,G[0],v))<arb(".937" if k>=0 else ".983")
    w=[];s=acb(0)
    for j in reversed(range(C)):
        s-= (v[j]-(v[j+1] if j+1<C else 0))/cs[j]
        assert abs(s)<arb('.05')
        w.append(s)
    w.reverse()
    with open('test-%d.dat'%k,'w') as f:
        row(f,[x/y for x,y in zip(v,wt)]);row(f,w)
    print(k,abs(w[0]).str(10))
