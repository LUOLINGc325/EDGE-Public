"""Endpoint spectra at x=2 of the two outer leading trajectories."""
from finite_Hzero_cubic import *
from spatial_vertical_transport import profile_names
def run():
    fs=[]
    for (an,ad),ph in zip(eliminate(),(1,0,1)):
        n=checkparts(an)[ph];den=checkparts(ad)[ph if len(ad)>1 else 0];b=den.compose(x,k,u,v,Z);b=b.leading_coefficient();fs.append((n*(2-den/b)/b)%(r*r))
    for a in (0,1):
        xp=O*2;ky=O*(-2+2*a);uy=O*(4-2*a);st=(xp,ky,uy,Z,Z);A=2+2*r-k-u;vel=(x*A,v,fs[0],fs[1],r*(u-k));J=S.Matrix([[S.Rational(str(t.derivative(j).compose(*st).to_dict().get((0,)*5,0))) for j in range(5)] for t in vel]);spec=J.eigenvals();print('branch',a,'matrix',J,'spectrum',spec,flush=True)
        if not a:assert spec=={6:1,2:3,-2:1} and J[:4,:4].eigenvals()=={2:3,-2:1}
        else:assert spec=={2:1,-2:3,0:1} and J[:4,:4].eigenvals()=={-2:3,0:1}
if __name__=='__main__':run()
