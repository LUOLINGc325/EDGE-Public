from fractions import Fraction as F
from itertools import combinations, product
import json, random
import numpy as np
from scipy.optimize import linprog

def cvar_vertices(p, eta):
    out=set(); n=len(p)
    for mask in range(1<<n):
        s=sum((p[i] for i in range(n) if mask>>i&1),F(0))
        if s>eta: continue
        q=[p[i]/eta if mask>>i&1 else F(0) for i in range(n)]
        if s==eta:
            out.add(tuple(q)); continue
        for j in range(n):
            if mask>>j&1:continue
            if eta-s<=p[j]:
                r=q.copy();r[j]=(eta-s)/eta;out.add(tuple(r))
    return sorted(out)

def exact_parameters(p,eta):
    masses=[sum((p[i] for i in range(len(p)) if mask>>i&1),F(0)) for mask in range(1<<len(p))]
    b=max(s for s in masses if s<=eta)
    c=min(s for s in masses if s>=eta)
    upward=max((1-eta)*b/eta,1-c)
    downward=max(s*(1-s/eta) for s in masses if s<=eta)
    regret=max(b*(1-b)/eta,1-c)
    return b,c,upward,downward,regret

def max_regret_lp(p,eta):
    n=len(p); L=n+1
    C=[]
    for mask in range(1<<n):
        q=[p[i] if mask>>i&1 else F(0) for i in range(n)]
        C.append(q+[1-sum(q,F(0))])
    D=[list(q)+[F(0)] for q in cvar_vertices(p,eta)]+[[F(0)]*n+[F(1)]]
    Cf=np.array(C,float);Df=np.array(D,float)
    best=-1.;calls=0
    for a in Cf:
        for q in Df:
            obj=np.r_[-a,np.zeros(L),1.]
            A=np.vstack([np.c_[Df,-np.tile(q,(len(D),1)),np.zeros(len(D))],np.c_[np.zeros((len(C),L)),Cf,-np.ones(len(C))]])
            r=linprog(obj,A_ub=A,b_ub=np.zeros(len(A)),bounds=[(0,1)]*(2*L+1),method='highs')
            assert r.success,r.message
            best=max(best,-r.fun);calls+=1
    return best,calls

def risk(p,eta,x,z):
    static=sum((a*max(b,z) for a,b in zip(p,x)),F(0))
    cv=max(sum((a*b for a,b in zip(q,x)),F(0)) for q in cvar_vertices(p,eta))
    return static,max(cv,z)

def exact_witness_check(p,eta):
    b,c,u,d,R=exact_parameters(p,eta)
    for mask in range(1<<len(p)):
        s=sum((p[i] for i in range(len(p)) if mask>>i&1),F(0))
        if s==b:
            x=[F(int(mask>>i&1)) for i in range(len(p))]
            fb,nb=risk(p,eta,x,b/eta)
            fg,ng=risk(p,eta,x,F(0))
            assert nb==ng and fb-fg==b*(1-b)/eta
        if s==c:
            y=[F(int(mask>>i&1)) for i in range(len(p))]
            fg,ng=risk(p,eta,y,F(0))
            fb,nb=risk(p,eta,[F(1)]*len(p),F(1))
            assert nb==ng==1 and fb-fg==1-c
    return b,c,u,d,R

def main():
    instances=[([3,7],F(1,2)),([1,1,1,1],F(1,2)),([3,3,4],F(1,2)),([1,9],F(1,5)),([3,7],F(1,5)),([3,5,12],F(1,5))]
    rng=random.Random(20261127)
    for _ in range(30):
        m=rng.randint(2,4); w=[rng.randint(1,9) for _ in range(m)]
        eta=rng.choice([F(1,2),F(1,3),F(1,4),F(2,5)])
        instances.append((w,eta))
    records=[];calls=0
    for w,eta in instances:
        p=[F(a,sum(w)) for a in w]
        b,c,u,d,R=exact_witness_check(p,eta)
        lp,ncalls=max_regret_lp(p,eta);calls+=ncalls
        assert abs(lp-float(R))<1e-9,(p,eta,R,lp)
        records.append({'p':list(map(str,p)),'eta':str(eta),'b':str(b),'c':str(c),'upward':str(u),'downward':str(d),'regret_exact':str(R),'regret_lp':lp,'lp_solves':ncalls})
    result={'method':'Author exact rational witness verification and separate full finite-polytope optimization formulation solved numerically','not_universal_proof':True,'instances':len(records),'lp_solves':calls,'passed':True,'records':records}
    print(json.dumps(result,indent=2))

if __name__=='__main__':main()
