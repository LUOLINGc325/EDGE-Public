from asymmetric import *
from itertools import chain
baseunits=[h,h-1,h+1,r,r-1-t*t,t,g]
def prim(f):
 if not f:return f
 cs=f.coeffs();return f/fmpq(gcd(*(int(c.p) for c in cs)),lcm(*(int(c.q) for c in cs)))
def clean(f):
 if not f:return f
 for a in baseunits:
  while not(f%a):f=f/a
 return prim(f)
def read(q,n):
 out={}
 for l in Path('asym_'+str(-q)+'_'+str(n)+'.dat').read_text().splitlines():
  v=l.split();out[tuple(map(int,v[:-1]))]=fmpq(v[-1])
 return C.from_dict(out)
def slices(q,n):
 f=read(q,n);out={}
 for e,c in f.to_dict().items():
  tag=('DFT'[n], int(e[0]),int(e[1]))
  out.setdefault(tag,{})[(0,0,*e[2:])]=c
 return {tag:C.from_dict(f) for tag,f in out.items()}
def substitute(f,i,num,den):
 if not f or not f.degrees()[i]:return f
 deg=int(f.degrees()[i]);w={}
 for e,c in f.to_dict().items():
  z=list(e);n=int(z[i]);z[i]=0;w.setdefault(n,{})[tuple(z)]=c
 return sum((C.from_dict(p)*num**n*den**(deg-n)for n,p in w.items()),zero)
def describe(f):
 return [(str(a) if len(a)<10 else (len(a),list(a.degrees())[2:6]),n)for a,n in f.factor()[1]]
def go(q,largest):
 fs={}
 for n in range(largest+1):fs.update(slices(q,n))
 V=['H','K','k'];W=['D']*3
 if largest>=1:V+=['h22','h04','ee','h13'];W+=['F']*4
 if largest==2:V+=['h40'];W+=['T']
 for v,who in zip(V,W):
  i=C.names().index(v)
  found=False;br=[]
  for key,f in sorted(fs.items(),key=lambda a:(-a[0][2],a[0][1])):
   if key[0]!=who or not f or f.degrees()[i]!=1:continue
   den=f.derivative(i);du=clean(den)
   if len(du)!=1 or any(du.degrees()):br.append((key,du));continue
   found=True;num=C.gen(i)*den-f
   fs={k:clean(substitute(p,i,num,den)) if p and p.degrees()[i] else p for k,p in fs.items()}
   print('pivot',q,v,key,flush=True);break
  if not found:print('no pivot',v,[(k,describe(du)) for k,du in br[:3]],flush=True)
 for (n,a,j),f in fs.items():
  if not f:continue
  f=clean(f)
  print('final',n,a,j,len(f),list(f.degrees())[2:10],flush=True)
  with Path('ar_'+str(-q)+'_'+str(largest)+'_'+n+str(a)+str(j)+'.dat').open('w')as fh:
   for e,c in f.to_dict().items():fh.write(' '.join(map(str,e))+' '+str(c)+'\n')
if __name__=='__main__':go(int(sys.argv[1]),int(sys.argv[2]))
