"""Orders and primitives on the radial beta=0 sheet of the mixed divisor."""
from finite_mixed_W import decode,Path,pp,rr
from finite_mixed_coordinates import K,X,adv
import sympy as S
def v(z,j):
    n=min(m[j] for m in z.n.to_dict());d=min(m[j] for m in z.d.to_dict());return n-d
def run():
    for j in ('mixed-W-0.txt','mixed-lag-h40.txt','mixed-wsol-h40.txt'):
        f=decode(Path(j).read_text());assert (v(f,0),v(f,1))==((0,1) if 'W-0' in j else (0,-1));print(j,'r,p orders',v(f,0),v(f,1),flush=True)
    T=rr*(rr+2);D=pp**2-2*pp+2*T
    # Cubic power of normalized scale L_infty = T^(2/3) / Delta^(1/3).
    L3=T*T/D
    assert not adv(L3,0)+3*K*L3
    print('L_inf^3=T^2/Delta, exact logarithmic scale identity',flush=True)
if __name__=='__main__':run()
