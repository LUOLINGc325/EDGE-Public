from strong_chart import *
def loadpol(path):
 return eval(Path(path).read_text().replace('^','**'),{'__builtins__':{}},dict(zip(P.names(),P.gens())))
def decode(n=2,chart='chart'):
 return {p.stem.split('_')[-1]:loadpol(p) for p in Path('.').glob('strong_'+chart+str(n)+'_*.txt')}
def co(f,j):
 return P.from_dict({(0,*e[1:]):c for e,c in f.to_dict().items() if e[0]==j})
def det(a,b,c):
 x0,x1,x2=[co(a,j) for j in range(3)];y0,y1,y2=[co(b,j) for j in range(3)];z0,z1,z2=[co(c,j) for j in range(3)]
 return (x1*y2-x2*y1)*z0+(x2*y0-x0*y2)*z1+(x0*y1-x1*y0)*z2
def small(p):return str(p) if len(p)<15 else str((len(p),list(p.degrees())))
def fac(f):return [(p,n) for p,n in f.factor()[1] if all(p!=v and p!=-v for v in units)]
def analyze():
 fs=decode();A,B=fs['D0'],fs['D1']
 base=A.resultant(B,0);FF=fac(base);print('base',[(small(f),n)for f,n in FF],flush=True)
 diffs=[]
 for label in ['F0','F1','F2','F3']:
  z=det(A,B,fs[label])
  if not z:print(label,'zero',flush=True);continue
  ff=fac(z);print(label,[(small(f),n)for f,n in ff],flush=True);diffs.append(z)
 if diffs:
  from functools import reduce
  gc=reduce(P.gcd,diffs) if hasattr(P,'gcd') else reduce(lambda a,b:a.gcd(b),diffs)
  print('common',[(small(f),n)for f,n in fac(gc)],flush=True)
if __name__=='__main__':analyze()
