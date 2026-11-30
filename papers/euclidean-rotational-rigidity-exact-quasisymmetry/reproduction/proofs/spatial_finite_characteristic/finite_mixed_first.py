"""Terms at the first physical normal degree above the exceptional integral."""
from finite_corner_system import eliminate
from spatial_vertical_transport import profile_names
from finite_radial_solve import R,r,x,u,v,k,st,read
from flint import fmpq
from collections import Counter,defaultdict
from functools import lru_cache
from pathlib import Path
import sys
def part(q,dg):
    out=defaultdict(lambda:[R.constant(0),R.constant(0)])
    for m,c in q.to_dict().items():
        a,b,h=m[6:9];p=m[0]-m[1];dg0=3*a+4*b+2*h-2*p
        if dg0!=dg:continue
        A=p-a-b-h;B=p-a-2*b
        assert min(A,B)>=0
        key=(int(m[2]),*map(int,m[13:]));phase=m[9]+A+B
        out[key][phase%2]+=c*int((-1)**(phase//2))*int((-16)**B)*k**int(m[3])*u**int(m[4])*v**int(m[5])*r**int(A)*x**int(B)
    return {a:p for a,p in out.items() if any(p)}
def run():
    for label,(a,b) in zip(('U','V','C'),eliminate()):
        for j,q in enumerate((a,b)):
            if label=='C' and j:continue
            z=part(q,1)
            print(label,j,[(k,[(p and len(p)) for p in v]) for k,v in z.items()],flush=True)
if __name__=='__main__':run()
