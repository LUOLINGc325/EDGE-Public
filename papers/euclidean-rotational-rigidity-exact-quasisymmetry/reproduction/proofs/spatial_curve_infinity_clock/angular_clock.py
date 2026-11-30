"""Remaining charts at P=sigma with one nonzero angular center or C nonzero."""
from fourth_rows import *
from itertools import combinations

def shapes(chart):
    W=chart=='W'
    get=lambda k:syms[names.index(k)]
    h,m,angular=(get(k) for k in ('H','m','h03'))
    C,D=sp.symbols('C D')
    repl={h12:D+get('A')*get('k1')-2*get('A')*m+3*h*angular-i0*h*m**2,
          angular:(C-i0*m**2)/3} if W else {h12:D+get('A')*get('k1')}
    def expand(f):
        for k,v in repl.items():f=f.subs(k,v)
        return sp.expand(f)
    matrix=[]
    powers=(2,0,-4,-4,-6)
    for j,k in enumerate(powers):
        row=physical()[j]
        for d in range(row.lo,k):
            lower=row.at(d)
            if not lower:continue
            assert j==0 and d==0
            assert all(not any(e[2:2+2*jets]) for e in lower.to_dict())
            if not W:assert sp.expand(expand(center(lower).diff(h))-4*i0*(D-2))==0
        left,right=[expand(f) for f in ind(row.at(k))]
        if W:
            cols=[left.coeff(D),left.coeff(Vq),right.coeff(C),right.coeff(Pq),
                  left.subs({D:0,Vq:0})]
            assert sp.expand(left-D*cols[0]-Vq*cols[1]-cols[4])==0
            assert sp.expand(right-C*cols[2]-Pq*cols[3])==0
        else:
            if j==0:
                left*=r+1
                right=sp.expand((r+1)*right-4*i0*(D-2))
            cols=[sp.cancel(left/Vq),right.coeff(D),right.coeff(Pq),right.subs({D:0,Pq:0})]
            assert sp.expand(right-D*cols[1]-Pq*cols[2]-cols[3])==0
        assert set().union(*(v.free_symbols for v in cols))<={r}
        matrix.append([sp.factor(v) for v in cols])
    mat=sp.Matrix(matrix)
    def det(m):
        p=sp.polys.matrices.DomainMatrix.from_Matrix(m)
        return sp.factor(p.domain.to_sympy(p.det()))
    if W:
        quintic=2*r**5-23*r**4+64*r**3-33*r**2-51*r+14
        assert not sp.polys.polytools.ground_roots(quintic)
        assert sp.cancel(det(mat)-2**32*i0*r*(r-1)**2*(r+1)**3*(r+2)**2*quintic/3)==0
        pure=mat[[0,1],[2,3]].det()
        assert not sp.cancel(pure+1024*(r+1)*(r**2+9*r+11))
        print('Zero U with (V,C) nonzero: full angular rank at every fractional exponent.',flush=True)
    else:
        allmin=[det(mat[list(indices),:]) for indices in combinations(range(5),4)]
        gcd=sp.Poly(sp.gcd_list(allmin),r).monic().as_expr()
        assert sp.expand(gcd-r**2*(r+1)*(r+2)*(r+3))==0
        print('Zero V and C with nonzero U: full angular rank, including the clock correction.',flush=True)
