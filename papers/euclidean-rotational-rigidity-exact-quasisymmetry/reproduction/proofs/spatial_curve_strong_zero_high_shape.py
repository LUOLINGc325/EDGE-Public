"""Generate the exact physical remainder through its ninth coefficient."""
import spatial_curve_strong_zero_contact as lo
from flint import fmpq

def shape(depth=9):
    h=lo.js;c=h.c;G=h.G;U=h.U;V=h.V
    D,F,T=map(lo.series_row,lo.chart.rows())
    S=lo.series_row(lo.chart.elim(depth+4)[0],4)
    q=[c,*U]+[h.zero]*max(0,depth-7)
    M=[h.M0,*V]+[h.zero]*max(0,depth-7)
    M[1]=48*M[0]*c*q[1]
    def get(row,n):return h.series(n,q[:n+1],M[:n+1]).v(row,n)
    answer=[]
    for n in range(3,depth+1):
        d=get(D,n);co=c*(n-1)*(n-2)
        if n<=7:assert d.derivative(G.index(U[n-1]))==co
        q[n]=h.red((d-co*q[n])*(16*c)/((n-1)*(n-2)))
        if n>=4:
            f=get(F,n);co=fmpq(-n*(n-2)*(n-3),16)
            if n<=7:assert f.derivative(G.index(V[n-1]))==co
            M[n]=h.red(-(f-co*M[n])/co)
        row=get(S,n);answer.append(row)
        print('exact S',n,'terms',len(row),flush=True)
    return answer
