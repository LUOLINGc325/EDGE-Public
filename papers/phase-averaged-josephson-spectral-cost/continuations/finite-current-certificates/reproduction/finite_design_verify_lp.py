"""Verify rounded positive-array and global dual candidates with exact intervals.

The input may come from a floating LP, but no solver status or floating number
is trusted. Positive weights are converted to explicit rational values, and
all physical-kernel, phase, tail and interpolation inequalities are rechecked.
"""
from __future__ import annotations
import argparse
from fractions import Fraction
import hashlib
import json
from math import lcm
from pathlib import Path
from finite_design_certify import I,PI,ZERO,ONE,physical_coefficients,cos_ratio


def rounded_fraction(text,den=10**18):
    z=Fraction(str(text));num=(2*z.numerator*den+z.denominator)//(2*z.denominator)
    return Fraction(num,den)


def verify(source:Path,target_r:Fraction,degree=80,evaluation_count=4096,
           time_radius=Fraction(0),manufacturing_phase_radius=Fraction(0)):
    data=json.loads(source.read_text(),parse_float=str)
    sigma=Fraction(str(data['sigma']));t=Fraction(str(data['t']))
    source_count=data['source_count'];phase_count=data['phase_count']
    total=lcm(source_count,phase_count,evaluation_count)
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
    bs,rho,tail=physical_coefficients(sigma,degree,t)
    raw=data['lower']['arms']
    weights=[rounded_fraction(x['weight']) for x in raw]
    imax=max(range(len(weights)),key=weights.__getitem__)
    weights[imax]+=1-sum(weights)
    assert min(weights)>0 and sum(weights)==1
    source_nodes=[x['grid_index']*(total//source_count) for x in raw]
    moments=[]
    for k in range(1,degree+1):
        re=ZERO;si=ZERO
        for node,w in zip(source_nodes,weights):re=re+w*cosj(k*node);si=si+w*sinj(k*node)
        moments.append((re,si))
    def amplitude(re,si):
        z=re*re+si*si;return I(max(0,z.lo),max(0,z.hi)).sqrt()
    curv=I(0,tail['curvature'].hi)
    for k,(b,(re,si)) in enumerate(zip(bs,moments),1):curv=curv+2*k*k*b*amplitude(re,si)
    vals=[]
    for j in range(evaluation_count):
        node=j*(total//evaluation_count);z=ZERO
        for k,(b,(re,si)) in enumerate(zip(bs,moments),1):z=z+2*((-1)**(k-1))*b*(re*sinj(k*node)-si*cosj(k*node))
        vals.append(z+I(-tail['output'].hi,tail['output'].hi))
    ferr=curv*((2*PI/evaluation_count)**2)/8
    low=I(min(z.lo for z in vals)-ferr.hi,min(z.hi for z in vals))
    high=I(max(z.lo for z in vals),max(z.hi for z in vals)+ferr.hi)
    f0=vals[0];margin=low+target_r*f0
    lp=I(0,tail['slope'].hi)
    for k,b in enumerate(bs,1):lp=lp+2*k*b
    assert f0.lo>0 and margin.lo>0
    phase_radius=I.value(Fraction(margin.lo,10**40))/((1+target_r)*lp)
    # Only the lower endpoint is a certified safe radius; also check that
    # the perturbed positive peak cannot collapse to zero.
    safe_radius=I(phase_radius.lo,phase_radius.lo)
    assert (safe_radius*lp).hi<f0.lo
    window=None
    if time_radius or manufacturing_phase_radius:
        assert time_radius>=0 and manufacturing_phase_radius>=0
        tlow=t-time_radius;thigh=t+time_radius
        assert tlow>=0
        # A time interval reaching below t must use its lower endpoint:
        # coefficient magnitudes decrease with heat time. These source
        # Fourier moments are fixed throughout the interval.
        bw,_,tw=physical_coefficients(sigma,degree,tlow)
        source_curvature=I(0,tw['curvature'].hi)
        kernel_slope=I(0,tw['slope'].hi)
        for k,(b,(re,si)) in enumerate(zip(bw,moments),1):
            source_curvature=source_curvature+2*k*k*b*amplitude(re,si)
            kernel_slope=kernel_slope+2*k*b
        deviation=time_radius*source_curvature+manufacturing_phase_radius*kernel_slope
        robust_margin=margin-(1+target_r)*deviation
        robust_current=f0-deviation
        assert robust_margin.lo>0 and robust_current.lo>0
        window={'time_lower':str(tlow),'time_upper':str(thigh),
                'independent_static_phase_radius_radians':str(manufacturing_phase_radius),
                'source_curvature_uniform_upper_bound':source_curvature.record(),
                'kernel_slope_uniform_upper_bound':kernel_slope.record(),
                'uniform_response_change_bound':deviation.record(),
                'all_phase_ratio_margin':robust_margin.record(),
                'positive_current_reference_lower_bound':robust_current.record(),
                'entire_time_phase_rectangle_certified':True,
                'experimentally_measured_time_interval':False}
    # For any positive source, the following finite nonnegative dual gives an
    # upper bound once its convolution envelope is bounded on the whole circle.
    dualraw=data['upper']['dual']
    lamb=[rounded_fraction(z['weight']) for z in dualraw]
    assert min(lamb)>=0
    mass=sum(lamb);alpha=1+target_r*mass
    dualnodes=[z['grid_index']*(total//phase_count) for z in dualraw]
    dm=[]
    for k in range(1,degree+1):
        re=I.value(alpha);si=ZERO
        for node,w in zip(dualnodes,lamb):re=re+w*cosj(k*node);si=si+w*sinj(k*node)
        dm.append((re,si))
    tailfactor=1+(1+target_r)*mass
    dualcurv=I(0,(tailfactor*tail['curvature']).hi)
    for k,(b,(re,si)) in enumerate(zip(bs,dm),1):dualcurv=dualcurv+2*k*k*b*amplitude(re,si)
    dualvals=[]
    for j in range(evaluation_count):
        node=j*(total//evaluation_count);z=ZERO
        for k,(b,(re,si)) in enumerate(zip(bs,dm),1):z=z+2*((-1)**(k-1))*b*(si*cosj(k*node)-re*sinj(k*node))
        dualvals.append(z+I(-(tailfactor*tail['output']).hi,(tailfactor*tail['output']).hi))
    dualerr=dualcurv*((2*PI/evaluation_count)**2)/8
    upper=I(max(z.lo for z in dualvals),max(z.hi for z in dualvals)+dualerr.hi)
    result={'schema':'positive-array-primal-dual-exact-interval-v1',
            'source_file_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
            'sigma':str(sigma),'t':str(t),'r':str(target_r),
            'efficiency_target':str((1-target_r)/(1+target_r)),
            'degree':degree,'evaluation_count':evaluation_count,
            'nominal_source_mass':'1','arm_count':len(weights),
            'arms':[{'phase_in_turns':str(Fraction(z['grid_index'],source_count)),
                     'positive_weight':str(w)} for z,w in zip(raw,weights)],
            'positive_current_reference':f0.record(),'all_phase_minimum':low.record(),
            'all_phase_maximum':high.record(),'all_phase_ratio_margin':margin.record(),
            'primal_certified':True,'primal_curvature_upper_bound':curv.record(),
            'primal_interpolation_error':ferr.record(),
            'phase_box_sufficient_radius':phase_radius.record(),
            'safe_phase_radius_is_lower_endpoint':True,
            'safe_phase_radius_positive_current_verified':True,
            'all_positive_source_optimum_upper_bound':upper.record(),
            'dual_mass':str(mass),'dual_curvature_upper_bound':dualcurv.record(),
            'dual_interpolation_error':dualerr.record(),
            'dual':[{'phase_in_turns':str(Fraction(z['grid_index'],phase_count)),
                     'nonnegative_weight':str(w)} for z,w in zip(dualraw,lamb)],
            'full_fourier_tails':{k:v.record() for k,v in tail.items()},
            'claims':{'fixed_common_transparency':True,'fixed_total_positive_energy':True,
                      'primal_finite_positive_array':True,
                      'dual_covers_arbitrary_source_measures':True,
                      'all_phases_and_full_harmonic_tail':True,
                      'floating_point_in_asserted_inequalities':False,
                      'directed_integer_interval':True,
                      'global_optimum_exactly_found':False,
                      'quantized_integer_channel_hardware':False,
                      'switching_current':False}}
    if window is not None:result['fixed_array_robust_time_phase_box']=window
    result['verifier_source_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    result['interval_engine_sha256']=hashlib.sha256(Path(__file__).with_name('finite_design_certify.py').read_bytes()).hexdigest()
    return result


def main():
    ap=argparse.ArgumentParser();ap.add_argument('source',type=Path)
    ap.add_argument('--r',default='1/24');ap.add_argument('--degree',type=int,default=80)
    ap.add_argument('--evaluation-count',type=int,default=4096);ap.add_argument('--output',type=Path)
    ap.add_argument('--time-radius',default='0')
    ap.add_argument('--manufacturing-phase-radius',default='0')
    args=ap.parse_args();r=verify(args.source,Fraction(args.r),args.degree,args.evaluation_count,
                                Fraction(args.time_radius),Fraction(args.manufacturing_phase_radius))
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(r,indent=2)+'\n')
    print(json.dumps({k:v for k,v in r.items() if k not in ['arms','dual']},indent=2))


if __name__=='__main__':main()
