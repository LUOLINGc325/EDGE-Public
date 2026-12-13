from concurrent.futures import ThreadPoolExecutor
import os, subprocess,time
rows=[(k,s) for k in range(-2,21) for s in ([1] if k<=0 else [1,-1])]
def run(it):
    i,(k,s)=it
    start=time.monotonic()
    r=subprocess.check_output(['./fixed',str(k),str(s)])
    assert len(r.split())==7 and tuple(map(int,r.split()[:2]))==(k,s)
    with open('row-%d'%i,'wb') as f:f.write(r)
    print(i,k,s,round(time.monotonic()-start,2),flush=True)
with ThreadPoolExecutor(max_workers=int(os.environ.get("NUM_WORKERS","4"))) as pool:
    list(pool.map(run,list(enumerate(rows))))
with open('rows.txt','wb') as f:
    for i in range(len(rows)):
        with open('row-%d'%i,'rb') as g:f.write(g.read())
