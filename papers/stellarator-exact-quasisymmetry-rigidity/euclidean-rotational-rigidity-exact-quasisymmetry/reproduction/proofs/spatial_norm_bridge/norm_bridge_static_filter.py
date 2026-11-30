from norm_bridge_special import *
from flint import fmpq_mpoly_ctx
import sys
# Positive C=m^2 enforces m nonzero. Keep one inverse of m to avoid rational functions.
S=fmpq_mpoly_ctx.get(('t','it','x','i','iv','H',*names[9:torsion_index]))
t,it,x,I,iv,H,*spp=S.gens();ss=dict(zip(names[9:torsion_index],spp));m=ss['m'];oneS=S.constant(1);zS=S.constant(0)
def redS(f):return (((f%(t*it-1))%(I*I+1))%(m*iv-1))
def baseimages():
    a=(t+m*m*it)/2;n=-I*(t-m*m*it)/2;hp=(H+fmpq(5,2)-4*ss['A']*m+2*ss['A']*ss['k1'])/2
    g=[a,n,zS,x,m*m,iv*iv,*spp];g[6+list(names[9:torsion_index]).index('h03')]=zS;g[6+list(names[9:torsion_index]).index('h12')]=hp
    return g
def go():
    raws=physical_strain_rows();j,ij,K=base();th=mul(-ij/8,row(raws[0],2,jets(zero)));js=jets(th)
    for q,mx in zip(raws[1:],(3,5)):
        f=coef(row(q,mx,js),2);g=baseimages();pol=redS(f.compose(*g));print('row',mx,flush=True)
        for n in range(5):
            im=list(S.gens());im[2]=I
            val=redS(pol.compose(*im));print(n,str(val)[:500],flush=True)
            if val:break
            pol=pol.derivative(2)
if __name__=='__main__':go()
