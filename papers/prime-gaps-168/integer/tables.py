"""Run under integer/. Each task recomputes a finite upper bound without Arb."""
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context
from time import process_time
from hashlib import sha256
from ast import literal_eval
import os
import shift_large as L, shift_tilt as H, cuts_tilt as C
assert __debug__
cache=Path('rows')
cache.mkdir(exist_ok=True)
def task(item):
    a,i,data=item
    f=cache/(a+str(i)+'.out')
    if f.exists():return literal_eval(f.read_text())
    start=process_time()
    res={'L':L.calc,'H':H.evaluate,'C':C.price}[a](data)
    tmp=f.with_suffix('.tmp')
    tmp.write_text(repr(res))
    tmp.rename(f)
    print(a,i,round(process_time()-start,2),flush=True)
    return res
def check(keys,values):
    tbl={}
    for (a,i,data),v in zip(keys,values,strict=True):tbl[a,i]=v
    for a,src in [('C','cuts_tilt.txt'),('H','shift_tilt.txt')]:
        rows=Path(src).read_text().splitlines()
        rows=rows[:-1] if a=='C' else rows
        assert len(rows)==sum(k==a for k,i in tbl)
        for j,line in enumerate(rows):
            v=tbl[a,j]
            u=line.split()
            p=4 if a=='C' else 3
            assert len(u)==len(v) and list(map(str,v[:p]))==u[:p]
            assert all(t<=int(q) for t,q in zip(v[p:],u[p:])),(a,j,v,u)
        print(a,len(rows),'row bounds verified')
    old=[list(map(int,x.split())) for x in Path('shift_large.txt').read_text().splitlines()]
    for i in range(4):
        for j in range(L.M):
            v=sum(tbl['L',k][i][j] for k in range(86))
            assert v<=old[i][j],(i,j,v,old[i][j])
    print('L',len(old),L.M,'upper bounds verified')
    for a,i,data in keys:
        f=cache/(a+str(i)+'.out')
        print(sha256(f.read_bytes()).hexdigest(),'',f)
if __name__=='__main__':
    keys=[('L',0,0),('L',1,1)]+[('H',i,t) for i,t in enumerate(H.tasks())]+[('C',i,t) for i,t in enumerate(C.tasks())]+[('L',i,i) for i in range(2,86)]
    with ProcessPoolExecutor(max_workers=int(os.environ.get('NUM_WORKERS','4')),mp_context=get_context('fork')) as pool:
        check(keys,list(pool.map(task,keys)))
