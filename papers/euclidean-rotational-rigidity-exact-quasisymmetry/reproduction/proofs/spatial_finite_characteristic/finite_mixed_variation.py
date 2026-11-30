"""Exact first-normal differential module on the parametrized mixed surface."""
from finite_mixed_coordinates import *
from spatial_vertical_transport import profile_names
import time
def gauss(rows):
    basis=[];pivs=[]
    for arr in rows:
        x=arr[:]
        for j,b in zip(pivs,basis):
            t=x[j]
            if t:x=[v-t*w for v,w in zip(x,b)]
        p=next((j for j in (2,1,0) if x[j]),None)
        if p is not None:vv=x[p];x=[s/vv for s in x];pivs.append(p);basis.append(x)
    return basis,pivs

def setup():
    raw=eliminate();ts=1+len(profile_names);initial=(0,)*ts;ms=[(0,)*(1+profile_names.index(n))+(1,)+(0,)*(len(profile_names)-1-profile_names.index(n)) for n in ('m','k1')]
    Z=R.constant(0)
    def cell(q,d,key):
        if not q:return F()
        pair=part(q,d).get(key,())
        return evaluate(next((p for p in pair if p),Z))
    grad=[]
    for num,den in raw[:2]:# both denominators only depend on r
        assert all(not den.derivative(j) for j in (3,4,5))
        dm=cell(den,0,initial);grad.append([cell(num.derivative(j),0,initial)/dm for j in (3,4,5)])
    grad=[[F(),F(),F(1)]]+grad
    num=raw[2][0];crow=[cell(num.derivative(j),0,initial) for j in (3,4,5)]+[cell(num,1,ky) for ky in ms]
    # f -> (δr_1,δp_1) at fixed physical (r,x).
    br=(-rr,rr,F());bx=(-X,-X,F());bp=[(v-X.der(0)*b)/X.der(1) for b,v in zip(br,bx)]
    shape=(K,Y,V);J=[[gg-z.der(0)*a-z.der(1)*b for gg,a,b in zip(zg,br,bp)] for zg,z in zip(grad,shape)]
    print('matrix ready',flush=True);return J,crow
def solve1():
    J,c=setup();solutions=[];basis,pivs=gauss([c]);assert len(basis)==1
    for _ in range(2):
        v=basis[-1];cc=[adv(v[j],0)+sum((v[k]*J[k][j] for k in range(3)),F()) for j in range(3)]+[adv(b,0)-K*b for b in v[3:]];basis,pivs=gauss([*basis,cc]);print('pivots',pivs,flush=True)
    assert len(pivs)==3
    for para in (3,4):
        out=[F() for j in range(3)]
        for j,row in zip(pivs[::-1],basis[::-1]):out[j]=-row[para]-sum((x*g for x,g in zip(row[:3],out)),F())
        solutions.append(out);print('solution',para,[(len(s.n),len(s.d)) for s in out],flush=True)
        res=[adv(s,0)-K*s-sum((x*g for x,g in zip(row,out)),F()) for s,row in zip(out,J)]
        for j,x in enumerate(res):
            print('res',para,j,'terms',len(x.n),len(x.d),flush=True)
            if x:print('factors',[(len(g),e) for g,e in x.n.factor()[1]],flush=True)
            assert not x
    return J,c,solutions
if __name__=='__main__':solve1()
