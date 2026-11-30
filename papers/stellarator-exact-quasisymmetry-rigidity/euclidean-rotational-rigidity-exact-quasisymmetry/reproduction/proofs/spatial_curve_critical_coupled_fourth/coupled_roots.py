"""Evaluate the original sixth-weight row at an arbitrary nonzero coupled centre."""
from corners import parse
from lower_normal import *

def check():
    p=S.from_dict({tuple(e):fmpq(str(c)) for e,c in parse() if e[0]==6})/y**6
    c=n[0]
    ex=list(gen)
    for j in range(9):
        ex[3+j]=2*O*factorial(j)
        ex[12+j]=c*factorial(j)
    ex[idx('h12')]=A*(k-2*m)-fmpq(145,16)
    ex[idx('h22')]=(3*A**2*(k-2*m)**2-9*A*h03**2+6*A*h04-fmpq(443,16)*A*(k-2*m)
                    +3*h30*(k-2*m)+fmpq(2433,16)*t**2+fmpq(66565,1024))
    centre=red(p.compose(*ex));out=z0
    for es,v in centre.to_dict().items():
        e=list(map(int,es));degree=e[12]//2;e[12]%=2
        out+=S.from_dict({tuple(e):v})*(fmpq(29,64)*it**2-4)**degree
    out=red(out)
    factor=3711*it**2+231616
    fac=out.factor()
    assert any(f0==factor and e==1 for f0,e in fac[1])
    assert all(f0 in (t,it,factor) for f0,e in fac[1])
    print('Coupled sixth-weight condition',fac,flush=True)

if __name__=='__main__':check()
