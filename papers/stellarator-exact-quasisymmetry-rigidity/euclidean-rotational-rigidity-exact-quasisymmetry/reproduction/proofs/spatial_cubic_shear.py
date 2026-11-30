"""Exact cubic-contact obstruction when the forcing is algebraic over the shear ratio.

The optional --sections checks the original angular variable at two rational
shapes. Singular supplies the default exact ideal comparison. Set MSOLVE to
an alternative msolve executable to reproduce its ordered output.
"""
import argparse
import json
import os
import subprocess
import tempfile
from functools import lru_cache
from math import gcd, lcm
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx
from spatial_null_cubic_endpoint import endpoint


def deriv(f, field):
    return sum((f.derivative(i)*z for i, z in enumerate(field)), f.context().constant(0))


def physical():
    ring = fmpq_mpoly_ctx.get(("W", "L", "r", "B", "D", "s", "t"))
    W, L, r, B, D, s, t = ring.gens()
    zero = ring.constant(0)
    raw, residual0 = endpoint()

    def split(f):
        terms = {}
        for e, co in f.to_dict().items():
            assert not any(e[7:]) and e[5] >= e[6]
            ex = tuple(e[:5]) + (e[5]-e[6], e[6])
            terms[ex] = co
        return ring.from_dict(terms)

    old = list(map(split, raw))
    old.append(-2*(r+W-L)*t)
    oldR = split(residual0)
    beta = r+B+2*(L+1)
    shifted = [f.compose(W,L,r,beta,D,s,t) for f in old]
    old_angle = D+2*r*beta+2*(W-L)*beta+shifted[2]+2*shifted[1]
    mapped = [f.compose(W,L,r,beta,old_angle,s,t) for f in old]
    field = [mapped[0],mapped[1],mapped[2],D,zero,mapped[5],mapped[6]]
    G = mapped[4]-deriv(old_angle-D, field)
    field[4] = G
    R = oldR.compose(W,L,r,beta,old_angle,s,t)
    U = W+1
    assert field[0] == U*(2*L-W+1) and field[1] == -L*(2*U+B)
    assert field[2] == (-2*r*r+(-3*W+8*L-1)*r/2+(L*U-B)/2
                         -s*L*(3*W+2*L+B+4)/16+t*(-W*W+4*L+1)/16)
    assert G.degrees()[3] <= 2 and G.degrees()[4] <= 1 and not G.derivative(4).derivative(3)
    assert all(e[1]+e[2]+2*e[3]+4*e[4] <= 5 for e in G.to_dict())
    return old,oldR,field,R


def leading(field, rawR, order=5):
    ring = fmpq_mpoly_ctx.get(("a","c","k","s"))
    a,c,k,s = ring.gens()
    def coeff(raw, weight):
        terms = {}
        for (w,l,r,b,d,S,T), co in raw.to_dict().items():
            degree = l+r+b+2*d
            assert degree <= weight
            if degree == weight:
                assert w == T == 0
                e = (r,b,d,S)
                terms[e] = terms.get(e,0)+co
        return ring.from_dict(terms)
    v = [coeff(field[2],2)+a*c,c*c+k,coeff(field[4],3)+2*c*k,2*(1-a)*s]
    p = a-s/16
    assert deriv(p,v) == p*(c+4-2*a)
    R = coeff(rawR,4)
    rows = [R]
    for n in range(1,order+1):
        rows.append(deriv(rows[-1],v)/n)
    out = fmpq_mpoly_ctx.get(("k","p","c","s"),ordering="lex")
    es = []
    for f in rows:
        f = f.compose(a+s/16,c,k,s)
        q = out.from_dict({(e[2],e[0],e[1],e[3]):z for e,z in f.to_dict().items()})
        den = lcm(*(int(z.q) for z in q.to_dict().values()))
        q *= den
        content = gcd(*(int(z.p) for z in q.to_dict().values()))
        es.append(q/content)
    return es


def exact_identity(rows):
    ring = rows[0].context()
    location = Path(__file__).with_name("cubic-shear")
    index = json.loads((location / "index.json").read_text(encoding="utf-8"))
    cert = {
        "denominator": index["denominator"],
        "cofactors": [
            json.loads((location / name).read_text(encoding="utf-8"))
            for name in index["cofactors"]
        ],
    }
    assert [len(rows) for rows in cert["cofactors"]] == index["term_counts"]
    den = int(cert["denominator"])
    cofactors = [ring.from_dict({tuple(e):fmpq(int(z),den) for e,z in row}) for row in cert["cofactors"]]
    assert len(cofactors) == len(rows)
    assert sum((f*g for f,g in zip(rows,cofactors)),ring.constant(0)) == ring.gens()[1]**5
    print("Q[k,p,c,s] identity for p^5.", [len(f) for f in cofactors])


def coefficient(poly, idx, n):
    return poly.context().from_dict({tuple(0 if i==idx else k for i,k in enumerate(e)):c
                                     for e,c in poly.to_dict().items() if e[idx]==n})


def last_row(rawR):
    ring = fmpq_mpoly_ctx.get(("h","lam","chi"),ordering="lex")
    h,lam,chi = ring.gens()
    zero,one = ring.constant(0),ring.constant(1)
    U = 2*(h+1)
    den = h+1+lam
    s_num = 16*(h+1)
    t_num = chi*s_num
    v_num = ((32-32*h*h)*den-4*h*h*(s_num+t_num)-3*h*s_num)/8
    c_num = ((h+1)*(s_num-16*den)+4*t_num)/8
    nums = (2*h+1,h,-U/2,v_num-2*U*den,-h*c_num*v_num,s_num,t_num)
    weights = (0,0,0,1,2,1,1)
    def power(e):
        return sum(i*j for i,j in zip(e,weights))
    common = max(map(power, rawR.to_dict()))
    expanded = zero
    for e,co in rawR.to_dict().items():
        term = den**(common-power(e))
        for val,n in zip(nums,e):
            term *= val**n
        expanded += co*term
    removed = []
    for factor in (h,h+1,den):
        n = 0
        while not expanded%factor:
            expanded = expanded//factor
            n += 1
        removed.append(n)
    factor = expanded.leading_coefficient()
    F = expanded/factor
    assert F.degrees()[0] == 7 and coefficient(F,0,7) == (2*chi+3)**3/8
    G = F.compose(h,lam,fmpq(-3,2)*one)
    assert coefficient(G,0,0) == 3*(2*lam+3)*(lam+1)**3/256
    assert coefficient(G,0,3).compose(h,-one,chi) == fmpq(27,32)*one
    assert coefficient(G,0,1).compose(h,-3*one/2,chi) == fmpq(-569,1024)*one
    print("D^q R(h)=constant*h^i*(h+1)^j*D^k*F with q,i,j,k,constant",
          common,*removed,factor)
    print("F_7=(2 chi+3)^3/8; F_0 at chi=-3/2 is 3(2 lam+3)(lam+1)^3/256.")
    print("Final nonzero coefficients", fmpq(27,32), fmpq(-569,1024))


def exact_radial(field):
    ring = fmpq_mpoly_ctx.get(("h","y","a","c","v","s","t","ap"))
    h,y,a,c,v,s,t,ap=ring.gens()
    U=2*(h+1); dh=U*y; dy=-(h+y)*(v+c*y)-U*y
    vals=(2*h+1,h+y,a*y-U/2,v-2*U+c*y,ring.constant(0),s,t)
    row=16*((ap*y-1)*dh+a*dy-field[2].compose(*vals))
    delta=8+h*(s-16*a)
    assert coefficient(row,1,0)==delta*v+4*h*h*(s+t+8)+3*h*s-32
    assert coefficient(row,1,1)==delta*c+(s-16*a)*v-112*a*h-64*a+6*h*s+16*h+3*s-4*t+16
    assert coefficient(row,1,2)==(s-16*a)*c+32*a*a-64*a+32*(h+1)*ap+2*s


def same_ideal(ring, rows, expected, eliminate=None):
    from certificate_singular import run_singular
    data = ','.join(str(f) for f in rows)
    computation = f'eliminate(I,{eliminate})' if eliminate else 'I'
    program = (f'ring R=0,{ring}; ideal I={data}; ideal J={computation}; '
               f'ideal E={",".join(expected)}; ideal B=std(J); ideal C=std(E); '
               'if(size(reduce(B,C))==0 && size(reduce(C,B))==0) {print("EQUAL");} '
               'quit;')
    output = run_singular(program)
    assert 'EQUAL' in output.splitlines(), output


def exact_elimination(rows):
    if not os.environ.get('MSOLVE'):
        expected = ["p^4*s","p^5","p^3*s^3"]
        same_ideal('(c,k,p,s),(dp(2),dp(2))', rows, expected, 'c*k')
        print('Elimination over Q onto p,s', expected)
        return
    with tempfile.TemporaryDirectory() as tmp:
        folder=Path(tmp);src=folder/"leading.in";dest=folder/"leading.out"
        src.write_text("c,k,p,s\n0\n"+",\n".join(str(f).replace(" ","") for f in rows)+"\n")
        subprocess.run([os.environ["MSOLVE"],"-e","2","-g","2","-v","0","-f",str(src),"-o",str(dest)],check=True,capture_output=True)
        basis=dest.read_text().split("#---")[-1].strip()
        got=[e.strip() for e in basis.lstrip("[").split("]")[0].split(",")]
        assert got==["p^4*s","p^5","p^3*s^3"],got
        print("Elimination over Q onto p,s",got)


def fixed_sections(old,oldR):
    # Differentiate the full physical system before fixing either shape coordinate.
    ring=fmpq_mpoly_ctx.get(("r","b","d","s","t"))
    r,b,d,s,t=ring.gens();zero,one=ring.constant(0),ring.constant(1)
    raw=[list(f.to_dict().items()) for f in old+[oldR]]
    expected = ((2,["9*s-8*t","360*d+205*t+3168","120*b-55*t-408","360*r-65*t+216","t^2"]),
                (3,["9*s-8*t","27*d+31*t+144","108*b-61*t-360","108*r-25*t+72","t^2"]))
    for W,check in expected:
        initial=(W*one,one,r,b,d,s,t);jets=[[v]+[zero]*8 for v in initial];out=[]
        for i in range(9):
            @lru_cache(None)
            def product(e,n):
                if not any(e):
                    return one if n == 0 else zero
                j=next(k for k,v in enumerate(e) if v)
                f=list(e);f[j]-=1
                return sum((y*product(tuple(f),n-m) for m,y in enumerate(jets[j][:n+1]) if y),zero)
            def ev(f):
                return sum((v*product(tuple(map(int,e)),i) for e,v in f),zero)
            out.append(ev(raw[-1]))
            if i<8:
                new=[ev(f)/(i+1) for f in raw[:-1]]
                for js,y in zip(jets,new):
                    js[i+1]=y
            product.cache_clear()
        if not os.environ.get('MSOLVE'):
            same_ideal('(r,b,d,s,t),dp', out, check)
            print('Original physical shape',W,1,check)
            continue
        with tempfile.TemporaryDirectory() as tmp:
            folder=Path(tmp);src=folder/"shape.in";dest=folder/"shape.out"
            src.write_text("r,b,d,s,t\n0\n"+",\n".join(str(f).replace(" ","") for f in out)+"\n")
            subprocess.run([os.environ["MSOLVE"],"-g","2","-v","0","-f",str(src),"-o",str(dest)],check=True,capture_output=True)
            basis=dest.read_text().split("#---")[-1].strip()
            got=[e.strip() for e in basis.lstrip("[").split("]")[0].split(",")]
            assert got==check,(W,got)
            print("Original physical shape",W,1,got)


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--sections",action="store_true")
    p.add_argument("--eliminate",action="store_true")
    arg=p.parse_args()
    old,oldR,field,rawR=physical()
    exact_radial(field)
    rows=leading(field,rawR,8 if arg.eliminate else 5)
    exact_identity(rows[:6])
    if arg.eliminate:
        exact_elimination(rows)
    last_row(rawR)
    if arg.sections:
        fixed_sections(old,oldR)


if __name__=="__main__":
    main()
