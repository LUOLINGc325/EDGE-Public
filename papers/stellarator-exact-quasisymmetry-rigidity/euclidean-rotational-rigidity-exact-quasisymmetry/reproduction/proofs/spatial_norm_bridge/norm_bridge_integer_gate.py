from norm_bridge_slow_integer import *
import norm_bridge_slow_integer as mod
from flint import fmpq_mpoly_ctx
S=fmpq_mpoly_ctx.get(('t','it','r','ir','i','im',*names[9:torsion_index]))
t,it,rv,ir,I,im,*sp=S.gens();SZ=S.constant(0);ONE=S.constant(1);pr=dict(zip(names[9:torsion_index],sp));m=pr['m']
def simp(p):return (((p%(t*it-1))%(rv*ir-1))%(I*I+1))%(m*im-1)
def go(kind,N=3):
    mod.N=N;raw=physical_strain_rows();EJ=-s*J.derivative(2);Pi=rd(8*J+(eps*eps-16*eps*EJ)*n)
    th=mul(-inv(Pi),row(raw[0],2,jets(zero)));zz=jets(th);F,T=[row(q,mx,zz) for q,mx in zip(raw[1:],(3,5))]
    # For dynamic t/(t-d), write t=d(1+r)/(1-r) if useful; here keep denominators cleared explicitly later.
    coeff=fmpq(-1,24) if kind=='static' else 0
    def evaluate(pol):
        wd=max((e[3] for e in pol.to_dict()),default=0)
        out=SZ;dth=I*m if kind=='dynamic+' else -I*m
        for key,y in pol.to_dict().items():
            a,nn,ss,ww,cc,bb,B_,dp,*par=key;assert not ss and not B_
            term=y*((t+m*m*it)/2)**int(a)*(-I*(t-m*m*it)/2)**int(nn)*m**int(2*cc)*im**int(2*bb)*coeff**int(dp)
            if kind=='static':term*=I**int(ww)
            else:term*=((I*(t+dth))**int(ww)*(t-dth)**int(wd-ww))
            for h,p in zip(sp,par):
                if p:term*=h**int(p)
            out+=term
        out=simp(out)
        if kind!='static':
            sign=1 if kind=='dynamic+' else -1
            im0=list(S.gens());im0[im0.index(pr['h04'])]=(-8*pr['A']*(2*m-pr['k1'])**2+(64-8*sign)*m-26*pr['k1'])/48
            out=simp(out.compose(*im0))
        return out,wd
    rows=[]
    for z in (F,T):
        r0=cf(z,2);r1=cf(z,3)
        g0,k=evaluate(r0);one,j=evaluate(r0.derivative(3));tmp,h=evaluate(r1)
        print(kind,'leading',len(g0),str(g0)[:250],'first deriv',len(one),str(one)[:270],'next',len(tmp),flush=True)
        rows.append((g0,k,one,j,tmp,h))
    if kind=='static':
        assert not rows[0][0] and not rows[1][0] and not rows[1][2]
        assert any(q[1]==1 and y==4 for q,y in rows[0][2].to_dict().items())
        gate=simp(rows[0][2]*rows[1][4]-rows[1][2]*rows[0][4])
        ks={m0[0]-m0[1] for m0 in gate.to_dict()};print('gate',len(gate),flush=True)
        for j in sorted(ks):
            c=S.from_dict({(0,0,*m0[2:]):v for m0,v in gate.to_dict().items() if m0[0]-m0[1]==j})
            print('mode',j,str(c)[:420],flush=True)
            if j==-3:assert c==192*m**6
        assert -3 in ks
    else:
        assert not rows[0][0] and not rows[1][0] and not rows[1][2]
        print('F pivot',str(rows[0][2]),flush=True)
        sign=1 if kind=='dynamic+' else -1;dt=I*m*sign
        sub=list(S.gens());sub[sub.index(pr['h13'])]=SZ;sub[sub.index(pr['h30'])]=2*pr['A']**2*m-pr['A']**2*pr['k1']-pr['A']/2+fmpq(1-sign,30)*m*(pr['k1']-46*m)
        assert not simp(rows[1][4].compose(*sub))
        A,j,Bn,h=rows[0][2:];V=rv;Lconst=-2*dt*(I*m-dt);power=h-j
        v=simp((Bn*(t-dt)**max(0,1-power)+A*(V*(t-dt)+Lconst)*(t-dt)**max(0,power-1)).compose(*sub))
        while v and not v%(t-dt):v=v//(t-dt)
        ks={a[0]-a[1] for a in v.to_dict()}
        from pathlib import Path
        modes=[]
        for j0 in sorted(ks):
            cc=S.from_dict({(0,0,*a[2:]):y for a,y in v.to_dict().items() if a[0]-a[1]==j0});modes.append(cc);print('F3mode',j0,len(cc),str(cc)[:440],flush=True)
        keys={a[0]-a[1] for a in rows[1][4].to_dict()}
        for j in sorted(keys):
            c=S.from_dict({(0,0,*a[2:]):y for a,y in rows[1][4].to_dict().items() if a[0]-a[1]==j})
            print('T3mode',j,len(c),str(c)[:400],flush=True)
if __name__=='__main__':go(sys.argv[1])
