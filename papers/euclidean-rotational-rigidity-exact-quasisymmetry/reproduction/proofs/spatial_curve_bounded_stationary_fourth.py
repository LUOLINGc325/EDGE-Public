"""Necessary fourth Euclidean curl at every finite-speed, finite-strain zero of z."""
from math import prod
from pathlib import Path
import sys
import sympy as sy
from flint import fmpq, fmpq_mpoly_ctx

sys.path.insert(0, str(Path(__file__).resolve().parent / 'spatial_curve_strict_slow_fourth'))
import raw_fourth

names = ['w','L',*[f'M{j}' for j in range(12)],*raw_fourth.names[21:]]
ring = fmpq_mpoly_ctx.get(tuple(names))
generators = ring.gens()
w,L = generators[:2]
M = generators[2:14]
profile = generators[14:]
A,m,k,k2,P2,h30,h12,h03,h40,h22,h13,h04,*fifth = profile
zero = ring.constant(0)
one = ring.constant(1)


def bands(row):
    """The two lowest z powers after the symmetric-profile specialization."""
    terms = [(tuple(map(int,e)),v) for e,v in row.to_dict().items() if not e[28] and not e[31]]
    n = min(e[0]-e[1] for e,_ in terms)
    assert all((e[0]-e[1]-n)%2==0 for e,_ in terms)
    return n,[(e,v) for e,v in terms if e[0]-e[1]==n],[(e,v) for e,v in terms if e[0]-e[1]==n+2]


def evaluate(terms, jets, variation=None):
    """Substitution of L jets or its first variation at fixed w and fixed M jets."""
    out = zero
    for e,co in terms:
        cf = co*w**e[2]
        for x,power in zip((*M[:9],*profile),e[12:]):
            if power:
                cf *= x**power
        counts = e[3:12]
        if variation is None:
            out += cf*prod(x**n for x,n in zip(jets,counts) if n)
        else:
            for j,n in enumerate(counts):
                if n and variation[j]:
                    term = cf*n*variation[j]
                    for i,(x,power) in enumerate(zip(jets,counts)):
                        exponent=power-int(i==j)
                        if exponent:
                            term *= x**exponent
                    out += term
    return out


def verify():
    rows = raw_fourth.build()
    source = {(j,*pos):bands(rows[j-1][pos]) for j,pos in
              [(2,(1,0)),(3,(0,2)),(3,(2,0)),(4,(0,3)),(4,(1,2)),(4,(3,0))]}
    del rows
    # zD=H0-XL+O(z). Its coefficient of XL is exactly -1.
    H0=(-2*A*A*k+4*A*A*m-4*A*h12-2*A*k*w*w+4*A*m*w*w+5*A
        +3*L*w+2*h12*w*w-6*h30-4*w*w)
    raw_D = source[2,1,0]
    assert raw_D[0] == -2
    assert evaluate(raw_D[1],[L,zero,*([zero]*7)]) == H0
    assert evaluate(raw_D[1],[L,one,*([zero]*7)]) == H0-one

    def X0(poly):
        return ((A+w*w)*poly.derivative(0)+H0*poly.derivative(1)
                +sum((value*poly.derivative(2+j) for j,value in enumerate(M[1:])),zero))

    constant_jets = [L,H0]
    for j in range(7):
        constant_jets.append(X0(constant_jets[-1]))
    H1 = evaluate(raw_D[2],constant_jets)
    first_jets = [zero,H1]
    for j in range(1,8):
        v=first_jets[-1]
        first_jets.append(X0(v)+2*(w-L)*v+2*M[0]*constant_jets[j].derivative(0)
                          +H1*constant_jets[j].derivative(1))

    b,chi,v = sy.symbols('b chi v')
    pars = sy.symbols(' '.join(raw_fourth.names[21:]))
    vals = [b,b*(1-chi),v,*([0]*11),-b*b,*pars[1:5],
            b*b*(pars[6]-1-chi/2),pars[6],0,pars[8],pars[9],0,*pars[11:]]
    centres={}
    for key,(n,leading,second) in source.items():
        assert n == -2*(key[0]-1)
        # This equality is polynomial on the entire z=0 face, before imposing w=b.
        assert not evaluate(leading,constant_jets)
        v1=evaluate(second,constant_jets)+evaluate(leading,constant_jets,first_jets)
        centres[key]=sy.factor(sum(sy.Rational(str(c))*prod(value**int(j) for value,j in zip(vals,e) if j)
                                   for e,c in v1.to_dict().items()))
    assert centres[2,1,0]==0
    f,t=centres[3,0,2],centres[3,2,0]
    joint = centres[4,0,3]+2*b*(2*chi-1)*t/3+2*b**3*chi*(2*chi-1)*f/3
    assert sy.expand(joint+2*b**3*(chi-1)**2*(2*chi-1)/3)==0
    v22=sy.solve(f,pars[9])
    assert len(v22)==1 and not (sy.diff(f,pars[9])).free_symbols
    v40=sy.solve(t.subs(pars[9],v22[0]),pars[8])
    assert len(v40)==1 and not (sy.diff(t,pars[8])).free_symbols
    factor=(chi-1)**2*(2*chi-1)
    predicted={(4,0,3):-2*b**3*factor/3,(4,1,2):-2*b**4*factor,
               (4,3,0):-2*b**6*factor*(2*chi+3)/3}
    for key,wanted in predicted.items():
        value=sy.factor(centres[key].subs(pars[9],v22[0]).subs(pars[8],v40[0]))
        assert sy.expand(value-wanted)==0
        print('Raw curl',key,'requires',value,'=0',flush=True)


if __name__=='__main__':
    verify()
