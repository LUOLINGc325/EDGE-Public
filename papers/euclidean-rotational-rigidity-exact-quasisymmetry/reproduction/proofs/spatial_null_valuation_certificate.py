"""Exact full-profile rows along the nonzero complex null directions."""
from flint import fmpq_mpoly_ctx, nmod_mat
from spatial_arclength_certificate import reduced_rows
from spatial_phase_certificate import curvature_leading_form
from spatial_homogeneous_certificate import build_system, physical_to_strain, strain_norm
from spatial_contact_certificate import physical_strain_rows, strain_derivative, grading,torsion_index
from planar_axis_certificate import a,ia,w,p,p1,p2,A,m,k1,h12,h03,ring,zero,one,names,relation

def weight_part(poly,h):
    return ring.from_dict({e:v for e,v in poly.to_dict().items() if grading(e)[2]==2*h})

def at_null(poly,zero_profile=False,unit_x=False):
    """Return real and imaginary polynomials with M_j=σL_j. Optionally take σz=1."""
    tables=[{},{}]
    for exp,coef in poly.to_dict().items():
        if zero_profile and (exp[10] or exp[names.index('h03')]):continue
        e=list(exp)
        phase=0
        for j in range(len(names)-torsion_index):
            n=int(e[torsion_index+j])
            if n:
                assert j<6
                e[3+j]+=n;e[torsion_index+j]=0;phase+=n
        if unit_x:
            power=int(e[0]-e[1]);assert power%2==0
            phase-=power//2
            e[0]=e[1]=0
        sign=(-1)**((phase%4)//2)
        dest=tables[phase%2];key=tuple(e)
        dest[key]=dest.get(key,0)+sign*coef
    return tuple(ring.from_dict(t)%relation for t in tables)

def verify(rows):
    """Determine the first forcing and its successor when the first vanishes."""
    D,F,T=rows
    chi=2*h12-2*A*k1+4*A*m-4
    for row,height in zip(rows,(4,5,7)):
        assert all(grading(e)[2]%2==0 for e in row.to_dict())
        assert at_null(weight_part(row,height))==(zero,zero)
        assert at_null(weight_part(row,height-1))==(zero,zero)
        assert at_null(weight_part(row,height-2),True)==(zero,zero)
    mock=list(ring.gens())
    for j in range(9,torsion_index):mock[j]=one if names[j]=='m' else zero
    for row,height in zip(rows,(4,5,7)):
        real,imag=at_null(weight_part(row,height-2))
        rr,ii=real.compose(*mock),imag.compose(*mock)
        assert (real-m*m*rr-3*h03*ii)%relation==0
        assert (imag-m*m*ii+3*h03*rr)%relation==0
    z=a*a
    assert at_null(weight_part(D,2))==(-8*p*(m*m*w+3*h03*z),-8*p*(m*m*z-3*h03*w))
    assert at_null(weight_part(D,1))==(chi*(z+w*w*ia*ia)+3*w*p*ia*ia-p1*ia*ia,(2-4*chi)*p)
    zz=list(ring.gens());zz[10]=zero;zz[names.index('h03')]=zero
    for row,h in [(D,3),(F+k1*D,4),(T+k1*w*strain_derivative(D),6)]:
        assert not weight_part(row,h).compose(*zz)
    chi0=chi.compose(*zz)
    U,H=w,p
    expect=-p2+(10*H-U-5*U**2/3-12*chi0-one/3)*p1+8*H**3+(16*chi0-18-22*U)*H**2+(5*U**3+(10-38*chi0)*U**2/3-(12*chi0+11)*U+(50*chi0-40)/3)*H+5*chi0*(U**2-1)**2/3
    assert at_null(weight_part(F,2),True,True)==(expect,zero)
    b1=chi0*(U*U-1)+(3*U+2-4*chi0)*H
    du=(1+U)*(1-U+2*H);dh=b1-2*H*(U-H)
    b2=4*(U-H)*b1+b1.derivative(2)*du+b1.derivative(3)*dh
    ff=list(ring.gens());ff[4]=b1;ff[5]=b2
    residual=expect.compose(*ff)
    formula=8*H**3+(8*U-32*chi0)*H**2+((4*chi0-15)*U**2-(16*chi0+30)*U+32*chi0**2-4*chi0-21)*H-chi0*(U**2-1)*(8*chi0+4+6*U)
    assert residual==formula
    assert residual.derivative(3).derivative(3).derivative(3)==48
    print('Characteristic coefficients, forced endpoint and nonzero cubic verified in the original rows.')

def verify_forced_graph(strain_rows):
    """Certify the characteristic branch for arbitrary first forcing, including its endpoint."""
    R=fmpq_mpoly_ctx.get(('x','w','l','r','k'))
    x,w,l,r,k=R.gens();zero=R.constant(0)
    b=r+2*(l+x)
    D=4*l+w-x
    graph=r*D+(1-k)*l*(w+x)
    rates=[2*x*(w-l),w*w+x*x+2*x*l,-2*l*(l+x),
           x*x+3*x*l/2-x*b/2+w*l/2+w*r/2+2*l*r-2*r*r-k*l*(w+x)/2,-2*r*k]
    def diff(poly):
        return sum((poly.derivative(i)*value for i,value in enumerate(rates)),zero)
    assert diff(graph)%graph==0
    c=rates[3]+r*r+b*b
    d=diff(b)+2*r*b
    e=diff(c)+r*c+b*d
    f=diff(d)+b*c+r*d
    ljets=[l,rates[2],l*(c-d),l*(e-f)]
    def add(parts,val,power):
        parts[power%2]+=(-1)**((power%4)//2)*val
    raws=reduced_rows()
    for h,raw,full in zip((4,5,7),raws,strain_rows):
        num,den=physical_to_strain(curvature_leading_form(raw,h))
        num=num/strain_norm
        nden=int(den.degrees()[0])
        null_source=weight_part(full,h-2).to_dict()
        padding=max([nden]+[(int(exp[1])-int(exp[0]))//2 for exp in null_source])
        vec=[w,l,l,r,b,R.constant(1),c,d,e,f]
        parts=[zero,zero]
        for exp,co in num.to_dict().items():
            assert not exp[6]
            n=int(exp[0])-nden
            phase=-n+int(exp[3]-exp[5]-exp[8]-exp[10])
            v=co*x**(padding+n)
            for a,g in zip(exp[1:],vec):v*=g**int(a)
            add(parts,v,phase)
        for exp,co in null_source.items():
            if any(exp[i] for i in range(9,torsion_index) if names[i]!='m'):continue
            nz=int(exp[0]-exp[1]);assert nz%2==0
            n=nz//2
            phase=-n+int(sum(exp[torsion_index:]))
            v=co*k*x**(padding+n)*w**int(exp[2])
            for j in range(4):v*=ljets[j]**int(exp[3+j]+exp[torsion_index+j])
            add(parts,v,phase)
        assert all(v%graph==0 for v in parts),h
    print('All three physical null endpoint equations and graph invariance hold identically.')


def verify_transverse_jacobian():
    """Hold Z,W,L fixed and vary n=L+σM, ρ, ω and Y on the ordinary null graph."""
    _, constraints = build_system(3)
    prime, sigma = 1009, 469
    point = (540, 2, 1, 469, 403, 827, 637, 0, 0, 0, 0)
    def evaluate(poly):
        value = poly(*point)
        return int(value.p)*pow(int(value.q), -1, prime) % prime
    assert all(evaluate(q) == 0 for q in constraints)
    rows = [[-sigma*evaluate(q.derivative(3))]
            + [evaluate(q.derivative(i)) for i in (4, 5, 6)] for q in constraints]
    assert nmod_mat(rows, prime).det() == 911
    print("Nonzero transverse Jacobian 911 verified modulo 1009.")


if __name__ == "__main__":
    rows = physical_strain_rows()
    verify(rows)
    verify_forced_graph(rows)
    verify_transverse_jacobian()
