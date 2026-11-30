"""Original three-row certificate for ordinary slow poles with Lambda=0.

Together with spatial_slow_shear_polar_rigidity.py this checks all ordinary slow poles.
Run as a script with the research PYTHONPATH. No generated files are required.
"""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from math import lcm
import sympy as s
from flint import fmpq, fmpq_mpoly_ctx, fmpz_mpoly_ctx
from spatial_slow_shear_polar_rigidity import angular, moving, singular

ctx, gg, physical, comp = angular(moving())
z, zi, x, h, b, a, r, o, d, *pr = gg
zero, one = ctx.constant(0), ctx.constant(1)
params = dict(zip(ctx.names(), gg))
A, mp, k1, h03, h12, h13 = [params[k] for k in ('A','m','k1','h03','h12','h13')]
H12 = A*k1-2*A*mp+2

jc = fmpq_mpoly_ctx.get(('l','m0','r','o','d','v','chi',*ctx.names()[9:]))
L,M,R,O,D,V,CH,*PARS = jc.gens()
J0,J1 = jc.constant(0),jc.constant(1)
jp = dict(zip(ctx.names()[9:],PARS))

def select(q, cond):
    return ctx.from_dict({e:c for e,c in q.to_dict().items() if cond(tuple(map(int,e)))})

def weighted_faces():
    F,T=physical();f=Fraction
    row=[comp(q,h13=(A*k1+3*h12-2*A*mp)*h03) for q in (*F[6:],T)]
    def w(k,q,n):return 2*q*(k[0]-k[1])+q*k[2]+(1-2*q)*k[3]-(q-n)*(k[4]+k[5])
    def w0(k,q,n):return 2*q*(k[0]-k[1])+n*k[2]+(1-n-q)*k[3]
    for pol in row:
        inds=[tuple(map(int,e)) for e in pol.to_dict()]
        assert all(w(k,q,n)>=0 for k in inds for q,n in [(0,0),(f(1,3),0),(f(1,2),f(1,2))])
        for k in inds:
            assert (w(k,f(2,5),f(1,5))==0)==(k[2]==2*(k[1]-k[0]) and k[3]==k[4]+k[5])
        qq=comp(pol,h12=H12);inds=[tuple(map(int,e)) for e in qq.to_dict()]
        assert all(w0(k,q,n)>=0 for k in inds for q,n in [(0,0),(0,f(1,2)),(f(1,3),0),(f(1,2),f(1,2))])
        for k in inds:
            assert (w0(k,f(2,5),f(1,5))==0)==(k[2]==2*(k[1]-k[0]) and k[3]==k[1]-k[0])

@lru_cache(None)
def joint():
    F,T=physical(); base=[]
    hw=(CH+2*jp['A']*jp['k1']-4*jp['A']*jp['m']+4)/2
    imgs={**jp,'h12':hw,'h13':(jp['A']*jp['k1']+3*hw-2*jp['A']*jp['m'])*jp['h03']}
    for poly in (*F[6:],T):
        p=J0
        for ex,co in poly.to_dict().items():
            k=list(map(int,ex));j=k[1]-k[0]
            if k[2]!=2*j:continue
            t=k[3]-k[4]-k[5];assert t>=0 and t%2==0
            m=co*V**j*(L*L+M*M)**(t//2)*M**k[4]*L**k[5]*R**k[6]*O**k[7]*D**k[8]
            for y,e in zip(PARS,k[9:]):
                if e:m*=y**e
            p+=m
        base.append(p.compose(*jc.gens()[:7],*(imgs[k] for k in ctx.names()[9:])))
    nominal=[q.compose(*jc.gens()[:7],*([J0]*len(PARS))) for q in base]
    assert nominal[:3]==base[:3]
    corr,mon=base[-1]-nominal[-1],(L*L+M*M)*V*V
    prof=corr//mon;assert mon*prof==corr and not any(prof.derivative(i) for i in range(6))
    return nominal,prof

def double_limit(q):
    ls={}
    for ex,co in q.to_dict().items():
        k=list(map(int,ex))
        if k[6]:continue
        assert k[0]+k[1]>=k[5]
        if k[0]+k[1]==k[5]:k[5]=0;ls[tuple(k)]=co
    return jc.from_dict(ls)

def convolution(a,b,k,z):
    return [sum((a[j]*b[n-j] for j in range(n+1) if a[j] and b[n-j]),z) for n in range(k+1)]

def coefficient(q,k,series,zero):
    @lru_cache(None)
    def pw(i,e):
        if e==1:return series[i][:k+1]
        return convolution(pw(i,e//2),pw(i,e-e//2),k,zero)
    out=zero
    for ex,c in q.to_dict().items():
        powers=[(i,int(e)) for i,e in enumerate(ex) if e]
        if not powers:
            if k==0:out+=c
            continue
        v=pw(*powers[0])
        for i,e in powers[1:]:v=convolution(v,pw(i,e),k,zero)
        out+=c*v[k]
    return out

def jacobian(rows,cols,origin):
    return s.Matrix([[s.Rational(str(f.derivative(j).compose(*origin))) for j in cols] for f in rows])

def linear_step(B,rhs,target,k,free,zero):
    rs=B.T.rref()[1];cs=B.rref()[1];fr=[j for j in range(B.cols) if j not in cs]
    for j in fr:target[j][k]=next(free)
    rhs=[v-sum((fmpq(str(B[i,j]))*target[j][k] for j in fr),zero) for i,v in enumerate(rhs)]
    inverse=B.extract(rs,cs).inv()
    for i,j in enumerate(cs):target[j][k]=sum((fmpq(str(inverse[i,b]))*rhs[u] for b,u in enumerate(rs)),zero)
    return [rhs[i]-sum((fmpq(str(B[i,j]))*target[j][k] for j in cs),zero) for i in range(B.rows) if i not in rs]

def gb(rows,variables,tail='ideal G=std(I);G;'):
    src='ring R=0,('+','.join(variables)+'),dp;\nideal I='+','.join(str(q) for q in rows if q)+';\n'+tail+'quit;\n'
    return singular(src)

def ordinary(kind):
    u,_=joint();is_half=kind=='half'
    if is_half:
        flow=[(R-1)*L-O*M,(R-1)*M+O*L,*u[:3]];c=u[3];pm=(L*L+M*M)*V*V;N=28
    else:
        flow=[(-R-3)*L-O*M,(-R-3)*M+O*L,*map(double_limit,u[:3])];c=double_limit(u[3]);pm=L*L+M*M;N=26
    origin=[J0]*len(jc.gens());mat=jacobian(flow,range(5),origin)
    pc=fmpq_mpoly_ctx.get(('a','b','c','d','g','p','v'));aa,bb,cc,dd,chi,p,inv=pc.gens();z0=pc.constant(0);o0=pc.constant(1)
    series=[[z0]*(N+1) for _ in range(7)];series[6][0]=chi
    co=lambda q,k:coefficient(q,k,series,z0)
    free=iter([z0,aa,bb,cc,dd]);eq=[]
    for k in range(1,N+1):
        if is_half:series[5][k]=o0 if k==4 else co((-2*R+2*L)*V,k)*fmpq(2,4-k)
        rhs=[co(q,k) for q in flow];B=-s.Rational(k,2)*s.eye(5)-mat
        compatibility=linear_step(B,rhs,series,k,free,z0)
        if is_half:assert not any(compatibility)
        eq.extend(q for q in compatibility if q)
        t=co(c,k)+p*co(pm,k)
        if is_half:assert bool(t)==(k>=8)
        if t:eq.append(t)
    i0=2 if is_half else 6;eq.append(inv*(series[0][i0]**2+series[1][i0]**2)-1)
    if is_half:
        assert len(eq)==22; check_half(eq)
    else:
        result=gb(eq,('p','d','c','b','a','v'),'ideal G=std(I);ideal H=a,c,d,16p+9;reduce(H,G);')
        assert result==['_[1]=0','_[2]=0','_[3]=0','_[4]=0'],result
        assert series[0][6].compose(z0,bb,z0,z0,z0,z0,z0)==0 and series[1][6].compose(z0,bb,z0,z0,z0,z0,z0)==bb
        values=[J0,M,J0,J0,J0,*([J0]*(len(jc.gens())-5))]
        assert [q.compose(*values) for q in flow]==[J0,-3*M,J0,J0,J0] and not (c-fmpq(9,16)*pm).compose(*values)
        print('double-zero wall: exact projection and pure M integral line',flush=True)
    return eq

def null_ordinary():
    arr,_=joint(); rr=fmpq_mpoly_ctx.get(('l','r','b','d','v','c','sg'));l,r,bb,d,v,ch,sg=rr.gens();rz=rr.constant(0)
    images=(l,sg*l,r,-sg*bb,-sg*d,v,ch,*([rz]*len(PARS)))
    p=[(q.compose(*images)*f)%(sg**2+1) for q,f in zip(arr,(1,sg,sg,1))]
    c0=fmpq_mpoly_ctx.get(('l','r','b','d','u','g'));l,r,bb,d,u,g=c0.gens();z0=c0.constant(0)
    def scaled(q):
        out={}
        for ex,cc in q.to_dict().items():
            k=list(map(int,ex));assert k[6]==0 and k[4]>=k[5];k[5]=k[4]-k[5];out[tuple(k[:6])]=cc
        return c0.from_dict(out)
    rows=[scaled(q) for q in p[:3]]+[(-2*r-2+2*l)*u];coef=(r-1-bb)/2;last=scaled(p[3]);center=(-1,1,-1,24)
    mat=jacobian(rows,range(1,5),(z0,*(c0.constant(a) for a in center),g))
    pc=fmpq_mpoly_ctx.get(('g','c','v'));G,C,inv=pc.gens();z=pc.constant(0);N=8
    f=[[p0]+[z]*N for p0 in (z,*(pc.constant(a) for a in center),G)];f[0][2]=pc.constant(1)
    co=lambda q,k:coefficient(q,k,f,z);eq=[];free=iter([C])
    for k in range(1,N+1):
        ac=[co(coef,j) for j in range(k+1)];rhs=[co(q,k)-sum((ac[k-j]*j*f[i+1][j] for j in range(1,k)),z) for i,q in enumerate(rows)]
        B=-s.Rational(3*k,2)*s.eye(4)-mat;eq.extend(q for q in linear_step(B,rhs,f[1:5],k,free,z) if q);eq.append(co(last,k))
    assert gb([*eq,inv*G-1],('g','c','v'))==['G[1]=1'];print('nonzero chi: exact rational unit at order 8',flush=True)

def normal_rank():
    F,T=physical();W=1+(A-z*z)*h*h*x*x+2*z*b*h*h*x;_,prof=joint();p=prof.compose(*([zero]*7),*pr);h22=params['h22'];i=ctx.names().index('h22')
    assert p.derivative(i)==fmpq(-3,16)
    chosen={'h12':H12,'h13':(A*k1+3*H12-2*A*mp)*h03,'h22':(comp(p,h22=zero)+fmpq(9,16))*fmpq(16,3)}
    def chart(q):
        dd=defaultdict(lambda:fmpq(0))
        for ex,cc in comp(q,**chosen).to_dict().items():
            k=list(map(int,ex));u=k[0]-k[1];k[0],k[1]=max(-u,0),max(u,0);k[2]+=2*u;k[3]+=u;assert min(k)>=0;dd[tuple(k)]+=cc
        return ctx.from_dict(dd)
    W=chart(W);vY=-r-W-2+2*a*h;field=[z*vY*a+z*chart(F[5]),*map(chart,F[6:]),chart(F[3])];last=chart(T);y=s.symbols('y');inds=(5,6,7,8,3)
    def normal(q):
        ans=[]
        for j in inds:
            m=q.derivative(j).compose(z,zi,zero,zero,one,zero,zero,zero,zero,*pr)
            assert all(not any(k[2:]) for k in m.to_dict())
            val=sum((s.Rational(str(c))*y**(int(k[0])-int(k[1])) for k,c in m.to_dict().items()),s.S.Zero)
            ans.append(val/(y if j==5 else s.S.One))
        return ans
    B=s.Matrix([normal(q) for q in field]);v=s.Matrix([normal(last)]);allrows=[]
    for _ in range(5):allrows.append(v);v=(-3*y*v.diff(y)+v*B).applyfunc(s.expand)
    jac=s.Matrix.vstack(*allrows).subs(y,1);assert jac.det()==s.Rational(288710606334303,281474976710656)
    print('rank determinant at y=1',jac.det(),flush=True)

def chart(kind, rows):
    C=fmpq_mpoly_ctx.get(('B','K','d','g','p','e','v'));B,K,D,G,P,E,IV=C.gens();Z=C.constant(0);O=C.constant(1)
    ans=[]
    for j,pol in enumerate(rows[:-1],8):
        dd=[(tuple(map(int,k)),v) for k,v in pol.to_dict().items()]
        row=Z
        for (a,b,c,d,g,p,v),cf in dd:
            if kind=='d_nonzero' and (b or c):continue
            if kind!='d_nonzero' and d:continue
            if kind=='b_zero' and b:continue
            if kind=='a_zero' and a:continue
            if kind=='ab' and (b-c)%2:raise ValueError('invariance')
            wt=2*a+2*b+4*c+7*d+4*g+8*p;rest=j-wt;assert rest>=0 and rest%4==0,(kind,j,wt)
            q=fmpq(cf)*G**g*P**p*E**(rest//4)
            if kind=='d_nonzero':q*=D**d
            elif kind=='b_zero':q*=K**c
            elif kind=='a_zero':q*=K**c
            elif kind=='ab':q*=B**((b-c+2*(j//4))//2)*K**c
            row+=q
        if kind=='ab' and row:
            power=min(k[0] for k in row.to_dict());row//=B**power
        if row:ans.append(row)
    sat={'d_nonzero':D*E,'b_zero':E,'a_zero':E,'ab':B*(B+1)*E}[kind];ans.append(IV*sat-1)
    return C,ans

def eliminate(C,rs,j,idx):
    vs=list(C.gens());v=vs[j];z=C.constant(0);x0=vs.copy();x0[j]=z;f=rs[idx];den=f.derivative(j);num=-f.compose(*x0);assert f==den*v-num
    assert den and den.derivative(j)==0
    def ev(q):
        degree=max(k[j] for k in q.to_dict());d=defaultdict(dict)
        for ex,c in q.to_dict().items():
            ids=list(map(int,ex));n=ids[j];ids[j]=0;d[n][tuple(ids)]=c
        return sum((C.from_dict(dd)*num**k*den**(degree-k) for k,dd in d.items()),z)
    return [ev(q) for k,q in enumerate(rs) if k!=idx],num,den

def clean(C,q,terms):
    if not q:return q
    for f in terms:
        while not q%f:q//=f
    return q

def half_resultant_pair(rows):
    C3=fmpq_mpoly_ctx.get(('K','G','B'));K,G,B=C3.gens()
    P3=[C3.from_dict({(k[1],k[3],k[0]):c for k,c in p.to_dict().items()}) for p in rows]
    cubic=P3[0];assert cubic.leading_coefficient()==fmpq(1,16) and cubic.degrees()[0]==3
    C2=fmpz_mpoly_ctx.get(('G','B'));g,b=C2.gens();mat=[]
    for row in P3[1:4]:
        for i in range(3):
            rem=(K**i*row)%cubic;den=lcm(*(int(c.denominator) for c in rem.coeffs()));groups=[{} for _ in range(3)]
            for ex,c in rem.to_dict().items():groups[int(ex[0])][int(ex[1]),int(ex[2])]=int(c*den)
            mat.append([C2.from_dict(v) for v in groups])
    def minor(indices):
        u,v,w=[mat[i] for i in indices]
        det=u[0]*(v[1]*w[2]-v[2]*w[1])-u[1]*(v[0]*w[2]-v[2]*w[0])+u[2]*(v[0]*w[1]-v[1]*w[0])
        return clean(C2,det,[b,b+1,20*b+47]).primitive()[1]
    f0,f1,f2=[minor(x) for x in [(0,1,2),(0,1,3),(0,3,6)]]
    p=f0.resultant(f1,0).primitive()[1];q=f0.resultant(f2,0).primitive()[1]
    assert p.degrees()==(0,152) and q.degrees()==(0,166) and p.gcd(q)==(b+1)**5
    print('half wall: integer eliminant degrees 152 and 166 with gcd (B+1)^5',flush=True)

def check_half(eq):
    C0=eq[0].context();a,b,c,d,g,p,v=C0.gens()
    assert eq[1]==fmpq(123,80)*b*d and eq[3]==(2*c-fmpq(7573,400)*a*b)*d
    for kind in ('d_nonzero','a_zero','b_zero'):
        C,rs=chart(kind,eq);assert gb(rs,('d','p','e','K','B','g','v'),'ideal G=slimgb(I);G;')==['G[1]=1']
    C,all_rows=chart('ab',eq);B,K,D,G,P,E,V=C.gens();rs=all_rows[:-1];units=[B,B+1,20*B+47]
    assert rs[2].derivative(4)==B*(B+1) and rs[0].derivative(5)==B*(20*B+47)/560
    vals=list(C.gens());vals[0]=C.constant(fmpq(-47,20));special=[q.compose(*vals) for q in rs]
    special,_,den=eliminate(C,special,4,2)
    assert den and gb([*special,V*E-1],('K','g','B','e','v'),'ideal G=slimgb(I);G;')==['G[1]=1']
    print('half wall: four exact rational unit ideals',flush=True)
    rs,_,_=eliminate(C,rs,4,2);rs=[clean(C,q,units) for q in rs];rs,_,_=eliminate(C,rs,5,0);rs=[clean(C,q,units) for q in rs]
    half_resultant_pair(rs)

if __name__=='__main__':
    weighted_faces();print('both rational weight cones verified',flush=True)
    null_ordinary();ordinary('double');normal_rank();ordinary('half')
