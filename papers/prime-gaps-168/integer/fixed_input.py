"""From the attachment's test_profile.py in the same directory. No conversion to native floats."""
from test_profile import *
from dyadic import Z as acb
assert __debug__
def save(f,x,b=88):
    u=x*(1<<b)
    a=((u.l+u.h)//2+(1<<311))>>312
    assert abs(u-a)<arb(51)/100
    f.write(a.to_bytes(8 if b==62 else 16,'little',signed=True))
def z(f,x):
    save(f,x.real)
    save(f,x.imag)
with open('fixed.in','wb') as f:
    for j in range(L):
        phase=2*arb.pi()*j/L
        save(f,phase.cos(),62)
        save(f,phase.sin(),62)
    for a in G:
        assert sum(v*w for v,w in zip(a[:C],wt))<123
        assert sum((v*w)**2 for v,w in zip(a[:C],wt))<arb('1.0000000001')
        for v,w in zip(a[:C],wt):
            assert v>=0 and w>arb('.1')
            save(f,v*w)
    norms=[arb(0)]*5
    for row in H:
        for j,v in enumerate(row):
            save(f,v)
            norms[j]+=v*v/L
    assert norms[0].sqrt()+37*sum(v.sqrt() for v in norms[1:])<15
for k in range(-2,21):
    e=acb((arb(-17) if k>=0 else arb(17)*k/4)*eta,arb.pi()*2*max(0,k)/L).exp()
    v=[e**(j+1) for j in range(C)]
    assert sum(w*t*t*abs(y) for w,t,y in zip(wt,G[0],v))<arb('.937' if k>=0 else '.983')
    seq=[];s=acb(0)
    for j in range(C-1,-1,-1):
        s+=((v[j+1] if j+1<C else 0)-v[j])/D[j+1]
        assert abs(s)<arb('.05')
        seq.append(s)
    with open('fixed-%d.in'%k,'wb') as f:
        for x,w in zip(v,wt):
            z(f,x/w)
        for x in reversed(seq):
            z(f,x)
    print(k,'OK',flush=True)
