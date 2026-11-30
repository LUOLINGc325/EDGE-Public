"""The finite-shear strong-p zero of curvature. Generate the four profile equations."""
from collections import defaultdict
from math import prod
import sys
import spatial_curve_strong_zero_chart as chart
import spatial_curve_strong_zero_series as js


def series_row(row, initial_order=0):
    result = defaultdict(lambda:js.zero)
    for exponent, value in row.to_dict().items():
        e = tuple(map(int,exponent))
        pattern = tuple((i,j) for i,j in enumerate(e[2:10]) if j)
        assert e[0] >= initial_order
        result[e[0]-initial_order, e[1], pattern] += value*prod(x**k for x,k in zip(js.pars,e[10:]) if k)
    return [(j,w,p,c) for (j,w,p),c in result.items() if c]


def profile_constraints(verbose=False):
    D,F,T = chart.rows()
    remainder, pivot, det = chart.elim(6)
    S = series_row(remainder,4)
    D,F = map(series_row,(D,F))
    q=[js.c,*js.U]; M=[js.M0,*js.V]
    def extract(row,j):
        return js.series(j,q[:j+1],M[:j+1]).v(row,j)

    assert not extract(D,0) and not extract(F,0)
    assert not extract(D,1)
    assert extract(F,1)==(48*js.M0*js.c*q[1]-M[1])/8
    M[1]=48*js.M0*js.c*q[1]
    d=-4*extract(D,2)
    f=-4*extract(F,2)
    d3=extract(D,3)
    assert d3.derivative(js.G.index(js.U[2]))==2*js.c
    q[3]=js.red(8*js.c*(d3-2*js.c*q[3]))
    g=js.red(-16*js.c*extract(F,3))
    assert not extract(S,0) and not extract(S,1)
    h=extract(S,2)
    rows=(d,g,f,h); profile=dict(zip(js.pro,js.pars))
    centers=(js.W0,js.M0,js.U[0])
    for row in rows:
        for i,x in enumerate(js.G):
            if x not in centers and x not in js.pars:assert not row.derivative(i)
    pivs=[24,-96*(profile['A']+js.W0**2),8,3072]
    labels=('h30','h13','h22','h40')
    for i,(row,name,piv) in enumerate(zip(rows,labels,pivs)):
        assert row.derivative(js.G.index(profile[name]))==piv
        for n in labels[i+1:]:assert not row.derivative(js.G.index(profile[n]))
        print('pivot',name,piv,'terms',len(row),flush=True)
        if verbose: print(row,flush=True)

    def at_center(raw):
        J=js.series(0,[js.c],[js.M0])
        return J.v(series_row(raw),0)
    assert at_center(pivot)==16*js.c and at_center(det)==16
    print('chart pivot and determinant',at_center(pivot),at_center(det),flush=True)
    return rows

if __name__=='__main__':profile_constraints('--full' in sys.argv)
