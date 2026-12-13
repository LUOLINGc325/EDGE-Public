"""Symmetric matrices, angular sums and the two square estimates."""
from fractions import Fraction as F
from functools import lru_cache
from math import ceil, floor, factorial, comb, lcm, isqrt
from pathlib import Path
from collections import Counter
from hashlib import sha256
from flint import arb, arb_mat, fmpz_mat, ctx
import numpy as np

assert __debug__
ctx.prec=208
here=Path(__file__).resolve().parent
def sha(a):return sha256(a.tobytes()).hexdigest()
hashes={
    'T':'6481792c68e225118cea9beb02c8feeaeeaafd38be19ad9b1e72831bc4ec50ec',
    'p':'641032e16809291fd93011895e01d8d1c0ba5005a39972973d1424c1e31a65df',
    'c':'7bcdfac1e3fd328ba47a14725316daaa7722a2d81c38332b179f10dd2701ebbb',
    'test_rates':'e0708a9cb92200b5619c9906c1f5e8c1eff0de789a833adb553109d8c3488779',
    'test_gram':'9cba7d1ce5de0d39ae54889135d3c92d1bb9188e362d555f35a3da7cd864f082',
    'shift_tilt':'74b604f13b1a77ac344e6aee6980a9f862e7aff20356d1d875194f1887889fca',
    'shift_large':'6efa518c08a66a02a608c1b4e74b91ccc346c341f1cce0ed6266386af952f940'}
# Raw little-endian arrays T,p,c in this order, row-major.
blob=np.fromfile(here/'pair_angles.txt',dtype='<i8',sep=' ').tobytes()
dat={}
offset=0
for key,shape in [('T',(60,18,18)),('p',(183,60,18)),('c',(235579,5))]:
    size=int(np.prod(shape))
    dat[key]=np.frombuffer(blob,dtype='<i8',count=size,offset=offset).reshape(shape)
    offset+=8*size
assert offset==len(blob)
for key in hashes:
    if key not in dat:dat[key]=np.frombuffer((here/(key+'.txt')).read_bytes(),dtype='u1')
assert all(sha(dat[k])==h for k,h in hashes.items())
def read(k):return dat[k].tobytes().decode('ascii').splitlines()
def vec(s):return list(map(F,s.split()))
T,p,c=map(dat.get,('T','p','c'))
assert all(t.dtype==np.dtype('<i8') for t in (T,p,c))
assert T.shape==(60,18,18) and p.shape==(183,60,18) and c.shape==(235579,5)
assert (T==T.transpose(0,2,1)).all() and not T[:13].any() and not p[:,:13].any()
Q=10**10
unit=10**18
assert np.max(np.abs(p.astype(object)))<=10*Q and np.max(np.abs(T.astype(object)))<=2*Q
assert 0<=c.min()<=c.max()<=4*10**7
for t in T[13:]:
    for h in range(18):assert fmpz_mat(t[h:,h:].tolist()).det()>0
E,A0,marks,sn,ends=map(vec,read('test_rates'))
amp=[F(floor(10**8/(1+x/(5*unit))),10**8) for x in A0]
assert len(amp)==183 and len(E)==184 and all(x<y for x,y in zip(E,E[1:]))
assert marks==[F('.108')+F('.338')*j/60 for j in range(61)] and len(sn)==60
alpha=vec('.140 .1998 .1849 .1736 .165')
theta=[F(1),F(1,8),F(1,4),F(2,7),F(1,3)]
rad=[F(1),F(1),F('.83'),F('.80'),F('.85')]
ratio=[[0,0,0,0],[100,100,0,0],[75,72,66,56],[67,68,43,35],[81,83,49,37]]
width=[4,5,4,3,2]
st=[j for j,w in enumerate(width) for _ in range(w)]
bands=vec('.26758 .269 .271 .273 .27450 .27560')
assert ends==[l+(r-l)*d/w for l,r,w in zip(bands,bands[1:],width) for d in range(1,w+1)]
start,mid1,mid2,top1,top2=vec('.52990 .53155 .53210 .53332 .53532')
slices=[l+(r-l)*t/8 for l,r in [(mid2,top1),(top1,top2)] for t in range(1,9)]
step,cap,X,Y,move,h=vec('.00004 .446 .25828 .27960 .004 .000042')
cap0=start-step
def inward(x):return x-h if x<=F('.25512') else x
def outward(y):return y-h if y<=F('.27650') else y
II=[inward(x-move) for x in E]
assert II[0]==F('.250218') and II[-1]==X and all(x<y for x,y in zip(II,II[1:]))
assert [outward(x+move) for x in bands]==vec('.271538 .272958 .274958 .277 .27850 .27960')
assert F('.25512')+move in E and F('.27650')-move in ends
assert max(2*(X+s) for s in sn)<1
for z in range(13,60):
    l,r=marks[z:z+2]
    assert 0<sn[z]<min(l,1-r-cap,(1-r)/2) and l>F('.181')
def b(r):return F('.30006')+4*(r-F('.5'))
def I(r):return F('.250085')+F('3.5')*(r-F('.5'))
def R(k,j):return E[k+1]+bands[j+1]+step
def eq(t):return arb(t.numerator)/t.denominator
def upper(t,den=unit):
    assert t.is_finite()
    return int((t*den).upper().ceil().unique_fmpz())
def rd(t):return ceil(t*10**15)
def root(t):
    n=isqrt(floor(t*unit**2))+1
    assert n*n>t*unit**2
    return F(n,unit)
def u8(t):return max(cap0,F(ceil(t*10**8),10**8))
def threshold(P,physical=False):
    if physical and P<=F('.529892'):return F('.419686'),F(1)
    if not physical and P<=F('.529934'):return F('.419854'),F(1)
    beta=F('.300118')+4*(P-F('.5'))
    g=1-2*beta
    lam=min(F('.129597')-71*(P-F('.53'))/26,F('.114992')-35*(P-F('.53528'))/11)
    if physical:lam=min(lam,F('.129255')-903*(P-F('.530'))/359)
    L=g+min(lam,g-F('.000020'))-F('.000010')
    if physical:
        assert L<min(2*(g-F('.000014')),1-2*(F('.25005')+F('3.5')*(P-F('.5'))))
    return beta,L if physical else F(floor(L*Q),Q)
caps=sorted({F('.4200')+F('.0002')*i for i in range(160)}|{m for m in marks if F('.4200')<m<F('.4518')})
@lru_cache(None)
def capB(k,d):
    P=u8(E[k+1]+ends[d])
    return next(x for x in caps if x>b(max(F('.529934'),P)+step))
def guard():
    for s in vec('.499999 .49999999 .5 .5165604'):
        omega=max(F('.00000001'),s-F('.5')+F('.00000002'))/2
        delta=F('.519721')-s
        assert min(1-54*omega-15*delta-5*F('.1003'),
                   1-68*omega-14*delta,
                   F('.1001')-F(1,18)-28*omega/9-2*delta/9)>F('.00395')
    shift0=0
    for j,y in enumerate(bands[1:]):
        for r in [start,mid1,mid2,*slices]:
            u=r-step-y
            assert not E[0]<u<E[-1] or u in E
    for k in range(183):
        previous=(0,F(1))
        for d,y in enumerate(ends):
            x=E[k+1]
            P=u8(x+y)
            assert P<=F('.53788')
            beta,L=threshold(P)
            pp=max(cap0,P-h) if P<=F('.53160') else P
            assert II[k+1]+outward(y+move)<=pp<=P
            B,H=threshold(pp,True)
            assert B<=beta and H>=L
            assert F('.300115')+4*(P-F('.5'))<beta
            assert (4*beta-1)/3<beta and 1-3*beta/2<beta
            assert previous[0]<=beta and previous[1]>=L
            previous=(beta,L)
            assert beta<capB(k,d)<=F('.4518') and beta>F('.4196')
            # 对真正取到的 39,528 份内段与外微格再独立检查一次。
            y0=ends[d-1] if d else bands[0]
            for j in range(1,13):
                v=y0+j*(y-y0)/12
                V=u8(x+v)
                r=max(cap0,V-h) if V<=F('.53160') else V
                assert II[k+1]+outward(v+move)<=r<=V<=P
                b0,H0=threshold(r,True)
                b1,H1=threshold(V)
                b2,H2=threshold(u8(X+v+move))
                assert b0<=b1<=min(beta,b2) and H0>=H1>=max(L,H2)
            if P<=F('.53160'):shift0+=1
    print('positive trailing minors',47*18,'cells',183*18,'at P <= .53160',shift0)
# 栅格以 S 为公分母。数组 p 保存整数投影。
S=6*lcm(Q,*(x.denominator for x in marks))
def tick(x):
    a=S*x
    assert a.denominator==1
    return int(a)
ticks=list(map(tick,marks))
def clip(P,a,b0,c0):
    """多边形与 a*u+b0*w>=c0 的交集，保留原起点次序。"""
    out=[]
    for pt,q in zip(P,P[1:]+P[:1]):
        f=a*pt[0]+b0*pt[1]-c0
        g=a*q[0]+b0*q[1]-c0
        if f>=0:out.append(pt)
        if f*g<0:
            r0,r1=((f*j-g*i) for i,j in zip(pt,q))
            assert r0%(f-g)==r1%(f-g)==0
            out.append((r0//(f-g),r1//(f-g)))
    return out
def triangle(P):
    x,y=P[0]
    area=lo=hi=0
    for (a,j),(b0,t) in zip(P[1:],P[2:]):
        d=(a-x)*(t-y)-(b0-x)*(j-y)
        assert d>=0
        if not d:continue
        area+=d
        mass=S*10**16*d
        A=x+a+b0
        W=y+j+t
        lo+=27*mass//(2*A*W*(3*S-A-W))
        for u,w in ((x,y),(a,j),(b0,t)):
            v=S-u-w
            assert 0<u<=v<=w<=ticks[-1]
            hi-=-mass//(6*u*v*w)
    return area,lo,hi
def partitions():
    # 在三角形坐标中切 u、w 两轴及 2u+w 的全部真角边界。
    tri=[(i,j,q) for i in range(60) for j in range(i,60)
         for q in range(j,60) if i+j+q in (118,119)]
    assert len(tri)==630 and all(a[1]>=13 for a in tri)
    U0=list(map(tick,alpha))
    cut=tick(F('.225'))
    mat=[]
    pieces=0
    for k in range(183):
        uCuts={cut,tick(F('.22660')),*U0}
        args=[]
        for j in range(5):
            r=R(k,j)
            U=tick(F(1))
            Z=0
            if start<r<=mid2:
                s=min(mid1 if r<=mid1 else mid2,E[-1]+bands[j+1]+step)
                U=tick(1-2*b(s)+F('.12348')+F('2.65')*(mid2-s)-F('.00001'))
            if r>mid2:
                U=tick(F('.2538') if r<=top1 else F('.23205') if r<=top2 else F(0))
                if r<=top2:
                    s=next(i for i in slices if i>=r)
                    Z=tick(1-b(s)-I(s)-F('.00005'))
                    assert U0[j]<=Z<cut
            args.append((r,U,Z))
            uCuts.update([U,Z])
        tags=[tuple(map(tick,threshold(u8(E[k+1]+e)))) for e in ends]
        uCuts.update(L for B,L in tags)
        wCuts=sorted({B for B,L in tags})
        diags=[2*i for i in wCuts]
        cell={}
        area=0
        for t,(i,j,m) in enumerate(tri):
            v0,v1=ticks[j:j+2]
            xs=[ticks[i],*sorted(y for y in uCuts if ticks[i]<y<ticks[i+1]),ticks[i+1]]
            ws=[ticks[m],*(y for y in wCuts if ticks[m]<y<ticks[m+1]),ticks[m+1]]
            for a,x in zip(xs,xs[1:]):
                tiny=a<cut
                flags=int(tiny)*32+sum(1<<z for z,q in enumerate(U0) if a<q)
                code=flags
                for J,(r,U,Z) in enumerate(args):
                    if r<=mid2:digit=2*int(a>=U)
                    elif tiny:
                        digit=1+int(a>=U0[J])
                        if r<=top2:digit+=2+2*int(a>=Z)
                    else:digit=2*int(a>=U)
                    code=code*7+digit
                for y,w in zip(ws,ws[1:]):
                    if x+w<=S-v1 or a+y>=S-v0:continue
                    poly=[(a,y),(x,y),(x,w),(a,w)]
                    for z0,z1,z2 in [(1,1,S-v1),(-1,-1,v0-S),(-2,-1,-S),(1,2,S)]:
                        poly=clip(poly,z0,z1,z2)
                    if len(poly)<3:continue
                    parts=[]
                    for q in diags:
                        if 2*a+y<q<2*x+w:
                            parts.append(clip(poly,-2,-1,-q))
                            poly=clip(poly,2,1,q)
                    for P in parts+[poly]:
                        if len(P)<3:continue
                        delta,lo,hi=triangle(P)
                        if delta==0:continue
                        area+=delta
                        pieces+=1
                        # 取正面积多边形的严格内点判别，不用切线的舍入值。
                        center=sum(2*u+w0 for u,w0 in P)
                        d=next((d for d,(B,L) in enumerate(tags) if y<B and (a>=L or center<2*B*len(P))),18)
                        if d<18:
                            z=cell.setdefault((k,t,d,code),[0,0])
                            z[0]+=lo
                            z[1]+=hi
        assert 6*area==(3*tick(cap)-S)**2
        mat.extend([*key,*w] for key,w in cell.items())
    assert len(mat)==len(c)
    assert sha(np.array(mat,dtype='<i8'))=='f9398e45658c149868415442448ac557d37dad8f9f21fedc4acdfbc3e310ead0'
    assert sha(np.array(tri,dtype='<i8'))=='f3208070e9fc23cee6e4771159a621ae937bd0134f45fc1a65921488bc2dbe70'
    print('nondegenerate polygons',pieces,'retained rows',len(mat),'triples',len(tri))
    return mat,tri
def angles(mat,tri):
    # 直接按已加回的有符号留量取正二次型，逐格只乘同一面积上端。
    D=lcm(84*100,10**7)
    @lru_cache(None)
    def check(k,j,small,diminished,digit):
        r=R(k,j)
        low=high=f=F(0)
        transfer=F(0)
        weight=1-theta[j]*diminished
        if r<=start:assert digit==0
        elif r<=mid2:
            assert digit in (0,2)
            f=F(digit)
            if small:
                assert digit==0
                w=F(8,5)*weight
                low=(1-rad[j])*w
                high=(1+rad[j])*w
        elif small:
            f=2*weight
            if r<=top2:
                assert digit in (3,4,5,6) and (digit%2)==diminished
                transfer=f*F(ratio[j][2*int(r>top1)+(digit-3)//2],100)
                high=2*transfer
            else:assert digit in (1,2) and (digit%2)==diminished
        else:
            assert digit in (0,2)
            f=F(digit)
        assert ((f-transfer)*D).denominator==1
        return int(D*(f-transfer)),ceil(10**7*low),floor(10**7*high),int(transfer*D)
    @lru_cache(None)
    def inv(t,d):
        i,j,a=tri[t]
        return arb_mat((T[i,d:,d:]+T[j,d:,d:]+T[a,d:,d:]).tolist()).inv()
    signs=Counter()
    positives=Counter()
    scale=Q*D**2*10**16
    result=[arb(0) for _ in range(183)]
    for y,(k,t,d,code,lo,hi) in enumerate(mat):
        assert 0<=lo<=hi and hi>0 and 0<=d<18
        flags,n=divmod(code,7**5)
        target=[]
        for j,a in enumerate(c[y].tolist()):
            digit=n//7**(4-j)%7
            old,l,r,turn=check(k,j,flags>>5,(flags>>j)&1,digit)
            assert l<=a<=r
            inc=a*(D//10**7)
            target.append(old+inc)
            if a:positives[int(R(k,j)>mid2)]+=1
            if turn:
                assert abs(turn-inc)<=turn
                signs['-' if turn<inc else '+' if turn>inc else '0']+=1
        raw=p[k,list(tri[t]),d:].sum(axis=0).tolist()
        v=arb_mat([[Q*target[j]-D*a] for j,a in zip(st[d:],raw)])
        val=(v.transpose()*inv(t,d)*v)[0,0]
        assert val.is_finite()
        result[k]+=hi*val/scale
    assert positives[0]==70227 and positives[1]==66227
    print('nonzero additions',positives[0],positives[1],'upper transfers negative/zero/positive',signs['-'],signs['0'],signs['+'])
    print('true angular sum of row ceilings',sum(map(upper,result)))
    return result
@lru_cache(None)
def log(t):
    assert t>=1
    return eq(t).log()
@lru_cache(None)
def ordinary(z):
    l,r=marks[z:z+2]
    assert 2*cap+l>1
    q=log(r/l)/eq(sn[z])
    cuts=[l+(r-l)*j/32 for j in range(33)]
    for a,v in zip(cuts,cuts[1:]):
        q-=log(v/a)*log(cap/(1-a-cap))/eq(1-a)
    assert q>0
    return q
def upper_density(B,x,y):
    """无短对子时的粗上包。每组只用一次体积和乘积下界。"""
    g=1-2*B
    D0=1-B-y
    D1=1-B-x
    assert D1<3*g and D0>=g and 1-x<8*g
    q=F(0)
    for k in range(3,8):
        if (k-2)*(B+D0)>=k*B:break
        # j=0, 全长
        t=B-(k-1)*D0
        if t>0:
            q+=t**(k-1)/(factorial(k-1)*factorial(k)*D0**(k-1)*(D0+t))
        if D1<=2*g:continue
        D=max(D0,2*g)
        w=D1-2*g
        # j=1 响应为零。j>=2 只需要短分量两两之和大于 d。
        for j in range(2,k+1):
            m=k-j
            R0=B-(k+m-2)*D/2
            if R0<=0:continue
            prod=g*(D/2)**(j-1)*D**m*(1+(R0+D/2-g)/D)
            if m:
                V=w**j*R0**(m-1)/(2**(j-1)*factorial(m-1))
            else:
                residual=max(F(0),k*(D1-g)-B-D1)
                V=min(w**(j-1)/2**(j-2),residual**(k-1)/factorial(k-1))
            q+=V*(j-1)**2/(prod*factorial(m)*factorial(j))
    assert q>=0
    return q
@lru_cache(None)
def norm(z,B):
    l,r=marks[z:z+2]
    if l>=B:return 0,'zero'
    ob=upper(ordinary(z))
    a=B-l
    g=1-2*B
    if a>=min(2*g,sn[z]):return ob,'ordinary'
    r=min(B,r)
    assert 0<a<min(2*g,sn[z],1-B-r) and 2*a<1-r and l>B/2
    cuts=[l+(r-l)*j/12 for j in range(13)]
    est=log(r*(1-l)/(l*(1-r)))
    for x,y in zip(cuts,cuts[1:]):
        term=eq(upper_density(B,x,y))
        if B>cap:term+=log(B*(1-y-cap)/(cap*(1-y-B)))/eq(1-y)
        est+=term*log(y/x)
    assert est>0
    u=upper(est)
    return (u,'platform') if u<ob else (ob,'ordinary')
def rates(ang):
    counts=Counter()
    aux=[arb(0) for _ in range(183)]
    for z in range(13,60):
        for d in range(18):
            G=arb_mat(T[z,d:,d:].tolist()).inv()
            assert G[0,0]>0
            q=[G[0,j] for j in range(18-d)]
            for k in range(183):
                N,kind=norm(z,capB(k,d))
                counts[kind]+=1
                if not N:continue
                a=sum(x*y for x,y in zip(p[k,z,d:].tolist(),q))
                aux[k]+=a*a*N/(unit*Q*G[0,0])
    rows=[upper(x+y) for x,y in zip(ang,aux)]
    assert min(rows)>0
    print('directions zero/ordinary/platform',counts['zero'],counts['ordinary'],counts['platform'])
    print('auxiliary sum of row ceilings',sum(map(upper,aux)))
    print('new rates x1e18 sum',sum(rows))
    return rows
# 计算保留量的实际区间。采用精确的 36 个均匀变量和的 CDF。
eta=F('.27987')/16420
Imin,*m0=map(int,read('test_gram'))
mass=[x+2 for x in m0]
assert len(mass)==16384 and min(mass)>0 and Imin>0
assert 3*(F('.130655')-eta)>(16384+36)*eta
assert (1+5*eta/F('.130655'))**2<F('1.00131')
@lru_cache(None)
def tail(x):
    t=x/eta
    n,d=t.as_integer_ratio()
    high=n//d
    lo=max(0,high-35)
    upper0=min(len(mass),high+1)
    den=factorial(36)*d**36
    count=den*sum(mass[upper0:])
    for i in range(lo,upper0):
        below=sum((-1)**j*comb(36,j)*(n-d*(i+j))**36 for j in range(high-i+1))
        assert 0<=below<=den
        count+=(den-below)*mass[i]
    return F(count,den)
def bound(x,y):
    assert x<y
    return F('1.00131')*(tail(x)-tail(y))/Imin
def mesh(d,y):
    beta,L=threshold(u8(X+y))
    a,h0=(4*beta-1)/3,min(L,1-3*beta/2)
    stop=min(beta,cap)
    intervals=[(1-2*beta,stop)] if a>=h0 else [(1-2*beta,a),(h0,stop)]
    J=4*y-F('.665')
    M=max(F('.37'),I(X+y+step))
    total=F(0)
    for x0,x1 in intervals:
        for z in range(13,60):
            l=max(x0,marks[z])
            r=min(x1,marks[z+1])
            if l>=r:continue
            u=F(0)
            for i in range(9):
                t=l+(r-l)*i/8
                s=min(F('.22'),t-F('.00006'),F('.55399')-t,1-t-sn[z]-M-F('.000151'),
                      (1-t-J)/2-F('.0000151'))
                assert 0<s<t and t+s<1-cap and 1-t-sn[z]-s>M+F('.00015')
                assert 1-t-2*s>J+F('.00003')
                u+=(1 if i in (0,8) else 2)/(s*t)
            total+=int(T[z,d,d])*(r-l)*u/(16*Q)
    return F(ceil(unit*total),unit)
def outside():
    o=F(0)
    near=bands[0]+move
    top=0
    for d,e in enumerate(ends):
        r=e+move
        cells=[near+(r-near)*i/12 for i in range(13)]
        for x,y in zip(cells,cells[1:]):
            assert outward(x)<outward(y)<=y
            q=mesh(d,y)
            top=max(top,q)
            o+=bound(outward(x),outward(y))*q
        near=r
    assert top<F('4.20')
    print('max exterior rate x1e15',rd(top))
    return o
def inside(rows):
    weights=[bound(x,y) for x,y in zip(II,II[1:])]
    rates=[F(i,unit)*a*a for i,a in zip(rows,amp)]
    loss=sum((1-a)**2*b0 for a,b0 in zip(amp,weights))
    assert rd(loss)<=843792896960
    return sum(r*s for r,s in zip(rates,weights)),max(rates),loss
large=[list(map(int,line.split())) for line in read('shift_large')]
tilt=[list(map(int,line.split())) for line in read('shift_tilt')]
assert len(large)==4 and all(len(a)==170 and min(a)>=0 for a in large)
def energy(j,a,b0=169):return F(sum(large[j][a:b0+1]),10**28)
@lru_cache(None)
def slope(a,j):
    costs={}
    for l,r,t,*ms in tilt:
        if r==l:continue
        assert l<r and t>0 and len(ms)==4 and min(ms)>=1
        q=t*((r*a-25)/l if l else 5*a/4)
        est=upper(eq(q).exp()*(1 if l else 22)*ms[j],1)+1
        costs[l]=min(costs.get(l,est),est)
    x=cap0-(X if j%2 else Y)-a/20
    start=next((k for k in range(170) if (100*k+5)*eta>x),170)
    return F(sum(costs.values()),10**50)+energy(j,start)
def budget(rows,outside_energy,maximum):
    inner,worst,loss=inside(rows)
    assert worst<maximum and outside_energy<=F('.000422593631256')
    pair=root(inner*outside_energy)
    print('max a^2 K, loss, M, O, pair x1e15',*map(rd,[worst,loss,inner,outside_energy,pair]))
    first=0
    fee=F('.000061512386233')+F('.000079498487548')
    for i,j in [(51,143),(55,135),(58,129),(67,119),(83,112)]:
        fee+=root(maximum*F('4.20')*energy(2,first,i)*energy(3,j+1))
        first=i+1
    levels=vec('1.66 1.90 2.14 2.34 2.52 2.72 2.88')
    cost=slope(levels[0],0)/2
    line=[]
    for a,q in zip(levels,levels[1:]+[None]):
        w=slope(q,0) if q else F('.065660804439765')
        y=maximum*slope(q,2) if q else inner
        f=F('1.5')*(root(F('3.5')*w*slope(3-a,1))+root(F('4.2')*y*slope(3-a,3)))
        cost+=f
        line.append(rd(f))
    assert cost<F('.000067')
    print('small seven rows x1e15',*line)
    print('large, small x1e15',rd(fee),rd(cost))
    # The other six costs and the two lower bounds are checked separately.
    bills=[4945419242,4129400126,75145391488,rd(pair),rd(fee),rd(cost),
           104593645242,514500085387,65468536971]
    credit=4400162947670+2915043686316-843792896960
    net=credit-2*sum(bills)
    print('full account x1e15',credit,*bills)
    print('one-sided sum and doubled net x1e15',sum(bills),net)
    return net
def main():
    guard()
    rows=rates(angles(*partitions()))
    digest=sha(np.array(rows,dtype='<i8'))
    print('K(1:183) SHA256',digest)
    assert digest=='bf91ea03958d18705a75cbe12cdf7cc753d5d964beb39b8a48e9499208468da4'
    assert rows==list(map(int,(here/'pair_rates.txt').read_text().split()))
    o=outside()
    result=budget(rows,o,F('1.428'))
    assert result==14416809448>0
if __name__=='__main__':main()
