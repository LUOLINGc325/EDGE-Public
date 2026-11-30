"""First coefficients of the physical equations at a bounded-speed stationary pole."""
from itertools import combinations
from math import prod
from pathlib import Path
import gzip
from strong_contact import physical_centres,shared_centre
import sympy as s
import spatial_curve_polar_faces as phys

R,du,dn,dw=s.symbols('R du dn dw')
A,m,K,v,H=s.symbols('A m k v h'); Hcal=s.Symbol('H')
profile=s.symbols('A m k1 k2 P2 h30 h12 h03 h40 h22 h13 h04 h50 h41 h32 h23 h14 h05')
A,mm,k1,k2,P2,h30,h12,h03,h40,h22,h13,h04,*fifth=profile
weight=[2,-2,-2,-4,-4,2,0,0,2,0,0,-2,0,0,0,0,0,0]
cdata=physical_centres()
raw=phys.rows('finite'); vrow=phys.residue('finite',raw,lambda v:v%phys.y**6,8)
# Each monomial consists of x exponent, W exponent, derivative powers, n exponent, explicit b exponent, profile powers, coefficient.
def lower(raw,offset=0):
    out=[]
    for e,c in raw.to_dict().items():
        e=list(map(int,e))
        if e[0]<offset or e[0]>offset+1 or e[17] or e[20] or sum(e[3:6])>1:continue
        a=e[0]-offset;l=e[2:6];n=e[6:10];pp=e[10:]
        bp=2*a+e[1]+sum((j+1)*l[j]+j*n[j] for j in range(4))+sum(i*j for i,j in zip(pp,weight))
        out.append((a,e[1],l,n,sum(n)-a,bp,pp,s.Rational(str(c))))
    return out
def fourth(path):
    out=[]
    for line in gzip.open(path,'rt'):
        *xp,val=line.split();e=list(map(int,xp))
        assert e[3]>=2 and e[2]==0
        e[3]-=2
        if e[1]>1 or e[28] or e[31] or sum(e[4:12])>1:continue
        l=e[3:12];n=e[12:21];pp=e[21:]
        if any(pp[12:]):raise ValueError('unreduced fifth flux')
        wx=e[1]-e[0]-sum((j+1)*l[j]+j*n[j] for j in range(9))
        bp=3*e[1]-e[0]+sum(i*j for i,j in zip(pp,weight))
        out.append((e[1],wx,l,n,sum(n)-e[1],bp,pp,s.Rational(val)))
    return out
def eval_first(row,chi,nsq):
    # Leading physical powers in b differ by multiples of 6. Retain that parameter.
    B=s.Symbol('B')
    powb=min(m[5] for m in row)
    npar={m[4]%2 for m in row}
    assert len(npar)==1
    base=s.Integer(0);lin=s.Integer(0)
    for a,wx,l,n,np,bp,pp,co in row:
        assert (bp-powb)%6==0
        LJ=[1-chi,*([0]*(len(l)-1))]
        zero=sum(j for j,val in zip(l,LJ) if val==0)
        if a+zero>1:continue
        cf=co*nsq**(np//2)*B**((bp-powb)//6)*prod(x**j for x,j in zip(profile,pp) if j)*prod(y**j for j,y in zip(l,LJ) if j and y)*(-chi)**sum(i*j for i,j in enumerate(n))
        if a==1:lin+=cf;continue
        if zero:
            j=next(i for i,(v,z) in enumerate(zip(LJ,l)) if not v and z)
            lin+=cf*chi**j*(dw-du);continue
        base+=cf
        mult=wx*dw
        if l[0]:mult+=l[0]*(dw-du)/(1-chi)
        if n[0]:mult+=n[0]*dn
        mult+=sum(n[1:])*du/chi
        lin+=cf*mult
    return s.factor(base),s.factor(lin)
def shared(chi,r):
    hs,zz=shared_centre(chi,r)
    cc={A:-1,H:hs,v:mm-zz}
    return {A:-1,k1:K+2*mm,h12:hs-K,h30:s.factor(cdata[Hcal].subs(cc)-K),
            **{t:s.factor(cdata[t].subs(cc)) for t in (h04,h22,h40)}}
def check_first(path):
    third_face = lower(vrow,4)
    fourth_face = fourth(path)
    last_parameters = None
    for chi,rr in [(s.Integer(1),R),(s.Rational(2,3),s.Rational(-1,4)),
                   (s.Rational(7,16),s.Rational(1,128))]:
        equations = []
        for term_list in [lower(raw[0]), lower(raw[1]), third_face, fourth_face]:
            centre, row = eval_first(term_list,chi,rr)
            values = shared(chi,rr)
            assert s.factor(centre.subs(values,simultaneous=True)) == 0
            row = s.factor(row.subs(values,simultaneous=True).subs(dw,2/(chi-2)))
            if chi == 1:
                row = s.factor(row.subs(dn,-du-2))
            assert not row.has(s.Symbol('B'))
            equations.append(row)
        if chi == 1:
            # Rows D,F and the fourth do not contain either remaining horizontal profile.
            matrix, rhs = s.linear_eq_to_matrix([equations[j] for j in (0,1,3)], [du])
            assert not any(q.has(K,mm) for q in [*matrix,*rhs])
            minors = [s.fraction(s.factor(matrix[i]*rhs[j]-matrix[j]*rhs[i]))[0]
                      for i,j in combinations(range(3),2)]
            q = s.Poly(s.gcd_list(minors),R).monic().as_expr()
            assert q == R+s.Rational(1,8)
            assert matrix[0].subs(R,-s.Rational(1,8)) == 0
            assert rhs[0].subs(R,-s.Rational(1,8)) == -59
            print('Primary common factor 8R+1, D then gives 0=-59.',flush=True)
        else:
            matrix,rhs = s.linear_eq_to_matrix(equations,[du,dn])
            aug = matrix.row_join(rhs)
            projected = [s.factor(aug.extract([0,1,j],range(3)).det()) for j in [2,3]]
            p,q = projected
            if chi == s.Rational(2,3):
                p = s.cancel(p/(s.Rational(10240,27)))
                q = s.cancel(q/(s.Rational(4398046511104,243)))
                assert s.expand(q-5*p) == -493668
                print('2/3 centre yields incompatible affine constraints.',flush=True)
            else:
                roots=s.solve([p,q],[K,mm],dict=True)
                assert len(roots)==1
                last_parameters=(roots[0][K],roots[0][mm])
                assert last_parameters==(s.Rational(-2643599378279249,490830126336000),
                                         s.Rational(-4800853970461,1937487340800))
                print('7/16 centre fixes both scaled profiles',last_parameters,flush=True)
    return last_parameters
