"""Exact fixed-point interval certificate for the literal published CESM104 fit.

All arithmetic in the proof path uses Python integers and Fraction.  Endpoint
rounding is outwards.  Transcendentals use explicit Taylor remainders; pi uses
Machin's identity and an alternating arctangent remainder.  Float conversion is
only for human-readable JSON.  This certifies the stated mathematical model,
not the physical accuracy or statistical confidence of its fitted parameters.
"""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import hashlib
import json

SCALE=10**42

def ceildiv(a,b): return -((-a)//b)

class I:
    __slots__=('lo','hi')
    def __init__(self, x=0, hi=None, raw=False):
        if raw: self.lo,self.hi=int(x),int(hi); return
        if isinstance(x,I): self.lo,self.hi=x.lo,x.hi; return
        x=F(x)
        self.lo=(x.numerator*SCALE)//x.denominator
        self.hi=ceildiv(x.numerator*SCALE,x.denominator)
    @classmethod
    def bounds(cls,a,b):
        aa,bb=I(a),I(b); return cls(aa.lo,bb.hi,True)
    def __add__(self,o):
        o=I(o); return I(self.lo+o.lo,self.hi+o.hi,True)
    __radd__=__add__
    def __neg__(self): return I(-self.hi,-self.lo,True)
    def __sub__(self,o): return self+-I(o)
    def __rsub__(self,o): return I(o)+-self
    def __mul__(self,o):
        o=I(o); a=[self.lo*o.lo,self.lo*o.hi,self.hi*o.lo,self.hi*o.hi]
        return I(min(a)//SCALE,ceildiv(max(a),SCALE),True)
    __rmul__=__mul__
    def inv(self):
        assert not self.lo<=0<=self.hi
        return I((SCALE*SCALE)//self.hi,ceildiv(SCALE*SCALE,self.lo),True)
    def __truediv__(self,o): return self*I(o).inv()
    def __rtruediv__(self,o): return I(o)*self.inv()
    def __pow__(self,n):
        assert isinstance(n,int) and n>=0
        ans=I(1); z=self
        while n:
            if n&1: ans=ans*z
            z=z*z;n//=2
        return ans
    def absub(self): return max(abs(self.lo),abs(self.hi))
    def upper(self):return F(self.hi,SCALE)
    def lower(self):return F(self.lo,SCALE)
    def show(self):return {'lo':str(self.lower()),'hi':str(self.upper()),'decimal_display':[float(self.lower()),float(self.upper())]}

def exp_negative(x):
    """Enclose exp(x), x<=0.  Taylor on |x|<=1/2; square back."""
    x=I(x); assert x.hi<=0
    n=0
    while x.absub()>SCALE//2:x=x/2;n+=1
    ans=I(1);term=I(1)
    for j in range(1,61):term=term*x/j;ans=ans+term
    # e^|x| |x|^61/61! <= 2/61! (deliberately conservative).
    rem=I(F(2,factorial(61))).hi
    ans=I(max(0,ans.lo-rem),ans.hi+rem,True)
    for _ in range(n):ans=ans*ans
    return ans

def atan_reciprocal(n):
    z=F(1,n); ans=F(0)
    for j in range(60): ans+=(-1)**j*z**(2*j+1)/(2*j+1)
    # 60 terms ends with a negative term: the sum is a lower bound.
    return I.bounds(ans,ans+z**121/121)

PI=16*atan_reciprocal(5)-4*atan_reciprocal(239)

def sincos(x):
    x=I(x)
    # nearest multiple of pi/2, chosen with integers; validity does not depend
    # on choosing the closest one, since the reduced interval is checked.
    n=((x.lo+x.hi)*2+PI.lo)//(2*PI.lo)
    r=x-n*(PI/2)
    assert r.absub()<=SCALE
    rr=r*r
    st=r;ss=r;ct=I(1);cc=I(1)
    for j in range(1,31):
        st=-st*rr/((2*j)*(2*j+1));ss=ss+st
        ct=-ct*rr/((2*j-1)*(2*j));cc=cc+ct
    # Taylor remainders for sin through degree61 / cos through degree60.
    rem=I(F(1,factorial(61))).hi
    ss=I(ss.lo-rem,ss.hi+rem,True);cc=I(cc.lo-rem,cc.hi+rem,True)
    return [(ss,cc),(cc,-ss),(-ss,-cc),(-cc,ss)][n%4]

root=Path(__file__).resolve().parent
source=root/'cesm104-source-parameters.json'
meta=json.loads(source.read_text(),parse_float=str)
d=meta['extracted_parameters']
S1,S2,A,B,t1,t2,tp,Tq=[I(d[k]) for k in ['S1','S2','Sosc1','Sosc2','tau1','tau2','taup','Tq']]
p=-1/tp;q=2*PI/Tq;gain=S1+S2+A+B
C=-2*p*A-(p-q*q/p)*B
D=(p*p/q-q)*A-2*q*B
Sin=-D
den=p*p+q*q
Pr=(C*(p*p-q*q)+D*(2*p*q))/(den*den)
Pi=(D*(p*p-q*q)-C*(2*p*q))/(den*den)

def raw_kernel(t):
    t=I(t);si,co=sincos(q*t)
    return S1/t1*exp_negative(-t/t1)+S2/t2*exp_negative(-t/t2)+exp_negative(p*t)*(C*co+Sin*si)

def step(t):
    t=I(t);si,co=sincos(q*t);e=exp_negative(p*t)
    return (S1*(1-exp_negative(-t/t1))+S2*(1-exp_negative(-t/t2))
            +((C*p-Sin*q)*(e*co-1)+(C*q+Sin*p)*e*si)/den)/gain

def primitive2(t):
    t=F(t)
    if t<=0:return I(0)
    t=I(t);si,co=sincos(q*t);e=exp_negative(p*t)
    return (S1*(t+t1*(exp_negative(-t/t1)-1))
            +S2*(t+t2*(exp_negative(-t/t2)-1))
            +Pr*(e*co-1-p*t)-Pi*(e*si-q*t))/gain

def certify():
    negative_upper=F(0);counts={'positive':0,'negative':0,'ambiguous':0}
    cache={}
    def S(t):
        if t not in cache:cache[t]=step(t)
        return cache[t]
    for a in range(0,10000,5):
        b=a+5;kr=raw_kernel(I.bounds(a,b))/gain
        if kr.lo>=0:counts['positive']+=1
        elif kr.hi<=0:
            counts['negative']+=1;negative_upper+=(S(a)-S(b)).upper()
        else:
            counts['ambiguous']+=1;negative_upper+=5*max(F(0),-kr.lower())
    tail=(S1*exp_negative(-I(10000)/t1)+S2*exp_negative(-I(10000)/t2)
          +(I(F(C.absub(),SCALE))+I(F(Sin.absub(),SCALE)))*exp_negative(p*10000)/(-p))/gain
    negative_upper+=tail.upper()
    assert negative_upper<F(27,200),str(float(negative_upper))
    print('Negative-mass upper certificate',float(negative_upper),counts,flush=True)
    # Input: piecewise linear through these knots, zero outside [0,2120].
    knots=[0,20,1541,1561,1685,1705,2100,2120]
    M=F(169,100);R=M/20
    vals=[0,M,M,0,0,M,M,0]
    slopes=[F(vals[j+1]-vals[j],knots[j+1]-knots[j]) for j in range(7)]
    jumps=[slopes[0]]+[slopes[j]-slopes[j-1] for j in range(1,7)]+[-slopes[-1]]
    dose=sum(F(knots[j+1]-knots[j])*(vals[j]+vals[j+1])/2 for j in range(7))
    # Global |(K*u)'| <= R ||K||_1 <= R*(1+2*7/50).
    lipschitz=R*F(32,25)
    mesh=F(1,10); lows=[];highs=[]
    for j in range(601):
        t=F(1970)+j*mesh
        w=sum((jump*primitive2(t-knot) for jump,knot in zip(jumps,knots)),I(0))
        lows.append(w.lower());highs.append(w.upper())
    lower=min(lows)-lipschitz*mesh/2
    assert lower>F(174,100),str(float(lower))
    # A unit-DC causal kernel perturbation of L1 norm <=1/200 changes N by
    # at most 1/200 and this waveform by at most M/200.  Both margins survive.
    assert negative_upper+F(1,200)<F(7,50)
    assert lower-M/200>F(174,100)
    print('Window warming lower certificate',float(lower),'dose',dose,flush=True)
    r={'certificate_type':'exact integer fixed-point interval arithmetic with explicit analytic remainders',
       'proof_scope':'literal published fit and explicitly stated new cascade; no empirical validation',
       'source_parameter_file_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
       'precision_decimal_places':42,'pi_interval':PI.show(),'negative_mass_upper':str(negative_upper),
       'negative_mass_upper_decimal_display':float(negative_upper),'negative_mass_target':'27/200',
       'normalized_total_mass':'1, proved by symbolic formula in manuscript',
       'integration_cutoff_years':10000,'sign_partition_width_years':5,'sign_partition_counts':counts,
       'absolute_tail_bound':tail.show(),'forcing_knots_years':knots,'forcing_values':[str(x) for x in vals],
       'forcing_M':str(M),'forcing_R':str(R),'forcing_full_dose_C_year':str(dose),
       'time_window_years':[1970,2030],'sample_count':601,'mesh_years':'1/10',
       'global_output_lipschitz_bound':str(lipschitz),'certified_warming_window_lower':str(lower),
       'certified_warming_window_lower_decimal_display':float(lower),'warming_target':'87/50',
       'certified_unit_DC_kernel_L1_perturbation_radius':'1/200',
       'perturbed_negative_mass_bound':'7/50',
       'perturbed_window_lower':str(lower-M/200),
       'global_temperature_lower':'33-(169/100)*(7/50)=163817/5000>819/25',
       'float_used_in_proof':False,'lean_kernel_verified':False,'all_assertions_passed':True}
    (root/'temperature_kernel_certificate.json').write_text(json.dumps(r,indent=2)+'\n')

if __name__=='__main__':certify()
