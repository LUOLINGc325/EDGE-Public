"""Characteristic-zero resultant excluding lambda=-1 on every A=0 extreme."""
from functools import reduce
from itertools import permutations
from math import gcd,prod
from flint import fmpz_mpoly_ctx
import sympy as sp
import spatial_curve_zero_fast_chart as c
import spatial_curve_zero_fast_series as f


def substitute(p, index, image):
    if p.degrees()[index]<=0:
        return p
    data=list(f.G);data[index]=image
    return f.red(p.compose(*data))


def inverse(p):
    assert len(p)==1
    e,q=next(iter(p.to_dict().items()))
    assert not any(e[3:])
    val=f.red(f.s**int(e[0])*(-1)**int(e[0])*f.laur(int(e[2]-e[1]))/q)
    assert f.red(val*p)==f.one
    return val


def chart_rows(depth, rank_one=True):
    limit=8+2*depth
    gen=list(c.ring.gens())
    if rank_one:
        gen[11+c.profile_names.index('A')]=gen[11+c.profile_names.index('h30')]=c.empty
    def cut(p):
        p=p%(c.sg*c.sg+1)
        return c.ring.from_dict({e:q for e,q in p.to_dict().items() if e[0]+e[1]<=limit})
    d,F,T=[cut(p.compose(*gen)) for p in c.rows()]
    previous_cut,previous_A=c.cut,c.A
    try:
        c.cut=cut
        c.A=gen[11+c.profile_names.index("A")]
        V=c.elimin(d,F,T)
    finally:
        c.cut,c.A=previous_cut,previous_A
    def translate(row, isV):
        terms={}
        for ex,co in row.to_dict().items():
            e=list(map(int,ex));i,j=e[:2]
            assert i+j>=8*isV and not (i+j)%2
            gap=(i+j-8*isV)//2
            power=(i-j-(4 if isV else 2))//2
            Rexp=power+sum(e[7:11])
            pat=tuple((x,n) for x,n in enumerate(e[3:11]) if n)
            tag=gap,Rexp,pat
            v=co*f.laur(power)*f.s**e[2]*prod(v**n for v,n in zip(f.pr,e[11:]) if n)
            terms[tag]=terms.get(tag,f.z)+v
        return [(g,e,p,v) for (g,e,p),a in terms.items() if (v:=f.red(a))]
    return [translate(d,False),translate(F,False),translate(V,True)]


def determinant(a):
    return f.red(sum(((-1)**sum(p[j]>p[k] for j in range(3) for k in range(j+1,3))*
                      prod(a[i][p[i]] for i in range(3)) for p in permutations(range(3))),f.z))


def equations():
    f.pr[0]=f.pr[4]=f.pr[5]=f.z # A=P2=h30=0, k2 accounts for k2+P2.
    f.pr[6]=f.ctx.constant(f.fmpq(-7,16))
    f.pr[10]=3*f.pr[7]*f.pr[6]-18*f.B
    f.A=f.z
    rows=chart_rows(5)
    R=[f.one]+[f.z]*5; M=[-3*f.s/2]+[f.z]*5; N=[f.ctx.constant(f.fmpq(5,192))]+[f.z]*5
    eqs=[]
    def row_matrix():
        ind=[f.r*f.x-2*f.s*f.y]+[f.ind(p) for p in rows]
        return [[v.derivative(k) for k in (4,5,6)] for v in ind]
    mat=row_matrix()
    def solve_profile(eq,k):
        coef=eq.derivative(k);image=f.red(-(eq-f.G[k]*coef)*inverse(coef))
        assert not substitute(eq,k,image)
        for i,row in enumerate(rows):
            rows[i]=[(g,e,p,v) for g,e,p,a in row if (v:=substitute(a,k,image))]
        for seq in (R,M,N):
            seq[:]=[substitute(a,k,image) for a in seq]
        return image
    def parts(eq):
        return [f.ctx.from_dict({(0,)+tuple(e[1:]):q for e,q in eq.to_dict().items() if e[0]==k}) for k in (0,1)]
    for j in range(6):
        pack=f.Series(R[:j+1],M[:j+1],N[:j+1],j)
        vals=[pack.kin]+[pack.row(row) for row in rows]
        if j:
            active=(0,1,3) if j==3 else (0,1,2)
            ma=[[substitute(a,3,f.ctx.constant(j)) for a in mat[i]] for i in active]
            det=inverse(determinant(ma))
            for col,seq in enumerate((R,M,N)):
                ar=[[(-vals[i] if k==col else a) for k,a in enumerate(line)] for i,line in zip(active,ma)]
                seq[j]=f.red(determinant(ar)*det)
        elem=f.Series(R[:j+1],M[:j+1],N[:j+1],j)
        val=[elem.kin]+[elem.row(row) for row in rows];ii=2 if j==3 else 3
        assert not any(a for k,a in enumerate(val) if k!=ii)
        p,q=parts(val[ii])
        if j==0:assert not (p or q)
        elif j==1:
            im=solve_profile(q,18)  # h04
            solve_profile(substitute(p,18,im),16)  # h22
        elif j==2:
            im=solve_profile(p,10)  # k2+P2
            eqs.append(substitute(q,10,im))
        elif j>=3:eqs.append(p);eqs.append(q)
        if j in (1,2):mat=row_matrix()
        print('physical order',j,'real and imaginary supports',len(p),len(q),flush=True)
    p2,p3,q3,p4,q4,p5,q5=eqs
    assert all(v.degrees()[15]<=1 for v in (p4,q4,p5,q5))
    h40=p4.derivative(15)
    return [p2,p3,q3,f.red(h40*q4-q4.derivative(15)*p4),f.red(h40*p5-p5.derivative(15)*p4)]


def integer_polynomials(eqs):
    M,K,G,U=sp.symbols('M K G U')
    def convert(v):
        terms=[]
        for e,q in v.to_dict().items():
            assert not any(e[i] for i in range(len(e)) if i not in (1,2,8,9,14)),e
            degree=e[1]-e[2]-e[8]-e[9]-2*e[14]
            terms.append((int(degree),sp.Rational(str(q))*M**int(e[8])*K**int(e[9])*G**int(e[14])))
        lo=min(d for d,v in terms)
        assert all((d-lo)%3==0 for d,v in terms)
        return sp.Poly(sum(v*U**((d-lo)//3) for d,v in terms),K,G,M,U).clear_denoms()[1].primitive()[1].as_expr()
    pol=[convert(v) for v in eqs]
    assert sp.degree(pol[0],U)==1 and not sp.diff(pol[0],U).free_symbols
    u=sp.solve(pol[0],U)[0]
    ring=fmpz_mpoly_ctx.get(('K','G','M'))
    out=[]
    for a in pol[1:]:
        p=sp.Poly(a.subs(U,u),K,G,M).clear_denoms()[1].primitive()[1]
        out.append(ring.from_dict({e:int(v) for e,v in p.terms()}))
    return out


def check():
    pol=integer_polynomials(equations())
    def primitive(p):
        c=reduce(gcd,(int(a) for a in p.to_dict().values()),0)
        return p//c if c>1 else p
    def resultant(a,b,k):
        p=primitive(a.resultant(b,k))
        assert p
        print('integer resultant',k,p.degrees(),len(p),flush=True)
        return p
    a,b,c=[resultant(pol[0],p,0) for p in pol[1:]]
    d,e=resultant(a,b,1),resultant(a,c,1)
    assert d.gcd(e).is_constant()
    print('The two univariate primitive eliminants are coprime in characteristic zero.',flush=True)


if __name__=='__main__':check()
