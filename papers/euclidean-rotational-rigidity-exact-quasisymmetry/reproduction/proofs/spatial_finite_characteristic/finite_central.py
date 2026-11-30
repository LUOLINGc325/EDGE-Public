"""Weights of the exact E-divided constraint near the second diagonal corner."""
from spatial_vertical_transport import *
from functools import lru_cache
import time,sys

def at(p,sub):return reduce(p.compose(*[sub.get(j,x) for j,x in enumerate(variables)]))
@lru_cache(None)
def phys():
    S=list(variables);S[0],S[1],S[2],S[6],S[7]=iz,z,sigma*iz+w,z*E,z*z*N
    return [reduce(q.compose(*S)) for q in physical_chart(lambda *_:True)]

def weight(q,div=0):
    g={}
    for ee,c in q.to_dict().items():
        a=list(map(int,ee));ke=(a[6]-div,a[7],a[8],a[0]-a[1]);t=2*(a[6]-div+a[7])+a[8]-(a[0]-a[1]);g[ke]=t
    low=min(g.values());return low,[(k,v) for k,v in g.items() if v==low][:40]

def elim():
    D,F,T=phys();a=2-2*E+2*sigma*z*E*w-2*sigma*z*z*N;rates=(z*a,-iz*a,z*(-sigma*E*(profile[0]+w*w)+2*N),v,du,dv,E*(-a-k),N*(-2*a+u-k),-H*(u+k),zero,ddu)
    DD=reduce(sum((p*D.derivative(j) for j,p in enumerate(rates) if p),zero));print('start',len(D),len(DD),len(F),len(T),flush=True)
    piv=D.derivative(10);num=reduce(piv*du-D);print('D piv',piv,'wgt',weight(piv),weight(num),flush=True)
    F,DD,T=[fraction_substitution(q,10,num,piv) for q in (F,DD,T)];print('sub1',len(F),len(DD),len(T),flush=True)
    piv=DD.derivative(12);num=reduce(piv*ddu-DD);print('DD piv',len(piv),weight(piv),flush=True)
    F,T=[fraction_substitution(q,12,num,piv) for q in (F,T)];print('sub2',len(F),len(T),flush=True)
    piv=F.derivative(11);num=reduce(piv*dv-F);print('F piv',len(piv),weight(piv),weight(num),flush=True)
    T=fraction_substitution(T,11,num,piv);print('terminal',len(T),'min E',min(p[6] for p in T.to_dict()),'wgt',weight(T,1),flush=True)
    center=at(T//E,{6:zero,7:zero,8:zero});print('center',str(center)[:2200],flush=True)
if __name__=='__main__':elim()
