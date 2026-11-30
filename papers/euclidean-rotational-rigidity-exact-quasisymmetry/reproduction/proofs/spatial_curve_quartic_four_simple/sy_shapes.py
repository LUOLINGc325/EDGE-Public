from reduce_sy import *
from itertools import product
def files(br,n):return {p.stem.split('_')[-1]:read(p) for p in Path('.').glob(br+'_r'+str(n)+'_*.dat')}
def parity(f,am,au,ag):
 return set((e[2]+am*e[5]+au*e[4]+ag*e[15])%2 for e in f.to_dict())
def go(br,n):
 fs=files(br,n)
 for v in product((0,1),repeat=3):
  if all(len(parity(f,*v))==1 for f in fs.values()):print('parity',v)
 for key in sorted(fs):
  f=fs[key];print(key,'n',len(f),'factors',[(str(a) if len(a)<5 else (len(a),list(a.degrees())[2:6]),n) for a,n in f.factor()[1]],flush=True)
if __name__=='__main__':go(sys.argv[1],int(sys.argv[2]))
