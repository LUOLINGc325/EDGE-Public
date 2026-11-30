"""Global genus-one, degree-two curvature criterion, checked from the first original strain row."""
from flint import fmpq_mpoly_ctx,fmpq
from spatial_contact_certificate import physical_strain_rows,torsion_index
from planar_axis_certificate import names
import sympy as S
def original_D():
    R=fmpq_mpoly_ctx.get(('v','a','ia','b','ib',*names[9:torsion_index]))
    v,a,ia,b,ib,*profiles=R.gens();field=dict(zip(names[9:torsion_index],profiles));A=field['A'];zero=R.constant(0)
    def red(q):return (q%(a*ia-1))%(b*ib-1)
    Q=red(-a**4*ib**2+(2*A-b*b/8)*a*a+(2*A*ib-b/8)*a-fmpq(1,16))
    def norm(q):return red(q%(v*v-Q))
    dv=Q.derivative(1)/2
    def X(q):return norm(q.derivative(0)*dv+q.derivative(1)*v-q.derivative(2)*ia*ia*v)
    w=b*v;L=(b-ia)*v;M=norm((b*dv-b*b*Q-A+a**4)*ia*ia/2)
    jets=[]
    for q in [L,M]:
        terms=[q]
        for j in range(3):terms.append(X(terms[-1]))
        jets.extend(terms)
    images=[a,ia,w,*jets[:4],zero,zero,*profiles,*jets[4:]]
    row=zero
    for mon,cf in physical_strain_rows()[0].to_dict().items():
        add=R.constant(cf)
        for e,r in zip(mon,images):
            if e:add=norm(add*r**int(e))
        row+=add
    bands={}
    for mon,cf in norm(row).to_dict().items():
        m=list(map(int,mon));key=(m[0],m[1]-m[2]);m[:3]=[0]*3
        bands.setdefault(key,{})[tuple(m)]=cf
    return {key:S.sympify(str(R.from_dict(val)).replace('^','**')) for key,val in bands.items()}
def main():
    a,b,d,A,m,k,j,P,T=S.symbols('a b d A m k1 h12 P T');ib=S.symbols('ib')
    D=-a**4/b**2+d*a**3+(2*A-b*b/8)*a*a+(2*A/b-b/8)*a-S.Rational(1,16)
    M=S.cancel((b*S.diff(D,a)/2-b*b*D-A+a**4)/(2*a*a));J=S.expand((b-1/a)**2*D+M*M)
    assert S.factor(J.coeff(a,2)-b*d*(b**3*d+2)/4)==0
    assert S.factor(J.coeff(a,1)+d*(-16*A*b**4+b**6+12*b**3*d+8)/16)==0
    rem=D.subs({d:-2/b**3,A:(b**6-16)/(16*b**4)})
    assert S.factor(rem+(16*(a*b+1)**2*((a*b)**2+1)+b**6-16)/(16*b**6))==0
    trace=(b*b*D.subs(d,0)+a**4+A)/(2*a*a)
    assert S.factor(trace-(16*A-b*b)*((b+1/a)**2+b*b)/32)==0
    rows=original_D();rows={key:S.factor(val.subs(ib,1/b).subs(j,P+A*k-2*A*m).subs(A,(T+b*b)/16)) for key,val in rows.items()}
    p0=S.solve(rows[0,1],P)[0];k0=S.solve(rows[0,0].subs(P,p0),k)[0]
    ds=[S.fraction(S.factor(rows[0,i].subs(P,p0).subs(k,k0)))[0] for i in (2,-1)]
    out=S.factor(S.resultant(*ds,m)/(65536*b**4))
    poly=S.Poly(out,T,b)
    assert len(poly.terms())==15 and all(int(aa[1])%2==0 and cf>0 for aa,cf in poly.terms())
    assert poly.coeff_monomial(b**6)==262144
    print('two infinity norm conditions, real sum of squares, positive trace checked',flush=True)
    print('all',len(poly.terms()),'coefficients of the original D resultant are positive:',out,flush=True)
if __name__=='__main__':main()
