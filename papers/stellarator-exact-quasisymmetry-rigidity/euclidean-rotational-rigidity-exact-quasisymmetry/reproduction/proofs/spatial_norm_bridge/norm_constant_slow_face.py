"""f→infinity evaluation of exact normalized physical rows when J=m² and f=o(w)."""
from spatial_contact_certificate import physical_strain_rows,torsion_index
from planar_axis_certificate import names
from flint import fmpq,fmpq_mpoly_ctx
from collections import defaultdict
from functools import lru_cache
R=fmpq_mpoly_ctx.get(('z','iz','w','i',*names[9:torsion_index]))
z,iz,w,I,*pp=R.gens();one=R.constant(1);zero=R.constant(0)
p=dict(zip(names[9:torsion_index],pp));A=p['A'];m=p['m'];kk=p['k1'];C=m*m
HI=11;LO=-12
def norm(f):return (f%(I*I+1))%(z*iz-1)
def clean(d):return {k:q for k,v in d.items() if LO<=k<=HI and (q:=norm(v))}
def plus(*xs):
    r=defaultdict(lambda:zero)
    for x in xs:
        for k,c in x.items():r[k]+=c
    return clean(r)
def prod(x,y):
    r=defaultdict(lambda:zero)
    for k,c in x.items():
        for j,d in y.items():
            if LO<=k+j<=HI:r[k+j]+=c*d
    return clean(r)
def sc(a,x):return clean({k:a*c for k,c in x.items()})
def const(f):return {0:f}
L={-1:one/2,1:C/2};M={-1:-I/2,1:I*C/2}
dx=plus(const(2*z*w),sc(-2*z,L));di=plus(const(-2*iz*w),sc(2*iz,L))
dw=plus(const(w*w+A-z*z),sc(2*z,M))
E=4*A*A*m-2*A*A*kk-4*A*(2-2*A*m+A*kk)+5*A-6*p['h30']
RR=-16*z**3*C-16*z*z*m*C+(4*m-kk)*z+E;SS=16*C*z*z+2*z
a=16*I*C*z*z;ip={0:one}
for j in range(1,HI+1):ip[j]=norm(-a*ip.get(j-1,zero)+C*ip.get(j-2,zero))
theta=prod(sc(-2*I,prod({1:one},plus(sc(3*w,L),const(RR),sc(SS,M)))),ip)
def X(y):
    r={}
    for ix,f in enumerate((dx,di,dw)):
        r=plus(r,prod(f,{n:c.derivative(ix) for n,c in y.items()}))
    return plus(r,prod(theta,{n:-I*n*c for n,c in y.items()}))
@lru_cache(None)
def jets():
    out=[]
    for f in (L,M):
        j=[f]
        for _ in range(3):j.append(X(j[-1]))
        out.append(j)
    return out
def calc(row):
    out={};j=jets();hp=2-2*A*m+A*kk
    for q,c in row.to_dict().items():
        zpow=(q[0]-q[1])//2;v=c*(z if zpow>=0 else iz)**abs(zpow)*w**int(q[2])
        for a,b in zip(pp,q[9:torsion_index]):
            if b:v*=(zero if a==p['h03'] else hp if a==p['h12'] else a)**int(b)
        if not v:continue
        x=const(v)
        for i,gg in enumerate((q[3:7],q[torsion_index:torsion_index+4])):
            for k,b in enumerate(gg):
                for _ in range(int(b)):x=prod(x,j[i][k])
        out=plus(out,x)
    return out
def go():
    from planar_axis_certificate import ia,w as original_w,A as original_A,relation
    D,F,_=physical_strain_rows();shift=(F+5*ia**2*(original_w**2+original_A)*D/3)%relation
    for key in shift.to_dict():
        jetgr=(key[3:9],key[torsion_index:])
        assert key[2]+sum(j*n for gr in jetgr for j,n in enumerate(gr))<=3
        assert sum((j+1)*n for gr in jetgr for j,n in enumerate(gr))<=5
    assert not {j:c for j,c in calc(D).items() if j<=0}
    h=calc(shift);data=defaultdict(list)
    for exp,v in h.items():
        if exp>0:continue
        for key in v.to_dict():data[int(key[2])].append(exp)
    env={j:min(q) for j,q in data.items()};assert env=={0:-3,1:-2,2:-1,3:0},env
    w3=R.from_dict({(m[0],m[1],0,*m[3:]):c for m,c in h[0].to_dict().items() if m[2]==3})
    assert w3==-336*I*C
    print('exact global w-degree at most 3, original total jet weight at most 5, h minima',env,'leading /w^3',w3,flush=True)
if __name__=='__main__':go()
