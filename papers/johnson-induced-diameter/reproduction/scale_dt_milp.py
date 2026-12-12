"""Experimental exact integer Johnson scale search for two-branch trees D_t.

Each binary coordinate separates a matching of tree edges, by equality in every
length-two triangle. A matching determines a cut up to complementation.
We retain both orientations and impose equality of row weights. SciPy/HiGHS
finds integer multiplicities; reported feasible outputs are checked in integers.
No MILP failure is a general mathematical impossibility proof.
"""
import sys,json,time
from pathlib import Path
import numpy as np
from scipy.optimize import milp,LinearConstraint,Bounds
from scipy.sparse import csc_matrix

def tree(t):
    # c0,...,ct then two left and two right leaves.
    n=t+5
    edges=[(i,i+1) for i in range(t)]
    edges += [(0,t+1),(0,t+2),(t,t+3),(t,t+4)]
    adj=[[] for _ in range(n)]
    for i,(u,v) in enumerate(edges):adj[u].append((v,i));adj[v].append((u,i))
    return n,edges,adj

def matching_cuts(t):
    n,edges,adj=tree(t)
    cuts=[]
    def visit(i,used,chosen):
        if i==len(edges):
            if chosen==0:return
            vals=[None]*n;vals[0]=0;stack=[0]
            while stack:
                u=stack.pop()
                for v,j in adj[u]:
                    if vals[v] is None:
                        vals[v]=vals[u]^((chosen>>j)&1);stack.append(v)
            if t%2:
                x=[2*(-1)**i for i in range(t+1)]+[-1,-1,1,1]
                if sum(a*b for a,b in zip(x,vals)):return
            cuts.append((chosen,vals));return
        visit(i+1,used,chosen)
        u,v=edges[i]; uv=(1<<u)|(1<<v)
        if not(used&uv):visit(i+1,used|uv,chosen|(1<<i))
    visit(0,0,0)
    return cuts

def solve(t,q=None):
    n,edges,adj=tree(t);edge_set={tuple(sorted(e)) for e in edges}
    cuts=matching_cuts(t);m=len(cuts)
    cols=np.array([c[1] for c in cuts],dtype=np.int64).T
    ds=[];target=[]
    for i in range(n):
        for j in range(i):
            ds.append(cols[i]^cols[j])
            target.append(2 if (j,i) in edge_set else 4)
    dist=np.array(ds,dtype=float); target=np.array(target,dtype=float)
    balance=cols[1:].astype(float)
    if q is None:
        mat=np.block([[dist,dist,-target[:,None]],[balance,-balance,np.zeros((n-1,1))]])
        rhs=np.zeros(len(target)+n-1)
        obj=np.zeros(2*m+1);obj[-1]=1
        lb=np.zeros(2*m+1);lb[-1]=1
        ub=np.full(2*m+1,np.inf);ub[-1]=32
    else:
        mat=np.block([[dist,dist],[balance,-balance]])
        rhs=np.r_[target*q,np.zeros(n-1)]
        obj=np.ones(2*m)
        lb=np.zeros(2*m);ub=np.full(2*m,4*q)
    start=time.time()
    result=milp(c=obj,integrality=np.ones(len(obj)),bounds=Bounds(lb,ub),
                constraints=LinearConstraint(csc_matrix(mat),rhs,rhs),
                options={'time_limit':30,'mip_rel_gap':0})
    out={'t':t,'n':n,'cut_count':m,'q_requested':q,'status':result.status,'message':result.message,'seconds':time.time()-start}
    if result.x is not None:
        z=np.rint(result.x).astype(np.int64)
        qval=int(z[-1]) if q is None else q
        counts=z[:-1] if q is None else z
        exact=all(abs(v)<.01 for v in mat@z-rhs)
        assert exact
        a,b=counts[:m],counts[m:]
        rowcounts=cols@a+(1-cols)@b
        assert len(set(map(int,rowcounts)))==1
        pairdist=dist@(a+b)
        assert np.array_equal(pairdist.astype(np.int64),(target*qval).astype(np.int64))
        out.update(q_found=qval,rank=int(rowcounts[0]),N=int(sum(counts)),nonzero_cuts=[{'edge_mask':cuts[i][0],'cut':cuts[i][1],'a':int(a[i]),'b':int(b[i])} for i in range(m) if a[i] or b[i]],integer_verified=True)
    return out

if __name__=='__main__':
    ts=list(map(int,sys.argv[1:])) or list(range(1,10))
    path=Path(__file__).with_name('scale_dt_milp_results.json')
    results=json.loads(path.read_text()) if path.exists() else []
    for t in ts:
        out=solve(t);results.append(out)
        path.write_text(json.dumps(results,indent=2)+'\n')
        print(json.dumps({k:v for k,v in out.items() if k!='nonzero_cuts'}),flush=True)

