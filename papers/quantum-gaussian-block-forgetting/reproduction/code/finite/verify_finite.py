#!/usr/bin/env python3
"""Finite transcription checks for the Gaussian block-forgetting continuation.

This is a numerical/symbolic diagnostic. It does not establish any infinite-
dimensional, continuum, uniform-horizon or diamond-norm optimization theorem.
The random-input distances below are LOWER bounds on diamond distance.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from pathlib import Path
import platform

import numpy as np
import scipy
from scipy.special import zeta
import sympy as sp

SEED = 202611291915
TOL = 2e-10
CHECKS: list[dict] = []
DETAILS: dict = {}


def check(name: str, condition: bool, **details):
    CHECKS.append({"name": name, "passed": bool(condition), **details})


def near(name: str, observed, expected, tolerance=TOL, **details):
    err = float(np.max(np.abs(np.asarray(observed) - np.asarray(expected))))
    check(name, err <= tolerance, maximum_absolute_error=err,
          tolerance=tolerance, **details)


def signs(n):
    return np.array(list(itertools.product([1., -1.], repeat=n)))


def multiplier(A, T):
    zz = signs(len(T))
    d = zz[:, None, :] - zz[None, :, :]
    s = zz[:, None, :] + zz[None, :, :]
    damp = np.einsum("abi,ij,abj->ab", d, A, d)
    phase = np.einsum("abi,ij,abj->ab", s, T, d)
    return np.exp(-damp/2 + 1j*phase)


def hermitian_trace_norm(X):
    return float(np.sum(np.abs(np.linalg.eigvalsh((X+X.conj().T)/2))))


def density_output(F, psi, refdim=1):
    d = len(F)
    rho = np.outer(psi, psi.conj()).reshape(d, refdim, d, refdim)
    return (rho * F[:, None, :, None]).reshape(d*refdim, d*refdim)


def kappa(C):
    return float(np.max(np.linalg.norm(signs(len(C)) @ C, axis=1)))


def comparison_constants(v, S):
    a = v/2
    r = v/2 - 2*S*S/v
    assert r > 0
    K2 = 4/r + 1/(a*r) + 2*S*S/(a*a*r*r)
    return a, r, K2


def kron_all(items):
    out = np.array([[1.]], dtype=complex)
    for item in items:
        out = np.kron(out, item)
    return out


def observable(n, idxs):
    Y = np.array([[0, -1j], [1j, 0]])
    return kron_all([Y if i in idxs else np.eye(2) for i in range(n)])


def symbolic_checks():
    x, u, w, a = sp.symbols("x u w a", real=True, positive=True)
    expression = -a*((x-u)**2+(x-w)**2)
    desired = -2*a*(x-(u+w)/2)**2-a*(u-w)**2/2
    diff = sp.expand(expression-desired)
    check("symbolic_measurement_square_completion", diff == 0,
          residual=str(diff))
    v = sp.symbols("v", positive=True, real=True)
    t12, t13, t23 = sp.symbols("t12 t13 t23", real=True)
    d1, d2, d3 = sp.symbols("d1 d2 d3", real=True)
    T = sp.Matrix([[0,t12,t13],[0,0,t23],[0,0,0]])
    d = sp.Matrix([d1,d2,d3])
    R = (v-a)*sp.eye(3)-T.T*T/a
    diff = sp.expand(-a*(d.T*d)[0]/2-(d.T*T.T*T*d)[0]/(2*a)
                     -(d.T*R*d)[0]/2+v*(d.T*d)[0]/2)
    check("symbolic_total_dephasing_cancellation", diff == 0,
          residual=str(diff))
    base = sp.symbols("base", real=True)
    theta = sp.pi/4
    # F for |0+> has rho_01 = exp(-2v) exp(i theta)/2.
    rho = sp.Matrix([[sp.Rational(1,2),sp.exp(-2*v)*sp.exp(sp.I*theta)/2],
                     [sp.exp(-2*v)*sp.exp(-sp.I*theta)/2,sp.Rational(1,2)]])
    Y = sp.Matrix([[0,-sp.I],[sp.I,0]])
    ey = sp.simplify(sp.trace(rho*(-Y)))
    target = sp.exp(-2*v)/sp.sqrt(2)
    residual = sp.simplify(sp.expand_complex(ey-target))
    check("symbolic_negative_Y_sign", residual == 0,
          expectation=str(ey), target=str(target), residual=str(residual))


def quadrature_checks(rng):
    from numpy.polynomial.hermite import hermgauss
    nodes, weights = hermgauss(64)
    records = []
    for n in [1,2,3,4,6]:
        T = np.triu(rng.uniform(-.11,.11,(n,n)),1)
        S = max(float(np.linalg.norm(T,2)), .05)
        v = 2*S+.7
        a,r,_ = comparison_constants(v,S)
        R = v*np.eye(n)-a*np.eye(n)-T.T@T/a
        zz = signs(n)
        F = multiplier(v*np.eye(n),T)
        maxerr = 0.
        samples = min(80,len(zz)**2)
        choices = [(i,j) for i in range(len(zz)) for j in range(len(zz))]
        if len(choices) > samples:
            choices = [choices[k] for k in rng.choice(len(choices),samples,replace=False)]
        for ii,jj in choices:
            d = zz[ii]-zz[jj]
            s = zz[ii]+zz[jj]
            td = T@d
            value = math.exp(-a*float(d@d)/2)
            for k in range(n):
                x = s[k]/2 + nodes/math.sqrt(2*a)
                integral = np.sum(weights*np.exp(1j*2*td[k]*x))/math.sqrt(math.pi)
                value *= integral
            value *= math.exp(-float(d@R@d)/2)
            maxerr = max(maxerr,abs(value-F[ii,jj]))
            near("weak_measurement_quadrature_entry",value,F[ii,jj],
                 n=n,row=int(ii),column=int(jj))
        check("residual_phase_covariance_floor",float(np.linalg.eigvalsh(R)[0])>=r-TOL,
              n=n,observed_minimum=float(np.linalg.eigvalsh(R)[0]),floor=r)
        # Gaussian density normalization is checked independently by quadrature.
        near("measurement_density_normalization",np.sum(weights)/math.sqrt(math.pi),1.,n=n)
        records.append({"n":n,"sampled_entries":len(choices),"max_error":maxerr})
    DETAILS["quadrature"]={"hermite_order":64,"records":records}


def generic_channel_checks(rng):
    records = []
    for n in range(2,7):
      for family in range(3):
        T = np.triu(rng.uniform(-.075,.075,(n,n)),1)
        cut = n//2
        T0 = T.copy()
        T0[:cut,cut:] = 0.
        S = max(float(np.linalg.norm(T,2)),float(np.linalg.norm(T0,2)))+.025
        v = 2*S+.35
        A = v*np.eye(n)
        G = A+1j*(T-T.T)
        F,F0 = multiplier(A,T),multiplier(A,T0)
        near("schur_multiplier_hermitian",F,F.conj().T,n=n,family=family)
        near("trace_preservation_diagonal",np.diag(F),np.ones(2**n),n=n,family=family)
        eigG = float(np.linalg.eigvalsh(G)[0])
        eigF = float(np.linalg.eigvalsh(F)[0])
        check("gram_positive",eigG>=-TOL,n=n,family=family,minimum_eigenvalue=eigG)
        check("choi_positive_on_diagonal_support",eigF/(2**n)>=-TOL,n=n,family=family,
              normalized_choi_minimum_on_support=eigF/(2**n),
              note="The normalized Schur Choi matrix is isometric to F/d on |i,i>, with zeros off that support.")
        C=T-T0
        kap=kappa(C)
        a,r,K2 = comparison_constants(v,S)
        R = v*np.eye(n)-a*np.eye(n)-T.T@T/a
        R0 = v*np.eye(n)-a*np.eye(n)-T0.T@T0/a
        upper1sq=4*kap*kap/r+np.linalg.norm(C,"fro")**2/(a*r)+np.linalg.norm(R-R0,"fro")**2/(2*r*r)
        upper2sq=4*kap*kap/r+(1/(a*r)+2*S*S/(a*a*r*r))*np.linalg.norm(C,"fro")**2
        check("comparison_constant_chain",upper1sq<=upper2sq+TOL and upper2sq<=K2*kap*kap+TOL,
              n=n,family=family,first=float(upper1sq),second=float(upper2sq),third=K2*kap*kap)
        check("rademacher_frobenius_bound",np.linalg.norm(C,"fro")**2<=kap*kap+TOL,
              n=n,family=family)
        avg = float(np.mean(np.sum((signs(n)@C)**2,axis=1)))
        near("rademacher_frobenius_identity",avg,np.linalg.norm(C,"fro")**2,n=n,family=family)
        bound=min(2.,math.sqrt(max(0.,float(upper1sq))))
        maxdist=0.
        for refdim in [1,2]:
          for sample in range(2):
            psi=rng.normal(size=(2**n)*refdim)+1j*rng.normal(size=(2**n)*refdim)
            psi/=np.linalg.norm(psi)
            out=density_output(F,psi,refdim)
            out0=density_output(F0,psi,refdim)
            near("reference_output_hermitian",out,out.conj().T,n=n,family=family,reference_dimension=refdim,sample=sample)
            near("reference_output_trace_one",np.trace(out),1.,n=n,family=family,reference_dimension=refdim,sample=sample)
            mineig=float(np.linalg.eigvalsh((out+out.conj().T)/2)[0])
            check("reference_output_positive",mineig>=-TOL,n=n,family=family,reference_dimension=refdim,sample=sample,minimum_eigenvalue=mineig)
            dist=hermitian_trace_norm(out-out0)
            maxdist=max(maxdist,dist)
            check("random_input_distance_below_uniform_bound",dist<=bound+TOL,n=n,family=family,
                  reference_dimension=refdim,sample=sample,observed_trace_distance=dist,proved_formula_bound=bound,
                  interpretation="Finite sampled input distance only; no exact diamond optimization performed.")
        records.append({"n":n,"family":family,"sampled_max_distance":maxdist,"upper_bound":bound,
                        "kappa":kap,"S":S,"v":v})
    DETAILS["generic_channel_records"]=records


def writer_probe_checks():
    records=[]
    for nw,nr in [(1,1),(1,2),(2,2),(2,3),(3,3)]:
      for gap in [0,2,7]:
       for alpha,b in [(1.25,.015),(1.5,.04),(2.25,.1)]:
        sites=np.array(list(range(1,nw+1))+list(range(nw+gap+1,nw+gap+nr+1)))
        n=nw+nr
        T=np.zeros((n,n))
        for i in range(n):
            for j in range(i+1,n): T[i,j]=b/(sites[j]-sites[i])**alpha
        S=float(b*zeta(alpha,1.))
        v=2*S+.4
        F=multiplier(v*np.eye(n),T)
        T0=T.copy();T0[:nw,nw:]=0.
        F0=multiplier(v*np.eye(n),T0)
        psi=np.zeros(2**n,dtype=complex);psi[:2**nr]=1/math.sqrt(2**nr)
        full=density_output(F,psi)
        cut=density_output(F0,psi)
        # Writers occupy their +1 eigenspace, so this principal submatrix is
        # also the reduced receiver density matrix. Both paths are checked.
        rho=full[:2**nr,:2**nr]
        rho0=cut[:2**nr,:2**nr]
        near("writer_state_support",np.sum(np.abs(full))-np.sum(np.abs(rho)),0.,nw=nw,nr=nr,gap=gap,alpha=alpha)
        B=T[nw:,nw:]
        theta=4*np.sum(T[:nw,nw:],axis=0)
        q=math.exp(-2*v)
        D=np.array([np.prod(np.cos(4*B[:j,j])) for j in range(nr)])
        modelmeans=q*D*np.sin(theta)
        means=np.array([float(np.real(np.trace(rho@(-observable(nr,{j}))))) for j in range(nr)])
        cutmeans=np.array([float(np.real(np.trace(rho0@(-observable(nr,{j}))))) for j in range(nr)])
        near("writer_probe_single_moments",means,modelmeans,nw=nw,nr=nr,gap=gap,alpha=alpha)
        near("cut_probe_single_moments_zero",cutmeans,np.zeros(nr),nw=nw,nr=nr,gap=gap,alpha=alpha)
        covariance=np.eye(nr)-np.diag(means**2)
        covariance0=np.eye(nr)
        for j in range(nr):
          for k in range(j+1,nr):
            Pm=np.prod(np.cos(4*(B[:j,j]-B[:j,k])))*np.prod(np.cos(4*B[j+1:k,k]))
            Pp=np.prod(np.cos(4*(B[:j,j]+B[:j,k])))*np.prod(np.cos(4*B[j+1:k,k]))
            prediction=q*q/2*(math.cos(theta[j]-theta[k])*Pm-math.cos(theta[j]+theta[k])*Pp)
            actual=float(np.real(np.trace(rho@observable(nr,{j,k}))))
            actual0=float(np.real(np.trace(rho0@observable(nr,{j,k}))))
            near("writer_probe_pair_moments",actual,prediction,nw=nw,nr=nr,gap=gap,alpha=alpha,j=j,k=k)
            near("cut_pair_formula",actual0,q*q/2*(Pm-Pp),nw=nw,nr=nr,gap=gap,alpha=alpha,j=j,k=k)
            cov=actual-means[j]*means[k]
            covariance[j,k]=covariance[k,j]=cov
            covariance0[j,k]=covariance0[k,j]=actual0
            covbound=q*q*(16*np.sum(np.abs(B[:j,j]*B[:j,k]))+8*B[j,k]**2)
            check("pair_covariance_bound",abs(cov)<=covbound+TOL,nw=nw,nr=nr,gap=gap,alpha=alpha,j=j,k=k,
                  observed_covariance=cov,bound=float(covbound))
            check("cut_pair_covariance_bound",abs(actual0)<=covbound+TOL,nw=nw,nr=nr,gap=gap,alpha=alpha,j=j,k=k,
                  observed_covariance=actual0,bound=float(covbound))
        rowbound=1+16*S*S
        check("probe_covariance_row_sum",float(np.max(np.sum(np.abs(covariance),axis=1)))<=rowbound+TOL,
              nw=nw,nr=nr,gap=gap,alpha=alpha,bound=rowbound)
        check("weighted_statistic_variance",float(theta@covariance@theta)<=rowbound*float(theta@theta)+TOL,
              nw=nw,nr=nr,gap=gap,alpha=alpha)
        dist=hermitian_trace_norm(rho-rho0)
        kap=kappa(T-T0)
        _,_,K2=comparison_constants(v,S)
        check("writer_trace_distance_upper",dist<=min(2.,math.sqrt(K2)*kap)+TOL,nw=nw,nr=nr,gap=gap,alpha=alpha,
              trace_distance=dist,bound=min(2.,math.sqrt(K2)*kap))
        records.append({"writers":nw,"probes":nr,"gap":gap,"alpha":alpha,"amplitude":b,"v":v,
                        "theta":theta.tolist(),"observed_means":means.tolist(),"trace_distance":dist})
    DETAILS["writer_probe_records"]=records


def negative_controls():
    v=1.
    t=math.pi/16
    T=np.array([[0.,t],[0.,0.]])
    F=multiplier(v*np.eye(2),T)
    F0=multiplier(v*np.eye(2),np.zeros((2,2)))
    psi=np.array([1.,1.,0.,0.])/math.sqrt(2)
    rho=density_output(F,psi);rho0=density_output(F0,psi)
    actual=hermitian_trace_norm(rho-rho0)
    expected=2*math.exp(-2*v)*math.sin(2*t)
    near("negative_control_real_response_witness",actual,expected)
    check("negative_control_symmetrized_only_is_wrong",actual>0.1,
          true_distance=actual,incorrect_symmetrized_only_prediction=0.,
          exact_formula="2 exp(-2) sin(pi/8)")
    zz=signs(2);d=zz[:,None,:]-zz[None,:,:]
    wrong=np.exp(-v*np.sum(d*d,axis=2)/2+1j*np.einsum("abi,ij,abj->ab",d,T,d))
    wrong_distance=hermitian_trace_norm(density_output(wrong,psi)-rho0)
    near("negative_control_difference_difference_misses_writer",wrong_distance,0.)
    check("negative_control_chronology_matters",abs(actual-wrong_distance)>.1,
          actual_distance=actual,incorrect_difference_difference_distance=wrong_distance)
    # A later eigenstate cannot signal backwards to an earlier probe.
    laterwriter=np.array([1.,0.,1.,0.])/math.sqrt(2)
    out=density_output(F,laterwriter).reshape(2,2,2,2)
    out0=density_output(F0,laterwriter).reshape(2,2,2,2)
    earlier=np.einsum("abcb->ac",out)
    earlier0=np.einsum("abcb->ac",out0)
    near("negative_control_no_backward_signal",earlier,earlier0)
    # Existing phase-lattice exception: finite B!=0 may give the product map.
    Tperiod=np.array([[0.,math.pi/2],[0.,0.]])
    near("phase_period_exact_finite_exception",multiplier(2*np.eye(2),Tperiod),multiplier(2*np.eye(2),np.zeros((2,2))))
    DETAILS["negative_control"]={"response_witness_distance":actual,
       "symmetrized_only_prediction":0.,"chronology_wrong_prediction":wrong_distance,
       "exact_response_formula":"2 exp(-2) sin(pi/8)",
       "interpretation":"The first control verifies that the response cannot be dropped; the periodic control also prevents a universal pairwise lower bound without phase qualifications."}


def sparse_probe_checks():
    """Check removing deterministic receiver-dummy phases in both models."""
    records=[]
    for nw,nr,probes in [(2,4,[0,2]),(1,5,[1,4]),(1,5,[0,2,4])]:
      for gap in [0,3]:
        n=nw+nr
        sites=np.array(list(range(1,nw+1))+list(range(nw+gap+1,nw+gap+nr+1)))
        def b(h):
            return math.pi/8 if h==1 else .01/h**1.25
        S=math.pi/8+.01*(float(zeta(1.25,1.))-1)
        v=2*S+.35
        T=np.zeros((n,n))
        for i in range(n):
            for j in range(i+1,n): T[i,j]=b(int(sites[j]-sites[i]))
        T0=T.copy();T0[:nw,nw:]=0.
        F=multiplier(v*np.eye(n),T);F0=multiplier(v*np.eye(n),T0)
        fullprobes=[nw+j for j in probes]
        dummy=[j for j in range(nr) if j not in probes]
        psi=kron_all([np.array([[1.],[1.]])/math.sqrt(2) if i in fullprobes else np.array([[1.],[0.]]) for i in range(n)]).reshape(-1)
        out=density_output(F,psi);out0=density_output(F0,psi)
        inds=[]
        for pbits in itertools.product([0,1],repeat=len(probes)):
            bits=[0]*n
            for site,val in zip(fullprobes,pbits): bits[site]=val
            inds.append(sum(bit*(2**(n-1-i)) for i,bit in enumerate(bits)))
        rho=out[np.ix_(inds,inds)];rho0=out0[np.ix_(inds,inds)]
        theta=np.array([4*np.sum(T[:nw,nw+j]) for j in probes])
        phi=np.array([4*sum(T[nw+i,nw+j] for i in dummy if i<j) for j in probes])
        zz=signs(len(probes))
        rotation=np.exp(-.5j*(zz@phi))
        rho=rotation[:,None]*rho*rotation[None,:].conj()
        rho0=rotation[:,None]*rho0*rotation[None,:].conj()
        B=T[np.ix_(fullprobes,fullprobes)]
        q=math.exp(-2*v)
        D=np.array([np.prod(np.cos(4*B[:j,j])) for j in range(len(probes))])
        expected=q*D*np.sin(theta)
        actual=np.array([float(np.real(np.trace(rho@(-observable(len(probes),{j}))))) for j in range(len(probes))])
        actual0=np.array([float(np.real(np.trace(rho0@(-observable(len(probes),{j}))))) for j in range(len(probes))])
        near("sparse_probe_common_phase_compensation",actual,expected,nw=nw,nr=nr,probes=probes,gap=gap)
        near("sparse_probe_cut_means_zero",actual0,np.zeros(len(probes)),nw=nw,nr=nr,probes=probes,gap=gap)
        check("sparse_visibility_positive_despite_large_nearest_response",float(np.min(D))>.99,
              nw=nw,nr=nr,probes=probes,gap=gap,min_visibility=float(np.min(D)),
              nearest_response=math.pi/8,nearest_cosine=math.cos(math.pi/2))
        near("sparse_probe_density_trace",np.trace(rho),1.,nw=nw,nr=nr,probes=probes,gap=gap)
        for j in range(len(probes)):
          for k in range(j+1,len(probes)):
            Pm=np.prod(np.cos(4*(B[:j,j]-B[:j,k])))*np.prod(np.cos(4*B[j+1:k,k]))
            Pp=np.prod(np.cos(4*(B[:j,j]+B[:j,k])))*np.prod(np.cos(4*B[j+1:k,k]))
            target=q*q/2*(math.cos(theta[j]-theta[k])*Pm-math.cos(theta[j]+theta[k])*Pp)
            observed=float(np.real(np.trace(rho@observable(len(probes),{j,k}))))
            near("sparse_probe_pair_formula",observed,target,nw=nw,nr=nr,probes=probes,gap=gap,j=j,k=k)
        records.append({"writers":nw,"receiver_slots":nr,"probe_positions_zero_based":probes,
             "gap":gap,"writer_phases":theta.tolist(),"compensated_dummy_phases":phi.tolist(),
             "means":actual.tolist(),"visibility_products":D.tolist(),
             "trace_distance":hermitian_trace_norm(rho-rho0)})
    DETAILS["sparse_probe_records"]=records


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--output",type=Path,default=Path(__file__).with_name("FINITE_RESULTS.json"))
    args=parser.parse_args()
    rng=np.random.default_rng(SEED)
    symbolic_checks();quadrature_checks(rng);generic_channel_checks(rng);writer_probe_checks();negative_controls();sparse_probe_checks()
    counts={}
    for c in CHECKS:
        counts.setdefault(c["name"],{"total":0,"passed":0})
        counts[c["name"]]["total"]+=1
        counts[c["name"]]["passed"]+=int(c["passed"])
    failed=[c for c in CHECKS if not c["passed"]]
    report={"kind":"independent_finite_transcription_checks","status":"PASS" if not failed else "FAIL",
       "seed":SEED,"versions":{"python":platform.python_version(),"numpy":np.__version__,"scipy":scipy.__version__,"sympy":sp.__version__},
       "script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
       "checks_total":len(CHECKS),"checks_passed":len(CHECKS)-len(failed),"checks_failed":len(failed),
       "counts_by_name":counts,"failures":failed,"details":DETAILS,"checks":CHECKS,
       "scope":{"maximum_qubits":6,"reference_dimensions_sampled":[1,2],"gauss_hermite_order":64,
                "exact_diamond_optimization":False,"infinite_tail_theorem_proved_by_checks":False,
                "lean_compilation":False,"external_peer_review":False}}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({"status":report["status"],"checks_total":len(CHECKS),"failed":len(failed),"output":str(args.output)},ensure_ascii=False))
    if failed:
        print(json.dumps(failed[:20],ensure_ascii=False,indent=2))
        return 1
    return 0


if __name__=="__main__":
    raise SystemExit(main())
