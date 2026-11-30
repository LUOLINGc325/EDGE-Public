from fast_universal_physical import *
from functools import lru_cache
from flint import fmpq
def main():
 R=GCTX;vs=R.gens();k,u,v,q,g,a,b,i=vs[:8];r=i*q
 red=lambda p:p%(i*i+1)
 d=4*q*(1-r)**2;kk=-2+6*r-4*r*r;uu=2-2*r;vv=red(kk.derivative(3)*d);bb=red(fmpq(832,3)*q**3*(1-r)**2)
 subs=[red(x) for x in [kk,uu,vv,q,0*q,0*q,bb,i,*vs[8:]]]
 for j,(n,h) in enumerate(data()):
  c=red(n.compose(*subs));e=red(h.compose(*subs));want=[uu.derivative(3)*d,vv.derivative(3)*d,0*q][j];assert red(c-e*want)==0
 assert red(d-q*(uu-kk))==0
 assert red(bb.derivative(3)*d-bb*(4-4*r-5*kk-uu))==0
 print('exact q,b wall invariant; q speed, both shape rates, terminal, and exceptional amplitude verified',flush=True)
if __name__=='__main__':main()
