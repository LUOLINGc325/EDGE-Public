"""Physical support, deletion and prices of the configurations."""
from check_upper import *
from check_upper import outer as nc_outer
from bisect import bisect_right
from flint import arb,ctx
ctx.prec=192
assert __debug__
P1=F('.52494')
cap0=F('.52986')
rs=list(map(F,'.25828 .26670 .26790 .26910 .27010 .27090 .27158 .273 .275 .277 .27850 .27960'.split()))
cuts=[F('.23740')]+[x-move for x in E]
amps=[F(1)]+A
V5=rs[7:]
alpha=list(map(F,'.140 .1998 .1849 .1736 .165'.split()))
theta=[F(1),F(1,8),F(1,4),F(2,7),F(1,3)]
percent=[((0,0),(0,0)),((100,100),(0,0)),((75,72),(66,56)),((67,68),(43,35)),((81,83),(49,37))]
midlo,mid,upper1,upper2=map(F,'.53155 .53210 .53332 .53532'.split())
slices=[(l+(r-l)*j/8,l+(r-l)*(j+1)/8,h) for h,(l,r) in enumerate([(mid,upper1),(upper1,upper2)])for j in range(8)]
step=F('.00004')
def beta(r):return F('.30006')+4*(r-F('.5'))
def ordinary(r):return F('.250085')+F('3.5')*(r-F('.5'))
def angular(a,b,hcount=12):
    fee=0
    def u(t,h):return (1-t)/3+h*(5*t-2)/6
    for j in range(hcount):
        l,h=F(j,hcount),F(j+1,hcount)
        x=[(u(t,r),t-u(t,r),1-t-2*u(t,r),(1-t-u(t,r))/2,(1-t)/3)
            for t in (a,b) for r in (l,h)]
        w,v,m,n,o=(min(y)for y in zip(*x))
        assert min(w,v,m,n,o)>F('.1602')
        d=1/(w*w*m)+1/(w*n*n)+1/o**3
        fee+=(h*h-l*l)*root(d/36)/(w*v)
    return fee*((5*b-2)**3-(5*a-2)**3)/15
def rad(v,b):
    z=(1-b-slot(v))/2-F('.000020')
    assert F('.06')<z<F('.13')
    return z
def aux(v,b):
    z=(1-b-slot(v))/2-F('.000020')
    assert F('.047')<z<F('.11') and z<1-2*b-F('.00002')
    return z
def up(p):
    return (100*p+5)*eta
groups=[(51,143),(55,135),(58,129),(67,119),(83,112)]
levels=[F(a,100) for a in (166,190,214,234,252,272,288)]
L=[list(map(int,row.split()))for row in data('shift_large.txt',
    '6efa518c08a66a02a608c1b4e74b91ccc346c341f1cce0ed6266386af952f940').splitlines()]
records=[tuple(map(int,row.split())) for row in data('shift_tilt.txt',
    '74b604f13b1a77ac344e6aee6980a9f862e7aff20356d1d875194f1887889fca').splitlines()]
assert len(L)==4 and all(len(r)==170 and min(r)>=0 for r in L)
bins=sorted(set((l,r) for l,r,b,*m in records if l<r))
assert bins[0][0]==0 and bins[-1][1]==50000
assert all(p[1]==q[0] for p,q in zip(bins,bins[1:]))
assert 8*max(levels)<25 and 8*F(5,4)**22>=1000
def energy(j,a,b=169):
    return F(sum(L[j][a:b+1]),10**28)

shift=F('.000042')
xi=F('.25512')
ve=F('.27650')
assert xi+ve>F('.53160') and xi+move in E and ve-move in end
assert F('.25026')-shift>F('.25020') and F('.27158')-shift>F('.27152')
def im(x):return x-shift if x<=xi else x
def em(x):return x-shift if F('.27158')<=x<=ve else x
# Only use em on the 12 original endpoints and on exterior microcells.
assert all(em(x)<em(y) for x,y in zip(rs,rs[1:]))
assert all(im(x)<im(y) for x,y in zip(cuts,cuts[1:]))
assert im(X)==X and em(Y)==Y and em(rs[6])==cap0-X-shift
assert all(x-shift<=im(x)<=x for x in cuts)
b0=F('.419686')
radial=[cuts[0]]+[im(x) for x in cuts[1:]]
@lru_cache(None)
def portion(i):
    return amps[i]**2*bound(radial[i],radial[i+1])
@lru_cache(None)
def area(a,b):
    if a>=b:return F(0)
    assert radial[0]<=a<b<=X
    i=bisect_right(radial,a)-1
    j=bisect_right(radial,b)-1
    if j==i:return bound(a,b)*amps[i]**2
    g=bound(a,radial[i+1])*amps[i]**2
    if b>radial[j]:g+=bound(radial[j],b)*amps[j]**2
    return g+sum(portion(k)for k in range(i+1,j))

def fourier():
    a=arb(1)
    for n in (5,7):
        a*=arb(1)/2+sum(1/(2*n*(arb.pi()*k/(2*n)).sin()) for k in range(1,2*n,2))
    assert a<arb(12)/5
    return F(12,5)
def price(a,j):
    c={}
    for l,r,b,*m in records:
        if l==r:continue
        assert len(m)==4 and min(m)>=1 and b>0
        h=b*((r*a-25)/l if l else F(5,4)*a)
        x=(arb(h.numerator)/h.denominator).exp()*m[j]*(1 if l else 22)
        u=int(x.upper().ceil().unique_fmpz())+1
        assert x<arb(u)
        c[l]=min(c.get(l,u),u)
    peak=F('.529860')-[Y,X][j%2]-a/20
    n=next((k for k in range(170) if up(k)>peak),170)
    return F(sum(c.values()),10**50)+energy(j,n)
def repair():
    a=0
    r=0
    for b,c in [(58,117),(67,111),(83,104)]:
        x,y=up(b),up(c)
        assert x<=P1-Y-F('1.66')/20 and y<=P1-X-F('1.34')/20
        assert max(3*C,5*(x+y)/4,4*max(x+C,Y)/3,min(x,C)+y+min(x,C,y/2))<F('.3987')
        r+=root(energy(0,a,b)*energy(1,c+1))
        a=b+1
    r+=root(F('.065660804439765')*price(F('1.34'),1))
    old=(F('.000079498487548')+F('.000067'))/F('1.87')
    assert F('1.87')**2<F('3.5')
    print('G and H corrections',rd(r),rd(old))
    return (old+r)*root(F(len(rs)-1))
def lowcost():
    R=repair()
    total=[F(0)]*len(rs)
    ticks=96
    x0=F('.4')
    h=(b0-x0)/ticks
    for j in range(ticks):
        a=x0+j*h
        b=a+h
        w=angular(a,b)
        total[-1]+=w*R*root(1/rad(Y,b))
        p=F('.5')+(a-F('.30014'))/4
        assert p>P1
        for k,(l,v) in enumerate(zip(rs,rs[1:])):
            i=area(p-em(v),min(X,im(cap0-v)))
            if i:total[k]+=w*root(i*bound(em(l),em(v))/rad(v,b))

    print('low five-prime cost',rd(sum(total)),flush=True)
    return sum(total)
def pack(fees):
    # central H on common core, Fourier product on the remaining mutually disjoint pieces
    assert len(fees)==5
    common=sum(rt*root(bound(em(l),em(v))) for rt,l,v in zip(fees,rs[6:],V5))
    bad=energy(3,113)+price(F('1.34'),3)
    tail=fourier()*root(bad*sum(t*t for t in fees))
    print('direct, repair, total',rd(common),rd(tail),rd(common+tail))
    return common+tail
@lru_cache(None)
def massof(v,t,l,r):
    x=im(max(cap0,l-step)-v)
    if t>=b0:x=max(x,F('.5')+(t-F('.300118'))/4-em(v))
    y=min(X,im(r-step-v))
    return up18(area(x,y))
def triple(n=60):
    ans=[0]*5
    for j,v in enumerate(V5):
        b=beta(X+v+step)
        if b<=F('.446'):continue
        for a,t in sections(F('.446'),b,n):
            A=massof(v,a,upper2,X+v+step)
            if not A:continue
            # Inner cross section under 1/(uv) by a trapezoid
            d=1-2*t
            B=(3*t-1)/4*(1/(t*d)+4/(1-t)**2)
            ans[j]+=up18(2*(t-a)/a*root(A*B/aux(v,t)))
    return ans
def combined(n=300,m=100):
    ans=[0]*5
    low=F('.18270')
    endt=beta(X+Y+step)
    layers=[(midlo,mid,None)]+slices
    ell=[1-beta(r)-ordinary(r)-(F('.00005') if h!=None else 0)for l,r,h in layers]
    limits=[F('.19990'),F('.18490')]
    W=[F('.25380'),F('.23205')]
    div=[*map(lambda x:2*x,ell),*[beta(r)for l,r,h in layers],F('.419854')]
    U=[cap0+step,mid,upper1,upper2,X+Y+step]
    div.extend([F('.4'),*map(beta,U)])
    for a,b in sections(2*low,endt,n,div):
        # Two largest leaves y and t-y, x their lower leaf. A separate bound for each slice.
        rows=[]
        for k,(l,r,h) in enumerate(layers):
            if h is None:A,g=ell[k],beta(r)
            else:A,g=limits[h],beta([upper1,upper2][h])
            if a>=g or b<=2*A:continue
            prices=[massof(v,a,l,r)for v in V5]
            if not any(prices):continue
            rows.append((k,h,A,prices,a<beta(r)))
        if not rows and b<=F('.4'):continue
        Q=[]
        for j,v in enumerate(V5):
            M=[massof(v,a,l,h)for l,h in zip(U,U[1:])]
            Q.append([sum(p*k**2 for p,k in zip(M,[24]+[6*(1+f)+F((30-6*f)*max(s),100) for s in percent[j]]+[6])) for f in (0,1)])
        z=[aux(v,b)for v in V5]
        for u,w in sections(low,b/2,m,[x for x in ell]+limits+[b-F('.225'),a-F('.225'),(1-b)/3,(1-a)/3]):
            # Entire corner box intersects y<=t/2. Product yz>=u*max(a-w,a/2).
            d=a-w;e=b-u
            base=(w-u)*(b-a)/(u*max(d,a/2))
            G=[0]*5
            if a>=F('.4') and 3*w+b>1:
                A1=1-b-2*w
                A2=(1-b-w)/2
                A3=(1-b)/3
                assert min(A1,A2,A3)>F('.0965') and u>C
                P=1/(u*u*A1)+1/(u*A2*A2)+1/A3**3
                T=up18(P*(3*w+b-1)**2/36)
                G=[row[int(e>=F('.225'))]*T for row in Q]
            for k,h,A,M,active in rows:
                direct=active and w>ell[k]
                J=h!=None and e>=F('.225') and d<=W[h] and w>A
                if not (direct or J):continue
                L=A if J else ell[k]
                rho=up18((w-L)/(L*(1-b-w)))
                for j,p in enumerate(M):
                    if not p:continue
                    cf=0
                    if direct:
                        cf=6 if h==None else F((6-2*(d>=F('.225')))*percent[j][h][1],100)
                    if J:cf+=2
                    G[j]+=rho*cf**2*p
            for j,g in enumerate(G):
                if g:ans[j]+=up18(base*root(g/z[j]))
    return ans
def priceNC(j,n,h,sub=48):
    v=V5[j]
    top=X+v+step
    b=beta(top)
    crit=F(3,7)if (n,h)in [(5,1),(5,4),(6,0),(7,0)]else F(4,9)
    if b<=crit:return 0
    if n==6:b=min(b,beta(upper2))
    raw={(5,1):4,(5,2):2,(5,4):2,(6,0):0,(7,0):20,(7,5):10,(7,15):10,(9,0):70}[n,h]
    turn={(5,1):12,(6,0):40,(7,0):140}.get((n,h),0)
    tot=0
    g=theta[j]
    for l,r in sections(crit,b,sub,[beta(upper1),beta(upper2)]):
        points,vol=cone(n,h,r)
        assert len(points)==n and all(sum(p)==1 and min(p)>0 for p in points)
        old=cone(n,h,l)[1]
        density=up18((vol-old)/min(prod(p)for p in points))
        e=0
        for a,d,y in [(mid,upper1,0),(upper1,upper2,1),(upper2,top,2)]:
            if a>=top or l>=beta(d) or d<=a:continue
            s=F(percent[j][y][0],100) if y<2 else 0
            cf=raw*max(1,n*g-1)+turn*(1-g)*s
            e+=cf**2*massof(v,l,a,min(d,top))
        tot+=density*e
    return root(tot*nc_outer(v,n,h,b))

def masks():
    assert F('.5')+(4*root(F(5))+1)/10<F('1.5')
    left=0
    mixed=0
    for right,c in groups:
        x,y=up(right),up(c)
        h=min(x,C)
        assert x+y<=F('.334') and x+C<F('.30')
        assert h+y+min(h,y/2)<=F('.4195')
        assert h+y+2*min(h,y/2)<F('.520112')
        mixed+=root(F('3.5')*energy(0,left,right)*energy(1,c+1))
        left=right+1
    loss=energy(0,left)/2
    assert loss<=F('.000061512386233') and mixed<=F('.000079498487548')
    print('large: deletion and mixed',rd(loss),rd(mixed))
    print('slope: deletion',rd(price(levels[0],0)/2))

def run():
    masks()
    low=lowcost()
    assert low<=F(104593645242,10**15)
    t=triple()
    w=combined()
    print('top',*(rd(x)for x in t))
    print('joint marks',*(rd(x)for x in w))
    central=pack([x+y for x,y in zip(t,w)])
    kinds=[(5,1),(5,4),(5,2),(6,0),(7,0),(7,5),(7,15),(9,0)]
    other=pack([sum(priceNC(j,n,h)for n,h in kinds)for j in range(5)])
    assert central<=F(514500085387,10**15) and other<=F(65468536971,10**15)
if __name__=='__main__':run()
