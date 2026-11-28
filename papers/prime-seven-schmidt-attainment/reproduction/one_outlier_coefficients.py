import os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
import json

d=7
idx=np.arange(d*d).reshape(d,d)
shifts=np.array([np.roll(idx,(-a,-c),(0,1)) for a in range(d) for c in range(d)])
back=np.array([np.argsort(x.ravel()) for x in shifts])

def full_f(A,gradient=False):
    z=A.ravel();w=z[shifts].reshape(d*d,d*d)
    T=np.fft.fft2((z[None,:]*w.conj()).reshape(d*d,d,d),axes=(-2,-1))
    val=np.sum(abs(T)**4).real/(d*d)
    if not gradient:return float(val)
    GB=4*np.fft.ifft2(T*abs(T)**2,axes=(-2,-1)).reshape(d*d,d*d)
    G=(GB*w).sum(axis=0)+np.take_along_axis(GB.conj()*z[None,:],back,axis=1).sum(axis=0)
    return float(val),G.reshape(d,d)

def coefficients(u):
    R=np.outer(u,u.conj());I=np.eye(d)
    Ir=I.ravel();Rr=R.ravel()
    Is=Ir[shifts];Rs=Rr[shifts]
    B=[I[None,:,:]*Is,I[None,:,:]*Rs.conj()+R[None,:,:]*Is,R[None,:,:]*Rs.conj()]
    T=[np.fft.fft2(x,axes=(-2,-1)) for x in B]
    S=[sum(T[j]*T[k-j] for j in range(3) if 0<=k-j<3) for k in range(5)]
    C=np.array([sum(np.sum(S[j]*S[k-j].conj()) for j in range(5) if 0<=k-j<5).real/(d*d) for k in range(9)])
    return C

def main():
    rng=np.random.default_rng(202611282)
    u=np.zeros(d,complex);u[0]=1
    C0=coefficients(u)
    print('stabilizer',C0)
    rows=[]
    for k in range(2000):
        u=rng.normal(size=d)+1j*rng.normal(size=d);u/=np.linalg.norm(u)
        C=coefficients(u);delta=C0-C
        b=np.array([delta[4],delta[4]-delta[5]/4,delta[4]-delta[5]/2+delta[6]/6,delta[4]-3*delta[5]/4+delta[6]/2-delta[7]/4,sum(delta[k]*(-1)**k for k in range(4,9))])
        rows.append({'c':C.tolist(),'bernstein':b.tolist(),'dS':delta[4]/12,'ratio5':delta[5]/delta[4],'delta':delta.tolist()})
    print('min Bernstein',np.array([x['bernstein'] for x in rows]).min(axis=0))
    print('max ratio5',max(x['ratio5'] for x in rows))
    for k in [0,1,2]:print(rows[k])
    (Path(__file__).resolve().parent/'one_outlier_coefficients.json').write_text(json.dumps(rows,indent=2)+'\n')

if __name__=='__main__':main()
