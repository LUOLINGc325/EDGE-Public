from strong_gcd import *
def prim_exact(f):
 if not f:return f
 cs=f.coeffs()
 from math import gcd,lcm
 return f/fmpq(gcd(*(int(x.p) for x in cs)),lcm(*(int(x.q) for x in cs)))
def lin():
 fs=decode();a,b=fs['D0'],fs['D1']
 l=co(a,2)*co(b,1)-co(b,2)*co(a,1)
 k=co(a,2)*co(b,0)-co(b,2)*co(a,0)
 gc=prim_exact(l.gcd(k));lp=prim_exact(l/gc);# keep common integer scalar between lp,kp
 rat=(l/gc).leading_coefficient()/lp.leading_coefficient();kp=(k/gc)/rat
 print('common',[(small(f),n) for f,n in gc.factor()[1]],'L,K',small(lp),small(kp),flush=True)
 print('L,K resultant',[(small(f),n) for f,n in lp.resultant(kp,1).factor()[1]],flush=True)
 return a,b,gc,lp,kp
def specialize(f,l,k):
 d=f.degrees()[0];return sum((co(f,n)*(-k)**n*l**(int(d)-n)for n in range(int(d)+1)),P.constant(0))
def probe():
 a,b,gc,l,k=lin();basefac=fac(a.resultant(b,0))
 for ff,n in basefac:print('base',small(ff), 'divides common',not (gc%ff),'divides L',not (l%ff),flush=True)
 one=prim_exact(specialize(a,l,k));print('exact sub',[(small(f),n) for f,n in one.factor()[1]],flush=True)
if __name__=='__main__':probe()
