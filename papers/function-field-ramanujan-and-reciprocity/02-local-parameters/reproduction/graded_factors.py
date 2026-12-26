"""Self-check Γ, no network. Python 3.11+. Convention C[i][j]=<root_i,coroot_j> on dual side."""
from itertools import permutations, product
from fractions import Fraction as F
from collections import Counter
def vminus(x,y):return tuple(a-b for a,b in zip(x,y))
def based(kind,n):
 edges=[(i,i+1) for i in range(n-1)]
 if kind=='D': edges=edges[:-1]+[(n-3,n-1)]
 if kind=='E': edges=[(0,2),(1,3)]+[(i,i+1) for i in range(2,n-1)]
 c=[[2*(i==j) for j in range(n)] for i in range(n)]
 for i,j in edges:c[i][j]=c[j][i]=-1
 if kind=='G': c[0][1]=-3
 if kind=='F': c[1][2]=-2
 if kind=='B': c[n-2][n-1]=-2
 if kind=='C': c[n-1][n-2]=-2
 unit=[tuple(int(i==j) for j in range(n)) for i in range(n)]
 def ref(x,i):
  b=list(x);b[i]-=sum(c[j][i]*m for j,m in enumerate(x));return tuple(b)
 todo=list(unit);allr=set(todo)
 while todo:
  x=todo.pop()
  for i in range(n):
   y=ref(x,i)
   if y not in allr:
    allr.add(y);todo.append(y)
 assert all(all(a>=0 for a in x) or all(a<=0 for a in x) for x in allr)
 pos={x for x in allr if min(x)>=0}
 assert len(pos)*2=={'A':n*(n+1),'B':2*n*n,'C':2*n*n,'D':2*n*(n-1),'E':{6:72,7:126,8:240}.get(n),'F':48,'G':12}[kind]
 return c,pos,unit,ref
def autos(k,n):
 eye=tuple(range(n));yield eye
 if k=='A' and n>1:yield eye[::-1]
 if k=='D' and n!=4:yield (*eye[:-2],n-1,n-2)
 if k=='D' and n==4:
  for a,b,d in permutations((0,2,3)):
   if (a,1,b,d)!=eye:yield (a,1,b,d)
 if k=='E' and n==6:yield (5,1,4,3,2,0)
def orbit(i,s):
 a={i};j=s[i]
 while j!=i:a.add(j);j=s[j]
 return tuple(sorted(a))
def mu(n):
 d=2;sg=1
 while d<=n:
  if n%d==0:
   sg*=-1;n//=d
   if n%d==0:return 0
  d+=1
 return sg
def test(k,n):
 C,R,U,ref=based(k,n)
 count=Counter()
 for s in autos(k,n):
  assert all(C[s[i]][s[j]]==C[i][j] for i,j in product(range(n),repeat=2))
  Oset={orbit(i,s) for i in range(n)}
  for O in sorted(Oset):
   e={x:sum(x[i] for i in O) for x in R}
   m=max(e.values())
   assert set(range(1,m+1))<=set(e.values())
   Bs={}
   for d in range(1,m+1):
    count['pieces']+=1
    D={x for x in R if e[x]%d==0}
    simple={x for x in D if not any(vminus(x,y) in D for y in D)}
    assert n-len(O)<len(simple)<=n
    if len(simple)<n:count["rank_drop"]+=1
    assert {x for x in simple if e[x]==0}=={U[i] for i in range(n) if i not in O}
    Bs[d]={x for x in D if e[x]}
    assert {tuple(x[j] for j in s) for x in Bs[d]}==Bs[d]
    for x in simple:
     if not e[x] or tuple(x[j] for j in s)!=x:continue
     y=x
     if k=='A' and s[0]!=0 and n%2==0:
      assert d==2 and e[x]==2 and sum(x)%2==0
      count['negative']+=1;continue
     while y not in U:
      i=next(i for i in range(n) if sum(C[j][i]*a for j,a in enumerate(y))>0)
      B=orbit(i,s)
      assert all(i==j or C[i][j]==0 for i,j in product(B,repeat=2))
      z=y
      for j in B:z=ref(z,j)
      assert z in R and sum(z)<sum(y) and z==tuple(z[j] for j in s)
      count['drops']+=1;y=z
   for j in range(1,m+1):
    for x in R:
     assert sum(mu(a) for a in range(1,m//j+1) if x in Bs[j*a])==(e[x]==j)
     count['factor_tests']+=1
 return count
def c2():
 # order e1,e2,-e1,-e2. [X,Y]=2*E_{13}.
 X=((0,1,0,0),(0,0,0,0),(0,0,0,0),(0,0,-1,0))
 Y=((0,0,0,1),(0,0,1,0),(0,0,0,0),(0,0,0,0))
 for i,j in product(range(4),repeat=2):
  b=sum(X[i][t]*Y[t][j]-Y[i][t]*X[t][j] for t in range(4))
  assert b==2*((i,j)==(0,2))
def shells():
 for q in (2,3,4,5,7,8,9,11,25,121):
  for twisted in (False,True):
   last=0;coeff=[]
   for n in range(101):
    V=q**(n+2*(n//2)) if not twisted or n<2 else 0
    coeff.append(F(V-last,q**(2*n))); last=V
   poly=[1,F(q-1,q*q),-F(1,q**3)]+[0]*98
   for n in range(101):assert coeff[n]-(coeff[n-2] if n>=2 and not twisted else 0)==poly[n]
if __name__=='__main__':
 c2();shells()
 total=Counter()
 for k,ns in [('A',range(1,13)),('B',range(2,11)),('C',range(2,11)),('D',range(4,11)),('E',[6,7,8]),('F',[4]),('G',[2])]:
  for n in ns:
   a=test(k,n);total+=a;print(k,n,dict(a))
 print('Sp4 bracket + 2020 shells; root counts',dict(total))
