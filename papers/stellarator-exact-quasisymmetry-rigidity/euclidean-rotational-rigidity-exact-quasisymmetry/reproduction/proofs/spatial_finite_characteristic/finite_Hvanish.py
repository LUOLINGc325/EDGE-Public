"""At a finite relative pole with J tending to zero the two physical slope rows contradict each other."""
from finite_corner_system import eliminate
from finite_Hbounded import field,x,k,u,v,R
def go():
    raw=eliminate()
    # t is a unit. Each input monomial has lambda exponent a+2b and x exponent h-b.
    for f,d in raw:
        for which,pol in enumerate((f,d)):
            for m,c in pol.to_dict().items():
                a,b,h=m[6:9];j=m[0]-m[1]
                assert a+2*b>=0 and h-b<=1-which
                if a+2*b==0:
                    assert h==j and not m[2] and not any(m[13:])
                    if which:assert h==0 and not any(m[3:6])
    U,V,C=field()
    def top(f):
        assert f.degrees()[0]==1
        return R.from_dict({(0,*m[1:]):c for m,c in f.to_dict().items() if m[0]==1})
    assert top(U)==k and top(V)==k*k+v-4
    print('uniform numerator x-degree at most 1, denominator at most 0, pure-x slope coefficients k and k^2+v-4',flush=True)
if __name__=='__main__':go()
