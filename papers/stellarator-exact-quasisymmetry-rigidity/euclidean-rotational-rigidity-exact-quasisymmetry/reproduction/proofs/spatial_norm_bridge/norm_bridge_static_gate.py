from norm_bridge_static_filter import *
import norm_bridge_special as ns
def go():
    ns.N=3;ns.base.cache_clear()
    raw=physical_strain_rows();j,ij,K=ns.base();th=mul(-ij/8,row(raw[0],2,jets(zero)));js=jets(th)
    g=baseimages();rawF=row(raw[1],3,js);rawT=row(raw[2],5,js)
    print('raw completed',len(rawF),len(rawT),flush=True)
    def at(pol,derive=0):
        for i in range(derive):pol=pol.derivative(3)
        im=list(g);im[3]=I;return redS(pol.compose(*im))
    assert not at(coef(rawT,2)) and not at(coef(rawT,2),1)
    chi=-2*P['A']*P['k1']+4*P['A']*P['m']+2*P['h12']-4
    assert coef(rawF,1)==(chi+fmpq(3,2))*(1+w*w)**2
    f2=at(coef(rawF,2));t2dd=at(coef(rawT,2),2);t3=at(coef(rawT,3))
    assert f2==-8*I*m*m*it*(2*H+1)
    gate=redS(8*H*t3+t2dd*f2)
    print('total',len(gate),flush=True)
    keys={a[0]-a[1] for a in gate.to_dict()}
    for n in sorted(keys):
        col=S.from_dict({(0,0,*a[2:]):c for a,c in gate.to_dict().items() if a[0]-a[1]==n})
        print('mode',n,len(col),str(col)[:650],flush=True)
        if n==-2:assert col==-1152*H*H*m**4
    assert -2 in keys
if __name__=='__main__':go()
