from flint import fmpq
import sys
import spatial_curve_strong_zero_contact as lo
h=lo.js;c=h.c;G=h.G;U=h.U;V=h.V
def run(depth):
    D,F,T=map(lo.series_row,lo.chart.rows())
    S=lo.series_row(lo.chart.elim(depth+4)[0],4)
    q=[c,*U];M=[h.M0,*V];M[1]=48*M[0]*c*q[1]
    def get(row,n):return h.series(n,q[:n+1],M[:n+1]).v(row,n)
    for n in range(3,depth+1):
        d=get(D,n);co=c*(n-1)*(n-2)
        assert d.derivative(G.index(U[n-1]))==co
        q[n]=h.red((d-co*q[n])*(16*c)/((n-1)*(n-2)))
        if n>=4:
            f=get(F,n);co=fmpq(-n*(n-2)*(n-3),16)
            assert f.derivative(G.index(V[n-1]))==co
            M[n]=h.red(-(f-co*M[n])/co)
        data=get(S,n);vs=(U[1],V[1],V[2])
        expected = (128*(5*h.W0-3*h.U[0]),384*(5*h.pars[1]-h.pars[2]-h.M0),384*(11*h.pars[1]-2*h.pars[2]-4*h.M0))
        i=n-3
        for x in vs[i+1:]:assert not data.derivative(G.index(x))
        pivot=data.derivative(G.index(vs[i]))
        assert pivot==expected[i]
        print('S',n,'polynomial terms',len(data),'next pivot',pivot,flush=True)
if __name__=='__main__':run(5)
