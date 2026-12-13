"""Floating-point consistency checks for VIII. No optimization on a grid is assumed."""
from math import sqrt, log, exp, tanh, pi
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

def compare(T, F, m):
    b = (m + sqrt(m*m + 4))/2
    d, B = (1+F)/(1-F), pi/2
    J = log(T)-3.0
    assert log(d)<J-1 and d<b
    # intervals (left, right, multiplier, cumulative mass on the left)
    segs = [(J-1,J,6,0), (J,T,1,6), (T,T+1,6,6+T-J)]
    def slope(c):
        return (b-exp(c))/(T-J+12)
    def weight(y):
        a = exp(-y)
        return 2*a/(1+a)**2
    def residual(c):
        v=slope(c)
        return tanh(c/2)-F+sum(quad(lambda y:
            weight(y)*v*g/(exp(c)+v*(G+g*(y-l))), l,r,epsabs=1e-14)[0]
            for l,r,g,G in segs)
    c=brentq(residual,0,log(d),xtol=1e-14)
    assert abs(residual(c))<1e-12 and 6*slope(c)<exp(c)
    v=slope(c)
    # Midpoint quadrature of log k on a fine partition
    nodes=[]; weights=[]
    for l,r,g,G in [(0,c,0,0)]+segs:
        n=max(16,int(np.ceil((r-l)*48)))
        dy=(r-l)/n
        y=l+dy*(.5+np.arange(n))
        nodes.extend(y)
        weights.extend(np.full(n,dy) if g==0 else
            np.log1p(v*g*dy/(exp(c)+v*(G+g*(y-l-dy/2)))))
    y,w=np.array(nodes),np.array(weights)
    assert abs(w.sum()-log(b))<1e-12
    def K(t):
        s=np.exp(-abs(t))
        return s/(1+s*s)
    def k(x):
        u=.5*((np.tanh(x-y)+np.tanh(x+y))@w)
        theta=(K(x-y)+K(x+y))@w
        return np.exp(u+1j*theta)
    xs=np.linspace(0,T,321)
    pos=np.array([k(x) for x in xs])
    neg=np.array([k(-x) for x in xs])
    err=np.max(abs(pos*np.conj(neg)-1))
    assert err<1e-12 and min(pos.imag)>0
    print(f"T={T} m={m} F={F}  b-d={b-d:.8g}  |volume residual|={abs(residual(c)):.2g}  "
          f"reciprocity={err:.2g}  sampled min/(Bv)={min(pos.imag)/(B*v):.8f}  "
          f"midband Re at ±T/2=({pos[160].real:.7g},{neg[160].real:.7g})  "
          f"predicted limit=({(b+d)/2:.7g},{2/(b+d):.7g})")
if __name__=='__main__':
    for F,m in [(.10,1.),(.2,1.5)]:
        for T in [128,256,512]:
            compare(T,F,m)
