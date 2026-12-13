"""Independent finite checks of Section 27. python3 three_state.py (NumPy)."""
from collections import deque
import numpy as np
from check import graph, port, orth, refl
import json
eps=1.e-8
rng=np.random.default_rng(400481)
def change(S,e):
    D=np.diag(np.sqrt(1-abs(e)**2))
    return -np.diag(e.conj())+D@S@np.linalg.solve(np.eye(len(e))-e[:,None]*S,D)
def learn(oracle,options):
    n=len(options)
    e=options[:,0]
    alts=(options[:,1:]-e[:,None])/(1-e.conj()[:,None]*options[:,1:])
    E=np.eye(n)
    count=0
    def read(z):
        nonlocal count
        count+=1
        x=(e+z)/(1+e.conj()*z)
        assert max(np.min(abs(options-x[:,None]),axis=1))<1.e-11
        return oracle(x[1:])
    def fit(z,i,base):
        u,v=alts[i]
        P=read(z+u*E[i])-base
        Q=read(z+v*E[i])-base
        if abs(P)+abs(Q)<1.e-11:return 0,None
        slope=(v/Q-u/P)/(v-u)
        intercept=u/P-slope*u
        return 1/intercept,-slope/intercept
    T=np.zeros((n,n),complex)
    def eff(z):
        return np.linalg.solve(np.eye(n)-T*z,T)
    zero=np.zeros(n,complex)
    T[0,0]=read(zero)
    B=[0]
    seen=set()
    paths={0:[]}
    for p in B:
        for j in range(1,n):
            if j in B:continue
            z=zero.copy()
            for i in paths[p]:z[i]=alts[i,0]
            W=eff(z)
            a2,diag=fit(z,j,W[0,0])
            if diag is None:continue
            T[j,p]=T[p,j]=np.sqrt(a2)/(W[0,p]*z[p] if p else 1)
            T[j,j]=diag-eff(z)[j,j]
            C=seen|{0,p}
            while set(B)-C:
                W=eff(z)
                q=deque([[0]])
                visited={0}
                while q:
                    path=q.popleft()
                    h=path[-1]
                    if h not in C:break
                    for i in B:
                        if i not in visited and abs(W[h,i])>1.e-9:
                            q.append(path+[i])
                            visited.add(i)
                k=path[-1]
                assert k not in C
                for i in path[1:-1]:
                    pool=[x for x in [0,*alts[i]] if abs(x-z[i])>1.e-12]
                    z[i]=max(pool,key=lambda x:abs(eff(z+(x-z[i])*E[i])[0,j]))
                W=eff(z)
                a,b=W[0,j],W[0,k]
                assert abs(a*b)>1.e-12
                y=alts[j,0]
                v=y/(1-y*W[j,j])
                a2,diag=fit(z+y*E[j],k,W[0,0]+v*a*a)
                h=-b/(v*a) if diag is None else (a2-b*b-v*a*a*(diag-W[k,k]))/(2*b*v*a)
                T[j,k]=T[k,j]=h-W[j,k]
                C.add(k)
            B.append(j)
            paths[j]=paths[p]+[j]
        seen.add(p)
    assert count<=1+n*(n-1)
    return change(T,-e),sorted(B),count

def verify():
    global rng
    data=[]
    for n in range(2,10):
        for mode in ['dense','chain','isolate','custom']:
            for _ in range(5):
                S=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
                S+=S.T
                S*=.93/np.linalg.norm(S,2)
                if mode=='chain':
                    S=np.zeros((n,n),complex)
                    S+=np.diag(np.full(n-1,.47),1)
                    S+=S.T.copy()
                if mode=='isolate':S[-1,:-1]=0;S[:-1,-1]=0
                x=np.tile(np.array([0,.88,-.75],complex),(n,1))
                if mode=='custom':x*=np.exp(1j*rng.uniform(0,6,(n,1)));x[:,0]=.13j
                if mode=='chain':
                    # Positive real loads for long paths reduce roundoff from weak coupling.
                    x[:]=[0,.91,.83]
                x[0,:]=0
                T,B,count=learn(lambda z:refl(S,z),x)
                assert B==list(range(n-int(mode=='isolate')))
                worst=0
                for _ in range(5):
                    z=rng.uniform(-.7,.7,n-1)*np.exp(1j*rng.uniform(0,6,n-1))
                    worst=max(worst,abs(refl(S,z)-refl(T,z)))
                assert worst<1.e-6,(n,mode,worst)
                data.append((count,float(worst)))
    print(json.dumps(dict(devices=len(data),replay_comparisons=5*len(data),max_readings=max(x[0] for x in data),max_replay_error=max(x[1] for x in data)),indent=2))
if __name__=='__main__':verify()
