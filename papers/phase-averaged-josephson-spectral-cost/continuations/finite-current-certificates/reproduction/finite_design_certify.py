"""Exact-integer interval certificates for finite phase-robustness obstructions.

No floating-point number enters an asserted inequality. Intervals have integer
endpoints on a common decimal lattice; every nonlinear operation rounds outward.
Physical Fourier coefficients are enclosed by their positive binomial series,
and all omitted Fourier terms have explicit geometric upper bounds.
"""
from __future__ import annotations
import argparse
from dataclasses import dataclass
from fractions import Fraction
import hashlib
import json
from math import factorial, isqrt
from pathlib import Path

DIGITS=40
SCALE=10**DIGITS


def ceildiv(a,b):
    assert b>0
    return -((-a)//b)


@dataclass(frozen=True)
class I:
    lo:int
    hi:int
    def __post_init__(self):
        assert self.lo<=self.hi
    @staticmethod
    def value(x):
        if isinstance(x,I): return x
        z=Fraction(x)
        return I(z.numerator*SCALE//z.denominator,
                 ceildiv(z.numerator*SCALE,z.denominator))
    def __add__(self,x):
        b=I.value(x);return I(self.lo+b.lo,self.hi+b.hi)
    __radd__=__add__
    def __neg__(self):return I(-self.hi,-self.lo)
    def __sub__(self,x):return self+-I.value(x)
    def __rsub__(self,x):return I.value(x)+-self
    def __mul__(self,x):
        b=I.value(x);v=[self.lo*b.lo,self.lo*b.hi,self.hi*b.lo,self.hi*b.hi]
        return I(min(v)//SCALE,ceildiv(max(v),SCALE))
    __rmul__=__mul__
    def __truediv__(self,x):
        b=I.value(x);assert b.lo>0
        v=[Fraction(a*SCALE,c) for a in [self.lo,self.hi] for c in [b.lo,b.hi]]
        low=min(v);high=max(v)
        return I(low.numerator//low.denominator,ceildiv(high.numerator,high.denominator))
    def __rtruediv__(self,x):return I.value(x)/self
    def __pow__(self,n):
        assert isinstance(n,int) and n>=0
        x=self;z=I.value(1)
        while n:
            if n&1:z=z*x
            n//=2
            if n:x=x*x
        return z
    def abs(self):
        return I(0 if self.lo<=0<=self.hi else min(abs(self.lo),abs(self.hi)),max(abs(self.lo),abs(self.hi)))
    def sqrt(self):
        assert self.lo>=0
        a=isqrt(self.lo*SCALE);b=isqrt(self.hi*SCALE)
        return I(a,b if b*b==self.hi*SCALE else b+1)
    def record(self):
        def dec(z):
            sign='-' if z<0 else '';z=abs(z)
            return sign+str(z//SCALE)+'.'+str(z%SCALE).zfill(DIGITS)
        return {'lo':dec(self.lo),'hi':dec(self.hi)}


ZERO=I.value(0);ONE=I.value(1)


def pi_interval():
    def atan_recip(d):
        z=ZERO
        for k in range(56):z=z+I.value(Fraction((-1)**k,(2*k+1)*d**(2*k+1)))
        err=I.value(Fraction(1,113*d**113))
        return z+I(-err.hi,err.hi)
    return 16*atan_recip(5)-4*atan_recip(239)


PI=pi_interval()


def cos_ratio(j,total):
    j%=total;j=min(j,total-j)
    x=2*PI*I.value(Fraction(j,total));x2=x*x
    term=ONE;z=ONE
    for k in range(1,33):
        term=-(term*x2)/((2*k-1)*(2*k));z=z+term
    rem=(PI**66)/factorial(66)
    return z+I(-rem.hi,rem.hi)


def cos_small(x):
    x=I.value(x);assert x.abs().hi<=PI.lo
    x2=x*x;term=ONE;z=ONE
    for k in range(1,33):term=-(term*x2)/((2*k-1)*(2*k));z=z+term
    rem=(PI**66)/factorial(66)
    return z+I(-rem.hi,rem.hi)


def sin_small(x):
    x=I.value(x);assert x.abs().hi<=PI.lo
    x2=x*x;term=x;z=x
    for k in range(1,33):term=-(term*x2)/((2*k)*(2*k+1));z=z+term
    rem=(PI**67)/factorial(67)
    return z+I(-rem.hi,rem.hi)


def exp_negative(x):
    x=I.value(x);assert x.lo>=0
    if x.lo==x.hi==0:return ONE
    halvings=0
    while x.hi>SCALE//2:
        x=x/2;halvings+=1
    term=ONE;z=ONE
    for k in range(1,37):term=-(term*x)/k;z=z+term
    rem=(x**37)/factorial(37)
    z=z+I(-rem.hi,rem.hi)
    z=I(max(0,z.lo),z.hi)
    for _ in range(halvings):z=z*z
    return z


def physical_coefficients(sigma,degree,t,extra=100):
    sigma=I.value(sigma);s=(1-sigma).sqrt();rho=(1-s)/(1+s);a=(1+s)/2
    cs=[ONE,I.value(Fraction(1,2))]
    for k in range(1,degree+extra):cs.append(cs[-1]*I.value(Fraction(2*k-1,2*(k+1))))
    tail_b=(rho**(2*extra+2))/(2*(1-rho*rho))
    bs=[]
    for k in range(1,degree+1):
        partial=ZERO
        for ell in range(1,extra+1):
            partial=partial+(cs[k+ell]/cs[k])*cs[ell]*(rho**(2*ell))
        bracket=1-partial-I(0,tail_b.hi)
        assert bracket.lo>0
        ak=a*k*cs[k]*(rho**k)*bracket
        bs.append(ak*exp_negative(Fraction(t)*k*k))
    # a_k <= a rho^k/2 for all k>=1. Heat attenuation decreases in k.
    d=degree+1; heat=exp_negative(Fraction(t)*d*d);common=a*(rho**d)*heat
    tail0=common/(1-rho)
    tail1=common*(d/(1-rho)+rho/((1-rho)**2))
    tail2=common*(d*d/(1-rho)+2*d*rho/((1-rho)**2)+rho*(1+rho)/((1-rho)**3))
    return bs,rho,{'output':tail0,'slope':tail1,'curvature':tail2}


def certify(sigma=Fraction(19,20),t=Fraction(0),n=24,phase_cells=128,degree=80,
            attacks=('0.000005',)):
    q=n+1;r=Fraction(1,n);bs,rho,tail=physical_coefficients(sigma,degree,t)
    k2=ZERO;lp=ZERO;alias=ZERO
    for k,b in enumerate(bs,1):
        lp=lp+2*k*b;k2=k2+2*k*k*b
        if k%q==0:alias=alias+b
    # Alternating physical sine coefficients make the slope norm attained at pi.
    lp=lp+I(0,tail['slope'].hi);k2=k2+I(0,tail['curvature'].hi)
    alias=alias+I(0,ceildiv(tail['output'].hi,2))
    total=q*phase_cells
    cs=[cos_ratio(j,total) for j in range(total//2+1)]
    ss=[]
    for j,c in enumerate(cs):
        if j==0 or 2*j==total:ss.append(ZERO)
        else:
            square=1-c*c
            ss.append(I(max(0,square.lo),max(0,square.hi)).sqrt())
    def cosj(j):
        j%=total;return cs[min(j,total-j)]
    def sinj(j):
        j%=total
        return ss[j] if 2*j<=total else -ss[total-j]
    deriv=[]
    for j in range(total//2+1):
        z=ZERO
        for k,b in enumerate(bs,1):z=z+2*((-1)**(k-1))*k*b*cosj(k*j)
        deriv.append(z+I(-tail['slope'].hi,tail['slope'].hi))
    def derivj(j):
        j%=total;return deriv[min(j,total-j)]
    vals=[]
    for ell in range(phase_cells):
        z=ZERO
        for j in range(q):z=z+derivj(j*phase_cells-ell).abs()
        vals.append(z)
    gridmin=I(min(z.lo for z in vals),min(z.hi for z in vals))
    # q*||K''|| times half the mesh on one 2pi/q period.
    interp=PI*k2/phase_cells
    gmin=I(gridmin.lo-interp.hi,gridmin.hi)
    d=gmin-(1+n*r)*lp
    rhs=2*q*alias
    tests=[]
    for htext in attacks:
        h=I.value(Fraction(htext));lhs=h*(d-n*h*k2/2)
        shifts=[]
        for k,b in enumerate(bs,1):
            coeff=2*((-1)**(k-1))*b
            shifts.append((coeff*(1-cos_small(k*h)),coeff*sin_small(k*h)))
        errors=[]
        # Compute the three-choice attack without subtracting two near values.
        derivative_tail=h*tail['slope']
        for j in range(total):
            common=ZERO;odd=ZERO
            for k,(alpha,beta) in enumerate(shifts,1):
                common=common+alpha*sinj(k*j);odd=odd+beta*cosj(k*j)
            v1=common+odd;v2=common-odd
            errors.append(I(max(0,v1.lo-derivative_tail.hi,v2.lo-derivative_tail.hi),
                            max(0,v1.hi+derivative_tail.hi,v2.hi+derivative_tail.hi)))
        attackgrid=[]
        for ell in range(phase_cells):
            z=ZERO
            for j in range(q):z=z+errors[(j*phase_cells-ell)%total]
            attackgrid.append(z)
        attack_grid_min=I(min(z.lo for z in attackgrid),min(z.hi for z in attackgrid))
        attack_interpolation=PI*h*k2/phase_cells
        attack_inf=I(attack_grid_min.lo-attack_interpolation.hi,attack_grid_min.hi)
        nonlinear_lhs=attack_inf-(1+n*r)*h*lp
        tests.append({'h_radians':str(Fraction(htext)),
                      'necessary_lhs':lhs.record(),'necessary_rhs':rhs.record(),
                      'robust_box_excluded':lhs.lo>rhs.hi,
                      'exact_integer_gap':str(lhs.lo-rhs.hi),
                      'nonlinear_attack_grid_sum_min':attack_grid_min.record(),
                      'nonlinear_attack_interpolation':attack_interpolation.record(),
                      'nonlinear_necessary_lhs':nonlinear_lhs.record(),
                      'nonlinear_robust_box_excluded':nonlinear_lhs.lo>rhs.hi,
                      'nonlinear_exact_integer_gap':str(nonlinear_lhs.lo-rhs.hi)})
    result={'schema':'exact-integer-phase-box-certificate-v1',
            'sigma':str(sigma),'t':str(t),'n':n,'r':str(r),
            'efficiency_target':str((1-r)/(1+r)),
            'phase_cells_per_grid_period':phase_cells,'degree':degree,
            'decimal_lattice_digits':DIGITS,'pi':PI.record(),'rho':rho.record(),
            'fourier_tail':{k:v.record() for k,v in tail.items()},
            'slope_norm':lp.record(),'curvature_upper_bound':k2.record(),
            'sampled_derivative_grid_sum_min':gridmin.record(),
            'grid_sum_interpolation_error':interp.record(),
            'continuous_derivative_grid_sum_inf':gmin.record(),
            'D':d.record(),'alias_sum':alias.record(),'tests':tests,
            'claims':{'all_positive_arrays':True,'arbitrary_finite_arm_count':True,
                      'all_source_phases':True,'all_fourier_tails_controlled':True,
                      'floating_point_used_for_certified_inequalities':False,
                      'numerical_grid_alone_is_universal_proof':False,
                      'independent_phase_error_box':True,
                      'random_manufacturing_model':False}}
    return result


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--sigma',default='19/20');ap.add_argument('--t',default='0')
    ap.add_argument('--n',type=int,default=24);ap.add_argument('--phase-cells',type=int,default=128)
    ap.add_argument('--degree',type=int,default=80)
    ap.add_argument('--attack',action='append',default=[]);ap.add_argument('--output',type=Path)
    args=ap.parse_args()
    result=certify(Fraction(args.sigma),Fraction(args.t),args.n,args.phase_cells,args.degree,args.attack or ['0.000005'])
    result['verifier_source_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:result[k] for k in ['sigma','t','n','D','slope_norm','curvature_upper_bound','alias_sum','tests']},indent=2))


if __name__=='__main__':main()
