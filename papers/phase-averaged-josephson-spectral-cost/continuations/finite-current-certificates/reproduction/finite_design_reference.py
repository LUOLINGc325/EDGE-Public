"""Exact-interval reconstruction of the published N=78 sigma-filtered DFT recipe.

This implements the mathematical recipe in SciPost Phys. 15, 204 (2023),
Zenodo 10.5281/zenodo.7707544, epr_engineering.py. It does not deserialize
or trust the authors' saved floating coefficients. The exact target is
s_0=1/2 and s_j=j/N for j=1,...,N-1; the common transparency is 19/20.
The reference output is a mathematical reconstruction, not experimental data.
"""
from __future__ import annotations
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
from finite_design_certify import I, PI, ZERO, ONE, SCALE, physical_coefficients, cos_ratio


def trig_table(total):
    cs=[cos_ratio(j,total) for j in range(total//2+1)]
    ss=[]
    for j,c in enumerate(cs):
        if j==0 or 2*j==total:ss.append(ZERO)
        else:
            z=1-c*c;ss.append(I(max(0,z.lo),max(0,z.hi)).sqrt())
    def cosj(j):
        j%=total;return cs[min(j,total-j)]
    def sinj(j):
        j%=total;return ss[j] if 2*j<=total else -ss[total-j]
    return cosj,sinj


def divide_signed(x,y):
    if y.lo>0:return x/y
    assert y.hi<0
    return -x/(-y)


def reference(N=78,degree=80,evaluation_count=16384):
    assert N>=4 and N%2==0
    sigma=Fraction(19,20)
    cn,sn=trig_table(N);ch,sh=trig_table(2*N)
    energy=[-(1-sigma*(1-cn(j))/2).sqrt() for j in range(N)]
    # For k!=0, the sampled sawtooth has DFT i*cot(pi*k/N)/2.
    # The sampled arm energy is even, so its DFT A_k is real.
    # The power-two filter is sinc(2*k/N)^2 for 1<=k<N/2;
    # the Nyquist coefficient vanishes. The inverse transform has zero-mean
    # real part V_j=-(2/N)*sum a_k*sin(2*pi*k*j/N).
    ak=[];dft_energy=[]
    for k in range(1,N//2):
        A=ZERO
        for j,e in enumerate(energy):A=A+e*cn(k*j)
        cot=ch(k)/sh(k)
        filt=(sn(k)/(2*PI*Fraction(k,N)))**2
        ak.append(divide_signed(filt*cot/2,A));dft_energy.append(A)
    v=[]
    for j in range(N):
        z=ZERO
        for k,a in enumerate(ak,1):z=z-Fraction(2,N)*a*sn(k*j)
        v.append(z)
    imin=min(range(N),key=lambda j:v[j].hi)
    # Certify the exact minimizing index before applying the positive shift.
    assert v[imin].hi<0
    assert all(v[j].lo>v[imin].hi for j in range(N) if j!=imin)
    W=-N*v[imin]  # sum_j V_j=0 exactly, by root-of-unity orthogonality.
    weights=[ZERO if j==imin else v[j]-v[imin] for j in range(N)]
    assert all(w.lo>0 for j,w in enumerate(weights) if j!=imin)
    normalized=[w/W for w in weights]
    moments=[]
    for k in range(1,degree+1):
        re=ZERO;si=ZERO
        for j,w in enumerate(normalized):
            re=re+w*cn(k*j);si=si+w*sn(k*j)
        moments.append((re,si))
    bs,rho,tail=physical_coefficients(sigma,degree,Fraction(0))
    curv=I(0,tail['curvature'].hi)
    for k,(b,(re,si)) in enumerate(zip(bs,moments),1):
        z=re*re+si*si
        ampl=I(max(0,z.lo),max(0,z.hi)).sqrt()
        curv=curv+2*k*k*b*ampl
    ce,se=trig_table(evaluation_count)
    vals=[]
    for j in range(evaluation_count):
        z=ZERO
        for k,(b,(re,si)) in enumerate(zip(bs,moments),1):
            # Here moments use the author's positive offset, hence the plus
            # sign. In source-phase convention psi=-offset this is the usual
            # re*sin(theta)-sin(psi)*cos(theta) convolution formula.
            z=z+2*((-1)**(k-1))*b*(re*se(k*j)+si*ce(k*j))
        vals.append(z+I(-tail['output'].hi,tail['output'].hi))
    interp=curv*((2*PI/evaluation_count)**2)/8
    minimum=I(min(z.lo for z in vals)-interp.hi,min(z.hi for z in vals))
    maximum=I(max(z.lo for z in vals),max(z.hi for z in vals)+interp.hi)
    assert minimum.hi<0<maximum.lo
    assert maximum.lo>-minimum.lo
    ratio=(-minimum)/maximum
    efficiency=I(I.value(Fraction(SCALE-ratio.hi,SCALE+ratio.hi)).lo,
                 I.value(Fraction(SCALE-ratio.lo,SCALE+ratio.lo)).hi)
    result={
        'schema':'published-dft-exact-recipe-reference-v1',
        'paper_doi':'10.21468/SciPostPhys.15.5.204',
        'source_data_doi':'10.5281/zenodo.7707544',
        'sigma':str(sigma),'t':'0','N':N,'sinc_filter_power':2,
        'target_signal':'s_0=1/2; s_j=j/N for 1<=j<N',
        'phase_convention':'author offset +2*pi*j/N corresponds to source phase -2*pi*j/N',
        'orientation_used':'f_reference(theta)=f_author(theta)',
        'reference_definition':'exact mathematical reconstruction of the published DFT recipe',
        'positive_shift_minimizing_index':imin,'strictly_positive_arm_count':N-1,
        'degree':degree,'evaluation_count':evaluation_count,
        'total_energy_weight':W.record(),
        'all_phase_minimum_per_energy':minimum.record(),
        'all_phase_maximum_per_energy':maximum.record(),
        'all_phase_ratio':ratio.record(),'all_phase_efficiency':efficiency.record(),
        'curvature_upper_bound_per_energy':curv.record(),
        'interpolation_error_per_energy':interp.record(),
        'full_fourier_tail':{k:z.record() for k,z in tail.items()},
        'source_weights':[{'index':j,'phase_in_turns':str(Fraction(-j,N)%1),
            'energy_weight_interval':w.record()} for j,w in enumerate(weights)],
        'assertions':{'exact_minimizing_shift_index':True,
            'full_phases_and_fourier_tail':True,
            'floating_point_in_asserted_inequalities':False,
            'matches_bit_for_bit_original_floating_execution':False,
            'experimental_measurement':False}}
    result['verifier_source_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    result['interval_engine_sha256']=hashlib.sha256(Path(__file__).with_name('finite_design_certify.py').read_bytes()).hexdigest()
    return result


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path)
    ap.add_argument('--evaluation-count',type=int,default=16384)
    args=ap.parse_args();result=reference(evaluation_count=args.evaluation_count)
    if args.output:args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='source_weights'},indent=2))


if __name__=='__main__':main()
