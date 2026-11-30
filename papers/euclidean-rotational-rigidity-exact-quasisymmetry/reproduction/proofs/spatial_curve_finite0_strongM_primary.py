"""Real primary finite-p torsion-polar germ, with its order-six resonance check."""
from math import prod
import sympy as s
import spatial_curve_polar_faces as f


def check():
    b,n,theta,nu=s.symbols('b n theta nu')
    prof=list(s.symbols(' '.join(f.profile_names)))
    original=dict(zip(f.profile_names,prof))
    g,k,m,h,h13,h04,h22,h40=[original[name] for name in
        ('h03','k1','m','h12','h13','h04','h22','h40')]
    prof[0]=-b*b
    prof[5]=b*b*(-s.Rational(1,2)-6*n*n-2*b*g+h-1)
    vals=[0,b,0,0,0,0]+[n*(-b)**j for j in range(4)]+prof

    def ev(poly):
        return s.expand(sum(s.Rational(str(c))*prod(v**int(i) for v,i in zip(vals,e) if i)
                            for e,c in poly.to_dict().items()))

    raw=f.rows('finite')
    rem=f.residue('finite',raw,lambda p:p%f.y**6,8)
    assert {int(e[0]) for e in rem.to_dict()}=={4,5}
    rows=[raw[0],raw[1],f.coefficient(rem,0,4)+f.y*f.coefficient(rem,0,5)]
    grad=[[ev(row.derivative(i)) for i in range(10)] for row in rows]
    H=ev(rows[-1])/(32768*n**4)
    H40=s.solve(H,h40)[0]

    def jets(r,W,U,N):
        md=[N]
        for j in range(3):
            md.append(b*(r-1)*md[-1]-b*n*(-b)**j*U)
        return [0,b*W]+[b**(j+1)*r**j*(W-U) for j in range(4)]+md

    def apply(col):
        return [s.factor(sum(x*y for x,y in zip(line,col)).subs(h40,H40)) for line in grad]

    first=jets(1,-2*n,theta,-n*theta-2*n*n)
    first[0]=b*b
    q=apply(first)
    F1=s.cancel(s.resultant(q[0],q[1],theta)/(-2*b**4*(8*n*n+1)))

    X,G,J,C,D,H12,F,E,B4=s.symbols('X G J C D H12 F E B4')
    repl={g:G/b,h13:J*G/b,k:C/b**2,m:D/b**2,h:H12,h04:F/b**2,h22:E,h40:B4*b**2}
    def realparts(eq):
        pol=s.factor(eq.subs(repl,simultaneous=True))
        pol=s.expand(s.rem(pol,n*n-X+G/3,n))
        assert not pol.has(n)
        return (s.factor((pol+pol.subs(G,-G))/2),
                s.factor((pol-pol.subs(G,-G))/(2*G)))

    _,hi=realparts(H/b**2)
    ff,fi=realparts(F1)
    js=s.factor(s.solve(hi,J)[0])
    cs=s.factor(s.solve(fi.subs(J,js),C)[0])
    es=s.factor(s.solve(ff.subs({J:js,C:cs}),E)[0])
    assert s.expand(js-(4*H12-92*X/9-s.Rational(23,9)))==0
    assert s.expand(cs-(2*D-H12+9*X+s.Rational(17,8)))==0
    assert s.expand(72*es+432*F-1296*H12*X-288*H12-712*G**2+7200*X**2+3276*X+369)==0
    print('real base and first-order pivots',js,cs,es,flush=True)
    def realgraph(poly):
        v=s.factor(poly.subs(repl,simultaneous=True))
        v=s.factor(v.subs({J:js,C:cs,E:es},simultaneous=True))
        return s.factor(v.subs(X,n*n+G/3))

    M2=s.Matrix([apply(jets(2,*c)) for c in ((1,0,0),(0,1,0),(0,0,1))]).T
    M3=s.Matrix([apply(jets(3,*c)) for c in ((0,1,0),(0,0,1))]).T
    R=s.symbols('R')
    C2=22528*R**3-1920*R**2-88*R+1
    C3=46336*R**3+5312*R**2+892*R+21
    d2=realgraph(s.factor(M2.det()))
    d3=realgraph(s.factor(M3[1:,:].det()))
    c2=s.cancel(d2/(b**6*n**4*(4*n*n+1)*C2.subs(R,n*n)))
    c3=s.cancel(d3/(b**4*n**4*C3.subs(R,n*n)))
    assert c2.is_Rational and c2 and c3.is_Rational and c3 and s.discriminant(C2,R)>0
    print('indices 2 and 3 determinants',c2,c3,C2,C3,'disc2',s.discriminant(C2,R),flush=True)

    slope=n*(104*n*n+2)/(168*n*n+6)
    assert s.factor(M3[1,0]+slope*M3[1,1])==0
    assert s.factor(M3[1,1])==6*b**2*(28*n*n+1)
    # With t first appearing at x^3, the coefficient of t^2 x^6 in w vanishes.
    # Use v=t*x^3, U=1+v and N=n+slope*v to obtain the quadratic forcing.
    LL=[[0,-b,0]];NN=[[n,slope,0]]
    for j in range(3):
        _,x,y=LL[-1];LL.append([0,3*b*x,b*(6*y+3*x)])
        cc,x,y=NN[-1];NN.append([-b*cc,b*(2*x-cc),b*(5*y+2*x)])
    dv=[0,0]+[q[1] for q in LL+NN]
    dw=[0,0]+[q[2] for q in LL+NN]
    forcing=[]
    for row,line in zip(rows,grad):
        val=sum(v*w for v,w in zip(line,dw))
        for i in range(2,10):
            for j in range(i,10):
                val+=ev(row.derivative(i).derivative(j))*dv[i]*dv[j]/(2 if i==j else 1)
        forcing.append(s.factor(val.subs(h40,H40)))
    M6=s.Matrix([apply(jets(6,0,1,0)),apply(jets(6,0,0,1)),forcing]).T
    d6=realgraph(s.factor(M6.det()))
    Q6=262701056*R**6+5258088448*R**5+977222144*R**4+63610304*R**3+2405104*R**2+50564*R+435
    assert s.cancel(d6*(28*n*n+1)**2/(b**6*n**4*Q6.subs(R,n*n)))==16384
    assert s.gcd(C3,Q6)==1
    print('sixth-order squared coefficient',Q6,'gcd with third-order exception',s.gcd(C3,Q6),flush=True)


if __name__=='__main__':
    check()
