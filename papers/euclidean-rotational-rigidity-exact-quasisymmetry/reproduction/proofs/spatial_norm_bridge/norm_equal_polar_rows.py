"""Total relative homogeneous symbols of the actual physical rows for algebraic J."""
from spatial_contact_certificate import physical_strain_rows,torsion_index
from planar_axis_certificate import names,ia,w as original_w,A as original_A,relation
from flint import fmpq_mpoly_ctx
from functools import lru_cache
from pathlib import Path
R=fmpq_mpoly_ctx.get(('L','M','J','z','iz','w','o','o1','o2','K','K1','K2','K3',*names[9:torsion_index]))
L,M,J,z,iz,w,omega,o1,o2,K,K1,K2,K3,*pp=R.gens();zero=R.constant(0);one=R.constant(1);pr=dict(zip(names[9:torsion_index],pp));A=pr['A'];p=w-L
def red(x):return (x%(L*L+M*M-J))%(z*iz-1)
def mul(a,*args):
    for f in args:a=red(a*f)
    return a
rates=(K*p*L-omega*M,K*p*M+omega*L,2*J*K*p,2*z*p,-2*iz*p,w*w+A-z*z+2*z*M,o1,o2,zero,2*p*K1,2*p*K2,2*p*K3)
def X(f):return red(sum((q*f.derivative(i) for i,q in enumerate(rates)),zero))
@lru_cache(None)
def raws():
    D,F,T=physical_strain_rows();F=(F+5*ia**2*(original_w**2+original_A)*D/3)%relation
    j=[]
    for f in (L,M):
        v=[f]
        for _ in range(3):v.append(X(v[-1]))
        j.append(v)
    rows=[]
    for q in (D,F,T):
        a=zero
        for m,c in q.to_dict().items():
            exp=(m[0]-m[1])//2;f=c*(z if exp>=0 else iz)**abs(exp)*w**int(m[2])
            for y,n in zip(pp,m[9:torsion_index]):
                if n:f*=y**int(n)
            for ii,grp in enumerate((m[3:7],m[torsion_index:torsion_index+4])):
                for t,n in enumerate(grp):
                    if n:f=mul(f,j[ii][t]**int(n))
            a+=f
        rows.append(red(a))
    return rows
def weight(m):return m[0]+m[1]+m[5]+m[6]+2*m[7]+3*m[8]
def go():
    for name,f in zip('DFT',raws()):
        top=max(weight(m) for m in f.to_dict());part=R.from_dict({m:c for m,c in f.to_dict().items() if weight(m)==top});print(name,'terms',len(f),'top',top,len(part),'angular deg',f.degrees()[6:9],flush=True)
        Path('norm_equal_top_'+name+'.raw').write_text(str(part))
if __name__=='__main__':go()
