"""Cold characteristic-zero certificate for all positive-norm same-order shear residues."""
from spatial_slow_shear_polar_rigidity import singular
import sympy as s
from spatial_characteristic_shear_chart import formal,through,reduce as chart_reduce,E,sigma,iz
from spatial_characteristic_shear_chart import check_face as face
from spatial_characteristic_shear_transverse import verify as transverse
from flint import fmpq_mpoly_ctx,fmpq
from collections import defaultdict

def project(q,R):
    out=defaultdict(fmpq)
    for a,c in q.to_dict().items():
        assert all(a[i]==0 for i in tuple(range(0,2))+tuple(range(6,9))+tuple(range(10,len(a))))
        n=int(a[2]+a[9]);assert n%2==0
        out[tuple(a[2:6])]+=c*(-1)**(n//2)
    return R.from_dict(out)

def finish():
    face(False);face(True)
    U,V,C=formal(2);assert all(a[6]==2 for a in C.to_dict());R=fmpq_mpoly_ctx.get(('t','k','u','v'));t,k,u,v=R.gens();O=R.constant(1);Z=R.constant(0)
    Cu=project(chart_reduce(-sigma*iz*C//(64*E*E)),R);rates=(t*(t-k),v,project(through(U,0),R),project(through(V,0),R))
    dd=lambda q,g:sum((q.derivative(j)*a for j,a in enumerate(g)),Z)
    # Fixed t: even if the log derivative u were to vary, V alone precludes it.
    V0=rates[3].compose(t,k,Z,v);V1=rates[3].derivative(2);assert V0.compose(t,t,Z,Z).gcd(V1.compose(t,t,Z,Z)) in (O,-O)
    def run(source):
        output='\n'.join(singular(source));assert 'CHECKED' in output and '?' not in output,output[-1400:]
    src='ring R=0,(u,t),dp;ideal I='+','.join(str(f.compose(t,t,u,Z)) for f in (rates[2],rates[3],Cu))+';ideal G=std(I);if(vdim(G)==1 && reduce(t+2,G)==0 && reduce(u-4,G)==0){"CHECKED";};quit;';run(src)
    # Nonconstant t: at t=2 the only affine point is the explicit section.
    d=[Cu]
    for _ in range(6):d.append(dd(d[-1],rates))
    src='ring R=0,(k,u,v),dp;ideal I='+','.join(str(q.compose(2*O,k,u,v)) for q in d)+';ideal G=std(I);if(vdim(G)==1 && reduce(k+2,G)==0 && reduce(3*u-4,G)==0 && reduce(v,G)==0){"CHECKED";};quit;';run(src)
    # Finite t at u=infinity, with r=1/u using the old u slot as r.
    D=Cu.derivative(2).derivative(2)/2;B=Cu.derivative(2).compose(t,k,Z,v);G=Cu.compose(t,k,Z,v);assert V1==-2*D and D.derivative(3)==1
    c=D+u*B+u*u*G;f=(rates[0],v,1-u*rates[2].derivative(2).compose(t,k,Z,v)-u*u*rates[2].compose(t,k,Z,v),V0+2*B+2*u*G)
    vb=(v-D).compose(2*O,k,Z,Z);gcd=Z;deg=[]
    for _ in range(4):
        row=c.compose(2*O,k,Z,vb);gcd=gcd.gcd(row);deg.append(int(row.degrees()[1]));c=dd(c,f)
    assert gcd==1 and deg==[-1,2,3,4]
    # Test that the asserted explicit rational graph is invariant, including its constraint.
    vv=s.symbols('t k u v');ts,ks,us,vs=vv
    ex=lambda q:sum(s.Rational(str(c))*s.prod(x**int(n) for x,n in zip(vv,a) if n) for a,c in q.to_dict().items())
    sub={ks:-2,us:8/(ts+4),vs:0};fl=[s.factor(ex(q).subs(sub)) for q in rates]
    assert fl==[ts*(ts+2),0,-8*ts*(ts+2)/(ts+4)**2,0] and s.factor(ex(Cu).subs(sub))==0
    print('constant residue t=-2,k=-2,u=4; affine t=2 length 1; infinity gcd=1 at degrees',deg,'; rational graph k=-2,u=8/(t+4),v=0',flush=True)
    transverse()
if __name__=='__main__':finish()
