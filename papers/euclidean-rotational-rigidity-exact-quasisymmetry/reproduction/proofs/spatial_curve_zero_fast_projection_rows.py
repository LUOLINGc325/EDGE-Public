"""Generate the fourth-order physical rows and projected fast-branch coefficients."""
from functools import lru_cache
import spatial_curve_zero_fast_series as f
from spatial_curve_zero_fast_rank import chart_rows,substitute,inverse,determinant

@lru_cache(None)
def projected(depth=4):
    f.pr[4]=f.z  # k2 denotes the physical combination k2+P2
    rows=chart_rows(depth,False)
    R=[f.one]+[f.z]*depth; M=[-3*f.s/2]+[f.z]*depth; N=[f.ctx.constant(f.fmpq(5,192))]+[f.z]*depth
    eqs={}
    def row_matrix():
        ind=[f.r*f.x-2*f.s*f.y]+[f.ind(p) for p in rows]
        return [[v.derivative(k) for k in (4,5,6)] for v in ind]
    mat=row_matrix()
    def solve_profile(eq,k):
        coef=eq.derivative(k);image=f.red(-(eq-f.G[k]*coef)*inverse(coef))
        assert not substitute(eq,k,image)
        for i,row in enumerate(rows):
            rows[i]=[(g,e,p,v) for g,e,p,a in row if (v:=substitute(a,k,image))]
        for seq in (R,M,N):
            seq[:]=[substitute(a,k,image) for a in seq]
        for key,v in eqs.items():eqs[key]=substitute(v,k,image)
        return image
    def parts(eq):
        return [f.ctx.from_dict({(0,)+tuple(e[1:]):q for e,q in eq.to_dict().items() if e[0]==k}) for k in (0,1)]
    def zcoeff(W,j):
        if not j:return W[0]
        Ri=[f.one]+[f.z]*j
        for k in range(1,j+1):Ri[k]=f.red(-sum((R[i]*Ri[k-i] for i in range(1,k+1)),f.z))
        power=[f.one]+[f.z]*j
        for _ in range(j):power=f.mul(power,Ri,j)
        return f.red(sum((k*W[k]*power[j-k] for k in range(1,j+1)),f.z)/j)
    for j in range(depth+1):
        def get():
            pack=f.Series(R[:j+1],M[:j+1],N[:j+1],j)
            return [pack.kin]+[pack.row(row) for row in rows]
        vals=get()
        if j:
            active=(0,1,3) if j==3 else (0,1,2)
            ma=[[substitute(a,3,f.ctx.constant(j)) for a in mat[i]] for i in active]
            det=inverse(determinant(ma))
            for col,seq in enumerate((R,M,N)):
                ar=[[(-vals[i] if k==col else a) for k,a in enumerate(line)] for i,line in zip(active,ma)]
                seq[j]=f.red(determinant(ar)*det)
        val=get();ii=2 if j==3 else 3
        assert not any(v for i,v in enumerate(val) if i!=ii)
        pr,qi=parts(val[ii])
        if j==0:assert not pr and not qi
        elif j==1:
            im=solve_profile(qi,18);solve_profile(substitute(pr,18,im),16)
        elif j==2:
            im=solve_profile(pr,10);eqs['orig2']=substitute(qi,10,im)
        elif j>=3:eqs['o%d0'%j]=pr;eqs['o%d1'%j]=qi
        if j in (1,2):mat=row_matrix()
        if j:
            Rj=R[:j+1];rn=f.mul(Rj,N[:j+1],j);nn=f.mul(rn,N[:j+1],j)
            norm=[f.red(2*f.s*v+(f.Ib*nn[k-1] if k else f.z)) for k,v in enumerate(f.mul(rn,M[:j+1],j))]
            r2=f.mul(Rj,Rj,j);r3=f.mul(r2,Rj,j)
            trace=[f.red(v+((2*f.s*f.B*r3[k-2]+f.A*r2[k-2]) if k>=2 else f.z)) for k,v in enumerate(r2)]
            eqs['j%d'%j]=parts(zcoeff(norm,j))[1];eqs['t%d'%j]=parts(zcoeff(trace,j))[1]
        print('physical and projected series through order',j,flush=True)
    return eqs
