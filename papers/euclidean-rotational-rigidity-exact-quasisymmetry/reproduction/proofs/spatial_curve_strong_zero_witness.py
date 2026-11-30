from flint import fmpq
import sys
import spatial_curve_strong_zero_contact as lo
h=lo.js; C=h.C;gs=h.G;zero,one,c=h.zero,h.one,h.c
def inv(x):
    assert len(x)==1, str(x)
    [(e,k)]=x.to_dict().items();assert sum(e)==int(e[0])<=1
    return -16*c/k if e[0] else one/k
def sub(x,img):return h.red(x.compose(*img))
def run(depth):
    rows=lo.profile_constraints()
    values={'A':1,'m':2,'k1':3,'P2':0,'k2':4,'h12':5,'h03':2,'h04':1}
    pr={k:C.constant(v) for k,v in values.items()};B=one;M0=one;Q1=2*one
    base=list(gs); base[:3]=[c,B,M0];base[4]=Q1
    for j,key in enumerate(h.pro):
        if key in pr:base[18+j]=pr[key]
    for ro,key in zip(rows,('h30','h13','h22','h40')):
        idx=18+h.pro.index(key);coef=sub(ro.derivative(idx),base)
        val=sub(ro-h.pars[h.pro.index(key)]*ro.derivative(idx),base)
        pr[key]=h.red(-val*inv(coef));base[idx]=pr[key]
    print('specialization',pr,'b,u,v',B,Q1,M0,flush=True)
    for ro in rows:assert not sub(ro,base)
    RR=[[(n,w,p,sub(co,base)) for n,w,p,co in lo.series_row(r)] for r in lo.chart.rows()]
    h.W0=B;h.pars=[pr[k] for k in h.pro]
    q=[c,Q1,c*h.U[1]]+[zero]*(depth-2);M=[M0,48*M0*c*Q1,h.V[1],c*h.V[2]]+[zero]*(depth-3)
    vvars=[h.U[1],h.V[1],h.V[2]];gi=[gs.index(z) for z in vvars]
    def get(n,j):
        f=h.series(n,q[:n+1],M[:n+1])
        return f.v(RR[j],n)
    for n in range(depth+1):
        if n>=3:
            q[n]=h.red(-get(n,0)*inv(c*(n-1)*(n-2)))
        assert not get(n,0),(n,str(get(n,0)))
        if n>=4:
            M[n]=h.red(-get(n,1)*inv(C.constant(fmpq(-n*(n-2)*(n-3),16))))
        assert not get(n,1),(n,str(get(n,1)))
        val=get(n,2)
        print(n,'T',len(val),str(val)[:520],flush=True)
        if not val:continue
        cand=[(x,j) for x,j in zip(vvars,gi) if val.degrees()[j]==1 and len(val.derivative(j))==1 and sum(next(iter(val.derivative(j).to_dict())))<=1 and not any(val.derivative(j).degrees()[k]>0 for k in gi)]
        if cand:
            x,j=cand[0];coeff=val.derivative(j);im=h.red(-(val-x*coeff)*inv(coeff))
            subimg=list(gs);subimg[j]=im
            q=[sub(a,subimg) for a in q];M=[sub(a,subimg) for a in M]
            print('pivot',n,x,coeff,'substitute',im,flush=True)
        elif not any(val.derivative(j) for j in gi):
            assert n==10 and val==C.constant(fmpq(-109931656292015,10368))
            return
    raise AssertionError('missing tenth-order obstruction')
if __name__=='__main__':run(10)
