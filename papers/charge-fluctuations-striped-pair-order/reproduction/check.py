"""Finite checks, not an asymptotic proof. Python 3.10+, NumPy, SciPy."""
import json, itertools
import numpy as np
import scipy.sparse as sp
from scipy.special import logsumexp
from scipy.integrate import quad

def car(n):
    a=[]
    for i in range(n):
        mask=1<<i
        js=[j for j in range(1<<n) if j&mask]
        a.append(sp.csr_matrix(([(-1)**((j&(mask-1)).bit_count()) for j in js],
                                ([j-mask for j in js],js)),shape=(1<<n,)*2,dtype=complex))
    return a

def projection_checks():
    c=car(8)
    basis=np.array([j for j in range(256) if j.bit_count()==4])
    def small(op):
        return op[basis][:,basis].toarray().real
    q=np.array([(c[i].T@c[i]+c[i+4].T@c[i+4]).diagonal()[basis].real-1 for i in range(4)]).T
    h0=-sum(t*small(c[i+s].T@c[(i+1)%4+s]+c[(i+1)%4+s].T@c[i+s])
             for i,t in enumerate([1,-.2,1.3,.4]) for s in (0,4))
    rng=np.random.default_rng(712)
    rows=[]
    for U,beta in itertools.product([.4,2.,8.],[.75,3.,12.]):
        H=h0+np.diag(U*(q*q).sum(1)/2)
        en,ev=np.linalg.eigh(H)
        logz=logsumexp(-beta*en)
        diag=(ev**2)@np.exp(-beta*en-logz)
        for j in range(4):
            f=rng.normal(size=4)
            z=q@f
            lm=logsumexp(z,b=diag)
            # u(t)=(t/beta-1/2)*f. The trace proof bounds the norm error
            # by the exact Hermitian correction integrated over this ramp.
            cost=quad(lambda t: np.linalg.norm(h0*(np.cosh((z[:,None]-z[None,:])*t)-1),2),-.5,.5,epsabs=1e-10)[0]*beta
            pressure=logsumexp(-beta*np.linalg.eigvalsh(H-np.diag(z/beta)))-logz
            bound=(f@f)/(2*U*beta)
            rows.append([bound-pressure,pressure+cost-lm])
    mins=np.min(rows,axis=0)
    assert min(mins)>-1e-9
    return dict(tests=len(rows),min_pressure_slack=mins[0],min_trace_slack=mins[1])

def mixer_checks():
    m=3
    c=car(2*m)
    pairs=[c[i+1]@c[i] for i in range(0,2*m,2)]
    weights=[1.,-.25,-.75]
    z=sum(weights[i//2]*(c[i].T@c[i]) for i in range(2*m))/(2*m)
    a=car(4*m)
    Z=(sp.kron(z,sp.eye(4**m))+sp.kron(sp.eye(4**m),z))/2
    rng=np.random.default_rng(43)
    errors=[]; truth=[]
    for trial in range(12):
        psi=np.zeros(4**m,complex)
        inds=[i for i in range(4**m) if i.bit_count()==2+2*(trial%2)]
        psi[inds]=rng.normal(size=len(inds))+1j*rng.normal(size=len(inds))
        psi/=np.linalg.norm(psi)
        w=np.kron(psi,psi)
        U=np.array([op@psi for op in pairs]).T
        V=np.array([op@(z@psi) for op in pairs]).T
        C,W,D=U.conj().T@U,V.conj().T@V,V.conj().T@U
        for j,k in itertools.combinations(range(m),2):
            expected=(W[j,k]*C[k,j]).real+(abs(D[j,k])**2+abs(D[k,j])**2)/2
            actual=0
            for phases in itertools.product([1,1j],repeat=2):
                out=Z@w
                for i,ph in zip((j,k),phases):
                    for l in (2*i,2*i+1):
                        phase=ph**((-1)**l)
                        hop=phase*(a[l].T@a[l+2*m])
                        out=(hop+hop.conj().T)@out
                actual+=np.vdot(Z@w,out)/4
            errors.append(abs(actual-expected))
            truth.append(abs(expected))
    assert min(truth)>1e-12 and max(errors)<1e-12
    return dict(tests=len(errors),min_nonzero_abs=min(truth),max_nonzero_abs=max(truth),max_joint_offdiagonal_error=max(errors))
print(json.dumps(dict(half_filled=projection_checks(),two_copy=mixer_checks()),indent=2))
