"""The unit-norm H characteristic curve, including finite nonzero generic curvature."""
from fast_universal_physical import cut,eliminate,profile
from finite_singular import sg
from flint import fmpq_mpoly_ctx

R=fmpq_mpoly_ctx.get(('v','h','k','x'))
v,h,k,x=R.gens();zero=R.constant(0);one=R.constant(1)
# k+u=h and g=-16*i*x at a characteristic direction i^2=-1.
def h_face(p):
    small,full=cut(p)
    assert not any(z for m,z in full.items() if not any(m[j] for j in (3,5,6,8)) and m[7])
    coeff=[zero,zero]
    for mm,b in small.to_dict().items():
        m=tuple(map(int,mm));ek,eu,ev,eq,eg,ea,eb,ei,*ep=m
        if eq or ea or eb:continue
        assert not any(ep)
        ix=(eg+ei)%4
        coeff[ix%2]+=b*(-16)**eg*(-1)**(ix//2)*k**ek*(h-k)**eu*v**ev*x**eg
    return coeff

def times_pair(c,p):
    return [a*c for a in p]

def verify():
    dh=-h*h-h*k+2*h+k*x
    dv=-2*h*k*k-2*h*k-2*h*v+4*h-2*k**3+k*k*x-4*k*k-4*k*v+v*x-2*v-4*x
    dx=x*(2-h)
    c=(-2*h*h*k*k-2*h*h*k-2*h*h*v+4*h*h+h*k*k*x-8*h*k*k+12*h*k+h*v*x-4*h*v-4*h*x-16*h-2*k**4+k**3*x+4*k**3-4*k*k*v+4*k*k*x+44*k*k+k*v*x+2*k*v-16*k*x+40*k-2*v*v+32*v+32*x-32)/(-2)
    raw=eliminate()
    for (num,den),rate in zip(raw[:2],(dh-v,dv)):
        assert h_face(num)==times_pair(rate,h_face(den))
    cn,cd=raw[2];nr=h_face(cn);dr=h_face(cd)
    assert dr==[one,zero] and nr==[zero,-2**39*c]
    assert dh-dx==(h-x)*(2-h-k)
    # Normalize C by k^4 near |k| >> |h|+1 and x bounded. The surviving terms are (1+v/k^2)^2.
    for m,co in c.to_dict().items():
        V,H,K,X=map(int,m)
        assert 2*V+H+K<=4
    top=sum((co*v**int(m[0]) for m,co in c.to_dict().items() if not m[1] and 2*m[0]+m[2]==4),zero)
    assert top==(1+v)**2
    def flow(f):
        return f.derivative(0)*dv+f.derivative(1)*dh+f.derivative(2)*v+f.derivative(3)*dx
    rows=[c]
    for _ in range(6):rows.append(flow(rows[-1])%c)
    generators=[str(f.compose(v,h,k,one)) for f in rows]
    source=('ring R=0,(v,h,k),dp;option(redSB);ideal I='+','.join(generators)+';'
            'ideal J=std(I);if(vdim(J)==6 && reduce((h-1)^6,J)==0){"CHECKED";};quit;')
    assert 'CHECKED' in sg(source)
    print('all six generic-curvature coefficients, both rates, the terminal and the x=1 fibre verified',flush=True)
if __name__=='__main__':verify()
