"""Exact, small-characteristic regression checks of (5.8), (5.19a) and (5.23).
These do not establish a bound uniform in the characteristic.
"""
import itertools
import numpy as np
from flint import fmpz_poly as Poly
assert __debug__
def check(p,d):
    q=p**d; n=q-1
    assert p in (7,11) and d in (1,2) and p%4==3 and 4*q**6<2**63
    # In degree two encode a+i b as a+p b with i^2=-1.
    M=np.arange(q,dtype='int64')
    R=M%p; I=M//p
    plus=(R[:,None]+R)%p+p*((I[:,None]+I)%p)
    times=(R[:,None]*R-I[:,None]*I)%p+p*((I[:,None]*R+R[:,None]*I)%p)
    neg=(-R)%p+p*((-I)%p)
    tr=(d*R)%p
    assert np.all(np.sum(times[1:]==1,axis=1)==1)
    inv=np.zeros(q,dtype='int64')
    inv[1:]=np.argmax(times[1:]==1,axis=1)
    G=M[1:]
    c=np.eye(p,dtype='int64')[tr]
    # Keep every coefficient of a polynomial in T, modulo T^p-1.
    # Equality at a primitive p-th root is equivalent to a constant difference vector.
    def same(a,b):
        v=a-b
        assert np.all(v==v[...,:1])
    def prod(a,b,conjugate=False):
        out=np.zeros((a.shape[0],b.shape[1],p),dtype='int64')
        for i,j in itertools.product(range(p),repeat=2):
            out[:,:,(i-j if conjugate else i+j)%p]+=a[:,:,i]@b[:,:,j]
        return out
    J=np.zeros((q,p),dtype='int64')
    K=np.zeros((q,p),dtype='int64')
    for z in M:
        J[z]=c[plus[G,times[z,inv[G]]]].sum(0)
        a,b=G[:,None],G[None,:]
        K[z]=c[plus[plus[a,b],times[z,inv[times[a,b]]]]].sum((0,1))
    same(J[0],-c[0])
    kh=K[times[1:,1:]]
    T=prod(kh,c[times[1:]])
    same(T[:,0],-c[0])
    same(T[:,1:],q*J[neg[times[G[:,None],inv[G]]]]-c[0])
    C0=prod(kh,kh.transpose(1,0,2),True)
    same(C0,(q**3*np.eye(n,dtype='int64')-q**2-q-1)[:,:,None]*c[0])
    left=np.take_along_axis(kh,(np.arange(p)-tr[None,G,None])%p,axis=-1)
    C=prod(left,kh.transpose(1,0,2),True)
    # Build the two additive transforms from J independently of K.
    fr=times[M,inv[plus[1]]]
    g=J[times[fr[:,None],G]]
    g[neg[1]]=0
    h=-prod(c[times],g)
    rhs=-q*prod(c[times[1:,1:]],h[inv[G]])-(q+1)*c[0]
    same(C,rhs)
    same(C[:, :, (-np.arange(p))%p],C[neg[G][:,None]-1,neg[G]-1].transpose(1,0,2))
    print('order',q,'columns tested',n*n,'(5.8), (5.19a), reflection OK',flush=True)
    if q!=7:return
    # (5.23) in Z[T]/(Phi_p). Replace each C by q^2 C throughout.
    Phi=Poly([1]*p)
    F={(int(a),int(b)):Poly(C[a-1,b-1].tolist())%Phi for a in G for b in G}
    def bar(x):
        return Poly([int(x[0])]+[int(x[k]) for k in range(p-1,0,-1)])%Phi
    conj={k:bar(v) for k,v in F.items()}
    A=range(1,q)
    tot=Poly()
    # The two simultaneous dilations set m_1=n_1=1, costing n^2.
    for u,v,w,z in itertools.product(A,repeat=4):
        s=Poly()
        for a,b in itertools.product(A,repeat=2):
            aa=a*u%q; ab=a*v%q; ba=b*w%q; bb=b*z%q
            s+=F[a,b]*conj[aa,b]*F[aa,ba]*conj[ab,ba]*F[ab,bb]*conj[a,bb]
        s%=Phi
        tot+=(s*bar(s))%Phi
    trace=Poly()
    for s,t in itertools.product(A,repeat=2):
        H={(i,j):F[i,j]*conj[s*i%q,t*j%q]%Phi for i,j in itertools.product(A,repeat=2)}
        Gm={(i,j):sum(H[i,k]*bar(H[j,k]) for k in A)%Phi for i,j in itertools.product(A,repeat=2)}
        trace+=sum(Gm[i,j]*Gm[j,k]*Gm[k,i] for i,j,k in itertools.product(A,repeat=3))%Phi
    assert trace==tot
    print('order 7 averaged identity (5.23), both sides times q^24/n^2:',trace)
for pair in [(7,1),(7,2),(11,1),(11,2)]:check(*pair)
