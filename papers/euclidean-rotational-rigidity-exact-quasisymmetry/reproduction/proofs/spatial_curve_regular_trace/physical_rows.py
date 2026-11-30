"""The compact D row and the unconditional F center, from the supplied physical rows."""
from flint import fmpq as Q
from math import prod
from spatial_contact_certificate import physical_strain_rows,torsion_index
from spatial_curve_zero_norm import sources,profile_names
import sympy as s
D=physical_strain_rows()[0];R=D.context();g=R.gens();nm=R.names();rg=dict(zip(nm,g));a,ia,w,L,L1,L2=g[:6];M,M1,M2=g[torsion_index:torsion_index+3]
A,m,k,h12,h30=[rg[n] for n in ('A','m','k1','h12','h30')];z=a*a;J=L*L+M*M;XJ=2*(L*L1+M*M1);XXJ=2*(L1**2+L*L2+M1**2+M*M2);S=L*M1-M*L1;H=h12-A*(k-2*m)
cp=4*A*A*m-2*A*A*k-4*A*h12+5*A-6*h30
compact=ia**2*((2*H-4)*w*w+3*w*L-L1+cp)+8*w*L*(J-m*m)+4*w*XJ+16*L*XJ-8*XXJ-4*A*(J-m*m)+4*m-k+(18-8*H)*M+z*(-16*m*J+8*(3*J-m*m)*M+8*S+2*H-4)-16*z*z*J
pr=list(g);pr[nm.index('h03')]=R.constant(0);assert (D.compose(*pr)-compact)%(a*ia-1)==0
pr[nm.index('h30')]=-A*(24*A*(k-2*m)+20*H-29)/24
assert (cp-A*(H-Q(9,4))).compose(*pr)==0
print('compact D from every original physical monomial and strong-profile pole constant')
# Rebuild the four strong-profile equations and their solutions before extracting the two fixed rows.
import spatial_curve_strong_zero_contact as contact
import spatial_curve_strong_zero_series as js
A,m,delta,th,h,b,u,vf=s.symbols('A m delta theta h b u vf');h30,h04,h22,h40,Q0,P2=s.symbols('h30 h04 h22 h40 k2 P2');dct={'A':A,'m':m,'k1':delta+2*m,'h12':h+A*delta,'h03':0,'h13':0,'h30':h30,'h04':h04,'h22':h22,'h40':h40,'k2':Q0,'P2':P2}
vec=[s.Symbol(str(z)) for z in js.G]
for key,zv in zip(js.pro,js.pars):vec[js.G.index(zv)]=dct[key]
vec[js.G.index(js.W0)]=b;vec[js.G.index(js.U[0])]=0;vec[js.G.index(js.M0)]=m-th
strong={}
for P,kp in zip(contact.profile_constraints(),[h30,h04,h22,h40]):
    value = sum(s.Rational(str(c))*prod(k**int(i) for k,i in zip(vec,ex) if i)
                for ex,c in P.to_dict().items())
    value = s.factor(s.rem(value,b*b+A/2,b).subs(strong,simultaneous=True))
    polynomial = s.Poly(value,kp)
    assert polynomial.degree()==1
    pivot = s.factor(polynomial.LC())
    # A and b_s are units at every extra real-profile double zero. A single
    # monomial in these units is nonzero on the whole center, including v=0.
    for part in s.fraction(pivot):
        terms = s.Poly(part,A,b,domain=s.QQ).terms()
        assert len(terms)==1 and terms[0][1]!=0
    strong[kp] = s.factor(-polynomial.TC()/pivot)
    print('common-profile pivot',kp,pivot,flush=True)
raw=sources();eq=[]
for rr in (raw[0],raw[2]):
    ring,groups=rr;mi=min(ex[0] for ex in groups);assert mi==-1
    vals=[0]*len(ring.names());vals[0]=vals[1]=1;vals[2]=b;vals[3]=b*(1-u);vals[torsion_index]=vf
    for n,term in dct.items():vals[ring.names().index(n)]=term
    center=sum(s.Rational(str(c))*prod(k**int(i) for k,i in zip(vals,e) if i) for idx,group in groups.items() if idx[0]==mi for e,c in group.items());center=s.factor(s.rem(center,b*b+A,b).subs(strong,simultaneous=True));eq.append(center)
assert s.expand(eq[0]-A*(-h+3*u-s.Rational(5,4)))==0
expected=8*A*m*(1-u)+16*A*vf*(2*u-1)*(u-1)+(34-24*u)*A*th-33*u+36
assert s.factor(4*eq[1].subs(h,3*u-s.Rational(5,4))-expected)==0
print('fixed zD and zF2 unconditional centers from original rows',s.factor(eq[0]))
# The independent arclength calculation verifies H=-2 Q320+6 b^2 Q302
# identically before any fixed-center or common-strong-profile substitution.
from stationary_center_identity import third_center
hs = 3*u-s.Rational(5,4)
third = third_center(-A,u,dct['h12'],h04,h22,h40).subs(strong,simultaneous=True).subs(h,hs)
gap = (144*u-204)*A*th - (312*u**2-824*u+521)
assert s.factor(third-A*gap/8)==0
# The two values selected by the raw fourth slot, using the unconditional centers only.
branches = [{u:1,A*th:-s.Rational(3,20)}, {u:s.Rational(1,2),A*th:-s.Rational(187,132)}]
for branch in branches:
    assert s.expand(gap).subs(u,branch[u]).subs(A*th,branch[A*th])==0
one = s.expand(expected.subs(u,1)).subs(A*th,branches[0][A*th])
assert one==s.Rational(3,2)
half = s.expand(expected.subs(u,s.Rational(1,2))).subs(A*th,branches[1][A*th])
assert s.expand(half-4*(A*m-s.Rational(35,12)))==0
assert s.Rational(35,12)-branches[1][A*th]==s.Rational(13,3)
assert hs.subs(u,s.Rational(1,2))==s.Rational(1,4)
print('fixed H after the common strong rows: 8H/A =',s.expand(gap))
print('chi=1 gives 3/2; chi=1/2 gives Am=35/12, Atheta=-187/132, Av=13/3, h=1/4')
