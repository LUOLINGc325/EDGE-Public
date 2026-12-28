"""Integer-only enclosure for the strong competition interface in DY7.
Run with Python 3, without -O.  No nonstandard packages."""
from fractions import Fraction as F
from concurrent.futures import ProcessPoolExecutor

if not __debug__:
    raise ValueError("Assertions must be enabled")
B, H, A, N = 368, 64, 18, 160
S = 1 << B
T = F(17, 2)
X = F("1.509990676945072089152775061290982570554915320883075459898188")
lo, hi = X-F(2,10**60), X+F(2,10**60)
# A/(1-A t) majorizes both series. Derivative tail majorizes value tail.
q = F(A,H)
tail = 1+int(S*A*H*q**(N+1)*((N+1)-N*q)/(1-q)**2)

def product(arr,other,k,d):
    c = r = 0
    for j in range(k+1):
        x,e=arr[j]
        y,f=other[k-j]
        c += x*y
        r += abs(x)*f+(abs(y)+f)*e
    return ((c >> B)//d, (r >> B)//d+2)

def start(value):
    (x,e),(v,r)=value
    assert abs(x)+e<=A*S and abs(v)+r<=A*A*S
    return [(x,e),(v//H,r//H+2)]

def advance(seq):
    x=r=v=f=0
    for i,(a,b) in enumerate(seq):
        x+=a
        r+=b
        v+=i*a
        f+=i*b
    return (x,r+tail),(H*v,H*f+tail)

def bounds(value):
    x,e=value
    return F(x-e,S),F(x+e,S)

def run(pair):
    low,high=pair
    m=int((low+high)*S/2)
    r=2+int((high-low)*S/2)
    U=((S,0),(m,r))
    V=((S,0),(-m,r))
    for _ in range(int(T*H)):
        a,b,c=start(U),start(V),[]
        for k in range(N-1):
            d=H*H*(k+1)*(k+2)
            c.append(product(a,b,k,1))
            a.append(product(c,b,k,d))
            b.append(product(c,a,k,d))
        U,V=advance(a),advance(b)
    return list(map(bounds,(*U,*V)))

def main():
    with ProcessPoolExecutor(max_workers=3) as pool:
        L,R,M=list(pool.map(run,[(lo,lo),(hi,hi),(lo,hi)]))
    # undershoot and overshoot
    assert L[3][0]>0 and R[2][1]<0
    u,du,v,dv=M
    assert u[0]>16 and u[1]<18 and v[1]< F(1,10**22)
    # u(z+T) <= 18+2z, v(z+T) <= v(T)*exp(-16 z)
    assert 2*hi*hi-1 < 4
    err=v[1]**2*(18*T/32+(18+2*T)/32**2+F(4,32**3))
    left=u[0]-T*du[1]-err
    right=u[1]-T*du[0]
    assert left>0
    low=F("1.72917500720008937976")
    high=F("1.72917500720008937977")
    assert low**4*(2*hi*hi-1)<(8*left/3)**4
    assert high**4*(2*lo*lo-1)>(8*right/3)**4
    print("1.72917500720008937976 < S < 1.72917500720008937977")

if __name__ == "__main__":
    main()
