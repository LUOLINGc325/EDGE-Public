"""Two necessary Laurent faces for a transcendental shear when both strains are algebraic."""
from math import prod
from fractions import Fraction
import sympy as s
from spatial_contact_certificate import physical_strain_rows, torsion_index
from planar_axis_certificate import ia, w, relation, names

def main():
    D,F,_ = physical_strain_rows()
    F=(F+5*ia**2*w*w*D/3)%relation
    l = s.symbols('l0:6')
    n = s.symbols('n0:7')
    z,W,K,C = s.symbols('z W K C')
    profile = s.symbols(' '.join(names[9:torsion_index]))
    pv = dict(zip(names[9:torsion_index],profile))
    chi=-2*pv['A']*pv['k1']+4*pv['A']*pv['m']+2*pv['h12']-4
    def E(p):
        return s.expand(sum(p.diff(q[j])*q[j+1] for q in (l,n) for j in range(len(q)-1)))
    jets = []
    for q in (l,n):
        seq=[q[0]]
        for j in range(1,len(q)):seq.append(s.expand(E(seq[-1])+(j-1)*seq[-1]))
        jets.append(seq)
    def face(row,kind,beta=0):
        def wt(e):
            power=e[2]+sum((j-beta)*t for q in (e[3:9],e[torsion_index:]) for j,t in enumerate(q))
            return power+(0 if kind=='shear' else (e[0]-e[1])//2)
        terms={tuple(map(int,e)):v for e,v in row.to_dict().items()};h=max(wt(e) for e in terms)
        if kind=='infty':
            b=s.Rational(beta.numerator,beta.denominator); seq=[s.Integer(1)]
            for j in range(6):seq.append(s.expand(2*(j-b)*W*seq[-1]-(1+W*W)*seq[-1].diff(W)))
        val=0
        for e,v in terms.items():
            if wt(e)!=h:continue
            exts=(e[3:9],e[torsion_index:]);p=s.Rational(str(v))*prod(g**j for g,j in zip(profile,e[9:torsion_index]) if j)
            if kind=='shear':
                p*=z**((e[0]-e[1])//2)*prod(a**b for ex,seq in zip(exts,jets) for a,b in zip(seq,ex) if b)
            else:
                p*=W**e[2]*K**sum(exts[0])*C**sum(map(sum,exts))*prod(a**b for ex in exts for a,b in zip(seq,ex) if b)
            val+=p
        return h,s.factor(val)
    J=l[0]**2+n[0]**2
    g=l[0]*n[1]-n[0]*l[1]
    h,p=face(D,'shear');assert h==2 and s.expand(p-chi/z+8*E(E(J))+4*E(J))==0
    h,p=face(F,'shear');assert h==3 and s.expand(p-8*(2*E(E(g))+11*E(g)+14*g))==0
    for b,target in [(Fraction(0),-16*C**2*(1+K**2)),(Fraction(1,8),-20*C**2*(1+K**2)),(Fraction(1,2),chi*(1+W**2)-C**2*(1+K**2)*(24*W**2+32))]:
        h,q=face(D,'infty',b);assert s.expand(q-target)==0
        print(b,h,q,flush=True)

if __name__=='__main__':main()
