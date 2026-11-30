"""The third-order angular law and high-weight third law after the actual first row."""
from norm_equal_euler_jet import ns,as_,J,iz,c,chi,n,I,reduce
from pathlib import Path
import sympy as S
u,C,y=S.symbols('u C y');n1,n2,n3,n4=ns[1:]
K0=1+chi/2
def d(f):
    return S.diff(f,y)*y+S.diff(f,u)*((n-S.Rational(1,4))*u+(n-K0-y)/16)+S.diff(f,C)*n*C+S.Add(*(S.diff(f,v)*w for v,w in zip(ns,ns[1:])))
def main():
    j=[u+C,(n-K0-y)/16-u/4]
    for _ in range(2):j.append(S.expand(d(j[-1])-n*j[-1]))
    for row in 'DFT':
        f=S.sympify(Path('norm_equal_euler_'+row+'.raw').read_text()).subs({iz:1,c:C})
        den=(n-1)**3 if row=='F' else 1
        part=f.diff(J)
        num=S.expand(part*den)
        coeff=S.Poly(num,*as_);cs=[coeff.coeff_monomial(1),*[coeff.coeff_monomial(p) for p in as_[:3]]];a,a1,a2=as_[:3]
        assert S.expand(num-cs[0]-cs[1]*a-cs[2]*(a*a+a1)-cs[3]*(a**3+3*a*a1+a2))==0
        q=S.expand(sum(q*v for q,v in zip(cs,j))+den*f.subs(J,0))
        ans=S.factor(q)/den
        print(row,S.factor(ans),flush=True)
        Path('norm_equal_first_'+row+'.raw').write_text(str(ans))
if __name__=='__main__':main()
