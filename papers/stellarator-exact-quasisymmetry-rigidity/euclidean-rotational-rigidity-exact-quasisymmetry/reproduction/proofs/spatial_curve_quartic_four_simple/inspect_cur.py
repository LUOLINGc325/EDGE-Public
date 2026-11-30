from strong_phase import *
from flint import fmpq
def readtxt(path,context):
 names=dict(zip(context.names(),context.gens()))
 return eval(Path(path).read_text().replace('^','**'),{'__builtins__':{}},names)
def slices(F,p):
 return [R.from_dict({(0,0,*e[2:]):c for e,c in F.to_dict().items() if e[:2]==(p,n)}) for n in range(int(F.degrees()[1])+1)]
if __name__=='__main__':
 F=readtxt('strong_D.poly',R)
 for pp in (0,1):
  for i,f in enumerate(slices(F,pp)):
   if f:
    small,ff=f.factor();print(pp,i,small,[(str(g) if len(g)<12 else (len(g),g.degrees()),n) for g,n in ff])
