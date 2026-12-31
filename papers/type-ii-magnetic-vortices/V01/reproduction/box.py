"""Exact dyadic covering of the normalized upper estimate, standard Python."""
from fractions import Fraction as F

def cover():
    cells=[((0,0,0,0),(1,1,1,1),0)]
    count=depth=0
    while cells:
        a,b,n=cells.pop()
        count+=1
        depth=max(depth,n)
        d=1 << n
        # actual scale: R, H, j, Y. width ratio is at most 2.
        r,h,j,y=[F(i,d) for i in a]
        R,H,J,Y=[F(i,d) for i in b]
        if 7*j>3 or h+j/3>1: continue
        J=min(J,F(3,7))
        H=min(H,1-j/3)
        z=3*(1+R)/(2*(3+7*h))
        if h:
            t=1/h**2-2
            z=min(z,(1+max(t*R**2,t*r**2))/2)
        if y>z: continue
        Y=min(Y,z)
        C=2*J+H
        e=2*r-C-Y
        if e>=0: continue
        A=1-R**2
        if 2*r>=C and A*(2*r-C)+2*r*e*Y>=0:continue
        if z<=r*y: continue # R<1 and Y<=Z, with Z>0
        if A-R*(1-h-j/3)+e*Y+j*A*y/(z-r*y)>=0:continue
        if n>=60:raise ArithmeticError((a,b,n))
        axis=n%4
        aa=[2*i for i in a];bb=[2*i for i in b]
        left=bb[:];right=aa[:]
        left[axis]=right[axis]=a[axis]+b[axis]
        cells.extend([(aa,left,n+1),(right,bb,n+1)])
    return count,depth
if __name__=='__main__':print(cover())
