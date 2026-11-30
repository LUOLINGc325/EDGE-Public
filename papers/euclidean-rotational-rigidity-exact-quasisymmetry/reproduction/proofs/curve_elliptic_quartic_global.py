"""All elliptic degree-four shear curves with holomorphic time and finite shear poles absent."""
from flint import fmpq_mpoly_ctx,fmpq
from spatial_contact_certificate import physical_strain_rows,torsion_index
from planar_axis_certificate import names
import sys
R=fmpq_mpoly_ctx.get(('v','u','b','ib','q','G',*names[9:torsion_index]))
v,u,b,ib,q,G,*pr=R.gens();pars=dict(zip(names[9:torsion_index],pr));zero=R.constant(0);one=R.constant(1)
K=u*u-u+G;d=ib/64;A=d+b*q;D=b*q*u*K-d*K*K-b*b
def norm(f):return (f%(v*v-D))%(b*ib-1)
def prod(x,y):return norm(x[0]*y[0]),x[1]+y[1]
def powr(x,n):
    if n==0:return one,0
    return norm(x[0]**int(n)),x[1]*int(n)
def X(x):
    f,a=x;rx=-2*v*f.derivative(1)-D.derivative(1)*f.derivative(0)
    return norm(K*rx+2*a*v*(2*u-1)*f),a+1
def actual(want='D',quiet=False):
    saved={}
    L=2*(1-u)*v,1;M=2*(1-u)*b-G*q*K,1;jets=[]
    for x in (L,M):
        cols=[x]
        for j in range(3):cols.append(X(cols[-1]))
        jets.extend(cols)
    sub=(v,1),*jets[:4],(zero,0),(zero,0),*((A if str(p)=='A' else p,0) for p in pr),*jets[4:]
    for nam,f in zip('DFT',physical_strain_rows()):
        if nam not in want:continue
        terms={}
        for mon,cf in f.to_dict().items():
            assert (mon[0]-mon[1]) % 2 == 0
            a=(mon[0]-mon[1])//2
            term=(b if a>=0 else ib)**abs(a),a
            for e,img in zip(mon[2:],sub):
                if e:term=prod(term,powr(img,e))
            n,expo=term;terms[expo]=terms.get(expo,zero)+cf*n
        maxE=max(terms);out=norm(sum(K**(maxE-e)*f for e,f in terms.items()))
        assert out != zero
        while out%K==zero:out=out//K
        mass={}
        for mon,cf in out.to_dict().items():
            m=list(map(int,mon));idx=m[0],m[1];m[0:2]=[0,0]
            mass.setdefault(idx,{})[tuple(m)]=cf
        bands={i:R.from_dict(j) for i,j in mass.items()}
        saved[nam]=bands
        if quiet:continue
        print(nam,'bands',[(i,len(j)) for i,j in sorted(bands.items())],flush=True)
        for i,j in sorted(bands.items()):print(nam,i,j,flush=True)
    return saved
if __name__=='__main__':actual(sys.argv[1] if len(sys.argv)>1 else 'D')
