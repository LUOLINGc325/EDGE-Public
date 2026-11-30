"""Verify the rotated fixed projection obstruction directly from physical strain rows."""
from spatial_contact_certificate import physical_strain_rows, torsion_index as ti
from planar_axis_certificate import ia, w as physical_w, relation, names
from spatial_homogeneous_certificate import build_system
from functools import lru_cache
def load():
    D,F,T=physical_strain_rows();F=(F+5*ia**2*physical_w**2*D/3)%relation
    return [tuple((tuple(map(int,e)),str(c)) for e,c in p.to_dict().items()) for p in (D,F,T)]
from flint import fmpq_mpoly_ctx,fmpq
from collections import defaultdict
import sympy as s
ctx=fmpq_mpoly_ctx.get(('z','iz','w','S','iS','v','y','t',*('B'+str(i) for i in range(6)),*names[9:ti],'b','a'))
g=ctx.gens();physical_ring_z,iz,physical_ring_w,S,iS,v,y,t=g[:8];bs=g[8:14];pr=g[14:-2];fb,fa=g[-2:];A=pr[0];zero=ctx.constant(0);unit=ctx.constant(1);rel=fb*fb+fa*fa-1
def red(poly):
    d=defaultdict(lambda:fmpq(0))
    for k,c in poly.to_dict().items():
        q=list(map(int,k));p=min(q[0],q[1]);q[0]-=p;q[1]-=p;p=min(q[3],q[4]);q[3]-=p;q[4]-=p;d[tuple(q)]+=c
    return ctx.from_dict({k:c for k,c in d.items() if c}) % rel
def der(poly,yval=y):
    p=physical_ring_w-fa*S-fb*bs[0];M=fb*S-fa*bs[0]
    rate=(2*physical_ring_z*p,-2*iz*p,A+physical_ring_w**2-physical_ring_z**2+2*physical_ring_z*M,v,-iS*iS*v,yval,t,zero,*[2*p*B for B in bs[1:]],zero)
    return red(sum((poly.derivative(i)*x for i,x in enumerate(rate) if x),zero))
def copy(row):
    bj=[bs[0]]
    for _ in range(3):bj.append(der(bj[-1]))
    Sj=[S,v,y,t]; lj=[fa*ss+fb*bb for ss,bb in zip(Sj,bj)];mj=[fb*ss-fa*bb for ss,bb in zip(Sj,bj)]
    acc=zero
    for e,c in row:
        ze=(e[0]-e[1])//2;term=fmpq(c)*(physical_ring_z if ze>=0 else iz)**abs(ze)*physical_ring_w**e[2]
        for xx,ex in zip(lj,e[3:7]):
            if ex:term*=xx**ex
        for xx,ex in zip(pr,e[9:ti]):
            if ex:term*=xx**ex
        for xx,ex in zip(mj,e[ti:]):
            if ex:term*=xx**ex
        acc+=term
    return red(acc)
@lru_cache(None)
def field_and_constraints():
    D,F,T=map(copy,load());assert D.derivative(6)==-16*S
    P=red((D+16*S*y)*iS/16);Q=der(P,P);imgs=list(g);imgs[6]=P;imgs[7]=Q
    out=[P,red(F.compose(*imgs)),red(T.compose(*imgs))]
    return tuple(out)

h,c0,c1,c7,d,u,q,a,b=s.symbols('h c0 c1 c7 d u q a b',nonzero=True)
pp=s.symbols(' '.join(names[9:ti]));pv=dict(zip(names[9:ti],pp));z=h**-4
B=[c0*int(j==0)+(-1)**j*c1*h**4+s.Rational(-7,4)**j*c7*h**7+s.Rational(-1,2)**j*d*h*h for j in range(6)]
def norm(v):
    p,dn=s.fraction(s.cancel(v));return s.factor(s.rem(p,b**2+a**2-1,b)/dn)
def part(row,k,n,deg,point=None,special=None):
    out=0
    for e,cc in row.to_dict().items():
        j=int(e[2]+e[5]);l=int(e[3]-e[4]+e[5]);qq=n-j;dd=2*qq+k-l
        assert qq>=0 and dd>=0
        if dd!=deg:continue
        if special and (qq+int(e[5])>2 or any(e[9:14])):continue
        term=s.Rational(str(cc))*z**int(e[0]-e[1])*q**qq*u**int(e[5])
        for x,j in zip((*B,*pp,b,a),e[8:]):
            if j:term*=x**int(j)
        out+=term
    if point:out=out.subs(point)
    if special:out=out.subs(special)
    return s.factor(out)
def rate(P):return -h*P.diff(h)/2
def shear():
    P,F,T=field_and_constraints();T=red(T-2*fa*physical_ring_w*S*F)
    rr=[(P,1,2),(F,1,3),(T,2,4)]
    rows=[[part(row,k,n,j) for j in (0,1)] for row,k,n in rr]
    p,f,t=rows
    st={u:0,q:-d*h*h/b};val=lambda p:norm(p.subs(st))
    tp=val(t[0].diff(u));fp=val(f[0].diff(q));assert tp==180*z and fp==40*b
    assert val(t[0])==0 and val(f[0])==0
    u1=norm(-val(t[1])/tp);q1=norm(-(val(f[1])+val(f[0].diff(u))*u1)/fp)
    g1=norm(rate(u1)-val(p[1])-val(p[0].diff(u))*u1+u1)
    h1=norm(rate(q1)+q1-2*st[q]*u1-a*st[q]*rate(st[q]))
    assert norm(h1+3*d*(32*a*c1*h**8-763*a*c7*h**11+288)/(40*b**2*h**2))==0
    assert norm(h1.subs({a:0,b:1})+108*d/(5*h**2))==0
    print('q pole', 'U1',u1,'Q1',q1,'G1',g1,'H1',h1,flush=True)
    st={u:0,q:0};przero={d:0};val=lambda p:norm(p.subs(st).subs(przero))
    qsole=[val(part(row,k,n,2,st)) for row,k,n in rr]
    u2=norm(-qsole[2]/tp);q2=norm(-(qsole[1]+val(f[0].diff(u))*u2)/fp)
    g2=norm(rate(u2)-qsole[0]-val(p[0].diff(u))*u2+u2)
    assert norm(g2+7*h**8*(4*c1**2+200*c1*c7*h**3+637*c7**2*h**6)/45)==0
    print('D=0','G2',g2,'H2',norm(rate(q2)+q2),flush=True)
    chi=s.Symbol('chi');cs={c1:0,c7:0,d:0,pv['h12']:(chi+2*pv['A']*pv['k1']-4*pv['A']*pv['m']+4)/2}
    val=lambda p:norm(p.subs(cs).subs(st))
    N=[[part(row,k,n,j,special=cs) for j in range(5)] for row,k,n in rr]
    nrp,nrf,nrt=N;eU=[s.Integer(0)];eQ=[s.Integer(0)]
    for j in range(1,5):
        def coeff(row):
            x0=val(row[j])
            if j==2:return x0+val(row[1].diff(u))*eU[1]+val(row[1].diff(q))*eQ[1]
            if j<2:return x0
            assert eU[1]==eQ[1]==0
            x0+=val(row[j-2].diff(u))*eU[2]+val(row[j-2].diff(q))*eQ[2]
            if j==4:x0+=val(row[1].diff(u))*eU[3]+val(row[1].diff(q))*eQ[3]+val(row[0].diff(u,2))*eU[2]**2/2+val(row[0].diff(q,2))*eQ[2]**2/2+val(row[0].diff(u,q))*eU[2]*eQ[2]
            return norm(x0)
        U=norm(-coeff(nrt)/tp);Q=norm(-(coeff(nrf)+val(nrf[0].diff(u))*U)/fp)
        eU.append(U);eQ.append(Q);pk=norm(coeff(nrp)+val(nrp[0].diff(u))*U+val(nrp[0].diff(q))*Q)
        gg=norm(rate(U)-pk+U-(eU[2]**2 if j==4 else 0))
        assert (norm(gg+7*h**8*chi**2/25920)==0 if j==4 else gg==0)
        print('const',j,U,Q,gg,flush=True)
    for row,k,n in rr:
        for e in row.to_dict():
            if e[2]+e[5]==n and not e[5] and not any(e[9:14]):
                assert k-int(e[3]-e[4]+e[5])<=4
    assert all(val(r).subs(chi,0)==0 for row in N for r in row)


def fast():
    r,h,z,eps=s.symbols('r h z e');a,b=s.symbols('a b');prfast=s.symbols(' '.join(names[9:ti]));bsfast=s.symbols('B0:6')
    def faces(row):
        d=row.to_dict();height=max(int(e[3]-e[4]+2*e[5]+e[2]) for e in d)
        heads=[]
        for epsorder in (0,1):
            out=0
            for e,c in d.items():
                if int(e[3]-e[4]+2*e[5]+e[2])!=height-epsorder:continue
                val=s.Rational(str(c))*z**int(e[0]-e[1])*h**int(e[2])*r**int(e[5])
                for x,k in zip((*bsfast,*prfast,b,a),e[8:]):
                    if k:val*=x**int(k)
                out+=val
            heads.append(s.factor(out))
        return height,heads
    def check():
        rows=field_and_constraints()
        for q in rows:
            hgt,bands=faces(q);print('hgt',hgt,'W0',s.factor(bands[0].subs(h,0)),flush=True)
            for sig in (1,-1):
                H=s.factor(bands[0].subs({a:sig*s.sqrt(2)/2,b:s.sqrt(2)/2}))
                print('sg',sig,'h^j',[(j,s.factor(s.expand(H).coeff(h,j))) for j in range(3)],flush=True)
                head=s.factor(bands[1].subs({h:0,r:0,a:sig*s.sqrt(2)/2,b:s.sqrt(2)/2}));
                if hgt==3:
                    assert s.expand(H.subs(h,0)+r*(r-sig*s.sqrt(2)))==0
                    assert s.expand(H).coeff(h).subs(r,0)==sig*s.sqrt(2)/4
                if hgt==5:
                    assert s.expand(head+64*z+32*sig*s.sqrt(2)*(bsfast[2]-bsfast[3]))==0
                    assert H.subs(h,0)==0
                    assert s.expand(H).coeff(h)==52*s.sqrt(2)*r
                    assert s.expand(H).coeff(h,2)==20*s.sqrt(2)
                print('eps,h0,r0',s.factor(bands[1].subs({h:0,r:0,a:sig*s.sqrt(2)/2,b:s.sqrt(2)/2})),flush=True)
    check()

def fixed():
    l,n,r,Y=s.symbols('l n r Y')
    fi,cc=build_system(0)
    def val(poly,q):
        return s.factor(sum(s.Rational(str(v))*l**int(e[2])*n**int(e[3])*r**int(e[4])*q**int(e[6]) for e,v in poly.to_dict().items() if not any(e[j] for j in (0,5,7,8,9,10))))
    def check():
        y=s.solve(val(fi[5],Y),Y)[0]
        rr=val(fi[4],y)-r
        def d(p):return s.expand(rr*p.diff(r)+(r-1)*(l*p.diff(l)+n*p.diff(n)))
        yt=s.factor((val(fi[6],y)-2*y-d(y))/n)
        assert s.expand(yt+(13*r+5)/2)==0
        assert s.expand(rr-(l-r)*(4*r+1)/2)==0
        assert rr.subs({l:0,r:-s.Rational(5,13)}) != 0
        assert s.resultant(395+1517*r+1456*r*r,-15-29*r+12*r*r,r)==23660000
        f=s.factor(val(cc[0],y))
        print('Y',y,'r',rr,'Ytest',yt,flush=True)
        pp=[yt]
        for i in range(3):pp.append(d(pp[-1]))
        gb=s.groebner(pp,r,l)
        assert gb.polys[0].as_expr()==1
        print('yjets',[p.as_expr() for p in gb.polys],flush=True)
    check()

if __name__=='__main__':
    fixed()
    fast()
    shear()
