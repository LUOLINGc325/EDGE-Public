from itertools import combinations,permutations
from flint import fmpz_poly
from curve_quartic_slow_simple_elim import rows
import sympy as S

def gcd_all(ff):
    g=fmpz_poly([])
    for f in ff:g=g.gcd(f)
    return g
def determinant(mat):
    n=len(mat); ret=fmpz_poly([])
    for a in permutations(range(n)):
        f=fmpz_poly([(-1)**sum(a[i]>a[j] for i in range(n) for j in range(i+1,n))])
        for i,j in enumerate(a):
            if not mat[i][j]:break
            f*=mat[i][j]
        else:ret+=f
    return ret
def main():
    bs=rows()
    assert not any(bs[6]) and not any(bs[5][:4])
    def coeff(f,j):
        ds={int(g[1]):int(v) for g,v in f.to_dict().items() if g[0]==j}
        return fmpz_poly([ds.get(i,0) for i in range(max(ds,default=-1)+1)])
    sh=bs[5][4];assert sh.degrees()[0]==1
    A=coeff(sh,1);B=-coeff(sh,0)
    print('shape',A,B,'exception gcd',A.gcd(B),flush=True)
    assert A.gcd(B).degree()==0
    u=fmpz_poly([0,1]);Knum,Kden=119795,3711
    eta=Knum-Kden*u*u
    E=(4-2*u)*B*Knum+(2*u*Knum-Kden*u*u-3*Knum)*A
    units=[u,A,B,eta,B-A,Knum*B-A*eta,E]
    def clear(f):
        if not f:return f
        f=f//f.content()
        for m in units:
            while True:
                h=f.gcd(m)
                if h.degree()<1:break
                f=f//h
        return f
    allrows=[]
    for j in range(5):
        col=bs[j];d=max(f.degrees()[0] for f in col if f)
        row=[sum((coeff(f,i)*B**i*A**(d-i) for i in range(d+1)),fmpz_poly([])) for f in col]
        g=gcd_all(row)
        if g.degree()>0:
            allowed=g//clear(g)
            row=[a//allowed for a in row]
        content=gcd_all(row).content()
        if content>1:row=[f//content for f in row]
        allrows.append(row)
    gd=clear(determinant(allrows))
    print('augmented determinant degree',gd.degree(),flush=True)
    for idx in combinations(range(5),4):
        sub=[allrows[i] for i in idx]
        coords=[]
        for i in (0,1,4):
            coords.append((-1)**i*determinant([r[:i]+r[i+1:] for r in sub]))
        s,n,c=coords
        p=s*c-n*n
        gd=gd.gcd(clear(p));print('after',idx,gd.degree(),flush=True)
        if gd.degree()==0:break
    print('necessary univariate polynomial',gd,flush=True)
    if gd.degree()>0:
        x=S.symbols("x");G=S.Poly(sum(int(c)*x**i for i,c in enumerate(gd.coeffs())),x)
        print(S.factor(G.as_expr()),flush=True)
    assert gd.degree()==0
if __name__=='__main__':main()
