"""Unconditional top angular harmonic on W=i, before specializing any real profile."""
from norm_bridge_fourier import *
def go():
    raw=physical_strain_rows();j,ij,K=base();th=mul(-ij/8,row(raw[0],2,jets(zero)));js=jets(th)
    f=coef(row(raw[2],5,js),2)
    mx=max(m[0]+m[1] for m in f.to_dict());out=Fz
    for m,y in f.to_dict().items():
        ll,nn,_,ww,cc,bb,*pr=m
        v=y*t**int(mx-ll-nn)*(t*t+c)**int(ll)*(t*t-c)**int(nn)*(-i)**int(nn)/2**int(ll+nn)*i**int(ww)*c**int(cc)*inv**int(bb)
        for a,bj in zip(phys,pr):
            if bj:v*=a**int(bj)
        out+=v
    prm=dict(zip(names[9:torsion_index],phys));U=c-prm['m']**2+3*i*prm['h03']
    assert rem(out+32*c*U*U*t**int(mx-2))==0
    print('static angular coefficient -32 C(C-m^2+3i h03)^2/t^2',flush=True)
if __name__=='__main__':go()
