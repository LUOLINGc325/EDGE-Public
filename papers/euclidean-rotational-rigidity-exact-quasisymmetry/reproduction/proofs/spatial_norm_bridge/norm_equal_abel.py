"""Exact first-law reduction of comparable characteristic poles with algebraic J(z)."""
from norm_bridge_D import *
from norm_slow_D import check
import sympy as S
def main():
    check();D=row();im=list(P.gens());im[2]=zero;im[7]=zero
    D0=red(D.compose(*im));ALL=K*iz-32*J*K-32*J*(K1+K*K)-16*J*K*K
    Q=fmpq_mpoly_ctx.get(('l','n','j','z','iz','w','K','K1','o','o1',*names[9:torsion_index]))
    l,n,j,Z,IZ,W,kk,kk1,O,O1,*qq=Q.gens();imgs=(Z,IZ,W,l,n,kk,kk1,O,O1,*qq)
    q=(D0-red(ALL*L*L)).compose(*imgs)%(l*l+n*n-j)
    assert max(m[0]+m[1] for m,c in q.to_dict().items())<=1
    zz,J0,J1,J2,chi,cs,g=S.symbols('z J0 J1 J2 chi cs g')
    P0=1-16*zz*J1;proj=P0/zz;B2=chi/zz-8*J1-32*J2;V=8*(J0-cs)+8*J1+(3+2*chi)/zz
    n0=1-g/2;Y=P0*n0-4*zz*(J0-cs)-chi/2-1
    dg=S.cancel((B2*(2-g)**2/2+g*(V-proj)-(chi/zz+24*J1)*g*g/2)/(proj*(2-g)))
    deriv=zz*S.diff(Y,zz)+J1*S.diff(Y,J0)+J2*S.diff(Y,J1)+dg*S.diff(Y,g)
    assert S.cancel(n0*deriv-Y)==0
    print('P0 n - 4z(J-C_sigma) - chi/2 - 1 = y; n E y = y; no division by y',flush=True)
if __name__=='__main__':main()
