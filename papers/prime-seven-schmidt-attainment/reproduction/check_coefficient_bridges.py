"""Numerical cross-checks of independently derived identities; not the proof."""
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
from pathlib import Path
import numpy as np
import json
from one_outlier_coefficients import coefficients,full_f,d

def main():
    z=np.load(Path(__file__).resolve().parent/'reflection_matrices_d7.npz')
    C,T,orbs=z['C'],z['CT'],z['orbits']
    omega=np.exp(2j*np.pi/d);J=np.arange(d);w=[]
    for a in range(d):
        for b in range(d):
            W=np.zeros((d,d),complex)
            W[(J+a)%d,J]=omega**((b*J+pow(2,-1,d)*a*b)%d)
            w.append(W)
    w=np.array(w);rng=np.random.default_rng(202611284)
    rows=[]
    for k in range(40):
        u=rng.normal(size=d)+1j*rng.normal(size=d);u/=np.linalg.norm(u)
        R=np.outer(u,u.conj());chi=np.einsum('i,gij,j->g',u.conj(),w,u)
        r=abs(chi)**2;S=np.sum(r*r);q=S/d
        sigma=sum(r[i]*(W@R@W.conj().T) for i,W in enumerate(w))/d
        m=np.prod(u[orbs],axis=1)
        qr=np.vdot(m,C@m).real;tr=np.vdot(m,T@m).real
        cc=coefficients(u)
        c1=8*np.vdot(u,sigma@sigma@u).real;c3=48*q+8*tr
        errors={'q':abs(q-qr),'c1':abs(c1-cc[7]),'c3':abs(c3-cc[5]),'c4':abs(cc[4]-(58+12*S)),
                'fidelity':abs(np.vdot(u,sigma@u).real-q),'c0':abs(cc[8]-q*q)}
        assert max(errors.values())<1e-10
        assert 1-tr <= (9/4)*(1-q)+1e-12
        assert cc[6] <= 28*q+1e-12
        assert 56-cc[5] <= 80*(1-q)+1e-12
        assert 8-cc[7] <= 16*(1-q)+1e-12
        e=np.zeros(d,complex);e[0]=1;cb=coefficients(e)
        bound_checks=[]
        for x in [.01,.1,.25,.5,.75,1]:
            gap=np.polynomial.polynomial.polyval(-x,cb-cc)
            lower=(12*d-67)*x**4*(1-q)
            assert gap>=lower-1e-10
            direct=full_f(np.eye(d)-x*np.outer(e,e.conj()))-full_f(np.eye(d)-x*R)
            assert abs(direct-gap)<1e-9
            bound_checks.append({'x':x,'gap':gap,'lower':lower,'direct_gap':direct})
        rows.append({'seed_index':k,'q':q,'t':tr,'errors':errors,'gap_checks':bound_checks})
    result={'scope':'40 numerical identity bridges including c2<=28q and 240 finite-gap diagnostics at analytic constant 17; exact proof is separate',
            'passed':True,'rows':rows,'uses_floating_point':True}
    (Path(__file__).resolve().parent/'coefficient_bridge_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print('PASS',len(rows),'identity bridges',len(rows)*6,'gap checks','max identity residual',max(max(x['errors'].values()) for x in rows))

if __name__=='__main__':main()
