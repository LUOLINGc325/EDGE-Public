import sympy as S
from curve_quartic_slow_double import fields
k,t,y,s,L,A0,N,C,H=S.symbols("k t y s L A0 N C H")
def get():
    raw,lam,dc=fields()
    def sy(f):return S.sympify(str(f).replace("^","**"))
    n,a,d,l,ik=S.symbols("n a d l ik")
    def shrink(f):
        f=f.subs(ik,1/k).subs({n:k*N,a:k*(A0+2*N),d:k*C,l:k*L,H:k*H},simultaneous=True)
        return S.expand(f).subs(k**2,y)
    # Substituting k**2 in rational powers requires an expanded Laurent ring.
    def short(f):
        ls=S.expand(f).as_ordered_terms(); out=0
        for m in ls:
            a=m.as_powers_dict().get(k,0);assert int(a)%2==0
            out+=m/k**a*y**(int(a)//2)
        return S.expand(out).subs(N**2,s)
    F={j:short(shrink(sy(f))) for j,f in raw.items()}
    D=short(shrink(sy(dc)/k))
    return F,D
def pick(case):
    F,D=get()
    amt=1-(1-y)*(t*t+3*t)
    if case=="s":
        L0=S.expand(64*D/29)
        d0=A0*amt-S.Rational(145,16)*L0
        subs={L:L0,C:d0}
    else:
        subs={C:A0*amt+80*y*t*t}
    out={j:S.factor(p.subs(subs)) for j,p in F.items()}
    return out
if __name__=='__main__':
    from pathlib import Path
    for case in ('s','w'):
        a=pick(case)
        path=Path('curve_quartic_slow_double_reduce_'+case+'.out')
        path.write_text('\n'.join(str(j)+' '+str(f) for j,f in a.items())+'\n')
        for j,f in sorted(a.items()): print(case,j, str(f)[:195])
