"""Characteristic-zero exclusion of the bounded-p branch of the rational quartic."""
from math import prod
from spatial_finite_characteristic.finite_singular import sg
from flint import fmpq_mpoly_ctx
from spatial_curve_period_rows import quartic_rows, coefficient


def eliminate_profiles():
    raw_ring, rows = quartic_rows('weak linear', include_third=True)
    by_name = dict(zip(raw_ring.names(),raw_ring.gens()))
    assert coefficient(rows[0],1,3)==12*by_name['b']**3*by_name['h03']*(by_name['r']+2)
    ring = fmpq_mpoly_ctx.get(('r','q','mu','g','h','k','h30','h04','h22','ee','h40'))
    gen = ring.gens()
    pos = dict(zip(raw_ring.names(),range(len(raw_ring.names()))))
    weight = {'m':(2,1),'h12':(4,3),'k1':(5,1),'h30':(6,5),'h04':(7,4),
              'h22':(8,6),'P2':(9,5),'h40':(10,8)}
    def construct(raw,index,power):
        pol = coefficient(raw,0,power)
        assert pol.derivative(pos['P2'])==pol.derivative(pos['k2'])
        out = {}
        for e,c in pol.to_dict().items():
            if e[pos['h03']] or e[pos['k2']]:
                continue
            assert all(e[pos[n]]==0 for n in ('j','A','h13'))
            exp = [0]*11
            exp[0],exp[1] = e[pos['r']],e[pos['q']]
            bp = e[pos['b']]-(5,6,9)[index]
            for name,(i,w) in weight.items():
                exp[i] = e[pos[name]]
                bp += w*exp[i]
            assert bp<=0 and bp%3==0
            exp[3] = int(-bp//3)
            exp = tuple(exp)
            out[exp] = out.get(exp,0)+c
        return ring.from_dict(out)
    def remove_units(pol):
        if not pol:
            return pol
        exps = pol.to_dict().keys()
        unit = [0]*11
        for i in (0,1,3):
            unit[i] = min(e[i] for e in exps)
        return pol/ring.from_dict({tuple(unit):1})
    def substitute(pol,i,num,den):
        if not pol or pol.degrees()[i]==0:
            return pol
        degree = int(pol.degrees()[i])
        groups = {}
        for e,c in pol.to_dict().items():
            exp = list(e)
            n = int(exp[i])
            exp[i] = 0
            groups.setdefault(n,{})[tuple(exp)] = c
        combined = sum((ring.from_dict(group)*num**n*den**(degree-n)
                        for n,group in groups.items()),ring.constant(0))
        return remove_units(combined)
    labeled = [(name,value,i,power) for i,(name,value,powers) in enumerate(
        [('D',rows[0],range(5)),('F',rows[1],range(-1,7)),('T',rows[2],range(11))])
        for power in powers]
    names = [name+str(power) for name,value,i,power in labeled]
    equations = [construct(value,i,power) for name,value,i,power in labeled]
    pivots = []
    for i,off in [(4,4),(6,0),(5,2),(7,7),(8,6),(9,8),(10,15)]:
        f = equations[off]
        assert f.degrees()[i]==1
        den = f.derivative(i)
        assert len(den)==1 and all(den.degrees()[j]==0 for j in (2,4,5,6,7,8,9,10))
        pivots.append(tuple(int(den.degrees()[j]) for j in (0,1,3)))
        num = gen[i]*den-f
        equations = [substitute(pol,i,num,den) for pol in equations]
    print('nonzero pivot monomials, (r,q,g) exponents',pivots)
    active = [(name,pol) for name,pol in zip(names,equations) if pol]
    return ring,active


def discrete_branches(ring,active):
    for qval in (1,2):
        img = list(ring.gens())
        img[1] = ring.constant(qval)
        rows = [str(pol.compose(*img)) for name,pol in active]
        script = ('option(redSB);ring R=0,(s,g,mu,q,r),dp;ideal I='+','.join(rows)
                  +',q-'+str(qval)+',s*r*(r-1)*q*g-1;ideal G=std(I);G;quit;')
        output = sg(script)
        assert '?' not in output and 'G[1]=1' in output and 'G[2]' not in output, output
        print('q =',qval,'standard basis [1] over Q')


def remaining_branch(ring,active):
    v = fmpq_mpoly_ctx.get(('mu','q','r'))
    mu,q,r = v.gens()
    allowed_units = (r,r-1,q,q-1,q-2,9*q-4)
    def remaining(pol):
        return [f for f,n in pol.factor()[1] if all(f!=a and f!=-a for a in allowed_units)]
    def project(pol):
        degree = int(pol.degrees()[3])
        num,den = 2*r*r*(q-2)**2,4-9*q
        value = v.constant(0)
        for e,c in pol.to_dict().items():
            assert not any(e[4:])
            value += v.from_dict({(e[2],e[1],e[0]):c})*num**int(e[3])*den**(degree-int(e[3]))
        return value
    # Identify the branch equation from the physical negative F coefficient.
    r0,q0,mu0,g0 = ring.gens()[:4]
    fminus = dict(active)['F-1']
    expected = (q0-2)*(q0-1)*(r0-1)*((4-9*q0)*g0-2*r0*r0*(q0-2)**2)
    quotient = fminus/expected
    assert len(quotient)==1 and all(quotient.degrees()[i]==0 for i in range(1,11))
    labels,equations = [],[]
    for name,pol in active:
        value = project(pol)
        if not value:
            continue
        squarefree = prod(remaining(value),start=v.constant(1))
        if squarefree not in equations:
            labels.append(name)
            equations.append(squarefree)
    common = remaining(equations[0].resultant(equations[1],0))
    assert len(common)==1
    B = common[0]
    assert tuple(B.degrees())==(0,10,5)
    print('base pair',labels[:2],'resultant bidegree',(10,5))
    univariate = None
    for j in (4,5,6):
        other = equations[0].resultant(equations[j],0)
        proj = B.resultant(other,1)
        assert proj and proj.degrees()[0]==proj.degrees()[1]==0
        univariate = proj if univariate is None else univariate.gcd(proj)
    factors = remaining(univariate)
    assert set(map(str,factors))=={str(r-2),str(133*r-368)}
    print('additional rows',[labels[i] for i in (4,5,6)],'possible interior factors',list(map(str,factors)))


if __name__=='__main__':
    ring,active = eliminate_profiles()
    discrete_branches(ring,active)
    remaining_branch(ring,active)
