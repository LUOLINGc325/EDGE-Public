#!/usr/bin/env python3
"""Reproduce the new covariance expansion and design formulas.

Floating point experiments are diagnostics. exact_scalar_certificate() separately
uses rational arithmetic for a finite-parameter Neumann certificate.
"""
from pathlib import Path
import json
import numpy as np
import scipy.linalg as la
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]

def lyap(a, q):
    return la.solve_continuous_lyapunov(a, -q)

def setup(M,D,A,B,H,C,G,Q,O,debit):
    n,p=G.shape
    mi,ai,ci=la.inv(M),la.inv(A),la.inv(C)
    S=H-G@ci@G.T
    a0=np.block([[np.zeros((n,n)),np.eye(n)],[-mi@S,-mi@D]])
    a1=np.block([[np.zeros((n,n)),np.zeros((n,n))],[np.zeros((n,n)),mi@debit]])
    f=np.block([[np.zeros((p,p)),np.eye(p)],[-ai@C,-ai@B]])
    j=np.block([[np.zeros((n,p)),np.zeros((n,p))],[mi@G,np.zeros((n,p))]])
    e=np.block([[np.zeros((p,n)),-ci@G.T],[np.zeros((p,n)),np.zeros((p,n))]])
    nn=np.block([[np.zeros((p,p)),np.zeros((p,p))],[np.zeros((p,p)),ai@Q@ai.T]])
    w=la.block_diag(np.zeros((n,n)),O.T@O)
    z0=lyap(f,nn)
    r0=-j@z0@la.inv(f).T
    p0=lyap(a0,j@r0.T+r0@j.T)
    r1=-(a0@r0+p0@e.T)@la.inv(f).T
    p1=lyap(a0,a1@p0+p0@a1.T+j@r1.T+r1@j.T)
    return dict(a0=a0,a1=a1,f=f,j=j,e=e,nn=nn,w=w,z0=z0,r0=r0,p0=p0,r1=r1,p1=p1)

def full_cov(s,delta):
    a=np.block([[s['a0']+delta*s['a1'],s['j']],[s['e'],s['f']/delta]])
    ns=s['a0'].shape[0]
    q=la.block_diag(np.zeros((ns,ns)),s['nn']/delta**2)
    cv=lyap(a,q)
    return cv[:ns,:ns], float(np.max(la.eigvals(a).real)),float(la.norm(a@cv+cv@a.T+q)/max(1,la.norm(q)))

def diagonal_formula(s,M,A,C,G,Q,O,Dparts):
    y=lyap(s['a0'].T,s['w'])
    n,p=G.shape
    al,be=[],[]
    for i in range(p):
        gi=G[:,i:i+1]
        hi=np.vstack([np.zeros((n,1)),la.solve(M,gi)])
        ei=np.vstack([np.zeros((n,1)),-gi/C[i,i]])
        ki=np.block([[np.zeros((n,n)),np.zeros((n,n))],[np.zeros((n,n)),la.solve(M,Dparts[i])]])
        li=Q[i,i]/(2*C[i,i]**3)*s['a0']@hi+s['p0']@ei/C[i,i]
        al.append(float(np.trace(y@(ki@s['p0']+s['p0']@ki.T+hi@li.T+li@hi.T))))
        be.append(float(Q[i,i]*A[i,i]/(2*C[i,i]**2)*la.norm(O@la.solve(M,gi))**2))
    return np.array(al),np.array(be)

def numeric_checks():
    rng=np.random.default_rng(264436)
    entries=[]
    for case in range(24):
        n=1+case%3; p=1+(case//3)%4
        G=rng.uniform(.05,.3,(n,p))
        # Physical grounding margin; hidden nodes have no inductive interedges.
        C=np.diag(G.sum(axis=0)+rng.uniform(1,2,p))
        H=np.diag(G.sum(axis=1)+rng.uniform(1,2,n))
        if n>1:
            for i in range(n-1):
                H[i,i]+=.2;H[i+1,i+1]+=.2;H[i,i+1]-=.2;H[i+1,i]-=.2
        M=np.diag(rng.uniform(.7,1.4,n));D=np.diag(rng.uniform(.25,.6,n))
        A=np.diag(rng.uniform(.7,1.3,p));Q=np.diag(rng.uniform(.5,1.5,p))
        O=rng.normal(size=(min(n,2),n))
        b=rng.uniform(.4,1.4,p);B=np.diag(b)
        Dparts=[np.eye(n)/n for _ in range(p)]
        debit=sum((b[i]*Dparts[i] for i in range(p)),np.zeros((n,n)))
        s=setup(M,D,A,B,H,C,G,Q,O,debit)
        al,be=diagonal_formula(s,M,A,C,G,Q,O,Dparts)
        slope=float(np.trace(s['w']@s['p1']))
        formula=float(al@b+be@(1/b))
        err=abs(slope-formula)
        assert err<1e-9*max(1,abs(slope))
        row={'case':case,'n':n,'p':p,'slope':slope,'formula':formula,'slope_error':err,'samples':[]}
        delta_max=min(.02,.2*float(np.min(la.eigvalsh(D)))/max(1,la.norm(debit)))
        for delta in [delta_max,delta_max/2,delta_max/4]:
            pp,stability,res=full_cov(s,delta)
            cost=float(np.trace(s['w']@pp));j0=float(np.trace(s['w']@s['p0']))
            rem=cost-j0-delta*slope
            assert stability<0
            assert res<1e-7
            row['samples'].append({'delta':delta,'cost':cost,'remainder_over_delta2':rem/delta**2,'residual':res})
        ratios=[abs(x['remainder_over_delta2']) for x in row['samples']]
        assert max(ratios)<2*max(min(ratios),1e-3)
        entries.append(row)
    # Noncommuting SPD hidden damping: matrix formula for an isotropic block.
    matrix_cases=[]
    for case in range(12):
        n=2;p=2+case%2
        G=rng.uniform(.05,.2,(n,p));M=np.diag([1.,1.2]);D=np.diag([.3,.4])
        H=np.diag(G.sum(axis=1)+1.);C=2*np.eye(p);A=.8*np.eye(p);Q=1.3*np.eye(p)
        T=rng.normal(size=(p,p));B=T@T.T/p+.4*np.eye(p);O=np.array([[1.,.3],[.2,1.]])
        debit=np.trace(B)*np.eye(n)/n
        s=setup(M,D,A,B,H,C,G,Q,O,debit)
        y=lyap(s['a0'].T,s['w']);k0=np.vstack([np.zeros((n,p)),la.solve(M,G)])
        t0=np.vstack([np.zeros((n,p)),G]);v=1.3/(2*2**3)*s['a0']@k0-s['p0']@t0/2**2
        debitunit=np.block([[np.zeros((n,n)),np.zeros((n,n))],[np.zeros((n,n)),la.solve(M,np.eye(n)/n)]])
        acal=2*np.trace(y@debitunit@s['p0'])*np.eye(p)+v.T@y@k0+k0.T@y@v
        bcal=1.3*.8/(2*2**2)*k0.T@s['w']@k0
        pred=float(np.trace(acal@B)+np.trace(bcal@la.inv(B)))
        actual=float(np.trace(s['w']@s['p1']))
        assert abs(pred-actual)<1e-9*max(1,abs(actual))
        matrix_cases.append({'case':case,'p':p,'slope':actual,'matrix_formula':pred,'error':abs(pred-actual),'bcal_min_eigenvalue':float(la.eigvalsh(bcal)[0]),'commutator_norm':float(la.norm(B@(G.T@G)-(G.T@G)@B))})
    return {'diagonal_networks':entries,'noncommuting_matrix_designs':matrix_cases}

def exact_scalar_certificate():
    # m=a=q=k=1, h=c=2, retained conductance g=1; B=b=1.
    # Entries in P/R/Zhat coordinates, symmetric matrices use their upper triangles.
    r=sp.Rational
    a0=sp.Matrix([[0,1],[-r(3,2),-1]])
    a1=sp.Matrix([[0,0],[0,1]])
    f=sp.Matrix([[0,1],[-2,-1]])
    j=sp.Matrix([[0,0],[1,0]])
    e=sp.Matrix([[0,-r(1,2)],[0,0]])
    nn=sp.Matrix([[0,0],[0,1]])
    def unpack(v):
        return sp.Matrix([[v[0],v[1]],[v[1],v[2]]]),sp.Matrix(2,2,v[3:7]),sp.Matrix([[v[7],v[8]],[v[8],v[9]]])
    def pack(p,rr,z):
        return sp.Matrix([p[0,0],p[0,1],p[1,1],*list(rr),z[0,0],z[0,1],z[1,1]])
    def ops(v):
        p,rr,z=unpack(v)
        z2=sp.zeros(2)
        return (pack(a0*p+p*a0.T+j*rr.T+rr*j.T,rr*f.T+j*z,f*z+z*f.T),
                pack(a1*p+p*a1.T,a0*rr+p*e.T,z2),
                pack(z2,a1*rr,e*rr+rr.T*e.T))
    cols=[ops(sp.eye(10)[:,i]) for i in range(10)]
    L=[sp.Matrix.hstack(*[col[k] for col in cols]) for k in range(3)]
    L0inv=L[0].inv();v0=L0inv*pack(sp.zeros(2),sp.zeros(2),-nn)
    T1,T2=L0inv*L[1],L0inv*L[2]
    v1=-T1*v0
    norm=lambda a:max(sum(abs(a[i,jj]) for jj in range(a.cols)) for i in range(a.rows))
    k1,k2=norm(T1),norm(T2)
    vnorm=max(abs(x) for x in v0)
    # Choose a small rational delta for a genuine exact certificate.
    delta=r(1,1000);ee=delta*k1+delta**2*k2
    assert ee<1
    Cbound=(k2+(k1+delta*k2)**2/(1-ee))*vnorm
    vv=(L[0]+delta*L[1]+delta**2*L[2]).inv()*pack(sp.zeros(2),sp.zeros(2),-nn)
    remainder=abs(vv[2]-v0[2]-delta*v1[2])
    assert remainder<=delta**2*Cbound
    assert v0[2]==r(1,8)
    # alpha=1/32, beta=1/8, first-order cost at b=1 is 5/32.
    assert v1[2]==r(5,32)
    return {'arithmetic':'exact rational SymPy, max-coordinate induced infinity norm','delta':str(delta),'kappa1':str(k1),'kappa2':str(k2),'e_delta':str(ee),'u0_norm':str(vnorm),'cost0':str(v0[2]),'cost1':str(v1[2]),'exact_cost':str(vv[2]),'absolute_remainder':str(remainder),'certified_remainder_bound':str(delta**2*Cbound),'certificate_passed':True,'operator_dimension':10,'notes':'The induced norm differs from the paper default; the arbitrary-norm variant uses dual output norm 1.'}

def exact_uniform_design_certificate():
    r=sp.Rational;b=sp.Symbol('b',positive=True)
    a0=sp.Matrix([[0,1],[-r(3,2),-1]])
    a1=sp.Matrix([[0,0],[0,b]])
    f=sp.Matrix([[0,1],[-2,-b]])
    j=sp.Matrix([[0,0],[1,0]])
    e=sp.Matrix([[0,-r(1,2)],[0,0]])
    nn=sp.Matrix([[0,0],[0,1]])
    def unpack(v):
        return sp.Matrix([[v[0],v[1]],[v[1],v[2]]]),sp.Matrix(2,2,v[3:7]),sp.Matrix([[v[7],v[8]],[v[8],v[9]]])
    def pack(p,rr,z):
        return sp.Matrix([p[0,0],p[0,1],p[1,1],*list(rr),z[0,0],z[0,1],z[1,1]])
    def ops(v):
        p,rr,z=unpack(v);z2=sp.zeros(2)
        return (pack(a0*p+p*a0.T+j*rr.T+rr*j.T,rr*f.T+j*z,f*z+z*f.T),
                pack(a1*p+p*a1.T,a0*rr+p*e.T,z2),
                pack(z2,a1*rr,e*rr+rr.T*e.T))
    cols=[ops(sp.eye(10)[:,i]) for i in range(10)]
    L=[sp.Matrix.hstack(*[col[k] for col in cols]) for k in range(3)]
    Li=L[0].inv();T1=(Li*L[1]).applyfunc(sp.cancel);T2=(Li*L[2]).applyfunc(sp.cancel)
    v0=(Li*pack(sp.zeros(2),sp.zeros(2),-nn)).applyfunc(sp.cancel)
    v1=(-T1*v0).applyfunc(sp.cancel)
    assert sp.simplify(v1[2]-b/32-1/(8*b))==0
    assert sp.simplify(v1[2]-r(1,8)-(b-2)**2/(32*b))==0
    def laurent_bound(expr):
        total=0
        for term in sp.Add.make_args(sp.expand(sp.cancel(expr))):
            co,ex=term.as_coeff_exponent(b)
            assert not co.has(b) and ex.is_integer
            total+=abs(co)*(3**ex if ex>=0 else 1)
        return total
    norm_bound=lambda t:max(sum(laurent_bound(t[i,jj]) for jj in range(t.cols)) for i in range(t.rows))
    k1,k2=norm_bound(T1),norm_bound(T2);u=max(laurent_bound(x) for x in v0)
    delta=r(1,10000);ee=delta*k1+delta**2*k2
    assert ee<1
    cc=(k2+(k1+delta*k2)**2/(1-ee))*u
    order_gap=r(1,32)
    assert 2*delta*cc<order_gap
    return {'arithmetic':'exact rational Laurent coefficient bound, 1 <= b <= 3','delta_max':str(delta),'kappa1_uniform_bound':str(k1),'kappa2_uniform_bound':str(k2),'u0_uniform_bound':str(u),'e_delta_bound':str(ee),'uniform_covariance_remainder_bound':str(cc*delta**2),'global_design_regret_bound':str(2*cc*delta**2),'first_order_objective':'b/32 + 1/(8b)','surrogate_minimizer':'2','exact_gap_identity':'f(b)-f(2)=(b-2)^2/(32b)','b2_strictly_better_than_b1_certified':True,'true_physical_budget':'retained conductance 1-delta*b; hidden conductance delta*b; sum exactly 1','domain':'1 <= b <= 3; 0 < delta <= 1/10000','certificate_passed':True}

if __name__=='__main__':
    result={'numeric':numeric_checks(),'exact':exact_scalar_certificate(),'uniform_design':exact_uniform_design_certificate()}
    (ROOT/'results').mkdir(exist_ok=True)
    (ROOT/'results/resource_design_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'diagonal_networks':len(result['numeric']['diagonal_networks']),'noncommuting_matrix_designs':len(result['numeric']['noncommuting_matrix_designs']),'exact_certificate':result['exact'],'uniform_design':result['uniform_design']},indent=2))
