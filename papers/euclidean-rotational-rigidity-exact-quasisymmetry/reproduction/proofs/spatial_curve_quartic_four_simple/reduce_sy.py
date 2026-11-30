from sy_pivot import *
def strip(f,branch):
 if not f:return f
 for v in (h,r-1,h-1,h+1,u):
  while not(f%v):f=f/v
 if branch=='weak':
  while not(f%g):f=f/g
 # rational content remove
 co,_=f.primitive() if hasattr(f,'primitive') else (1,f)
 return f/co
def evaluate(pol,idx,num,den):
 if not pol or pol.degrees()[idx]==0:return pol
 degree=int(pol.degrees()[idx]);parts={}
 for e,c in pol.to_dict().items():
  a=list(e);n=int(a[idx]);a[idx]=0;parts.setdefault(n,{})[tuple(a)]=c
 return sum((C.from_dict(ff)*num**n*den**(degree-n) for n,ff in parts.items()),zero)
def reduce_branch(br,nrows):
 groups=[rows_of(br,i) for i in range(nrows)];names=[k+str(j) for k,gg in zip('DFT',groups) for j,_ in enumerate(gg)]
 eqs=[f for gg in groups for f in gg]
 piv=[('H','D4'),('K','D3'),('k','D2'),('h22','F6'),('h04','F5'),('q2','F4')]
 if nrows==3:
  const=next(n for n,f in zip(names,eqs) if f.degrees()[C.names().index('h40')]>0)
  piv+=[('h40',const)]
 for var,name in piv:
  idx=C.names().index(var);sf=eqs[names.index(name)]
  assert sf.degrees()[idx]==1
  de=sf.derivative(idx);print('pivot',br,var,name,small(de),flush=True)
  de_unit=strip(de,br);print('unit',len(de_unit),flush=True)
  if len(de_unit)!=1 or any(de_unit.degrees()):
   continue
  num=C.gen(idx)*de-sf
  eqs=[strip(evaluate(f,idx,num,de),br) if f and f.degrees()[idx] else f for f in eqs]
 print('left',[(n,len(f),list(f.degrees())[2:9])for n,f in zip(names,eqs) if f],flush=True)
 for name,f in zip(names,eqs):
  if not f:continue
  path=Path(br+'_r'+str(nrows)+'_'+name+'.dat')
  with path.open('w')as fh:
   for e,c in f.to_dict().items():fh.write(' '.join(map(str,e))+' '+str(c)+'\n')
if __name__=='__main__':reduce_branch(sys.argv[1],int(sys.argv[2]))
