"""Run python3 check.py, needs numpy. Exact fractions and floating diagnostics are separated."""
from fractions import Fraction as F
from itertools import product,combinations
from math import comb
import numpy as np
import json
rng=np.random.default_rng(9121261)
def graph(d,side):
    edges=[(0,1),(1,2),(2,3),(3,0)]
    s,t=0,2 if side==0 else 1
    for l in range(d):
        u,v=4+2*l,5+2*l
        edges.extend([(u,s),(s,v),(u,t),(t,v)])
        s,t=u,v
    return edges,s,t
def port(g,c,full=False):
    edges,s,t=g
    n=1+max(max(edge) for edge in edges)
    a=np.zeros((len(c),n))
    for j,(u,v) in enumerate(edges):
        a[j,u]=1
        a[j,v]=-1
    b=np.delete(a,[s,t],axis=1)
    z=a[:,s]
    L=b.T@(c[:,None]*b)
    x=z-b@np.linalg.solve(L,b.T@(c*z))
    G=x@(c*x)
    if not full:return G
    h=b*np.sqrt(c[:,None])
    P=h@np.linalg.solve(L,h.T)
    q=x*np.sqrt(c/G)
    return G,q,P
def refl(S,z):
    t=S[1:,0]
    return S[0,0]+(z*t)@np.linalg.solve(np.eye(len(t))-S[1:,1:]*z,t)
def orth(q,P):
    m=len(q)
    S=np.zeros((m+1,m+1))
    S[0,1:]=S[1:,0]=q
    S[1:,1:]=np.eye(m)-np.outer(q,q)-2*P
    return S

def mixed_loss():
    n=0
    for M in range(2,8):
        r=F(M-1,M+1)
        for k in range(16):
            t=7
            if k%2:
                x,y=F(1,t),F(t-1,2)+F(1,t**3-2*(t-1))
            else:
                x,y=(F(t*t*M)+F(1,M))/(t*t+1),(F(t*t,M)+M)/(t*t+1)
            for _ in range((k+1)//2):
                def wrap(g):
                    ab=M+F(1,M)
                    return 2/ab+((M-F(1,M))/ab)**2*g/(1+2*g/ab)
                x,y=wrap(x),wrap(y)
            assert abs(x-y)/(x+y)<=2*r**(k+1)/(1+r**(2*k+2))
            for g in [x,y]:assert g>0
            n+=1
    return n
def scalar():
    # Herglotz atoms and two-sided path counts
    n=0
    for a,b in product(range(1,9),repeat=2):
        t=F(b-a,b+a)
        h=F(a*b,a+b)
        for j in range(-8,9):
            z=F(j,10)
            X=(1+z)/(1-z)
            assert h*(1-z*z)/(1-2*t*z+z*z)==a*b/(a*X+b/X)
            n+=1
    return n
def blocker():
    # exact counting, two ternary bridge layers among 12 slots with equal color quotas
    A=[F(1,2),F(1),F(3,2)]
    count=blocked=0
    for first in combinations(range(12),4):
        for second in combinations(sorted(set(range(12))-set(first)),4):
            C=[A[0] if i in first else A[1] if i in second else A[2] for i in range(12)]
            count+=1
            if any(C[i]*C[i+3]==C[i+1]*C[i+2] for i in (0,4)):blocked+=1
    assert 0<blocked<count
    return [blocked,count]
def decode(S,R=.8):
    """The continuous p-read design, complex arithmetic, exact-data diagnostics."""
    m=len(S)-1
    z=.25*R*np.exp(2j*np.pi*rng.uniform(size=m))
    data=[]
    def query(t):
        assert np.max(abs(z+t))<=R
        data.append(1)
        return refl(S,z+t)
    f=query(0)
    d=R/8
    K=np.zeros((m,m),complex)
    v=np.zeros(m,complex)
    for i in range(m):
        e=np.eye(m)[i]
        plus,minus=query(d*e)-f,query(-d*e)-f
        K[i,i]=(plus+minus)/(d*(plus-minus))
        v[i]=np.sqrt(plus*(1-d*K[i,i])/d)
    for i,j in combinations(range(m),2):
        # Use a larger interior step for floating conditioning than the conservative proof.
        H=R/50*min(abs(v[i]),abs(v[j]))
        a,c=H/v[i],H/v[j]
        x=np.zeros(m,complex)
        x[i]=a/(1+a*K[i,i])
        x[j]=c/(1+c*K[j,j])
        D=query(x)-f
        B=a*v[i]**2+c*v[j]**2
        roots=np.roots([D*a*c,2*H**2,B-D])
        assert sum(abs(roots)<1/(1-R/4)+1.e-6)==1
        K[i,j]=K[j,i]=min(roots,key=abs)
    inv=np.linalg.inv(np.eye(m)+K*z)
    b=inv@v
    A=inv@K
    s=f-(b*z)@v
    T=np.block([[np.array([[s]]),b[None,:]],[b[:,None],A]])
    signs=np.r_[1,np.where(abs(b-S[1:,0])<abs(b+S[1:,0]),1,-1)]
    assert len(data)==(m+1)*(m+2)//2
    return float(np.max(abs(T-S*signs[:,None]*signs[None,:])))
def exact_bridge(side,settings):
    # Recursively reduce a cycle, then use exact Wheatstone identities.
    a,b,c,d=settings[:4]
    def series(*xs):
        return 1/sum(1/x for x in xs)
    v=(series(a,b)+series(c,d)) if side==0 else a+series(b,c,d)
    for i in range(4,len(settings),4):
        a,b,c,d=settings[i:i+4]
        delta=a/(a+b)-c/(c+d)
        v=series(a,b)+series(c,d)+delta**2*v/(1+(1/(a+b)+1/(c+d))*v)
    return v
def test():
    metrics={'exact_seed_cases':mixed_loss(),'exact_atom_checks':scalar(),'exact_balanced_layers_out_of_assignments':blocker()}
    err=[]
    for m in range(1,10):
        for _ in range(12):
            S=rng.normal(size=(m+1,m+1))+1j*rng.normal(size=(m+1,m+1))
            S=S+S.T
            S*=.95/np.linalg.norm(S,2)
            err.append(decode(S))
    assert max(err)<1.e-5
    metrics.update(dense_devices=len(err),max_block_error=max(err))
    errs=[]
    for d in range(1,6):
        for side in [0,1]:
            g=graph(d,side)
            m=len(g[0])
            c=rng.uniform(1,2,size=m)
            G,q,P=port(g,c,True)
            S=orth(q,P)
            for _ in range(12):
                r=rng.uniform(.2,2,size=m)
                v=port(g,c*r)/G
                errs.append(abs(refl(S,(r-1)/(r+1))-(v-1)/(v+1)))
    assert max(errs)<1.e-11
    metrics.update(embedding_tests=len(errs),max_embedding_error=float(max(errs)))
    g,h=graph(3,0),graph(3,1)
    worst=0
    count=0
    for n in range(3):
        for subset in combinations(range(16),n):
            for choices in product([.5,1.5],repeat=n):
                c=np.ones(16)
                for i,v in zip(subset,choices):c[i]=v
                exact=[F(v) for v in c]
                assert exact_bridge(0,exact)==exact_bridge(1,exact)
                worst=max(worst,abs(port(g,c)-port(h,c)))
                count+=1
    c=np.ones(16)
    c[4::4]=1.5
    gap=abs(port(g,c)-port(h,c))
    exact=[F(v) for v in c]
    qgap=abs(exact_bridge(0,exact)-exact_bridge(1,exact))
    assert qgap>0 and abs(float(qgap)-gap)<1.e-13
    metrics["exact_three_switch_gap"]=str(qgap)
    assert worst<1.e-12 and gap>1.e-11
    metrics.update(default_pair_settings=count,largest_default_pair_gap=float(worst),three_switch_gap=float(gap))
    print(json.dumps(metrics,indent=2))
if __name__=='__main__':test()
