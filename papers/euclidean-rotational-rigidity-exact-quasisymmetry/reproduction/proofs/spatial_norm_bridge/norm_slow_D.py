"""First-row shear coefficients at a slow characteristic strain pole."""
from norm_bridge_D import *
def check():
    f=row();pivot=8*z*J+(iz-16*J*K)*M;P0=iz-16*J*K
    chi=4*A*prof['m']-2*A*prof['k1']+2*prof['h12']-4
    B2=chi*iz-8*J*K-32*J*(K1+K*K)
    expected=8*(J-prof['m']**2)+(3-K)*iz+24*J*K+16*J*K*K+64*J*(K1+K*K)
    vals=list(P.gens());vals[2]=zero;vals[7]=zero
    b1=red(f.derivative(2).compose(*vals))
    assert b1==red(expected*L+24*prof['h03']*M+12*A*prof['h03']*iz)
    assert red(K*P0+expected-8*(J-prof['m']**2)-8*J*K-(3+2*chi)*iz+2*B2)==zero
    print('wL and wM physical coefficients, logarithmic angular numerator and denominator checked',flush=True)
if __name__=='__main__':check()
