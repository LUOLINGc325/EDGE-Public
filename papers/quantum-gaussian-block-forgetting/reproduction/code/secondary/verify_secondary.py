#!/usr/bin/env python3
"""Targeted finite checks of the colored-noise and band realization extensions.

No original 1,200-check suite is run here. Finite spectra used for quadrature
are explicitly finite trigonometric polynomials, not substituted infinite
sequences. These checks do not establish universal or infinite-horizon claims.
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
from scipy.integrate import quad

CHECKS=[]
DETAILS={}
TOL=3e-10


def check(name,condition,**details):
    CHECKS.append({"name":name,"passed":bool(condition),**details})


def near(name,observed,expected,**details):
    error=float(np.max(np.abs(np.asarray(observed)-np.asarray(expected))))
    check(name,error<=TOL,maximum_absolute_error=error,tolerance=TOL,**details)


def signs(n):
    return np.array(list(itertools.product([1.,-1.],repeat=n)))


def kernel(A,T):
    zz=signs(len(T));size=len(zz)
    F=np.empty((size,size),complex)
    for i in range(size):
      for j in range(size):
        d=zz[i]-zz[j];s=zz[i]+zz[j]
        F[i,j]=np.exp(-.5*(d@A@d)+1j*(s@T@d))
    return F


def observable(n,targets):
    Y=np.array([[0,-1j],[1j,0]])
    out=np.array([[1.]],complex)
    for j in range(n):out=np.kron(out,Y if j in targets else np.eye(2))
    return out


def spectrum_coefficients(kind,H=12):
    h=np.arange(1,H+1,dtype=float)
    if kind=="positive_real":
        aa=.022*.55**(h-1);bb=.025/h**1.6;v=.75
    elif kind=="alternating_real":
        aa=.025*(-.6)**(h-1);bb=.02/h**1.35;v=.8
    elif kind=="negative_real":
        aa=-.015*.45**(h-1);bb=.018/h**1.75;v=.65
    elif kind=="white_real":
        aa=np.zeros(H);bb=.03/h**1.25;v=.7
    else:raise ValueError(kind)
    return v,aa,bb


def colored_moments():
    records=[]
    for kind in ["positive_real","alternating_real","negative_real"]:
      v,aa,bb=spectrum_coefficients(kind)
      A1=float(np.sum(abs(aa)));S=float(np.sum(abs(bb)))
      for nw,nr,gap in [(1,3,0),(2,4,3)]:
        times=list(range(nw))+list(range(nw+gap,nw+gap+nr))
        n=nw+nr;A=v*np.eye(n);T=np.zeros((n,n))
        for i in range(n):
          for j in range(i+1,n):
            lag=times[j]-times[i]
            a=aa[lag-1] if lag<=len(aa) else 0.
            b=bb[lag-1] if lag<=len(bb) else 0.
            A[i,j]=A[j,i]=a;T[i,j]=b
        G=A+1j*(T-T.T)
        check("colored_gram_positive",np.linalg.eigvalsh(G)[0]>0,
              family=kind,writers=nw,probes=nr,gap=gap,
              minimum_eigenvalue=float(np.linalg.eigvalsh(G)[0]),
              uniform_diagonal_dominance_margin=v-2*A1-2*S)
        check("colored_floor_exceeds_response_budget",v-2*A1>2*S,
              family=kind,writers=nw,probes=nr,gap=gap)
        F=kernel(A,T);Fwhite=kernel(v*np.eye(n),T)
        T0=T.copy();T0[:nw,nw:]=0.
        A0=A.copy();A0[:nw,nw:]=0.;A0[nw:,:nw]=0.
        F0=kernel(A0,T0)
        # The input |0>^nw |+>^nr occupies the first 2^nr basis vectors.
        d=2**nr
        rho=F[:d,:d]/d;rho0=F0[:d,:d]/d;rhow=Fwhite[:d,:d]/d
        near("colored_receiver_trace",np.trace(rho),1.,family=kind,writers=nw,probes=nr,gap=gap)
        theta=4*np.sum(T[:nw,nw:],axis=0);q=math.exp(-2*v)
        B=T[nw:,nw:]
        Dj=np.array([np.prod(np.cos(4*B[:j,j])) for j in range(nr)])
        predicted=q*Dj*np.sin(theta)
        actual=np.array([np.trace(rho@(-observable(nr,{j}))).real for j in range(nr)])
        actual0=np.array([np.trace(rho0@(-observable(nr,{j}))).real for j in range(nr)])
        near("colored_single_moment_unchanged",actual,predicted,family=kind,writers=nw,probes=nr,gap=gap)
        near("colored_cut_single_zero",actual0,np.zeros(nr),family=kind,writers=nw,probes=nr,gap=gap)
        pair_records=[]
        for j in range(nr):
          for k in range(j+1,nr):
            ad=A[nw+j,nw+k]
            Pm=np.prod(np.cos(4*(B[:j,j]-B[:j,k])))*np.prod(np.cos(4*B[j+1:k,k]))
            Pp=np.prod(np.cos(4*(B[:j,j]+B[:j,k])))*np.prod(np.cos(4*B[j+1:k,k]))
            prediction=q*q/2*(math.exp(4*ad)*math.cos(theta[j]-theta[k])*Pm
                              -math.exp(-4*ad)*math.cos(theta[j]+theta[k])*Pp)
            obs=observable(nr,{j,k})
            pair=float(np.trace(rho@obs).real)
            whitepair=float(np.trace(rhow@obs).real)
            near("colored_pair_formula",pair,prediction,family=kind,writers=nw,probes=nr,gap=gap,j=j,k=k,real_covariance=ad)
            cov=pair-actual[j]*actual[k]
            whitecov=whitepair-actual[j]*actual[k]
            extra=4*q*q*math.exp(4*A1)*abs(ad)
            white_bound=q*q*(16*np.sum(np.abs(B[:j,j]*B[:j,k]))+8*B[j,k]**2)
            check("colored_extra_covariance_bound",abs(cov-whitecov)<=extra+TOL,
                  family=kind,writers=nw,probes=nr,gap=gap,j=j,k=k,
                  observed_extra=abs(cov-whitecov),bound=extra)
            check("colored_total_covariance_bound",abs(cov)<=white_bound+extra+TOL,
                  family=kind,writers=nw,probes=nr,gap=gap,j=j,k=k,
                  covariance=float(cov),bound=float(white_bound+extra))
            pair_records.append({"j":j,"k":k,"real_covariance":ad,
              "actual_pair_moment":pair,"formula_pair_moment":prediction,
              "extra_covariance_magnitude":abs(cov-whitecov),"extra_bound":extra})
        records.append({"family":kind,"writers":nw,"probes":nr,"gap":gap,"v":v,"A1":A1,"S":S,
             "writer_phases":theta.tolist(),"single_moments":actual.tolist(),"pairs":pair_records})
    DETAILS["colored_moment_records"]=records
    # A real-covariance-only control fixes the otherwise easy-to-swap +/- sign.
    v=.5;ad=.04;A=np.array([[v,ad],[ad,v]])
    rho=kernel(A,np.zeros((2,2)))/4
    yy=float(np.trace(rho@observable(2,{0,1})).real)
    exact=math.exp(-4*v)*math.sinh(4*ad)
    near("colored_sign_control",yy,exact)
    check("colored_omission_negative_control",yy>.02,
          true_pair_moment=yy,incorrect_white_only_prediction=0.,
          exact_formula="exp(-2)*sinh(4/25)")


def band_realization():
    p=1/8;lo=2*math.pi;hi=4*math.pi
    band_records=[]
    def Fpulse(w):return np.expm1(1j*w*p)/(1j*w)
    # This analytic finite-band lower bound avoids inferring J positivity
    # or boundedness from samples alone.
    filter_lower=4*math.sin(math.pi/8)**2/(4*math.pi)**2
    for kind in ["white_real","alternating_real"]:
        v,aa,bb=spectrum_coefficients(kind)
        hs=np.arange(1,len(aa)+1)
        coeff_budget=float(np.sum(abs(aa))+np.sum(abs(bb)))
        f_lower=v-2*coeff_budget;f_upper=v+2*coeff_budget
        def f(theta):return float(v+2*np.dot(aa,np.cos(hs*theta))+2*np.dot(bb,np.sin(hs*theta)))
        def J(w):
            if w<lo or w>hi:return 0.
            return f(w-lo)/(2*math.pi*abs(Fpulse(w))**2)
        grid=np.linspace(lo,hi,1025)
        gridJ=np.array([J(w) for w in grid])
        gridfilter=np.array([abs(Fpulse(w))**2 for w in grid])
        check("band_positive_analytic_margin",f_lower>0,family=kind,lower_bound=f_lower)
        check("band_positive_sampled_J",gridJ.min()>0,family=kind,minimum=float(gridJ.min()),sample_count=len(grid))
        check("band_filter_lower_bound",gridfilter.min()>=filter_lower-TOL,family=kind,
              sampled_minimum=float(gridfilter.min()),analytic_lower=filter_lower)
        coefficient_records=[]
        # Frequencies inside and beyond the finite polynomial's support.
        for lag in [0,1,2,5,12,15]:
            def common(w):return J(w)*abs(Fpulse(w))**2
            real,errr=quad(lambda w:common(w)*math.cos(lag*w),lo,hi,epsabs=2e-12,epsrel=2e-12,limit=300)
            imag,erri=quad(lambda w:common(w)*math.sin(lag*w),lo,hi,epsabs=2e-12,epsrel=2e-12,limit=300)
            expected=complex(v,0) if lag==0 else complex(aa[lag-1],bb[lag-1]) if lag<=len(aa) else 0j
            actual=complex(real,imag)
            near("band_complex_Fourier_coefficient",actual,expected,family=kind,lag=lag,quadrature_error_estimate=errr+erri)
            coefficient_records.append({"lag":lag,"actual_real":real,"actual_imag":imag,
                "expected_real":float(np.real(expected)),"expected_imag":float(np.imag(expected)),
                "quadrature_error_estimate":errr+erri})
        integrals=[]
        Jupper=f_upper/(2*math.pi*filter_lower)
        for power in [0,1,2]:
            val,err=quad(lambda w:J(w)/w**power,lo,hi,epsabs=2e-12,epsrel=2e-12,limit=300)
            upper=(hi-lo)*Jupper/lo**power
            check("band_integrability_and_upper_bound",0<val<=upper+TOL,
                  family=kind,inverse_frequency_power=power,value=val,
                  finite_analytic_upper=upper,quadrature_error_estimate=err)
            integrals.append({"power":power,"value":val,"quadrature_error_estimate":err,"analytic_upper":upper})
        writer_records=[]
        for N in [1,2,5,16,64]:
            def particle_integrand(w):
                # Direct finite sum, not the closed Dirichlet-kernel formula.
                accum=np.sum(np.exp(1j*w*np.arange(N)))
                return J(w)*abs(Fpulse(w))**2*abs(accum)**2
            value,err=quad(particle_integrand,lo,hi,epsabs=1e-10,epsrel=3e-12,limit=1500)
            expected=N*v+2*sum((N-h)*aa[h-1] for h in range(1,min(N,len(aa)+1)))
            near("band_writer_particle_number",value,expected,family=kind,writers=N,
                 quadrature_error_estimate=err,white_formula_applies=(kind=="white_real"))
            writer_records.append({"writers":N,"value":value,"expected":expected,"quadrature_error_estimate":err})
        band_records.append({"family":kind,"harmonic_cutoff":len(aa),"v":v,"a":aa.tolist(),"b":bb.tolist(),
          "band":[lo,hi],"pulse_length":p,"f_positive_lower_bound":f_lower,
          "coefficients":coefficient_records,"integrability":integrals,"writer_particles":writer_records})
    DETAILS["band_records"]=band_records


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path,default=Path(__file__).with_name("SECONDARY_RESULTS.json"))
    args=parser.parse_args()
    colored_moments();band_realization()
    failures=[x for x in CHECKS if not x["passed"]]
    counts={}
    for x in CHECKS:
        counts.setdefault(x["name"],{"total":0,"passed":0})
        counts[x["name"]]["total"]+=1;counts[x["name"]]["passed"]+=int(x["passed"])
    report={"kind":"targeted_secondary_extension_diagnostics","status":"PASS" if not failures else "FAIL",
      "versions":{"python":platform.python_version(),"numpy":np.__version__,"scipy":scipy.__version__},
      "script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
      "checks_total":len(CHECKS),"checks_passed":len(CHECKS)-len(failures),"checks_failed":len(failures),
      "counts_by_name":counts,"failures":failures,"details":DETAILS,"checks":CHECKS,
      "limitations":["No original 1200-check suite re-run.","Only six colored finite matrix instances and two explicitly finite trigonometric bath spectra are tested.",
                     "Numerical quadrature is not an interval certificate.","No infinite series, continuum theorem, capacity claim, external peer review or Lean verification is certified."]}
    args.output.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({"status":report["status"],"checks_total":len(CHECKS),"failed":len(failures),"output":str(args.output)}))
    if failures:print(json.dumps(failures,ensure_ascii=False,indent=2))
    return int(bool(failures))


if __name__=="__main__":raise SystemExit(main())
