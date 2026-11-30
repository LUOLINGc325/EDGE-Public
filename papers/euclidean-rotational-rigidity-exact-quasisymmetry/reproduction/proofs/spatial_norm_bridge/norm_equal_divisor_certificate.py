"""Cold certificate for all nonzero Euler comparable residues, from the product D,F,T."""
import sympy as S
from norm_equal_abel import main as abel
from norm_equal_polar_rows import go as polar
from norm_equal_euler_jet import coefs,ns,as_,n,I
from norm_equal_y_boundary import face,chi,J,iz,m,h as hp
from norm_equal_zero_physical import symbolic

def certify():
    abel()
    polar()
    fs=coefs('F')
    for cf in fs.values():
        assert S.denom(S.cancel(cf*(n-1)**3)).is_number
    no_derivatives={a:0 for a in (*ns[1:],*as_[1:])}
    G=fs[1,0,0,0,0,0,0]
    assert S.factor(G.subs(no_derivatives).subs(as_[0],1-n))==-16*I*(2*n-3)*(4*n*n-8*n-3)
    assert S.factor(G.subs(no_derivatives).subs(as_[0],-S.Rational(1,4)))==18*I*(8*n-13)
    print('Euler infinity indicial and zero-mode norm bound checked',flush=True)
    sy,rs=symbolic();v,h,k,x,t,P=sy;V,H,C=rs
    finitezero={v:0,h:2,k:k,x:2,t:0}
    assert S.factor(V.subs(finitezero))==-2*k*(k+1)*(k+2)
    u=S.symbols('u')
    cs=2*(16*(n-S.Rational(1,4))*u+n-1)
    F=S.factor(face('F',-1).subs({J:u,iz:1,m:0,hp:0,chi:cs})/I)
    D=S.factor(face('D',-1).subs({J:u,iz:1,m:0,hp:0,chi:cs}))
    T=S.factor(C.subs({t:1/(1-n),k:1/(1-n),h:-2*n/(1-n),v:0,x:-1/(8*u),P:2+cs/2}))
    assert D==0
    expected=-(n-1)*(128*n*n*u+8*n*n-64*n*u-16*n-256*u+5)
    assert S.expand(F-expected)==0
    expectT=3*(128*n**4*u+8*n**4-320*n**3*u-32*n**3-16*n*n*u+46*n*n+624*n*u-27*n-404*u+5)
    assert S.cancel(16*u*(n-1)**4*T-expectT)==0
    assert S.expand(F.subs(u,0)+(n-1)*(8*n*n-16*n+5))==0
    Q=32*n**3-216*n**2+378*n-185
    result=S.factor(S.resultant(expected,expectT,u))
    print("exact resultant",result,flush=True)
    assert S.expand(result+12*(n-1)*(2*n-1)*Q)==0
    assert all(int(Q.subs(n,k))%7 for k in range(7))
    print('finite-y zeros excluded; Euler-zero two physical residues, resultant and mod-7 no-root checked',flush=True)
if __name__=='__main__':certify()
