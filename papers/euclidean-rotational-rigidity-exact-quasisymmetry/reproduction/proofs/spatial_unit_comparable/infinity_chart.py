from unit_chart import *
u=v; oldv=u-k*(k+2)
ex=(x+x*t*(p-2+b)-t/2-h)/4
sub0=(oldv,h,k,x,t,ex,p,b)
F1=[(F[0]+(2*k+2)*v).compose(*sub0),F[1].compose(*sub0)]
C1=C.compose(*sub0)
qq,nn,mm=S.symbols('q n m')
zeroe={EE:0,B:0}
du,dh,c=[sym(f).subs(zeroe) for f in [F1[0],F1[1],C1]]
u0=S.factor(-(du.diff(X)-V));k0=S.factor(-(dh.diff(X)-K))
dt=T*(T-K);dq=qq*(H+2*T-2)
def split1(f):
    return S.factor(f.diff(X)),S.factor(f.subs(X,0))
uk=u0.subs(K,k0);dke0=S.factor((uk-k0*(k0+2)-k0.diff(T)*T*(T-k0)))
new={K:k0+qq*nn,V:u0+qq*mm}
def sub(g):
    return S.expand(g.subs(V,new[V]).subs(K,new[K]))
dhs=sub(dh.subs(X,0))+nn
dus=sub(du.subs(X,0))+mm
fdt=sub(dt);fdk=sub(V-K*(K+2))
dnq=S.expand(fdk-k0.diff(T)*fdt-dq*nn)
dmq=S.expand(dus-sub(u0.diff(K))*fdk-sub(u0.diff(T))*fdt-dq*mm)
cx,cb=split1(c);cq=S.expand(qq*sub(cb)+sub(cx))

def verify_limits():
    center={T:0,qq:0}
    qlinear=lambda pol:S.factor(pol.diff(qq).subs(center))
    tpure=lambda pol,j:S.expand(pol.subs(qq,0)).coeff(T,j)
    assert not S.factor(k0-(-2+(7-2*P)*T+(2*P-4)*T**2))
    assert not S.factor(dhs.subs(center)-(-H**2+2*H+nn))
    assert not S.factor(dus.subs(center)-mm)
    assert not S.factor(qlinear(cq)-(6*nn-H*mm/2))
    assert not S.factor(tpure(cq,1)-(24*P-54))
    assert not S.factor(tpure(cq,2)-(20*P**2-124*P+S.Rational(405,2)))
    assert not S.factor(qlinear(dnq)-(mm+(4-H)*nn))
    assert not tpure(dnq,1)
    assert not S.factor(tpure(dnq,2)-(4*P**2-20*P+S.Rational(33,2)))
    print('Verified polar equilibrium, pure terms, first mixed terms and all chain rules.')
if __name__=='__main__':
    verify_limits()
