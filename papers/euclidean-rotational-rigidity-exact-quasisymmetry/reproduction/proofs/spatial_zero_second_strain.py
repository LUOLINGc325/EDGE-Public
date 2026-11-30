"""Newton bands above finite shear and shear infinity for the physical M=0 section."""
from flint import fmpq_mpoly_ctx
import sympy as sp
from planar_axis_certificate import names
from spatial_contact_certificate import physical_strain_rows, torsion_index

sring = fmpq_mpoly_ctx.get(("z","iz","w","l","v","y","t",*names[9:torsion_index]))
gs = sring.gens()
z,iz,w,l,v,y,t = gs[:7]
params = dict(zip(names[9:torsion_index],gs[7:]))
A,m = params["A"],params["m"]
one,zero = sring.constant(1),sring.constant(0)
rel = z*iz-1


def transfer(row):
    terms = {}
    for a,c in row.to_dict().items():
        if any(a[torsion_index:]):
            continue
        exponent,remainder = divmod(a[0]-a[1],2)
        assert not remainder and not any(a[7:9])
        key = (max(exponent,0),max(-exponent,0),*a[2:7],*a[9:torsion_index])
        terms[key] = terms.get(key,0)+c
    return sring.from_dict(terms)


def field(poly, l_dy, l_dt):
    rates = (2*z*(w-l)*l,-2*iz*(w-l)*l,(w*w+A-z*z)*l,v*l,l_dy,l_dt)
    return sum((poly.derivative(i)*g for i,g in enumerate(rates)),zero)%rel


def red(poly, variable, numerator):
    """Substitute variable=numerator/l and clear its precise denominator power."""
    i = gs.index(variable)
    degree = poly.degrees()[i]
    groups = [{} for _ in range(degree+1)]
    for a,c in poly.to_dict().items():
        key = list(a)
        key[i] = 0
        groups[a[i]][tuple(key)] = c
    return sum((sring.from_dict(group)*numerator**j*l**(degree-j)
                for j,group in enumerate(groups)),zero)%rel


def highest(poly, weight):
    terms = poly.to_dict()
    height = max(weight(k) for k in terms)
    return height,sring.from_dict({k:v for k,v in terms.items() if weight(k)==height})


def finite_and_dominant(K, T):
    # w is allowed to diverge slower than L. First take the full w,L,L' weight;
    # within it the w-free part is the band for w=o(L).
    weight = lambda e: e[2]+e[3]+2*e[4]
    d, k = highest(K,weight); h, q = highest(T,weight)
    imgs=list(gs); imgs[2]=zero
    assert (d,h)==(5,8)
    assert k.compose(*imgs)==z*(-208*l**5+168*l**3*v+16*l*v*v)
    assert q.compose(*imgs)==z*(256*l**8-704*l**6*v+32*l**2*v**3-128*v**4)
    c=sp.Symbol('c')
    assert sp.Poly(sp.gcd(-208+168*c+16*c*c,256-704*c+32*c**3-128*c**4),c).degree()==0
    assert K.degrees()[4] == 2 and T.degrees()[4] == 4


def normal_image(poly, substitutions):
    # The comparisons take place in the existing exact multivariate ring.
    inputs=list(gs)
    for index,value in substitutions.items(): inputs[index]=value
    return poly.compose(*inputs)%rel


def middle_and_comparable(P,K,T):
    zr=sp.Symbol('zr'); rs,us,b=sp.symbols('r u b')
    norm=fmpq_mpoly_ctx.get(('z','iz','r','u','b')); Z,IZ,R,U,B=norm.gens(); Z0=norm.constant(0); Z1=norm.constant(1)
    imgs=[Z,IZ,Z1,R,R*U,Z0,Z0,*([Z0]*len(params))]; imgs[gs.index(m)]=B*Z
    kraw=highest(K,lambda e:e[2]+e[3]+2*e[4])[1].compose(*imgs)
    traw=highest(T,lambda e:e[2]+e[3]+2*e[4])[1].compose(*imgs)
    k,rem=divmod(kraw,Z*R**3);assert not rem
    tt,rem=divmod(traw,Z*R**4);assert not rem
    expectk=-4*(32*B*U+20*B+52*R**2-42*R*U-103*R-4*U**2+137*U+108)
    expectt=4*(-64*B*R*U-40*B*R+64*R**4-176*R**3*U-144*R**3+12*R**2*U+174*R**2+8*R*U**3+88*R*U**2-176*R*U-171*R-32*U**4+32*U**3-20*U**2+45*U)
    assert (k,tt)==(expectk,expectt)
    weight=lambda e:e[2]+e[3]+2*e[4]
    p=highest(P,weight)[1].compose(*imgs)
    # P=L L''. The normalized derivative of u=L'/(L w) is the following polynomial.
    assert p==R**2*((R-U)*(1+4*U)/2+U*(U+1))
    ks,ts=[sp.sympify(str(q).replace('^','**'),locals={'r':rs,'u':us,'b':b}) for q in (k,tt)]
    def x(q):return sp.expand(rs*(us-1)*sp.diff(q,rs)+(rs-us)*(1+4*us)/2*sp.diff(q,us)+2*b*(rs-1)*sp.diff(q,b))
    coeff=ks.diff(b); val=-ks.subs(b,0)/coeff
    others=[sp.together(q.subs(b,val)).as_numer_denom()[0] for q in (ts,x(ks),x(ts),x(x(ks)))]
    rr=[sp.resultant(others[0],q,rs) for q in others[1:]]
    gcd=sp.Poly(sp.gcd_list(rr),us).monic().as_expr()
    assert sp.expand(gcd-(us-1)*(us+sp.Rational(5,8))**3)==0
    assert ks.subs({rs:1,us:1})==-4*(52*b+148)
    # If 0<ord_w L<1, the common supports at d=0,1 suffice by affine weight.
    for full, heights,normrow,normden in ((K,(2,5),k,3),(T,(4,8),tt,4)):
        items=full.to_dict(); w0=lambda e:e[2]+e[4]; w1=weight
        assert (max(map(w0,items)),max(map(w1,items)))==heights
        band=sring.from_dict({e:c for e,c in items.items() if (w0(e),w1(e))==heights})
        ib=list(imgs);ib[3]=Z1;ib[4]=U
        sz=[Z,IZ,Z0,U,B]
        assert band.compose(*ib)==Z*normrow.compose(*sz)
    assert ts.subs({rs:0,us:-sp.Rational(1,4)})==-sp.Rational(105,2)
    assert ks.subs({rs:0,us:0})==-4*(20*b+108)


def bounded_nonzero(P,K,T):
    chi=4*A*m-2*A*params['k1']+2*params['h12']-4
    weight=lambda e:e[2]+e[4]
    p0,k0,t0=[highest(row,weight)[1] for row in (P,K,T)]
    assert p0==iz*w*w*chi/16+w*l*v/2-v*v
    expected=(z*(180*w**3*l**3*v-80*w**2*l*l*v*v+128*w*l*v**3-128*v**4)
              +chi*(15*w**4*l*l/2-6*w**3*l*v+10*w*w*v*v)-iz*w**4*chi*chi/8)
    assert t0==expected
    # chi nonzero gives Y=L_0^2 ~ chi/(24 z), u=delta L_0/L_0 -> -1 at z=0.
    assert (-sp.Rational(516,24**2)+sp.Rational(47,48)-sp.Rational(1,8))==-sp.Rational(1,24)
    # For chi=0 and nonzero constant L_0, K's only positive z-degree term is nonzero.
    rest=normal_image(k0,{2:one,4:zero})
    assert highest(rest,lambda e:e[0]-e[1])==(1,-432*z*l**3)


def verify():
    D,F,T=[transfer(row) for row in physical_strain_rows()]
    P=(D+16*l*y)/16
    assert not P.derivative(5) and F.derivative(6)==zero
    K=red(F,y,P); J=field(P,P,zero)-v*P
    tc=T.derivative(6); assert not tc.derivative(6) and not tc.derivative(5)
    t0=T-tc*t; deg=t0.degrees()[5]; assert deg<=2
    tt=(red(t0,y,P)*l**(2-deg)+tc*J)%rel
    finite_and_dominant(K,tt)
    middle_and_comparable(P,K,tt)
    bounded_nonzero(P,K,tt)
    print('M=0: exact raw reductions, both shear bands, four transport constraints, and the bounded edge verified.')


if __name__=='__main__':verify()
