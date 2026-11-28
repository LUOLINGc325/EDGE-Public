"""Exact counting matrices for a five-copy rank-one orientation inequality."""
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
from itertools import product,combinations_with_replacement
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
import json

def main(d=7):
    n=5
    orbit=list(combinations_with_replacement(range(d),n));indices={s:i for i,s in enumerate(orbit)}
    points=np.array(list(product(range(d),repeat=n)),dtype=np.int64)
    oi=np.array([indices[tuple(sorted(x))] for x in points]);counts=np.bincount(oi)
    v=np.array([1,0,1,-1,-1]);w=np.array([0,1,1,-1,-1])
    def reflect(X,a):
        return (X-2*pow(int(a@a)%d,-1,d)*(X@a)[:,None]*a[None,:])%d
    def counted(X):
        y=np.array([indices[tuple(sorted(x))] for x in X])
        return np.bincount(oi*len(orbit)+y,minlength=len(orbit)**2).reshape(len(orbit),len(orbit))
    C=counted(reflect(points,v));CT=counted(reflect(reflect(points,w),v))
    norm=np.sqrt(counts[:,None]*counts[None,:])
    A=C/norm;B=(CT+CT.T)/(2*norm)
    assert np.max(abs(A-A.T))<1e-13
    q,V=eigh(np.eye(len(orbit))-A)
    keep=q>1e-9
    T=V[:,keep]/np.sqrt(q[keep])[None,:]
    R=T.T@(np.eye(len(orbit))-B)@T
    e=eigh(R,eigvals_only=True)
    print('d',d,'dim',len(orbit),'nullity',sum(~keep),'null_resid',np.max(abs((np.eye(len(orbit))-B)@V[:,~keep])),'maxratio',e[-1],flush=True)
    print('top',e[-15:],flush=True)
    out=Path(__file__).resolve().parent
    np.savez(out/f'reflection_matrices_d{d}.npz',C=C,CT=CT,counts=counts,orbits=np.array(orbit),eigenvalues=e)
    (out/f'reflection_bound_d{d}.json').write_text(json.dumps({'d':d,'symmetric_dimension':len(orbit),'kernel_dimension':int(sum(~keep)),'largest_generalized_eigenvalue':float(e[-1]),'diagonalization_is_only_floating_point':True},indent=2)+'\n')

if __name__=='__main__':
    import sys
    main(int(sys.argv[1]) if len(sys.argv)>1 else 7)
