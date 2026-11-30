from symmetric_rows import *
import sympy as sp
def rows_of(b,n):
 P=read(b+'_even_'+str(n)+'.dat');mi=int(P.degrees()[1]);rows=[]
 for j in range(mi+1):
  rows.append(C.from_dict({(0,0,*e[2:]):co for e,co in P.to_dict().items() if e[0]==0 and e[1]==j}))
 return rows
def small(poly):
 if not poly:return '0'
 co,fs=poly.factor();return str((co,[(str(p) if len(p)<13 else '#'+str(len(p)),n) for p,n in fs]))[:380]
if __name__=='__main__':
 b=sys.argv[1]
 for i in (0,1):
  print('row',i,flush=True);ls=rows_of(b,i)
  for j,f in enumerate(ls):
   print(j,[(c,small(f.derivative(C.names().index(c)))) for c in (('H','K','k') if i==0 else ('h04','h22','q2'))],flush=True)
