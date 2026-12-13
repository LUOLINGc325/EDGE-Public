"""Independent rational bounds. No floating point comparisons and no LP solver."""
from fractions import Fraction as Q
from itertools import product,combinations
from math import floor
assert __debug__
def q(s):return [Q(i) for i in s.split()]
def show(name,r):
    print(name,str(r),floor(r*10**12),'units of 10^-12 (floor)')
def report(name,rows):
    for key,val in zip(name,zip(*rows)):show(key,min(val))
eta=Q(27987,1642000000)
c=Q('.130655');X=Q('.25828');Y=Q('.27960')
nano=Q(1,10**9);mu=1000*nano
def U(m):return (100*m+5)*eta
for family,labels,cap in [('H',[(51,143),(55,135),(58,129),(67,119),(83,112)],Q('.4195')),
                           ('G',[(58,117),(67,111),(83,104)],Q('.3987'))]:
    bounds=[]
    for i,j in labels:
        x=U(i);y=U(j);z=min(x,c)
        if family=='G':assert x<=Q('.52494')-Y-Q('.083') and y<=Q('.52494')-X-Q('.067')
        a=max(3*c,5*(x+y)/4,z+y+min(z,y/2),4*max(Y,x+c)/3)
        b=max(4*c,3*(x+y)/2,z+y+2*min(z,y/2),5*max(Y,x+c)/3)
        assert a<cap and x+y<Q('.334') and b<Q('.52990')
        bounds.append((Q('.334')-x-y,cap-a,Q('.52990')-b))
    report([family+' large',family+' plus 1',family+' plus 2'],bounds)
pm=[]
for t,smax in [('.519721','.5165604'),('.519510','.5170004')]:
    for s in q('.499999 .49999999 '+smax):
        w=max(10*nano,s-Q('.5')+20*nano)/2
        d=Q(t)-s
        pm.append((1-54*w-15*d-5*Q('.1003'),1-68*w-14*d,Q('.1001')-Q(1,18)-(28*w+2*d)/9))
assert min(map(min,pm))>Q('.0018')
report(['PM I','PM II','PM III'],pm)
short=[]
for p in q('.52986 .53788'):
    for s in q('.499999 .49999999')+[p+400*nano]:
        w=max(10*nano,s-Q('.5')+20*nano)/2
        d=(p+50400*nano-s)/3+mu
        short.append(Q('.25005')+Q('3.5')*(p-Q('.5'))-Q('.25')-7*w-2*d)
assert min(short)==Q(3959,300000000)
show('short after scale retreat',min(short)-mu)
long1=3*Q('.5378804')-1-Q(3,2)*Q('.49984')+Q('.0134')/2
long2=3*400*nano-1+Q(3,2)*Q('.665')+Q('.00405')/2
assert long1<=long2==Q('-.0004738')
show('long worst saving',-long2)
for family,edges,intercept,lower in [('H','.52986 .52987125 .53788','.300115','.41960'),('G','.52494 .524965 .52986','.30014','.4')]:
    results=[]
    for p in q(edges):
        for s,t in product([Q('.4999999'),p+400*nano],[max(Q(lower),Q(intercept)+4*(p-Q('.5'))),Q('.5')]):
            z=mu;kap=mu;gap=p+50400*nano-s
            d=2*gap/3+mu;dr=gap/3+3*mu
            for rho in [t-dr,t-1500*nano]:
                for b,a in product([0,s-rho],[0,d]):
                    for nu in [-d-b,b]:
                        h=2*s-rho+t-1-b+nano
                        P0=h+kap-nu-nano
                        D=t-2*b-2*h-z-a
                        m=rho+b+(1-t-rho-kap+nu-b)+2*P0-D
                        J=max(0,h+P0+b+D-t);B=max(0,h-P0)
                        out=[h-P0-2*b,
                          nano+D+B+2*h-3*b-t,
                          nano+m/2+J+B+2*h-Q(7,2)*b-t,
                          nano+m/2+B+2*h-Q(5,2)*b-t,
                          nano+Q(3,2)*m+J+h+P0+2*B-Q(7,2)*b-D-t]
                        assert max(out)<=-999*nano
                        assert min(1-2*s+rho,t-s+rho,D,rho-D-a,D-b-h-P0-J)>0
                        results.append([-i for i in out])
    assert len(results)==192
    report([family+' '+k for k in ('det','area','line1','line2','osc')],results)
# All affine functions on (p,s) represented explicitly by three rational coefficients.
class A:
    def __init__(self,c=0,r=0,t=0):self.v=Q(c),Q(r),Q(t)
    def __add__(x,y):
        if not isinstance(y,A):y=A(y)
        return A(*(a+b for a,b in zip(x.v,y.v)))
    __radd__=__add__
    def __neg__(x):return x*(-1)
    def __sub__(x,y):return x+(-y)
    def __rsub__(x,y):return (-x)+y
    def __mul__(x,y):return A(*(a*y for a in x.v))
    __rmul__=__mul__
    def __truediv__(x,y):return x*(1/Q(y))
    def __call__(x,p,s):return x.v[0]+p*x.v[1]+s*x.v[2]
def vertices(cs):
    for f,g in combinations(cs,2):
        a,b,c=f.v;d,e,h=g.v
        det=b*h-e*c
        if not det:continue
        y=(c*d-h*a)/det,(a*e-b*d)/det
        if all(k(*y)>=0 for k in cs):yield y
p=A(0,1);s=A(0,0,1)
for index,endpoint in enumerate(['.53788','.529892']):
    lo=Q('.52986')
    domain=[p-lo,Q(endpoint)-p,s-Q('.510'),p+400*nano-s]
    lines=[Q('.129603')-(p-Q('.530'))*71/26,
           Q('.114998')-(p-Q('.53528'))*35/11,
           Q('.129261')-(p-Q('.530'))*903/359] if index==0 else [A('.129532')]
    points=set()
    for m in lines:
        sigs=[s/2-3*mu,(7-11*s-5*m-32*mu)/2,7-11*s-7*m-32*mu]
        for sig in sigs:
            face=domain+[v-m for v in lines]+[v-sig for v in sigs]
            for r,z in vertices(face):
                D=r+50400*nano-z
                for t,v in product([Q(0),m(r,z)],[sig(r,z),sig(r,z)-D/3-mu]):
                    points.add((r,z,t,v,sig(r,z),D))
    best=[]
    for r,z,t,v,sig,D in sorted(points):
        d3=4*D/3+mu
        u=z-v;h=z-2*v;k=1-z-v-t
        J=[2*t-k-2*h,2*t-v-2*h,t-k-h,2*t-k-h+(k-u)/2]
        J += [a+b for a,b in product([t,2*t+(-u+d3-6*t/7)/3],[(v-2*k)/3,(k+u-v)/3])]
        losses=[Q('.5')-z+v/4-(2*t+j+w)/12 for j,w in product(J,[0,2*t-v])]
        best.append((Q('.1301')-t,sig-Q('.2524'),z-sig-Q('.136')+D-6*t/7,h,k,u-6*t/7,1-(t+3*z+sig)/2,1-t-3*z/2,min(losses)))
    assert len(points)==[44,24][index]
    assert min(map(min,best))==[Q(7,3000000),Q(1,375000)][index]
    print('III',index,'vertices',len(points))
    report(['mass','split','small','H','K','U','zero1','zero2','16 nonzero'],best)
# Sum over the stripped primes and the gcd in the actual, unretreated scale.
def exps(mu=0,u=0,w=0,c=0,e=0,g=0,b=0,d=0):
    m,u,w,c,e,g,b,d=map(Q,[mu,u,w,c,e,g,b,d])
    h=u-w;j=c-e
    js=[2*m-j-2*h,2*m-j-2*h+c-w,m-j-h,2*m-j-h+(j-u)/2]
    js += [g+(w-2*j)/3+i+y/3 for i,y in product([m,2*m+(b+g+d-6*m/7-u)/3],[0,3*j+e+u-2*w])]
    return [j+2*m+y for j,y in product(js,[0,e+2*m-w])]
assert (min(exps(e=1)),max(exps(e=1)))==(0,2)
assert min(exps(c=1))==-1 and max(exps(c=1))==Q(1,3)
assert -Q(5,2)+max(exps(u=-1,w=1,c=-1,g=1))/6==Q(-5,3)
assert -Q(1,2)+max(exps(c=1))/12==Q(-17,36)
for j,z in product([1,2,3],[0,1]):
    value=j-Q(7,2)-Q(j,2)+Q(z,4)+max(exps(u=z-1,w=-z,c=j+z-2,b=1))/12
    assert value<=Q(-14,9)
    print('stripped',j,z,value)
print('all rational checks passed')
