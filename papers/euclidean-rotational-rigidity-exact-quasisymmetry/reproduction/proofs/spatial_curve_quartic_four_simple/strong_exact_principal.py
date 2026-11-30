from strong_linear import *
def run(which):
 a,b,g,l,k=lin();bs=next(bb for bb,n in fac(a.resultant(b,0)) if n==1);f=high(which)
 v=prim_exact(specialize(f,l,k))
 print('specialized',len(v),list(v.degrees()),flush=True)
 # remove certified units, including the scalar leading terms of the clock chart.
 for uv in [*units,l]:
  while not (v%uv):v=v/uv
 v=prim_exact(v)
 print('simplified',len(v),list(v.degrees()),flush=True)
 rr=prim_exact(bs.resultant(v,1));print('result',len(rr),list(rr.degrees()),flush=True)
 cof,ls=rr.factor_squarefree()
 for i,(u,mu) in enumerate(ls):
  print('squarefree',mu,u.degrees()[2],flush=True)
 with Path('strong_exact_'+which+'.dat').open('w') as fh:
  for ex,c in rr.to_dict().items():fh.write(str(ex[2])+' '+str(c)+'\n')
if __name__=='__main__':run(sys.argv[1])
