from strong_linear import *
def go():
 a,b,g,l,k=lin();bs=next(bb for bb,n in fac(a.resultant(b,0)) if n==2)
 for what in ['T9','T8']:
  rr=prim_exact(a.resultant(high(what),0))
  for v in units:
   while not(rr%v): rr=rr/v
  z=prim_exact(bs.resultant(rr,1))
  with Path('strong_exact_B2'+what+'.dat').open('w') as fh:
   for e,c in z.to_dict().items():fh.write(str(e[2])+' '+str(c)+'\n')
  print(what,list(z.degrees()),flush=True)
if __name__=='__main__':go()
