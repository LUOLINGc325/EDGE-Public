"""Exact checks for windows. Requires z3-solver."""
from fractions import Fraction as F
from itertools import combinations
from math import factorial, prod
from z3 import And, If, Or, Real, Solver, sat, unsat

assert __debug__

def partitions(labels):
    if not labels:
        yield ()
        return
    i, *rest = labels
    for p in partitions(rest):
        yield ((i,),)+p
        for j, block in enumerate(p):
            yield p[:j]+((i,)+block,)+p[j+1:]

def run(R, T, hi, left, right):
    B = F('.30006') + 4*(R-F('.5'))
    I = F('.250085') + F('3.5')*(R-F('.5'))
    g, lo, p = 1-2*B, F('.225'), R-F('.00004')
    g0 = g-F('.000015')
    lam = min(F('.129597')-71*(p-F('.53'))/26,
              F('.114992')-35*(p-F('.53528'))/11,
              F('.129255')-903*(p-F('.53'))/359)
    gaps = {
        'H': B-F('.000003')-max(F('.41960'),F('.300115')+4*(p-F('.5'))),
        'single': I-F('.25005')-F('3.5')*(p-F('.5')),
        'three': lam-T,
        'tau': T-(hi-g),
        'short': g0-(hi-g),
        'unique': min(2*lo-B,1-B-2*hi,2*g-hi),
        'center': min(1-3*B/2-hi,B-(1-lo-2*left)),
        'leaf': min(1-B-I-left,right-(B-lo),2*g-(B-lo)),
        'triples': lo+2*g-B,
        'six': 1-B-F('.4')-F('.6')*hi
    }
    print('R',R,'B',B,'I',I,'g',g)
    assert 11*g0>1 and 9*g>1 and 0<lo<hi<B and 0<left<right<B
    assert min(gaps.values())>0
    print('gaps',' '.join(f'{name}={v}' for name,v in gaps.items()))
    def J(q): return And(q>=lo,q<=hi)
    def L(y): return And(y>=left,y<=right)
    def A(y):
        ok = Or(*[And(J(q),*[q<=v for v in y]) for q in y])
        return If(And(ok,*[v<B for v in y]),2,0)
    def star(y):
        choices=[]
        for i,j in combinations(range(4),2):
            a,b=y[i],y[j]
            for h,q in enumerate(y):
                if h not in (i,j):
                    choices.append(And(J(q),L(a),L(b),a<q,b<q,a+q<B,b+q<B))
        return If(Or(*choices),-2,0)
    def central(y):
        allshort=And(*[a+b<B for a,b in combinations(y,2)])
        out=0
        for h,q in enumerate(y):
            other=y[:h]+y[h+1:]
            pairs=sum(If(And(L(a),L(b)),1,0) for a,b in combinations(other,2))
            out+=If(And(allshort,J(q)),6-2*pairs,0)
        return out

    for k in range(4,9):
        labels=range(k)
        x=[Real(f'x{i}') for i in labels]
        S=Solver()
        S.add(sum(x)==1,*[a>g for a in x],*[a<=b for a,b in zip(x,x[1:])])
        for i in range(1,k//2+1):
            for group in combinations(labels,i):
                u=sum(x[j] for j in group)
                S.add(Or(u<B,u>1-B))
        if k>=6:
            S.add(Or(*map(J,x)))
            assert S.check()==unsat
            print(k,'J absent')
            continue
        s=[Real(f's{i}') for i in labels]
        tau=1-sum(s)
        for a,b in zip(s,x):
            S.add(a<=b,a<=I,a>g+tau)
        for a,b in combinations(labels,2):
            S.add(Or(x[a]+x[b]<B,s[a]+s[b]>1-B))
        f={3:A,4:star,5:central}
        sums={j:0 for j in f}
        count={j:0 for j in f}
        for pi in partitions(labels):
            m=len(pi)
            if m<3: continue
            c=prod((-1)**(len(p)-1)*factorial(len(p)-1) for p in pi)
            count[m]+=1
            y=[sum(x[j] for j in p) for p in pi]
            sums[m]+=c*f[m](y)
        assert list(count.values())==([6,1,0] if k==4 else [25,10,1])
        # Require an example with a nonzero contribution before excluding unequal totals.
        assert S.check(sums[3]!=0)==sat
        assert S.check(sums[3]!=sums[4]+sums[5])==unsat
        print(k,'partitions',*count.values(),'nonzero sat, unequal unsat')

for row in ('.53332 .12052 .25380 .19990 .23346','.53532 .11482 .23205 .18490 .22070'):
    run(*map(F,row.split()))
print('OK')
