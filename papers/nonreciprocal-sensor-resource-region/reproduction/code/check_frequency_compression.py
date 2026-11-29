#!/usr/bin/env python3
"""Finite diagnostics for response/noise interpolation with resource compression."""
from pathlib import Path
import json
import platform
import numpy as np


def response_noise(A,e,w):
    z=np.linalg.solve(A.T+1j*w*np.eye(len(e)),e)
    return np.vdot(z,e),float(2*np.vdot(z,z).real)


def entropy(C,Q):
    return float(np.trace(Q@np.linalg.solve(C,Q.T)))


def orthogonal_basis(vectors):
    X=np.column_stack(vectors)
    U,d,_=np.linalg.svd(X,full_matrices=True)
    rank=int(np.count_nonzero(d>1e-11*d[0]))
    return U[:,:rank],U[:,rank:]


def main():
    rng=np.random.default_rng(632194)
    trials=[]
    for n in [4,7,10,15]:
        for m in [1,2,3]:
            for include_static in [False,True]:
                for _ in range(5):
                    R=rng.normal(size=(n,n))
                    C=R@R.T+0.4*np.eye(n)
                    Z=rng.normal(size=(n,n))
                    Q=0.3*(Z-Z.T)
                    e=np.eye(n)[:,0]
                    A=(np.eye(n)+Q)@np.linalg.inv(C)
                    frequencies=list(np.exp(rng.uniform(-1,1,m)))
                    if include_static:
                        frequencies.append(0.)
                    vectors=[e]
                    for w in frequencies:
                        z=np.linalg.solve(A.T+1j*w*np.eye(n),e)
                        vectors.extend([z.real,z.imag])
                    U,V=orthogonal_basis(vectors)
                    k=U.shape[1]
                    C0=U.T@C@U;K=U.T@Q@U;e0=U.T@e
                    A0=(np.eye(k)+K)@np.linalg.inv(C0)
                    max_chi_error=0.;max_psd_error=0.
                    for w in frequencies:
                        chi,p=response_noise(A,e,w)
                        chi0,p0=response_noise(A0,e0,w)
                        max_chi_error=max(max_chi_error,abs(chi0-chi)/(1+abs(chi)))
                        max_psd_error=max(max_psd_error,abs(p0-p)/(1+p))
                    var=float(e@C@e);var0=float(e0@C0@e0)
                    h=float(np.trace(C)-var);h0=float(np.trace(C0)-var0)
                    sig=entropy(C,Q);sig0=entropy(C0,K)
                    deficit=float(sig-sig0)
                    if k<n:
                        B=U.T@C@V;D=V.T@C@V
                        Delta=D-B.T@np.linalg.solve(C0,B)
                        L=U.T@Q@V;N=V.T@Q@V
                        Rem=L-K@np.linalg.solve(C0,B)
                        Qbottom=np.column_stack([-L.T,N])
                        basis=np.column_stack([U,V]);Cfull=basis.T@C@basis
                        rhs=float(np.trace(Rem@np.linalg.solve(Delta,Rem.T))+
                                  np.trace(Qbottom@np.linalg.solve(Cfull,Qbottom.T)))
                    else:
                        rhs=0.
                    defect_error=abs(deficit-rhs)/(1+sig)
                    assert k<=min(n,1+2*m+int(include_static))
                    assert abs(np.dot(e0,e0)-1)<1e-9
                    assert max_chi_error<1e-7
                    assert max_psd_error<1e-7
                    assert abs(var0-var)<1e-7
                    assert h0<=h+1e-7
                    assert sig0<=sig+1e-7
                    assert np.linalg.eigvalsh(C0).min()>0
                    assert np.linalg.eigvals(A0).real.min()>0
                    assert defect_error<1e-7
                    trials.append(dict(n=n,m=m,static=include_static,k=k,
                        chi_error=max_chi_error,psd_error=max_psd_error,
                        variance_error=abs(var0-var),hidden_trace_drop=h-h0,
                        entropy_drop=deficit,entropy_deficit_identity_error=defect_error))
    # Singular compressed Q can allow entropy equality with nonzero covariance cross-block.
    C0=np.diag([1.,2.,3.]);B=np.array([[0.],[0.],[0.5]])
    C=np.block([[C0,B],[B.T,np.array([[2.]])]])
    K=np.array([[0.,0.7,0.],[-0.7,0.,0.],[0.,0.,0.]])
    Q=np.zeros((4,4));Q[:3,:3]=K
    equality_error=abs(entropy(C,Q)-entropy(C0,K))
    assert equality_error<1e-12
    report=dict(status='passed',seed=632194,
        meaning='Finite diagnostics only, not a proof or novelty audit.',
        environment=dict(python=platform.python_version(),numpy=np.__version__),
        trial_count=len(trials),
        strict_reductions=sum(t['k']<t['n'] for t in trials),
        maximum_response_relative_error=max(t['chi_error'] for t in trials),
        maximum_noise_spectrum_relative_error=max(t['psd_error'] for t in trials),
        maximum_variance_error=max(t['variance_error'] for t in trials),
        maximum_entropy_deficit_identity_relative_error=max(t['entropy_deficit_identity_error'] for t in trials),
        singular_Q_equality_nonzero_B=dict(error=equality_error,C=C.tolist(),Q=Q.tolist(),kept_coordinates=3),
        trials=trials)
    Path(__file__).with_name('frequency_compression_results.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('trials','singular_Q_equality_nonzero_B')},indent=2))


if __name__=='__main__':
    main()
