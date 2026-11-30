"""Physical zero-fibre null chart, exact Newton edges and the unique integer germ."""
import sympy as s
import spatial_curve_zero_fast_chart as C


def run():
    q,t,sg=C.q,C.t,C.sg
    d,f,T=C.rows()
    G,N,h=s.symbols('G N h')
    pr=s.symbols(' '.join(C.profile_names))
    data=dict(zip(C.profile_names,pr))
    A,m,k,h03,h13=[data[key] for key in ('A','m','k1','h03','h13')]
    data['h12']=A*k-2*A*m-h/2
    M=-s.I*(1-G)
    base=[0,0,s.I,M,M,2*M,6*M,N,-(1+2*G)*N,2*G*(1+2*G)*N,2*G*(1-2*G)*(1+2*G)*N]+[data[key] for key in C.profile_names]
    def evaluate(p,base):
        return s.expand(sum(s.Rational(str(co))*s.prod(a**int(n) for a,n in zip(base,e) if n)
                            for e,co in p.to_dict().items()))
    d0,f0=C.at_center(d),C.at_center(f)
    p0,p1=(evaluate(p,base) for p in (d0,f0))
    det=s.factor(s.diff(p0,N)*s.diff(p1,h)-s.diff(p1,N)*s.diff(p0,h))
    assert det==128*s.I*(G-1)**2*(2*G*G-G-4)
    answer={N:(8*G**2-16*G+5)/(256*G**3-384*G**2-384*G+512),
            h:(-88*G**2+116*G+59)/(16*G**2-8*G-32)}
    assert s.cancel(p0.subs(answer))==0 and s.cancel(p1.subs(answer))==0
    def run_cut(cut):
        C.cut=lambda p:cut(p)%(sg*sg+1)
        return C.elimin(*(C.cut(p) for p in (d,f,T)))
    def cf(p,i,j):
        return C.coefficient(C.coefficient(p,0,i),1,j)
    m0,n0=C.ms[0],C.ns[0]
    pars=dict(zip(C.profile_names,C.parameters))
    Koz=pars['h03']*(pars['A']*pars['k1']-2*pars['A']*pars['m']+3*pars['h12'])-pars['h13']
    # No bound in the other variable is used in these one-sided cuts.
    edge=run_cut(lambda p:p%(q**6))
    assert edge==24576*q**5*t**3*n0*Koz*(2*m0**2-3*sg*m0*n0*t*t-n0*n0*t**4)
    other=run_cut(lambda p:p%(t**2))
    assert not other
    both=run_cut(lambda p:((p%q**7)%t**4))
    e62,e53=cf(both,6,2),cf(both,5,3)
    val=s.factor(evaluate(e62,base).subs(answer))
    # This unit ratio reflects the exponent chosen when clearing the last
    # pivot. The pair e62,e53 is always obtained from the same computation.
    ratio=s.factor(val/((G-1)*(2*G-1)*(8*G*G-16*G+5)*(32*G**3-216*G**2+378*G-185)/(2*G*G-G-4)**2))
    assert not ratio.free_symbols and ratio!=0
    print('The two complete strip checks hold. The (6,2)-coefficient has no zero for -1<G<0.',flush=True)

    r,x,y,n,B=s.symbols('r x y n B')
    data['h12']=A*k-2*A*m-s.Rational(7,16)
    data['h13']=h03*(A*k-2*A*m+3*data['h12'])-18*B
    M0=-3*s.I/2;N0=s.Rational(5,192)
    center=[0,0,s.I]+[M0*s.factorial(j) for j in range(4)]+[N0,0,0,0]+[data[key] for key in C.profile_names]
    tangent=[0,0,0]+[y*s.rf(1-r,j) for j in range(4)]+[n+N0*x]+[n*s.rf(-r,j) for j in range(1,4)]+[0]*len(pr)
    at=lambda p:evaluate(p,center)
    def variation(p):
        return s.expand(sum(at(p.derivative(j))*v for j,v in enumerate(tangent) if v!=0))
    assert s.factor(at(e62))==51840 and s.factor(at(e53))==-51840*B
    final=s.factor(variation(e62)+(variation(e53)-at(e53)*x)/B)
    lin=[r*x-2*s.I*y,variation(d0),variation(f0)]
    matrix=s.Matrix([[s.diff(v,coord) for coord in (x,y,n)] for v in lin])
    char=r*(r-3)*(r+2)*(20*r**3-228*r**2+315*r+1350)
    mult=s.factor(matrix.det()/char)
    assert not mult.free_symbols and mult!=0
    assert s.Poly(20*r**3-228*r**2+315*r+1350,r).is_irreducible
    kernel=matrix.subs(r,3).nullspace()
    assert kernel==[s.Matrix([24,-36*s.I,1])]
    forced=s.factor(final.subs(r,3).subs(dict(zip((x,y,n),kernel[0]))))
    assert forced==-6739200
    print('lambda=-1: h=7/8, zJ=5/64, zw=K/18. Resonance r=3 excluded by -6739200.',flush=True)


if __name__=='__main__':run()
