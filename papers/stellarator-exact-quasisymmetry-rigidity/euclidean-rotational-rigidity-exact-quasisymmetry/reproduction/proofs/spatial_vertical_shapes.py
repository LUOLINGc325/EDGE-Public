"""Boundary steps for vertical strain poles and algebraic shear laws."""
import argparse
from math import prod
import subprocess

from flint import fmpq_mpoly_ctx
import sympy as sp

from planar_axis_certificate import ia, relation, w as raw_w
from spatial_finite_curvature import constant_amplitude
from spatial_arclength_certificate import reduced_rows
from spatial_contact_certificate import torsion_index
from spatial_homogeneous_certificate import build_system
from spatial_phase_poles import angular_band, exclude_fast_translation


def nonzero_radial(field, constraint, executable):
    ctx = fmpq_mpoly_ctx.get(("l","r","o","y"))
    l,r,o,y = ctx.gens()
    zero,one = ctx.constant(0),ctx.constant(1)
    point = (zero,zero,l,one,r,o,y,zero,zero,zero,zero)
    scale = field[3].compose(*point)
    rates = [field[i].compose(*point)-degree*coordinate*scale
             for i,degree,coordinate in zip((2,4,5,6),(1,1,1,2),(l,r,o,y))]
    rows = [constraint.compose(*point)]
    for _ in range(6):
        rows.append(sum((rows[-1].derivative(i)*rate for i,rate in enumerate(rates)),zero))
    commands = ['LIB "modstd.lib";','ring R=0,(y,o,r,l,h),dp;','option(redSB);',
                'ideal I='+','.join(map(str,rows))+',h*(l^2+1)*r-1;',
                'ideal G=modStd(I,1);','ideal H=145*l^2+117;',
                'if(size(reduce(H,G))==0){print("VERTICAL_RADIAL_VERIFIED");}','quit;']
    run = subprocess.run([executable,"--no-stdlib","-q"],input="\n".join(commands)+"\n",
                         capture_output=True,text=True,check=True)
    assert "VERTICAL_RADIAL_VERIFIED" in run.stdout.splitlines(),run.stdout+run.stderr


def dominant_first_strain(field, constraints):
    ctx = fmpq_mpoly_ctx.get(("R","O","Y","i"))
    r,o,y,imag = ctx.gens()
    zero,one = ctx.constant(0),ctx.constant(1)
    point = (zero,zero,one,zero,r,o,y,zero,zero,zero,zero)
    shape = (one,o,-2*imag,imag)
    O = sp.Symbol("O")
    pieces = []
    for j in range(1,5):
        # angular_band uses the original ring (r,o,Y at indices 4,5,6).
        original = constraints[j]+(6+2*j)*field[0].context().gens()[4]*constraints[j-1]
        assert not angular_band(original,4+j)
        band = angular_band(original,3+j).compose(*point)
        if j==1:
            assert band.compose(zero,o,zero,imag)==o**4
        value = band.compose(*shape) % (imag**2+1)
        pieces.append(sum(sp.Rational(str(c))*O**p[1]*sp.I**p[3] for p,c in value.to_dict().items()))
    assert sp.gcd_list(pieces,extension=sp.I) == O-sp.I
    top = angular_band(constraints[0],4).compose(*point)
    assert top == y*y+4*r**4
    radial = (zero,zero,one,zero,r,zero,zero,zero,zero,zero,zero)
    assert field[4].compose(*radial)-r*field[2].compose(*radial)==2*r-3*r*r
    assert constraints[0].compose(*radial)==4*r**4-r**3+22*r-8
    exclude_fast_translation(constraints)


def zero_radial(field, constraint):
    constant_amplitude(field,constraint)
    ctx = fmpq_mpoly_ctx.get(("a","b","g","h"))
    a,b,g,h = ctx.gens()
    zero = ctx.constant(0)
    angular = g-2*b
    point = (zero,zero,a,b,zero,angular,h-8*a*b-5*a*angular/2,zero,zero,zero,zero)
    relation = h*h-a*(6*b+5*g)*h+(g*g-2)*(4+g*b-6*b*b)
    assert not (constraint.compose(*point)-relation) % (a*a+b*b-1)


def algebraic_shear_zero():
    D,F,_ = reduced_rows()
    F = (F+5*ia**2*raw_w**2*D/3) % relation
    P,U,U2,U3,H = sp.symbols("P U U2 U3 H")
    def derivatives(f):
        jets = [f]
        for j in range(3):
            value = jets[-1]
            jets.append(sp.expand(value.diff(P)*U+value.diff(U)*U2+value.diff(U2)*U3-2*(j+1)*P*value))
        return jets
    first = derivatives(P)
    for sign in (1,-1):
        second = derivatives(1-sign*P)
        normalized = []
        for row,degree in ((D,4),(F,5)):
            terms = []
            for a,c in row.to_dict().items():
                jets = sum((j+1)*v for j,v in enumerate(a[3:9]))+sum((j+1)*v for j,v in enumerate(a[torsion_index:]))
                weight = (a[1]-a[0])//2+jets
                assert weight<=degree
                if weight!=degree:
                    continue
                assert not any(a[10:torsion_index]) and jets+a[2]//2+a[9]==degree and a[2]%2==0
                value = sp.Rational(str(c))*H**(a[2]//2)*(2-H)**a[9]
                value *= prod(b**n for b,n in zip(first,a[3:9]) if n)
                value *= prod(b**n for b,n in zip(second,a[torsion_index:]) if n)
                terms.append(value)
            normalized.append(sp.expand(sum(terms)))
        radial,terminal = normalized
        u2 = sp.cancel(-radial.subs(U2,0)/radial.diff(U2))
        def along(f):
            return sp.cancel(f.diff(P)*U+f.diff(U)*u2)
        f = (48*P**6-64*sign*P**5-4*P**4*U+32*P**4+8*sign*P**3*U
             -12*P**2*U**2-4*P**2+8*sign*P*U**2+3*U**3-3*U**2+U)
        raw = sp.cancel(terminal.subs({U2:u2,U3:along(u2)},simultaneous=True))
        assert sp.cancel(raw+64*f/(2*P-sign)**2)==0
        first_row = f.subs(P,sign)
        next_row = sp.expand((2*P-sign)*along(f)).cancel().subs(P,sign)
        assert sp.Poly(first_row,U).degree()==3 and sp.Poly(next_row,U).degree()==4
        assert sp.resultant(first_row,next_row,U)!=0


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--singular",default="Singular")
    executable=parser.parse_args().singular
    field,rows=build_system(4)
    dominant_first_strain(field,rows)
    zero_radial(field,rows[0])
    algebraic_shear_zero()
    nonzero_radial(field,rows[0],executable)
    print("Verified the complex angular boundary, vertical slope ideal and algebraic shear obstruction.")
