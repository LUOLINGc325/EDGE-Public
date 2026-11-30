from asym_reduce import *
def check():
 for q in (-1,-2):
  build(q,0)
  go(q,0)
  f=Path('ar_'+str(-q)+'_0_D12.dat')
  te={}
  for l in f.read_text().splitlines():
   w=l.split();te[tuple(map(int,w[:-1]))]=fmpq(w[-1])
  val=C.from_dict(te)
  expected=(1-d)**2*(1+t*t)+h*g*(d+1)*(r-1-t*t) if q==-1 else d+1
  assert val in (expected,-expected)
 print('Both asymmetric shapes give nonzero sign-definite necessary coefficients.')
if __name__=='__main__':check()
