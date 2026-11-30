"""All symmetric bounded zero-fibre charts, over characteristic zero."""
from pathlib import Path
from functools import reduce
import os
import subprocess
import sympy
from weak_base_elim import *


def sub(f, i, n, den):
    if not f:
        return f
    degree = int(f.degrees()[i])
    groups = {}
    for exponent, coefficient in f.to_dict().items():
        key = list(exponent)
        j, key[i] = int(key[i]), 0
        groups.setdefault(j, {})[tuple(key)] = coefficient
    return simplify(sum((P.from_dict(co)*n**j*den**(degree-j) for j,co in groups.items()), zero))


def possible(f, lo=0, hi=sympy.oo):
    power = int(f.degrees()[2])
    coeff = f.to_dict()
    poly = sympy.Poly.from_list([int(coeff.get((0,0,i,0,0),0)) for i in reversed(range(power+1))], sympy.Symbol('x'))
    if power == 1 and (poly.eval(0)==0 or poly.eval(1)==0):
        return False
    return poly.count_roots(lo,hi)>0


def test_fibres(fs, polynomial, name):
    for f, _ in prn(polynomial).factor()[1]:
        if not possible(f):
            continue
        print(name, 'checking d of degree', f.degrees()[2], flush=True)
        rows=[fs[k] for k in ('D0','D1','T9','T8','T7','T6','T3')]
        if any(z.degrees()[4] for z in rows):
            variables, inverses = '(j,M,v,b)', 'j*v*(v-1)*(v-d)*b-1'
        else:
            variables, inverses = '(j,M,v)', 'j*v*(v-1)*(v-d)-1'
        program = ('ring R=(0,d),'+variables+',dp;minpoly='+str(f)+';ideal E='+
                   ','.join(map(str,rows))+','+inverses+';ideal G=std(E);print(G);quit;')
        output = subprocess.check_output([os.environ.get('SINGULAR','Singular'),'-q'],input=program,text=True)
        assert '?' not in output and '1' in output.splitlines() and output.strip().endswith('1'), output


def fixed(uvalue):
    fs = {k:sub(f,3,P.constant(uvalue),one) for k,f in ext('generic').items()}
    a, bb = fs['D0'], fs['D1']
    E = simplify(a.resultant(bb,0))
    bases = [f for f,n in E.factor()[1] if f.degrees()[1]>0]
    assert len(bases)==2
    for q in bases:
        vals = []
        for j in ('T9','T8','T7','T6'):
            v0 = q.resultant(simplify(a.resultant(fs[j],0)),1)
            if v0:
                vals.append(v0)
        c = prn(reduce(lambda z,y:z.gcd(y),vals))
        facs = [f for f,n in c.factor()[1]]
        lo, hi = (1,sympy.oo) if uvalue==fmpq(-2,3) else (0,1)
        print('fixed u',uvalue,'basis v degree',q.degrees()[1],'scalar factors',list(map(str,facs)),flush=True)
        assert not any(possible(f,lo,hi) for f in facs)


def secondary_one(fs):
    # The second factor of the projection is linear in b.
    nn, dd = 2-10*d, (d-1)*(d+3)
    ds = {k:sub(f,4,nn,dd) for k,f in fs.items()}
    E = simplify(ds['D0'].resultant(ds['T9'],0))
    q = next(f for f,n in E.factor()[1] if f.degrees()[1]>0)
    assert all(f==q or f==d+3 for f,n in E.factor()[1])
    cs=[]
    for key in ('T8','T7','T6'):
        h = ds['D0'].resultant(ds[key],0)
        cs.append(q.resultant(h,1))
    test_fibres(ds,reduce(lambda z,y:z.gcd(y),cs),'u=-1 secondary')


def one_clock_pivot(fs,L,K):
    # On the L=0 chart eliminate v, then the scale b.
    ell = simplify(L)
    den = ell.derivative(1)
    assert all(f in (d+1,d+3) for f,n in den.factor()[1])
    vv = v*den-ell
    ks=sub(K,1,vv,den)
    nontrivial=[f for f,n in ks.factor()[1] if f!=d+1]
    assert len(nontrivial)==1 and nontrivial[0].degrees()[4]==1
    b0=nontrivial[0]
    bd=b0.derivative(4)
    assert all(f in (d-1,d+3) for f,n in bd.factor()[1])
    ds={k:sub(sub(f,1,vv,den),4,b*bd-b0,bd) for k,f in fs.items()}
    cs=[ds['D0'].resultant(ds[j],0) for j in ('T9','T8','T7','T6')]
    gg=prn(reduce(lambda z,y:z.gcd(y),cs))
    assert all(f in (d,d-1,d+3) for f,n in gg.factor()[1])


def exceptional(which):
    fs,common,F,H = base(which)
    assert not any(common.degrees())
    A,B=fs['D0'],fs['D1']
    G,L,K=linear(A,B)
    assert not any(simplify(G).degrees())
    if which=='minusone':
        one_clock_pivot(fs,L,K)
    else:
        assert not any(simplify(L).degrees())
    Q=simplify(F.resultant(H,1))
    arms=[f for f,n in Q.factor()[1]]
    expected=2 if which=='minusone' else 1
    assert len(arms)==expected
    T={j:simplify(subst(fs[j],L,K)) for j in ('T8','T7')}
    for q in arms:
        degree=int(q.degrees()[4])
        if which=='minusone' and degree==1:
            assert q in (d*d*b+2*d*b+10*d-3*b-2,-(d*d*b+2*d*b+10*d-3*b-2))
            secondary_one(fs)
        else:
            projections=[q.resultant(simplify(H.resultant(t,1)),4) for t in T.values()]
            assert all(projections)
            test_fibres(fs,projections[0].gcd(projections[1]),'u '+which+' main')


def main():
    assert not any(load('minusthree')['D3'].degrees())
    print('u=-3 has a nonzero constant D row.',flush=True)
    for u0 in (fmpq(-2,3),fmpq(-7,16)):
        fixed(u0)
    exceptional('minustwo')
    exceptional('minusone')
    print('Every bounded symmetric shape is excluded losslessly.',flush=True)


if __name__=='__main__':
    main()
