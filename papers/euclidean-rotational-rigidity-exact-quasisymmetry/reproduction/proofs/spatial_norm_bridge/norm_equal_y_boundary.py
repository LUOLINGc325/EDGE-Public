"""Native comparable curvature/shear equations in the Euler first-integral coordinate."""
import sympy as S
from pathlib import Path
z,iz,J,n,k,chi,m,h,c,b,t,P,A,k1=S.symbols('z iz J n k chi m h c b t P A k1')
I=S.I
def raw(name):
    return S.sympify(Path('norm_equal_top_'+name+'.raw').read_text().replace('^','**'))
def face(name, kval=k, v=None, dp=None):
    nvars={str(v):v for v in raw(name).free_symbols}
    p=dict(L=1-n,M=-I*(1-n),w=1,iz=iz,J=J,K=kval,K1=0,K2=0,K3=0,A=A,m=m,k1=k1,h12=(chi+4-4*A*m+2*A*k1)/2,h03=h)
    o=-I*(1-kval*n) if v is None else v
    p.update(o=o,o1=o,o2=2*o)
    if dp:p.update(dp)
    return S.cancel(raw(name).xreplace({s:p[str(s)] for s in nvars.values() if str(s) in p}))
def main():
    for row in 'DFT':
        e=face(row)
        print(row,'symbols',e.free_symbols)
        coeff=S.Poly(e,J,iz,m,h,chi)
        for mon,cf in coeff.terms():
            print(row,mon,S.factor(cf))
        if row!='D':
            # If n = alpha<1, J pole and K = 1/n - 1.
            val=S.factor(e.subs(k,1/n-1))
            print('deep-J',row,[(q,S.factor(c)) for q,c in S.Poly(val,J,iz).terms()])
if __name__=='__main__':main()
