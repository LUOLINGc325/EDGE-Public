"""Indicial and weighted terms over a single normalized (z,w) germ."""
from math import prod
import spatial_curve_strong_zero_contact as inc
h=inc.js; ch=inc.chart;p=ch.p
c,r,b,u,v=h.c,h.r,h.W0,h.U[0],h.M0
D,F,T=ch.rows()
def form(poly,ells,ms):
    out=h.zero
    for j,w,pattern,co in inc.series_row(poly):
        assert j==0
        out += co*b**w*prod((ells+ms)[k]**i for k,i in pattern)
    return h.red(out)

def run():
    d0=p.coefficient(D,0,0); f0=p.coefficient(F,0,0)
    d1=p.coefficient(D,0,1); d2=p.coefficient(D,0,2)
    assert all(not row.derivative(j) for row in (d0,d1) for j in range(6,10))
    m=p.M;l=p.L
    known=32*l[0]*m[0]*m[1]-16*m[0]*m[2]-16*m[1]**2
    assert all(not (d2-known).derivative(j) for j in range(6,10))
    assert max(sum(e[6:10]) for e in f0.to_dict())==1
    ls=[-c];mm=[h.one]
    for j in range(3):
        ls.append(h.red(-c*(1+j)*ls[-1]))
        mm.append(h.red(c*(r-j)*mm[-1]))
    ff=form(f0,ls,mm)-form(f0,ls,[h.zero]*4)
    assert h.red(ff+r*(r-2)*(r-3)/16)==0
    for n in (r,r+2):
        left=[-h.one]
        for j in range(3):left.append(h.red(c*(n-1-j)*left[-1]-(1+j)*ls[j]))
        dd=h.red(sum((form(d0.derivative(2+j),ls,mm)*left[j] for j in range(4)),h.zero))
        assert dd==h.red(c*(n-1)*(n-2))

    q=[c,*h.U];M=[v,*h.V]; M[1]=48*v*c*u
    def jet(row,n):return h.series(n,q[:n+1],M[:n+1]).v(inc.series_row(row),n)
    dv=h.G.index(v)
    x=jet(D,3)
    assert x.derivative(dv).derivative(dv)==16*c*(12*u-b)
    assert not x.derivative(h.G.index(q[2])).derivative(dv)
    assert not x.derivative(h.G.index(q[3])).derivative(dv)
    a2=jet(D,2)*(-4); f2=jet(F,2)*(-4)
    assert h.red(f2.derivative(dv)-2*a2)==4*(-2*h.pars[0]-3*b*b-9*b*u+16*u*u)
    q[3]=h.red(8*c*(x-2*c*q[3]))
    S=inc.series_row(ch.elim(7)[0],4)
    s3=h.series(3,q[:4],M[:4]).v(S,3)
    assert s3.derivative(dv).derivative(dv)==-2048*c*(b+3*u)
    assert s3.derivative(h.G.index(q[2]))==128*(5*b-3*u)
    print('fixed shear: quadratic coefficients in v',8*c*(12*u-b),-1024*c*(b+3*u))
    print('F index',ff,'and D two-step index factor r(r+1)')
    print('D coefficient with quadratic M',known)
    print('D6,D7,D8 top weighted coefficients',10,30,21)
if __name__=='__main__':run()
