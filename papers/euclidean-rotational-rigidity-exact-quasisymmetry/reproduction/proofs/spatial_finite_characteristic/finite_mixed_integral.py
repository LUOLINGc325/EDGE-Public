"""The full mixed exceptional angular surface, exactly verified on the radial plane."""
from finite_radial_solve import *
from collections import defaultdict
def sub(v_poly,n,d):
    vdegree=int(v_poly.degrees()[3]);b=defaultdict(dict)
    for m,c in v_poly.to_dict().items():
        m=list(m);j=m[3];m[3]=0;b[j][tuple(m)]=c
    return sum((R.from_dict(vals)*n**j*d**(vdegree-j) for j,vals in b.items()),z)
def run():
    U,D=pair('U');V,E=pair('V');C,Cden=pair('C')
    # Normalized ell = i*(r+1) and x=i*j*H/16.
    f=((r+2)*(u-2)-(r+1)*x)**2-x*x+2*r*(r+2)*(r+2-x)**2
    dr=r*(u-k);dx=x*(2+2*r-k-u);df=D*(f.derivative(0)*dr+f.derivative(1)*dx)+f.derivative(2)*U
    den=df.derivative(3);num=den*v-df;g=den.gcd(num);den//=g;num//=g
    assert not den.derivative(3) and not num.derivative(3)
    kk=-(r+1)*(u-x);kdot=-dr*(u-x)-(r+1)*(U-D*dx)/D if False else -D*dr*(u-x)-(r+1)*(U-D*dx)
    assert D*v==kdot
    assert not sub(C,num,den)%f
    # Rational check of δ(v=num/den)=V after replacing v by num/den.
    core=E*(dr*D*(num.derivative(0)*den-num*den.derivative(0))+dx*D*(num.derivative(1)*den-num*den.derivative(1))+U*(num.derivative(2)*den-num*den.derivative(2)))-V*D*den**2
    assert not sub(core,num,den)%f
    print('mixed integral verified',f,flush=True)
    print('v numerator and denominator terms',len(num),len(den),flush=True)
    print('discriminant in u', (r+2)**2, 'times', x*x-2*r*(r+2)*(r+2-x)**2,flush=True)
    return f,num,den
if __name__=='__main__':run()
