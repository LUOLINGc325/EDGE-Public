"""Primary angular resultants and the isolated quadratic forcing."""
import sympy as s
from spatial_curve_finite0_strongM_indices import a,b,u,r,pr,rows,matrix,eval0
from fractional import center,sources,derivs,pert


def run():
    R=s.symbols("R")
    m=matrix()
    rep={u:1,pr[7]:0,pr[10]:0}
    h=pr[8]
    c=eval0(rows[2]).subs(rep,simultaneous=True)
    hs=s.solve(c,h)[0]
    z=s.Matrix([[s.factor(v.subs(rep,simultaneous=True).subs(h,hs))
                 for v in row] for row in m])
    p,q=[s.factor(z.extract([0,j],[0,1]).det()/
                  (b**3*(r-3)*(1 if j==1 else 131072*a**5)))
           for j in (1,2)]
    p,q=[s.rem(v,a*a-R,a) for v in (p,q)]
    assert s.expand(p-(192*R**2+(64*r*r-160*r+120)*R+r*r-r))==0
    assert s.expand(q-((512*r*r-2560*r+1472)*R**2+(-64*r*r-144*r+88)*R-3*r*r+7*r-16))==0
    answer=(r-4)**2*(r-2)*(2*r-3)**2*(5*r-3)*(4*r*r-8*r+7)
    result=s.factor(s.resultant(p,q,R))
    assert s.cancel(result/answer).is_Rational and result!=0
    roots=((s.Rational(3,5),-s.Rational(1,4)),
           (s.Rational(3,2),-s.Rational(1,16)))
    for index,k in roots:
        g=s.Poly(s.gcd(p.subs(r,index),q.subs(r,index)),R).monic()
        assert g.as_expr()==R-k
    print("primary nonlinear candidate pairs and resultant",roots,result)
    for n,ix,k,out in ((s.I/2,s.Rational(3,5),-5*s.I/12,-s.Rational(4128768,25)),
                         (s.I/4,s.Rational(3,2),-s.I/2,0)):
        d=[derivs(p,center(n)) for p in sources()]
        def lines(i,u,v):
            vi,qi=pert(n,i,u,v)
            f=[];q=[]
            for grad,hess in d:
                f.append(s.factor(sum(x*y for x,y in zip(grad,vi))))
                linear=sum(x*y for x,y in zip(grad,qi))
                sq=sum(hess[a][b]*vi[a]*vi[b]/(2 if a==b else 1)
                       for a in range(10)for b in range(a,10))
                q.append(s.factor(linear+sq))
            return s.Matrix(f),s.Matrix(q)
        mat=lines(ix,1,0)[0].row_join(lines(ix,0,1)[0])
        assert mat.rank()==1 and mat*s.Matrix([1,k])==s.zeros(3,1)
        second=lines(2*ix,1,0)[0].row_join(lines(2*ix,0,1)[0]).row_join(lines(ix,1,k)[1])
        det=s.factor(second.det())
        from fractional import b as scale
        assert s.cancel(det/scale**6)==out
        print("index, n, free N slope, doubled-index determinant",ix,n,k,det)
if __name__=="__main__":run()
