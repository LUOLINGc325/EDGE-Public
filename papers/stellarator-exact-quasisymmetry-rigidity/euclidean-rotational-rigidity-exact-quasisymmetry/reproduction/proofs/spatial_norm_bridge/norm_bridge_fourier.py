from norm_bridge_special import *
from math import comb
F=fmpq_mpoly_ctx.get(('t','d','C','b','i',*names[9:torsion_index]))
t,d,c,inv,i,*phys=F.gens();Fz=F.constant(0)
def rem(f):return (f%(i*i+1))%(c*inv-1)
def pull(f):
    out=Fz;tl=max(m[0]+m[1] for m in f.to_dict());wd=f.degrees()[3]
    for m,y in f.to_dict().items():
        ll,nn,_,ww,cc,bb,*profile=m
        p=y*t**int(tl-ll-nn)*(t*t+c)**int(ll)*(t*t-c)**int(nn)*(-i)**int(nn)/2**int(ll+nn)*(i*(t+d))**int(ww)*(t-d)**int(wd-ww)*c**int(cc)*inv**int(bb)
        for a,bj in zip(phys,profile):
            if bj:p*=a**int(bj)
        out+=p
    P=dict(zip(names[9:torsion_index],phys));zs=F.gens();zs=list(zs);hi=5+names[9:torsion_index].index('h12')
    zs[hi]=(F.constant(fmpq(5,2))-4*P['A']*P['m']+2*P['A']*P['k1'])/2
    return rem(out.compose(*zs))
def go():
    D,A,T=physical_strain_rows();j,ij,K=base();th=mul(-ij/8,row(D,2,jets(zero)));js=jets(th)
    for z,mx in ((T,5),(A,3)):
        f=pull(coef(row(z,mx,js),2));print('row',mx,'degrees',f.degrees(),flush=True)
        f=rem(f*c);power=0
        while f and not f%(t-d):f=f//(t-d);power+=1
        while f and not f%t:f=f//t
        while f and not f%d:f=f//d
        print('t-d factor',power,'terms',len(f),flush=True)
        ans=[];cols=[]
        for k in range(f.degrees()[0]+1):
            col=F.from_dict({(0,*m[1:]):y for m,y in f.to_dict().items() if m[0]==k})
            if col:
                cols.append(col);ans.append(str(col));print('mode',k,len(col),str(col)[:410],flush=True)
        prm=dict(zip(names[9:torsion_index],phys));m=prm['m'];hh=prm['h03'];minus=c-m*m-3*i*hh;plus=c-m*m+3*i*hh
        big=d*d*minus+c*plus;dif=d*d*minus-c*plus
        if mx==5:assert len(cols)==1 and rem(cols[0]+32*big*big+d*d/2)==0
        else:assert len(cols)==2 and rem(cols[0]+d*cols[1]+big*(16*dif+2*i*d)-192*i*d*d*c*prm['A']*hh)==0
if __name__=='__main__':go()
