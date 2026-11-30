"""Algebraic angular locus on the invariant exceptional radial plane."""
from flint import fmpq_mpoly_ctx,fmpq
from pathlib import Path
from functools import lru_cache
import ast,sys
from finite_singular import sg
R=fmpq_mpoly_ctx.get(('r','x','u','v'));r,x,u,v=R.gens();z=R.constant(0);o=R.constant(1);st=1+r;k=-st*(u-x)
def read(n,part):
    terms=ast.literal_eval(Path('corner-full-'+n+'-'+part+'.json').read_text());out=[z,z]
    for m,c in terms:
        A=m[7]+m[6]//2;B=m[8]+m[6]//2;j=m[9]+A+B
        out[j%2]+=fmpq(c)*(-1)**(j//2)*(-16)**B*k**m[3]*u**m[4]*v**m[5]*r**A*x**B
    return out
def pair(n):
    a,b=read(n,'num'),read(n,'den');ia=next(i for i,h in enumerate(a) if h);ib=next(i for i,h in enumerate(b) if h);assert len([t for t in a if t])==len([t for t in b if t])==1
    p,q=a[ia],b[ib];g=p.gcd(q)
    if g:p//=g;q//=g
    print(n,'phase',ia,ib,'len',len(p),len(q),flush=True)
    return p,q
def main():
    U,D=pair('U');V,E=pair('V');C,Cd=pair('C')
    from math import gcd
    den=D*E;rate=tuple(t for t in (den*r*(u-k),den*x*(2+2*r-k-u),U*E,V*D))
    f=C;eq=[]
    for j in range(4):
        while True:
            a,b=divmod(f,1+r)
            if b:break
            f=a
        eq.append(f);print('D',j,'length',len(f),flush=True)
        if j<3:f=sum((a.derivative(i)*g for i,g in []),z) if False else sum((f.derivative(i)*g for i,g in enumerate(rate)),z)
    if len(sys.argv)>1 and sys.argv[1]=='grid':
        src='ring K=0,(v,u),lp;option(redSB);ideal I;ideal G;'
        for a in range(1,9):
            for b in (0,1,2,3):
                src+=f'print("point {a} {b}");I='+','.join(str(t.compose(o*a,o*b,u,v)) for t in eq)+';G=std(I);G;'
        raw=sg(src+'quit;');Path('radial-grid.dat').write_text(raw);return
    for a,b in ((1,1),(2,1),(1,2),(2,3)):
        source='ring K=0,(u,v),dp;option(redSB);ideal I='+','.join(str(t.compose(o*a,o*b,u,v)) for t in eq)+';std(I);quit;';print(a,b,sg(source),flush=True)
    source='ring K=(0,r,x),(u,v),dp;option(redSB);ideal I='+','.join(str(t) for t in eq)+';ideal G=std(I);G;quit;'
    Path('radial_generic.sing').write_text(source);print('general',sg(source),flush=True)
if __name__=='__main__':main()
