from strong_linear import *
from strong_candidates import pol
from flint import fmpz_poly
import sympy as sy
def asun(p):
 d=p.to_dict();return fmpz_poly([int(d.get((0,0,j),0)) for j in range(int(p.degrees()[2])+1)])
def real(p):
 if p.degree()==1:return 0 < fmpq(-p[0],p[1]) < 1
 if p.degree()<1:return False
 return sy.Poly.from_list([int(c) for c in reversed(list(p))],sy.Symbol('d')).count_roots(0,1)>0
def sstr(p):
 return str(p).replace('x','d').replace('+-','-')
def convert(f):
 return str(f)
def run():
 a,b,g,l,k=lin();Bs={n:bb for bb,n in fac(a.resultant(b,0))}
 badg=g
 for q in (*units,Bs[2]):
  while not(badg%q):badg=badg/q
 assert len(badg)==1 and not any(badg.degrees()),badg
 b1=pol('T9').gcd(pol('T8'));b2=pol('B2T9').gcd(pol('B2T8'))
 lk=asun(prim_exact(l.resultant(k,1)))
 for case,rr in [('B1',b1*lk),('B2',b2)]:
  bs=Bs[1 if case=='B1' else 2]
  rows=[prim_exact(a.resultant(high(j),0)) for j in ('T9','T8','T7')]
  cut=prod(units,start=one0)*(s*den*(d0-1)+(d0+1)*num)
  # As r(1-d)=1 is removed, every cut root is disallowed.
  for p,n in rr.factor()[1]:
   if not real(p):continue
   path='sf_'+case+str(p.degree())
   print('fiber',path,sstr(p),flush=True)
   pfile=Path(path+'.sing')
   txt='ring R=(0,d),(s),dp;minpoly='+sstr(p)+';\npoly b='+str(bs)+'; poly unitprod='+str(cut)+';\n'
   txt+='if(b==0){ERROR("identically zero specialized base");};poly junk=1;\n'
   txt+='while(deg(b)>0 && deg(junk)>0){junk=gcd(b,unitprod);b=b/junk;};\n'
   # Correct initial junk so boundary factors are really removed.
   txt=txt.replace('poly junk=1;','poly junk=s;')
   for f in rows:
    txt+='if(deg(b)>0){b=gcd(b,('+str(f)+')%b);};\n'
   txt+='print(deg(b));if(deg(b)>0){print(b);};quit;\n'
   pfile.write_text(txt)
if __name__=='__main__':run()
