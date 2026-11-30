import os
"""All second normal sources at A=W=0, on the exact mixed graph."""
from finite_mixed_variation import *
from itertools import combinations_with_replacement
def main():
    J,c,solutions=solve1();raw=eliminate();blank=(0,)*(1+len(profile_names));zs=[3,4,5];ordp=('m','k1')
    def check_regular(xs):
        def v_at_r(poly):return min(m[0] for m in poly.to_dict())
        assert all(not z or v_at_r(z.n)>=v_at_r(z.d) for z in xs)
    if os.getenv('FINITE_H_REGULAR'):
        for f in solutions:check_regular(f)
    def namekey(key):return tuple(i for i,p in enumerate(key[1:]) for j in range(int(p)))
    def pname(key):return tuple(profile_names[j] for j in key)
    def data(q,deg):
        output={}
        for key,pair in part(q,deg).items():
            if key[0] or key[1]:continue
            for b,poly in enumerate(pair):
                if poly:output[namekey(key),b]=evaluate(poly)
        return output
    Fs=tuple(F() for i in zs)
    G0=[];Dens=[]
    for (n,den),ph in zip(raw,(1,0,1)):
        Dens.append(data(den,0).get(((),ph if len(den)>1 or n!=raw[2][0] else 0),F(1)))
        for j in zs:assert not den.derivative(j)
    assert all(not data(den,n) for num,den in raw for n in (1,2))
    hess=[]
    for idx,((num,den),ph) in enumerate(zip(raw,(1,0,1))):
        m=[];D=Dens[idx]
        for a in zs:
            one=[]
            for b in zs:
                p=num.derivative(a).derivative(b)
                pol=data(p,0).get(((),ph),F()) if p else F()
                one.append(pol/(D if idx<2 else F(1)))
            m.append(one)
        hess.append(m)
    raw2=[data(num,2) for num,den in raw]
    cg1=[data(raw[2][0].derivative(j),1) for j in zs]
    sh=[profile_names.index(n) for n in ordp]; fd=dict(zip(sh,solutions))
    tags=set((key,(s-iq)%2) for iq,f in zip((1,0,1),raw2) for key,s in f).union((tuple(sorted((p,q))),0) for p in sh for q in sh)
    assert all(key or not val for group in raw2 for (key,phase),val in group.items())
    zsynt=[z for z in tags if z[0] or z[1]]
    def val(param,key,phase,basephase):
        j=(phase+basephase)%2
        sign=-1 if phase+basephase>=2 else 1
        return sign*param.get((key,j),F())
    wanted={('m','m'),('m','k1'),('k1','k1'),('h30',),('h30','h12'),('h40',)}
    assert all(pname(key) in wanted and phase==0 for key,phase in zsynt),[(pname(a),b) for a,b in zsynt]
    for key,phase in sorted(zsynt):
        if os.getenv('FINITE_MINIMUM') and pname(key) not in {('m','m'),('m','k1'),('k1','k1')}:continue
        if os.getenv('FINITE_CRITICAL') and 'h30' in pname(key):continue
        F2=[F()]+[val(q,key,phase,ph)/de for q,ph,de in zip(raw2[:2],(1,0),Dens[:2])];S2=val(raw2[2],key,phase,1)
        if not phase and len(key)==2 and all(p in sh for p in key):
            for a,b in set([tuple(key),tuple(key[::-1])]):
                f,g=fd[a],fd[b];r1=rr*(f[1]-f[0]);x1=-X*(f[0]+f[1]);p1=(x1-X.der(0)*r1)/X.der(1)
                for i,(zz,ff) in enumerate(zip((K,Y,V),g)):F2[i]+=f[0]*ff-ff.der(0)*r1-ff.der(1)*p1
                for idx,h in enumerate(hess):
                    ht=sum((f[j]*g[k]*h[j][k]/2 for j in range(3) for k in range(3)),F())
                    if idx<2:F2[idx+1]+=ht
                    else:S2+=ht
                S2+=sum((cg1[j].get(((a,),1),F())*q for j,q in enumerate(g)),F())
        # Solve L0 g + S2=0 and two material derivatives.  The dynamics are
        # D0 g=(2K+J)g+F2.  For the residual lambda^2(L g+S), the induced
        # scalar source is D0 S-2KS+L F2.
        col=c[:3]+[S2];basis,piv=gauss([col]);assert len(basis)==1
        for _ in range(2):
            rr0=basis[-1];C=[adv(rr0[j],0)+sum((rr0[k]*J[k][j] for k in range(3)),F()) for j in range(3)];C.append(adv(rr0[3],0)-2*K*rr0[3]+sum((z*w for z,w in zip(rr0[:3],F2)),F()));basis,piv=gauss([*basis,C])
        sol=[F() for _ in range(3)]
        for j,R0 in zip(piv[::-1],basis[::-1]):sol[j]=-R0[3]-sum((z*w for z,w in zip(R0[:3],sol)),F())
        if os.getenv('FINITE_H_REGULAR') and 'h40' not in pname(key):check_regular(sol)
        residual=[adv(q,0)-2*K*q-sum((x*g for x,g in zip(row,sol)),F())-y for q,row,y in zip(sol,J,F2)]
        print('param',pname(key),phase,'res',[(len(g.n),len(g.d)) for g in residual],flush=True)
        if pname(key) in {('m','m'),('m','k1'),('k1','k1')}:assert not any(residual)
        for m,y in enumerate(residual):
            if y:Path('mixed-second-'+ '-'.join(pname(key))+f'-{phase}-{m}.txt').write_text(str(y))
if __name__=='__main__':main()
