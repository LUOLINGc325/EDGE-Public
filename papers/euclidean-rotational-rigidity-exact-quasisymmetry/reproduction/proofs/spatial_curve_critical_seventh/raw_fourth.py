"""Build the differential polynomials of the four raw transverse orders."""
from functools import lru_cache
import gzip
from pathlib import Path
from flint import fmpq, fmpq_mpoly_ctx
from rankone_drift_certificate import Disk
from orthogonal_axis_certificate import physical_curl_slots

names=('a ia w'.split()+['L'+str(j) for j in range(9)]+['M'+str(j) for j in range(9)]+
       'A m k k2 P2 h30 h12 h03 h40 h22 h13 h04 h50 h41 h32 h23 h14 h05'.split())
R=fmpq_mpoly_ctx.get(tuple(names))
G=dict(zip(names,R.gens()))
a,ia,w=R.gens()[:3]; ls=R.gens()[3:12];ms=R.gens()[12:21]
A,m,k,k2,P2,h30,h12,h03,h40,h22,h13,h04,h50,h41,h32,h23,h14,h05=R.gens()[21:]
O=R.constant(1);Z=R.constant(0);z=a*a;rel=a*ia-1
def red(p):return p%rel if p else Z
def X(p):
    assert not p.derivative(11) and not p.derivative(20)
    base=(a*p.derivative(0)-ia*p.derivative(1))*(w-ls[0])+(A+w*w-z*z+2*z*ms[0])*p.derivative(2)
    return red(base+sum((ls[k+1]*p.derivative(3+k)+ms[k+1]*p.derivative(12+k) for k in range(8)),Z))
class D(Disk):
    degree_limit=5;coefficient_zero=Z;simplify=staticmethod(red)
    coefficient=staticmethod(lambda p:R.constant(p) if isinstance(p,(int,fmpq)) else p)
    def axis(self):return type(self)({key:v for key,p in self.items() if (v:=X(p))})
def build():
    profile=(A,Z,O,m,k,k2,P2,h30,Z,h12,h03,h40,Z,h22,h13,h04)
    fifth={(5-j,j):v for j,v in enumerate((h50,h41,h32,h23,h14,h05))}
    return physical_curl_slots(D,profile,(ia/2,Z,m+z-ms[0]),(a,Z,ia),z,first_height=w*ia,fifth_flux=fifth)
def go():
    rows=build()
    assert not rows[0]
    for j,row in enumerate(rows,1):
        for (l,b),p in sorted(row.items()):
            if not p:continue
            print('raw',j,l,b,len(p),p.degrees()[:21],flush=True)
            with gzip.open('fourthFull_'+str(j)+'_'+str(l)+'_'+str(b)+'.txt.gz','wt') as f:f.write(str(p))
if __name__=='__main__':go()
