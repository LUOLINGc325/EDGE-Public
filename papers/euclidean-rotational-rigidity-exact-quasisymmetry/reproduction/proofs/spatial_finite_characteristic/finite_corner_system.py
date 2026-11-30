"""Reduced rational physical sector in the finite-characteristic double corner."""
from finite_central import *
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import json

@lru_cache(None)
def eliminate():
    D,F,T=phys()
    a=2-2*E+2*sigma*z*E*w-2*sigma*z*z*N
    rates=(z*a,-iz*a,z*(-sigma*E*(profile[0]+w*w)+2*N),v,du,dv,E*(-a-k),N*(-2*a+u-k),-H*(u+k),zero,ddu)
    DD=reduce(sum((p*D.derivative(j) for j,p in enumerate(rates) if p),zero))
    piv=D.derivative(10);un=reduce(piv*du-D);ud=piv
    F,DD,T=[fraction_substitution(q,10,un,ud) for q in (F,DD,T)]
    piv=DD.derivative(12);temp=reduce(piv*ddu-DD)
    F,T=[fraction_substitution(q,12,temp,piv) for q in (F,T)]
    vd=F.derivative(11);vn=reduce(vd*dv-F);T=fraction_substitution(T,11,vn,vd)
    assert not T%E
    return [(un,ud),(vn,vd),(T//E,one)]

def cone(p):
    S=set()
    for key in p.to_dict():
        f,g,h=key[6:9];j=key[0]-key[1]
        if j>0:S.add((int(f),int(g),int(h),int(j)))
    return S

def raw_faces():
    rows=eliminate()
    for name,parts in zip(('du','dv','constraint'),rows):
        for key,p in zip(('num','den'),parts):
            T=cone(p)
            if not T:continue
            print(name,key)
            for s in (Fraction(1,5),Fraction(1,2),Fraction(3,5),Fraction(2,3),Fraction(3,4),Fraction(1),Fraction(5,4),Fraction(7,4)):
                W=lambda t:(t[0]+(2-s)*t[1]+s*t[2])/t[3]
                lo=min(map(W,T));face=sorted(b for b in T if W(b)==lo)
                print(' ',s,lo,face[:10],flush=True)
            need=max((Fraction(j-2*g-h,f) if f else Fraction(-999) for f,g,h,j in T))
            print('needed e weight',need,flush=True)
    q=rows[-1][0];orig=at(q,{6:zero,7:zero,8:zero})
    P=first_band();stationary_values(P)
    assert orig==reduce(-2**39*sigma*P(k+u,k,v))
    U,V=(at(n,{6:zero,7:zero,8:zero}) for n,d in rows[:2]);ud,vd=(at(d,{6:zero,7:zero,8:zero}) for n,d in rows[:2])
    h=k+u
    assert U==reduce(ud*(h*(2-k-h)-v))
    assert V==reduce(vd*(-2*h*k*k-2*h*k-2*h*v+4*h-2*k**3-4*k*k-4*k*v-2*v))
    print('all central identities and zero-dimensionality verified',flush=True)

if __name__=='__main__':raw_faces()
