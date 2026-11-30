"""Original normalized fourth residue on the second critical centre."""
from lower_normal import *
def expr(src):
 ds={}
 for term in src.replace(' - ',' + -').split(' + '):
  co=fmpq(1);e=[0]*len(ns)
  if term.startswith('-'):co=-co;term=term[1:]
  for m0 in term.split('*'):
   if m0[0].isdigit():co*=fmpq(m0)
   else:
    v=m0.split('^');e[idx(v[0])]=int(v[1])if len(v)>1 else 1
  ds[tuple(e)]=co
 return S.from_dict(ds)
def center(row):
 p=expr(Path('lead_'+row+'.raw').read_text())
 c=n[0];ex=list(gen)
 for j in range(9):
  ex[3+j]=2*O*factorial(j);ex[12+j]=c*factorial(j)
 ex[idx('h12')]=A*k-2*A*m-fmpq(145,16)
 ex[idx('h22')]=3*A**2*(k-2*m)**2-9*A*h03**2+6*A*h04-fmpq(443,16)*A*(k-2*m)+3*h30*(k-2*m)+fmpq(2433,16)*t*t+fmpq(66565,1024)
 v=red(p.compose(*ex));out=z0
 for es,v0 in v.to_dict().items():
  e=list(map(int,es));cc=e[12]//2;e[12]%=2
  out+=S.from_dict({tuple(e):v0})*(fmpq(29,64)*it*it-4)**cc
 out=red(out);print('coupled',row,out.factor(),flush=True)
if __name__=='__main__':center(sys.argv[1])
