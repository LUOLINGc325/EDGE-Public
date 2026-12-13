"""Rational enclosure of the three distinct thresholds, no external dependency."""
from fractions import Fraction as F
from itertools import combinations

def root(x):
    if x < 0:
        raise ArithmeticError("negative radicand")
    a, b = 0, 256
    if b**3 <= x:
        raise ArithmeticError("requires larger initial enclosure")
    for _ in range(95):
        mid = F(a+b,2)
        if mid**3 < x:
            a = mid
        else:
            b = mid
    return a, b

def side(e, kind, upper):
    def L(t):
        return root(max(0,t**6-e))[int(upper)]
    def U(t):
        return root(t**6+e)[int(not upper)]
    if kind == "polygon":
        pts = (0,1,9,10)
        return max(L(c[-1]-c[0])-sum(U(y-x) for x,y in zip(c,c[1:]))
                   for m in (2,3,4) for c in combinations(pts,m))
    if kind == "Hanner":
        return 10**6+8**6-2*9**6-4*e-6*U(9)*U(1)**2
    return L(10)+L(8)-2*U(9)

for kind,lo,hi in (("polygon","6300.5807","6300.5808"),
                   ("Hanner","6653.1377","6653.1378"),
                   ("single","9224.3073","9224.3074")):
    left,right=side(F(lo),kind,False),side(F(hi),kind,True)
    if not (left>0>right):
        raise ArithmeticError((kind,left,right))
    print(kind,lo,hi,"PASS",float(left),float(right))
