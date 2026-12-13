"""Deterministic spot checks of equations (1), (11), (12). No inference by sampling."""
from math import log
from itertools import product
import numpy as np
from scipy.integrate import quad

def projection_test():
    X=np.array([[1.0],[0.0]])
    for a in (-.75, .35, .85):
        Q=np.array([[1.,a],[a,1.]])
        for n in (1,7,101):
            for x,y in product((-.4,0.,.65),repeat=2):
                v=np.array([x,y])
                def log_ratio(mu):
                    r=v-X[:,0]*mu
                    return n*(r@(Q-np.eye(2))@r)/2
                lhs=log_ratio(x)-log_ratio(.2)
                rhs=n*(x-.2)*(-a*y)
                assert abs(lhs-rhs)<2e-12
    for s in (1.01,1.8,4.,15.):
        fixed=.5*(s*s-1-log(s*s))
        regret=-fixed-.5*(1-s*s)
        assert abs(regret-log(s))<1e-12
    print("Gaussian centered likelihood identity and stable constant OK")

def finite_test():
    atoms=np.array(list(product((-1.,1.),repeat=3)))
    for k,j in ((4.,5.),(4.,8.),(4.5,6.5)):
        for a in (-.21,-.04,.03,.17,.32):
            I=1/(1-a*a)
            f=np.arctanh(a)+quad(lambda x: abs(x)**(2*j)/(1-x*x),0,a,epsabs=1e-18)[0]
            g=a*abs(a)**k/(k+1)
            psi=1+quad(lambda x: x*(1+abs(x)**(2*j))/(1-x*x),0,a)[0]
            h=np.arccosh(np.exp(psi)/(np.cosh(f)*np.cosh(g)))
            p=(1+a*atoms[:,0])/8
            q=np.exp(atoms@np.array([f,g,h])-psi)/8
            assert abs(q.sum()-1)<2e-14
            fp=I*(1+abs(a)**(2*j))
            gp=abs(a)**k
            hp=(fp*(a-np.tanh(f))-gp*np.tanh(g))/np.tanh(h)
            sp=I*(atoms[:,0]-a)
            sq=atoms@np.array([fp,gp,hp])-fp*a
            assert abs(p@sq)<1e-14
            assert abs(p@(sp*sq)-fp)<1e-14
            V=p@np.square(sq-fp*sp/I)/I
            assert np.isclose(V,(gp*gp+hp*hp)/I,rtol=1e-8,atol=1e-23)
    print("Eight-point normalization, score orthogonality and residual variance OK")
if __name__=="__main__":
    projection_test()
    finite_test()
