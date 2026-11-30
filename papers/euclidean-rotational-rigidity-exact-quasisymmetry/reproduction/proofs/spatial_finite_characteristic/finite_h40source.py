from finite_mixed_first import *
def check():
    m=(0,)*(1+profile_names.index('h40'))+(1,)+(0,)*(len(profile_names)-1-profile_names.index('h40'));raw=eliminate();qq=raw[2][0];vals=part(qq,2).get(m);p=next(v for v in vals if v);print('source',p.factor(),flush=True)
    # Verify the transverse x^2 factor before imposing any radial condition.
    for rr in (raw[0],raw[1]):assert not any(q.derivative(13+profile_names.index('h40')) for q in rr)
    terms=[]
    for a,c in qq.to_dict().items():
        if not a[13+profile_names.index('h40')]:continue
        j=a[0]-a[1];e,n,h=a[6:9];t=e+2*n+h-j;la=e;rho=h
        if t<0:rho-=t;la+=2*t;t=0
        terms.append((int(t),int(la),int(rho)))
    exps=set(terms);assert exps=={(0,2,2)};print('h40 ordinary powers',sorted(exps),flush=True)
if __name__=='__main__':check()
