"""Only the fixed H,F original centers and the very first strong D coefficient in each Gram chart."""
import sympy as s
F=s.Rational;H=s.symbols('H');G=s.symbols('G');q=-F(1,2);vs=F(13,3);ms=F(35,12);hs=F(1,4)
check=[]
for mode in ('ordinary','isotropic','null_ordinary','null_isotropic'):
    h=H if 'null' not in mode else None
    if mode=='ordinary':
        den=8*q*(q+2)+4*h-h*h;D=(2*q+4-h)/(8*q*q);x=h*(q+2)*(2*q+4-h)**2/(8*q**3*den);g=-q*x/(2*(q+2))+D;v=q*x/(q+2)+2*q*D;units=[h,den,2*q+4-h]
    elif mode=='isotropic':
        g=(4-2*q-h)/(8*q*q);x=h*g*g;v=2*q*(g+x/4)+F(1,2);j=-2*h*(q*q*(g+x/4)-1+h/8);units=[h,4-2*q-h]
    elif mode=='null_ordinary':
        h=(4*G-1)/(G**2-F(1,8));x=h*G**2;g=G-x/2;v=h/8-F(1,2);units=[G,4*G-1,G**2-F(1,8)]
    else:
        h=4/G;x=4*G;g=-G;v=F(1,2);j=-2*h*(-1+h/8);units=[G]
    if 'ordinary' in mode:j=4*(-2*h*g*g/x+2)
    m=ms*h;V=vs*h
    d1=5*h*h*g/(12*x)+h*h*V/(3*x)+4*h*V*V/(3*x)+h*m*m/x+7*j/6-4*hs+F(11,3)
    var=H if 'null' not in mode else G
    def norm(z):
        z=s.Poly(s.cancel(z).as_numer_denom()[0],var);return z.primitive()[1].as_expr()
    p,f=norm(v-V),norm(d1);gc=s.factor(s.gcd(p,f));print(mode,s.factor(p),s.factor(f),'gcd',gc,flush=True)
    for factor,t in s.factor_list(gc)[1]:assert any(s.rem(s.cancel(unit).as_numer_denom()[0],factor,var)==0 for unit in units)

    check.append((var,p,f))
for prime in (5,7,11,13,17,19,23,29,31):
    ffs=[(s.Poly(p,var,modulus=prime),s.Poly(f,var,modulus=prime)) for var,p,f in check]
    if all(s.degree(p,var)==p0.degree() and s.degree(f,var)==f0.degree() and p0.gcd(f0).degree()==0 for (var,p,f),(p0,f0) in zip(check,ffs)):
        print('one prime, full leading degrees, all four gcds are 1:',prime);break
else:raise AssertionError('no common verification prime')
